# Estudo B — Marcenaria paramétrica em mm (Esquadro × furniture-designer)

Contexto de uso: vídeos de interiores/construção em Remotion + three.js. Objetivo: absorver
**regras e arquitetura**, não código. Nenhum trecho de código foi copiado; números abaixo são
fatos de marcenaria/defaults citados com a origem (arquivo do repositório). Leitura estática:
nenhum código clonado foi executado, instalado ou testado.

## 1. Licenças (lidas integralmente)

| Repo | Licença | Titular (como consta) | Consequência prática |
|---|---|---|---|
| joaoli13/Esquadro | MIT | Copyright (c) 2026 joaoli13 (`LICENSE`) | Uso/cópia/modificação permitidos mantendo aviso de copyright + permissão; sem garantia |
| Manwe-777/furniture-designer | MIT | Copyright (c) 2026 Manwë (`LICENSE`) | Idem |

Mesmo com MIT permissivo, este estudo **não reproduz código** — só regras, fórmulas descritas
em palavras e constantes de marcenaria. Se um dia código for reaproveitado, o aviso MIT dos
dois precisa acompanhar.

## 2. Inventário de leitura integral

Método: clone raso só para leitura de texto, arquivo a arquivo, do início ao fim (incl.
continuação quando a leitura foi truncada). Sem execução.

### 2.1 Esquadro — integral, 13/13 arquivos de texto do repo

`README.md`, `LICENSE`, `.gitignore`, `package.json`, `index.html` (UI+CSS),
`engine.js` (motor), `viewer.js` (three.js), `app.js` (estado/IA/painéis),
`tests/presets.test.js`, `tests/fuzz.test.js`, `tests/faixas.test.js`,
`tests/portas.test.js`, `tests/geometria.test.js`.

### 2.2 furniture-designer — integral no escopo pedido (README + core + LICENSE)

`README.md`, `LICENSE`, `package.json` (contexto) e **todos os 35 arquivos de `src/core/`**:
`types.ts`, `defaults.ts`, `geom.ts`, `ids.ts`, `bom.ts`, `hardware.ts`, `materials.ts`,
`holes.ts`, `joints.ts`, `jig.ts`, `design.test.ts`, `banding.test.ts`,
`materials.test.ts`, `panelMaterials.test.ts`, `supplied.test.ts`, `holes.test.ts`,
`joints.test.ts`, `jig.test.ts`; `build/` (`span.ts`, `buildCabinet.ts`,
`buildCabinet.test.ts`, `buildDesign.ts`, `buildDrawer.ts`, `buildWorktop.ts`,
`buildWorktop.test.ts`); `nest/` (`types.ts`, `guillotine.ts`, `optimize.ts`,
`nest.test.ts`, `quality.test.ts`); `io/` (`csv.ts`, `cutOrder.ts`, `cutOrder.test.ts`,
`project.ts`, `xlsx.ts`).

### 2.3 Parcial / motivo (o que NÃO foi lido)

- furniture-designer: `src/ui/**`, `src/state/**`, `src/main.tsx`, `index.html`,
  `docs/screenshot.jpg`, `.github/workflows/ci.yml`, `tsconfig.json`, `vite.config.ts`,
  `package-lock.json`, `.gitignore` — **fora do escopo** (README+core+LICENSE). Efeito:
  explosão/abertura/cotas do furniture só são conhecidas pelo que o README afirma
  ("3D view orbits, explodes, and selects any part"); a implementação visual dele não foi
  auditada. O core, que é onde mora a geometria, foi lido inteiro.
- Nenhum teste foi executado (leitura estática por instrução); afirmações de teste são as
  que os arquivos de teste declaram, não resultados observados.

## 3. Arquitetura comum: spec → motor puro → painéis (a lição central)

Os dois convergem para o mesmo desenho, e é ele que serve para vídeo:

1. **Spec declarativa em mm**, editável à mão, sem geometria embutida.
   - Esquadro: objeto de parâmetros (`familia`, W/H/D, espessuras, colunas com faixas);
     a IA só produz essa spec a partir de foto/texto, "todo o resto é determinístico"
     (README, seção "Como a IA entra"; `engine.js: normalize`).
   - furniture: `Design` = materiais + cabinets + worktops + settings, com árvore de
     subdivisão interna (`types.ts`); README resume: `buildDesign(design) → Part[]`.
2. **Motor puro, sem framework/render**: função determinística spec → lista plana de
   painéis posicionados no mundo (caixa min/max ou pos+size), cada um com papel, material,
   espessura, dimensões de corte, eixo da espessura e do comprimento/veio, fita de borda.
   - Esquadro: `engine.js` (UMD, roda em browser e Node; testes chamam direto).
   - furniture: `src/core/` em TypeScript puro, "no React and no three.js" (README;
     `types.ts` cabeçalho). Geometria calculada **uma vez**; 3D, lista de corte e nesting
     são só vistas da mesma lista — nunca discordam entre si.
3. **Vistas derivadas, nunca fonte de verdade**: viewer 3D, lista de corte/BOM, plano de
   corte (nesting guilhotina), furação, ferragens, custo, exportações — tudo função da
   lista de painéis.
4. **Normalização/clamp na entrada** (Esquadro) × **warnings na saída** (furniture):
   - Esquadro `normalize` arredonda, limita faixas e **conserta** spec inválida (corta
     colunas/faixas que não cabem, desliga gaveta se a profundidade não comporta) — a spec
     normalizada é idempotente (testado em `tests/portas.test.js`/`faixas.test.js`).
   - furniture emite `warnings` e pula painel impossível (dimensão ≤ 0, split que não
     cabe, gaveta sem espaço) em vez de gerar geometria absurda (`buildCabinet.ts`,
     `buildDrawer.ts`). Para vídeo, o modelo Esquadro (sempre gera algo válido) é mais
     seguro; o furniture é mais honesto para marcenaria real. Combinar: clamp + warning
     registrado.
5. **IDs estáveis** por papel/contador, para seleção sobreviver a rebuild
   (furniture `Part.id`/`nodeId`; Esquadro `p{n}` + número da linha de corte).

### 3.1 Eixos e unidades (convenção absorvível)

- Tudo em **mm**; x = largura, y = altura, z = profundidade, **frente em +z**
  (Esquadro README + cabeçalho de `engine.js`; furniture `types.ts`: Y-up, frente z=D).
- Diferença de origem: Esquadro centra x/z em 0 (min negativo) e y a partir do chão;
  furniture usa canto inferior-esquerdo-traseiro como origem local do móvel
  (x∈[0,W], y∈[0,H], z∈[0,D]) e aplica transform (translação + rotY múltiplo de 90°)
  para o mundo (`geom.ts: applyTransform`, eixos giram junto — `rotateAxis`).
  Para Remotion/three.js, origem no canto + transform por móvel compõe melhor com
  vários móveis numa cena; centro em 0 facilita enquadrar um móvel só.
- Arredondamento: furniture mantém 0,01 mm internamente e 0,1 mm na lista de corte
  (evita linhas duplicadas por poeira de float — `geom.ts`, `bom.ts`); Esquadro trabalha
  em mm inteiro na spec e distribui resto de arredondamento na última faixa/coluna para a
  soma fechar exata (`engine.js: distribuir/normFaixas`; furniture `build/span.ts` faz o
  mesmo: último filho flex absorve o drift).

## 4. Tipos de móvel / spec

### 4.1 Esquadro — duas famílias fechadas

- `armario`: caixaria (laterais, base, tampo, fundo em rasgo, divisórias) com **colunas**
  (peso relativo 0,4–3, máx. 6, vão mínimo 150 mm) e cada coluna é lista de **faixas**
  de cima para baixo: `gaveta | porta | vao`, altura como fração, nº de prateleiras,
  folhas de porta (0=auto/1/2) e lado da dobradiça (README "O motor, em resumo";
  `engine.js: normFaixas`). Faixas em qualquer ordem e alturas diferentes por gaveta.
  Base: rodapé / pés / nenhuma. Presets: aparador, estante, criado-mudo, rack, cômoda,
  mesa lateral, banco, mesa de jantar (README; `engine.js: PRESETS`).
- `mesa`: tampo sobre 4 pés (tiras coladas, 2–3 camadas) ou painéis laterais, com saia,
  travessas e prateleira inferior opcional (recorte nos 4 cantos quando há pés).
- Limites da spec (`engine.js: normalize`): W 250–3000 (mesa 300–3000), D 200–1000
  (mesa 250–1000), H 200–2400; espessura só 15/18/25 (encaixa no valor mais próximo);
  tampo idem (default 25 na mesa); até 8 faixas/coluna, até 8 prateleiras/faixa.
- Extras de entrada: foto→spec via IA com homografia para corrigir perspectiva das
  colunas (`colunasPorGeometria`: fração de coluna válida só entre 0,08 e 0,85; pontos
  incoerentes → volta à leitura visual) e conferência desenho×foto (README; `app.js`).
  Para vídeo: a ideia "spec pequena e validável que uma IA/roteiro preenche" é o ponto,
  não a foto em si.

### 4.2 furniture-designer — composição aberta

- `Design` = vários **cabinets** + **worktops** posicionados (transform rotY 0/90/180/270),
  materiais próprios (espessura, chapa, preço, veio, "supplied" = comprado pronto, fora do
  nesting mas dentro da lista), settings (serra, refilo, preços de ferragem, fixação).
- Cabinet: W/H/D externos, material da caixaria com **override por face** (tampo/base/
  laterais com material e espessura próprios que fluem para todas as medidas dependentes),
  estilo de caixaria, estilo de fundo, rodapé (plinth) opcional, faces **omitidas** para
  módulos vizinhos compartilharem um painel só, grade de furos 32 mm opcional, fita de
  borda (espessura + compensação) — `types.ts: Cabinet`.
- Interior é **árvore recursiva**: `split` vertical/horizontal com divisória de espessura
  própria e filhos com tamanho `fixed` (mm exato) ou `flex` (peso do resto) — "coluna de
  400 exatos, resto preenche" sobrevive a resize (`build/span.ts`); folha `cell` com
  conteúdo `empty | shelves | drawers | door`. Sem limite estrutural de colunas/faixas
  (limite é caber: warning se não couber).
- Worktop retangular ou **em L como dois retângulos** encostados (nunca peça em L: desperdiça
  chapa e serra guilhotina não corta; escolha de qual perna fica com o quadrado do canto
  via `seam`) — `build/buildWorktop.ts`. Exemplo embutido: mesa em L com dois pedestais
  (gavetas + prateleiras) — `defaults.ts: lDeskDesign`.
- Defaults: materiais MDF 18/15/12/6, chapa 2440×1220, serra 3, refilo 10
  (`defaults.ts`). (Esquadro usa padrão BR 2750×1840 — ver §7.)

**Síntese p/ vídeo:** spec do Esquadro (famílias + faixas) gera móvel reconhecível com
poucos parâmetros — ideal para roteiro/cena. Árvore fixed/flex + módulos do furniture é o
que permite cozinha/guarda-roupa composto e medidas exatas de nicho. Desenho recomendado:
spec enxuta tipo Esquadro por móvel + composição de móveis com transform tipo furniture.

## 5. Regras de construção absorvidas (citadas)

### 5.1 Caixaria: quem passa por cima de quem

- furniture tem dois estilos explícitos (`types.ts: CarcassStyle`, `buildCabinet.ts`):
  `sides-full` (laterais altura total, tampo/base entre elas) e `topbottom-full`
  (tampo/base largura total, laterais entre eles). O interior resultante é o mesmo;
  mudam as dimensões de corte. Esquadro usa uma variante própria: tampo **sobreposto**
  cobrindo W×D inteiros (com balanço opcional), laterais entre base e tampo, base entre
  laterais (`engine.js: buildArmario`).
- Regra geral: interior = externo − espessuras reais de cada face (com override por face,
  face omitida contribui 0 e o interior corre até a fronteira do módulo) — furniture
  `buildCabinet.ts`; testes em `panelMaterials.test.ts`/`buildCabinet.test.ts`.
- Painéis entre faixas (Esquadro): entre duas faixas que não sejam gaveta×gaveta entra
  prateleira fixa; posição desconta 6 mm sob gaveta / 4 mm sobre gaveta / meia espessura
  nos demais casos, para a frente não colidir (`engine.js: buildArmario`).

### 5.2 Espessuras

- Esquadro: estrutura e tampo em 15/18/25; frente de porta/gaveta = espessura da
  estrutura; caixa de gaveta em 15 fixo; fundo 6. Aviso na UI: MDF 15/18 varia ~0,5 mm
  reais (`app.js` notas de montagem).
- furniture: espessura vem do **material de cada painel** (defaults 18/15/12/6; caixa de
  gaveta 12, fundo de gaveta/fundo do móvel 6 — `defaults.ts: drawersContent/newCabinet`).
  Nada de espessura global: cada medida dependente usa a espessura real da face.
- Fita de borda: Esquadro largura 22 mm (T≤18) ou 35 mm (T=25), +10% de perda na lista
  (`engine.js: fitaLargura/resumo`). furniture: fita de 1 mm default com **compensação**
  opcional — corta menor para terminar no nominal; material "supplied" nunca é encolhido;
  e alerta que, se a loja aplica fita sobre a medida dada, compensar aqui erra tudo por
  1 espessura de fita (`buildCabinet.ts: PartCollector`, `io/cutOrder.ts`).

### 5.3 Folgas (gaps) — números que fazem a frente não bater

- **3 mm** é o gap padrão dos dois: Esquadro `GAP=3` entre frentes sobrepostas
  (porta/gaveta desconta GAP/2 de cada lado; entre duas folhas, GAP inteiro);
  furniture default `gap: 3` em gavetas e porta (`defaults.ts`, `types.ts`).
- Porta furniture é **inset** (dentro do vão, gap dos 4 lados, frente rente à caixaria);
  porta Esquadro é **sobreposta** (cobre a frente da coluna, inclusive meia divisória nas
  colunas internas: frente vai do meio da divisória ao meio da seguinte). Visualmente são
  móveis diferentes — escolher por cena e ser consistente.
- Prateleira móvel Esquadro: 1 mm de folga lateral de cada lado (fixa: 0); profundidade =
  profundidade da caixaria − 22 mm. furniture: prateleira ocupa a célula inteira com
  `setback` frontal configurável (default 0).
- Gaveta: ver §5.5. Fundo: ver §5.6.

### 5.4 Dobradiça / porta

- Esquadro: caneco Ø35 × 12,5 de profundidade, centro a **22,5 mm** da borda da folha;
  quantidade por altura da folha: ≤900→2, ≤1500→3, ≤2000→4, acima→5; primeira/última a
  `min(100, altura/4)` das extremidades, demais equidistantes (`engine.js: buildArmario`).
- Folhas: automático 2 se a frente da coluna > 520 mm, senão 1; forçar 2 em frente
  < 300 mm cai para 1; folha única > 640 mm gera aviso de empenamento (>~600 tende a
  empenar). Lado default: coluna única/extrema esquerda→esq, extrema direita→dir.
- furniture: porta é conteúdo de célula, 1 folha, dobradiça esq/dir declarada, sem furação
  de caneco no core; ferragem conta 2 dobradiças, 3 se o **móvel** > 900 de altura
  (`hardware.ts`) — regra mais fraca que a do Esquadro (altura da folha). Para vídeo,
  usar a tabela do Esquadro.
- Abertura (viewer Esquadro): pivô na borda da folha, na face frontal; rotação máxima
  **104°**, sinal conforme lado (`viewer.js: apply`). Puxador barra 160 mm (furos a
  ±64), a 35 mm da borda de abertura; altura: 100 abaixo do topo, centro se folha
  < 300, limitado a ~1050 do chão em folha alta (`engine.js`).

### 5.5 Gaveta

- Esquadro (caixa): corrediça telescópica 45 mm; comprimento da corrediça = profundidade
  útil − 50, arredondado **para baixo** ao múltiplo de 50, entre 150 e 550
  (`slideLen`). Caixa: laterais 15, recuo de 13 mm de cada lado do vão (espaço da
  corrediça), fundo 6 encaixado com 9 mm de sobreposição, traseira 12 mais baixa que a
  lateral; altura da caixa = frente − `max(18,T+4)` embaixo − `max(28,T+10)` em cima,
  mínimo 50 — daí a altura mínima de faixa de gaveta. Curso de abertura no viewer:
  **70% do comprimento da corrediça** (`engine.js`, `viewer.js`).
- furniture (caixa): folga de corrediça **12,7 mm por lado** (padrão corrediça de
  esferas), caixa 30 mais baixa que a frente e centrada atrás dela, fundo da caixa para
  **abaixo** da caixa (não encaixado), profundidade = célula − frente − 10 de folga
  traseira; alturas de frente fixed/flex com gap entre elas (`build/buildDrawer.ts`,
  `defaults.ts`). Aviso se frente ≤ redução ou caixa sem espaço após folgas.
- Os dois concordam no essencial: caixa mais estreita que o vão pela corrediça dos dois
  lados, mais baixa que a frente, e para antes do fundo. Para vídeo, 12,7–13/lado,
  redução de altura ~30, abertura 70% do curso.

### 5.6 Fundo, prateleira e sistema 32

- Fundo Esquadro: 6 mm em **rasgo** 6,5×8 a 15 mm da borda traseira, entrando 8 mm em
  laterais/divisórias/base/tampo (peça maior que o vão interno). furniture tem 4 estilos
  (`types.ts: BackStyle`, `buildCabinet.ts`): `none`; `overlay` (cobre a traseira inteira
  e empurra a caixaria para frente pela espessura do fundo); `inset` (exato no vão);
  `rebate` (vão + profundidade do rasgo de cada lado, default rasgo 9, fundo 6).
  Em todos, o interior perde a espessura do fundo em profundidade (prateleira para nele).
- Sistema 32 (os dois): pinos Ø5, passo 32, fileira a **37 mm da borda frontal**.
  Esquadro: segunda fileira a 58 mm do fundo (da face interna traseira), furos só ±2
  passos ao redor das prateleiras atuais, profundidade `min(12, T−3)`, prateleira
  encaixada no passo de 32 a partir da base da faixa, máx. de prateleiras por altura
  livre (vãos ≥ ~100). furniture: grade completa do painel a partir de um **datum comum**
  (piso interno da caixaria, origem default 32 acima dele), fileiras a 37 da frente e 37
  de trás, profundidade 12; prateleira móvel **encaixa (snap) no furo** mais próximo sem
  repetir furo nem sair do vão; fixa não encaixa (`types.ts: HoleGrid`,
  `buildCabinet.ts: addShelves`, `holes.ts`). Lição: datum único = prateleiras de
  colunas vizinhas alinham; é o que se vê em vídeo.
- Furo no topo da prateleira (capturar no pino): centro na meia-espessura, parede mínima
  3 mm de cada lado ou estoura; e a prateleira desce meia espessura em relação ao desenho
  (furniture `holes.ts`/`jig.ts` — detalhe de oficina, irrelevante p/ vídeo, mas explica
  desalinhamento se modelado errado).

### 5.7 Fixação da caixaria / cavilhas

- Esquadro deriva cavilhas 8×30 da geometria: todo encontro face×topo entre painéis
  fixos ganha furos (12 na face, até 18 na borda), margem 37 (ou 50 em junta leve
  tampo×saia), espaçamento ~128 (230 leve), 1 furo se encontro < 70, mínimo de encontro
  40×12 (`engine.js: autoDowels`). Fita de borda também é derivada: borda exposta
  (cobertura < 60% por vizinho) recebe fita; frente sempre nas 4 bordas; traseira e
  base no chão não (`autoFita`).
- furniture usa confirmat 7×50 (folga Ø7, piloto Ø5, cabeça Ø10×2, recuo 50 das bordas,
  1 a cada 200, mínimo 2/junta — `types.ts: DEFAULT_JOINT_FIXING`), furo descoberto por
  busca geométrica "topo de painel encostando em face de outro" (segue o estilo de
  caixaria de graça), com tolerância = (espessura do topo − piloto)/2, alcance do parafuso
  e alerta de colisão com furo de pino (`joints.ts`). Contagem de ferragem: fixações por
  comprimento de junta + perímetro do fundo a cada 150 (`hardware.ts`).
- Para vídeo: o que importa é a **derivação automática a partir da geometria** (fita,
  cavilha, ferragem) — nenhum dos dois pede isso na spec.

### 5.8 Base / rodapé / pés / mesa

- Esquadro armário: rodapé recuado 40 da frente + travessa traseira; pés 2T×2T recuados
  20 das laterais; altura de base 40–200 (rodapé, default 70) / 80–300 (pés, default
  120), desligada se o móvel é baixo demais. Mesa: saia 40–220 (default 80), balanço do
  tampo 0–150 limitado a D/4 e W/6, prateleira inferior a partir de 90 do chão.
- furniture: plinth com altura + setback frontal, 4 travessas (laterais correm até o
  setback), altura do móvel **inclui** o plinth (`buildCabinet.ts`).

## 6. Cotas, vista explodida, abertura (viewer)

Fonte: Esquadro `viewer.js`+`index.html` (furniture: só afirmação do README, ver §2.3).

- **Cotas**: só as 3 externas (L×A×P) — linha com ticks fora do móvel (offset 7% da maior
  dimensão), rótulo HTML projetado da posição 3D a cada frame, some quando explode
  (>2%) ou desligada. Sem cotas internas/de peça no 3D (medida de peça aparece ao tocar:
  L×W×T, fita, nº de furos). Para vídeo didático, cota externa animada + cota de vão
  teriam de ser acrescentadas — o padrão linha+tick+rótulo projetado é o absorvível.
- **Explodida**: cada painel desloca proporcionalmente à distância do centro do móvel
  (fatores 0,75 x / 1,0 y / 0,9 z) + frentes ganham +0,3·D em z para saírem na frente;
  parâmetro contínuo 0–1 (slider). Simples e legível; não é explosão por ordem de
  montagem. Combinável com abertura no mesmo `apply()` — em vídeo, sequenciar
  (abrir → explodir) lê melhor que simultâneo.
- **Abertura**: parâmetro contínuo 0–1 único para todas as portas (104°) e gavetas
  (70% da corrediça) ao mesmo tempo. Para vídeo, abertura por item com stagger é
  evolução natural; pivô/curso já vêm do motor (`anim` por painel), não do viewer.
- **Vistas**: perspectiva/frente/lado/topo com enquadramento iterativo por projeção dos
  cantos (limites 0,88 x / 0,62 y do NDC), câmera FOV 32, tween 420 ms easeInOut.
  Raio-X: não-selecionados a 20% de opacidade sem depthWrite. Textura procedural em
  canvas com veio orientado pelo eixo de comprimento e escala física (tile = 700 mm),
  UV por posição no mundo (veio contínuo entre painéis) — truque barato e eficaz.
- Seleção por raycast ignorando painéis transparentes em raio-X; arestas (EdgesGeometry)
  em todos os painéis para leitura de caixaria.

## 7. Plano de corte / nesting (relevante p/ cena de chapa)

- Os dois: **guilhotina** (corte de ponta a ponta, como serra de painel), por espessura/
  material separados, serra (kerf) 3 e refilo 10 defaults, veio impede girar peça.
- Esquadro: chapas BR 2750×1840 (padrão), 2440×1850, 2440×1220, 2750×1830; testa
  3 heurísticas de encaixe × 6 regras de split × 4 ordenações e fica com menos chapas
  (desempate: maior sobra livre) — `engine.js: nest/pack`.
- furniture: chapa vem do material (default 2440×1220); 5 ordenações × 3 heurísticas ×
  4 splits × merge de sobras, depois **descida** tentando 1 chapa a menos até um piso
  provado (área ou conjunto de peças que pairwise não dividem chapa — `conflictFloor`),
  com seed fixa (mesmo projeto → mesmo plano) e verificação de que o layout é separável
  por guilhotina; reporta utilização e "quanto precisaria para economizar 1 chapa"
  (`nest/optimize.ts`, `nest/guillotine.ts`). Kerf só é consumido onde há corte (peça que
  preenche exato o retângulo livre não paga kerf).
- Mínimos de loja (furniture `io/cutOrder.ts`, regras da loja citada no arquivo): peça
  < 70 não corta na máquina; peça com fita < 150 não fitada na máquina; um formato de
  fita por peça. Úteis como limites de sanidade em spec gerada.

## 8. Limites e lacunas (o que nenhum dos dois faz)

- Só painéis retangulares ortogonais: sem curva, chanfro, porta de correr, vidro, metal,
  dobradiça oculta modelada, corrediça modelada (só folga/curso), puxador cava sem
  geometria (Esquadro) / sem puxador geométrico (furniture core). Esquadro declara isso
  no prompt da IA e aproxima (`app.js: REGRAS`).
- Sem estrutura/resistência: vão máximo de prateleira, flecha, carga, tombamento não são
  calculados (só avisos pontuais: folha > 600 empena; conferir antes de cortar — README).
- Esquadro: 1 móvel por projeto, famílias fechadas, espessuras fechadas, colunas só
  verticais com faixas (sem subdivisão aninhada), fundo sempre em rasgo, porta sempre
  sobreposta, gaveta sempre telescópica. Foto sem escala = estimativa (README).
- furniture: porta sempre inset 1 folha sem caneco; sem pés (só plinth); sem tampo
  sobreposto com balanço (worktop separado compensa); transform só rotY múltiplo de 90;
  validação de projeto importado é rasa de propósito (`io/project.ts`); gabaritos de
  furação (jigs OpenSCAD/FreeCAD, `jig.ts`) são oficina pura — fora de vídeo, mas a
  lógica "um datum, um gabarito" é a mesma do sistema 32.
- Testes declarados: Esquadro fuzz 400 specs + 500 de faixas (sem colisão entre painéis,
  furos dentro da peça, nesting sem sobreposição nem peça perdida, homografia recupera
  largura com ruído de 1%); furniture 128 testes (README) cobrindo medidas exatas por
  estilo de caixaria/fundo, nesting, furação, juntas, gabaritos. Invariantes absorvíveis
  para o nosso motor: soma das subdivisões fecha exata; nenhum painel com dimensão ≤ 0;
  painéis não colidem (exceto encaixes declarados); frente = vão − gaps.

## 9. Tradução para Remotion + three.js (recomendações)

1. Motor puro em TS fora do Remotion: `spec → Part[]` (box em mm, papel, material,
   `anim` de porta/gaveta com pivô/curso). Remotion só interpola parâmetros
   (`open`, `explode`, câmera) por frame — determinístico, sem estado.
2. Spec por móvel no espírito Esquadro (família + colunas/faixas + presets) para roteiro
   rápido; composição de cena no espírito furniture (vários móveis, transform, material
   por face, face omitida p/ módulo vizinho).
3. Constantes a adotar já: gap 3; corrediça 12,7/lado e curso 70%; porta 104°, caneco
   22,5 da borda, tabela de dobradiças por altura; sistema 32 com datum único e fileira
   a 37; fundo 6 em rasgo; prateleira móvel com 1+1 de folga e −22 de profundidade;
   espessuras 15/18/25 (+6 fundo, 12 caixa de gaveta).
4. Explosão proporcional ao centro + frentes para +z como base; cotas externas
   linha+tick+rótulo projetado; veio com UV em mm do mundo (tile ~700).
5. Validação na spec (clamp tipo Esquadro) para nunca renderizar móvel quebrado, com
   warnings registrados (tipo furniture) para o roteiro saber o que foi ajustado.
