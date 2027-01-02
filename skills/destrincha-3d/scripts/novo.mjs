// Cria um projeto novo: copia o motor com o exemplo, instala o que falta e testa a placa de vídeo.
// uso: node novo.mjs <pasta do projeto>
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), alvo = process.argv[2]; if (!alvo) { console.log('diga a pasta: node novo.mjs <pasta>'); process.exit(1); }
const M = path.join(path.resolve(alvo), 'motor'); if (fs.existsSync(M)) { console.log('já existe: ' + M + ' (nada foi mudado)'); process.exit(1); }
if (+process.versions.node.split('.')[0] < 20) { console.log('precisa de Node 20 ou mais novo; aqui é ' + process.version); process.exit(1); }
for (const c of ['ffmpeg', 'ffprobe']) if (spawnSync(c, ['-version'], { stdio: 'ignore' }).error) { console.log(`falta o ${c}: instale o ffmpeg antes (mac: brew install ffmpeg)`); process.exit(1); }
fs.cpSync(path.join(raiz, 'motor'), M, { recursive: true, filter: p => !/[\\/]motor[\\/](node_modules|saida)([\\/]|$)/.test(p) }); fs.mkdirSync(path.join(M, 'saida'), { recursive: true });
fs.cpSync(path.join(raiz, 'scripts', 'voz'), path.join(path.dirname(M), 'voz'), { recursive: true, filter: p => !/__pycache__|[\\/]voz\.json$/.test(p) });
const i = spawnSync('npm', ['install', '--no-audit', '--no-fund'], { cwd: M, stdio: 'inherit', shell: process.platform === 'win32' }); if (i.status) process.exit(1);
const t = spawnSync(process.execPath, ['teste_gpu.mjs'], { cwd: M, stdio: 'inherit' }); if (t.status) process.exit(1);
console.log(`\npronto: ${M}\n1. troque marca/marca.json e marca/logo.svg\n2. veja um quadro: node render.mjs --quadros 5.6,29.9 --n 16 --escala .4   (sai em saida/q)`);
