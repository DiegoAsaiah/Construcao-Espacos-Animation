---
name: interiores-transformacao
description: Vídeos verticais de construção e transformação de espaços — interiores/marcenaria, construção de casa do zero e reforma de espaços (comercial, quintal, fachada) — em Remotion + three.js determinístico, medidas reais em mm/m, assets CC0, PBR/HDRI, encaixe exploded invertido, cotas, antes/depois. Usar quando Diego pedir vídeo de cômodo, marcenaria planejada, obra, casa do zero, reforma ou espaço transformado.
---

# Construção e Transformação de Espaços — skill própria

Compilada em 2027-01-01 a partir de estudo profundo com leitura integral das fontes
(ver `docs/estudo-a` a `estudo-f` no repositório deste projeto). Cada regra cita a
origem. Não copiar código de terceiros sem licença compatível; absorver regras,
arquitetura e constantes com origem registrada.

## 0. Os três formatos

1. **Interiores / marcenaria** — cômodo pequeno com medidas reais, antes ruim,
   móveis planejados encaixando um a um, depois transformado, narração com opinião
   (formato de referência: @mestrezeca_).
2. **Construção de casa do zero** — terreno → fundação → estrutura → paredes →
   telhado → instalações → acabamento → entrega, etapa a etapa com a regra que
   cada etapa ensina.
3. **Construção/reforma de espaços** — comercial, quintal, fachada, área gourmet,
   garagem: antes/depois com a mesma câmera, fases existing/proposed
   (origem: Floorcery, estudo F).

Regra-mãe dos três: **o vídeo é função pura `spec + frame → cena`**. Nenhum editor
pronto vira motor; dos editores absorve-se modelo de dados e validações, não o
runtime (estudo F, veredito). Editor é interativo e orientado a relógio; render é
determinístico por frame.

## 1. Contrato de determinismo (governa tudo)

Origem: skill remotion-3d (gang-of-beads, MIT) + auditoria CloudAI-X/drei (estudo A).

- Tudo deriva de `useCurrentFrame()` passado como props. Acumulação, delta,
  `performance.now`, `setAnimationLoop`, `Timer` e `useFrame` acumulativo são bug.
- Aleatoriedade só com seed explícita: `random(seed)`, nunca `Math.random`.
- Assets (GLTF, HDRI, fonte) com `delayRender`/`continueRender` ou gate equivalente;
  nada de fetch remoto durante o render (preset HDRI remoto, Draco via CDN e fonte
  remota são proibidos — decoder e fonte locais).
- Câmera só programática, um movimento por cena.
- Headless: `--gl=angle` (SwiftShader), concorrência baixa em 3D pesado, um render
  de cada vez.
- Rejeitar: WebGPU/TSL (sem GPU), label DOM (Html/CSS2D não existe no canvas),
  resolução adaptativa, interação/XR, pós pesado por padrão.
- Mixer de animação de asset só por seek absoluto `frame/fps` (adaptação nossa,
  não prescrição de fonte).
- drei: `Line` é determinístico por props (planta/cotas). `Text` suspende na fonte:
  fonte local + `characters` + gate. `useGLTF`: Draco padrão aponta para CDN —
  decoder local ou modelo sem Draco. `Billboard`/`ContactShadows` têm `useFrame`
  interno de estado absoluto: só usar após teste de disparo 1×/frame com pose
  determinística. `ContactShadows frames={1}` é proibido em reveal de construção
  (a sombra congelaria antes da peça chegar).

## 2. Spec de dados (a entrada de todo episódio)

Arquitetura comum a marcenaria, planta e casa (estudos B, C, F):
**spec → motor puro determinístico → lista plana de peças → vistas**.
3D, cotas, quantitativos e timeline são vistas da mesma lista, nunca fontes
paralelas de verdade.

- **Unidades:** marcenaria em **mm inteiros** (Esquadro/furniture-designer);
  planta/casa em **metros** na spec, convertendo na borda (Pascal/Fachwerk3D:
  1 unidade = 1 m). Nunca misturar na mesma estrutura sem campo de unidade.
- **Nós planos e tipados** em dicionário por id, não árvore de objetos vivos
  (Pascal Editor schema, estudo F): `site → building → level → wall/slab/roof/zone`,
  parede como segmento com aberturas filhas (`wallId + centerOffset`, peitoril,
  largura, altura — base openPlan3D simplificada, estudo C; abertura por offset em
  cm/mm, não fração 0–1, para a cota sair exata).
- **Timeline fora da planta:** a spec descreve o estado final e as fases
  (existing/proposed, etapa construtiva); o frame decide o que já entrou.
- **`claims` com origem obrigatória:** todo número falado/mostrado (medida, prazo,
  inclinação, bitola) carrega fonte na spec. Sem origem, não entra no roteiro.
- **Validação no `plan()`:** motor puro valida e devolve warnings ou clamp
  declarado (Esquadro faz clamp que conserta spec inválida; furniture-designer
  devolve warnings — preferir warnings visíveis a conserto silencioso).
- Separar `planHouse/planRoom` (puro, testável em Node) de `buildScene`
  (three.js) — padrão Fachwerk3D (estudo F). Grupos nomeados por etapa para
  desmontar/montar passo a passo (`fullFrame`).

## 3. Marcenaria paramétrica (formato 1)

Origem: Esquadro (MIT) e furniture-designer (MIT), leitura integral (estudo B).

- Famílias: armário (colunas × faixas gaveta/porta/vão), mesa/bancada, gavetão,
  nicho, cama planejada. Composição aberta quando a família fechada não cobre:
  árvore fixed/flex com transform por módulo (furniture-designer).
- **Gap de 3 mm** entre frentes (os dois motores convergem).
- Porta: sobreposta (Esquadro) ou inset (furniture) — escolher por episódio e
  manter; caneco de dobradiça Ø35 a 22,5 mm da borda; 2–5 dobradiças conforme
  altura da folha; folha automática 2 se largura > 520 mm; abertura ~104°.
- Gaveta: 12,7–13 mm por lado para corrediça; caixa ~30 mm mais baixa que a
  frente; corrediça em múltiplos de 50 mm (150–550); curso ~70% na animação de
  abertura (não abrir até bater).
- Fundo 6 mm em rasgo; sistema 32 com datum único e fileira a 37 mm quando
  prateleira regulável aparecer.
- Ferragens, fita de borda e cavilhas **derivadas da geometria**, nunca digitadas
  à parte — se a peça muda, a ferragem acompanha.
- Veio da madeira com UV em mm do mundo (tile ~700 mm no viewer do Esquadro):
  textura não estica quando o painel cresce.
- Limites honestos: só retângulos ortogonais; sem correr/vidro/curva nos motores
  estudados — porta de correr e vidro são construção nossa, validadas em prévia.
- Cena de chapa/corte (nesting guilhotina, kerf 3 mm, chapa BR 2750×1840) é
  beat opcional de "de onde sai o móvel", não obrigação.

## 4. Planta, paredes e aberturas (formatos 1–3)

Origem: blueprint3d-modern e openPlan3D, ambos MIT no código (estudo C).

- Parede = segmento de linha de centro com espessura e altura próprias
  (openPlan3D: padrão 15/280 cm; espessura visual mínima de 15 cm para leitura
  em tela pequena). Planta em cm no motor de planta, convertendo na borda.
- **Furo sem CSG:** parede 3D fatiada em caixas ao redor dos vãos (openPlan3D).
  Determinístico, barato e filma fiada a fiada com verga/contraverga. CSG
  (three-bvh-csg) fica fora salvo necessidade provada (estudo F).
- Porta/janela são aberturas semânticas com tipo, não item decorativo: 8 tipos de
  porta e 5 de janela no catálogo estudado; defaults registrados na spec.
- Cômodo detectado por ciclo de paredes; área eixo-a-eixo **infla** o número —
  área falada na narração usa medida interna, não a do detector.
- Snap de autoria (grade 25 cm, fino 10 cm, magnético, 45°) é ferramenta de
  escrita da spec, não entra no render.
- **Assets dos planners não herdam a licença do código:** GLB/texturas do
  blueprint3d vêm de CDN externa sem licença no repo — proibidos em vídeo.
  openPlan3D: 204 GLB Kenney CC0 com proveniência por SHA-256 utilizáveis;
  texturas ambientCG CC0 com proveniência declarada.

## 5. Construção de casa do zero (formato 2)

Origem: estudo F (Fachwerk3D, sims-house-builder, Floorcery, Offiz, Pascal
schema; regras brasileiras com origem por regra).

Sequência filmável em 12 etapas, cada uma com truque visual e regra ensinada:
terreno/locação → fundação → estrutura → alvenaria → cobertura → instalações
elétrica → instalações hidráulica → revestimento → esquadrias → pintura →
marcenaria → entrega. Variante reforma: existing → demolição seletiva →
proposed, mesma câmera no antes/depois.

Regras brasileiras absorvidas (norma via fonte secundária — texto oficial ABNT
não lido; prática rotulada como prática; municipal sem número universal):
- Fundação depende de sondagem (NBR 6484/6122): nunca afirmar tipo de fundação
  sem dizer "depende do solo".
- Estrutura (NBR 6118): conceito visual apenas, **nunca dimensionamento**.
- Verga/contraverga (NBR 8545): transpasse ≥ 20 cm (prática 30 cm); trinca a
  45° no canto do vão é o beat visual.
- Inclinação de telhado por catálogo da telha: cerâmica/concreto ~30%;
  fibrocimento 6/8 mm mínimo 5°, recomendado 15° (Brasilit); metálica ~5%.
  Telhado 2/4 águas por fórmula fechada; straight skeleton só para polígono livre.
- Elétrica (NBR 5410): tomada a cada 5 m em sala/quarto, 3,5 m em cozinha;
  DR 30 mA em área molhada. Alturas de tomada/interruptor são prática, não norma.
- Esgoto (NBR 8160): declividade 2% DN≤75, 1% DN≥100; vaso DN100, pia DN50,
  lavatório DN40; DN nunca diminui no sentido do fluxo.
- Impermeabilização (NBR 9575) e desempenho (NBR 15575) como beats de
  "o que ninguém vê e cobra depois".
- Reforma (NBR 16280): plano de reforma e ART/RRT quando mexe em estrutura ou
  sistema — dizer isso quando o episódio mostrar demolição estrutural.

**Disclaimer fixo do formato:** não é projeto estrutural, elétrico ou hidráulico;
medidas e regras são ilustrativas e obra real exige profissional responsável.
BIM/IFC (web-ifc/That Open) só entra se houver IFC real de cliente; xeokit
(AGPL/comercial) fora.

## 6. Encaixe: exploded invertido (a assinatura visual)

Origem: padrão exploded Goodhandover (MIT) invertido (estudo D).

- Fórmula base: `pos = home + offset × q`, `q = ease.inOut(clamp(p×1.3 − i×0.06))`.
  Invertida para assembly: `pos = home + offset × (1 − a_i(frame))`, offset no
  **eixo de inserção** da peça (gaveta entra de frente, painel desce de cima,
  bloco assenta de cima), spring com delay por **ordem construtiva**
  (base → painéis → frentes → ferragens).
- **Sem overshoot na translação:** overshoot penetra a peça vizinha. Clamp na
  posição final + settle secundário (escala/rotação mínima, som de clique).
- Duas fases por peça: viagem (rápida, anticipation) e inserção (curta, precisa),
  depois hold. Parafuso gira `voltas = distância/passo`.
- Stagger com sobreposição alta; labels projetados com teto de 4–7 simultâneos;
  spread grande estoura tela vertical estreita — testar no enquadramento 9:16.
- Peça = mesh separada com pivô sensato. Otimização que funde peças destrói o
  formato (ver §8).

## 7. Assets, materiais e luz (o "bonito" sustentável)

Origem: estudo E (Poly Haven, ambientCG, Kenney, Quaternius, KayKit) e estudo A.

- **REGRA (Diego, 01/01/2027): evitar procedural.** Procurar o máximo de
  coisas grátis na internet para usar (modelos, objetos, texturas, HDRI,
  ambiente); procedural apenas se não encontrar ou se não tiver grátis, com
  justificativa registrada no manifesto por item (o que procurou, onde, por
  que não serviu). Marcenaria sob medida pode ser paramétrica por ser medida
  do projeto, mas materiais, ferragens e objetos vêm de assets grátis quando
  existirem.
- **Regra anti-procedural (Diego, 2027-01-01): evitar criar coisas
  procedurais.** Procurar o máximo de assets grátis na internet e usar
  asset pronto sempre que existir grátis com licença compatível. Procedural
  só quando não encontrar ou não tiver grátis, com justificativa registrada
  no manifesto por item (o que foi procurado, onde, e por que nenhum asset
  grátis serviu). Objetos, móveis, eletros, decoração, texturas, HDRI e
  ambiente priorizam assets grátis CC0. Exceção estrutural: marcenaria e
  construção paramétricas por medida (§3 e §5), porque móvel planejado e
  casa sob medida não existem em biblioteca — mesmo nesses casos, ferragens,
  eletros, texturas e props ao redor vêm de asset grátis.
- **Só CC0 por padrão.** CC-BY só com crédito na descrição + manifesto. NC, ND,
  Editorial e "free" sem licença clara: fora.
- **Poly Haven** (CC0 total; logos/renders de exemplo não são CC0; scraping
  proibido): móveis PBR herói, texturas, HDRI de interior. API sem chave com
  User-Agent único obrigatório; HDRI/textura 1–2K bastam (24K é inviável);
  escala conferida por `dimensions`/`polycount`.
- **Mint 3D Models (`mintdotgg/free-3d-models`, CC0 1.0 Public Domain,
  8.529 modelos realistas em `.glb` direto via `catalog.json`):** excelente
  fonte complementar para itens de banheiro, cozinha e casa que não existem na
  Poly Haven (vaso sanitário, vaso suspenso, pia de coluna, cuba de pedra,
  torneira, ducha de chuva, saboneteira, shampoo, toalha dobrada, gabinete).
  Sempre normalizar escala por `THREE.Box3` e conferir orientação nos frames.
- **ambientCG** (CC0 1.0, inclusive previews): superfícies — madeira, piso,
  azulejo. ZIP com mapas; **three.js sempre NormalGL**, nunca NormalDX.
  Sem licença dentro do ZIP: o manifesto é a prova.
- **Kenney Furniture Kit** (CC0, 140 modelos low-poly, logo proibido): props de
  fundo. Download humano no navegador (robots pede a agentes não ler downloads),
  guardar LICENSE.txt.
- **KayKit Furniture Bits FREE** (CC0, 50+ modelos, atlas 1024): alternativa
  low-poly coesa. Versões pagas fora do padrão.
- **Quaternius condicional:** kit pode ser CC0 ou QAL (proíbe redistribuir o
  asset); só entra se o `.txt` dentro do zip disser CC0. Sem glTF nos packs de
  interior: conversão FBX→GLB entra no custo.
- Móvel planejado não existe em biblioteca: marcenaria é procedural (§3);
  asset pronto é cama, sofá, cadeira, eletro, decoração.
- **Manifesto de assets obrigatório** por episódio: nome, autor, URL, licença,
  data, hash, escala aplicada; item procedural exige justificativa de busca sem asset grátis compatível. Sem manifesto, asset não entra no render.
- PBR: `map` em sRGB; normal/roughness/metalness/AO lineares; escalar = 1 com
  mapa; repeat = superfície ÷ tile físico; HDRI equiretangular em
  `scene.environment` (background só se combinar com a cena).
- Luz de interior: point/spot são candela (valores a centenas); RectAreaLight
  para janela (sem sombra, exige init LTC); caixa de sombra direcional dimensionada
  ao cômodo (±5 perde cômodo maior); nunca ligar/desligar luz nem alternar
  castShadow/transparent em runtime (recompila shader); AO/lightmap assado em vez
  de AO de tela; transmission dobra o custo dos opacos — vidro simples por padrão.
- Tone mapping ACES/AgX + PMREM/HDRI 1K + sombra única congelada onde a cena é
  estática: ~80% do bonito a custo quase zero por frame (estudo de repos).
  Pós-processamento é o item mais caro em SwiftShader: só com A/B de 1 frame.
- **Ambiente real obrigatório — proibido "cubo branco olhando pro nada"
  (regra 01/01/2027):** toda cena de interior tem que parecer um ambiente
  habitado, nunca uma caixa branca flutuando no vazio:
  1. **Vista real pela janela:** céu azul visível no ângulo da câmera +
     vizinhança/entorno (prédios, casas, árvores) + sacada/varanda, além de
     cortina ou persiana na janela (não depender só do HDRI quando a câmera
     olha de cima para baixo e corta o horizonte).
  2. **Corredor externo na porta:** trecho mínimo de piso e parede fora da
     porta para ela nunca abrir para o vazio.
  3. **Acabamento interno completo:** parede de destaque em tom/textura
     diferente (cimento queimado, ripado, tom areia), tapete no piso,
     rodapé, rodateto/sanca ou faixa de teto parcial.

## 8. Otimização glTF para headless

Origem: glTF-Transform e meshoptimizer/gltfpack, MIT (estudo D).

- `inspect` primeiro; defaults do `optimize` podem não servir.
- **SwiftShader inverte a prioridade:** meshopt/Draco não melhoram framerate e
  em CPU viram custo de decode. Otimizar tempo/frame (triângulos, draw calls,
  overdraw, shader, sombras), não bytes. Compressão só para distribuição, por
  último, sempre a partir do original (perda acumulativa).
- Simplify só em peça pesada, erro 0.0001–0.001; marcenaria já é low-poly e
  simplify come bevel/encaixe. Instance só para repetido ≥ 5. Textura ≤ 1024
  reusada/WebP.
- **Preservar identidade e pivô das peças:** join/flatten/fusão e poda destroem
  o assembly. Otimizar dentro da peça, manter nomeados, conferir a árvore
  depois de cada passo.

## 9. Câmera, cotas e antes/depois

- Rig declarativo próprio: shots como dados `[{frame, eye, target, fov, ease}]`,
  spline entre shots, zoom em log, spring para assentar. Libs de damping/relógio
  quebram o determinismo; camera-controls só para autoria de enquadramento.
- Interior: câmera lenta, um movimento por cena, altura de olho ~1,6 m ou
  maquete isométrica declarada; parede da frente removida/rebaixada é convenção
  visual assumida (dollhouse), não erro.
- Cotas: drei `Line` + `Text`/`Billboard` (após teste do §1) ou overlay 2D
  projetado; cota externa linha+tick+rótulo (viewer do Esquadro); medida na tela
  = medida real do parâmetro, sempre.
- Antes/depois: clipping plane numa cena só (metade do custo) ou wipe; mesma
  câmera, mesma luz, só o espaço muda. Personagem quadrado do Abre e Vê pode
  viver o espaço quando o formato pedir escala humana.

## 10. Roteiro, narração e som

- Gancho com a dor/medida nos primeiros segundos ("quarto de 2,80 por 2,60 e a
  cama não cabia"); cada beat de narração = uma peça/etapa entrando; número
  falado vira cota/selo no mesmo frame.
- Voz padrão da conta quando for Abre e Vê (voice ID travado na skill
  abre-e-ve-formato); texto único por lote. Efeitos ≥ 10 dB abaixo da voz,
  loudnorm ≈ −14 LUFS. Som de encaixe/clique no frame do assentamento.
- Opinião com regra: toda afirmação técnica do roteiro tem origem em `claims`
  (§2). Prática de obra é rotulada como prática, norma como norma, catálogo
  como catálogo.

## 11. Produção, gates e auditoria

Mesmo protocolo do Abre e Vê, sem atalho:

1. Spec + roteiro com fontes → aprovação de Diego.
2. Grade de imagens (frames-chave do antes/durante/depois) → aprovação antes
   de renderizar.
3. Prévia rápida com som → aprovação.
4. Render final um de cada vez, arquivo versionado (v2, v3...), antigos com
   mesmo nome apagados.
5. **Protocolo de Auditoria Obrigatória** (início/meio/fim) com Matriz de
   Evidência Técnica: variável/hook/componente/trecho exato para determinismo,
   medidas, licenças/manifesto, câmera, encaixe, voz e mix. Só marcar aprovado
   com evidência real; falha cita o trecho e reescreve. Sem 100%, não encerra.
6. QC frame a frame: peça penetrando vizinha, cota divergente da spec, asset
   fora de escala, label cortado no 9:16, sombra congelada errada, disclaimer
   presente no formato casa/reforma estrutural.

## 11A. Regra de qualidade herdada do Abre e Vê (Diego, 01/01/2027)

Diego confirmou em 01/01/2027: **a regra de qualidade usada no Abre e Vê se
aplica integralmente a esta frente** (interiores, construção de casa e
construção de espaço). Sem exceção e sem atalho:

- **Protocolo de Auditoria Obrigatória, zero suposições**, em três momentos:
  início, meio e fim. Proibido escrever, editar ou aprovar código de animação
  sem a Matriz de Evidência Técnica preenchida citando variável, hook,
  componente e trecho exato. Só marcar aprovado com evidência real; falha cita
  o trecho problemático e reescreve. Sem 100% aprovado, não encerra.
- **Grade de imagens aprovada antes de renderizar.** Sem aprovação da grade
  por Diego, sem render.
- **Prévia rápida aprovada antes do render final.** Final 1080x1920 só depois
  do ok de Diego na prévia.
- **Voz fixa padrão da frente (regra Diego, 01/01/2027):** **`Charon`**
  (Gemini TTS `gemini-2.5-flash-preview-tts`, português do Brasil, gerada em
  **texto único por lote**). Auditoria só marca voz aprovada citando
  `Charon` e o arquivo gerado; afirmar "voz padrão" sem isso é falha.
  *(Obs.: caso use a VM Linux do Abre e Vê com `avocado_v2`, o ID legado lá
  era `avocado_v2:vdc_5723_pt_br`, mas a voz fixa escolhida por Diego para
  esta frente é `Charon`.)*
- **SFX pelo menos 10 dB abaixo da voz**, conferido por medição de RMS dos
  stems antes de entregar. Efeito nunca cobre a voz; ducking forte.
- **Loudnorm -14 LUFS**, pico até -1 dBTP, narração original muxada por cima
  do vídeo em prévia e final, nunca confiar no áudio embutido do render.
- **Arquivos versionados** v2, v3, v4, v5 em nome novo; apagar arquivos antigos
  com o mesmo nome para o aparelho de Diego nunca mostrar versão em cache.
- **Render um de cada vez**, com prioridade para a data de publicação mais
  perto; renders paralelos disputam a máquina e atrasam tudo.
- **Verificar o arquivo exato enviado** antes de dizer pronto: extrair frames,
  medir áudio e conferir o arquivo final, não uma cópia anterior.
- **Fontes confiáveis** para todo número e regra construtiva; prática de obra
  rotulada como prática, norma como norma, catálogo como catálogo.
- **Pedaço por pedaço com aprovação de Diego**: roteiro, grade, prévia e final
  são gates separados; nada avança sem o ok dele.

## 11B. Agentes obrigatórios de colisão, som, iluminação/textura e otimização (Diego, 01/01/2027)

Diego apontou na prévia da lavanderia v5 (01/01/2027): muitas coisas se
sobrepondo e se atravessando, e efeitos sonoros altos e sintéticos abafando
a voz. Regra permanente, vale para toda produção desta frente:

### Agente supervisor de colisão/penetração (obrigatório)

- Toda produção tem um **agente dedicado só a supervisionar colisão**:
  revisar frames e animação procurando objetos se sobrepondo, se atravessando,
  penetração entre peças, clipping, interseção indevida, peça passando por
  parede/móvel/asset vizinho e encaixe que invade o espaço de outra peça.
- Revisão em três momentos, junto do protocolo de auditoria: spec/layout
  antes de animar, grade de frames antes do render e prévia/final frame a
  frame nos beats de movimento (encaixe, abertura, deslize, subida).
- **Nada entrega com atravessamento visível.** Achou penetração, corrige a
  cena (posição, escala, trajetória, ordem de encaixe) e re-revisa; não
  esconde com câmera nem com corte.
- **Props ancorados no móvel-pai (regra 01/01/2027):** todo prop apoiado em
  outro móvel (relógio, luminária, caderno, planta na bancada; cesto no
  nicho; caixa no maleiro) **nunca usa coordenada solta no mundo** — herda
  `x/y/z` do móvel-pai (`pai.x + offsetX`, `pai.h`). Se o móvel mudar de
  lugar, tudo em cima acompanha automaticamente.
- **Auditoria de AABBs obrigatória antes da grade e antes do link (regra
  01/01/2027):** após qualquer criação ou edição de layout/cena, o supervisor
  de colisão valida as caixas (AABBs) nos estados **fechado, abrindo e
  aberto** *antes* de entregar a grade de imagens ou o link da prévia ao
  vivo.
- A matriz de auditoria ganha linha própria de colisão citando os frames e
  beats conferidos e o resultado por item. Sem essa evidência, colisão não
  está aprovada.

### Agente de som dedicado (obrigatório)

- Toda produção tem um **agente dedicado só ao som**: trilha, SFX, mix e
  conferência de volume.
- **SFX reais de biblioteca de sons**, dos materiais certos da cena: madeira
  com madeira, metal, tecido, gaveta deslizando, porta fechando, máquina de
  lavar, dobradiça, impacto de peça encaixando. Procurar som real
  grátis/licenciado primeiro; **evitar som sintetizado** quando houver real
  adequado, sintetizado só sem opção real, com justificativa registrada.
- Origem e licença de cada som entram no manifesto de assets, igual a
  modelo e textura.
- **Volume controlado**: SFX bem abaixo da voz, pelo menos 10 dB abaixo por
  RMS medido dos stems, ducking sob a narração. **A voz nunca fica abafada
  por efeito**; efeito alto ou sintético perceptível é falha de entrega.
- A matriz de auditoria ganha linha própria de som citando fonte/licença de
  cada SFX, RMS voz vs. efeitos medido e loudness final.


### Agente de iluminação e textura dedicado (obrigatório)

- Toda produção tem um **agente dedicado só a iluminação e textura**, com a
  intenção explícita de **melhorar a qualidade o máximo possível**.
- Ele procura as **melhores texturas grátis** disponíveis (PBR CC0: Poly
  Haven, ambientCG e afins) para cada superfície da cena, na maior resolução
  que o render headless sustenta, e registra origem/licença no manifesto.
  Textura procedural ou de baixa qualidade só sem opção grátis melhor, com
  justificativa registrada.
- Audita, frame a frame nos takes-chave: direção e intensidade da luz,
  sombra de contato e sombra projetada, contraste, exposição, HDRI e
  iluminação ambiente, materiais PBR (diffuse, normal, roughness), resolução
  e repetição/escala de textura, reflexo e saturação. Luz lavada, sombra
  ausente ou errada, textura borrada, esticada ou repetindo de forma visível
  são falha.
- **Nada entrega com iluminação ou textura ruins.** Achou problema, corrige
  (luz, HDRI, material, textura, escala) e re-revisa antes da grade/prévia.
- A matriz de auditoria ganha linha própria de iluminação/textura citando
  texturas e HDRI usados com origem, ajustes de luz aplicados e frames
  conferidos. Sem essa evidência, iluminação/textura não estão aprovadas.

### Agente de otimização dedicado (obrigatório)

- Toda produção tem um **agente dedicado só a otimização**, com a missão
  explícita de **não deixar o vídeo pesado e acelerar a renderização**.
- Audita, antes do render e no arquivo final: peso e contagem de triângulos
  (tris) de cada asset, resolução e peso das texturas, resolução e fps do
  render, compressão/codec/bitrate, tempo por frame medido e tamanho do
  arquivo final.
- Simplifica o que não aparece: decima/simplifica malha pesada, reduz
  textura acima do que a tela mostra, remove asset fora de quadro, reaproveita
  geometria/material e escolhe compressão eficiente — **sem perder qualidade
  visível**. Qualidade visível é o limite: otimização que piora o frame
  aprovado não entra.
- Meta prática: render o mais rápido que a máquina sustenta e **arquivo
  final leve para upload** (Short/Reel sem arquivo gigante), mantendo
  1080×1920, 30 fps e loudness da regra quando for o final.
- A matriz de auditoria ganha linha própria de otimização citando
  **antes/depois de peso e tempo**: MB dos assets, tris totais, tempo por
  frame, tempo total de render e MB do arquivo final, com o que foi
  simplificado. Sem esses números, otimização não está aprovada.

## 11C. Gate de prévia interativa em tempo real antes de qualquer render (Diego, 01/01/2027)

Diego fechou em 01/01/2027: antes de renderizar o vídeo, ele assiste e
aprova **sem render em nenhuma resolução**, para não esperar render, reprovar
e voltar tudo. Regra permanente, vale para toda produção desta frente:

- **Gate obrigatório de prévia interativa em tempo real** antes de qualquer
  render de vídeo, em qualquer resolução: nem prévia renderizada nem final
  saem antes desse gate.
- A prévia é um **link/player no navegador de Diego** com a cena rodando ao
  vivo (Remotion Player / three.js em tempo real): **play, pause e scrub na
  timeline**, com **áudio sincronizado** (narração e SFX) à animação.
- Diego **aprova ou reprova por beat** nessa prévia. Correção pedida volta
  para a cena e ele revê **no mesmo link**, sem render intermediário; o ciclo
  corrigir → rever se repete ali até o ok.
- **Só renderizar prévia/final depois do ok de Diego na prévia interativa.**
  Sem esse ok, nenhum render de vídeo começa, em resolução nenhuma.
- A **grade de imagens continua antes** deste gate: roteiro aprovado → grade
  aprovada → prévia interativa aprovada → render. A prévia interativa não
  substitui a grade, e a grade não substitui a prévia interativa.
- Se alguma limitação técnica impedir cena ou áudio completos no player,
  declarar o limite a Diego antes do gate e entregar o mais próximo funcional;
  nunca fingir que a prévia interativa é o vídeo final.
- A matriz de auditoria ganha linha própria do gate citando o link da prévia
  interativa, os beats aprovados/reprovados e o ok de Diego que liberou o
  render. Sem essa evidência, render não está liberado.

## 11D. Seguir 100% das decupagens de referência (Diego, 01/01/2027)

Diego ordenou em 01/01/2027: "siga 100% das tecnicas, skills, ferammentar,
estilo e tudo mais da decupagem". Regra permanente, vale para toda produção
desta frente:

- Toda produção de construção segue **100% das técnicas, skills, ferramentas,
  estilo e tudo mais** registrados nos documentos de decupagem de referência
  do repositório (ex.: `docs/decupagem-mestrezeca-lavanderia.md`,
  `docs/decupagem-mestrezeca-banheiro.md`,
  `docs/decupagem-mestrezeca-cama-cima.md` e decupagens futuras).
- Isso inclui, sem exceção silenciosa: estrutura gancho → diagnóstico →
  pivô → construção → clímax-prova → pergunta/CTA; ritmo e duração; zero
  cortes secos e transições por whip-pan/voo de câmera; função de cada plano
  de câmera (zenital para medida/cabimento, altura de olho para construção/uso,
  close para defeito); objetos entrando um por frase no substantivo da fala;
  medidas e gráficos só onde a decupagem manda; **legenda palavra a palavra,
  caixa alta, fonte condensada pesada, amarelo com contorno, a cerca de 80%
  da altura**; loudness, velocidade de fala e assinatura sonora; legenda do
  post repetindo gancho, promessa e CTA.
- **Auditoria item a item obrigatória contra os documentos de decupagem**
  antes da grade, antes da prévia interativa e antes de qualquer render:
  cada técnica/estilo/ferramenta da decupagem vira linha da matriz de
  auditoria com evidência (frame, beat, timestamp, arquivo ou medição).
  Item sem evidência é falha, não aprovação. Desvio só com justificativa
  explícita registrada e ok de Diego; desvio silencioso é proibido.
- **Conteúdo continua original e diferenciado por direitos autorais**: seguir
  100% do formato/técnica/estilo não autoriza copiar roteiro, frases, voz,
  personagem/mascote, nome, guia, footage ou assets do criador de referência.
  Medidas, ordem dos beats, soluções, texto e cena são próprios, como na
  regra de originalidade desta skill.
- Decupagem nova entra no repositório e passa a valer como referência da
  produção seguinte; técnica aprendida que não está na skill/decupagem não
  pode ser cobrada nem esquecida — registra-se primeiro, aplica-se depois.

## 11E. Novas decupagens (Casa 3D e Tiny Room) e aprendizados do piloto (02/01/2027)

Decupagens adicionadas ao repositório em 01/01/2027 (mantendo as 3 do
`@mestrezeca_` intactas):

- **Construção de casa passo a passo (`docs/decupagem-construcao-casa-3d.md`,
  Pavel Drábek `Hy0cGyXCOfg`):** abrir 1–2 s com a casa pronta antes de limpar
  para o lote; entorno verde constante (grama/cerca viva); **cor-código nas
  camadas ocultas** (esgoto laranja, impermeabilização preta/azul-turquesa,
  isolamento rosa choque) para leitura imediata mesmo sem narração; câmera
  isométrica 3/4 estável com zero cortes secos; mergulho para o interior pronto
  no fecho.
- **Tiny Room / Galvanized Square Steel (`docs/decupagem-tiny-room-galvanized-steel.md`,
  `2Qjkte8KTus`):** contraste térmico forte (janela/skyline azul frio × madeira
  e LED âmbar quente dentro); estrutura metálica + fixação antes do revestimento;
  1 função surpresa a cada ~2 s; divisória de vidro translúcido/canelado; fecho
  noturno de conforto.
- **Canal padrão (Diego, 02/01/2027):** vídeos de construção e reforma são
  **sempre no canal Abre e Vê** (fila às 12:00).
- **Sincronia exata voz ↔ legenda ↔ construção (02/01/2027):** nunca estimar
  timestamps proporcionalmente; medir cada pausa da narração (`Charon`) com
  `ffmpeg -af "silencedetect=noise=-35dB:d=0.12"` e travar `BEATS` e
  `Overlay2D.tsx` nos segundos exatos das frases.
- **SFX reais (02/01/2027):** baixar efeitos reais da biblioteca Mixkit
  (chuveiro, água, cerâmica quebrando, gaveta, vidro) e mixar em `-14 LUFS`
  com SFX ≥ 15 dB abaixo da voz; evitar som sintetizado.
- **Checagem hidráulica × janela (02/01/2027):** nunca posicionar chuveiro ou
  ducha sobre o vão da janela — instalar sempre em parede lateral cega.

## 12. Limites honestos

- Visual é **maquete 3D premium / jogo bonito**, um degrau abaixo do fotorrealismo
  archviz (path tracing com GPU). Sem iluminação global verdadeira: HDRI/AO
  assado fingem o rebote. A cena nasce em metros reais para migrar a Cycles se
  um dia houver GPU.
- Motores de marcenaria estudados são repos novos/pequenos: referência validada
  por leitura, não dependência madura. Protótipo com 3 medidas reais antes de
  virar formato.
- Regras ABNT absorvidas via fonte secundária; texto oficial não lido. Número
  de norma em vídeo exige conferência da fonte primária ou rótulo de prática.
- Não é projeto: nada aqui dimensiona estrutura, elétrica ou hidráulica.
- Pendências que leitura não resolve (estudo A): versões instaladas vs. alvo das
  skills, disparo de `useFrame` interno do drei por frame isolado, Suspense vs.
  `delayRender`, tone mapping efetivo do ThreeCanvas, flag `--gl`/concorrência
  medidos. Resolver em teste de 1 frame antes do piloto.

## Fontes do estudo (leitura integral registrada nos docs)

- estudo-a: remotion-3d (gang-of-beads, MIT), CloudAI-X/threejs-skills (18
  skills, MIT), drei Line/Text/Billboard/ContactShadows/useGLTF (MIT).
- estudo-b: Esquadro (MIT, 13/13 arquivos), furniture-designer core (MIT,
  35 arquivos).
- estudo-c: blueprint3d-modern core (MIT), openPlan3D schema/catálogo (MIT;
  assets Kenney/ambientCG CC0).
- estudo-d: exploded Goodhandover (MIT), glTF-Transform (MIT),
  meshoptimizer/gltfpack (MIT).
- estudo-e: Poly Haven (CC0), ambientCG (CC0), Kenney (CC0), Quaternius
  (CC0/QAL condicional), KayKit FREE (CC0).
- estudo-f: Fachwerk3D, threejs-sims-house-builder, Floorcery, Offiz (MIT),
  Pascal Editor schema (MIT, renderer WebGPU fora), BIM/IFC, regras BR.
