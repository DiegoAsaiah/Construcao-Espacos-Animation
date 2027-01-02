# Técnicas Validadas — Render Path Tracing em Windows + RX 9070 XT (Bloodshot)

Registrado em 2027-01-01 a partir dos testes reais do piloto **Reforma Banheiro 1,30 × 2,40 m → Spa** em Windows x64 + **AMD Radeon RX 9070 XT** (Vulkan/wgpu). *(Apenas técnicas e parâmetros descobertos nos testes próprios; nenhum arquivo da skill privada de terceiros é incluído neste repositório.)*

## 1. Quando usar Path Tracing (Bloodshot) vs. Remotion + Three.js
- **Remotion + Three.js (`interiores-transformacao`):** preferir quando precisar de **prévia interativa ao vivo no navegador** (play/pause/scrub), personagem Rocketbox animado com falas e render Full HD ultrarrápido (~2–3 min para 60 s).
- **Path Tracing (Bloodshot):** preferir quando o foco for **fotorrealismo archviz real** (vidro com refração `ior: 1.52`, água `ior: 1.333`, reflexo físico em porcelanato, LED quente em nichos/espelhos, demolição física com cacos/poeira e sombras macias reais).

## 2. Como garantir aceleração 100% na GPU AMD RX 9070 XT (`wgpu`)
Nos testes no Windows, dois detalhes fazem o traçador cair silenciosamente para CPU (~11 s/quadro) em vez de rodar na GPU (**2,06 s/quadro** em `540×960` com Open Image Denoise — **5,3× mais rápido**):

1. **Não usar campos `MatExt` exclusivos de CPU/MetalRT:** evitar `dielectric_priority`, `clearcoat`, `transmission` e `weather` nos materiais quando quiser rodar na GPU `wgpu` no Windows. Usar `ior: 1.52` / `1.333` + `roughness` baixo + `transparent_shadows: true` para vidro/água, e `roughness` calibrado para porcelanato.
2. **Manter o atlas de texturas abaixo de `1024 MiB` (`8192` linhas):** no `wgpu`, carregar 4 conjuntos de 4 mapas 2K (16 imagens 2K = ~1409 MiB) estoura o limite de 1024 MiB e volta para CPU.
   - **Receita validada (~980 MiB < 1024 MiB):** usar até **3 conjuntos PBR 2K** (ex.: `wood_table_001` + `concrete_layers_02` completos + `white_plaster_02` sem `ao_2k`, já que o path tracing calcula oclusão ambiente real) + 1–2 props glTF 1K (`ceramic_vase_01`).
   - Medição real obtida: `120 quadros` (`540×960` + OIDN) em **5m22s** (`2,06 s/quadro`, pico `138 ms`/batch na RX 9070 XT) → filme completo de 30 s (`900 quadros` `quick`) em **~31 min**.

## 3. Boas práticas de cena arquitetônica em path tracing
- **Escala em metros + luz calibrada:** `area_light` em cena de 1–3 m pede intensidade de `4–14` (e LED local `2,5–4,5`); valores de `100+` (pensados para escala em decímetros) estouram o cômodo em branco.
- **Convenção dollhouse:** manter a face frontal (`+Z`) aberta (só com soleira baixa e piso de corredor externo atrás) para a câmera nunca ser bloqueada por parede nos ângulos abertos.
- **Escala nunca exatamente zero:** em animações de peças crescendo (`ease(t, a, b)`), só instanciar quando `u > 0.01` — escala `0.0` gera matriz singular (`det = 0`) e trava o verificador.
- **Cotas 3D e portas:** posicionar barras de cota em altura média (`y ~ 1,55 m`, raio fino `0,009`) para nunca colarem na lente na vista zenital; limitar giro da porta interna para não cruzar a câmera.
- **Folhas de vidro do box:** animar entrando de cima ou de lados opostos sem sobrepor planos coplanares no centro.
- **Legenda padrão decupagem:** amarelo `#facc15` (`0xfacc15u32`), caixa alta, negrito com sombra preta grossa a ~78–80% da altura.
