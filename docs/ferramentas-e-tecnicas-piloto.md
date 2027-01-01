# Técnicas e Ferramentas Validadas — Piloto Quarto 2,80 × 2,60 m

Registrado em 2027-01-01 para manter **100% de reprodutibilidade** entre Claude e Antigravity no Windows + Remotion + Three.js (`--gl=angle`).

## 1. Stack e Versões Testadas
- `remotion@4.0.553` / `@remotion/three@4.0.553` / `three@0.170.0` / `@react-three/fiber@8.18.0` / `@react-three/drei@9.122.0`.
- Render final `1080×1920`, `30 fps`, `H.264` (`--crf=21`, `--concurrency=2`, `--gl=angle`): **1.890 frames em ~2m21s** (**27,7 MB** final).

## 2. Áudio, Voz e Legenda Palavra a Palavra
- **Voz fixa padrão:** Gemini TTS (`gemini-2.5-flash-preview-tts`, voz fixa **`Charon`**, regra Diego 01/01/2027 — no piloto inicial foi usado `Puck`), texto único em lote, remoção de silêncios longos (`silenceremove=stop_duration=0.28:stop_threshold=-40dB`) e normalização `-14 LUFS` / `-1 dBTP` via `ffmpeg`.
- **Timestamps palavra a palavra (`faster-whisper` no Windows):** passar **array numpy** via `librosa.load(wav, sr=16000, mono=True)` para `model.transcribe(audio_arr, ...)` — passar o caminho do arquivo direto falha no `av.open(..., metadata_errors=...)`.
- **Legenda na tela (`Overlay2D.tsx`):** `BebasNeue-Regular.ttf` carregada via `@font-face` + `FontFace` gate (`delayRender`), caixa alta, amarela (`#facc15`) com contorno preto grosso a `79%` da altura, junção automática de decimais (`2,80`).
- **Mix:** cama musical contínua (`~-20 dB` abaixo da voz) + SFX reais da biblioteca (`~-14` a `-20 dB` abaixo da voz, conferido via `ffmpeg astats`).

## 3. Personagem Humano Animado sem Tremedeira
- **Asset:** Microsoft Rocketbox (`male.glb` + `clips.glb`, **MIT**).
- **Regra anti-tremedeira:** clonar com `SkeletonUtils.clone`, `frustumCulled = false`, e no `useLayoutEffect` **nunca chamar `action.reset()` a cada frame** — dar `.play()` apenas quando troca o clipe e atualizar só com `mixer.setTime(seekSec)`.

## 4. Assets Coesos e Entorno Real
- **Não misturar *low-poly flat* (Kenney) com PBR realista (Poly Haven).**
- Vegetação externa realista e leve: `shrub_03` (16k tris) e `shrub_02` (52k tris) + `potted_plant_04` (Poly Haven CC0).
- **Céu e vizinhança visíveis no ângulo da câmera:** câmera de maquete olhando de cima para baixo corta o horizonte do HDRI; incluir plano de céu azul + nuvens + prédios vizinhos + sacada/árvores atrás da janela, cortinas, parede de destaque (`concrete_wall_001`) e corredor externo atrás da porta.

## 5. Colisão e Ancoragem
- **Props ancorados no móvel-pai (`spec.ts`):** `deskLamp`, `notebook`, `alarmClock`, `plant` derivam de `DESK.x / DESK.h`; `wickerBasket` de `NICHE`; `cardboardBox` de `WARDROBE`.
- **Auditoria AABB antes da grade e do link:** validar caixa fechada, abrindo e aberta (ex.: porta de quarto com sinal positivo `+rad` girando para dentro, giro de porta de armário limitado a `88°` para não invadir a bancada nem a parede).

## 6. Miniatura 9:16
- Gerada em `1080×1920` (PNG) com personagem expressivo em primeiro plano, fundo do cômodo transformado, linhas de velocidade sutis e texto em 2 linhas (`branco + amarelo` com contorno preto) dentro da área central segura.
