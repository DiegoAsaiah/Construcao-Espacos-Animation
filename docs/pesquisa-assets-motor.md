# Pesquisa — Assets gratuitos + motor para animação estilo @mestrezeca_

Data: 2027-01-01. Pergunta de Diego: "E se usar assets grátis e um motor para isso?"
Contexto: replicar o formato do Mestre Zeca (1,88 mi seguidores; Reel da lavanderia
31/12/2026 com 4,1 mi views): cômodo pequeno com medidas reais, antes ruim,
móveis planejados encaixando um a um, depois transformado, narração com opinião.
Restrições: plano gratuito sustentável, Linux headless nesta VM (medido em
2027-01-01: 4 núcleos, 7,8 GB RAM, sem GPU, sem Blender/Godot instalados,
Node 24 + Remotion + three.js já instalados e em produção).

## Resposta curta

Sim, assets grátis + motor melhoram muito o resultado, mas o salto não vem de
trocar o motor: vem de **assets PBR reais (Poly Haven) + marcenaria procedural
parametrizada por medidas + iluminação HDRI/ACES no three.js atual**. Blender
Cycles daria o fotorrealismo do Zeca, mas nesta VM sem GPU um vídeo de 60s
levaria dias, não horas. Godot não ganha nada do three.js aqui e ainda exige
janela virtual. Stack vencedora: **Remotion + three.js/R3F (atual) + Poly Haven
CC0 (móveis PBR, texturas, HDRI) + ambientCG CC0 (madeiras/pisos) + Kenney/
Quaternius/KayKit CC0 (props low-poly) + móveis planejados gerados por código**.

Ponto central: **móvel planejado não existe em biblioteca gratuita** — armário
sob medida, gavetão, bancada e nicho são, por definição, únicos de cada
projeto. Isso é vantagem: caixa com textura de madeira PBR, puxador, dobradiça
e abertura animada por código é exatamente o que o Zeca mostra, e é
parametrizável por largura/altura/profundidade em metros. Asset pronto entra
para cama, sofá, cadeira, eletrodoméstico e decoração.

## 1. Bibliotecas de modelos 3D gratuitos

| Fonte | Licença | Formato | Qualidade | Uso aqui |
|---|---|---|---|---|
| **Poly Haven** | CC0 total, comercial, sem crédito | glTF/Blend/FBX/USD, PBR 1k–8k, escala real | **Fotorrealista** (scan/modelagem PBR); ~83 móveis (nov/2026): sofás, cadeiras, mesas, camas, armários, fogão elétrico | **Fonte principal de móveis e props herói** |
| **Kenney Furniture Kit** | CC0, comercial, sem crédito | GLB/glTF + FBX/OBJ, 140 modelos, ~27 mil triângulos no kit todo | Low-poly flat, cores chapadas | Props de fundo, preenchimento rápido |
| **Quaternius** | CC0 nos packs (conferir página do pack; packs novos podem usar QAL, que permite uso comercial mas proíbe revender o modelo) | FBX/OBJ/Blend; glTF nos packs novos; Ultimate House Interior 120+ modelos | Low-poly estilizado | Interior completo rápido, eletros que faltam no Poly Haven (ex.: máquina de lavar) |
| **KayKit Furniture Bits** | CC0, comercial, sem crédito | glTF/FBX/OBJ, 50+ modelos, atlas único 1024 | Low-poly estilizado coeso | Alternativa ao Kenney com visual mais "fofo" |
| **Poly Pizza** | Por modelo: CC0 ou CC-BY (crédito obrigatório) | GLB direto, API com chave gratuita, filtro por licença | Low-poly, 10 mil+ modelos agregados | Busca pontual de objeto específico; filtrar CC0 |
| **Sketchfab** | Por modelo: CC0/CC-BY utilizáveis; NC/ND/Editorial proibidos para nós; download exige conta logada | glTF convertido automaticamente | Maior variedade, inclusive fotorrealista | Só CC0/CC-BY conferido um a um, com crédito registrado; risco de marca/fan-art é do uploader |
| **CGTrader free** | Royalty Free permite comercial incorporado ao produto (render/vídeo ok), proíbe revender/redistribuir o arquivo; Editorial = não comercial; exige conta | Variado, nem sempre glTF | Variada, há archviz bom | Evitar como base: licença por item, conta, formato inconsistente; só exceção pontual conferida |

Fontes: Kenney Furniture Kit CC0 com GLB (voyager.so/vault/examples/
kenney-furniture-kit; github.com/laanlabs/openplan3d MODEL_SOURCES.md);
Quaternius CC0 e packs (github.com/laanlabs/openplan3d; godotlearning.com/blog/
free-godot-assets-cc0); Poly Haven CC0 total e API gratuita
(polyhaven.com/llms.txt; polyhaven.com/license); móveis Poly Haven ~83 itens
PBR (bestfree3dmodels.com/guides/free-furniture-3d-models); KayKit Furniture
Bits CC0 glTF (github.com/KayKit-Game-Assets/KayKit-Furniture-Bits-1.0;
kaylousberg.itch.io/furniture-bits); Poly Pizza CC0/CC-BY por modelo, GLB e API
(vibegamer.io/blog/free-low-poly-3d-models); Sketchfab licenças por modelo
(sketchfab.com/blogs/community/refine-downloadable-model-searches-with-new-
license-filters); CGTrader Royalty Free incorporado
(help.cgtrader.com/hc/en-us/articles/360015122437).

Regra operacional: **só CC0 por padrão**. CC-BY só com crédito na descrição e
registro em manifesto de assets (nome, autor, URL, licença, data). NC, ND,
Editorial e "free" sem licença clara: fora.

## 2. Texturas e materiais gratuitos

- **Poly Haven**: texturas PBR fotoscaneadas + HDRIs, tudo CC0, API pública sem
  chave (api.polyhaven.com). HDRI de interior é o que faz metal/vidro/madeira
  parecerem reais no three.js via `scene.environment` (PMREM).
- **ambientCG**: 2.000+ materiais PBR CC0 (madeiras, pisos, azulejos, tecidos),
  licença CC0 1.0 explícita, uso comercial e redistribuição permitidos
  (docs.ambientcg.com/license).
- Uso prático: madeira clara/escura para marcenaria procedural, piso vinílico/
  porcelanato, parede com leve textura, tecido para cama/sofá quando o modelo
  vier sem material bom. Resolução 1k–2k basta para 1080x1920; 4k+ só pesa RAM
  (VM tem 7,8 GB).

## 3. Motores comparados nesta VM

Vídeo-alvo: 60s, 1080x1920, 30fps = 1.800 frames.

### A. three.js/R3F no Remotion (atual) — vencedor
- Já instalado, já produz os episódios; render medido no projeto ~1,1s/frame
  com WebGL por software (SwiftShader, `--gl=angle`), ou seja **~30–45 min por
  vídeo final**, prévia em metade da resolução bem mais rápida.
- PBR completo: `MeshStandardMaterial`/`MeshPhysicalMaterial`, sombras PCFSoft,
  ACES/AgX tone mapping, HDRI PMREM, luz fisicamente correta (r155+).
- Automação total por código: cômodo e móveis são funções das medidas; câmera,
  cotas, HUD, legenda e narração já existem no pipeline Abre e Vê.
- Limite: **sem iluminação global de verdade** — luz rebatida é fingida com
  hemisphere/HDRI/AO assado. Interior fica "render de jogo bonito", não foto.

### B. Blender headless (EEVEE/Cycles, script Python)
- `blender -b --python script.py` funciona headless; Cycles roda em CPU,
  EEVEE exige contexto GPU (caminho headless Linux desde 3.4, mas nesta VM sem
  GPU cairia em software e precisa teste; fontes: voyager.so/blog/headless-3d-
  rendering; superdirector.app headless Blender).
- Custo Cycles CPU: interior limpo pede 64–128 samples com denoiser
  (arshvista.com); referência medida: 2560x1440, 128 samples, CPU 6 núcleos =
  **6–20 min por frame** e 5,7–8,4 GB RAM (fab.com archviz). Nesta VM de
  4 núcleos, mesmo a 32–64 samples e 1080x1920, seriam minutos por frame ×
  1.800 frames = **dias por vídeo**. Inviável para 1 post/dia.
- EEVEE seria rápido com GPU; sem GPU, incerto e provavelmente mais lento que
  three.js para o mesmo visual rasterizado.
- Curva: bpy é poderoso, mas reescrever pipeline (câmera, HUD, legenda, voz,
  QC) fora do Remotion custa semanas de iteração. Blender entra, se um dia
  entrar, como **gerador de stills/herói ou bake de AO**, não como motor do vídeo.

### C. Godot (Movie Maker)
- `--write-movie` grava frame a frame determinístico (docs.godotengine.org
  creating movies), mas **headless puro não é suportado para Movie Maker**:
  precisa janela (xvfb) e renderer Forward+/Vulkan; sem GPU, software rendering
  lento e frágil (pypi.org/project/uppercut-godot-render; t1k.the1studio.org).
- Visual rasterizado equivalente ao three.js, sem ganho de fotorrealismo, e
  troca toda a automação React/Remotion por GDScript/cenas. Sem benefício.

### D. Outros (Unreal, Babylon, Bevy)
- Unreal Movie Render Queue exige GPU e instalação pesada; Babylon é o mesmo
  patamar do three.js sem o pipeline Remotion; Bevy é código demais para o
  ganho. Nenhum resolve o gargalo, que é luz global sem GPU.

## 4. Pipeline recomendado — cômodo parametrizado

1. **Entrada (JSON do episódio):** medidas do cômodo (largura × profundidade ×
   pé-direito), porta/janela, lista de móveis planejados (tipo, medidas,
   posição, material), props de biblioteca (asset CC0 + posição/escala),
   roteiro com beats sincronizados à narração.
2. **Cômodo por código:** paredes/piso/teto como caixas com textura PBR
   (ambientCG/Poly Haven), rodapé, janela com luz direcional + HDRI interior.
3. **Marcenaria procedural:** componente `Armario`, `Gavetao`, `Bancada`,
   `Nicho`, `CamaPlanejada` gerados de caixas com madeira PBR, frentes com
   fresta, puxadores, portas/gavetas abrindo com spring (protocolo anti-robô).
   Medida na tela = medida real do parâmetro, cota animada em HUD.
4. **Props CC0:** cama/sofá/cadeira/eletro do Poly Haven (PBR, escala real),
   preenchimento Kenney/Quaternius/KayKit onde o fotorrealismo não importa.
   Manifesto de assets com licença por arquivo.
5. **Animação:** antes (móvel errado/deslocado, personagem sofrendo) → peças
   deslizam/encaixam com anticipation/overshoot → depois (câmera orbita,
   gavetas abrem, personagem usa). Mesmas regras: grade aprovada antes do
   render, voz padrão, efeitos ≥10 dB abaixo, matriz de auditoria.
6. **Render:** prévia 540x960 para aprovação; final 1080x1920 ~30–45 min,
   um de cada vez.

## 5. Limite honesto vs. Mestre Zeca

- O Zeca entrega render de archviz: luz global, reflexo suave, marcenaria com
  veio e sombra de contato fotográficos. Isso é Cycles/V-Ray com GPU ou
  farm — fora do alcance sustentável desta VM gratuita.
- Com a stack recomendada entregamos: mesmo formato, mesmas medidas reais,
  encaixe animado convincente, materiais PBR de verdade e iluminação HDRI.
  Visual final: **maquete 3D premium / jogo bonito**, um degrau abaixo do
  fotorrealismo dele, um degrau acima do low-poly chapado.
- A diferença diminui com: HDRI de interior bem escolhido, AO de contato
  (sombra suave sob móveis), texturas 2k, ACES, câmera lenta com profundidade
  de campo leve. Não some sem path tracing.
- Se um dia houver GPU ou orçamento de render farm, o mesmo cômodo
  parametrizado exporta para Blender/Cycles e fecha a distância — a cena nasce
  em metros reais justamente para isso.

## Decisão pedida a Diego

Piloto de um cômodo (quarto 2,80 × 2,60, como o Reel dele de 30/12) na stack
acima, grade + prévia para julgar o nível antes de virar formato. Sem trocar
motor, sem custo, dentro do pipeline atual.
