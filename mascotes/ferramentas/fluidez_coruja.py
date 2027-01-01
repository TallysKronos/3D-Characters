"""Mede a familia da Sinetriz direto do GLB, com as metas de tecnicas/CORUJA.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_coruja.py 1095_selim 1096_cartacoruja 1097_postalua 1098_sinetriz
emenda, tranco, apoio, pes, desliza, eixo e baixo = os mesmos de fluidez_sombra.py
beira = pote do 1095: quanto (cm) o ponto que toca o chao foge de uma velocidade constante entre dois quadros;  giro = quanto o pote e a cabeca giram no andar (graus)
batida = asa do 1097: atraso de cotovelo e punho em relacao ao ombro (% da volta), descida (% da volta) e atraso do ponto mais baixo do corpo em relacao ao meio da descida
lanca = 1098: quanto o rumo da lanca muda (graus) nos quadros em volta do golpe, e a velocidade maxima da ponta (m/s)"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluidez_sombra as fs
from fluidez import le, clipe, mede
from fluidez_portao import extra as pesos
fs.SEM = fs.SEM + ('capuz', 'rabo', 'leque', 'borla', 'carta', 'fi', 'capa', 'saia', 'asa', 'asb')
fase = lambda x: np.angle(np.fft.rfft(x[:-1] - x[:-1].mean())[1])
def extra(n):
    g, A = le(n); nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; pr = g['meshes'][0]['primitives'][0]['attributes']; P = A(pr['POSITION']); D = A(pr['JOINTS_0'])[np.arange(len(P)), A(pr['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); s = ''
    pts = lambda i: (np.c_[P[D == J.index(i)], np.ones((D == J.index(i)).sum())] @ ib[J.index(i)].T)[:, :3]; t, Q, R, X = clipe(g, A, 'andar'); dt = t[1] - t[0]; yaw = lambda i: np.degrees(np.arctan2(R[i][:, 0, 2], R[i][:, 2, 2])); u = lambda a: (a - a.min()) / np.ptp(a)
    if 'selim' in n:
        i, c = nm['quadril'], nm['cabeca']; q = pts(i); w = np.einsum('tij,vj->tvi', R[i], q) + X[i][:, None]; k = w[:, :, 1].argmin(1); v = np.array([(w[j + 1, k[j], 2] - w[j, k[j], 2]) / dt for j in range(len(t) - 1)]); s = f"beira: v {-np.median(v):.2f} m/s, foge {100 * dt * np.percentile(abs(v - np.median(v)), 75):.2f} cm (pior {100 * dt * abs(v - np.median(v)).max():.2f}) | giro: pote {np.ptp(yaw(i)):.0f}, cabeca {np.ptp(yaw(c)):.0f}"
    if 'postalua' in n:
        z = lambda o: np.unwrap(np.arctan2(R[nm[o]][:, 1, 0], R[nm[o]][:, 0, 0])); f = [fase(z(o)) for o in ('asa_E', 'asa2_E', 'asa3_E')]; vo = lambda a, b: 100 * (((a - b) / (2 * np.pi)) % 1); a = z('asa_E')[:-1]; y = X[nm['quadril']][:-1, 1]; m = len(a); hi, lo = int(a.argmax()), int(a.argmin()); d = ((lo - hi) % m) / m; vel = int(np.gradient(np.r_[a, a, a])[m:2 * m].argmin()); s = f"batida: cotovelo {vo(f[0], f[1]):.0f}%, punho {vo(f[0], f[2]):.0f}%, descida {100 * d:.0f}%, corpo {100 * (((int(y.argmin()) - vel) / m + .5) % 1 - .5):.0f}%, sobe {100 * np.ptp(y):.0f} cm"
    if 'sinetriz' in n:
        t, Q, R, X = clipe(g, A, 'ataque'); i = nm['mao_D']; q = pts(i); q = q[np.linalg.norm(q, axis=1).argmax()]; w = np.einsum('tij,j->ti', R[i], q) + X[i]; d = (w - X[i]) / np.linalg.norm(q); v = np.linalg.norm(np.diff(w, axis=0), axis=1) / np.diff(t); j = int(v.argmax()); e = d[max(0, j - 2):j + 3]; s = f"lanca: rumo muda {np.degrees(np.arccos(np.clip((e @ e.T).min(), -1, 1))):.0f} graus no golpe, ponta {v.max():.1f} m/s, aponta {np.round(d[j + 1], 2)}"
    return s
if __name__ == '__main__':
    F = lambda x: '/'.join(f'{y:.2f}' for y in x)
    for n in sys.argv[1:]:
        n = n.removesuffix('_vivo'); b = pesos(n)['baixo']
        if 'selim' in n or 'postalua' in n: o = mede(n); s = ''
        else: o, r = fs.sombra(n); s = f" | v {r['v']:.2f} m/s, apoio {F(r['apoio'])}, pes min {r['pes']}, desliza {F(r['des'])} cm | eixo {r['eixo']:.1f} cm"
        print(f"{n:15s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]}){s}\n    baixo: " + ', '.join(f'{a} {y:.1f} {q}' for a, (y, q) in b.items()) + (f'\n    {x}' if (x := extra(n)) else ''))
