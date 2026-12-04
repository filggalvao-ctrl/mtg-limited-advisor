# Resumo da Sessão — Taxonomia de Tags e Arquitetura do Advisor (`TRK`)

## 1. O que ficou definido para `advisor_card_tags`

Para evitar inflacionar o sistema com dezenas de etiquetas difíceis de manter, fechámos uma **taxonomia enxuta de 15 tags ativas**, organizada em **4 famílias**. A regra base é simples: *só se atribui uma tag se ela mudar uma decisão de deckbuilding, auditoria ou troca com o sideboard*.

### Família 1: Papel no Deck (`ROLE_*` — 5 tags)
* `ROLE_BOMB`: Cartas de alto impacto que vencem jogos sozinhas ou exigem resposta imediata; prioridade máxima para não ficarem no *sideboard*.
* `ROLE_REMOVAL`: Remoção direta de criaturas/ameaças ou dano/exílio letal.
* `ROLE_THREAT`: Criaturas ou fontes de pressão relevantes que sustentam o plano principal.
* `ROLE_GLUE`: Cartas consistentes que dão estabilidade, curva e *value* ao *deck*.
* `ROLE_FIXING`: Terrenos não-básicos ou cartas que procuram/produzem mana e habilitam *splash*.

### Família 2: Mecânica / Arquétipo (`MECH_*` — 5 tags)
* `MECH_LANDFALL`: Sinergia com entrada de terrenos ou diversidade de terrenos no formato.
* `MECH_COUNTERS`: Sinergia com marcadores (`+1/+1` ou genéricos) e pressão de tabuleiro.
* `MECH_GRAVEYARD`: Interação com cemitério, *surveil*, *mill* ou recorrência (ex.: *He's Dead, Jim*).
* `MECH_EXILE`: Remoção com exílio ou efeitos que exilam alvos ao morrer (ex.: *Khaaaaaaaaaaaaannn!*).
* `MECH_ARTIFACTS`: Sinergia com artefactos, fichas ou custos escaláveis com `{X}`.

### Família 3: Curva de Jogo (`STAGE_*` — 3 tags)
* `STAGE_EARLY`: Custo de mana `0–2` (estabilização e presença inicial).
* `STAGE_MID`: Custo de mana `3–4` (núcleo da curva e trocas de meio de jogo).
* `STAGE_LATE`: Custo de mana `5+` (*payoffs* pesados e fecho de jogo).

### Família 4: Base de Mana / Splash (`SPLASH_*` — 2 tags)
* `SPLASH_EASY_1PIP`: Carta com apenas 1 símbolo colorido e custo flexível (`MV >= 3`), fácil de encaixar como *splash*.
* `SPLASH_HEAVY_REQ`: Carta com 2 ou mais símbolos coloridos no custo; exige base de mana dedicada.

---

## 2. Estado Atual da Base de Dados

* **Estrutura confirmada de `public.advisor_card_tags`:** `id`, `card_name`, `tag_name`, `confidence`, `status`, `source`, `notes`, `created_at`.
* **Povoamento por camadas concluído:** A tabela foi limpa e repovoada com regras automáticas (`Auto_Meta` e `Auto_Review`), totalizando **910 registos** ativos (~3 tags por carta em média).
* **Separação de responsabilidades:**
  * **Tabelas estáveis (factos/histórico):** `card_metadata`, `trk_ratings`, `pools`, `pool_cards`, `deck_events`, `deck_lists`.
  * **Camada flexível/reversível (inteligência do advisor):** `advisor_card_review` e `advisor_card_tags`.

---

## 3. Conclusões Técnicas e Boas Práticas Alinhadas

1. **Formato longo (`carta ↔ tag`) vs colunas fixas (`tag_1, tag_2...`):**
   * Manter várias linhas por carta em `advisor_card_tags` é mais flexível e rápido para filtrar e agregar (`GROUP BY`, `COUNT`), sem limitar o número de tags por carta nem deixar colunas vazias.
   * No `app.py` (Streamlit), os nomes das tags devem ser carregados dinamicamente via `SELECT DISTINCT tag_name FROM advisor_card_tags` para não ser necessário decorar nomes.
2. **Consulta única em vez de pesquisas carta a carta:**
   * Quando o *advisor* analisar uma *pool*, o *deck* pretendido e a sugestão do Draftsim, deve fazer **uma única query com `JOIN`** cruzando `pool_cards` / `deck_lists`, `card_metadata`, `trk_ratings`, `advisor_card_review` e `advisor_card_tags` (agrupando as tags por carta), avaliando tudo em memória.
3. **Evolução futura para múltiplos sets:**
   * Embora o esquema atual ligue as tabelas por `card_name`, para futuros sets convém introduzir/padronizar `set_code` e `card_id` estável para isolar edições sem apagar históricos nem renomear tabelas manualmente.

---

## 4. Próximos Passos (quando retomares)

1. **Afinar ruído nas tags automáticas (opcional):** rever se `ROLE_THREAT`, `SPLASH_EASY_1PIP` ou `MECH_ARTIFACTS` apanharam cartas em excesso e ajustar os filtros.
2. **Query unificada do Advisor:** montar o `SELECT` único que junta *pool*, *maindeck* pretendido, sugestão do Draftsim, metadados, *ratings*, *review* e *tags*.
3. **Motor de auditoria e trocas (`app.py`):** detetar o plano/arquétipo do *deck*, sinalizar cartas `Ignore` ou falhas de curva/remoção, e sugerir trocas concretas do *sideboard*.