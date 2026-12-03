import re
import streamlit as st
from supabase import create_client, Client

st.set_page_config(page_title="MTG Limited Advisor - Triage Queue", layout="wide")

# --- Nomes de colunas em advisor_card_review (ajustamos se necessário) ---
REVIEW_TABLE = "advisor_card_review"
CARD_COL = "card_name"
STATUS_COL = "review_status"
NOTES_COL = "notes"

STATUS_OPTIONS = ["Pending", "Ignore", "Investigate", "Tagged", "Revisit"]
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

    if not found:
        mana_cost = str(meta_row.get("mana_cost") or "").upper()
        for c in re.findall(r"\{([WUBRG]+)\}", mana_cost):
            for ch in c:
                if ch in WUBRG and ch not in found:
                    found.append(ch)

    return found


@st.cache_data(ttl=60)
def load_triage_queue(min_seen: int, max_play_rate: float, use_color_filter: bool, max_color_rate: float):
    supabase = init_supabase()

    event_rows = fetch_all_rows(supabase, "deck_events", "id, pool_id")
    pool_rows = fetch_all_rows(supabase, "pool_cards", "card_name, pool_id")
    deck_rows = fetch_all_rows(supabase, "deck_lists", "card_name, deck_event_id, quantity", "deck_type", "player")
    meta_rows = fetch_all_rows(supabase, "card_metadata", "*")
    rev_rows = fetch_all_rows(supabase, REVIEW_TABLE, "*")

    meta_by_card = {r["card_name"]: r for r in meta_rows if r.get("card_name")}
    colors_by_card = {cname: extract_colors(mrow) for cname, mrow in meta_by_card.items()}
    rev_by_card = {r[CARD_COL]: r for r in rev_rows if r.get(CARD_COL)}

    # Mapear pool_id -> conjunto de deck_event_ids associados
    events_by_pool: dict = {}
    for ev in event_rows:
        eid = ev.get("id")
        pid = ev.get("pool_id")
        if eid is not None and pid is not None:
            events_by_pool.setdefault(pid, set()).add(eid)

    # Mapear deck_event_id -> conjunto de cores presentes no deck do jogador
    colors_in_deck: dict = {}
    played_events_by_card: dict = {}

    for r in deck_rows:
        cname = r.get("card_name")
        eid = r.get("deck_event_id")
        qty = r.get("quantity")
        if not cname or eid is None:
            continue
        if qty is not None and qty <= 0:
            continue

        played_events_by_card.setdefault(cname, set()).add(eid)
        for c in colors_by_card.get(cname, []):
            colors_in_deck.setdefault(eid, set()).add(c)

    # Mapear card_name -> conjunto de pool_ids onde a carta apareceu
    pools_by_card: dict = {}
    for r in pool_rows:
        cname = r.get("card_name")
        pid = r.get("pool_id")
        if cname and pid is not None:
            pools_by_card.setdefault(cname, set()).add(pid)

    items = []
    for cname, pool_ids in pools_by_card.items():
        seen = len(pool_ids)
        if seen < min_seen:
            continue

        # Eventos associados às pools onde esta carta saiu
        associated_events = set()
        for pid in pool_ids:
            associated_events.update(events_by_pool.get(pid, set()))

        played_set = played_events_by_card.get(cname, set())
        played = len(played_set & associated_events)
        play_rate = round((played / seen) * 100, 1) if seen > 0 else 0.0
        if play_rate > max_play_rate:
            continue

        card_colors = colors_by_card.get(cname, [])
        if card_colors:
            color_events = {
                eid for eid in associated_events
                if set(card_colors) & colors_in_deck.get(eid, set())
            }
            decks_with_color = len(color_events)
            played_in_color = len(played_set & color_events)
            color_play_rate = round((played_in_color / decks_with_color) * 100, 1) if decks_with_color > 0 else None
            color_label = "".join(card_colors)
        else:
            decks_with_color = None
            played_in_color = None
            color_play_rate = None
            color_label = "Incolor/—"

        if use_color_filter and color_play_rate is not None and color_play_rate > max_color_rate:
            continue

        rev = rev_by_card.get(cname, {})
        meta = meta_by_card.get(cname, {})

        items.append({
            "card_name": cname,
            "color_label": color_label,
            "seen": seen,
            "played": played,
            "play_rate_pct": play_rate,
            "decks_with_color": decks_with_color,
            "played_in_color": played_in_color,
            "color_play_rate_pct": color_play_rate,
            "status": rev.get(STATUS_COL) or "Pending",
            "notes": rev.get(NOTES_COL) or "",
            "mana_cost": meta.get("mana_cost") or "—",
            "type_line": meta.get("type_line") or "—",
            "oracle_text": meta.get("oracle_text") or "(Sem texto em card_metadata)",
        })

    items.sort(
        key=lambda x: (
            -x["seen"],
            x["color_play_rate_pct"] if x["color_play_rate_pct"] is not None else x["play_rate_pct"],
            x["card_name"],
        )
    )
    return items


def upsert_review(card_name: str, status: str, notes: str):
    supabase = init_supabase()
    payload = {
        CARD_COL: card_name,
        STATUS_COL: status,
        NOTES_COL: notes,
    }
    supabase.table(REVIEW_TABLE).upsert(payload, on_conflict=CARD_COL).execute()
    load_triage_queue.clear()


st.title("MTG Limited Advisor — Fila de Triagem (v1.1)")
st.caption("Com taxa dentro dos decks que jogam a cor da carta para evitar cortes apressados.")

c1, c2, c3, c4 = st.columns([1, 1, 1.3, 1.3])
with c1:
    min_seen = st.number_input("Seen mínimo", min_value=1, max_value=300, value=30, step=1)
with c2:
    max_play_rate = st.number_input("Play Rate global máx (%)", min_value=0.0, max_value=100.0, value=30.0, step=1.0)
with c3:
    status_filter = st.selectbox("Estado", ["Todos"] + STATUS_OPTIONS)
with c4:
    hide_ignored = st.checkbox("Esconder 'Ignore'", value=True)

fc1, fc2 = st.columns([1.2, 2.8])
with fc1:
    use_color_filter = st.checkbox("Filtrar também por Play na Cor máx (%)", value=False)
with fc2:
    max_color_rate = st.slider("Play na Cor máximo (%)", min_value=0.0, max_value=100.0, value=35.0, step=1.0, disabled=not use_color_filter)

queue = load_triage_queue(int(min_seen), float(max_play_rate), bool(use_color_filter), float(max_color_rate))

filtered = queue
if status_filter != "Todos":
    filtered = [x for x in filtered if x["status"] == status_filter]
if hide_ignored and status_filter != "Ignore":
    filtered = [x for x in filtered if x["status"] != "Ignore"]

st.markdown(
    f"**Total no filtro base:** {len(queue)} | **Visíveis agora:** {len(filtered)}"
)

if not filtered:
    st.info("Não há cartas para mostrar com estes filtros.")
    st.stop()

st.dataframe(
    [
        {
            "Estado": x["status"],
            "Carta": x["card_name"],
            "Cor": x["color_label"],
            "Seen": x["seen"],
            "Played": x["played"],
            "Play Rate (%)": x["play_rate_pct"],
            "Decks c/ Cor": x["decks_with_color"] if x["decks_with_color"] is not None else "—",
            "Played na Cor": x["played_in_color"] if x["played_in_color"] is not None else "—",
            "Play na Cor (%)": f"{x['color_play_rate_pct']}%" if x["color_play_rate_pct"] is not None else "—",
            "Tipo": x["type_line"],
            "Nota": x["notes"],
        }
        for x in filtered
    ],
    use_container_width=True,
    hide_index=True,
)

st.divider()

names = [x["card_name"] for x in filtered]
selected_name = st.selectbox("Selecionar carta para rever:", names)
selected = next(x for x in filtered if x["card_name"] == selected_name)

left, right = st.columns([1.3, 1])

with left:
    st.subheader(selected["card_name"])
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Seen", selected["seen"])
    m2.metric("Played", selected["played"])
    m3.metric("Play Rate", f"{selected['play_rate_pct']}%")
    m4.metric(
        f"Play na Cor ({selected['color_label']})",
        f"{selected['color_play_rate_pct']}%" if selected["color_play_rate_pct"] is not None else "—",
        delta=(
            f"{selected['played_in_color']}/{selected['decks_with_color']} decks"
            if selected["decks_with_color"] is not None
            else None
        ),
        delta_color="off",
    )
    st.write(f"**Custo:** {selected['mana_cost']}  |  **Tipo:** {selected['type_line']}")
    st.text_area("Oracle Text", value=selected["oracle_text"], height=120, disabled=True)

with right:
    st.subheader("Decisão rápida")
    current_idx = STATUS_OPTIONS.index(selected["status"]) if selected["status"] in STATUS_OPTIONS else 0
    chosen_status = st.selectbox("Estado da revisão", STATUS_OPTIONS, index=current_idx)
    chosen_notes = st.text_input("Notas (opcional)", value=selected["notes"])

    b_ignore, b_save = st.columns(2)
    with b_ignore:
        if st.button("Ignore (Filler)", type="primary", use_container_width=True):
            try:
                upsert_review(selected["card_name"], "Ignore", chosen_notes or "Filler")
                st.success(f"'{selected['card_name']}' marcada como Ignore.")
                st.rerun()
            except Exception as e:
                st.error(f"Erro ao gravar no Supabase: {e}")

    with b_save:
        if st.button("Guardar estado", use_container_width=True):
            try:
                upsert_review(selected["card_name"], chosen_status, chosen_notes)
                st.success(f"'{selected['card_name']}' guardada como '{chosen_status}'.")
                st.rerun()
            except Exception as e:
                st.error(f"Erro ao gravar no Supabase: {e}")
