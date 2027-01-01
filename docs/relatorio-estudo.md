# Relatório do estudo profundo — 2027-01-01

Ordem de Diego: ler 100%, sem pular, as fontes promissoras, ampliar o escopo para
interiores + construção de casa do zero + construção/reforma de espaços em geral,
e criar skill própria sobre skills, ferramentas e técnicas estudadas. Nenhum vídeo
renderizado. Nenhum código de repositório clonado executado; leitura e análise
estática. Licenças respeitadas: regras e arquitetura absorvidas com origem citada,
sem cópia de código.

## Lido integralmente (evidência nos docs de estudo)

- **Estudo A** (186 linhas): skill remotion-3d (47 linhas) + LICENSE MIT;
  CloudAI-X/threejs-skills README + LICENSE + as 18 skills (3.420 linhas);
  drei LICENSE + docs e código-fonte de Line, Text, Billboard, ContactShadows
  e useGLTF/Gltf.
- **Estudo B** (361 linhas): Esquadro 13/13 arquivos (README, LICENSE MIT,
  engine, viewer, app, index, 5 testes); furniture-designer README + LICENSE
  MIT + todos os 35 arquivos de `src/core/`.
- **Estudo C** (489 linhas): blueprint3d-modern README + LICENSE + núcleo
  model/items/floorplanner/core; openPlan3D README, LICENSE, MODEL_SOURCES,
  schema, validação, catálogo, proveniência e geometria de parede/abertura.
- **Estudo D** (275 linhas): página completa do exploded Goodhandover com fonte
  exibida; glTF-Transform README/CLI/docs simplify/instance/textureCompress/
  EXTMeshoptCompression; meshoptimizer README completo (1.949 linhas) e gltfpack.
- **Estudo E** (153 linhas): Poly Haven licença/API/taxonomia, ambientCG
  licença/API, Kenney Furniture Kit, Quaternius packs de interior, KayKit
  Furniture Bits.
- **Estudo F** (464 linhas): READMEs integrais de Fachwerk3D,
  threejs-sims-house-builder, Floorcery e Offiz; regras brasileiras com origem
  por regra.

Total dos docs de estudo: 1.928 linhas.

## Parcial e por quê

- furniture-designer UI/state/main: fora do escopo README+core+LICENSE;
  explosão/abertura dele consta pelo README, sem auditoria da implementação.
- blueprint3d-modern app Next.js e controller three: inventariados, sem valor
  headless (DOM/interação).
- openPlan3D: 608 testes, ~170 docs de validação/review, UI Svelte,
  servidor/Firebase, exportadores e binários (204 GLB/20 WebP inventariados,
  não abertos) — fora do escopo schema/catálogo/licença.
- Goodhandover kit `three-kit.js`/`dom.js` não exibido na página: semântica de
  ease/clamp/frameDistance presumida do call site, declarado no estudo D.
- glTF-Transform páginas individuais join/flatten/quantize/weld: defaults finos
  não afirmados.
- Pascal Editor: só schema/modelo de dados; renderer WebGPU é bloqueador
  headless, código de render não absorvido.
- minamo-house, ProceduralBuildingsThreeJS, dollhouse-builder (assets CC BY-NC,
  não usar), tutorial de telhado, UrbanEye3D: leitura parcial declarada no
  estudo F.
- Quaternius: licença específica do pack não extraiu em texto; só entra se o
  `.txt` dentro do zip disser CC0 (senão QAL).
- Kenney: robots pede a agentes não ler downloads; leitura por citação +
  LICENSE espelhado, download humano.
- Normas ABNT: texto oficial não lido; regras via fontes secundárias com
  ressalva registrada. Número de norma em vídeo exige fonte primária ou rótulo.
- Taxonomias vivas de assets não congeladas; escalas low-poly a medir por bbox.

## Entregáveis

1. Skill própria: `~/workspace/custom-skills/interiores-transformacao/SKILL.md`
   (307 linhas), cobrindo os três formatos, spec em mm/m, marcenaria
   paramétrica, planta/paredes/aberturas, casa do zero em 12 etapas, assets
   CC0 e manifesto, PBR/HDRI, câmera declarativa determinística, exploded
   invertido com spring sem penetração, cotas, antes/depois, narração, gates
   grade/prévia/aprovação, protocolo de auditoria, checklist QC e limites.
2. Estrutura local do novo repositório em `~/workspace/interiores-draft/`:
   README, `skills/interiores-transformacao/SKILL.md`, estudos A–F, pesquisas
   iniciais copiadas e este relatório. Pronta para Diego nomear/criar o
   repositório no GitHub e autorizar o push.
3. Este relatório.

## Próximo passo sugerido (aguarda Diego)

Teste de 1 frame para as pendências que leitura não resolve (useFrame interno do
drei, tone mapping do ThreeCanvas, `--gl`/concorrência) e piloto de um cômodo
2,80 × 2,60 com grade + prévia para julgar o nível antes de virar formato.
