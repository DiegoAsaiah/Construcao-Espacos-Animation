# Estudo D — Exploded/assembly invertido + glTF leve para headless SwiftShader

Data da leitura: 2027-01-01. Método: leitura estática de páginas/docs/README/fonte exibida; **nenhum código clonado foi executado**, nenhum ZIP foi baixado/executado, nenhuma ferramenta foi instalada. Fórmulas e regras abaixo citam a origem; adaptações para marcenaria/construção, Remotion e SwiftShader são marcadas como **inferência/proposta**, não como afirmação das fontes.

## 0. Inventário integral do que foi lido / parcial e motivo

### Lido integralmente (texto retornado pela leitura, sem pular seções)

1. **Goodhandover — Exploded 3D Product View on Scroll (Three.js)** — página completa (363 linhas retornadas): intro, Playground, Variations, Limits, Get the code, fonte `src/effects/exploded-3d-product.js` exibida na íntegra na página (meta, params, variations, limits, how, uses, a11y, faq, prompt, CSS, `create()`), `index.html` exibido, effect styles, Prompt, How it works, Good uses, Accessibility and performance, Questions (incl. licença comercial).
   - Origem: https://goodhandover.co.uk/web-effects/exploded-3d-product/
2. **glTF-Transform — README do repositório** (213 linhas): Introduction, Packages, Scripting API, Command-line API, Credits, License.
   - Origem: https://github.com/donmccurdy/gltf-transform/blob/HEAD/README.md
3. **glTF-Transform — CLI quickstart** (190 linhas): instalação, troubleshooting Sharp, `optimize`, `inspect`, lista completa de comandos da v4.5.0, global options.
   - Origem: https://gltf-transform.dev/cli
4. **glTF-Transform — `simplify`** (44 linhas), **`instance`** (24 linhas), **`textureCompress`** (52 linhas), **`EXTMeshoptCompression`** (226 linhas: read/write/advanced, QUANTIZE vs FILTER, avisos de perda e de performance).
   - Origens: https://gltf-transform.dev/modules/functions/functions/simplify · https://gltf-transform.dev/modules/functions/functions/instance · https://gltf-transform.dev/modules/functions/functions/textureCompress · https://gltf-transform.dev/modules/extensions/classes/EXTMeshoptCompression
5. **meshoptimizer — README principal** (1949 linhas retornadas, lidas em sequência 0→1949): Purpose, Installing, Building, Core pipeline (Indexing, Vertex cache, Overdraw, Vertex fetch, Vertex quantization, Index filtering, Shadow indexing), Clusterization (mesh shading, clustered raytracing, point cloud, partitioning, cluster position quantization), Mesh compression (vertex, index, meshlet, point cloud, vertex filters, versioning), Simplification (basic, attribute-aware, permissive, vertex update, advanced, point cloud, voxel remeshing), Efficiency analyzers, Deinterleaved geometry, Specialized processing (strips, adjacency, tessellation, visibility buffers, opacity micromaps, tangent spaces), Memory management, Experimental APIs, License.
   - Origem: https://github.com/zeux/meshoptimizer
6. **gltfpack — README/página** (206 linhas): Installation, Usage, Decompression, Options (reduzir tamanho / restringir otimizações), Extensions suportadas e emitidas, Custom data, Building, License.
   - Origem: https://meshoptimizer.org/gltf/

### Parcial / não lido — e por quê

- **Goodhandover `../kit/three-kit.js` e `../kit/dom.js`** (`renderer, fit, studio, frameDistance, h, setVars, clamp, ease`): a página exibe só o arquivo do efeito e o `index.html`; o kit não é exibido no texto retornado. Portanto a definição exata de `ease.inOut`, `clamp`, `frameDistance`, `studio` e `fit` **não foi verificada** — onde uso essas funções, descrevo apenas o uso visível no call site e marco a semântica presumida. O ZIP citado na página não foi baixado (leitura estática; baixar/executar estava fora do escopo).
- **Goodhandover `LICENSE.txt`**: não lido diretamente; a página afirma MIT em três lugares e, no FAQ, uso comercial permitido mantendo o aviso de licença nos fontes (ver §5). Tratar como “MIT segundo a página”, conferir o `LICENSE.txt` do ZIP antes de redistribuir código copiado.
- **glTF-Transform — páginas individuais de `join`, `flatten`, `quantize`, `weld`, `dedup`, `prune`, `meshopt`, `reorder`, `palette`**: não abertas uma a uma; o comportamento citado vem da lista de comandos do CLI (lida integralmente), do README, das páginas de `simplify`/`instance`/`textureCompress`/`EXTMeshoptCompression` e de trechos de busca. Defaults finos dessas funções (ex.: bits de quantização do `quantize`, opções de `join`) ficam **não verificados** e não são afirmados como fato aqui.
- **meshoptimizer `js/README.md`** (MeshoptDecoder/Encoder/Simplifier JS/WASM): lido só via trechos de busca, não integralmente. O essencial (papel de cada módulo, MIT) está corroborado pelo README principal, pelo gltfpack e pela doc do glTF-Transform.
- **Licenças `LICENSE.md`** de glTF-Transform e meshoptimizer: texto integral não aberto; MIT + copyright confirmados por README/badge/rodapé das docs e, no meshoptimizer, pela seção License do README com texto de atribuição sugerido. Antes de embutir código-fonte de terceiros, ler o `LICENSE.md` da versão fixada.
- **SwiftShader/Remotion**: nenhuma doc primária dessas ferramentas foi lida neste estudo; tudo que diz respeito a eles é **inferência de engenharia** a partir do contexto dado (render headless em CPU; animação determinística por frame com stagger/spring), a validar em teste de render.

---

## 1. Padrão exploded do Goodhandover — anatomia e fórmulas

### 1.1 Ideia e parâmetros

Cinco partes de um alto-falante (grille, driver, magnet, amplifier board, body) se separam ao rolar, cada uma com label HTML que a segue, e “clicam” de volta ao montar. Controles: `spread` (0.2–3, passo 0.05, padrão 1.2), `axis` (`vertical|horizontal|radial`, padrão vertical), `spin` turntable (0–1, padrão 0.25), `labels` (liga/desliga, padrão ligado), `finish` (graphite/sand/coral). Variações: Teardown (vertical, spread 1.2, spin .25, labels), Side by side (horizontal, spread 1.6, spin 0, sand), Burst (radial, spread 2.4, spin .6, sem labels, coral). A própria página lista como usos “Furniture and kit assembly guides” — ou seja, o padrão já se declara aplicável a guias de montagem de móveis/kit. Origem: página do efeito, seções Playground/Variations/Good uses e `meta.params/variations/uses` na fonte exibida.

### 1.2 Modelo de dados da parte

Cada parte é um `THREE.Group` com meshes filhos, nome, descrição, direção de explosão `dir` (Vector3) e posição montada `home` clonada:

```js
const part=(name,desc,objs,dir)=>{const g=new THREE.Group();objs.forEach(o=>g.add(o));group.add(g);
  return {g,name,desc,dir:new THREE.Vector3(...dir),home:g.position.clone()}};
```

Partes e direções (só Y, magnitudes decrescentes de cima para baixo; corpo vai para baixo):

| i | parte | dir.y | home.y |
|---|-------|-------|--------|
| 0 | Grille | 1.00 | 1.32 |
| 1 | Driver | 0.75 | 1.05 |
| 2 | Magnet | 0.50 | 0.72 |
| 3 | Amplifier | 0.25 | 0.45 |
| 4 | Body | −0.40 | −0.20 |

`homes=[1.32,1.05,.72,.45,-.2]` é aplicado depois da criação e `home` é re-clonado. Regra declarada na página: “Each part has an ‘exploded offset’ (a direction and distance). Scroll progress is eased and multiplied by the spread, and each part’s position is its assembled position plus offset × progress, with parts staggered so they peel away in order.” E o FAQ: carregar o modelo com cada componente como mesh própria, guardar posição montada + direção de explosão e interpolar com o progresso. Limite declarado: em glTF real, **cada parte precisa ser uma mesh separada com pivô sensato**. Origem: fonte exibida (`part`, `parts`, `homes`) + How it works/FAQ/Limits da página.

### 1.3 Fórmula central (por frame, por parte)

```js
const q = ease.inOut(clamp(p*1.3 - i*.06));   // p = progresso do scroll (0..1 presumido)
```

- `p*1.3`: acelera o progresso — a explosão completa antes do fim do scroll.
- `− i*.06`: **stagger** — cada parte atrasa 0.06 de progresso em relação à anterior; a ordem de “descascar” é a ordem do array (topo primeiro).
- `clamp(...)`: presumido clamp para [0,1] (definição no kit não lida — ver inventário).
- `ease.inOut`: easing simétrico (definição não lida; pelo nome e uso, acelera no início e desacelera no fim).

Limiares derivados (aritmética sobre a fórmula): a parte `i` começa a se mover quando `p > i*0.06/1.3 ≈ i*0.046` e satura (`q=1`) quando `p ≥ (1+i*0.06)/1.3`: i=0 → 0.769; i=4 → 0.954. Ou seja, há sobreposição grande entre partes (todas se movem quase juntas, com defasagem pequena) e uma cauda de scroll (p de ~0.95 a 1) sem movimento — respiro no fim.

Deslocamento por eixo:

```js
// vertical
d = dir * (spread * 2.2 * q)
// horizontal
d = ( (i-2)*spread*1.1*q ,  -home.y*q + 0.4*q , 0 )
// radial
ang = i/parts.length * 2π
d = (cos(ang), dir.y*1.5, sin(ang)) * (spread*q)
pos = home + d
rotZ = (axis==='radial') ? q*0.6*(i%2 ? 1 : -1) : 0
```

Leitura das fórmulas:

- **Vertical**: deslocamento proporcional à magnitude de `dir` — quem está mais alto viaja mais; o corpo desce. Com spread padrão 1.2, fator `spread*2.2 = 2.64`; deslocamentos finais: grille +2.64, driver +1.98, magnet +1.32, amplifier +0.66, body −1.056 (unidades de cena). O espaçamento final entre partes vizinhas cresce de forma ordenada — é o clássico exploded em eixo único.
- **Horizontal**: ignora `dir`; distribui as partes em fila centrada (`i−2` para 5 partes) e **achata o Y** para 0.4 (`home.y + (−home.y+0.4) = 0.4` quando q=1) — vira “line-up” de bancada, todas na mesma altura.
- **Radial**: distribui em círculo no plano XZ com componente Y herdada de `dir.y*1.5`, mais rotação Z alternada de até 0.6 rad (~34°) — efeito “burst”, decorativo, perde a leitura de ordem de montagem.
- Posição é sempre `home + d`: **sem física, sem colisão, sem caminho** — interpolação linear no espaço entre montado e explodido, modulada só pelo easing escalar `q`.

### 1.4 Câmera, giro, autoplay

```js
dist = frameDistance(cam,
  axis==='horizontal' ? 2.4+spread*5   : 2.6,          // largura a enquadrar (presumido)
  axis==='vertical'   ? 3.6+spread*3.6 : 3.4,          // altura a enquadrar (presumido)
  1.15);                                                // margem (presumido)
ly = axis==='vertical' ? .4 + ease.inOut(clamp(p*1.3))*spread*1.1 : .4;
cam.position.set(0,.8+ly,dist).applyAxisAngle(X,-.18); cam.lookAt(0,ly,0);
spinA += dt*spin; group.rotation.y = spinA + .5;        // se não pausado
```

- A câmera **recua com o spread** e sobe acompanhando o centro da explosão (`ly`) — enquadramento dinâmico em função do mesmo progresso. Limite declarado: spread acima de ~2 empurra partes para fora do quadro em telefones; a distância compensa “até certo ponto”.
- Turntable contínuo somado a um ângulo inicial de 0.5 rad; `spin=0` desliga (a11y: “nada se move a menos que o usuário role; o turntable pode ser 0”).
- Sem scroll (`p<=0` e não pausado), autoplay senoidal: `p=(sin(auto*.5−π/2)+1)/2` — vai-e-vem suave de período ~12.6 s (se `auto` acumula segundos). Starts paused com `prefers-reduced-motion`, botão Play/Pause visível, render para fora da tela (Accessibility and performance da página).
- Cena: `PerspectiveCamera(32, aspect, .1, 100)`, luz direcional (1.4) em (3,5,4) + `studio()` do kit (ambiente, intensidade 1.1 — implementação não lida), materiais físicos/standard com roughness/metalness/clearcoat por papel (body/trim/metal/cone/pcb/copper). Geometrias procedurais com segmentos altos (cilindros/cones 64 seg, esfera 32×16, torus 64/48) — num demo de 5 partes isso é barato; **não** é referência de orçamento para muitas peças (ver §4).

### 1.5 Labels projetados

```js
pt.g.getWorldPosition(tmp); tmp.x += 1.05; tmp.project(cam);
label.x = ( tmp.x*.5+.5) * w;  label.y = (-tmp.y*.5+.5) * h;
label.opacity = labels ? clamp(q*3-.3) : 0;
```

- Âncora = posição mundial da parte + offset fixo de +1.05 em X **do mundo** (não local da parte); projeção NDC→pixels por frame; label HTML absoluto com `transform: translate(var(--x),var(--y))`, ponto âmbar via `::before` (a “leader line” citada no texto é, no CSS exibido, só o ponto + deslocamento de 14px do balão — não há linha desenhada no código mostrado).
- Opacidade entra cedo: `clamp(q*3−.3)` satura em q≈0.43 — label aparece enquanto a parte ainda viaja.
- Limite declarado: labels HTML projetados se sobrepõem com muitas partes; manter **4–7 callouts**. Nomes/descrições também existem como lista de texto real (visually-hidden) para acessibilidade.
- Fragilidades visíveis no código (leitura estática): sem teste de “atrás da câmera” (z do NDC ignorado), sem oclusão, âncora em X do mundo descola da parte quando o grupo gira (o offset não gira junto), e label não some quando a parte passa atrás de outra. Para vídeo, label em HTML sobre canvas exige compor DOM+canvas no mesmo frame — no Remotion isso é viável (DOM é renderizado junto), mas a projeção precisa ser função determinística do frame, não de `dt`.

Origem de §1: fonte `src/effects/exploded-3d-product.js` e textos da página do efeito (URLs no inventário).

---

## 2. Inversão para assembly (encaixe de peças) — proposta

O exploded é `pos = home + offset·q`, q: 0→1. Montagem é o mesmo trilho ao contrário. Proposta (inferência, ancorada nas fórmulas de §1):

### 2.1 Fórmula invertida com spring por peça

Para a peça `i`, com progresso de montagem `a_i(frame) ∈ [0,1]` (0 = explodida, 1 = encaixada):

```
pos_i(frame) = home_i + offset_i · (1 − a_i(frame))
a_i(frame)   = spring(frame − delay_i)        // Remotion: spring({frame: frame−delay, fps, config})
delay_i      = ordem_de_montagem_i · stagger_frames
```

- **Ordem invertida em relação ao “descascar”**: no exploded, o topo sai primeiro (i crescente atrasa). Na montagem de marcenaria/construção, a ordem é a da dependência física: base/estrutura → laterais/quadro → prateleiras/painéis → portas/frentes → ferragens (parafusos, dobradiças, puxadores) por último. Ou seja, `delay` segue a sequência construtiva, não a altura.
- **Offset ao longo do eixo de inserção**, não radial: `offset_i = eixo_de_entrada_i · distância_i`, onde o eixo é a normal do encaixe (parafuso entra ao longo do próprio eixo; painel desliza na direção do rasgo; prateleira desce sobre os pinos). Radial/burst (§1.3) quebra a leitura de “como encaixa” — reservar, no máximo, para abertura decorativa.
- Distância: proporcional à necessidade de leitura, não fixa: peças grandes viajam mais (como o `dir` decrescente do demo), ferragens viajam pouco e rápido. Teto prático herdado do limite declarado: spread grande estoura o quadro; câmera recua junto (§1.4) ou o offset é limitado por peça.

### 2.2 Spring sem penetração (risco central)

Spring subamortecido passa de 1 (overshoot). Como `pos = home + offset·(1−a)`, `a>1` empurra a peça **para dentro** da peça vizinha — em marcenaria isso lê como erro, não como charme. Mitigações (proposta):

1. Spring bem amortecido para a translação (sem overshoot ou overshoot ≤ ~1–2% da distância, absorvido por uma folga visual de encaixe), e deixar o “bounce” para rotação/escala sutil ou para a câmera.
2. Ou clamp de posição: `a_pos = min(a, 1)` e usar o excedente `a−1` só num settle secundário (ex.: micro-rotação de assentamento, sombra de contato, som de clique).
3. Duas fases por peça: **viagem** (offset grande → pré-encaixe a ~5–10% da distância, com alinhamento de rotação via slerp concluído antes) e **inserção final** (trecho curto, easing suave, velocidade baixa no contato) + **hold** de alguns frames já encaixada antes da próxima peça chegar. É o equivalente temporal do “click back together” da página.
4. Parafuso/rosca: girar em torno do próprio eixo proporcional ao avanço — `voltas = distância_percorrida / passo_da_rosca` (fórmula proposta; passo real só se a peça for literal, senão passo visual constante). Prego/pino: sem giro, entrada reta com desaceleração brusca no fim.
5. Colisão de caminho: a interpolação é reta (§1.3); se a reta cruza outra peça já montada, o offset precisa de waypoint (subir → deslocar → descer) — o padrão Goodhandover **não** resolve isso; é trabalho de coreografia por peça.

### 2.3 Stagger e ritmo (tradução do 0.06)

No demo, stagger é 0.06 de progresso com sobreposição alta (§1.3). Em frames: `stagger_frames` pequeno em relação à duração do spring de cada peça mantém a cascata legível sem virar fila lenta; peças do mesmo grupo (ex.: 4 parafusos de uma dobradiça) podem entrar quase juntas com stagger mínimo, e grupos diferentes com stagger maior + hold. Determinismo: tudo função de `frame` (sem `dt`, sem relógio) — o autoplay senoidal e o turntable por `dt` do demo **não** são portáveis como estão; viram `spin = frame/fps · velocidade` e progresso = função do frame.

### 2.4 Câmera e labels na montagem

- Câmera: manter o princípio de §1.4 (distância/altura função do “quanto falta montar”), invertido: começa recuada vendo o exploded, aproxima/centra conforme monta; ou câmera fixa bem enquadrada para o estado explodido (mais simples e previsível em vídeo vertical — o limite de spread em tela estreita, declarado na página, vale igual).
- Labels: 4–7 callouts no máximo (limite declarado); em montagem, label entra quando a peça está a caminho e sai/atenua ao encaixar (inverso do `clamp(q*3−.3)`), ou só nomeia grupos (estrutura, painéis, ferragens). Âncora deve ser ponto local da peça transformado para mundo — corrigir o offset em X do mundo do demo (§1.5).

---

## 3. Pipeline de otimização glTF — o que as fontes dizem

### 3.1 glTF-Transform: visão geral

SDK glTF 2.0 para JS/TS (Web e Node), pacotes `core` (ler/editar/escrever), `extensions`, `functions` (modificações prontas), `cli`. Posicionamento: controle rápido, reproduzível e sem perdas dos detalhes de baixo nível; bom para empacotar, dividir ou otimizar modelo existente; API gerencia índices e offsets de bytes. CLI em Node LTS; `gltf-transform optimize input.glb output.glb --texture-compress webp` faz “tudo de uma vez”; a doc avisa que **os defaults do `optimize` podem não ser ideais para todas as cenas** e recomenda `inspect` antes para saber se a cena é pesada em geometria, textura ou draw calls, aplicando comandos individuais conforme o problema. Origem: README + CLI quickstart.

Comandos relevantes (lista v4.5.0 lida integralmente): `inspect`, `validate`, `dedup` (deduplicar accessors/texturas), `prune` (remover não referenciados), `instance` (GPU instances de meshes compartilhadas), `flatten` (achatar grafo), `join` (juntar meshes, reduzir draw calls), `meshopt` (comprimir geometria e animação), `quantize` (quantizar, reduzir precisão e memória), `weld` (fundir vértices equivalentes), `reorder` (localidade de referência), `simplify` (reduzir vértices/triângulos), `palette` (palette textures + fundir materiais), textura: `resize`, `webp`, `avif`, `etc1s`, `uastc` (KTX2/Basis), animação: `resample`, `sparse`.

### 3.2 Simplify (glTF-Transform + meshoptimizer)

- glTF-Transform `simplify`: algoritmo baseado em meshoptimizer, menos triângulos/vértices, **com perdas**, preservando qualidade visual “o máximo possível” para os parâmetros. Busca o `ratio` alvo minimizando erro; se o erro passar do limiar `error`, para antes do ratio. Exemplos da doc: ratio 0.0 + error 0.0001 = simplificação máxima limitada a 0,01% de erro; ratio 0.5 + error 0.0001 = mirar 50% com mesmo teto; ratio 0.5 + error 1 = 50% sem teto. Topologia (vértices divididos) também limita; **aplicar `weld` antes** para melhor resultado. Exemplo: `weld({})` → `simplify({simplifier: MeshoptSimplifier, ratio: 0.75, error: 0.001})`.
- meshoptimizer (README, Simplification): reduzir triângulos é “fundamentalmente a forma mais eficaz” de reduzir custo de render/transmissão; os demais algoritmos não afetam a aparência (exceto quantização, impacto mínimo controlado). `meshopt_simplify` gera novo index buffer reusando vértices; erro alvo é desvio aproximado normalizado [0..1] (1e-2 = tentar manter abaixo de 1% das extensões da mesh); **não garante atingir o alvo** (topologia + teto de erro param antes). Erro ilimitado (`FLT_MAX`) chega mais perto do alvo mas pode mudar muito a aparência; alvo 0 simplifica o máximo dentro do erro. Segue a topologia preservando seams/bordas; meshes com topologia inconsistente ou muitos seams (ex.: faceted/flat shading) podem “travar” — **é crítico soldar vértices idênticos** (sem duplicados) e pode valer soldar ignorando atributos reconstruíveis ou usar modo permissivo. `simplifySloppy` ignora topologia/seams/bordas, colapsa detalhe interno pequeno, qualidade geométrica e de atributo pior. Attribute-aware (`simplifyWithAttributes`): pesos por atributo (normais/cores ~1.0; UV ~10–100 conforme densidade, ou peso automático `1/sqrt(área UV média)`); erro total combina posição + atributo. Permissivo (`SimplifyPermissive`): colapsa através de descontinuidades quando o erro é aceitável — recomendado junto com attribute-aware e com proteção seletiva de seams (`SimplifyVertex_Protect`, ex.: UV/sharp creases). Vertex update (`simplifyWithUpdate`): ajusta posições/atributos para simplificação agressiva com mais qualidade, ao custo de memória de vértices por LOD (~dobrar numa cadeia de LODs pela metade); UV deve entrar nos atributos; normais/cores renormalizar/clamp depois. Opções avançadas: `LockBorder` (não colapsar bordas — subsets sem cracks), `ErrorAbsolute`, `Sparse`, `Prune` (remove componentes isolados; recomendado p/ mesh inteira, mas pode remover triângulos ligados a vértices travados), `Regularize` (triângulos mais regulares, custo de qualidade geométrica), `PreserveFolds`, `ErrorClamped`, `DilateBorder` (folhagem). Lock de vértice aumenta chance de travar antes do alvo; `Priority` só torna preservação mais provável. Multi-material: simplificar assume um material; dividir por material com lock de borda, ou codificar material ID no vértice. Voxel remeshing: reconstrói mesh nova (resolução 4–256), fecha interior, funde features mais próximas que um voxel e fecha gaps menores que um voxel; fios/elementos finos em 2 dimensões podem sumir; **experimental**. Origem: doc `simplify` + README meshoptimizer, seção Simplification.

**Leitura para marcenaria (inferência):** caixa/painel já é geometria mínima (12 triângulos + bevel); simplify não tem o que cortar e pode comer bevel, furo de parafuso e aresta viva — especialmente com flat shading (trava ou, permissivo, arredonda a quina). Simplify é para peça escaneada/orgânica/ferragem detalhada de biblioteca, com `error` pequeno (ordem de 0.0001–0.001) e conferência visual do encaixe; nunca simplificar a superfície de contato a ponto de abrir gap visível entre peças.

### 3.3 Instance, join, flatten, dedup, prune, weld, palette

- `instance`: cria GPU instances (`EXT_mesh_gpu_instancing`) para referências compartilhadas de Mesh; em engines que suportam, meshes reusadas desenham com instancing, “reduzindo muito draw calls e melhorando performance em muitos casos”. Se não há certeza de que meshes idênticas compartilham vértices/materiais (“linked duplicates”), rodar `dedup` antes para ligá-las. Exemplo: `dedup()` → `instance({min: 5})` (mínimo padrão 5 cópias para valer). Origem: doc `instance`.
- `join`: “Join meshes and reduce draw calls” (CLI). `flatten`: “Flatten scene graph” (CLI). `dedup`: deduplicar accessors e texturas. `prune`: remover propriedades não referenciadas. `weld`: fundir vértices equivalentes. `palette`: palette textures e fundir materiais. (Descrições do CLI lido integralmente; defaults finos não verificados — ver inventário.)
- gltfpack, em paralelo: por padrão otimiza para vertex fetch e transform cache, quantiza geometria, **funde meshes para reduzir draw calls**, quantiza/resampleia animações e poda/colapsa nós redundantes; simplifica só quando pedido (`-si R`, ratio de triângulos/pontos, padrão 1). Pressupõe que meshes de nós não animados podem ser fundidas. Para **manter elementos manipuláveis**, opções de restrição: `-kn` mantém nós nomeados e meshes ligadas a eles (transformáveis externamente), `-km` mantém materiais nomeados e desliga fusão de materiais nomeados, `-ke` mantém extras, `-vpf` quantização de posição em float (maior, mas não insere nós de dequantização). `-mi` usa `EXT_mesh_gpu_instancing` ao serializar referências à mesma mesh. Origem: página gltfpack, Usage/Options.

**Conflito central com assembly (inferência, mas direta):** `join`/`flatten`/fusão do gltfpack e poda de nós destroem exatamente o que a montagem precisa — identidade, pivô e transform independente de cada peça (o limite declarado do Goodhandover: parte = mesh separada com pivô sensato). Regra proposta: otimizar **dentro** da peça (fundir sub-meshes estáticas da mesma peça e mesmo material, dedup de materiais/texturas, weld), nunca **entre** peças que se movem separadas; preservar nós nomeados (`-kn` no gltfpack; no glTF-Transform, não rodar `join`/`flatten` global — ou rodar só em subárvore estática). Instancing serve para repetidos idênticos (parafusos, pinos, ripas): se cada instância anima com stagger próprio, o transform por instância precisa ser atualizado por frame no runtime (matriz por instância) — viável, mas é código a mais; abaixo de ~5 cópias, o próprio default do `instance` diz que não compensa. Culling: batch de instâncias tende a ser culled como um todo (não verificado nas fontes lidas; tratar como risco a testar, não como fato).

### 3.4 Meshopt compression, quantize, reorder

- glTF-Transform `EXTMeshoptCompression`: `EXT_meshopt_compression` comprime geometria, morph targets e animações com decoder leve e descompressão muito rápida; reduz tamanho de transmissão de dados numéricos em buffer views; textura grande pede compressão complementar. **Para benefício total, aplicar gzip/brotli por cima** — meshopt pré-otimiza para isso; sem compressão secundária, a redução é bem menor. Avisos explícitos da doc: (1) descompressão acontece **antes** do upload para a GPU; meshopt decodifica bem mais rápido que Draco, mas **nenhum dos dois melhora framerate diretamente** — para framerate, simplificar geometria (menos vértices) ou draw calls, não só comprimir; (2) meshopt é **com perdas** (via quantização/filtros): comprimir/descomprimir repetidamente perde precisão — compressão é o último estágio, manter originais sem compressão. Biblioteca meshoptimizer é dependência obrigatória de leitura/escrita e deve ser fornecida pela aplicação; alternativa é o gltfpack. Métodos: `QUANTIZE` (padrão; pré-processa com `quantize()` com perdas até a precisão, depois meshopt sem perdas; boa razão com ou sem supercompressão; equivalente a `gltfpack -c`) e `FILTER` (filtros com perdas; pode sair maior antes, menor depois de gzip/brotli; equivalente a `gltfpack -cc`; decodificação muito rápida nos dois). Comparar por (a) qualidade/perda e (b) tamanho final **após** gzip/brotli. Internamente o transform `meshopt` faz reorder + quantize antes; compressão é adiada para a escrita via I/O. Origem: doc `EXTMeshoptCompression`.
- README glTF-Transform: `gltf-transform meshopt input.glb output.glb --level medium` (comprime geometria, morph targets e animação por keyframe) vs Draco (só geometria, `--method edgebreaker`).
- gltfpack: saída padrão já otimizada p/ GPU com cache optimizers + quantização, carregável por loaders com `KHR_mesh_quantization` (three.js r111+, Babylon 4.1+). `-c` = codecs meshoptimizer (`EXT_meshopt_compression`; three.js r122+ exige `GLTFLoader.setMeshoptDecoder`; Babylon 5.0+ sem setup). `-cc` = compressão adicional + deflate/gzip no transporte (codecs feitos para comprimir de novo). `-cz`/`KHR_meshopt_compression` = compressão máxima. Decoder JS/WASM precisa ser carregado; assume WebAssembly (`-cf` gera fallback sem compressão p/ browsers sem WASM). Origem: página gltfpack, Usage/Decompression/Options.
- meshoptimizer core pipeline (ordem importa): indexing → vertex cache → overdraw (opcional) → vertex fetch → vertex quantization → index filtering → shadow indexing (opcional). Indexing: sem vértices redundantes; remap por equivalência binária (padding deve ser zero); drift de float pode exigir quantizar antes ou remap customizado com tolerância. Vertex cache: reordenar triângulos p/ localidade de reuso (algoritmo adaptativo multi-GPU; variante FIFO cache 16, ~2× mais rápida, geralmente pior). Overdraw: reordenar p/ minimizar overdraw de todas as direções; threshold 1.05 = piorar cache hit ratio no máximo 5%; **pode não beneficiar** conforme renderer/hardware (ex.: tiled deferred mobile não beneficia); em cena vertex-heavy, medir. Vertex fetch: reordenar vértices por ordem de uso, sobre o index buffer final. Quantização: normais 3×8-bit ou 10_10_10_2, posição/UV half-float ou int16 normalizado relativo ao AABB/retângulo UV; dequantização na GPU via formato de entrada, shader quase sem mudança. Index filtering: remove triângulos degenerados/duplicados (conveniente após quantizar, que pode criar redundância). Shadow indexing: segundo index buffer p/ depth-only com menos vértices únicos; nem sempre vale se há poucos seams. Compressão de vértice: codec sem perdas (perda só na quantização/filtros prévios), assume fetch-optimized + quantizado (senão razão ruim), decoder 3–6 GB/s em CPU desktop moderna, razão típica 2–4× sobre dado já quantizado/empacotado, compressores gerais melhoram mais. Compressão de índice: assume cache/fetch-optimized, preserva ordem dos triângulos mas pode rotacionar cada triângulo (provoking vertex muda), alvo ~1 byte/triângulo (típico 1–1.2), decoder 3–6 GB/s. Filtros (octahedral, quaternion, exponential, color): com perdas, um atributo por stream, decoder 5–10 GB/s. Versioning: dado antigo sempre decodifica em versão nova; dado novo decodifica em antiga se versões de encoding forem fixadas. Analyzers (ACMR, ATVR, overfetch, overdraw, coverage) são modelos aproximados — “só medição no hardware alvo é precisa”. Origem: README meshoptimizer, Core pipeline/Mesh compression/Efficiency analyzers.

### 3.5 Textura

- glTF-Transform `textureCompress`: otimiza imagens, opcionalmente redimensiona ou converte p/ JPEG/PNG/WebP/AVIF. Melhor resultado em Node com `sharp` como encoder; sem encoder (sharp é só Node), usa fallback da plataforma e **a maioria das opções de qualidade/compressão é ignorada**. Exemplos: otimizar sem converter; converter p/ WebP excluindo normal maps via `slots: /^(?!normalTexture).*$/`; resize+WebP no browser sem sharp (opções ignoradas). Origem: doc `textureCompress`.
- README: `resize --width 1024 --height 1024`; `webp --slots "baseColor"`; KTX2/Basis: `uastc --slots "{normalTexture,occlusionTexture,metallicRoughnessTexture}" --level 4 --rdo --rdo-lambda 4 --zstd 18` e depois `etc1s --quality 255` — ou seja, UASTC para mapas de dados (normal/occlusion/metal-rough) e ETC1S para o restante/cor, com a justificativa declarada de melhorar VRAM e performance. CLI também tem `avif`, `png`, `jpeg`, `ktxdecompress`, `ktxfix`.
- gltfpack: `-tc` KTX2/BasisU (exige `KHR_texture_basisu`; pode exigir `-tp` p/ WebGL1), `-tw` WebP (exige `EXT_texture_webp`). Binário nativo recomendado sobre npm: arquivos maiores, mais rápido, **suporta compressão de textura** (npm, não necessariamente). Building completo exige fork basis_universal + libwebp. Origem: página gltfpack.
- Extensões que o gltfpack pode emitir: `KHR_mesh_quantization` (padrão, salvo `-noq`), `KHR_texture_transform` (padrão com texturas, salvo `-noq`/`-vtf`), `KHR_meshopt_compression` (`-ce khr`/`-cz`), `KHR_texture_basisu` (`-tc`/`-tu`), `EXT_meshopt_compression` (`-c`/`-cc`), `EXT_mesh_gpu_instancing` (`-mi`), `EXT_texture_webp` (`-tw`). Não suporta extensões vendor/custom (nós de extensão desconhecida são descartados) nem Draco/interatividade. Custom data: atributos desconhecidos geralmente descartados (exceções `_ID/_BATCHID/_FEATURE_ID_n`, `_COLOR_0` por instância); `extras` descartados salvo `-ke` (materiais, nós, primitivas, cenas); `targetNames` de morph sempre preservado. Origem: página gltfpack, Extensions/Custom data.

**Leitura para madeira (inferência):** o custo de textura em render headless é resolução × amostragem por pixel, não bytes em disco. Grão de madeira repetido pede textura tileável pequena (512–1024) reusada entre peças (dedup), não 4K por peça; normal/roughness grandes são o primeiro corte. WebP/AVIF reduzem arquivo e decodificam uma vez no load; KTX2/Basis mira VRAM/GPU — em SwiftShader (CPU), o benefício de formato comprimido de GPU é duvidoso e o transcode pode custar CPU/memória: **não assumir ganho, medir** (ver §4).

---

## 4. O que muda em headless SwiftShader (inferência fundamentada)

Premissa do contexto: renderização WebGL em CPU (SwiftShader), frame a frame para vídeo. Consequências propostas, ligadas às regras citadas:

1. **Framerate/tempo de render é custo de CPU por vértice, por triângulo, por draw call e por pixel** — não de download. Logo a ordem de valor inverte em relação a “asset leve para web”: primeiro reduzir triângulos/vértices (`simplify` onde houver excesso real), draw calls (fundir dentro da peça, instanciar repetidos, poucos materiais), pixels cobertos/overdraw e custo de fragment shader (luzes, sombras, clearcoat/transmissão, MSAA, resolução/DPR). A doc do glTF-Transform sustenta o ponto-chave: compressão (meshopt/Draco) **não** melhora framerate; simplificar e cortar draw calls, sim (§3.4).
2. **Meshopt/Draco/KTX2 viram custo, não ganho, se o asset já está local**: decoder WASM + descompressão por load, transcode de textura, e nenhuma redução do trabalho por frame. Só valem se houver distribuição/download ou limite de disco/memória do pipeline. Quantização (`KHR_mesh_quantization`) reduz memória/banda de vértice e o three.js lê nativamente (gltfpack cita r111+), mas em CPU o ganho é incerto e a perda de precisão pode aparecer em encaixe justo (gap/penetração submilimétrica ampliada em close). Testar A/B com o mesmo frame.
3. **Vertex cache/fetch/overdraw reordering** foi desenhado para caches de GPU (§3.4); em rasterizador de CPU parte do benefício pode não existir, e overdraw reordering pode até não ajudar (a própria doc manda medir em cena vertex-heavy e cita hardware que não beneficia). Não pagar complexidade por isso sem medição local; `reorder target:'performance'` vs `'size'` é escolha a validar, não default cego.
4. **Sombras = cena renderizada de novo** (shadow indexing existe justamente porque depth-only repete a geometria, §3.4). Em SwiftShader, shadow map grande + muitas peças é provavelmente o maior multiplicador de custo; preferir sombra falsa/barata (blob/AO assado/contato) ou shadow map pequeno com poucas peças castando — decisão de direção de arte a medir, não regra das fontes.
5. **Materiais físicos caros** (clearcoat do demo, §1.4; transmissão/iridescência etc. listados como extensões suportadas pelo gltfpack) custam por pixel em CPU. Madeira fosca pede standard material simples, poucas luzes, sem env map pesado — ou iluminação assada na textura quando a câmera é quase fixa.
6. **Determinismo**: nada de `dt`/relógio/autoplay senoidal do demo; posição, câmera, label e giro são função pura do frame (§2.3). Asset deve carregar uma vez e ser reusado entre frames; recriar geometria/material por frame anula qualquer otimização de arquivo.

### Pipeline proposto (duas variantes; comandos ilustrativos, não executados)

**A. Render local headless (prioridade: tempo/frame, preservar peças)**

```
inspect (diagnóstico: geometria? textura? draw calls?)
→ dedup (ligar duplicados, reusar textura/material)
→ prune (remover não referenciado) — cuidado p/ não podar nó de peça/extras necessários
→ weld (só onde houver vértice duplicado; pré-requisito do simplify)
→ simplify apenas em peça pesada, error pequeno (0.0001–0.001), conferindo encaixe
→ instance apenas repetido idêntico ≥5 e com update de matriz por instância previsto
→ textura: resize p/ 1024 (ou 512 em peça pequena), webp baseColor, sem normal map gigante
→ SEM join/flatten global, SEM meshopt/draco/ktx2 (salvo medição contrária)
→ validate + render de prova do frame mais pesado (tudo explodido, tudo visível)
```

Equivalente gltfpack, se usado: preservar nomeados (`-kn -km -ke`), `-si` só se simplificar for decisão, sem `-c/-cc/-tc` por padrão; lembrar que ele funde/poda por padrão e descarta extras/atributos desconhecidos (§3.5) — conferir a árvore de peças depois.

**B. Distribuição/download (prioridade: bytes)** — A + compressão por último: `meshopt --level medium|high` (ou gltfpack `-cc`) + gzip/brotli no transporte; textura WebP ou KTX2 (UASTC p/ dados, ETC1S p/ cor) conforme suporte do loader; manter original sem compressão arquivado (perda acumulativa, §3.4). Loader precisa do decoder registrado (`setMeshoptDecoder` no three.js, §3.4).

Orçamento de cena (proposta a calibrar por medição, não número das fontes): contar triângulos **visíveis no pior frame** (exploded mostra tudo, sem oclusão útil), draw calls ≈ peças × materiais por peça, e pixels = resolução × overdraw. Se estourar, cortar nessa ordem: resolução/DPR e sombras → fragment/material → triângulos de peça decorativa → draw calls via fusão interna/instancing → textura.

---

## 5. Licenças

- **Goodhandover exploded**: MIT segundo a página (“Built with Three.js · WebGL · JavaScript. MIT licensed”, “MIT licence” no Get the code, comentário no `index.html` exibido remetendo a `LICENSE.txt`). FAQ: “Is this effect free to use on a commercial website? Yes. The code is MIT licensed: use it in personal or commercial projects. Keep the licence notice in the source files.” Ou seja: uso comercial permitido, manter aviso de licença nos fontes. `LICENSE.txt` não lido diretamente (inventário).
- **glTF-Transform**: MIT — README fecha com “Copyright 2024, MIT License” e badge de licença; docs em gltf-transform.dev. Uso comercial não é restringido pela MIT; manter copyright/aviso ao redistribuir código. `LICENSE.md` integral não aberto neste estudo.
- **meshoptimizer + gltfpack**: MIT — README: “available to anybody free of charge, under the terms of MIT License”, com pedido de atribuição na documentação/créditos voltados ao usuário, texto sugerido: “Uses meshoptimizer. Copyright (c) 2016-2026, Arseny Kapoulkine”. Página do gltfpack repete MIT (ver `LICENSE.md`). Incluir essa atribuição nos créditos do produto/vídeo quando a ferramenta/biblioteca fizer parte do pipeline distribuído.
- Nenhuma das três licenças cobre **assets de terceiros** (modelo glTF, textura de madeira, fonte): licença do asset é separada e precisa ser verificada por asset. Também não cobrem three.js/Remotion/SwiftShader em si (fora do escopo lido).

Origens: página do efeito (FAQ/Get the code), README glTF-Transform (License), README meshoptimizer (License), página gltfpack (License).

---

## 6. Riscos e armadilhas (consolidado)

1. **Otimização destrói a montagem**: `join`/`flatten`/fusão e poda de nós (glTF-Transform e gltfpack por padrão) removem identidade/pivô das peças; extras e atributos desconhecidos são descartados pelo gltfpack sem `-ke`. Mitigação: otimizar dentro da peça, preservar nomeados, conferir árvore/nomes/pivôs depois de cada passo, guardar o asset-fonte intacto.
2. **Simplify come o encaixe**: bevel, furo, aresta viva e superfície de contato são justamente o que o simplifier pode colapsar; flat shading trava ou exige permissivo (que arredonda quina). Mitigação: simplify só em peça pesada, erro pequeno, lock de borda/proteção de seam, inspeção visual do contato.
3. **Quantização/meshopt repetidos perdem precisão** (doc explícita) e podem abrir gap ou penetração em junta justa. Mitigação: comprimir uma vez, no fim, a partir do original; em render local, talvez não comprimir.
4. **Compressão ≠ performance**: meshopt/Draco não sobem framerate (doc explícita); em SwiftShader podem só adicionar decode/transcode. Medir tempo de frame, não tamanho do arquivo, como critério.
5. **Spring com overshoot penetra a peça vizinha** (§2.2); stagger na ordem errada monta peça antes do apoio; caminho reto cruza peça já montada. Coreografia por dependência + waypoint quando preciso.
6. **Labels**: teto prático 4–7 (declarado); projeção sem oclusão/behind-camera no demo; âncora em X do mundo descola com giro. Em vídeo, label demais vira ruído e custo de DOM por frame.
7. **Enquadramento**: spread grande estoura tela estreita/vertical (declarado p/ telefone); câmera que recua demais encolhe a peça e perde o detalhe do encaixe. Projetar offsets para o formato final.
8. **Extensões e loader**: saída pode exigir `KHR_mesh_quantization`, `EXT_meshopt_compression` (+ decoder WASM registrado), `EXT_mesh_gpu_instancing`, `KHR_texture_basisu`/`EXT_texture_webp` conforme flags (§3.5). Loader sem suporte = asset que não abre ou abre errado; validar no runtime real (headless) antes de produzir a série.
9. **Defaults do `optimize`** podem não servir à cena (doc explícita) — e, para assembly, o default que funde/achata é ativamente errado. `inspect` primeiro, pipeline explícito depois.
10. **Não determinismo**: `dt`, autoplay e turntable contínuo do demo quebram render por frame reproduzível; converter tudo para função do frame.
11. **Licença**: manter avisos MIT e atribuição do meshoptimizer; conferir `LICENSE.txt/LICENSE.md` da versão usada e a licença de cada asset/textura separadamente.

---

## 7. Síntese acionável

- Padrão: `pos = home + offset·(1−a_i(frame))`, offset no eixo de inserção, `a_i` = spring com delay por ordem construtiva, sem overshoot na translação (ou clamp + settle secundário), duas fases (viagem + inserção) com hold no contato, labels ≤7 ancorados na peça, câmera função do progresso ou fixa p/ o exploded.
- Asset: peça = nó nomeado com pivô sensato; otimizar dentro da peça (dedup/prune/weld, fusão interna, textura ≤1024 reusada), simplify só onde há excesso, instanciar repetido ≥5 com update por instância, nada de join/flatten global.
- SwiftShader: otimizar tempo/frame (triângulos, draw calls, pixels/overdraw, shader, sombras), não bytes; meshopt/KTX2 só com medição ou necessidade de distribuição, sempre por último e a partir do original.
- Licenças MIT nas três frentes, com avisos mantidos e atribuição ao meshoptimizer; assets de terceiros à parte.
