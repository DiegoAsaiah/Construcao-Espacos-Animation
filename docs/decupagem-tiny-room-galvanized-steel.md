# Decupagem — Tiny Room / Galvanized Square Steel 3D Makeover (2Qjkte8KTus)

Referência: https://www.youtube.com/watch?v=2Qjkte8KTus (*"Little John's 0m² apartment"* — padrão viral da tendência *Home Design 3D / Galvanized Square Steel*, que soma dezenas de milhões de views no YouTube Shorts e TikTok).  
Decupado em 2027-01-01 a partir do vídeo obtido via `yt-dlp` (uso interno de estudo), contact sheet de 30 quadros (0,48 fps) + medições `ffmpeg`.

## Ficha medida

| Item | Valor |
|---|---|
| Duração | 59,11 s (formato Short 9:16) |
| FPS | 30 fps |
| Cortes secos (`scene>0.20`) | **0** — câmera entra/gira continuamente dentro do micro-espaço |
| Áudio | LRA 2,4 LU, true peak −0,4 dBFS (voz contínua bem comprimida + SFX rápidos de encaixe) |

## Estrutura em atos (absurdo → esqueleto metálico → funções empilhadas → conforto)

1. **Gancho absurdo no quadro 0 (0–6 s · quadros 1–4):** Micro-espaço claustrofóbico cercado por janelas de arranha-céu com **skyline urbano real** ao fundo; objetos/caixas amarelas caindo e avatar sem espaço nem para deitar.
2. **Espinha estrutural metálica (6–14 s · quadros 5–7):** Barras de aço galvanizado entram encaixando na janela/parede + close exagerado de parafusos de expansão fixando a estrutura (dá "lógica construtiva" satisfatória antes da marcenaria).
3. **Revestimento quente + cama elevada com armazenamento (14–24 s · quadros 8–11):** Placas de madeira clara cobrem o aço; compartimentos/nichos inferiores nascem com roupas e colchão pousa em cima.
4. **Micro-zonas empilhadas 1 por beat (24–48 s · quadros 12–23):**
   - Armário vertical iluminado com LED quente (quadros 13–14).
   - Banheiro-corredor completo com vaso, ducha, prateleiras de produtos e **porta de vidro canelado/translúcido** (quadros 15–20).
   - Bancada/mesa dobrável na janela panorâmica + mini-cozinha embutida (quadros 21–26).
5. **Clímax de conforto noturno (48–59 s · quadros 27–28):** Projetor/tela de cinema desce na parede, luz quente acende em contraste com o azul frio da cidade lá fora.

## Técnicas absorvíveis (100% viáveis no Remotion + Three.js)

1. **Contraste térmico forte (frio fora × quente dentro):** cidade/céu azul frio na janela × madeira clara + LED âmbar quente dentro. Com HDRI + `pointLight` quente no Three.js, esse contraste fica cinematográfico de verdade.
2. **Ritmo de 1 função nova a cada ~2 s:** nenhuma explicação longa — cada frase dispara uma função surpresa (cama, guarda-roupa, banheiro oculto, mesa na janela, cinema).
3. **Estrutura antes do acabamento:** mostrar o esqueleto metálico + fixação antes da madeira aumenta muito a satisfação visual (*oddly satisfying*) e a retenção.
4. **Porta de vidro translúcido/canelado separando zonas:** no Three.js (`MeshPhysicalMaterial` + HDRI), divisórias de vidro criam profundidade realista sem bloquear a luz.
5. **Diferencial competitivo nosso:** os vídeos virais desse formato parecem SketchUp simples; fazer o **mesmo ritmo viciante** com **PBR 2K + HDRI no Remotion + Three.js** eleva drasticamente o valor percebido e o salvamento.
