# Estudo F (ampliada) — Construção de casa do zero e construção/reforma de espaços em geral

> Frente F ampliada por Diego: além de interiores, **construção de casa do zero** e
> **construção/reforma de espaços em geral** (cômodo, loja, escritório, área externa),
> filmados etapa a etapa e em antes/depois.
> Contexto de produção: vídeos verticais (1080×1920), Remotion + three.js, render
> **headless sem GPU**, determinístico (mesma entrada → mesmo frame), medidas reais em metros.
> Leitura estática: nenhum código foi clonado, executado ou copiado neste estudo.
> Data da leitura: 2027-01-01.

## 0. Veredito em uma página

1. **Não adotar nenhum editor pronto como motor.** Pascal Editor, threejs-sims-house-builder,
   Floorcery e Offiz são editores interativos (estado, UI, undo, drag). O vídeo precisa do
   oposto: uma **função pura** `spec + frame → cena`. O que se absorve deles é o **modelo de
   dados** e as **regras de validação**, não o runtime.
2. **Pascal Editor é o melhor modelo de dados** (nós planos tipados site→building→level→
   wall/slab/roof/zone, metros, coordenadas de planta `[x,z]`), mas o renderer é **WebGPU +
   React Three Fiber — bloqueador** para headless sem GPU. Usar só o schema como referência
   conceitual (MIT), reimplementado em TypeScript puro.
3. **Fachwerk3D é o melhor padrão de arquitetura de gerador**: `planHouse(config)` (puro,
   roda em Node, devolve dimensões/issues) separado de `buildHouse(config)` (grupo three.js),
   1 unidade = 1 m, grupos nomeados por parte (`roof`, `frame`, `infill`…), e o próprio repo
   declara "visual preview, sem certificação estrutural" — exatamente o enquadramento honesto
   que o vídeo precisa. MIT.
4. **BIM/IFC leve (That Open/web-ifc) só entra se um dia houver arquivo IFC de cliente.**
   Para casa inventada por código, IFC é peso morto: schema enorme, WASM, e a geometria vem
   tessellada sem semântica construtiva filmável (não sabe o que é "fiada" nem "verga").
   Registrar como caminho futuro, não como base.
5. **A sequência construtiva brasileira filmável** (§4) tem 12 etapas; cada uma vira um
   "estado" do mesmo spec, com `stage` + `progresso` por elemento. Antes/depois é só
   `phase: existing | proposed` (ideia absorvida do Floorcery) renderizado com a mesma câmera.
6. **Regra de ouro editorial**: toda medida/regra dita no vídeo carrega origem — norma ABNT
   (número), catálogo de fabricante (nome) ou "prática usual de obra" rotulada como tal.
   Nada de número inventado com cara de norma. E o disclaimer fixo: **não é projeto
   estrutural, elétrico ou hidráulico; obra real exige responsável técnico (ART/RRT).**

---

## 1. Inventário de fontes — integral/parcial e motivo

Legenda: **Integral** = README/documento principal lido por inteiro nesta sessão.
**Parcial** = lido via trechos de busca/documentação secundária; motivo indicado.
Nenhum repositório foi clonado; código-fonte interno não foi lido linha a linha em nenhum
caso (leitura estática de documentação) — onde o interior importa, está marcado como
"verificar antes de reutilizar".

### 1.1 Geradores procedurais / house builders (three.js)

| Fonte | Licença | Leitura | O que absorver | O que NÃO absorver / risco |
|---|---|---|---|---|
| **maxliebscher/Fachwerk3D** — casas enxaimel procedurais, WebGL2 https://github.com/maxliebscher/Fachwerk3D | MIT | **Integral** (README completo) | Separação `planHouse` (puro, Node) × `buildHouse` (three.js); config editável única; 1 un = 1 m, Y para cima, frente +Z; grupos nomeados por parte; `fullFrame` monta peças ocultas p/ desmontar passo a passo (= filmar construção!); cache limitado de geometrias de caixa; `dispose()`; declaração explícita de escopo visual sem certificação | Estética enxaimel alemã não é casa brasileira; telha modelada peça a peça ≈90 mil triângulos (caro p/ CPU); acabamentos exigem Canvas2D/documento (em worker, OffscreenCanvas + modo plain); sem export GLB (`exportable:false`) |
| **ch-bas/threejs-sims-house-builder** — builder estilo Sims, Next.js+three puro https://github.com/ch-bas/threejs-sims-house-builder | MIT (assets Rocketbox MIT; fontes OFL) | **Integral** (README completo) | Até 4 pavimentos c/ altura própria; telhado plano/2 águas/4 águas c/ águas-furtadas; escadas que cortam o próprio vão; paredes com aberturas que cortam de verdade; padrões procedurais de piso/parede via CanvasTexture; export JSON/GLB/DXF; pt-BR entre 10 idiomas; layout `lib/` puro sem React/three × `three/` builders sem React | É um **jogo/editor** (carreira, orçamento, moradores, clima, walkthrough): 2.213 commits de UI/estado que o vídeo não usa; acoplado a Next/React; geometria gerada para edição em tempo real, não para frame determinístico |
| **kafk3d/floorcery** — floor planner + reforma, Vue+three, MCP https://github.com/kafk3d/floorcery | MIT (fork de wy51ai/floorplan-3d, MIT preservado; assets de terceiros c/ licenças próprias) | **Integral** (README completo) | **Fases existing/proposed** + desenho de demolição/obra nova (= antes/depois nativo); quantitativos (tinta, piso, rodapé, demolição) derivados das mesmas medidas; plano de obra com ordem de ofícios e durações; checks (giro de porta bloqueado, circulação estreita, banheiro sem janela, tomadas faltando); pontos elétricos/hidráulicos com altura de montagem em planta própria; IDs legíveis (`sofa-otter`) p/ referenciar no roteiro | Editor + MCP + nuvem: runtime inútil p/ render; catálogo de produtos de marca (IKEA etc.) não usar em vídeo comercial sem checar marca/licença de asset; checks seguem guias publicados estrangeiros, não ABNT |
| **NomadOSStudios/offiz** — planner local-first Vite+three https://github.com/NomadOSStudios/offiz | MIT | **Integral** (README completo) | Modelo de planta: polígono por cômodo, paredes compartilhadas viram uma parede 3D só, aberturas com offset/largura/altura/peitoril; dimensões pela linha de centro da parede, piso útil desconta espessura; limites explícitos (30 cômodos, 150 aberturas, 50×50 m); móveis paramétricos sem download; testes de geometria (contenção côncava, giro de porta) | Path tracing da "foto" exige GPU WebGL capaz — **incompatível com headless sem GPU**; só 6 commits, projeto pessoal; sem telhado/estrutura/fundação (é interiores) |
| **Sam1983Aing/minamo-house** — planta plana que "sobe" e vira casa japonesa https://github.com/Sam1983Aing/minamo-house | MIT | Parcial (trecho de busca) — repo novo, código gerado por IA, valor é a **ideia de transição** | Transição planta 2D → paredes sobem → walkthrough; medidas em metros em arquivos `*-plan.js`; rota de câmera e "onda de varredura" que constrói cômodos = linguagem visual de construção | Casa japonesa inventada, sem regras construtivas; não reutilizar código sem ler integralmente |
| **achrefelouafi/ProceduralBuildingsThreeJS** — prédios procedurais portados de Geometry Nodes https://github.com/achrefelouafi/ProceduralBuildingsThreeJS | MIT | Parcial (trecho) — foco é fachada urbana, não casa | Kit instanciado (`kit.glb` + InstancedMesh) e verificação geométrica contra a fonte; padrão "módulos repetidos = instância" p/ blocos/telhas | Depende de assets .blend/GLB; prédio europeu/americano/chinês, sem interior nem etapas |
| **pttangent/dollhouse-builder** — casa de bonecas arrastável https://github.com/pttangent/dollhouse-builder | MIT no código; **assets mistos: CC0 e CC BY-NC 4.0 (não comercial)** | Parcial (trecho) — risco de licença de asset | Checks em linguagem simples (circulação, giro de porta, espaço em frente ao vaso); núcleo puro sem tela (`web/core/`) separado da renderização | **Não usar assets**: parte é CC BY-NC, contamina vídeo comercial; estética dollhouse |
| Tutorial **Procedural Buildings in Three.js** (mysimulator.uk) https://www.mysimulator.uk/content/tutorials/procedural-building-threejs-tutorial.html | Sem licença declarada no trecho | Parcial | Fórmulas fechadas de telhado 2 águas/4 águas sobre retângulo; InstancedMesh p/ janelas; PRNG com seed (mulberry32) p/ determinismo | Não copiar código sem licença; só as fórmulas (matemática não é copiável) |
| **Zkir/UrbanEye3D** (docs de telhado) https://github.com/Zkir/UrbanEye3D/blob/master/docs/features.md | Não verificado | Parcial (só doc de features) | Taxonomia de telhados (gable/hipped/skillion…) e quando straight skeleton é necessário × decomposição em retângulos | Plugin de OSM/Blender; não é biblioteca JS reutilizável aqui |

### 1.2 Editor BIM-like por código — Pascal Editor

| Fonte | Licença | Leitura | Absorver | Bloqueador |
|---|---|---|---|---|
| **pascalorg/editor** (via skill TerminalSkills e blog dopana) https://github.com/terminalskills/skills/blob/HEAD/skills/pascal-editor/SKILL.md | MIT | Parcial — README do repo não lido integralmente; schema descrito em duas fontes secundárias consistentes. **Verificar no repo antes de qualquer reuso de código** | **Schema de nós planos**: dicionário `Record<id, Node>`, cada nó com `id` prefixado por tipo, `type`, `parentId`, `visible`, `metadata`, contêineres com `children` (ids). Hierarquia Site→Building→Level→(Wall→Door/Window/Item, Slab, Ceiling, Roof, Zone, Stair). Unidades em metros, planta em `[x,z]`. Wall = start/end/thickness/height; Door/Window filhos da parede com position/width/height/sill; Slab = polygon+holes+thickness+elevation; Zone = name+polygon+ceilingHeight. Schemas zod preenchem defaults e ids. Sistemas geram geometria (WallSystem c/ mitra e recorte CSG de aberturas) | **Renderer WebGPU + React Three Fiber + Next** — não roda no pipeline headless sem GPU; estado Zustand/IndexedDB/undo é de editor. Conclusão da tarefa já antecipava: **só o modelo de dados** |

### 1.3 BIM/IFC leve

| Fonte | Licença | Leitura | Avaliação p/ vídeo |
|---|---|---|---|
| **ThatOpen/engine_web-ifc** (web-ifc) https://github.com/thatopen/engine_web-ifc/ | **MPL-2.0** (arquivos próprios; uso como dependência sem modificar é o caminho seguro) | Parcial (busca + páginas de licença de terceiros) | Parser WASM de IFC rápido, lê/escreve. Útil **só** se entrar IFC real de cliente/arquiteto. Geometria tessellada, sem etapas construtivas |
| **@thatopen/components** (That Open Engine) | MIT nas versões 3.x atuais; **ecossistema antigo IFC.js/openbim-components v1 era AGPL-3.0** — conferir a versão exata instalada | Parcial | Toolkit three.js de viewer BIM (Fragments, streaming). Viewer ≠ gerador; peso desnecessário p/ casa inventada |
| **xeokit-sdk** | **AGPL-3.0 ou comercial** | Parcial | Viewer WebGL p/ modelos grandes, formato XKT. AGPL em produto fechado/SaaS exige licença comercial — **evitar** |
| **IfcOpenShell** (+Bonsai/Blender) | LGPL-3.0 | Parcial | Toolkit C++/Python maduro, servidor. Fora do pipeline JS/Remotion; só como conversor offline eventual |
| **gkjohnson/three-bvh-csg** | MIT | Parcial (README via busca) | CSG rápido p/ recortar porta/janela em parede. **Experimental** (0.0.x): exige sólidos two-manifold, pode gerar arestas abertas. Alternativa preferida p/ vídeo: **parede segmentada** (montar a parede em trechos ao redor da abertura — determinístico, sem booleana, e ainda filma fiada a fiada). CSG só se um recorte irregular for indispensável, pré-calculado fora do frame |

### 1.4 Fontes brasileiras de regras construtivas

Lidas parcialmente via busca (trechos), escolhidas por citarem a norma/catálogo de origem.
Norma ABNT é texto pago: **nenhuma regra abaixo foi lida no texto oficial da ABNT** — são
resumos secundários consistentes entre si; antes de afirmar um número em vídeo publicado,
conferir na norma vigente ou em fonte primária (fabricante/órgão público).

- Etapas da obra: Alvena Construtora https://alvenaconstrutora.com.br/como-funciona-uma-obra ·
  Viva Decora Casa e Construção https://casaeconstrucao.vivadecora.com.br/etapas-da-obra/ ·
  Obras sem Erro https://obrasemerro.com.br/etapas-da-construcao-de-uma-casa/
- Inclinação de telhado por telha (catálogos Brasilit/Eternit/Tégula/Cerâmica União, ORSE/SE):
  https://devrives.com/pt-br/blog/roof-pitch-minimum/ · https://bimmetria.com.br/inclinacao-de-telhado/
- Verga/contraverga (NBR 8545 citada): https://www.arqpedia.com.br/posts/verga-e-contraverga ·
  https://greattengenharia.com.br/verga-e-contraverga/
- Elétrica NBR 5410 (pontos mínimos): https://fasedelta.com/calculadora-previsao-de-carga ·
  https://4dvolt.com.br/en/blog/how-many-outlets-per-room-nbr-5410
- Esgoto NBR 8160 (declividade/DN): https://suporte.unmep.com.br/docs/documentacao-tecnica/esgoto/tubulacoes ·
  https://arquitetura.vivadecora.com.br/nbr-8160/
- Reforma NBR 16280: https://luvaconstroi.com.br/blog/reforma-em-apartamento-nbr-16280-o-que-o-sindico-pode-exigir/ ·
  https://arquitetura.vivadecora.com.br/nbr-16280/


---

## 2. O que cada sistema ensina (síntese absorvível)

### 2.1 Modelo de dados plano e tipado (Pascal) × árvore de objetos
Guardar a casa como **dicionário plano de nós com ids**, não como árvore aninhada de meshes.
Vantagens p/ vídeo: (a) cada elemento tem id estável → a timeline endereça "parede W3 sobe
entre os frames 120–200"; (b) antes/depois = dois conjuntos de nós com ids correspondentes;
(c) validação e quantitativo rodam sobre dados, sem three.js; (d) serializa em JSON e o
roteiro pode citar o elemento. Hierarquia lógica site→building→level→elementos, mas
armazenamento plano.

### 2.2 Separar plano (puro) de construção (three.js) (Fachwerk3D, Offiz, Floorcery)
`plan(spec)` devolve dimensões, níveis, ajustes de regra e **issues** (ex.: "janela invade
pilar", "inclinação abaixo do mínimo da telha") rodando em Node, testável. `build(spec,
frame)` só materializa geometria. No Remotion, o plano roda uma vez; o frame só interpola
progresso/visibilidade/transformação — nunca recalcula regra nem sorteia nada.

### 2.3 Parede como segmento com aberturas filhas (Pascal, Offiz, sims-builder)
Parede = segmento start→end + espessura + altura; porta/janela = filha com offset ao longo
da parede, largura, altura, peitoril, lado de giro. Geometria da parede **segmentada** em
trechos (antes da abertura, verga acima, contraverga/peitoril abaixo, depois) dispensa CSG,
é determinística e permite animar fiada a fiada e mostrar verga/contraverga como peças.
Paredes compartilhadas entre cômodos = uma parede só (Offiz); dimensões pela linha de
centro, área útil desconta espessura.

### 2.4 Telhado por fórmula em retângulo; straight skeleton só p/ polígono livre
Para planta retangular (o caso de 90% dos vídeos): 2 águas = cumeeira no comprimento todo,
altura da cumeeira = (profundidade/2)·tan(inclinação); 4 águas = cumeeira encurtada
(comprimento − profundidade), espigões a 45° em planta; 1 água (skillion) p/ edícula/
cobertura de área. Planta em L = decompor em retângulos e unir águas (Laycock & Day, citado
nas fontes). Straight skeleton generaliza p/ qualquer polígono, mas produz telhado "correto
e estranho" em planta simples e é código difícil de manter — **não implementar** até haver
planta irregular real. Beiral (overhang) é parâmetro, não enfeite: protege parede e aparece
na conta da água.

### 2.5 Fases e quantitativos da mesma fonte (Floorcery)
`existing` × `proposed` no mesmo arquivo, com demolição e obra nova como categorias.
Quantitativos (m² de parede, litros de tinta, m² de piso, nº de blocos estimado) derivados
do spec — o número falado no vídeo e o desenho nunca divergem porque nascem do mesmo dado.
Ordem de ofícios do plano de obra vira a ordem das cenas.

### 2.6 Checks em linguagem de leigo (Floorcery, dollhouse, Offiz)
Giro de porta bloqueado, circulação < largura útil, vaso sem espaço frontal, cômodo sem
janela, tomada faltando: são **validações do spec** que podem virar conteúdo ("o erro que
ninguém vê na planta") e também protegem o vídeo de mostrar casa impossível. Checks
brasileiros devem ser reescritos a partir das regras da §3, não importados dos guias
estrangeiros desses editores.

### 2.7 Instância e orçamento de triângulos (ProceduralBuildings, Fachwerk3D)
Bloco, telha, ripa, caibro, tomada: geometria única + InstancedMesh (ou merge por material).
Telha peça a peça ≈90 mil triângulos numa casa (Fachwerk3D) — em CPU headless isso pesa;
preferir plano de telhado com textura procedural + cumeeira/peças de borda modeladas, e
reservar peça a peça p/ close de uma água só. Sombras: mapa pequeno e estático por etapa,
ou sombra falsa (blob/gradiente) — sem GPU, shadow map grande por frame é o maior custo.

---

## 3. Regras construtivas brasileiras básicas para vídeo (com origem)

> Como ler: **[NBR xxxx]** = regra atribuída à norma nas fontes secundárias lidas;
> **[catálogo]** = fabricante; **[prática]** = prática usual de obra, rotular assim no vídeo;
> **[municipal]** = varia por cidade (código de obras/zoneamento) — nunca afirmar número
> nacional. Valores são para **ilustração didática**, não dimensionamento.

### 3.1 Antes da obra
- Projeto, aprovação na prefeitura e alvará antes de construir; ART (engenheiro/CREA) ou
  RRT (arquiteto/CAU) do responsável técnico. [prática/legal — fontes de etapas]
- Sondagem do solo (SPT) define o tipo de fundação; sem ela, fundação é chute.
  Sondagem de simples reconhecimento: **[NBR 6484]**; projeto/execução de fundações:
  **[NBR 6122]**. [fontes de etapas]
- Recuos, taxa de ocupação, altura máxima e pé-direito mínimo: **[municipal]** — o vídeo
  pode mostrar "recuo frontal/lateral" como conceito, sem número universal.
- Locação da obra com gabarito e conferência do esquadro antes de escavar. [prática]

### 3.2 Fundação
- Tipos filmáveis: sapata isolada, radier (laje de fundação), estaca/broca, viga baldrame
  interligando. Escolha depende do solo e da carga — **[NBR 6122]**, decisão do projetista.
- Baldrame recebe impermeabilização p/ barrar umidade ascendente do solo p/ a parede;
  impermeabilização em geral: **[NBR 9575]**. [prática + norma citada nas fontes]
- Tubulações de esgoto/água que passam sob o piso entram **antes** do contrapiso/radier
  fechar — erro clássico de sequência p/ mostrar em vídeo. [prática]

### 3.3 Estrutura
- Sistema usual de casa: pilares + vigas + laje em concreto armado; projeto de estruturas
  de concreto: **[NBR 6118]**. Alternativas filmáveis: alvenaria estrutural (parede sustenta,
  sem pilares/vigas — **[NBR 16868]** citada nas fontes de verga) e estrutura metálica/madeira.
- Formas, armação com espaçadores (cobrimento do aço) e escoramento fazem parte da cena;
  cura do concreto e retirada de escoras seguem o projeto — não afirmar prazo único em
  vídeo (fontes citam 28 dias p/ resistência característica, mas desforma depende do
  elemento/projeto). [prática, com ressalva]
- **Nunca** mostrar bitola de ferro, seção de pilar/viga ou vão máximo como "receita":
  isso é cálculo. Mostrar o elemento e sua função, não o dimensionamento.

### 3.4 Alvenaria de vedação e aberturas
- Parede de vedação (bloco cerâmico ou de concreto) fecha o vão; quem sustenta é a
  estrutura — **[NBR 8545]** (execução de alvenaria de vedação, citada nas fontes).
- **Verga** acima de porta/janela e **contraverga** abaixo do peitoril da janela distribuem
  o esforço ao redor do vão; sem elas, trinca diagonal a ~45° nos cantos. Transpasse além
  do vão: mínimo de 20 cm de cada lado e altura ≥10 cm **[NBR 8545, via fonte secundária]**;
  prática comum usa 30 cm de cada lado, e vãos grandes pedem projeto. [fontes de verga]
- Amarração da alvenaria aos pilares (tela/ferro cabelo) e encunhamento junto à viga/laje
  evitam trinca na junta parede×estrutura. [prática]
- Espessuras usuais de parede acabada e tamanhos de bloco variam por sistema/região:
  tratar como **[prática]** com o valor adotado declarado na tela ("parede de 14 cm neste
  exemplo"), nunca como norma.

### 3.5 Cobertura
- Inclinação mínima é da **telha**, definida pelo fabricante — não há tabela única de norma
  (NBR 15575-5 cobra estanqueidade da cobertura como desempenho; NBR 15310 trata da telha
  cerâmica, sem tabela de inclinação por modelo). [fonte de inclinação]
  - Cerâmica colonial/portuguesa/romana e concreto: mínimo usual **30%** (≈16,7°)
    **[catálogo Cerâmica União/Tégula]**; portuguesa varia 28–36% por fabricante.
  - Fibrocimento ondulada 6/8 mm: mínimo **5° (8,7%)**, recomendado 15° (27%), com
    recobrimentos maiores abaixo de 10° **[catálogo Brasilit/Eternit]**; 5 mm pede 10°.
  - Metálica trapezoidal: a partir de **5%** **[catálogo Eternit]**.
  - Acima de ~45% telha cerâmica/concreto exige fixação das peças. [prática/catálogo]
- Inclinação % = altura ÷ projeção horizontal × 100; 30% = sobe 30 cm a cada 1 m. [definição]
- Estrutura do telhado (tesoura/terça/caibro/ripa em madeira ou perfil metálico), calha,
  rufo e condutor fazem parte do sistema; água pluvial: **[NBR 10844]** citada nas fontes.
- Laje impermeabilizada / telhado embutido com platibanda é alternativa filmável; exige
  caimento p/ ralo e impermeabilização **[NBR 9575]** — não é "laje plana sem caimento".

### 3.6 Instalações elétricas — [NBR 5410]
- Pontos mínimos de tomada de uso geral (item 9.5.2.2.1, via fontes secundárias):
  sala/dormitório **1 a cada 5 m de perímetro** (ou fração); cozinha/copa/área de
  serviço/lavanderia **1 a cada 3,5 m**, com pelo menos 2 sobre a bancada da pia;
  banheiro **pelo menos 1 junto ao lavatório**; varanda pelo menos 1.
- Pelo menos 1 ponto de luz no teto por cômodo. [9.5.2.1]
- Tomadas de cozinha/área molhada em circuitos exclusivos; **DR de 30 mA** nos circuitos de
  banheiro, cozinha, lavanderia, áreas externas/molhadas. [5.1.3.2.2 via fonte]
- Chuveiro e ar-condicionado: circuito exclusivo por aparelho (tomada de uso específico).
- A norma fixa quantidade/potência mínima, **não alturas**: alturas usuais (baixa ~0,30 m,
  média ~1,10 m, alta ~2,20 m) são **[prática]** e devem ser rotuladas assim.
- Eletrodutos e caixas entram na alvenaria **antes** do reboco; fiação e acabamentos depois
  da pintura. [prática/sequência]

### 3.7 Instalações hidráulicas e esgoto
- Água fria/quente: **[NBR 5626]**; esgoto sanitário: **[NBR 8160]**; pluvial: **[NBR 10844]**.
- Declividade mínima do esgoto horizontal: **2% (2 cm/m) p/ DN ≤75** e **1% (1 cm/m) p/
  DN ≥100**; máximo de 5% em subcoletores/coletor predial. **[NBR 8160, item 4.2.3.2]**
- Diâmetros mínimos de ramal de descarga: vaso **DN 100**; pia de cozinha/máquinas
  **DN 50**; lavatório/chuveiro/tanque **DN 40**. Diâmetro **não diminui** no sentido do
  fluxo. **[NBR 8160, tabela 3 via fonte]**
- Caixa sifonada/fecho hídrico barra retorno de gás/odor; ventilação do esgoto sobe acima
  da cobertura. [NBR 8160, conceito]
- Caixa de gordura recebe a pia da cozinha antes da rede; caixa de inspeção dá acesso à
  manutenção. [prática/NBR 8160]
- Teste de estanqueidade das tubulações antes de fechar parede/piso. [prática]
- Áreas molhadas (banheiro, lavanderia, box) recebem impermeabilização antes do
  revestimento, com caimento do piso p/ o ralo. **[NBR 9575]** + prática.

### 3.8 Acabamento
- Ordem usual: chapisco → emboço/reboco → contrapiso → impermeabilização de áreas
  molhadas → revestimento de piso/parede → esquadrias → forro → pintura → louças/metais →
  luminárias/espelhos de tomada. [fontes de etapas]
- Assentamento de cerâmica/porcelanato em piso interno: **[NBR 13753]** citada nas fontes.
- Desempenho da edificação habitacional (segurança, habitabilidade, sustentabilidade):
  **[NBR 15575]** — referência p/ falar de garantia/desempenho sem prometer número.
- Esquadria entra depois do reboco (com contramarco quando houver) e peitoril com
  pingadeira evita mancha na fachada. [prática]

### 3.9 Reforma de espaços em geral — [NBR 16280]
- Reforma que afeta estrutura, vedações ou sistemas (elétrica, hidráulica, gás,
  impermeabilização) pede **plano de reforma** por profissional habilitado, com ART/RRT,
  apresentado ao responsável legal (síndico, em condomínio) **antes** de começar.
  Pintura e pequenos reparos sem impacto em sistemas não pedem responsável técnico, mas
  seguem regimento interno. **[NBR 16280, via fontes; edição citada 2024]**
- Demolir parede sem saber se é estrutural é o erro central a dramatizar: em alvenaria
  estrutural **toda** parede pode sustentar. [conceito + NBR 16280]
- Sequência de reforma filmável: proteção/isolamento → demolição → instalações novas →
  fechamento (alvenaria/drywall) → impermeabilização → revestimento → pintura → marcenaria/
  louças/metais → limpeza/entrega. Drywall e forro de gesso são sistemas de vedação leve
  comuns em reforma de apartamento/loja/escritório. [prática]
- Entulho, horário, ruído e circulação de material fazem parte do plano em condomínio.
  [NBR 16280]

### 3.10 Espaços não residenciais (loja, escritório, galpão leve)
- Mesma gramática construtiva (fundação→estrutura→vedação→cobertura→instalações→
  acabamento), com ênfases próprias: vão livre maior (estrutura metálica/treliça), pé-direito
  maior, fachada/vitrine, acessibilidade e saídas de emergência seguem normas e código
  municipal/bombeiros — **[municipal/norma específica]**, não inventar largura de saída.
- Acessibilidade: **[NBR 9050]** é a referência brasileira (citada de conhecimento geral;
  não lida nesta sessão — verificar antes de citar medida em vídeo).


---

## 4. Sequência construtiva filmável (casa do zero)

Cada etapa é um estado do mesmo spec; o vídeo avança `stage` e interpola `progresso`
(0→1) por grupo de elementos. Câmera vertical: preferir vista 3/4 alta com corte
(dollhouse: remover parede frontal e cobertura quando a cena é interior), planta 2D
sincronizada em faixa inferior/superior, e régua/medida em overlay 2D (Remotion), não
texto 3D. Mesma câmera no antes/depois.

| # | Etapa | O que aparece em cena | Transição / truque visual | Regra que a etapa ensina (origem) |
|---|---|---|---|---|
| 0 | Terreno e projeto | Lote, recuos sombreados, planta 2D sobre o terreno | Planta "desenha" e projeta no chão | Recuo/ocupação são municipais; projeto+alvará antes [§3.1] |
| 1 | Serviços preliminares | Limpeza, gabarito de madeira com linhas, ligações provisórias | Linhas do gabarito surgem e conferem esquadro | Locação e esquadro [prática] |
| 2 | Fundação | Escavação (corte no terreno), sapatas/radier, baldrame, tubulação sob o piso | Terreno em corte (clipping) p/ ver o enterrado | Sondagem define fundação [NBR 6122/6484]; impermeabilizar baldrame [NBR 9575] |
| 3 | Estrutura | Pilares, vigas, laje (formas→armação→concreto em 3 sub-passos) | Armação em raio-X dentro da forma, depois concreto cobre | Esqueleto sustenta; parede só veda [NBR 6118 conceito] |
| 4 | Alvenaria | Paredes fiada a fiada, vãos reservados, verga/contraverga destacadas | Fiadas sobem por parede; verga entra em cor de destaque | Verga/contraverga × trinca 45° [NBR 8545] |
| 5 | Cobertura | Estrutura do telhado, ripas, telhas água a água, calha/rufo | Uma água por vez; régua de inclinação em overlay | Inclinação mínima da telha [catálogo] |
| 6 | Instalações embutidas | Eletrodutos/caixas (amarelo), água (azul), esgoto (laranja/marrom) em raio-X da parede/piso | Parede fica translúcida; tubos "correm" no sentido do fluxo | Tomadas por perímetro [NBR 5410]; declividade/DN [NBR 8160] |
| 7 | Reboco e contrapiso | Chapisco→reboco alisando a parede; contrapiso com caimento p/ ralo | Textura troca por varredura | Ordem dos revestimentos [prática] |
| 8 | Impermeabilização | Manta/argamassa polimérica em banheiro/lavanderia/laje, subindo nas paredes | Camada colorida que depois some sob o piso | Área molhada impermeabiliza antes do revestimento [NBR 9575] |
| 9 | Revestimentos e esquadrias | Piso peça a peça em padrão, azulejo, portas/janelas entram nos vãos | Padrão de assentamento animado | Caimento p/ ralo; peitoril c/ pingadeira [prática] |
| 10 | Pintura, forro, louças e metais | Cor por ambiente, forro, vaso/pia/chuveiro, luminárias, espelhos | Antes/depois por ambiente com wipe | DR em área molhada [NBR 5410] ao ligar o chuveiro |
| 11 | Entrega | Fachada pronta, quintal, casa "acende" à noite | Pull-back final; planta vira selo | Habite-se/vistoria [prática/legal] |

**Reforma de espaço (variante):** 0 estado atual (foto/planta) → 1 proteção e demolição
(elementos `existing` somem em vermelho/hachura) → 2 instalações novas → 3 fechamento
(alvenaria/drywall) → 4 impermeabilização → 5 revestimento → 6 pintura/marcenaria →
7 antes/depois com a **mesma câmera** e wipe. Regra-âncora: plano de reforma e ART/RRT
quando mexe em sistema/estrutura [NBR 16280].

**Antes/depois (qualquer escala):** dois specs (`existing`, `proposed`) com ids
correspondentes; transição por wipe/morph de câmera idêntica; elementos demolidos em
vermelho translúcido, novos em verde/azul translúcido durante a transição (convenção de
desenho de reforma absorvida do Floorcery).

---

## 5. Spec de dados proposto (próprio, inspirado — não copiado)

TypeScript puro, sem React/three no spec. Metros, Y para cima, planta em XZ.
Determinístico: ids fornecidos pelo autor do episódio (ou derivados por contador), seed
explícita p/ qualquer variação; proibido `Math.random()`/`Date.now()` no caminho do frame.

```ts
type Id = string;
type Phase = 'existing' | 'proposed';
type Stage = 'terreno'|'preliminares'|'fundacao'|'estrutura'|'alvenaria'|'cobertura'
           | 'instalacoes'|'reboco'|'impermeabilizacao'|'revestimento'|'acabamento'|'entrega'
           | 'demolicao'; // reforma

interface Spec {
  version: 1;
  seed: number;
  lot: { polygon: [number, number][]; setbacks?: { front: number; side: number; back: number } };
  levels: Level[];
  nodes: Record<Id, Node>;          // dicionário plano (padrão Pascal, reimplementado)
  timeline: Cue[];                   // roteiro: o que entra quando
  claims: Claim[];                   // cada número dito no vídeo, com origem
}

interface Level { id: Id; name: string; elevation: number; height: number } // pé-direito

type Node =
  | Wall | Opening | Slab | Roof | Foundation | Column | Beam | Zone
  | MepRun | Fixture | FinishLayer | FurnitureRef;

interface Wall {
  id: Id; type: 'wall'; levelId: Id; phase: Phase;
  start: [number, number]; end: [number, number];   // linha de centro, planta XZ
  thickness: number; height: number;
  system: 'alvenaria-vedacao' | 'alvenaria-estrutural' | 'drywall' | 'existente';
  finish: { inside: string; outside: string };       // ids de material
}
interface Opening {
  id: Id; type: 'opening'; wallId: Id; phase: Phase;
  kind: 'porta' | 'janela' | 'vao';
  offset: number;            // do início da parede ao centro do vão
  width: number; height: number; sill: number;       // peitoril (0 p/ porta)
  swing?: 'esquerda' | 'direita' | 'correr' | 'fixa';
  lintel: boolean;           // verga; sillBeam p/ contraverga
  sillBeam: boolean;
}
interface Slab { id: Id; type: 'slab'; levelId: Id; phase: Phase;
  polygon: [number, number][]; holes?: [number, number][][]; thickness: number; elevation: number }
interface Roof { id: Id; type: 'roof'; levelId: Id; phase: Phase;
  kind: 'duas-aguas' | 'quatro-aguas' | 'uma-agua' | 'embutido-platibanda' | 'laje-impermeabilizada';
  footprint: [number, number][];          // retângulo ou decomposição em retângulos
  slopePercent: number;                  // % — validado contra a telha
  tile: 'ceramica' | 'concreto' | 'fibrocimento-6mm' | 'metalica';
  overhang: number; ridgeDirection: 'x' | 'z';
}
interface Foundation { id: Id; type: 'foundation'; phase: Phase;
  kind: 'sapata' | 'radier' | 'estaca' | 'baldrame';
  polygon?: [number, number][]; depth: number; waterproofing: boolean }
interface Column { id: Id; type: 'column'; levelId: Id; phase: Phase;
  at: [number, number]; section: [number, number]; height: number } // seção é ilustrativa
interface Beam { id: Id; type: 'beam'; levelId: Id; phase: Phase;
  start: [number, number]; end: [number, number]; section: [number, number]; elevation: number }
interface Zone { id: Id; type: 'zone'; levelId: Id; phase: Phase;
  name: string; use: 'sala'|'quarto'|'cozinha'|'banheiro'|'lavanderia'|'loja'|'escritorio'|'externo';
  polygon: [number, number][] }
interface MepRun { id: Id; type: 'mep'; phase: Phase;
  system: 'eletrica' | 'agua-fria' | 'agua-quente' | 'esgoto' | 'pluvial' | 'gas';
  path: [number, number, number][];      // 3D, já com declividade embutida no Y
  dn?: number;                            // mm, p/ esgoto/água
  circuit?: string;                       // p/ elétrica
}
interface Fixture { id: Id; type: 'fixture'; phase: Phase; // vaso, pia, chuveiro, tomada, luz
  kind: string; at: [number, number, number]; rotationY: number; size: [number, number, number] }
interface FinishLayer { id: Id; type: 'finish'; phase: Phase;
  appliesTo: Id; layer: 'chapisco'|'reboco'|'impermeabilizacao'|'piso'|'azulejo'|'pintura'|'forro';
  material: string }

interface Cue { stage: Stage; nodeIds: Id[]; from: number; to: number; // frames
  action: 'rise'|'fade'|'wipe'|'xray'|'highlight'|'demolish'; label?: string }
interface Claim { text: string; value: string;
  source: { kind: 'nbr'|'catalogo'|'pratica'|'municipal'; ref: string } }
```

**Validações do `plan(spec)`** (issues, não exceções — viram alerta ou conteúdo):
inclinação < mínimo da telha; abertura sem verga/contraverga; esgoto com declividade
< mínimo p/ o DN ou DN diminuindo no fluxo; tomadas abaixo do mínimo NBR 5410 por
perímetro/uso da zona; porta com giro invadindo móvel/parede; zona molhada sem camada de
impermeabilização; parede estrutural marcada p/ demolição sem responsável técnico
(claim obrigatório); vão de janela encostando em pilar sem folga declarada.

**Render determinístico:** `build(spec, frame)` lê `timeline` e devolve grupos nomeados
por etapa/sistema; progresso é função pura do frame; geometria repetida via InstancedMesh/
merge; materiais chapados (MeshLambert/Standard simples) com textura procedural gerada
uma vez (CanvasTexture) — sem path tracing, sem WebGPU, sem pós-processamento pesado.
Corte/raio-X por `clippingPlanes` ou material translúcido, nunca por CSG em tempo de frame.

---

## 6. Riscos e limites

1. **Não é projeto estrutural/elétrico/hidráulico.** Seções de pilar/viga, ferragem,
   bitola de fio, disjuntor, diâmetro além dos mínimos citados e qualquer vão são
   ilustrativos. Disclaimer fixo no vídeo e na descrição; obra real = profissional
   habilitado com ART/RRT, projeto aprovado e norma vigente.
2. **Norma citada de fonte secundária.** ABNT é paga e muda de edição (ex.: NBR 16280
   citada como 2024; NBR 5410 como 2004 corrigida). Antes de publicar número, conferir
   edição vigente; no vídeo, citar "NBR xxxx" sem reproduzir texto da norma.
3. **Código municipal manda** em recuo, ocupação, altura, pé-direito e uso. Vídeo nacional
   não pode prometer número local; mostrar conceito e mandar conferir na prefeitura.
4. **Licenças:** MIT (Pascal, sims-builder, Floorcery, Offiz, Fachwerk3D, three-bvh-csg)
   permite uso comercial mantendo aviso de copyright — mas este estudo **não copia código**;
   se um dia copiar trecho, registrar origem e licença no repo. MPL-2.0 (web-ifc) só como
   dependência sem modificar. AGPL (xeokit, IFC.js antigo) **fora**. Assets: dollhouse tem
   CC BY-NC (não comercial) e Floorcery tem produtos de marca — não usar asset de terceiros
   sem checar item a item. Texturas/modelos próprios ou CC0 verificados.
5. **Headless sem GPU:** WebGPU (Pascal) e path tracing (Offiz) estão fora; sombras e
   antialiasing custam CPU — orçamento de triângulos por cena, instância p/ repetidos,
   textura procedural pequena, render em 1080×1920 com supersampling só se o tempo permitir.
6. **Determinismo:** seed explícita, PRNG próprio, nada de relógio/aleatório no frame;
   geometria pré-calculada no `plan`, frame só interpola. Mesmo spec + mesmo frame =
   mesmo pixel (dentro da mesma versão de three.js — fixar versão).
7. **CSG experimental** (three-bvh-csg): evitar no caminho principal; parede segmentada
   resolve abertura e ainda ensina verga/contraverga. CSG só pré-calculado e conferido.
8. **Realismo × clareza:** casa "de verdade" em vídeo vertical pede corte dollhouse,
   cores por sistema (elétrica amarela, água azul, esgoto laranja) e overlay de medida —
   convenção didática declarada, não fotorrealismo. Não prometer "como vai ficar" de obra
   real a partir do modelo.
9. **Escopo que não entra sem nova frente:** cálculo estrutural, orçamento/SINAPI com preço,
   cronograma real de obra, aprovação em prefeitura, IFC de cliente, terreno inclinado
   complexo, fundação profunda detalhada, instalações de gás/GLP além do conceito.
10. **Manutenção:** repos citados são jovens e mudam rápido (vários criados em 2026);
    tratar como referência de leitura, não dependência. A dependência real é só three.js
    (MIT) + Remotion, já no pipeline.

## 7. Próximos passos sugeridos (não executados)

1. Protótipo mínimo: spec de casa térrea retangular (2 quartos) + `plan()` com as
   validações da §5 + 3 etapas filmadas (fundação, alvenaria c/ verga, cobertura c/
   inclinação) p/ provar custo de render headless.
2. Biblioteca de materiais/cores por sistema e overlay de medidas no Remotion.
3. Roteiro-piloto usando só claims com origem da §3, com disclaimer.
4. Só depois: reforma de banheiro/cozinha (antes/depois) e espaço comercial simples.
