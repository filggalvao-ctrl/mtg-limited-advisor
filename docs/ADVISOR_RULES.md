# Advisor Rules — Metodologia Empírica & Alertas de Construção

## 1. Princípio de Honestidade & Anti-Viés
- **Proibido racionalizar escolhas fracas:** nunca tentar "salvar" ou justificar uma combinação de cores/arquétipo se a curva tiver buracos estruturais ou se a maioria das cartas da cor tiver baixa conversão empírica nos decks vencedores.
- **Sinal vermelho explícito:** se uma combinação proposta apresentar baixa massa crítica de cartas jogáveis, falha de curva nos custos críticos ou ausência de suporte histórico no formato, emitir um **Alerta de Arquétipo** direto e propor alternativas da própria pool.
- **Divergência Player vs. Draftsim:** dar prioridade ao comportamento real dos jogadores vencedores (`player_deck_text`) face às escolhas automáticas (`draftsim_deck_text`), sinalizando explicitamente quando o Draftsim supervaloriza (ex.: cartas vermelhas de filler, `Gaseous Anomaly`, `Culber and Stamets, Star-Crossed`, `Photosynthetic Physician` ou `Dathon and Picard at El-Adrel`) ou subvaloriza (ex.: remoções/peças pretas de valor, `Sickbay`, `Gowron, Eager for Battle`, `Qo'noS`, `U.S.S. Reliant, From Hell's Heart`, `Malfunctioning Holodeck` ou `Class-F Shuttlecraft`) uma carta.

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

## 3. Regras de Curva, Estrutura (40 Cartas) & Papel das Cartas
- **Validar buracos na curva antes de fechar cores:** verificar se o par de cores escolhido cobre abertura (MV 1–2), estabilização/meio-jogo (MV 3–4–5) e fecho/alcance (MV 6+).
- **Priorizar foco de 2 cores e 40 cartas quando houver massa crítica forte:** quando um par de cores (como `BR` com remoções + ameaças/apoios de alta conversão, ex.: `Sickbay`, `Gowron, Eager for Battle`, `Qo'noS`) oferece um plano coeso, fechar em 40 cartas com base de mana contida tende a superar esticar para 3 cores apenas para acomodar cartas soltas de outra cor.
- **Não remendar escolhas fracas:** não justificar a entrada de cartas de baixa conversão (ex.: criaturas de baixo custo com fraco histórico vencedor) apenas para "encher" custos em falta ou forçar um arquétipo sem tração.
- **Distinguir "bomba de mesa" de "remoção / interação":**
  - **Bombas de mesa / geradores recorrentes:** cartas como `D-7 Battle Cruiser` (`{1}{R}`, gerador de fichas `2/1` *Klingon Warrior* com *haste* em `3+` e corpo `3/3` *Flying* em `8+`) combinam impacto alto e facilidade de *splash*.
  - **Remoções e interações de alta conversão:** cartas como `Plasma Cascade` e `Khaaaaaaaaaaaannn!` justificam taxas elevadas pelo papel de remoção/interação — não devem ser classificadas como "bombas" apenas pela % de conversão.
  - **Sealed vs. Draft:** em Sealed, a posse da pool completa facilita montar interações e motores específicos e faz variar a quantidade necessária/disponível de remoções face ao Draft.
- **Regra do Splash:** só recomendar splash de uma carta se ela tiver **alta conversão (`≥70%`)** E histórico comprovado de ser jogada com **1–3 cartas / 1–2 básicos** daquela cor (ex.: remoções premium, `D-7 Battle Cruiser`, `He's Dead, Jim`, `The Wrath of Khan`, `Malfunctioning Holodeck` ou bombas de alto impacto), nunca cartas de curva baixa dependentes de mana cedo.
- **Amostra pequena (`pool_seen < 10`):** sinalizar explicitamente quando a amostra é reduzida (ex.: míticas ou peças de nicho como `Captain Kathryn Janeway` ou `U.S.S. Reliant, From Hell's Heart`) e apoiar a leitura na conversão condicional (*when seen on color*) e no papel funcional da carta.

---

## 4. Motores Sinérgicos & Regras Específicas de Interação
- **Motores de cemitério + conversão de fichas (`BG` / *graveyard payoff*):** em pools de Sealed com *mill*/seleção de cemitério (`First Contact`, `Pattern Buffer Preservation`, `Cybernetic Specialist`), recuperação/reanimação (`Stray from History`, `U.S.S. Reliant, From Hell's Heart`) e conversão/geração de fichas (`Holo-Engineer`, `Cleveland Booker, Empath`, `In the Pale Moonlight`), o advisor deve reconhecer o valor do plano sinérgico quando bem apoiado na curva e na base de mana — mesmo que deixe bombas de outra cor no sideboard.
- **Leitura exata de `Holo-Engineer` + `Cleveland Booker, Empath`:**
  - `Holo-Engineer` não é lendário (permite múltiplas cópias em jogo) e substitui a criação de fichas por *"that many 3/3 colorless Illusion artifact creature tokens"*. Ter duas cópias em jogo dá redundância, mais corpos `3/3` e mais gatilhos de entrada, **sem somar ou multiplicar** a quantidade de fichas geradas pelo efeito de substituição em si.
  - `Cleveland Booker, Empath` cria fichas `2/2` *Worm* que não bloqueiam no *Landfall* (convertidas em `3/3` *Illusion* quando `Holo-Engineer` substitui a criação) e oferece `{8}` para `+2/+0` em todas as criaturas até ao fim do turno.
  - Interações como *Beam me up* em `Pattern Buffer Preservation` (devolvendo criatura para a mão a partir do cemitério, ajudando também a gerir *finality counters* e reciclar peças) e `In the Pale Moonlight` (capítulos I–III) completam o ciclo quando a pool fornece o suporte.

---

## 5. Notas de Contexto — Set `TRK` (Base: 100 eventos vencedores)
- **Cores estruturais dominantes:** Verde (`G`) e Vermelho (`R`) lideram em volume e base de terrenos básicos, frequentemente combinados com Preto (`B`) em arquétipos *Jund (BRG)*, *Good Stuff*, *Land Diversity* e *BG* sinérgico/cemitério.
- **Armadilha de denominação:** contar `≥1` carta com a cor na metadata inflaciona o denominador devido a splashes e decks de 3+ cores. Usar os escalões de suporte (`1–3`, `4–5`, `>5` cartas) e a conversão *on-color* para distinguir cor principal de splash.
- **Perfil do Vermelho (`R`):** forte gás e remoção até MV 3, com atenção ao equilíbrio de custos médios e ao papel distinto entre remoções (`Plasma Cascade`, `Khaaaaaaaaaaaannn!`) e geradores/ameaças (`D-7 Battle Cruiser`, `Horta`).
- **Perfil do Preto (`B`):** funciona como cor de interação, *graveyard* e valor (*removal* + recursão/atrito), podendo sustentar tanto bases mistas como planos focados de 2 cores (`BR` ou `BG`) quando o pool o suporta.
- **Perfil do Verde (`G`):** pilar estrutural de corpo, aceleração/*fixing* e consistência (`Temporal Conqueror`, `Moopsy`, `Xenobotanist`, `First Contact`, `Species 8472`, `Cold-Blooded Crew`).
- **Perfil do Azul (`U`) e Branco (`W`):** o Azul tem menor frequência como base pesada, mas apresenta forte conversão *on-color* nas suas peças chave; o Branco apoia-se em peças de destaque e cortes seletivos, devendo evitar *splashes* sem base ou ganho claro.
- **Casos vencedores de referência:** tanto bases limpas de 2 cores em 40 cartas (`BR` 7-0 e `BG` 7-0 de cemitério/fichas) como construções híbridas bem calibradas (`7-1`) mostram que consistência de plano e curva superam opções genéricas de 3+ cores quando o Draftsim força cores ou *fillers* sem retorno real.
