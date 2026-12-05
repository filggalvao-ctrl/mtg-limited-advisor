import re
import streamlit as st
from supabase import create_client, Client

st.set_page_config(page_title="MTG Limited Advisor — Card Tags & Investigation", layout="wide")

WUBRG = ["W", "U", "B", "R", "G"]


def get_secret_value(key: str):
    if key in st.secrets:
        return st.secrets[key]
    if "supabase" in st.secrets and key in st.secrets["supabase"]:
        return st.secrets["supabase"][key]
    return None


@st.cache_resource
def init_supabase() -> Client:
    url = get_secret_value("SUPABASE_URL")
    key = get_secret_value("SUPABASE_KEY")
    if not url or not key:
        st.error("Configura SUPABASE_URL e SUPABASE_KEY nos Secrets do Streamlit Cloud.")
        st.stop()
    return create_client(url, key)


def fetch_all_rows(supabase: Client, table: str, select_cols: str = "*", eq_col: str = None, eq_val=None):
    rows = []
    batch_size = 1000
    start = 0
    while True:
        query = supabase.table(table).select(select_cols)
        if eq_col is not None:
            query = query.eq(eq_col, eq_val)
        resp = query.range(start, start + batch_size - 1).execute()
        batch = resp.data or []
        rows.extend(batch)
        if len(batch) < batch_size:
            break
        start += batch_size
    return rows


def extract_colors(meta_row: dict) -> list[str]:
    found = []
    for field in ("colors", "color_identity"):
        val = meta_row.get(field)
        if isinstance(val, list):
            for item in val:
                c = str(item).strip().upper()
                if c in WUBRG and c not in found:
                    found.append(c)
        elif isinstance(val, str) and val.strip():
            for c in WUBRG:
                if c in val.upper() and c not in found:
                    found.append(c)

    if not found:
        mana_cost = str(meta_row.get("mana_cost") or "").upper()
        for c in WUBRG:
            if f"{{{c}}}" in mana_cost and c not in found:
                found.append(c)

    return found


@st.cache_data(ttl=60)
def load_base_context():
    supabase = init_supabase()
    meta_rows = fetch_all_rows(supabase, "card_metadata", "*")
    rev_rows = fetch_all_rows(supabase, "advisor_card_review", "*")
    event_rows = fetch_all_rows(supabase, "deck_events", "id, pool_id")
    pool_rows = fetch_all_rows(supabase, "pool_cards", "card_name, pool_id")
    deck_rows = fetch_all_rows(supabase, "deck_lists", "card_name, deck_event_id, deck_type, quantity")

    meta_by_card = {r["card_name"]: r for r in meta_rows if r.get("card_name")}
    rev_by_card = {r["card_name"]: r for r in rev_rows if r.get("card_name")}
    colors_by_card = {cname: extract_colors(mrow) for cname, mrow in meta_by_card.items()}

    events_by_pool = {}
    for ev in event_rows:
        if ev.get("id") is not None and ev.get("pool_id") is not None:
            events_by_pool.setdefault(ev["pool_id"], set()).add(ev["id"])

    pools_by_card = {}
    for r in pool_rows:
        if r.get("card_name") and r.get("pool_id") is not None:
            pools_by_card.setdefault(r["card_name"], set()).add(r["pool_id"])

    player_events_by_card = {}
    draftsim_events_by_card = {}
    colors_in_player_deck = {}

    for r in deck_rows:
        cname = r.get("card_name")
        eid = r.get("deck_event_id")
        dtype = r.get("deck_type")
        qty = r.get("quantity")
        if not cname or eid is None or (qty is not None and qty <= 0):
            continue

        if dtype == "player":
            player_events_by_card.setdefault(cname, set()).add(eid)
            for c in colors_by_card.get(cname, []):
                colors_in_player_deck.setdefault(eid, set()).add(c)
        elif dtype == "draftsim":
            draftsim_events_by_card.setdefault(cname, set()).add(eid)

    return (
        meta_by_card,
        rev_by_card,
        colors_by_card,
        events_by_pool,
        pools_by_card,
        player_events_by_card,
        draftsim_events_by_card,
        colors_in_player_deck,
    )


@st.cache_data(ttl=60)
def load_master_tags():
    supabase = init_supabase()
    rows = fetch_all_rows(supabase, "advisor_tags", "*")
    return [r for r in rows if r.get("is_active", True)]


@st.cache_data(ttl=30)
def load_card_tags(card_name: str):
    supabase = init_supabase()
    return fetch_all_rows(supabase, "advisor_card_tags", "*", "card_name", card_name)


def add_card_tag(card_name: str, tag_name: str, source: str = "Human", confidence: str = "High", notes: str = ""):
    supabase = init_supabase()
    payload = {
        "card_name": card_name,
        "tag_name": tag_name,
        "source": source,
        "confidence": confidence,
        "status": "Active",
        "notes": notes.strip() or None,
    }
    supabase.table("advisor_card_tags").upsert(payload, on_conflict="card_name,tag_name").execute()
    load_card_tags.clear()


def delete_card_tag(card_name: str, tag_name: str):
    supabase = init_supabase()
    supabase.table("advisor_card_tags").delete().eq("card_name", card_name).eq("tag_name", tag_name).execute()
    load_card_tags.clear()


def update_review_status(card_name: str, new_status: str):
    supabase = init_supabase()
    supabase.table("advisor_card_review").upsert(
        {"card_name": card_name, "review_status": new_status},
        on_conflict="card_name",
    ).execute()
    load_base_context.clear()


def create_master_tag(
    code: str,
    label: str,
    scope: str,
    set_code: str | None,
    category: str,
    parent_code: str | None,
    description: str,
):
    supabase = init_supabase()
    clean_code = re.sub(r"[^A-Z0-9_]+", "_", code.strip().upper()).strip("_")
    payload = {
        "code": clean_code,
        "label": label.strip(),
        "scope": scope,
        "set_code": set_code if scope == "SET" else None,
        "category": category,
        "parent_code": parent_code if category == "SUB_ROLE" else None,
        "description": description.strip() or None,
        "is_active": True,
    }
    supabase.table("advisor_tags").upsert(payload, on_conflict="code").execute()
    load_master_tags.clear()
    return clean_code


# --- UI Principal ---
st.title("MTG Limited Advisor — Card Tags & Investigation")

(
    meta_by_card,
    rev_by_card,
    colors_by_card,
    events_by_pool,
    pools_by_card,
    player_events_by_card,
    draftsim_events_by_card,
    colors_in_player_deck,
) = load_base_context()

f1, f2, f3 = st.columns([1, 1.5, 1.5])
with f1:
    active_set = st.selectbox("Set ativo", ["TRK"], index=0)
with f2:
    review_filter = st.selectbox(
        "Filtrar lista de cartas",
        ["Investigate", "Revisit", "Tagged", "Investigate + Revisit", "Todas"],
        index=0,
    )
with f3:
    search_txt = st.text_input("Pesquisar carta por nome")

all_cards = sorted(meta_by_card.keys())
filtered_cards = []
for cname in all_cards:
    rstatus = (rev_by_card.get(cname) or {}).get("review_status") or "Pending"
    if review_filter == "Investigate + Revisit":
        if rstatus not in ("Investigate", "Revisit"):
            continue
    elif review_filter != "Todas" and rstatus != review_filter:
        continue

    if search_txt.strip() and search_txt.strip().lower() not in cname.lower():
        continue
    filtered_cards.append(cname)

if not filtered_cards:
    st.info("Nenhuma carta encontrada com este filtro.")
    st.stop()

default_idx = filtered_cards.index("Astute Terraformer") if "Astute Terraformer" in filtered_cards else 0
selected_card = st.selectbox(
    f"Carta selecionada ({len(filtered_cards)} disponíveis):",
    filtered_cards,
    index=default_idx,
)

# --- Cálculo do Bilhete de Identidade ---
meta = meta_by_card.get(selected_card, {})
rev = rev_by_card.get(selected_card, {})
pool_ids = pools_by_card.get(selected_card, set())
assoc_events = set()
for pid in pool_ids:
    assoc_events.update(events_by_pool.get(pid, set()))

p_set = player_events_by_card.get(selected_card, set()) & assoc_events
d_set = draftsim_events_by_card.get(selected_card, set()) & assoc_events

seen = len(pool_ids)
played = len(p_set)
play_rate = round((played / seen) * 100, 1) if seen > 0 else 0.0

card_colors = colors_by_card.get(selected_card, [])
if card_colors:
    color_events = {eid for eid in assoc_events if set(card_colors) & colors_in_player_deck.get(eid, set())}
    decks_with_color = len(color_events)
    played_in_color = len(p_set & color_events)
    color_rate = f"{round((played_in_color / decks_with_color) * 100, 1)}%" if decks_with_color > 0 else "—"
else:
    decks_with_color = 0
    played_in_color = 0
    color_rate = "—"

both_played = len(p_set & d_set)
player_only = len(p_set - d_set)
draftsim_only = len(d_set - p_set)
neither_played = len(assoc_events - (p_set | d_set))

# --- Secção 1: Bilhete de Identidade ---
st.subheader(f"Bilhete de Identidade — {selected_card}")
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Seen (Pools)", seen)
m2.metric("Played (7-0/7-1)", played)
m3.metric("Play Rate", f"{play_rate}%")
m4.metric(f"Play na Cor ({''.join(card_colors) or '—'})", color_rate, f"{played_in_color}/{decks_with_color}")
m5.metric("Estado Triagem", rev.get("review_status") or "Pending")

c_info, c_cmp = st.columns([1.4, 1])
with c_info:
    st.write(f"**Custo:** {meta.get('mana_cost') or '—'}  |  **Tipo:** {meta.get('type_line') or '—'}  |  **Raridade:** {meta.get('rarity') or '—'}")
    if rev.get("notes"):
        st.info(f"**Nota da triagem:** {rev['notes']}")
    st.text_area("Oracle Text", value=meta.get("oracle_text") or "", height=110, disabled=True)

with c_cmp:
    st.markdown("**Jogador (7-0/7-1) vs. Draftsim**")
    st.dataframe(
        [
            {"Padrão": "Ambos jogaram (BOTH)", "Eventos": both_played},
            {"Padrão": "Só Jogador (PLAYER_ONLY)", "Eventos": player_only},
            {"Padrão": "Só Draftsim (DRAFTSIM_ONLY)", "Eventos": draftsim_only},
            {"Padrão": "Nenhum jogou (NEITHER)", "Eventos": neither_played},
        ],
        use_container_width=True,
        hide_index=True,
    )

st.divider()

# --- Secção 2: Atribuição de Tags & Catálogo Mestre ---
master_tags = load_master_tags()
current_card_tags = load_card_tags(selected_card)

roles = [t for t in master_tags if t.get("scope") == "EVERGREEN" and t.get("category") == "ROLE"]
role_map = {f"{t['label']} ({t['code']})": t["code"] for t in roles}

left_tag, right_tag = st.columns([1.3, 1])

with left_tag:
    st.subheader("Atribuir Tags (Catálogo Mestre)")
    sel_role_lbl = st.selectbox("1. Role (Evergreen)", ["— Nenhum —"] + list(role_map.keys()))
    sel_role_code = role_map.get(sel_role_lbl)

    sub_roles = (
        [t for t in master_tags if t.get("category") == "SUB_ROLE" and t.get("parent_code") == sel_role_code]
        if sel_role_code
        else []
    )
    sub_map = {f"{t['label']} ({t['code']})": t["code"] for t in sub_roles}
    sel_sub_lbl = st.selectbox("2. Sub-role / Nuance", ["— Nenhuma —"] + list(sub_map.keys()))
    sel_sub_code = sub_map.get(sel_sub_lbl)

    mechanics = [
        t for t in master_tags
        if t.get("scope") == "SET" and t.get("set_code") == active_set and t.get("category") in ("MECHANIC", "TRIBAL")
    ]
    mech_map = {f"{t['label']} ({t['code']})": t["code"] for t in mechanics}
    sel_mech_lbl = st.selectbox(f"3. Mecânica / Sinergia ({active_set})", ["— Nenhuma —"] + list(mech_map.keys()))
    sel_mech_code = mech_map.get(sel_mech_lbl)

    tag_note = st.text_input("Nota estratégica para esta carta (opcional)")

    b1, b2 = st.columns(2)
    with b1:
        if st.button("Guardar Tags na Carta", type="primary", use_container_width=True):
            to_save = [c for c in (sel_role_code, sel_sub_code, sel_mech_code) if c]
            if not to_save:
                st.warning("Escolhe pelo menos um Role, Sub-role ou Mecânica.")
            else:
                for code in to_save:
                    add_card_tag(selected_card, code, source="Human", confidence="High", notes=tag_note)
                st.success("Tags gravadas.")
                st.rerun()
    with b2:
        if st.button("Marcar carta como 'Tagged'", use_container_width=True):
            update_review_status(selected_card, "Tagged")
            st.success(f"'{selected_card}' atualizada para Tagged.")
            st.rerun()

with right_tag:
    st.subheader("Tags Ativas nesta Carta")
    if not current_card_tags:
        st.caption("Ainda sem tags atribuídas.")
    else:
        for ct in current_card_tags:
            c1, c2 = st.columns([4.5, 1])
            note_part = f" — *{ct['notes']}*" if ct.get("notes") else ""
            c1.write(f"**{ct['tag_name']}** `[{ct.get('source', '')}]`{note_part}")
            if c2.button("✕", key=f"del_{selected_card}_{ct['tag_name']}"):
                delete_card_tag(selected_card, ct["tag_name"])
                st.rerun()

with st.expander("Criar nova Role / Sub-role / Mecânica na tabela mestre (sem SQL)"):
    new_label = st.text_input("Nome visível (ex.: Conditional Removal, Land Diversity)", key="new_tag_label")
    new_code = st.text_input("Código (opcional — gera automático se vazio)", key="new_tag_code")

    c_cat, c_scope, c_parent = st.columns(3)
    new_cat = c_cat.selectbox(
        "Categoria",
        ["SUB_ROLE", "MECHANIC", "TRIBAL", "ROLE"],
        key="new_tag_cat",
    )
    default_scope_idx = 1 if new_cat in ("MECHANIC", "TRIBAL") else 0
    new_scope = c_scope.selectbox(
        "Scope",
        ["EVERGREEN", "SET"],
        index=default_scope_idx,
        key="new_tag_scope",
    )

    if new_cat == "SUB_ROLE":
        parent_options = ["— Nenhum —"] + list(role_map.keys())
        new_parent_lbl = c_parent.selectbox("Parent Role (obrigatório p/ Sub-role)", parent_options, key="new_tag_parent")
        new_parent_code = role_map.get(new_parent_lbl)
    else:
        c_parent.caption("Parent Role aplica-se apenas a SUB_ROLE.")
        new_parent_code = None

    new_desc = st.text_input("Descrição curta / regra de decisão", key="new_tag_desc")

    st.markdown("**Já existentes nesta categoria / parent role (verifica antes de criar):**")
    existing_matches = [
        t for t in master_tags
        if t.get("category") == new_cat
        and (new_cat != "SUB_ROLE" or not new_parent_code or t.get("parent_code") == new_parent_code)
    ]
    if existing_matches:
        st.dataframe(
            [
                {
                    "Código": t.get("code"),
                    "Nome": t.get("label"),
                    "Scope": t.get("scope"),
                    "Set": t.get("set_code") or "—",
                    "Parent": t.get("parent_code") or "—",
                    "Descrição": t.get("description") or "",
                }
                for t in existing_matches
            ],
            use_container_width=True,
            hide_index=True,
        )
        st.caption("Não chega nenhuma destas? Se sim, confirma os detalhes e cria em baixo.")
    else:
        st.caption("Ainda não existem tags registadas para esta seleção.")

    if st.button("Tenho a certeza — criar na tabela mestre", key="btn_create_master_tag"):
        if not new_label.strip():
            st.error("Indica o nome visível.")
        elif new_cat == "SUB_ROLE" and not new_parent_code:
            st.error("Para criar uma SUB_ROLE, escolhe primeiro o Parent Role.")
        else:
            raw_code = new_code.strip() or f"{new_cat}_{new_label}"
            saved_code = create_master_tag(
                code=raw_code,
                label=new_label,
                scope=new_scope,
                set_code=active_set if new_scope == "SET" else None,
                category=new_cat,
                parent_code=new_parent_code,
                description=new_desc,
            )
            st.success(f"Tag '{saved_code}' criada/atualizada em advisor_tags.")
            st.rerun()
