# Estudo C — Planta, paredes, aberturas, móveis, medidas e schema reutilizável

> Frente C. Contexto: construção de casa/espaço e interiores paramétricos para vídeo
> **Remotion + three.js headless** (frame determinístico, sem editor interativo).
> Leitura **estática** (nenhum código dos repositórios foi executado, instalado ou buildado).
> Origens citadas em cada regra; nenhum trecho de código é reproduzido além de nomes de
> campos/tipos e valores numéricos — os dois códigos são MIT (ver §2), mas os **assets**
> têm regimes diferentes e isso muda a decisão (ver §2.2 e §7).

## 0. Fontes e versões lidas

| Repo | Origem | Commit lido (HEAD do clone raso) | Data do commit |
|---|---|---|---|
| blueprint3d-modern | https://github.com/charmlinn/blueprint3d-modern | `f56f0b2a4a6e177181aefbf535d2945b937b5c02` | 2026-05-22 |
| openPlan3D | https://github.com/laanlabs/openPlan3D | `726129e19bd0fe0901a12285d6425f82f413f23f` | 2027-01-01 |

Atenção: o openPlan3D atual é muito maior do que um "editor simples": tem andares,
escadas, paredes curvas/inclinadas, pacote ZIP nativo, interchange RoomPlan, catálogos
comercial/científico, entourage, telhado/site/buildings (somente leitura) etc. O estudo
se concentra no pedido (schema JSON, catálogo/assets, `MODEL_SOURCES`, LICENSE) e no
núcleo geométrico que sustenta esse schema.

## 1. Inventário integral (contagem) e o que foi lido

### 1.1 blueprint3d-modern — 118 arquivos (5,5 MB com `.git`)

- Raiz: `README.md` (295 linhas), `LICENSE`, `package.json`, `tsconfig.json`, `.gitignore`, `pnpm-lock.yaml`.
- `src/` — **46 arquivos, núcleo lido integralmente nos módulos relevantes** (ver lista abaixo).
- `app/` — 64 arquivos (Next.js 15: 42 `.tsx` no repo todo, i18n en/zh/tw, IndexedDB, shadcn/ui).
  Lido por inventário + README; UI não é reaproveitável headless, então não foi lida linha a linha.
- `docs/` — 2 screenshots PNG (não abertos; binários).
- Extensões: 57 `.ts`, 42 `.tsx`, 10 `.json`, 2 `.yaml`, 2 `.png`, 1 `.mjs`, 1 `.md`, 1 `.css`, LICENSE.

Núcleo `src/` (todos os arquivos):

```
blueprint3d.ts  constants.ts (741 l.)  index.ts
config/modes.ts
core/ configuration.ts dimensioning.ts events.ts log.ts utils.ts version.ts
floorplanner/ floorplanner.ts (317) floorplanner_view.ts (363)
indexdb/ blueprint-template.ts
items/ corner_item.ts factory.ts floor_item.ts (421) in_wall_floor_item.ts
       in_wall_item.ts item.ts (374) metadata.ts on_floor_item.ts
       wall_floor_item.ts wall_item.ts (264)
loaders/ GLBLoader.ts JSONLoader.ts
model/ corner.ts (352) floorplan.ts (517) half_edge.ts (343) model.ts (121)
       room.ts (169) scene.ts (193) wall.ts (201)
services/ simplify-canvas-data.ts (+ .test.ts — único teste do repo)
templates/ default.json example.json
three/ controller.ts controls.ts edge.ts (408) floor.ts floorplan.ts hud.ts
       lights.ts main.ts (465) skybox.ts
types/ room_types.ts
```

Lidos integralmente: README, LICENSE, `model/*` (7), `core/configuration.ts`,
`core/dimensioning.ts`, `items/factory|metadata|in_wall*|wall_floor|on_floor|floor_item|wall_item`,
`floorplanner/floorplanner.ts`, `three/edge.ts`, `constants.ts` (catálogo: estrutura +
contagens + portas/janelas/texturas), templates `default.json`/`example.json` (estrutura),
`package.json`. Parcial (assinaturas/grep): `items/item.ts`, `model/scene.ts` foi lido,
`three/main|controller|controls|floor|hud|lights|skybox`, `core/utils.ts`,
`floorplanner_view.ts`, loaders, app/. Motivo: interação/DOM/câmera — fora do uso headless;
as regras geométricas que importam estão nos módulos lidos.

### 1.2 openPlan3D — 1.546 arquivos (33 MB com `.git`)

- Raiz: `README.md` (329 l.), `LICENSE`, `MODEL_SOURCES.md` (205 l.), `package.json`,
  mais docs de manutenção grandes (`NEXT.md` 402 KB, `FEATURES.md` 46 KB, `BUG_REPORT.md`,
  `STATUS.md`, reviews etc.) e imagens de exemplo (JPG/PNG, não abertas).
- `src/` — 447 arquivos (SvelteKit + three.js; 194 arquivos só em `src/lib/utils/`).
- `docs/` — 183 arquivos, maioria validações pontuais (`*-validation.md`) e reviews datadas.
- `tests/` — 608 arquivos. `static/` — 232 (204 `.glb` + 2 licenças em `static/models/`;
  20 texturas `.webp` + `CREDITS.md` em `static/textures/`; resto na raiz de static).
- `tooling/` — 21. Extensões no todo: 923 `.ts`, 206 arquivos em `static/models`
  (204 GLB + 2 txt), 187 `.md`, 76 `.json`, 64 `.svelte`, imagens, 16 `.zip` (fixtures).

Lidos integralmente: README, LICENSE, `MODEL_SOURCES.md`,
`src/lib/models/types.ts` (379 l. — o schema), `docs/skills/openplan3d-plan-authoring/SKILL.md`
(358 l. — referência dos dois formatos JSON, derivada dos validadores),
`docs/furniture-inventory.md`, `docs/adding-catalog-objects.md`,
`static/models/*-License.txt`, `static/textures/CREDITS.md`,
`src/lib/utils/furnitureCatalog.ts` (303 l., estrutura+contagens),
`src/lib/utils/editor2d/snapping.ts` (141 l.), trechos decisivos de
`stores/project.ts` (defaults), `stores/settings.ts` (snap/medidas),
`utils/projectValidation.ts`, `utils/roomDetection.ts`, `utils/wallProfiles.ts`,
`viewer3d/sceneWalls.ts`, `viewer3d/sceneOpenings.ts`, cabeçalhos de
`docs/furniture-manifest.json` e `docs/furniture-provenance.json`.
Parcial/não lido: os 608 testes, ~170 docs de validação/review, UI Svelte, Firebase/
handoff/servidor, exportadores CAD/PDF, i18n, os binários GLB/WebP. Motivo: fora do
escopo (schema/catálogo/licença/geometria); onde uma regra depende deles, ela é citada
pela doc do próprio repo e marcada como tal. **Portanto: leitura integral do núcleo
pedido, parcial do repositório — não afirmar "li tudo" do openPlan3D.**

## 2. Licenças (decisão prática)

### 2.1 Código: MIT nos dois

- blueprint3d-modern: `LICENSE` = MIT, "Copyright (c) 2026 blueprint3d-modern contributors";
  `package.json` declara `"license": "MIT"`. README: "MIT © charmlinn".
- openPlan3D: `LICENSE` = MIT, "Copyright (c) 2026 theLodgeStudio"; `package.json` idem.
- Consequência: código pode ser copiado/adaptado **mantendo o aviso de copyright e a
  licença** nos trechos substanciais. Mesmo assim, para Remotion a recomendação é
  reimplementar o modelo de dados (pequeno) e citar a origem — menos acoplamento com
  DOM/editor do que importar qualquer um dos dois.

### 2.2 Assets: regimes opostos — aqui está o risco

**blueprint3d-modern: assets remotos sem licença no repo.** O catálogo
(`src/constants.ts`, 74 itens) e as texturas apontam para CDNs externas
(`cdn-images.archybase.com`, `cdn-images.lumenfeng.com` — 159 referências em `src/`),
incl. os defaults de parede/piso (`model/wall.ts`, `model/room.ts`, `three/edge.ts`)
e os `model_url` dos templates. Não há arquivo de créditos/licença de assets no repo.
→ **Não usar esses GLB/texturas em vídeo publicado** sem confirmar a licença na origem.
O MIT cobre o código, não prova direito sobre modelo hospedado em CDN de terceiro.
Além disso, URL remota quebra determinismo/offline do render headless.

**openPlan3D: assets locais com proveniência registrada.**
- 204 GLB em `static/models/`, todos mapeados em `docs/furniture-provenance.json` a
  **byte-exact matches** (SHA-256) de arquivos oficiais Kenney: 140 do Furniture Kit +
  64 do Nature Kit, ambos **CC0-1.0**; notices em `static/models/furniture-kit-License.txt`
  e `nature-kit-License.txt` ("free to use in personal, educational and commercial
  projects; crediting Kenney is not mandatory"). Só 94 dos 204 estão mapeados a itens
  do catálogo; o resto é asset sem uso atual (`docs/furniture-inventory.md`).
- 20 texturas WebP de ambientCG, CC0, listadas em `static/textures/CREDITS.md` com o
  ID de origem (ex.: `floor-light-oak.webp` ← WoodFloor040); o inventário marca o
  status como `documented-locally-not-source-byte-verified` (conversão WebP q82 não
  foi comparada byte a byte com a fonte) — CC0 declarado, evidência mais fraca que a dos GLB.
- `MODEL_SOURCES.md` **não é a proveniência do que está no repo**: é pesquisa de
  2026-02-13 para modelos outdoor que faltavam (Kenney CC0, Quaternius CC0 em
  FBX/OBJ/Blend — precisa converter p/ GLB, Poly.pizza majoritariamente **CC-BY 3.0,
  atribuição obrigatória, conferir um a um**, OpenGameArt não verificado). Serve como
  mapa de fontes futuras, com o aviso explícito de não confundir CC-BY com CC0.
  Lacunas sem fonte CC0 na pesquisa: BBQ grill, sun lounger, pergola, gazebo, deck
  (sugestão do próprio doc: geometria procedural/paramétrica — exatamente o nosso caso).

## 3. blueprint3d-modern — modelo de dados

### 3.1 Planta = grafo de cantos e paredes (sem andares, sem cômodos salvos)

- Unidade interna: **centímetro** (`core/configuration.ts`: parede altura 250 cm,
  espessura 10 cm, snap-to-wall 10 cm; `core/dimensioning.ts` converte cm →
  inch/ft, mm, cm, m só para exibição).
- `Corner { id, x, y }` — nó do grafo; conhece paredes que começam/terminam nele
  (`model/corner.ts`). Coordenada 2D da planta: `x` → three `x`, `y` da planta → three `z`.
- `Wall { start: Corner, end: Corner, frontTexture, backTexture, thickness, height,
  items[], onItems[], orphan }` (`model/wall.ts`). Espessura/altura vêm da configuração
  global na criação — **não são serializadas por parede**; roadmap do README admite:
  sem espessura por parede, sem multi-cômodo/multi-andar formal, sem undo/redo,
  sem pacote npm publicado.
- `Floorplan` guarda `corners[]`, `walls[]`, `rooms[]` e **detecta cômodos** como os
  ciclos CCW mais justos (menor área) do grafo planar (`model/floorplan.ts: findRooms`:
  para cada canto×vizinho, busca o ciclo mais apertado ordenando por ângulo, remove
  duplicados por rotação e descarta ciclos CW). Cômodo não é dado salvo: é derivado.
- `Room` = ciclo ordenado CCW de cantos + `HalfEdge` por parede (DCEL simplificado,
  `model/room.ts`, `model/half_edge.ts`). A half-edge desloca a linha de centro de
  `thickness/2` (vetor de meio-ângulo nos cantos, `offset/sn`) para obter face
  interna/externa, e fornece transformações mundo↔plano da parede. Parede entre dois
  cômodos tem front+back; parede fora de ciclo vira "orphan" com as duas faces mesmo assim.
- Textura de piso é guardada por UUID do cômodo = ids dos cantos ordenados e unidos —
  ou seja, mudar a topologia invalida a textura (o `update()` limpa texturas órfãs).

### 3.2 Serialização (o "schema" dele)

`Model.exportSerialized/loadSerialized` (`model/model.ts`) — JSON sem versão:

```text
{ floorplan: {
    corners: { "<id>": { x, y } },                       // cm, planta 2D
    walls: [ { corner1, corner2, frontTexture?, backTexture? } ],
    wallTextures: [], floorTextures: {}, newFloorTextures: { "<roomUuid>": {url, scale} }
  },
  items: [ { item_name, item_type, model_url, xpos, ypos, zpos,   // cm, three.js (y=altura)
             rotation,                                            // rad, eixo Y
             scale_x, scale_y, scale_z, fixed, resizable?, description? } ] }
```

Limites desse formato: sem versão/validação (o próprio código tem TODO "a much better
serialization format"), sem altura/espessura por parede, sem tipo semântico de porta/
janela (é só `item_type` + URL), posição do item é absoluta no mundo (não ancorada à
parede — mover a parede não move a porta de forma declarativa), escala é multiplicador
do bounding box do GLB (tamanho real depende do asset), `wallTextures` legado vazio.

### 3.3 Móveis e aberturas = "items" por tipo de ancoragem

`items/factory.ts` mapeia `item_type` numérico → classe:

| type | Classe | Significado |
|---|---|---|
| 1 | `FloorItem` | móvel de piso (snap em parede/canto) |
| 2 | `WallItem` | pendurado na parede, sem furar (`onItems`) |
| 3 | `InWallItem` | **fura a parede** (`addToWall=true`) — janela |
| 7 | `InWallFloorItem` | fura a parede + preso ao piso — porta |
| 8 | `OnFloorItem` | tapete etc. (não obstrui) |
| 9 | `WallFloorItem` | encostado na parede e no piso, sem furar |
| 10 | `CornerItem` | snap em canto |

- Catálogo `src/constants.ts`: 74 itens (bed 1, drawer 6, wardrobe 4, light 4, storage 16,
  table 15, chair 9, sofa 5, armchair 6, stool 5, **door 2 (type 7), window 1 (type 3)**),
  cada um `{key, name, description, image, model (GLB remoto), type, category}` —
  **sem dimensões**: tamanho vem do bounding box do GLB × escala. 1 textura de piso, 3 de parede.
- Abertura: em `three/edge.ts`, para cada item em `wall.items` (só in-wall), recorta um
  **retângulo** (`THREE.Shape.holes`) nas faces interna e externa, do tamanho do
  bounding box do item projetado no plano da parede. Não há batente/reveal paramétrico
  na espessura (só fillers de topo/base/laterais da parede inteira), nem folha de porta
  animável separada — porta/janela são o próprio GLB encaixado no furo.
- Posicionamento na parede (`items/wall_item.ts`): item é preso ao plano da half-edge,
  com clamp de 1 cm das bordas laterais e do topo; `boundToFloor` fixa a base no piso
  (+0,01 cm); `InWallItem.getWallOffset()` usa `-offset + 0.5` cm ("fudge factor").
  `isValidPosition` de wall item é sempre `true` — sobreposição de aberturas não é barrada.
- Móvel de piso (`items/floor_item.ts`): válido se o centro está dentro de um cômodo e
  o retângulo do footprint não cruza o polígono interno; colisão móvel×móvel está
  **comentada/desativada**. Snap: encosta na parede se a face ficar a ≤10 cm
  (configurável), mantém o snap até 30 cm de afastamento (histerese), gira para a
  normal da parede, e tenta snap de canto com parede perpendicular (|dot| < 0,3).
  Rotação livre tem snap de 11,25° (π/16) perto de múltiplos de 90° (`items/item.ts`).

### 3.4 Snap e medidas no desenho 2D

- `floorplanner/floorplanner.ts`: `snapTolerance = 25 cm` — ao desenhar/mover, o ponto
  gruda no eixo X/Y do último nó (parede ortogonal) e cantos grudam nos eixos dos
  vizinhos (`Corner.snapToAxis`). Escala do canvas: 15 px/pé (cm/pixel = 30,48/15).
- Fusão topológica (`Corner.mergeWithIntersected`, tolerância 20 cm): canto que chega
  perto de outro canto funde os dois (absorve paredes, remove duplicadas/zero-length);
  canto perto de uma parede é projetado nela e **parte a parede em duas** (T-junction).
  Hover/seleção usa tolerância de 10 cm (`overlappedCorner/Wall`).
- Medidas: overlay de comprimento da parede e dimensões do item na unidade escolhida
  (README + `dimensioning.ts`); não há cota externa/interna nem área de cômodo no modelo.

## 4. openPlan3D — modelo de dados

### 4.1 Planta = registros planos por andar (schema de verdade)

Unidade: **centímetro**, `x` p/ direita, `y` **para baixo** na planta (origem no canto
superior esquerdo); parede é **linha de centro** (`start`/`end`), espessura dividida
igualmente p/ os dois lados; alturas em cm acima do piso do andar
(`docs/skills/openplan3d-plan-authoring/SKILL.md` §2, `src/lib/models/types.ts`).

Estrutura (`types.ts`, resumida sem copiar o arquivo):

```text
Project { id, name, description?, floors[], activeFloorId, createdAt, updatedAt,
          buildings?, site?, north?, savedViews?, customModels?, interchange?, projectPackage? }
Floor   { id, name, level (int, 0=térreo, -1=subsolo), elevation? (cm; padrão level×300),
          slabThickness? (padrão 5), buildingId?, roof?,
          walls[], rooms[], doors[], windows[], furniture[], stairs[], columns[],
          guides[], measurements[], annotations[], textAnnotations[], groups[], entourage? }
Wall    { id, start{x,y}, end{x,y}, thickness, height, startHeight?, endHeight?,
          color, curvePoint? (Bézier quadrática), texture?, interior/exterior Color/Texture?,
          locked?, details? }
Room    { id, name, walls[] (ids), floorTexture, area, color?, wallColor?, roomType?,
          labelOffset?, floorOpening?, details? }
Door    { id, wallId, position (0–1 ao longo da parede, a partir de start), width, height,
          type: single|double|sliding|french|pocket|bifold|opening|garage,
          swingDirection: left|right, flipSide, frameColor?, leafStyle?, details? }
Window  { id, wallId, position (0–1), width, height, sillHeight,
          type: standard|fixed|casement|sliding|bay, details? }
FurnitureItem { id, catalogId, position{x,y} (centro do footprint), rotation (graus,
          horário na tela), scale{x,y,z}, width?/depth?/height? (cm, override),
          elevation? (base acima do piso), color?, material?, locked?, customModelId?, details? }
Stair   { id, position, rotation, width, depth, riserCount, direction up|down,
          stairType straight|l-shaped|u-shaped|spiral|winder, height?, flipped?, winders?, closedAbove? }
Column  { id, position, rotation, shape round|square, diameter, height, color }
+ Measurement/Annotation (cotas), TextAnnotation, GuideLine, ElementGroup,
  EntourageItem (símbolo 2D), BackgroundImage, CustomModelDef (GLB do projeto com sha256).
```

Diferenças estruturais vs. blueprint3d: parede é registro autônomo com espessura/altura
próprias (inclusive alturas diferentes nas pontas = parede inclinada) e curva opcional;
abertura é registro semântico ancorado por `wallId + position`; móvel é
`catalogId + centro + rotação + tamanho` (asset é detalhe de renderização).

### 4.2 Validação e defaults (regras citadas)

Validador `readProject` (`src/lib/utils/projectValidation.ts`, resumido na skill §3):
id do projeto obrigatório; ≥1 andar; ids únicos por andar **entre todos os tipos**
(porta e parede não podem compartilhar id); números finitos; `walls` é o único array
obrigatório; defaults — parede `height` = max(start/endHeight ?? 280), cor `#444444`;
porta altura 210, tipo single; janela altura 120, peitoril 90; móvel rotação 0,
escala 1; `position` de abertura ∈ [0,1] e `wallId` tem de existir **no mesmo andar**;
espessura/larguras > 0; `catalogId` desconhecido não é erro (vira caixa 50×50×50
"Unknown furniture"); chaves desconhecidas são preservadas. Defaults de criação no
editor (`stores/project.ts`): parede nova espessura 15 cm, altura = a das paredes do
andar (280 se vazio); portas single/pocket 90×210, double/french 150×210,
sliding/bifold 180×210, opening 100×210, garage 240×210; janelas standard 120×120,
fixed 100×100, casement 80×130, sliding 180×120, bay 200×150, peitoril 90.

### 4.3 Cômodos detectados, área e junções

- Cômodo **não é desenhado**: a cada render/export, detectam-se faces fechadas dos
  eixos das paredes (`utils/roomDetection.ts`): endpoints que coincidem (<5 cm de
  tolerância; a recomendação é escrever coordenadas idênticas), T-junction (endpoint
  no interior de outra parede, >5 cm das pontas) parte a parede longa, cruzamento
  parte as duas. Faces <0,1 m² e a face externa são ignoradas; sem tamanho máximo.
- `rooms[]` salvo é **metadado chaveado pelo conjunto de ids de parede** do loop
  (nome, textura, cor, tipo); registro que não casa com loop nenhum fica invisível;
  dois registros com o mesmo conjunto se cancelam. Área = polígono da linha de centro
  em m² (2 casas; cômodo aninhado subtrai) — ex. citado: 4×3 m eixo-a-eixo com parede
  de 20 cm lê 12,00 m² (10,64 m² internos). Há também área interna sem footprint da parede.
- Guia de autoria (skill §7–§8): exterior 20 cm / interior 12 cm como premissa a declarar,
  pé-direito 270 cm sugerido (editor usa 280), porta interna 80–90, entrada 90–100,
  centro da porta a ≥ largura/2 + 10 cm das pontas, circulação 60–90 cm, vão livre na
  frente da porta = largura da folha. São regras de bom senso do repo, úteis como
  checklist de validação do nosso gerador — não são impostas pelo validador.

### 4.4 Aberturas em 3D (como o furo é construído)

- Não é CSG nem furo em Shape: a parede reta é fatiada em **segmentos sólidos ao redor
  das aberturas** (`utils/wallProfiles.ts: buildWallSegments`): bordas = 0, comprimento
  e laterais de cada abertura (porta: base 0→altura; janela: peitoril→peitoril+altura),
  empilhando trechos abaixo/acima de cada vão; topo pode inclinar (start/endHeight).
  Parede curva é facetada em 16 trechos da Bézier e as aberturas são cortadas no
  comprimento de arco facetado. Espessura renderizada = max(thickness, 15 cm)
  (`viewer3d/sceneWalls.ts` — atenção: parede de 12 cm desenha com 15 no 3D).
- Porta/janela ganham batente, verga, folha(s), vidro, maçaneta, soleira por tipo
  (`viewer3d/sceneOpenings.ts`): single/double de madeira levemente entreabertas (15°)
  no 3D do editor, sliding/pocket/bifold/french envidraçadas, opening = só batente,
  garage seccionada; janela com caixilho, montantes, 4 vidros e peitoril externo.
  `swingDirection` escolhe a dobradiça (left = batente perto do `end`), `flipSide`
  escolhe o lado do giro em relação à normal `(-dy, dx)` da parede (skill §3).
- Para vídeo: esse fatiamento em caixas é o caminho certo headless — determinístico,
  sem boolean, UV simples, e a folha pode ser um grupo com pivô na dobradiça animado
  por frame (abrir porta = função do tempo, não estado do editor).

### 4.5 Catálogo e assets

- `FurnitureDef { id, name, category, icon, color, width, depth, height (cm), symbol?,
  set?, loose?, noTop? }` (`utils/furnitureCatalog.ts`). **266 entradas**: 200 no
  catálogo geral (casa/jardim) + 33 comercial + 33 científico (esses dois desenhados
  proceduralmente, sem GLB). Categorias maiores: Landscaping 57, Outdoor Furniture 13,
  Living Room 12, Decor 11, Paths & Lawns 10, Garden Structures 10, Pool & Spa 8,
  Garage 8, Lighting 7, People 7, Kitchen/Bathroom/Fencing 6, Bedroom 5, Office 2,
  Dining 2, símbolos elétricos/hidráulicos 2D (altura 0, sem corpo 3D).
  Exemplos de tamanho padrão (skill §6): sofa 200×90×80, bed_queen 200×150×50,
  wardrobe 120×60×200, dining_table 120×80×75, rug 200×300×1, television 120×8×70.
- Renderização: o GLB é **ajustado às dimensões do catálogo** (footprint centrado,
  base em zero — `docs/furniture-inventory.md`); dimensões são defaults do editor,
  não medida de fabricante. Item sem modelo mapeado vira caixa colorida/símbolo 2D —
  ou seja, o catálogo funciona mesmo sem asset, o que é ideal p/ placeholder paramétrico.
- Adicionar objeto exige mexer em 5 lugares sincronizados (catálogo, modelo/procedural,
  taxonomia, i18n, manifest) — para o nosso uso, basta id estável + W×D×H + asset opcional.

### 4.6 Snap, grade e medidas

- Grade configurável, padrão **25 cm**; passo fino de snap 10 cm (`SNAP`,
  `utils/canvasInteraction.ts`); snap magnético a endpoints e depois à linha da parede,
  raio 15/zoom e 25/zoom respectivamente, ignorando t<0,02 ou t>0,98 perto das pontas
  (`editor2d/snapping.ts`). Ângulo gruda em múltiplos de 45° se estiver a <10° (π/18);
  Shift força o múltiplo de 45° mais próximo. Móvel gruda flush na parede com rotação
  alinhada (`snapFurnitureToWalls`). Tudo isso é UX de editor: no gerador paramétrico,
  o equivalente é **quantizar as coordenadas na geração** (grade de 5 ou 10 cm) e
  nunca depender de snap em tempo de render.
- Medidas (`stores/settings.ts`): métrico/imperial só na exibição (arquivo sempre cm);
  comprimento de parede pode ser lido eixo-a-eixo (`centerline`, padrão) ou vão livre
  entre faces (`edge`/clear span, `utils/wallClearSpan.ts`); cotas internas/externas,
  linhas de extensão, distância objeto→parede, área em m²/ft². Parse de entrada aceita
  `2,5 m`, `250cm`, pés/polegadas — irrelevante headless, exceto a lição: **declarar
  sempre se a medida é eixo ou vão livre** (diferença = espessura da parede).

### 4.7 Segundo formato: interchange RoomPlan (metros)

Além do JSON web (cm), há o formato preparado tipo Apple RoomPlan (skill §4,
`docs/handoff-format-v1.md`): listas planas `walls/doors/windows/openings/objects/
sections/stories`, cada elemento com `identifier`, `dimensions [largura, altura,
profundidade]` em **metros** e `transform` 4×4 column-major; abertura referencia a
parede por `parentIdentifier` e a posição é projetada nela; `story` = andar.
Não carrega cor/textura de parede, escada, coluna, anotação. Serve p/ interoperar com
apps irmãos/iPhone — para o nosso pipeline é complexidade desnecessária; o formato web
em cm é o reutilizável. (Limites do serviço de handoff — 1 MiB, quotas — são do
servidor deles, não do schema.)

## 5. Comparação direta

| Aspecto | blueprint3d-modern | openPlan3D |
|---|---|---|
| Unidade interna | cm | cm (interchange: m) |
| Parede | aresta entre 2 cantos compartilhados; espessura/altura globais (10/250) | registro próprio; espessura/altura por parede (padrão 15/280), curva e topo inclinado |
| Cômodo | ciclo CCW detectado do grafo; sem nome/tipo salvos | face detectada + metadado por conjunto de paredes (nome, textura, área) |
| Porta/janela | item GLB in-wall que fura a face (retângulo); 2 portas, 1 janela no catálogo | registro semântico `wallId+position`; 8 tipos de porta, 5 de janela, folha/batente procedurais |
| Furo na parede | `Shape.holes` nas 2 faces, sem reveal | parede fatiada em caixas ao redor do vão (sólido de verdade) |
| Móvel | GLB remoto + escala sobre bounding box; sem dimensões no catálogo | `catalogId` + W×D×H em cm; GLB local CC0 ajustado à caixa; fallback caixa |
| Andares/escada | não (roadmap) | sim (level/elevation, escadas, colunas, slab) |
| Schema | sem versão, sem validação, posição absoluta | validado, defaults, ids únicos, referências checadas |
| Snap | eixo 25 cm, fusão de canto/parede 20 cm, móvel→parede 10/30 cm | grade 25, fino 10, magnético 15/25÷zoom, ângulo 45°±10° |
| Assets | CDN externa, licença não documentada ⚠️ | GLB Kenney CC0 com hash/proveniência; texturas ambientCG CC0 |
| Código | MIT, ~46 arquivos de núcleo, three r181 | MIT, app grande SvelteKit, testes extensos |

## 6. Schema reutilizável proposto (nosso, inspirado — não cópia)

Adotar o **modelo do openPlan3D simplificado** (registros planos, cm, linha de centro),
com dois ajustes para vídeo paramétrico: abertura ancorada por **distância em cm**
(não fração 0–1, que muda de lugar quando a parede é redimensionada na animação de
construção) e tempo/animação fora do schema da planta (timeline separada referencia ids).

```jsonc
{
  "schema": "interiores/planta", "version": 1, "units": "cm",
  "name": "casa-exemplo",
  "floors": [{
    "id": "terreo", "name": "Térreo", "level": 0, "elevation": 0, "slabThickness": 10,
    "walls": [
      { "id": "w-norte", "start": {"x":0,"y":0}, "end": {"x":800,"y":0},
        "thickness": 20, "height": 270, "material": "parede-branca" }
      // curvePoint opcional só se houver parede curva na cena
    ],
    "openings": [   // porta e janela no mesmo registro, discriminado por kind
      { "id": "d-entrada", "kind": "door", "wallId": "w-sul",
        "centerOffset": 600,              // cm do start da parede até o centro do vão
        "width": 90, "height": 210, "sill": 0,
        "type": "single", "hinge": "end", "swing": "inward", "leafStyle": "slab" },
      { "id": "win-sala", "kind": "window", "wallId": "w-norte",
        "centerOffset": 240, "width": 150, "height": 120, "sill": 90, "type": "sliding" }
    ],
    "rooms": [ { "id": "r-sala", "name": "Sala", "walls": ["w-norte","w-oeste","w-sul","w-divisoria"],
                 "floorMaterial": "light-oak" } ],   // metadado; geometria é detectada/derivada
    "furniture": [
      { "id": "f-sofa", "catalogId": "sofa", "position": {"x":240,"y":120},
        "rotation": 0,                     // graus, horário visto de cima
        "size": {"w":200,"d":90,"h":80},   // opcional; senão default do catálogo
        "elevation": 0, "material": "tecido-azul" }
    ],
    "stairs": [], "columns": []
  }],
  "catalog": { "sofa": {"w":200,"d":90,"h":80,"asset":"models/sofa.glb","license":"CC0-1.0","source":"Kenney Furniture Kit"} }
}
```

Regras de validação a implementar no gerador (derivadas das citadas acima):
1. Ids únicos por andar entre todos os tipos; abertura referencia parede do mesmo andar.
2. Coordenadas de canto compartilhado **idênticas** entre paredes adjacentes; divisória
   termina exatamente sobre o eixo da outra parede (T) — nada de "quase encostando".
3. `centerOffset ± width/2` dentro de `[10, comprimento-10]` cm; aberturas da mesma
   parede sem sobreposição; `sill + height ≤ height` da parede naquele ponto.
4. Espessura declarada por parede (externa 20 / interna 12 como premissa explícita);
   medida de cômodo sempre rotulada eixo-a-eixo ou vão livre.
5. Móvel: centro + footprint rotacionado dentro do cômodo, circulação ≥60 cm,
   arco da porta livre; tamanho vem do catálogo (cm), asset é só pele.
6. Quantização na geração (grade 5 cm) em vez de snap em runtime; rotação de móvel
   em múltiplos de 45° salvo exceção declarada.
7. Conversão p/ three.js: `x_m = x_cm/100`, planta `y` → three `z` (com sinal definido
   uma vez e testado com uma planta assimétrica), altura → `y`. Nada de DOM, IndexedDB,
   Firebase, CDN: assets locais versionados com licença registrada por item.

Construção 3D headless recomendada (síntese dos dois):
- Parede: fatiar em caixas ao redor dos vãos (método openPlan3D `wallProfiles`), com
  reveal/batente como caixas finas; topo inclinado/curva só se a cena pedir (facetar).
- Piso: polígono interno do cômodo detectado (face interna = eixo − espessura/2),
  `ShapeGeometry` ou triangulação própria; laje com espessura p/ vista externa.
- Porta: grupo com pivô na dobradiça; ângulo = função do frame (Remotion), folha
  procedural (slab/shaker/vidro) ou GLB CC0 ajustado à caixa do vão.
- Móvel: GLB CC0 (Kenney) escalado p/ W×D×H do catálogo, base em `elevation`;
  sem asset → caixa paramétrica com material (nunca buraco na cena).
- Câmera/luz: fora do schema da planta; timeline da cena referencia ids estáveis.

## 7. Limites e riscos

1. **Assets do blueprint3d-modern**: licença não documentada + CDN remota → não usar
   em vídeo; aproveitar só o desenho do grafo canto/parede/half-edge como referência.
2. **Espessura mínima visual do openPlan3D** (max(thickness,15) no 3D): se copiarmos
   o builder, parede interna de 12 cm aparece com 15 — decidir conscientemente.
3. **Área eixo-a-eixo** infla o cômodo (12,00 vs 10,64 m² no exemplo); em narração/
   legenda de vídeo, usar vão livre ou declarar a convenção.
4. **`position` 0–1** de abertura é frágil p/ animação de parede crescendo/mudando;
   daí o `centerOffset` em cm no schema proposto (conversão trivial dos dois lados).
5. **Detecção de cômodo** dos dois é geométrica e silenciosa quando falha (loop aberto
   = cômodo some, sem erro). No gerador, validar loops fechados e falhar alto.
6. **Colisão móvel×móvel** não é garantida em nenhum dos dois (blueprint: desativada;
   openPlan: snap/alinhamento de editor, não solver). Layout precisa de regra própria.
7. **Escala de GLB**: nos dois, o asset é esticado p/ caixa alvo — proporção interna
   pode deformar (sofá de 200→260 cm estica almofada). Preferir variantes do catálogo
   ou modelagem paramétrica p/ itens-herói da cena.
8. **Texturas ambientCG** do openPlan: CC0 declarado, proveniência não byte-verificada;
   p/ uso comercial em vídeo, registrar fonte/licença por textura no nosso catálogo
   (ou baixar da origem e guardar o notice).
9. **Poly.pizza/CC-BY** (citado em `MODEL_SOURCES.md`): exige atribuição — só entrar
   com crédito planejado na descrição do vídeo; Quaternius CC0 exige conversão FBX→GLB.
10. Nenhum dos dois resolve **telhado/estrutura** de verdade (openPlan tem `roof`/`site`
    só-leitura de host; blueprint não tem): casa completa em vídeo precisa de módulo
    próprio de cobertura/fundação, fora deste estudo.

## 8. Parcial / motivo (transparência)

- blueprint3d-modern: núcleo `src/model|items|floorplanner|core` + README/LICENSE/
  catálogo lidos integralmente; app Next.js, three/controller/controls/hud e loaders
  lidos por inventário/assinaturas (interação DOM, sem valor headless); screenshots não abertos.
- openPlan3D: schema, validação, catálogo, `MODEL_SOURCES`, LICENSE, proveniência e
  geometria de parede/abertura/cômodo/snap lidos nos arquivos citados; **não** lidos
  integralmente: 608 testes, ~170 docs de validação/review, UI Svelte, servidor/Firebase,
  exportadores, i18n e binários (204 GLB/20 WebP inventariados, não abertos).
- Nada foi executado (leitura estática pedida); afirmações de comportamento vêm do
  código/docs, não de rodar os editores. Commits fixados no §0 p/ reprodutibilidade.
