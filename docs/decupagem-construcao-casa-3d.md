# Decupagem — Construção de Casa Passo a Passo em 3D (Pavel Drábek — Hy0cGyXCOfg)

Referência: https://www.youtube.com/watch?v=Hy0cGyXCOfg  
Canal: *pavel drábek | architecture & design* — *"How a Modern House Is Built | 3D CONSTRUCTION ANIMATION"*  
Decupado em 2027-01-01 a partir do vídeo obtido via `yt-dlp` (uso interno de estudo), contact sheet de 30 quadros (0,13 fps) + medições `ffmpeg` (`ebur128`, detecção de cortes `scene>0.20`).

## Ficha medida

| Item | Valor |
|---|---|
| Duração | 218,87 s (~3m39s; adaptável para Short de 30–60 s acelerando as etapas) |
| FPS | 30 fps |
| Views / likes (leitura 2027-01-01) | 10.511 views / 266 likes (série de referência do formato *"How a Modern House Is Built"* que gera milhões de views somados no nicho) |
| Cortes secos (`scene>0.20`) | **0** — transição contínua de câmera e montagem progressiva |
| Áudio | LRA 8,2 LU, true peak −9,0 dBFS (trilha instrumental suave, sem narração obrigatória — formato exportável globalmente) |

## Estrutura em atos (resultado → terreno → obra → entrega)

1. **Abertura-payoff (0–15 s · quadros 1–2):** 2 planos curtos da casa **já pronta** com luz natural, vegetação real e pergolado de madeira. Estabelece o desejo imediatamente antes de voltar ao zero.
2. **Terreno e escavação (15–35 s · quadros 3–4):** Câmera isométrica 3/4 sobre lote gramado cercado por arbustos reais (nunca vazio). Solo é escavado marcando exatamente a planta das sapatas corridas/baldrame.
3. **Instalações enterradas + fundação (35–65 s · quadros 5–8):** Tubulação de esgoto **laranja** entra nas valas **antes** do concreto/radier fechar; sapatas, cintas e laje de fundação sobem em camadas.
4. **Impermeabilização + alvenaria (65–95 s · quadros 9–11):** Manta asfáltica **preta** cobre toda a base; paredes sobem já reservando vãos de portas e janelas com vergas.
5. **Cobertura + isolamento em cor-código (95–145 s · quadros 12–18):** Laje de cobertura fecha; placas de isolamento térmico entram em **rosa choque** (cor-código viva que torna visível a camada técnica oculta antes do reboco cobrir!).
6. **Reboco + madeira + acabamento externo (145–190 s · quadros 19–25):** Reboco cinza claro cobre o isolamento; esquadrias escuras, ripado de madeira e deck de entrada entram peça a peça.
7. **Mergulho no interior pronto (190–219 s · quadros 26–28):** Câmera sai da isométrica externa e entra na varanda/sala mobiliada, fechando o arco visual da abertura.

## Técnicas absorvíveis (100% viáveis no Bloodshot e no Remotion/Three.js)

1. **Abrir com 1–2 s do resultado pronto** antes de limpar para o terreno vazio (gancho de curiosidade imediata para Shorts).
2. **Lote com entorno verde constante:** grama + cerca viva ao redor do terreno inteiro mantém escala e realismo durante toda a obra (compatível com `kit/ground.blood` + `kit/lawn.blood` no Bloodshot).
3. **Cor-código nas camadas ocultas:** esgoto laranja, impermeabilização preta/azul-turquesa e isolamento rosa choque fazem o espectador entender instantaneamente o que está acontecendo **mesmo sem narração**.
4. **Câmera isométrica 3/4 estável com órbita lentíssima:** o espectador nunca perde a referência espacial da planta; só no final a câmera mergulha para altura de olho no interior.
5. **Zero cortes secos:** cada camada nasce/sobe sobre a anterior sem corte de cena.
6. **Formato sem barreira de idioma:** funciona tanto com narração `Charon` em PT-BR (explicando regras NBR) quanto em versão global só com SFX de obra + trilha.
