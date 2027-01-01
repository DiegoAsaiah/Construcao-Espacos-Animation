# Estudo E — Assets, licenças e APIs para vídeos de construção/interiores

Data da leitura: 2027-01-01 (America/Sao_Paulo). Contexto: vídeos de construção/interiores em three.js/Remotion, **só CC0 por padrão**, manifesto de assets obrigatório, PBR/HDRI.

> Regra-mãe: nenhum asset entra em render sem linha no manifesto com fonte, URL, licença exata, data de download, hash, formato/resolução e transformação aplicada. "Grátis" ≠ CC0. Crédito não exigido ≠ sem registro interno.

## 1. Inventário integral das fontes estudadas

| Fonte | O que serve p/ interiores | Licença exata (fonte primária) | Formato | API/download | Veredito CC0-only |
|---|---|---|---|---|---|
| Poly Haven | Modelos realistas (móveis/props), texturas PBR, HDRIs | CC0 todos os assets | glTF/Blend/USD/FBX (modelos, por asset), JPG/PNG/EXR (texturas), HDR/EXR (HDRI) | API pública sem chave, User-Agent único obrigatório | **APROVADO — fonte principal realista** |
| ambientCG | Materiais PBR (piso/parede/madeira/pedra/azulejo), HDRIs, alguns modelos | CC0 1.0 Universal, incl. preview renders | ZIP JPG/PNG 1K–8K + .blend/.mtlx/.tres/.usdc | API v3 GET, sem chave p/ público; token só Patreon early-access | **APROVADO — fonte principal de superfícies** |
| Kenney Furniture Kit | 140 móveis low-poly estilizados | CC0 (página do pack + LICENSE.txt no zip) | FBX + glTF/GLB (OBJ em packs antigos) | Sem API; download manual do zip | **APROVADO c/ ressalva robots.txt (ver §5)** |
| Quaternius interior packs | Ultimate House Interior (123), Ultimate Furniture (20), Furniture Pack, Sushi Restaurant (108) | **CC0 OU QAL por kit** — conferir painel + .txt do download | FBX/OBJ/Blend (antigos); glTF nos novos | Sem API; download manual | **CONDICIONAL — só entra se o .txt disser CC0** |
| KayKit Furniture Bits | 50+ móveis low-poly, atlas gradiente 1024² | CC0 1.0 Universal (free); EXTRA/SOURCE pagos | OBJ/FBX/GLTF + PNG atlas | Sem API; itch.io ou GitHub (free 1.0) | **APROVADO (só tier FREE)** |

## 2. Poly Haven

Fontes primárias lidas integralmente: licença https://polyhaven.com/license · API https://polyhaven.com/our-api · llms.txt https://polyhaven.com/llms.txt · repo https://github.com/Poly-Haven/Public-API

### Licença exata
- "Our assets are all licensed as CC0" — uso qualquer, inclusive comercial; sem crédito obrigatório (apreciado); pode redistribuir, incluir em produto vendido. https://polyhaven.com/license
- **Não-CC0:** todo o resto do site — logos, avatares, *example renders*, renders de usuários, textos. Nunca usar thumbnail/render de exemplo como asset do vídeo.
- Website ToS: proibido scraping/data mining sem permissão expressa → **sempre API, nunca raspar HTML**. Lei aplicável África do Sul (irrelevante p/ uso CC0).
- Vaults: assets temporariamente só p/ Patreon ≥US$3/mês, depois CC0 p/ todos. Regra: não baixar de Vault; esperar liberação ou escolher outro.

### API (como baixar)
- Base `https://api.polyhaven.com`, sem chave/signup, grátis p/ qualquer fim p/ sempre; sem SLA ("best effort", endpoints podem mudar).
- **User-Agent único obrigatório** nomeando o projeto, ex. `InterioresVideos/1.0 (contato; archviz interior videos)`. Genérico (curl/node/MyApp) viola os termos da API.
- **Atribuição só p/ API viva:** se o produto exibe conteúdo via live API, creditar "Powered by Poly Haven". Asset baixado e self-hosted: zero atribuição. Nosso caso (download → render offline) = sem crédito obrigatório; manter crédito opcional no manifesto/descrição quando couber.
- Endpoints (https://polyhaven.com/llms.txt):
  - `GET /assets?type=hdris|textures|models&category=<path>&collection=&vault=` + filtros de atributo da taxonomy (ex. `?type=hdris&weather=clear`). Categoria casa com subárvore (`wood/engineered-wood`).
  - `GET /search?q=<linguagem natural>&t=textures|hdris|models` — slugs ordenados por relevância.
  - `GET /info/{id}` — metadados de 1 asset (name, category, tags, attributes, dimensions, polycount, max_resolution, authors, files_hash).
  - `GET /files/{id}` — todos os arquivos por mapa/resolução/formato com `url`, `size`, `md5` e `include` (dependências).
  - `GET /taxonomy` — árvore de categorias + schema de atributos. `GET /types`. OpenAPI: https://api.polyhaven.com/api-docs/swagger.json
- Fluxo operacional: search/assets → info (conferir dimensions/polycount) → files (escolher menor resolução suficiente) → download → **verificar md5** → gravar manifesto → cache local permanente (nunca depender da API em runtime/render).

### Categorias úteis p/ interiores (via taxonomy/category path)
- Modelos: móveis/assentos/mesas/armários/cozinha/banheiro/props de arquitetura — buscar por `type=models` + search ("sofa", "chair", "table", "cabinet", "lamp", "kitchen", "bathroom"). Ex. real citado em fontes: `electric_stove`.
- Texturas: wood (floor/planks), concrete, plaster/wall, tile, fabric, metal — `type=textures&category=wood` é o exemplo oficial.
- HDRIs: interior/indoor p/ luz suave; outdoor p/ luz de janela. Atributos filtráveis: time_of_day, weather, light_type, environment (indoor/outdoor), contrast.

### Formato, escala, qualidade
- Modelos realistas fotogramétricos/modelados, PBR, dimensões reais em mm no `info.dimensions` (ex. modelo 221×220×220 mm) e `polycount` (ex. 37k tris num prop) — **pesado p/ vídeo**: preferir glTF 1K, decimação/LOD quando disponível (`lods:true`), nunca 8K em cena com muitos móveis.
- Texturas: `dimensions` = tamanho físico do tile (ex. 2000×2000 mm), `max_resolution` até 8K. Escala correta: repeat = tamanho da superfície ÷ tamanho do tile.
- HDRI: 1K–24K HDR/EXR; p/ iluminação three.js **1K–2K basta** (4K só se HDRI for fundo visível). Exemplo oficial: 24K HDR = 756 MB vs 1K = 1,57 MB — baixar 24K é erro operacional.
- Normal map: convenção OpenGL (nor_gl) p/ three.js/glTF; se houver variante DX, não usar.

## 3. ambientCG

Fontes primárias: licença https://docs.ambientcg.com/license/ · API v3 https://docs.ambientcg.com/api/v3/ · endpoint https://docs.ambientcg.com/api/v3/assets/ · categorias https://docs.ambientcg.com/api/v3/categories/

### Licença exata
- "All ambientCG assets are provided under the Creative Commons CC0 1.0 Universal License" — vale p/ arquivos **e preview renders** (diferente da Poly Haven). Copiar/modificar/distribuir/comercial sem permissão; pode incluir raw files no projeto. Crédito opcional, texto sugerido na página de licença.
- Sem termos de API separados publicados; sem campo de licença no payload da API e ZIP sem arquivo de licença → **o manifesto é a prova**: registrar URL da licença + data junto do asset.

### API (como baixar)
- v3 atual (v2 sem updates; projetos novos = v3). Só GET, sem escrita. Base `https://ambientcg.com/api/v3/`.
- Endpoints: `/assets`, `/categories`, `/collections`, `/rss`, `/user`.
- `/assets` parâmetros: `q` (AND), `type` (material|hdri|substance|decal|atlas|3d-model|plain-image|brush|terrain|hdri-element), `technique`, `sort` (popular|latest|downloads|oldest|random|alphabet), `id` (ex. `PavingStones036`, múltiplos por vírgula), `date`, `limit` 1–500 (default 100), `offset` (só com limit), `include` (type,releaseDate,title,url,tags,colors,dimensions,maps,technique,downloads,relations,collections,previews,thumbnails...).
- Sem chave p/ assets públicos. Token Bearer (`Authorization: Bearer <token>` via ambientcg.com/activate) só desbloqueia Patreon early-access/exclusivos — **não usar** (fora do CC0 público imediato e exige conta).
- Download: `include=downloads` traz URLs tipo `https://ambientcg.com/get?file=<Id>_<res>-<fmt>.zip` (redirect p/ storage tokenizado — nunca gravar o redirect, só o arquivo + hash próprio SHA-256).
- Limites: serviço de 1 pessoa, sem SLA/rate-limit publicado → cache agressivo, baixar 1×, resolução mínima suficiente, User-Agent identificando o projeto (boa prática, não exigência publicada).

### Formato, escala, qualidade
- Materiais PBR completos: Color, NormalGL **e** NormalDX, Roughness, Displacement, AmbientOcclusion, Metalness/Emission/Opacity quando aplicável; ZIP 1K–8K JPG/PNG + .blend/.mtlx/.tres/.usdc + preview.
- **three.js = sempre NormalGL** (OpenGL, verde +Y). NormalDX inverte relevo.
- `dimensions` na API = área física real do tile (ex. pisos de madeira ~1,9–2,55 m) → repeat calculado, não chutado.
- Qualidade: cobertura enorme de construção (concreto, tijolo, azulejo, gesso, madeira, tecido, metal); 2K p/ piso/parede em close, 1K p/ fundo; 4K+ só hero surface em tela cheia vertical. JPG p/ cor/roughness (leve), PNG se artefato aparecer em normal/displacement.
- HDRIs e 3d-models existem, mas p/ móveis a Poly Haven é superior; ambientCG é a fonte de superfície.

## 4. PBR/HDRI no three.js (regra de aplicação)

- Material: `MeshStandardMaterial` (ou Physical p/ vidro/verniz). Slots: `map` (sRGB), `normalMap`, `roughnessMap`, `metalnessMap`, `aoMap` (todos lineares, sem sRGB). Com mapa presente, escalar correspondente = 1.0 (mapa multiplica o escalar).
- Normal OpenGL; se só houver DX, `normalScale.y = -1` como remendo — preferir trocar a fonte.
- Tiling: `wrapS/wrapT = RepeatWrapping`, `repeat = dimensão_real_superfície / dimensão_tile`, anisotropia do renderer em piso/parede rasante.
- HDRI: `.hdr` via RGBELoader/HDRLoader (nome varia por versão do three), `mapping = EquirectangularReflectionMapping`, `scene.environment` p/ IBL; fundo (`scene.background`) só se o HDRI combinar com a cena — em interior, normalmente environment sim, background não (parede fecha). PMREM quando precisar pré-filtrar/dispor original.
- Displacement de ambientCG: em three.js vira `bumpMap`/`displacementMap` (exige subdivisão) — padrão: ignorar displacement, normal resolve; displacement só em close-up de pedra/tijolo.
- Cor: renderer `outputColorSpace = SRGBColorSpace`, tone mapping ACES; albedo nunca branco puro.

## 5. Kenney Furniture Kit

Fontes: página do pack https://kenney.nl/assets/furniture-kit e suporte https://kenney.nl/support (citadas via busca; ver ressalva), LICENSE.txt do zip espelhado em https://voyager.so/vault/examples/kenney-furniture-kit/files?v=1&file=LICENSE

- Licença: "all game assets on the asset pages are public domain licensed (CC0). You're free to use them, even in commercial projects." Atribuição não exigida; se creditar, "Kenney". **Reserva única: não usar o logo Kenney.**
- LICENSE.txt (Furniture Kit 2.0, 20-10-2018): CC0 http://creativecommons.org/publicdomain/zero/1.0/ , livre pessoal/educacional/comercial, crédito não mandatório.
- Conteúdo: 140 modelos low-poly (cozinha, mesas, lounges, paredes, cadeiras, luminárias, banheiro, estantes, armários, tapetes, pisos...), ~26,7k tris no pack todo, ~7 MB. Formatos FBX + glTF/GLB.
- Escala/qualidade: estilizado flat, sem PBR realista; escala de game asset — **medir bounding box de cada GLB e normalizar p/ metros reais** (cadeira ~0,45×0,9 m etc.) antes de misturar com Poly Haven. Misturar Kenney (flat) com Poly Haven (fotorreal) na mesma cena = quebra visual; usar Kenney só em vídeo estilizado/blockout.
- **Ressalva robots.txt:** kenney.nl pede a agentes de IA não ler `/assets/` e `/downloads/`. Regra operacional: download feito por pessoa no navegador; agente não raspa o site nem automatiza download; guardar LICENSE.txt do zip no manifesto.

## 6. Quaternius — packs de interior

Fontes primárias: https://quaternius.com/ · FAQ https://quaternius.com/faq.html · QAL https://quaternius.com/license.html · packs https://quaternius.com/packs/ultimatehomeinterior.html e https://quaternius.com/packs/ultimatefurniture.html

- Packs: Ultimate House Interior Pack (123 modelos, jun/2020, portas/janelas/cozinha/banheiro), Ultimate Furniture Pack (20, mar/2019), Furniture Pack, Sushi Restaurant Kit (108, FBX/OBJ/glTF/Blend). Home lista ainda Fantasy Props MegaKit (móveis medievais) etc.
- Formato: antigos FBX/OBJ/Blend (**sem glTF → converter via Blender p/ GLB**); novos incluem glTF. Textura por atlas (quadrados de cor) ou materiais individuais. Low-poly estilizado, handmade, sem IA (FAQ).
- **Licença — ponto crítico:** FAQ atual diz "each kit uses either CC0 or the QAL License. The only difference is that QAL does not allow direct reselling" + sem atribuição, comercial/educacional/pessoal OK, modificar/combinar OK. QAL v1.0 (atualizada 28/08/2026) proíbe revender/redistribuir os assets em si (originais ou modificados, grátis ou pagos, sozinhos ou em bundle/template), proíbe falsa autoria/endorsement; versão vigente na obtenção governa.
- O ícone de licença na página do pack não extraiu como texto nesta leitura → **não foi possível confirmar CC0 vs QAL dos packs de interior só pela página**. Regra CC0-only: baixar, ler o `.txt` de licença dentro do zip; se disser QAL, **não entra** no padrão (só com decisão explícita do Diego, sabendo que vídeo final pode, mas redistribuir asset/template não). Registrar foto/cópia da licença + data no manifesto — licenças já mudaram uma vez.
- Escala: não publicada por modelo → medir bbox pós-conversão e normalizar; atlas de cor = trocar paleta é fácil, PBR realista não existe aqui.

## 7. KayKit Furniture Bits

Fontes primárias: https://kaylousberg.itch.io/furniture-bits · https://github.com/KayKit-Game-Assets/KayKit-Furniture-Bits-1.0

- Licença: "Free for personal and commercial use, no attribution required. (CC0 Licensed)"; repo: "Licensed under CC0 1.0 Universal, see LICENSE.txt". Pedido (não condição CC0): não revender cópias não modificadas nem reivindicar autoria — respeitar como regra da casa.
- Tiers: FREE 50+ modelos low-poly; EXTRA US$3,95 (+20 assets, 3 texturas alt.); SOURCE US$5,95 (.blend, inclui EXTRA). **Padrão: só FREE.** Pago só com ordem explícita (e continua CC0, mas custo/registro mudam).
- Formato: OBJ/FBX/GLTF, atlas gradiente único 1024×1024 (downsample até 128²). Leve, mobile-friendly. GitHub free 1.0 permite download automatizável e pin por commit (96d5930...) — preferir GitHub p/ reprodutibilidade, guardando LICENSE.txt.
- Escala/qualidade: estilizado coeso, ótimo p/ interior cartoon; mesma regra de medir/normalizar bbox e não misturar com fotorreal sem intenção visual clara.

## 8. Manifesto de assets (schema mínimo)

Um `assets-manifest.json` por projeto/vídeo, 1 entrada por arquivo usado:

```json
{
  "id": "polyhaven:wood_floor",
  "source": "Poly Haven",
  "source_url": "https://polyhaven.com/a/wood_floor",
  "api_url": "https://api.polyhaven.com/files/wood_floor",
  "license": "CC0-1.0",
  "license_url": "https://polyhaven.com/license",
  "downloaded_at": "2027-01-01",
  "files": [{"path": "assets/wood_floor_diff_2k.jpg", "sha256": "...", "bytes": 0, "resolution": "2k"}],
  "physical_size_m": [1.7, 1.7],
  "transform": "repeat calculado; normal GL; sem crédito no vídeo (opcional)",
  "credit_optional": "3D assets from Poly Haven (https://polyhaven.com), free and CC0 thanks to donations"
}
```

Campos obrigatórios: id, source, source_url, license, license_url, downloaded_at, files+hash, resolução/formato. P/ Quaternius/Kenney/KayKit: caminho da cópia do LICENSE.txt/.txt do zip. Sem manifesto = asset proibido no render (auditoria reprova).

## 9. Regras operacionais (resumo executável)

1. **CC0-only por padrão.** QAL, CC-BY, "free for personal", Vault/early-access e tier pago ficam fora até decisão explícita registrada.
2. Realista: Poly Haven (móvel/prop/HDRI) + ambientCG (superfície). Estilizado: Kenney OU KayKit OU Quaternius-CC0 — um estilo por vídeo, não misturar flat com fotorreal.
3. Baixar via API oficial (Poly Haven/ambientCG), nunca scraping; User-Agent com nome do projeto; cache local + hash; render nunca depende de API viva.
4. Menor resolução suficiente: textura 1K–2K, HDRI 1K–2K, modelo glTF 1K. 4K+ só hero justificado no manifesto.
5. Escala sempre física: dimensions da API ou bbox medido; normalizar low-poly p/ metros reais; repeat de textura calculado.
6. Normal map sempre GL/OpenGL no three.js; cor sRGB, dados lineares.
7. Guardar prova de licença (URL + data; .txt do zip quando existir) — Poly Haven/ambientCG não mandam licença no download.
8. Crédito: não exigido em nenhum CC0 acima; creditar Poly Haven é obrigatório **só** se usar live API em produto — não é nosso caso. Crédito opcional na descrição quando não poluir.
9. Nunca usar logo Kenney, renders/thumbnails Poly Haven, nem revender asset cru de KayKit/Quaternius.
10. Kenney: download humano no navegador (robots.txt). Quaternius: conferir .txt antes de qualquer uso.

## 10. Parcial / motivos / não verificado

- **Kenney:** páginas primárias não lidas diretamente pelo agente por respeito ao robots.txt (disallow p/ agentes de IA em /assets/ e /downloads/); licença confirmada por citação da página de suporte/pack em busca + LICENSE.txt espelhado. Confirmar visualmente no download humano.
- **Quaternius:** licença específica (CC0 vs QAL) dos packs Ultimate House Interior/Ultimate Furniture não extraível em texto da página (ícone); só o .txt do zip decide. Tratado como condicional.
- **Categorias Poly Haven/ambientCG:** árvore completa vive em `/taxonomy` e `/api/v3/categories` — não enumerada aqui p/ não congelar lista que muda; consultar na hora da busca.
- **Escalas low-poly** (Kenney/Quaternius/KayKit): não publicadas por modelo; exigem medição de bbox no pipeline.
- Contagens de catálogo (ambientCG ~2 mil materiais etc.) variam; não usar número de busca como fato permanente.
- Isto é leitura operacional de licenças públicas, não parecer jurídico.
