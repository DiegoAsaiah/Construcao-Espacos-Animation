# Estudo A — remotion-3d + threejs-skills (CloudAI-X) + drei (Line/Text/Billboard/ContactShadows/useGLTF)

Contexto de aplicação: vídeos de construção/interiores em Remotion + three.js, render headless sem GPU (SwiftShader/ANGLE/EGL), determinismo absoluto por `useCurrentFrame()`: o frame N tem de sair idêntico independentemente de ordem de render, concorrência, relógio de parede ou histórico de frames anteriores.

Método: leitura estática integral via fetch (conector GitHub, `get_file_contents`, e páginas de docs do drei). Nenhum código clonado foi executado, instalado ou copiado para o projeto; as regras abaixo são paráfrase com origem citada. Onde escrevo **adaptação**, é inferência minha a partir da regra da fonte para o contexto Remotion, não prescrição literal da fonte.

Commits lidos (HEAD no momento da leitura, 2027-01-01): Gang-of-Beads/remotion-killer-skill `6689e4e29fdbef8b0a0945bdd91e185aa88a5318`; CloudAI-X/threejs-skills `9dd1234d3a3bbc23be6d0d46bce63c2962b940c6`; pmndrs/drei `cde4f6aedb2a8a2cc22ea6b6b5209ce4dca3d823`.

## 1. Licenças

- Gang-of-Beads/remotion-killer-skill: **MIT**, Copyright (c) 2026 Gang-of-Beads [gang:LICENSE, 21 linhas/1070 bytes, lido integral].
- CloudAI-X/threejs-skills: **MIT**, Copyright (c) 2026 CloudAI-X [cloud:LICENSE, 21 linhas/1066 bytes, lido integral; confirmado também em cloud:README §License].
- pmndrs/drei: **MIT**, Copyright (c) 2020 react-spring [drei:LICENSE, 21 linhas/1069 bytes, lido integral].

Condição MIT relevante: uso/cópia/modificação permitidos; se copiar código ou trechos substanciais da documentação para dentro do projeto, incluir o aviso de copyright e o texto da licença. Este estudo parafraseia regras e cita a origem, sem reproduzir blocos das fontes. Atenção separada: assets que essas libs carregam em runtime (HDRI de preset do drei `Environment`, decoder Draco via CDN, fontes do troika) têm licenças/origens próprias e, pior para nós, são fetch remoto em tempo de render — ver rejeições.

## 2. Inventário do que foi lido integralmente

### 2.1 Gang-of-Beads/remotion-killer-skill

| Arquivo | Linhas | Bytes | Leitura |
|---|---:|---:|---|
| `skills/remotion-3d/SKILL.md` | 47 | 3832 | integral |
| `LICENSE` | 21 | 1070 | integral |

Fora de escopo (não lidos): as outras skills do repo (remotion-2d, transitions, audio-sync, style-system, rendering, video-qa) e `docs/`. A tarefa pedia só remotion-3d + LICENSE.

### 2.2 CloudAI-X/threejs-skills

README (114 linhas/6652 bytes) e LICENSE lidos integrais. As 18 skills listadas no README existem em `skills/<nome>/SKILL.md`, cada diretório contendo **apenas** o SKILL.md (verificado por listagem). Todas lidas integrais:

| Skill | Linhas | Bytes |
|---|---:|---:|
| threejs-fundamentals | 175 | 11142 |
| threejs-geometry | 196 | 10680 |
| threejs-materials | 204 | 12902 |
| threejs-lighting | 239 | 14575 |
| threejs-textures | 173 | 10048 |
| threejs-animation | 161 | 8753 |
| threejs-loaders | 151 | 9243 |
| threejs-shaders | 219 | 14218 |
| threejs-postprocessing | 222 | 14649 |
| threejs-interaction | 161 | 8689 |
| threejs-performance | 173 | 14407 |
| threejs-react-three-fiber | 170 | 14313 |
| threejs-asset-pipeline | 176 | 11747 |
| threejs-webxr | 162 | 8360 |
| threejs-labels | 167 | 7818 |
| threejs-physics | 372 | 17366 |
| threejs-audio | 126 | 5800 |
| threejs-exporters | 173 | 8157 |
| **Total 18 skills** | **3420** | **202.867** |

Versões alvo declaradas [cloud:README]: three.js **r188** (`three@0.188`), React Three Fiber **9.8**, drei **10.7**, gltf-transform 4.5; exemplos em WebGLRenderer com seção WebGPU/TSL em cada skill. **Ressalva crítica**: várias regras são renomeações/deprecações de r180–r188 (Clock→Timer, RGBELoader→HDRLoader, PCFSoftShadowMap deprecado, passes de AO removidos etc.). Antes de aplicar qualquer uma, conferir as versões realmente instaladas no projeto de interiores; se o projeto estiver em three anterior, a "correção" da skill pode quebrar. Não verifiquei o `package.json` do projeto — fora do escopo desta frente, fica como pendência (§8).

Contagem de padrões incompatíveis com determinismo nas 18 skills (grep sobre os arquivos lidos): `setAnimationLoop` aparece em 16 das 18 (todas menos react-three-fiber e asset-pipeline); `useFrame` só em threejs-react-three-fiber (8 ocorrências); `Timer`/`Clock` em fundamentals, animation, interaction, performance, physics, shaders, react-three-fiber; `Math.random` em geometry (1) e physics (3); `performance.now` em audio e performance. Ou seja: o esqueleto de exemplo de quase toda skill CloudAI-X é um loop de navegador em tempo real — a substância técnica (API, materiais, luz, loaders) é aproveitável, o loop nunca.

### 2.3 pmndrs/drei

O README atual (868 linhas/27833 bytes) virou índice: as seções dos componentes são só links para o site de docs [drei:README linhas 335–351, 361–381, 581–597, 739–743]. Lidos integrais:

| Fonte | Tamanho | Leitura |
|---|---|---|
| README §Basic usage, índice e seções Line/Text/Billboard/ContactShadows/useGLTF | trechos citados | parcial (resto do README é índice de outros componentes, fora de escopo) |
| Docs site: `shapes/line` | 26 linhas renderizadas | integral |
| Docs site: `abstractions/text` | 33 linhas | integral |
| Docs site: `abstractions/billboard` | 22 linhas | integral |
| Docs site: `staging/contact-shadows` | 25 linhas | integral |
| Docs site: `loaders/gltf-use-gltf` | 196 linhas | integral |
| `src/core/Line.tsx` | 100 linhas/3329 bytes | integral |
| `src/core/Text.tsx` | 105 linhas/2898 bytes | integral |
| `src/core/Billboard.tsx` | 54 linhas/1661 bytes | integral |
| `src/core/ContactShadows.tsx` | 159 linhas/5408 bytes | integral |
| `src/core/Gltf.tsx` (contém `useGLTF`) | 64 linhas/2234 bytes | integral |
| `LICENSE` | 21 linhas/1069 bytes | integral |

Não lidos (parcial declarado): internos de `three-stdlib` (Line2/LineMaterial, GLTFLoader, shaders de blur) e do `troika-three-text` (geração SDF, worker de fonte). Motivo: são dependências; o comportamento que importa para determinismo/custo aparece na superfície do drei, mas o custo exato do troika e o momento em que o SDF fica pronto só se confirmam testando no projeto (§8).

## 3. Regras absorvidas — determinismo (o contrato)

1. **Tudo deriva de `useCurrentFrame()`**, lido no markup e passado como props (ex.: rotação = função do frame). Nunca `useFrame()` do R3F para o que precisa ser frame-exato: ele tica no relógio do loop de render, não na timeline [remotion-3d §Core determinism pattern].
2. **Nada de acumulação**: somar delta frame a frame é bug de determinismo; computar sempre o valor absoluto a partir do frame [remotion-3d]. Isso invalida o padrão central das skills CloudAI-X (`rotation.y += delta`, `rotation.y += 0.01`) [cloud:fundamentals, geometry, materials, textures, animation, performance, webxr, audio].
3. **Aleatoriedade só com seed**: posições/scatter via `random(seed)` do Remotion, nunca `Math.random()` [remotion-3d]. Rejeita os exemplos de partículas/física com `Math.random` [cloud:geometry §WebGPU, physics Quick Start/Many Bodies].
4. **Assets assíncronos travam o render**: `delayRender()` no início da carga, `continueRender(handle)` no callback de conclusão (GLTF, HDRI, fontes); sem isso frames renderizam antes de o asset existir [remotion-3d]. **Adaptação**: vale também para Suspense de `useGLTF`/`Text` do drei — não assumir que o Suspense sozinho segura o frame do Remotion; gate explícito e teste (§8).
5. **Cena 3D dentro de `<ThreeCanvas width height camera>`** do `@remotion/three`, que faz a ponte do relógio de frames do Remotion para o R3F [remotion-3d]. Não criar `WebGLRenderer`/`Canvas` próprios nem loop próprio dentro da composição — rejeita o esqueleto de todas as skills CloudAI-X (`new WebGLRenderer`, `setAnimationLoop`, resize listener, `devicePixelRatio`) [cloud:fundamentals e demais Quick Starts] e o `<Canvas>` do R3F [cloud:react-three-fiber]. O que se aproveita dessas skills é API de cena/material/luz/loader, não o bootstrap.
6. **Tempo em shader = `frame/fps`** passado como uniform (`uTime`) [remotion-3d §Materials]. Rejeita `Timer.getElapsed()` alimentando uniform [cloud:shaders Quick Start] e o nó `time`/`deltaTime`/osciladores TSL que "se atualizam sozinhos a cada frame" [cloud:animation, materials, shaders, postprocessing, performance §WebGPU].
7. **Animação de clip por seek absoluto, não por delta** (**adaptação**): o mixer escreve valores nas propriedades a cada `mixer.update(delta)` [cloud:animation]; no Remotion, posicionar a ação no tempo absoluto `frame/fps` (seek) em vez de avançar por delta, para o frame N não depender dos anteriores. Regras da fonte que continuam valendo: ordem importa — `mixer.update` sobrescreve pose manual anterior, então ajuste procedural vem depois do update [cloud:animation Common Mistakes]; clip compartilhável entre mixers; SkinnedMesh pode ser culled fora da pose inicial (recalcular bounding sphere ou `frustumCulled=false`) [cloud:animation §Performance]; clone de modelo skinned só via `SkeletonUtils.clone` [cloud:animation, loaders, react-three-fiber].
8. **Física, se um dia entrar, é pré-computada**: o loop correto da fonte já é fixed-step com acumulador e interpolação, e passo variável "faz o resultado depender do frame rate" [cloud:physics]. No Remotion nem o acumulador serve (depende de histórico): pré-simular offline e amostrar por frame, ou simular do zero até o frame N de forma determinística (**adaptação**). O addon `RapierPhysics` é rejeitado: carrega engine de CDN, tem timer próprio sem pause/dispose [cloud:physics Quick Start].

## 4. Regras absorvidas — câmera, luz, sombra (interiores)

9. **Câmera só programática**; `OrbitControls` é para preview no Studio, omitir/desabilitar na composição final [remotion-3d §Camera work]. Rejeita toda a skill de interação para o render final (controls com damping exigindo `update(delta)`, drag, gizmos, pointer) [cloud:interaction; cloud:react-three-fiber §drei Helpers — OrbitControls do drei atualiza a cada frame e liga damping por padrão].
10. **Um movimento de câmera por cena**; órbita simples = posição por frame (raio + ângulo = frame × velocidade) em torno de alvo com lookAt; dolly-in lento, arco de reveal 30–60°, FOV fixo salvo dolly-zoom deliberado; caminho com keyframes e easing por eixo vence matemática manual por frame [remotion-3d §Camera work]. Para interiores: dolly/órbita curta revelando o cômodo, sem empilhar movimentos.
11. **Rig de luz base**: ambiente 0.3–0.5 + direcional chave 1.5–2.5 de cima/lado + rim colorido atrás [remotion-3d §Lighting rig]. Complemento técnico: intensidades de direcional/ambiente/hemisfério são multiplicadores; **point/spot são candela com falloff inverso-quadrado** — valores úteis vão a centenas conforme a distância (exemplos oficiais 80–1000); `distance` é cutoff suave [cloud:lighting §Light Types and Units]. Em interiores (luminária de teto, abajur), point light com intensidade "2" some — dimensionar pela distância em metros.
12. **Janela = RectAreaLight** (emissor retangular, luz de janela/strip), mas: só ilumina Standard/Physical, **não projeta sombra**, e exige inicializar as tabelas LTC uma vez (`RectAreaLightUniformsLib.init()` no WebGL) [cloud:lighting §RectAreaLight]. Combinar com direcional para a sombra da janela.
13. **Ambiente/IBL**: material metálico/rugoso precisa de environment map para não ficar preto [remotion-3d]; `scene.environment` ilumina Standard/Physical (e Lambert/Phong só no WebGL), intensidade via `scene.environmentIntensity` — `material.envMapIntensity` só escala o envMap próprio do material [cloud:fundamentals, lighting, materials, textures]. HDR equirect: setar `mapping = EquirectangularReflectionMapping` e atribuir direto, sem PMREM manual para arquivo (o renderer pré-filtra) [cloud:lighting §IBL, loaders, textures]. **Nunca preset remoto do drei `Environment`**: presets baixam HDRI remoto em tempo de render; auto-hospedar o `.hdr` local e gatear com `delayRender` [remotion-3d]. Alternativa sem arquivo: `RoomEnvironment` via PMREM [cloud:loaders Quick Start] — **adaptação**: atraente para interiores (ambiente neutro de sala, zero fetch), validar custo/look no headless.
14. **Sombras com três chaves**: renderer + luz + meshes cast/receive [cloud:lighting Quick Start]; seletivas e testando custo, porque shadow map é caro [remotion-3d]. Caixa de sombra direcional cobre só ±5 unidades por padrão — cômodo maior perde sombra silenciosamente; alargar `shadow.camera.left/right/top/bottom` + `updateProjectionMatrix()`; acne: `normalBias` ~0.02, depois `bias` pequeno negativo [cloud:lighting §Shadows]. Spot/point: câmera de sombra é derivada (fov do ângulo, far do `distance`) — controlar por `angle`/`distance`, não na mão [cloud:lighting]. Point light com sombra = 6 faces = até 6 passes [cloud:performance §Fill Rate] — em SwiftShader, evitar.
15. **Congelar sombra de cena estática**: `light.shadow.autoUpdate=false` + `needsUpdate=true` quando algo move [cloud:lighting §Performance, performance]. **Adaptação com cautela no Remotion**: frames são renderizados possivelmente fora de ordem e em processos separados; sombra congelada só é segura se o estado for função pura do frame — em cena de construção (paredes/móveis surgindo), não congelar; no máximo por trecho comprovadamente estático e com teste de frame isolado.
16. **Não ligar/desligar luz nem alternar `castShadow` no meio da cena**: o conjunto de luzes compila em todo material iluminado; adicionar/remover luz ou alternar castShadow recompila shaders (stall). Ligar/desligar por `intensity` [cloud:lighting §Performance]. Idem para flips de `transparent/side/blending/flatShading/vertexColors` e adicionar/remover map: `needsUpdate` + programa novo [cloud:materials, performance §Shader Compile Stalls]. Para reveal de construção, animar opacidade/escala/posição, não a estrutura de luzes/materiais.
17. **SunLight (cascaded) não é para cômodo**: em cena pequena e limitada (sala, diorama) a maior parte cai na cascata de menor resolução; usar DirectionalLight [cloud:lighting §SunLight]. LightProbe antigo não ilumina nada (deprecado r188) [cloud:lighting Common Mistakes] — e probe grid com bake é complexidade desnecessária aqui.

## 5. Regras absorvidas — materiais, cor, texturas

18. **PBR padrão**: `MeshStandardMaterial` é a escolha para superfície realista iluminada; sem luz/ambiente, material iluminado renderiza preto [cloud:materials, loaders]. Hero com metalness 0.6–0.8/roughness 0.15–0.3 + emissive baixo da cor da marca é receita de objeto-produto [remotion-3d] — **não** transplantar para parede/piso/madeira de interior (metalness alto em parede = errado); vale para eletrodoméstico/metal pontual.
19. **Physical só onde paga**: clearcoat (laca/marcenaria laqueada), sheen (tecido/veludo), transmission (vidro) [cloud:materials §MeshPhysicalMaterial]. Custos escondidos: qualquer material com `transmission > 0` em vista faz todo objeto opaco ser desenhado de novo no buffer de transmissão [cloud:performance §Draw Calls] — vidro de box/janela em SwiftShader pode dobrar a cena; testar ou fingir vidro com transparente simples.
20. **Cor de mapa**: textura de cor (map, emissiveMap, canvas como cor) exige `colorSpace = SRGBColorSpace`, senão lava; mapas escalares (normal, roughness, metalness, ao, alpha) ficam no default; GLTFLoader e loaders HDR já setam os deles [cloud:materials, textures, loaders]. Textura própria aplicada em material de modelo glTF precisa `flipY=false` [cloud:loaders].
21. **Tone mapping consciente**: plain three.js default é NoToneMapping; R3F liga ACESFilmic por padrão (`flat` desliga) [cloud:fundamentals, react-three-fiber §Canvas Props]. **Adaptação**: descobrir o que o `ThreeCanvas` do projeto realmente aplica e fixar explicitamente — look de interior muda inteiro entre ACES e nenhum. ShaderMaterial próprio só faz tone mapping/cor se terminar com os includes `tonemapping_fragment` + `colorspace_fragment` [cloud:shaders §Output Color].
22. **aoMap/lightMap** assam oclusão/luz indireta barata (ótimo para interior estático) e leem o canal UV escolhido em `texture.channel` (default `uv`, sem exigir segundo UV) [cloud:materials]. ORM empacotado: ao=R, roughness=G, metalness=B [cloud:textures]. `repeat>1` exige `RepeatWrapping`; mudar wrap/filtro/anisotropia/colorSpace após primeiro render exige `needsUpdate` [cloud:textures].
23. **Textura dimensionada pelo tamanho em tela**: RGBA8 2048² ≈ 22 MB com mips; 1024 é um quarto disso [cloud:performance §GPU Memory]. KTX2 fica comprimido na VRAM e sobe rápido, mas transcoder/workers e fallback para RGBA sem suporte [cloud:textures, asset-pipeline] — em headless sem GPU o ganho é de memória/upload, não de shading; WebP/AVIF só encolhem download e expandem na GPU [cloud:asset-pipeline]. Para render local, priorizar dimensão certa; KTX2 só se memória apertar.

## 6. Regras absorvidas — geometria, linhas, texto, labels

24. **Linha grossa de verdade é Line2**: primitivas de linha têm 1px em WebGL/WebGPU, `linewidth` do LineBasicMaterial é ignorado [cloud:geometry, materials]. O `Line` do drei renderiza `Line2`/`LineSegments2` (prop `segments`), `lineWidth` em pixels, `dashed`, `vertexColors`, e aceita props de Line2/LineMaterial [drei docs Line]. Fonte confirma: sem `useFrame` (determinístico por props), geometria reconstruída quando `points`/`vertexColors` mudam de identidade, `computeLineDistances()` em layout effect (necessário para dashed), `resolution` vem do tamanho do canvas [drei src Line.tsx]. **Adaptação interiores**: contorno de planta, cotas e linhas de chamada com `Line` dashed; manter array `points` estável (memo) ou aceitar reconstrução por frame se a linha anima por frame — custo pequeno, mas geometria nova por frame em 1800 frames soma; preferir revelar por `dashOffset`/escala/clip via props do material a reconstruir pontos. Linha tracejada crua (LineDashedMaterial) exige `computeLineDistances()` ou sai sólida [cloud:materials].
25. **Texto 3D SDF (drei `Text`)**: alta qualidade com antialiasing via troika, todas as props do troika valem, é suspense-based e suspende carregando a fonte; passar `characters` evita FOUC [drei docs Text]. Fonte: `suspend(preloadFont)` + `troikaMesh.sync(callback)` em layout effect, callback chama `invalidate()` [drei src Text.tsx]. Riscos no Remotion: fonte remota/default e sync assíncrono podem deixar o frame sem glifo ou com layout velho — auto-hospedar fonte, passar `characters` com todo o alfabeto usado, gatear com delayRender e testar frame isolado (**adaptação**). Layout por `anchorX/anchorY/position`; `Center` do drei posiciona errado porque a geometria é um quad unitário [cloud:react-three-fiber §drei Helpers]. `Text` é WebGL-only na prática: troika injeta shader via `onBeforeCompile`, quebra no backend WebGPU [cloud:react-three-fiber §WebGPU] — irrelevante se ficarmos em WebGL, fatal se alguém migrar.
26. **Billboard sempre encara a câmera**, com `follow` e travas por eixo `lockX/Y/Z` [drei docs Billboard]. Fonte: implementado com **`useFrame`** que lê o quaternion da câmera e escreve rotação absoluta no grupo interno [drei src Billboard.tsx]. Análise de determinismo: não acumula nada — é função pura da câmera daquele render; **se** o `useFrame` interno disparar uma vez por frame do Remotion depois de a câmera determinística estar posta, o resultado é determinístico; se não disparar (frameloop controlado pelo Remotion), o label fica com rotação velha/identidade. Não assumir: testar dois frames com câmeras distintas renderizados isolados (§8). Alternativa sem depender disso: computar a orientação do label a partir da posição de câmera que nós mesmos derivamos do frame (**adaptação**), ou label 2D em overlay do Remotion.
27. **Labels HTML não entram no canvas**: CSS2D/CSS3D e drei `Html` são DOM sobre o canvas — não aparecem em screenshot do canvas nem em pós-processamento [cloud:labels; cloud:react-three-fiber]. **Adaptação**: no Remotion a captura é da página, então DOM *poderia* aparecer, mas posicionamento/oclusão ficam frágeis; label de cômodo/medida vai ou como `Text`+Billboard na cena, ou como overlay 2D do Remotion projetado por matemática nossa. Sprite com textura de canvas é o label "dentro da cena" com depth test [cloud:labels §Sprite Labels].
28. **Geometria estática se funde/instancia**: merge de estáticos com mesmo material = 1 draw call (inputs precisam mesmos atributos e mesmo estado indexado; `useGroups` para material array); instancing para repetidos (tijolo, ripa, parafuso, cadeira); BatchedMesh para geometrias diferentes com mesmo material [cloud:geometry, performance]. Custo do merge: culling tudo-ou-nada pela bounding sphere única — fundir por cluster/cômodo, não a casa inteira [cloud:performance]. Após mover instâncias, `instanceMatrix.needsUpdate` + `computeBoundingSphere()`, senão culling/raycast usam bounds velhos [cloud:geometry, fundamentals, physics].
29. **Pivot sem tocar vértice**: `mesh.pivot` gira/escala em torno de ponto local — porta abrindo na dobradiça, tampa, basculante [cloud:geometry §Rotating Around a Pivot]. Ângulo sempre função absoluta do frame (regra 2).
30. **Culling traiçoeiro**: teste é por bounding sphere computada uma vez; editar posições ou deslocar em shader exige recalcular ou `frustumCulled=false` [cloud:fundamentals, geometry]. Objeto que "some na borda" em reveal de construção: suspeitar disso antes de culpar a câmera.

## 7. Regras absorvidas — loaders, assets, pipeline

31. **`useGLTF`**: hook de conveniência sobre `useLoader`+GLTFLoader, suspende, retorna `scene/animations/cameras` + mapas `nodes/materials`; `useGLTF.preload(url)` aquece cache; Draco e meshopt ligados por padrão [drei docs Gltf/useGLTF; cloud:react-three-fiber]. Fonte: decoder Draco default é **CDN do gstatic** (`decoderPath` fixo), `useGLTF.setDecoderPath` retargeta, `useGLTF(url,false)` desliga [drei src Gltf.tsx]. No render headless: ou modelo sem Draco, ou decoder auto-hospedado local — nunca fetch remoto por frame/processo. KTX2 em modelo exige `extendLoader` com KTX2Loader + `detectSupport(gl)` [drei docs useGLTF §extendLoader]. Várias cópias: clonar (componente `Gltf` já usa `Clone`; skinned exige SkeletonUtils) [drei src Gltf.tsx; cloud:react-three-fiber]. Cache de loader sobrevive a remount; `clear` só solta a entrada, dispose é nosso [cloud:react-three-fiber §Disposal].
32. **Pipeline de asset decide o wiring do loader**: `extensionsRequired` do glTF é o contrato — Draco/meshopt/KTX2 exigem decoder/transcoder ligados, quantização/instancing/WebP não exigem nada em runtime; arquivo que requer meshopt falha sem `setMeshoptDecoder` [cloud:asset-pipeline, loaders]. `inspect` antes/depois, `validate` como gate [cloud:asset-pipeline]. Compressão é o **último** passo da cadeia (comandos seguintes decodificam e regravam sem compressão) [cloud:asset-pipeline]. Para móveis de interior: quantize (sem decoder, menor em disco/GPU) e join/flatten/instance para draw calls valem mais que Draco, porque eliminam fetch/WASM do render (**adaptação** a partir dos tradeoffs da fonte). `optimize` default é agressivo/genérico — inspecionar e ajustar, `--simplify` pode comer detalhe de marcenaria [cloud:asset-pipeline].
33. **Pré-bake e orçamento por frame**: geometria fundida, textura comprimida/dimensionada, proxy low-poly; custo real = custo por frame × total de frames [remotion-3d §Headless]. Partícula 200–1000 pontos com posições seeded, movimento por matemática de frame [remotion-3d §Particles] — poeira de obra sim, enxame não.
34. **Dispose não é automático nem profundo**: `object.dispose()` não visita filhos nem libera geometria/material/textura; material não libera suas texturas; atravessar a árvore dispondo o que nada mais usa [cloud:fundamentals, loaders, textures, react-three-fiber]. Em render longo com muitos processos, vazamento vira context loss — mas dispose de asset compartilhado faz re-upload no próximo uso [cloud:performance].

## 8. Regras absorvidas — headless, performance, pós

35. **Backend GL explícito**: WebGL em Chrome headless precisa `--gl=angle` (macOS/Windows) ou `--gl=egl`/`--gl=swiftshader` (Linux/CI); SwiftShader sempre funciona e é lento; sintoma "Could not create a WebGL context / BindToCurrentSequence failed" no macOS → `--gl=angle` [remotion-3d §Headless].
36. **Concorrência baixa em 3D**: `--concurrency` alta causa perda de contexto WebGL; cair para 2–4 em composição pesada [remotion-3d]. Sem GPU, cada processo SwiftShader compete por CPU — concorrência é orçamento de CPU, não só de contexto (**adaptação**).
37. **Medir antes de otimizar**: `renderer.info.render.calls`/triângulos/texturas depois do render (contadores resetam a cada `render()`; com vários passes, só o último aparece sem `autoReset=false`+`reset()` manual) [cloud:performance, fundamentals]. Fill rate escala com pixelRatio² — no Remotion, resolução da composição é o pixelRatio; renderizar em escala menor e upscale é alavanca legítima (**adaptação** de cloud:performance §Fill Rate).
38. **ContactShadows é caro e é `useFrame`**: implementação de contact shadow voltada para +Y, props `opacity/scale/blur/far/resolution/color`, `frames` limita quantos frames renderiza (ex.: `frames={1}` para estático) [drei docs ContactShadows]. Fonte: a cada chamada do `useFrame` ele re-renderiza a cena inteira com `overrideMaterial` de profundidade para um render target + 2 passes de blur (4 com `smooth`), resolução default **512** no código (docs exemplificam 256) [drei src ContactShadows.tsx]. Consequências: (a) custo ≈ cena extra + blurs por frame em SwiftShader — usar resolução baixa (128–256), `blur` moderado, ou sombra real de uma direcional; (b) `frames={1}` só serve se o primeiro frame já tem os objetos na pose final — em reveal de construção congela sombra de cena vazia/parcial, rejeitado para esse uso; (c) depende de `useFrame` disparar por frame do Remotion, mesmo teste do Billboard; (d) `overrideMaterial` apaga material — vidro/transparente projeta como opaco. Alternativa barata citada pela própria CloudAI-X: plano com textura radial (blob shadow) [cloud:lighting Common Mistakes] — para móvel assentado no piso, frequentemente basta (**adaptação**).
39. **Pós-processamento com parcimônia**: Bloom real custa um passe por efeito e multiplica render; glow em CSS/overlay transparente entrega ~90% [remotion-3d]. Se usar composer: ordem RenderPass → efeitos lineares → SMAA → OutputPass (tone mapping/cor uma vez, no fim) → FXAA só depois (precisa sRGB); buffers do composer não são multisampled (`antialias` do renderer não alcança), MSAA exige render target próprio com `samples` [cloud:postprocessing]. AO: não há passe de AO no EffectComposer atual (SSAOPass/GTAOPass removidos em r188); WebGL = aoMap assado ou pacote terceiro [cloud:postprocessing] — para interior, aoMap/lightMap assado (regra 22) é o caminho. `composer.render()` dirige passes temporais (FilmPass) com timer interno — passar delta derivado do frame ou não usar passe temporal [cloud:postprocessing §Composer Setup] (**adaptação**: delta fixo `1/fps`).
40. **Shader próprio**: ShaderMaterial é WebGL-only, compila GLSL ES 3.00 (deixar `glslVersion` unset), uniforms atualizados por `.value`, nunca nomear uniform como atributo/matriz já declarada; `onBeforeCompile` com variantes exige `customProgramCacheKey` distinto [cloud:shaders, materials]. Uniform de tempo sempre `frame/fps` (regra 6). Warnings de deprecação THREE.Clock vindos de internos do drei/R3F são inofensivos, não perseguir [remotion-3d; cloud:react-three-fiber — `state.clock` é Clock criado pelo fiber].

## 9. Veredito por skill CloudAI-X

| Skill | Veredito para interiores/Remotion |
|---|---|
| fundamentals | Absorver API/cor/cleanup/culling; rejeitar loop/Timer/import-map CDN/WebGPU. Renomeações só se projeto em r188. |
| geometry | Absorver merge/instancing/BatchedMesh/pivot/Line2; rejeitar loop e `Math.random` de partículas. TextGeometry só para letreiro 3D real (fonte typeface é asset assíncrono). |
| materials | Absorver PBR/Physical/cor de mapa/stencil; rejeitar TSL `time`; transmission com teste de custo. |
| lighting | Absorver quase tudo (unidades, sombra, IBL, RectArea); rejeitar SunLight/probe para cômodo; congelar sombra só com prova. |
| textures | Absorver cor/UV/KTX2/memória; rejeitar VideoFrame/HTMLTexture (tempo real/DOM). |
| animation | Absorver mixer/tracks/ordem/clone; rejeitar delta — seek absoluto (adaptação). |
| loaders | Absorver glTF/Draco/meshopt/KTX2/dispose; rejeitar fetch remoto e `load()` "preenche quando decodificar" sem gate. |
| shaders | Absorver GLSL/uniform/includes; rejeitar Timer e TSL. |
| postprocessing | Absorver ordem de passes/OutputPass; rejeitar WebGPU pipeline, passes temporais sem delta de frame, AO via passe. |
| interaction | Rejeitar para render final (controls/pointer/damping). Raycast só como ferramenta offline de autoria, se tanto. |
| performance | Absorver medir/draw calls/fill/memória/compile stall; rejeitar medição por relógio como lógica de cena e compute TSL. |
| react-three-fiber | Absorver JSX/hooks/dispose/drei verificado; rejeitar `useFrame` acumulativo, `frameloop` próprio, adaptive DPR/PerformanceMonitor (resolução variável = frame não reproduzível), Html. |
| asset-pipeline | Absorver inspect/validate/quantize/join/instance; Draco/KTX2 só com decoder local. |
| webxr | Rejeitar inteiro (headset/sessão/loop XR). Só sobra a noção 1 unidade = 1 metro, que já é nossa escala. |
| labels | Absorver tabela de tipos e sprite; rejeitar CSS2D/CSS3D/Html dentro da composição. |
| physics | Rejeitar ao vivo; só pré-computado e amostrado por frame, se um dia precisar. |
| audio | Rejeitar inteiro no three (áudio é trilha do Remotion; autoplay/positional não fazem sentido). Espectro pré-computado por frame se houver visual reativo [remotion-3d §Particles]. |
| exporters | Fora do render; útil offline para gerar GLB de cena autorada (exportar objeto, não cena com luzes/helpers; shader custom não exporta, assar em textura) [cloud:exporters]. |

## 10. O que rejeitar e por quê (consolidado)

- **`useFrame` acumulativo / delta / `Timer` / `Clock` / `performance.now` / `setAnimationLoop` / rAF próprio** — tempo de parede e histórico, quebram frame-exato e render fora de ordem [remotion-3d; cloud:fundamentals/animation/react-three-fiber]. Exceção vigiada: `useFrame` interno de drei que escreve estado absoluto a partir de inputs determinísticos (Billboard, ContactShadows) — aceitar só após teste (§11).
- **WebGPU/TSL inteiro** (WebGPURenderer, node materials, `time`/`deltaTime`, compute) — headless sem GPU, `ThreeCanvas` é WebGL, e `Text`/`ContactShadows` do drei quebram no backend WebGPU [cloud:react-three-fiber §WebGPU]. Todas as seções "WebGPU and TSL" das 18 skills ficam fora.
- **Fetch remoto em render**: preset HDRI do drei, Draco via gstatic, fonte default/remota do troika, import map CDN, engine de física via CDN [remotion-3d; drei src Gltf.tsx; cloud:physics]. Rede em render = frame refém de latência/cache e processo paralelo disputando; tudo local e gateado.
- **Interação** (OrbitControls/damping, drag, gizmo, pointer, XR, autoplay de áudio) — não existe usuário no render [remotion-3d; cloud:interaction/webxr/audio].
- **Resolução adaptativa** (AdaptiveDpr, PerformanceMonitor dirigindo dpr, pixelRatio do display) — frame tem de ter tamanho fixo e reproduzível [cloud:react-three-fiber §Performance].
- **DOM como label** (Html/CSS2D/CSS3D) dentro da cena — fora do canvas/pós, posicionamento frágil [cloud:labels].
- **Pós pesado por padrão** (bloom multi-passe, DOF, AO de tela) em SwiftShader — custo por frame × frames [remotion-3d; cloud:postprocessing]. Preferir luz/sombra/aoMap bem feitos e overlay 2D.
- **`frames={1}` do ContactShadows em cena que muda** e sombra congelada em reveal — congela estado errado [drei docs/src ContactShadows; cloud:lighting].
- **Trocar estrutura em runtime** (adicionar luz, alternar castShadow/transparent/map) — recompilação e stall, além de estado dependente de histórico [cloud:lighting/materials/performance].

## 11. Pendências de verificação no projeto (não resolvidas por leitura)

1. Versões instaladas de three/R3F/drei/@remotion/three vs. alvo r188/9.8/10.7 das skills — decide quais renomeações valem.
2. `useFrame` interno do drei (Billboard, ContactShadows) dispara exatamente uma vez por frame do Remotion, já com câmera/pose determinísticas? Teste: renderizar frames isolados (ex.: 0 e 90) fora de ordem e comparar com render sequencial.
3. Suspense de `useGLTF`/`Text` segura o frame sozinho ou precisa `delayRender` explícito? Teste com asset propositalmente lento.
4. Tone mapping/cor efetivos do `ThreeCanvas` do projeto (ACES do R3F vs. nenhum) e paridade Studio × render headless.
5. Flag `--gl` e concorrência que funcionam na máquina/CI do projeto, com tempo por frame medido em cena de cômodo representativa (com/sem ContactShadows, com/sem transmission).
6. Fonte do `Text` auto-hospedada + `characters` completo: glifo presente já no primeiro frame renderizado isolado?

## 12. Parcial e motivo

- drei README: lidas as seções dos cinco componentes pedidos + uso básico; o restante é índice de ~150 componentes fora de escopo. As docs reais dos cinco foram lidas integrais no site, e o código-fonte dos cinco, integral no repo.
- Internos de three-stdlib/troika-three-text não lidos: dependências; comportamento relevante capturado na superfície, custo/timing exatos ficam para teste (§11).
- Outras skills do remotion-killer-skill não lidas: fora do pedido desta frente (só remotion-3d + LICENSE).
- Nenhuma regra foi validada executando código — por instrução da tarefa (leitura estática). Tudo que depende de comportamento em runtime está marcado como pendência de teste, não como fato.
