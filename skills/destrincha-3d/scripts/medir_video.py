"""Mede um vídeo vertical contra a régua do formato: ritmo da câmera, vida própria da imagem, final congelado e som.
uso: python3 medir_video.py video.mp4 [outro.mp4]      com dois vídeos, compara a curva da câmera dos dois
Precisa de ffmpeg, numpy e opencv-python. Leva menos de 1 minuto para ~40 s de vídeo."""
import sys, subprocess, re
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
W, H, FPS = 136, 240, 30
def quadros(v):
    p = subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'fps={FPS},scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'], capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W)
yy, xx = np.mgrid[0:H, 0:W]; m = np.ones((H, W), bool); m[34:64, 15:121] = False          # a legenda fica fora da conta
A = np.c_[((xx-W/2)/H)[m], ((yy-H/2)/H)[m], np.ones(m.sum())]
def par(g):
    a, b = g; f = cv2.calcOpticalFlowFarneback(a, b, None, .5, 4, 17, 2, 5, 1.1, 0); u, v = f[..., 0][m]/H*100, f[..., 1][m]/H*100
    with np.errstate(all='ignore'):
        ku, *_ = np.linalg.lstsq(A[::9], u[::9], rcond=None); kv, *_ = np.linalg.lstsq(A[::9], v[::9], rcond=None); r = np.hypot(u - A@ku, v - A@kv)
    return np.median(np.hypot(u, v)), (r > .12).mean()*100, np.abs(b.astype(int) - a)[m].mean()
def mede(v):
    g = quadros(v)
    with ThreadPoolExecutor(8) as ex: R = np.array(list(ex.map(par, zip(g[:-1], g[1:]))))
    s = np.convolve(R[:, 0], np.ones(3)/3, 'same'); on = s > .55*60/FPS*.55; seg = []; st = None
    for k, o in enumerate(np.r_[on, False]):
        if o and st is None: st = k
        if not o and st is not None:
            if seg and st - seg[-1][1] < 3: seg[-1][1] = k
            else: seg.append([st, k])
            st = None
    seg = [x for x in seg if x[1]-x[0] >= 3]; dur = len(g)/FPS; par_ = ~on
    fim = 0
    for d in R[::-1, 2]:
        if d < .25: fim += 1
        else: break
    e = subprocess.run(['ffmpeg','-hide_banner','-i',v,'-vn','-af','ebur128=peak=true','-f','null','-'], capture_output=True, text=True).stderr
    lufs = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); pico = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    return dict(dur=dur, viagens=len(seg), intervalo=dur/max(1, len(seg)), dviagem=float(np.median([(b-a)/FPS for a, b in seg])) if seg else 0, rapido=on.mean()*100, vida=float(np.median(R[par_, 1])), parada=max((b[0]-a[1])/FPS for a, b in zip([[0, 0]]+seg, seg+[[len(s), 0]])), fim=fim/FPS, lufs=float(lufs[-1]) if lufs else None, pico=float(pico[-1]) if pico else None), s
REGUA = [('intervalo', 'uma viagem de câmera a cada (s)', lambda x: x <= 2.0, 'até 2,0'), ('dviagem', 'duração típica da viagem (s)', lambda x: .2 <= x <= .6, '0,2 a 0,6'), ('rapido', '% do tempo viajando', lambda x: 18 <= x <= 45, '18 a 45'), ('vida', '% da tela com vida própria (câmera parada)', lambda x: x >= 20, '20 ou mais'), ('parada', 'maior trecho sem viagem (s)', lambda x: x <= 4.5, 'até 4,5'), ('fim', 'imagem congelada no fim (s)', lambda x: x <= .5, 'até 0,5'), ('pico', 'pico real do som (dBFS)', lambda x: x is None or x <= -.8, '-0,8 ou menos')]
if __name__ == '__main__':
    vs = sys.argv[1:3]; M = [mede(v) for v in vs]
    print(f"{'':46s}" + ''.join(f'{v.split("/")[-1][:20]:>22s}' for v in vs) + '   alvo')
    print(f"{'duração (s)':46s}" + ''.join(f'{r["dur"]:22.1f}' for r, _ in M)); print(f"{'viagens de câmera':46s}" + ''.join(f'{r["viagens"]:22d}' for r, _ in M))
    for k, n, ok, alvo in REGUA: print(f'{n:46s}' + ''.join((f'{r[k]:14.2f}' if r[k] is not None else f'{"sem som":>14s}') + ('      OK' if ok(r[k]) else ' AJUSTAR') for r, _ in M) + f'   {alvo}')
    if len(M) == 2:
        a, b = M[0][1], M[1][1]; n = min(len(a), len(b)); f = lambda z: np.convolve(np.minimum(z[:n], 4), np.ones(5)/5, 'same'); print(f'semelhança da curva de câmera entre os dois: {np.corrcoef(f(a), f(b))[0, 1]:.2f} (1 = igual)')
