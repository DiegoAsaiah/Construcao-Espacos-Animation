# Repos promissores — animação de interiores estilo Mestre Zeca

Levantamento de 2027-01-01, sem estudo a fundo. Critério: three.js/R3F/Remotion,
Linux headless sem GPU, gratuito, determinismo por frame. Links verificados nas buscas;
licenças marcadas "não verificada" precisam de conferência antes de copiar código.

## Veredito em uma frase

Não existe skill/repo pronto de "transformação de cômodo". O caminho é compor:
skill remotion-3d (determinismo) + core de planta do blueprint3d-modern +
motor de marcenaria Esquadro/furniture-designer + PBR three core com HDRI CC0 +
rig de câmera próprio + padrão exploded/assembly para o encaixe.

## Top 10 mais promissores (ranking geral)

| # | Achado | Link | Licença | Entrega | Esforço | Risco |
|---|---|---|---|---|---|---|
| 1 | remotion-3d skill | https://github.com/gang-of-beads/remotion-killer-skill/blob/HEAD/skills/remotion-3d/SKILL.md | não visível | @remotion/three determinístico, câmera programática, pitfalls headless | Baixo | Repo pequeno, conferir LICENSE |
| 2 | Esquadro | https://github.com/joaoli13/Esquadro | MIT | Motor paramétrico PT-BR em mm (armário/gavetas/portas), viewer three.js com cotas, vista explodida, abertura | Baixo | 2 commits, escopo móvel simples |
| 3 | blueprint3d-modern | https://github.com/charmlinn/blueprint3d-modern.git | MIT | Core TS standalone: paredes com snap/medidas, móveis com dimensões, métrico | Médio | Jovem, comunidade pequena; fork pinado |
| 4 | Manwe-777/furniture-designer | https://github.com/Manwe-777/furniture-designer | MIT | Core TS puro `buildDesign() → Part[]` mm exatos, cut list | Baixo-médio | Novo, sem cotas 3D |
| 5 | PBR three core + Poly Haven | https://github.com/mrdoob/three.js/ · https://docs.polyhaven.com/en/faq | MIT · CC0 | ACES/AgX, PMREM, RoomEnvironment/HDRI 1K, sombra única 1024 | Baixo | ~80% do "bonito" por ~0 custo/frame |
| 6 | Padrão exploded/assembly | https://goodhandover.co.uk/web-effects/exploded-3d-product/ | MIT | Peça = posição montada + offset × progresso, stagger, labels projetados | Baixo | Coreografia é nossa |
| 7 | drei (Line/Text/Billboard, ContactShadows frames=1) | https://github.com/pmndrs/drei/blob/master/package.json | MIT | Cotas na tela, sombra de contato congelada, useGLTF | Baixo | Versões; delayRender p/ assets |
| 8 | CloudAI-X/threejs-skills | https://github.com/CloudAI-X/threejs-skills | MIT, ~5,8k stars | 18 skills three.js (animação, geometria, luz, materiais) | Baixo-médio | Pensado p/ web interativa, filtrar useFrame |
| 9 | glTF-Transform / meshoptimizer | https://github.com/donmccurdy/glTF-Transform · https://github.com/zeux/meshoptimizer | MIT | Otimizar glTF: simplify, instance, meshopt, textura 1024 WebP | Baixo-médio | Simplify agressivo gera artefato |
| 10 | openPlan3D | https://github.com/laanlabs/openPlan3D | MIT | Editor completo, catálogo Kenney/ambientCG CC0, export JSON | Médio-alto | Acoplado a SvelteKit, extrair só schema/assets |

## Frente 1 — Skills de agentes

- **remotion-3d** (acima): o gargalo exato, determinismo/headless.
- **Remotion oficial**: https://github.com/remotion-dev/skills — 10,7k stars, licença própria do Remotion (não MIT, grátis p/ indivíduo). Base markup/render, sem 3D.
- **cesartevisual/threejs-skills**: https://github.com/cesartevisual/threejs-skills — MIT, 26 skills incl. R3F/geometria dimensionada. Poucos stars.
- **dolly3d**: https://github.com/habilrafah/dolly3d — MIT, primitivas de encaixe (`stackOnTop`, grounding), camera rails, easing por t. É HyperFrames, portar ideias.
- **pro-3d-animator**: https://github.com/matinsizen/ai-3d-animator-skill — MIT, procedural, animação função pura do tempo, 12 princípios.
- **archviz (blender-skills)**: https://github.com/arjun988/blender-skills — MIT, 10,6k stars. Minerar regras de escala/câmera 24–35mm/luz; NÃO adotar pipeline Blender+MCP (render CPU lento).
- **interior-designer**: https://github.com/zeroes-ones/skills/blob/HEAD/skills/35-home-domestic/interior-designer/SKILL.md — MIT, folgas/paleta 60-30-10, sem código.
- Evitar como dependência: SweetHome3D, skills de imagem IA paga, qualquer skill que prescreva RAF/useFrame como relógio.

## Frente 2 — Room/floor planners

Nenhum entra inteiro: são editores interativos. Vale o modelo de dados + geometria.

- **blueprint3d-modern** (acima): melhor candidato a aproveitar código.
- **Pascal Editor**: https://github.com/pascalorg/editor — MIT, maior do lote, schema de nós mais bem desenhado, R3F. **Renderer WebGPU = bloqueador headless.** Só referência de schema.
- **threejs-sims-house-builder**: https://github.com/ch-bas/threejs-sims-house-builder — MIT, 181 móveis, planta 2D cotada. Garimpar builders.
- **Offiz**: https://github.com/NomadOSStudios/offiz — MIT, módulos vanilla (planta, cotas, snap 5cm), transplantável. Novo/pequeno.
- **Floorcery**: https://github.com/kafk3d/floorcery — MIT, cotas em mm ao vivo, quantitativos. Referência de linguagem visual; assets de marca não usar.
- **gallop 2d-3d-floor-planner**: https://github.com/gallop-software/2d-3d-floor-planner — MIT, Cabinet CAD desmontável com medidas de corte.
- Excluir: react-planner/blueprint3d original (abandonados), Sweet Home 3D (GPL/Java), MeWeGo/floorplanner (PolyForm Noncommercial).

## Frente 3 — Marcenaria procedural

Alerta: quase tudo é repo novo/pequeno. Referência a validar, não dependência madura.
Arquitetura certa: spec JSON em mm → motor puro → painéis {pos, tamanho, tipo, pivô} → R3F anima.

- **Esquadro** (acima): protótipo A, mais rápido.
- **furniture-designer** (acima): protótipo B, mais limpo.
- **WoodworkingShop**: https://github.com/RajwanYair/WoodworkingShop — MIT, wardrobe + presets, anotações mm com setas. App monolítico.
- **wardrobe-3d-designer**: https://github.com/karlosmatos/wardrobe-3d-designer — MIT, guarda-roupa canto/correr/walk-in. Configurador de venda.
- **Cabinet Studio**: sem licença localizada — só referência de regras, não copiar.
- **OpenCabinet**: https://github.com/xiamingyang70/opencabinet — MIT, Python, validação estrutural de guarda-roupa.
- Cotas: sem lib madura; drei Line+Text/Billboard ou overlay 2D projetado.

## Frente 4 — PBR leve + glTF

Regra headless: pré-computar >> passe por frame. Custos são estimativas relativas.

1. **Faça já**: ACES/AgX + sRGB + PMREM/RoomEnvironment ou HDRI 1K local + sombra única 1024 congelada / ContactShadows frames={1}. ~80% do bonito, custo ~0.
2. **Assets**: Poly Haven + ambientCG (https://docs.ambientcg.com/license/) CC0, textura 1–2K, ORM empacotado.
3. **Teto de qualidade**: lightmap/AO baked no Blender → visual GI a custo negativo de frame. Esforço alto, estático. Addon: https://github.com/Naxela/The_Lightmapper (GPL-3.0).
4. **glTF**: glTF-Transform/meshopt + simplify + instance + WebP 1024. Preferir meshopt a Draco headless. KTX2 duvidoso em SwiftShader.
5. **Pós é o mais caro**: bloom seletivo por threshold em meia resolução se entrar (https://github.com/pmndrs/postprocessing); N8AO SSAO (https://github.com/N8python/n8ao, CC0) só onde bake for impossível. Medir A/B de 1 frame.

## Frente 5 — Câmera + montagem/encaixe

Critério nº 1: determinismo por frame. Libs de relógio/damping quebram no Remotion.

- **Base**: @remotion/three https://www.remotion.dev/docs/three + rig próprio de shots como dados `[{frame, eye, target, fov, ease}]`, spline + zoom em log, spring do Remotion p/ assentar.
- **Encaixe**: padrão exploded invertido (explodido → montado), stagger, overshoot 1–2cm p/ "clicar".
- **Cotas**: drei Line/Text/Billboard; Html do drei não funciona no canvas.
- **Antes/depois**: clipping plane numa cena só (metade do custo) ou wipe oficial como plano B.
- **GSAP**: https://github.com/greensock/GSAP — grátis comercial desde 2025, licença proprietária. Só se seek por frame passar em render real.
- **camera-controls**: https://github.com/yomotsu/camera-controls — MIT, só autoria/preview p/ capturar enquadramentos.
- Evitar no render: react-spring/maath (relógio), Theatre.js (editor AGPL, parado desde 2024).

## O que estudar primeiro (ordem sugerida)

1. **remotion-3d skill** — regras de determinismo/headless que governam tudo.
2. **Esquadro** — validar motor de marcenaria + cotas com 3 medidas reais.
3. **blueprint3d-modern core** — modelo de planta/paredes reaproveitável?
4. **PBR three core + HDRI CC0** — teste A/B de 1 frame: bonito × custo.
5. **furniture-designer core** — se Esquadro não cobrir os tipos, é a base limpa.
6. Só depois: lightmap baked, GSAP seek, pós-processamento.
