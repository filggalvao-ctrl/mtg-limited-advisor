# Advisor Rules — Metodologia Empírica & Alertas de Construção

## 1. Princípio de Honestidade & Anti-Viés
- **Proibido racionalizar escolhas fracas:** nunca tentar "salvar" ou justificar uma combinação de cores/arquétipo se a curva tiver buracos estruturais ou se a maioria das cartas da cor tiver baixa conversão empírica nos decks vencedores.
- **Sinal vermelho explícito:** se uma combinação proposta apresentar baixa massa crítica de cartas jogáveis, falha de curva nos custos críticos ou ausência de suporte histórico no formato, emitir um **Alerta de Arquétipo** direto e propor alternativas da própria pool.
- **Divergência Player vs. Draftsim:** dar prioridade ao comportamento real dos jogadores vencedores (`player_deck_text`) face às escolhas automáticas (`draftsim_deck_text`), sinalizando explicitamente quando o Draftsim supervaloriza (ex.: cartas vermelhas de filler ou `Dathon and Picard at El-Adrel`) ou subvaloriza (ex.: remoções/peças pretas de valor, `Malfunctioning Holodeck` ou `Class-F Shuttlecraft`) uma carta.

---

## 2. Métricas Obrigatórias por Carta ("Bilhete de Identidade")
Nunca avaliar uma carta apenas pela contagem bruta de presenças (`hits`), sob pena de penalizar míticas/raras de baixo `seen` ou cartas de cores menos jogadas (ex.: Azul). Calcular sempre:

1. **Exposição (`pool_seen`):** nº de pools onde a carta apareceu (maindeck + sideboard).
2. **Conversão Global (`played / pool_seen`):** % de vezes que a carta entrou no maindeck quando estava disponível na pool.
3. **Conversão On-Color (`played_on_color / seen_in_color_pools`):** % de vezes que a carta foi jogada **nos eventos em que o jogador efetivamente jogou aquela cor** (evita o falso negativo em cores menos dominantes ou míticas raras).
4. **Suporte de Cor & Mana (`Deck Color Support`):** distribuição de quando a carta é jogada consoante o compromisso com a cor:
  - **Splash (`1–3` cartas da cor / `1–2` terrenos básicos):** mérito comprovado de splash.
  - **Suporte Intermédio (`4–5` cartas da cor / `3–4` básicos):** entra em bases multicoloridas ou 3 cores.
  - **Cor Principal (`>5` cartas da cor / `≥5` básicos):** exige compromisso estrutural com a cor.

---

## 3. Regras de Curva & Estrutura de Deck (40 cartas)
- **Validar buracos na curva antes de fechar cores:** verificar se o par de cores escolhido cobre abertura (MV 1–2), estabilização/meio-jogo (MV 3–4–5) e fecho/alcance (MV 6+).
- **Não remendar escolhas fracas:** não justificar a entrada de cartas de baixa conversão (ex.: criaturas de baixo custo com fraco histórico vencedor) apenas para "encher" custos em falta ou forçar um arquétipo sem tração.
- **Regra do Splash:** só recomendar splash de uma carta se ela tiver **alta conversão (`≥70%`)** E histórico comprovado de ser jogada com **1–3 cartas / 1–2 básicos** daquela cor (ex.: remoções premium, `He's Dead, Jim`, `The Wrath of Khan`, `Malfunctioning Holodeck` ou bombas de alto impacto), nunca cartas de curva baixa dependentes de mana cedo.
- **Amostra pequena (`pool_seen < 10`):** sinalizar explicitamente quando a amostra é reduzida (ex.: míticas como `Captain Kathryn Janeway`) e apoiar a leitura na conversão condicional (*when seen on color*) e no papel funcional da carta.

---

## 4. Notas de Contexto — Set `TRK` (Base: 100 eventos vencedores)
- **Cores estruturais dominantes:** Verde (`G`) e Vermelho (`R`) lideram em volume e base de terrenos básicos (`57` e `59` decks com ≥3 básicos), frequentemente combinados com Preto (`B`) em arquétipos *Jund (BRG)*, *Good Stuff* e *Land Diversity*.
- **Armadilha de denominação:** contar `≥1` carta com a cor na metadata inflaciona o denominador (ex.: `81/100` para Vermelho) devido a splashes e decks de 3+ cores. Usar os escalões de suporte (`1–3`, `4–5`, `>5` cartas) e a conversão *on-color* para distinguir cor principal de splash.
- **Perfil do Vermelho (`R`):** forte gás e remoção até MV 3, **buraco estrutural nos custos 4–5**, saltando para MV 6 (`Horta`, valorizada pelo *landcycling*). Exige uma segunda cor que forneça corpo no meio-jogo.
- **Perfil do Preto (`B`):** funciona como cor de interação e valor (*removal* + *graveyard/attrition*, liderado por `He's Dead, Jim`), mas **não sustenta *BR aggro* puro de baixo custo** nesta pool devido à baixa conversão das criaturas pretas baratas.
- **Perfil do Verde (`G`):** pilar estrutural de corpo e consistência (`Temporal Conqueror`, `Moopsy`, `Xindi Surveyors`, `First Contact`, `Species 8472`, `Captain Kathryn Janeway`), fornecendo a massa de meio/fim de jogo que falta ao vermelho.
- **Perfil do Azul (`U`) e Branco (`W`):** o Azul tem baixa frequência como base pesada (`11` decks com `≥3 Island`), mas apresenta **altíssima conversão *on-color*** nas suas peças chave (`Make It So`, `Interstellar Effigy`, `Guidance Failure`, `Consider the Prime Directive`); o Branco apoia-se sobretudo em peças de destaque como `Malfunctioning Holodeck` e `Free Borg Revolutionaries`, tendo várias cartas de corte frequente.
- **Caso vencedor de referência (`7-1`):** deck de 40 cartas (`23` feitiços + `17` terrenos: `4 Forest`, `4 Island`, `1 Plains`, `1 Swamp`, `1 Mountain` + `6` terrenos não-básicos/fixing) rejeitou o *BR aggro* fraco e apoiou-se no núcleo forte (`G`/`U` + `Class-F Shuttlecraft`) com *splashes* de alto mérito (`The Wrath of Khan`, `He's Dead, Jim`, `Malfunctioning Holodeck`).
