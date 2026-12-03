# Contexto do Projeto — MTG Limited Advisor (`mtg-limited-advisor`)

## Objetivo Atual
- Manter `app_event_capture.py` intacto para captura de eventos e desenvolver `app.py` (hospedado no Streamlit Cloud via GitHub) como **Fila de Triagem (*Triage Queue*)** para rever cartas, marcar *fillers* (`Ignore`) e guardar estados/notas no Supabase.
- Evitar decisões erradas baseadas apenas no *Play Rate* global, cruzando com a taxa de jogo dentro dos *decks* do jogador (`deck_type = 'player'`) que usam a cor da carta.

## Arquitetura e Ligação ao Supabase
- **Credenciais:** Lidas via `st.secrets` (`SUPABASE_URL` e `SUPABASE_KEY`).
- **Tabelas principais envolvidas:**
  - `deck_events`: eventos ligados a `pool_id`.
  - `pool_cards`: cartas presentes em cada `pool_id`.
  - `deck_lists`: listas de cartas por `deck_event_id`, `deck_type` (`'player'`, `'draftsim'`, etc.), `card_name` e `quantity` (nota: a coluna de quantidade chama-se `quantity`, não `qty` nem `count`).
  - `card_metadata`: metadados das cartas (`mana_cost`, `type_line`, `oracle_text`, cores / identidade de cor).
  - `advisor_card_review`: persistência das revisões (`card_name`, `review_status`, `notes`).
  - `advisor_card_tags`: tabela auxiliar de tags.

## Permissões e Resoluções Já Aplicadas no Supabase
- As tabelas necessárias estão expostas na Data API.
- Foram aplicadas permissões na sequência e nas tabelas para evitar o erro `42501` (`permission denied for sequence advisor_card_review_id_seq`) ao gravar revisões:
  ```sql
  GRANT USAGE, SELECT ON SEQUENCE public.advisor_card_review_id_seq TO anon, authenticated;
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.advisor_card_review TO anon, authenticated;
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.advisor_card_tags TO anon, authenticated;
