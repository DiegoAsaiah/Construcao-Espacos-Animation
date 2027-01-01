# Construção e Transformação de Espaços

Repositório de skills, ferramentas, técnicas e regras para vídeos verticais de:

1. **Interiores e marcenaria** — cômodo pequeno com medidas reais, antes/depois,
   móveis planejados encaixando um a um.
2. **Construção de casa do zero** — terreno, fundação, estrutura, paredes,
   telhado, instalações, acabamento e entrega, etapa a etapa.
3. **Construção e reforma de espaços** — comercial, quintal, fachada e demais
   espaços transformados.

Stack: Remotion + three.js determinístico por frame, Linux headless sem GPU,
assets CC0, marcenaria e construção paramétricas por código, medidas reais,
cotas na tela, encaixe exploded invertido, PBR/HDRI.

## Estrutura

- `skills/interiores-transformacao/SKILL.md` — skill própria compilada do estudo
  profundo, acionável, com origem citada por regra.
- `docs/estudo-a-remotion-three-drei.md` — determinismo Remotion 3D, 18 skills
  three.js auditadas, drei (Line/Text/Billboard/ContactShadows/useGLTF).
- `docs/estudo-b-marcenaria.md` — Esquadro e furniture-designer integrais:
  spec em mm, folgas, dobradiças, gavetas, sistema 32, cotas, explosão.
- `docs/estudo-c-planta-schema.md` — blueprint3d-modern e openPlan3D: planta,
  paredes, aberturas sem CSG, schema reutilizável, licenças de assets.
- `docs/estudo-d-exploded-gltf.md` — padrão exploded invertido para assembly,
  glTF-Transform/meshoptimizer para headless SwiftShader.
- `docs/estudo-e-assets-licencas.md` — Poly Haven, ambientCG, Kenney,
  Quaternius, KayKit: licenças, APIs, manifesto de assets.
- `docs/estudo-f-construcao-casa-espacos.md` — casa do zero e espaços:
  geradores paramétricos, schema, sequência construtiva filmável, regras
  brasileiras com origem.
- `docs/pesquisa-assets-motor.md` — pesquisa inicial de assets e motor.
- `docs/repos-promissores.md` — levantamento de repositórios que originou o estudo.
- `docs/relatorio-estudo.md` — o que foi lido integralmente, parcial e por quê.

## Regras da casa

- Só CC0 por padrão; CC-BY com crédito e manifesto; NC/ND/Editorial fora.
- Aprender regras e arquitetura das fontes; não copiar código sem licença
  compatível. Origem citada em cada regra absorvida.
- Vídeo é função pura `spec + frame → cena`: determinismo total, sem relógio.
- Medida na tela é medida real do parâmetro. Número falado tem fonte na spec.
- Não é projeto estrutural, elétrico ou hidráulico.
