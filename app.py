import streamlit as st
from supabase import create_client, Client

st.set_page_config(page_title="MTG Limited Advisor - Triage Queue", layout="wide")

# --- Nomes de colunas em advisor_card_review (ajustamos se necessário) ---
REVIEW_TABLE = "advisor_card_review"
CARD_COL = "card_name"
STATUS_COL = "review_status"
NOTES_COL = "notes"

STATUS_OPTIONS = ["Pending", "Ignore", "Investigate", "Tagged", "Revisit"]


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


@st.cache_data(ttl=60)
def load_triage_queue(min_seen: int, max_play_rate: float):
    supabase = init_supabase()

    pool_rows = fetch_all_rows(supabase, "pool_cards", "card_name, pool_id")
    deck_rows = fetch_all_rows(supabase, "deck_lists", "card_name, deck_event_id", "deck_type", "player")
    meta_rows = fetch_all_rows(supabase, "card_metadata", "card_name, mana_cost, type_line, oracle_text")
    rev_rows = fetch_all_rows(supabase, REVIEW_TABLE, "*")

    seen_by_card = {}
    for r in pool_rows:
        cname = r.get("card_name")
        pid = r.get("pool_id")
        if cname and pid is not None:
            seen_by_card.setdefault(cname, set()).add(pid)

    played_by_card = {}
    for r in deck_rows:
        cname = r.get("card_name")
        eid = r.get("deck_event_id")
        if cname and eid is not None:
            played_by_card.setdefault(cname, set()).add(eid)

    meta_by_card = {r["card_name"]: r for r in meta_rows if r.get("card_name")}
    rev_by_card = {r[CARD_COL]: r for r in rev_rows if r.get(CARD_COL)}

    items = []
    for cname, pool_ids in seen_by_card.items():
        seen = len(pool_ids)
        if seen < min_seen:
            continue
        played = len(played_by_card.get(cname, set()))
        play_rate = round((played / seen) * 100, 1) if seen > 0 else 0.0
        if play_rate > max_play_rate:
            continue

        rev = rev_by_card.get(cname, {})
        meta = meta_by_card.get(cname, {})

        items.append({
            "card_name": cname,
            "seen": seen,
            "played": played,
            "play_rate_pct": play_rate,
            "status": rev.get(STATUS_COL) or "Pending",
            "notes": rev.get(NOTES_COL) or "",
            "mana_cost": meta.get("mana_cost") or "—",
            "type_line": meta.get("type_line") or "—",
            "oracle_text": meta.get("oracle_text") or "(Sem texto em card_metadata)",
        })

    items.sort(key=lambda x: (-x["seen"], x["play_rate_pct"], x["card_name"]))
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


st.title("MTG Limited Advisor — Fila de Triagem (v1)")
st.caption("Foco rápido: despachar fillers óbvios sem perder tempo nas 336 cartas do set.")

c1, c2, c3, c4 = st.columns([1, 1, 1.3, 1.3])
with c1:
    min_seen = st.number_input("Seen mínimo", min_value=1, max_value=300, value=30, step=1)
with c2:
    max_play_rate = st.number_input("Play Rate máximo (%)", min_value=0.0, max_value=100.0, value=30.0, step=1.0)
with c3:
    status_filter = st.selectbox("Estado", ["Todos"] + STATUS_OPTIONS)
with c4:
    hide_ignored = st.checkbox("Esconder 'Ignore'", value=True)

queue = load_triage_queue(int(min_seen), float(max_play_rate))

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
            "Seen": x["seen"],
            "Played": x["played"],
            "Play Rate (%)": x["play_rate_pct"],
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
    m1, m2, m3 = st.columns(3)
    m1.metric("Seen", selected["seen"])
    m2.metric("Played", selected["played"])
    m3.metric("Play Rate", f"{selected['play_rate_pct']}%")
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
