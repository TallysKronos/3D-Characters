"""Aplica as regras do estilo novo a um mon ja pronto, sem editar o script dele:

    python mascotes/refina.py torrim saida.png            # arte, antes e depois (frente, 3/4, perfil)
    python mascotes/refina.py torrim saida.png grava      # grava tambem refinados/torrim.glb; o .glb original nao muda

  forma  mais lados e aneis intermediarios nas pecas de `tubo`: some a quina, a silhueta continua a mesma
  cor    cada rampa vira dois tons, medidos na arte (SoulDex.png)
  olho   branco cortado por uma linha reta, iris oval pequena, sem aro preto em volta
Desliga uma regra com sem=forma, sem=cor ou sem=olho. Serve de ponto de partida: silhueta, focinho e pecas novas continuam sendo trabalho no script do mon.
"""
import glob, importlib, os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']
import lowpoly, corpos, foto
from lowpoly import V, uni, Mascote, Tinta
NUM = dict(torrim='949', boiote='950', graofo='951', dobracula='086', dobrinco='088', dobrim='087', dober='085', rabbito='028', rai='168')
CORTE = .40                                                            # abaixo desta luz a cor e a sombra
tubo0, cor0 = Mascote.tubo, Tinta.cor; ini0, tinta0 = Mascote.__init__, Tinta.__init__; olho0 = corpos.olho

def lab(c):
    c = np.asarray(c, float).reshape(-1, 3) / 255; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92); x = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.9505, 1, 1.089]
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.c_[116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])]

def arte(nome):
    n = NUM.get(nome, nome[:3]); return glob.glob(glob.escape(AQUI + '/refs/soulmons-501/Formas') + f'/{n} -*/SoulDex.png')[0]

class Cores:
    """Escolhe na arte a cor e a sombra que correspondem a cada rampa do script."""
    def __init__(s, nome, n=28):
        a = np.asarray(Image.open(arte(nome)).convert('RGBA')); a = a[a[..., 3] > 200][:, :3]; q = Image.fromarray(a[None]).quantize(n, Image.Quantize.MEDIANCUT, kmeans=6); k = np.bincount(np.asarray(q).ravel(), minlength=n)
        s.c = np.array(q.getpalette()[:3 * n]).reshape(-1, 3); s.k = k[:len(s.c)] / k.sum(); s.L = lab(s.c); s.feito = {}
    def par(s, r):
        ch = r.tobytes()
        if ch not in s.feito:
            R = lab(r); meio = R[len(r) // 2:]; d = np.linalg.norm(s.L[:, None] - meio[None], axis=2).min(1); i = int(np.argmax(np.sqrt(s.k) / (d + 4) ** 2))
            base = s.c[i] if d[i] < 14 else r[len(r) // 2]; B = lab(base)[0]                       # a arte nao tem essa cor: fica a do script
            dl = B[0] - s.L[:, 0]; tinta = np.linalg.norm(s.L[:, 1:] - B[1:], axis=1); mt = np.degrees(np.arctan2(s.L[:, 2], s.L[:, 1]) - np.arctan2(B[2], B[1])); mt = abs((mt + 180) % 360 - 180); cr = np.hypot(*B[1:]); ok = (dl > 7) & (dl < 24) & (tinta < 16) & (s.k > .003) & ((mt < 22) | (cr < 12)) & (np.hypot(s.L[:, 1], s.L[:, 2]) > .72 * cr)
            sombra = s.c[np.argmax(np.where(ok, np.sqrt(s.k) / (tinta + 5), -1))] if ok.any() else np.round(base * [.74, .70, .80])
            s.feito[ch] = np.array([sombra, base], np.uint8)
        return s.feito[ch]

def pchip(x, Y, X):
    """Curva que passa pelos pontos sem passar deles."""
    h = np.diff(x)[:, None]; d = np.diff(Y, axis=0) / h; m = np.zeros_like(Y)
    if len(x) > 2:
        w1, w2 = 2 * h[1:] + h[:-1], h[1:] + 2 * h[:-1]; ok = d[:-1] * d[1:] > 0
        with np.errstate(all='ignore'): m[1:-1] = np.where(ok, (w1 + w2) / (w1 / d[:-1] + w2 / d[1:]), 0)
    m[0], m[-1] = d[0], d[-1]; i = np.clip(np.searchsorted(x, X, 'right') - 1, 0, len(x) - 2); H = h[i]; t = ((X - x[i])[:, None]) / H
    return Y[i] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * H * t * (1 - t) ** 2 + Y[i + 1] * t * t * (3 - 2 * t) + m[i + 1] * H * t * t * (t - 1)

def tubo(s, osso, aneis, pinta, n=8, *a, **k):
    A = np.array(aneis, float); grande = A[:, 3:].max()
    if n < 6 or grande < .022: return tubo0(s, osso, aneis, pinta, n, *a, **k)                      # garra e espinho continuam em quina
    x = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A[:, :3], axis=0), axis=1) + .35 * abs(np.diff(A[:, 3:], axis=0)).max(1) + 1e-6)]
    if len(A) > 2 and grande > .035:
        cortes = 2 if len(A) < 9 else 1; X = np.concatenate([np.linspace(p, q, cortes + 1)[:-1] for p, q in zip(x, x[1:])] + [x[-1:]])
        for ponta, i, j in ((0, 0, 1), (1, -1, -2)):                                               # ponta fechada vira cupula, nao cone
            if A[i, 3] == 0 and grande > .08:
                u = np.array([.12, .36]); X = np.r_[X, x[i] + (x[j] - x[i]) * u]
        X = np.unique(X.round(9)); B = pchip(x, A, X)
        for i, j in ((0, 1), (-1, -2)):
            if A[i, 3] == 0 and grande > .08:
                q = (X - x[i]) / (x[j] - x[i]); f = (q > 0) & (q < 1); B[f, 3:] = A[j, 3:] * np.sqrt(1 - (1 - q[f, None]) ** 2)
                B[f, :3] = A[i, :3] + (A[j, :3] - A[i, :3]) * q[f, None]
        for nome in ('corte', 'tang'):
            if k.get(nome) is not None: G = np.array(k[nome], float); k[nome] = uni(np.c_[[np.interp(X, x, G[:, c]) for c in range(3)]].T)
        A = B
    tubo0(s, osso, A, pinta, {6: 10, 7: 12, 8: 14, 9: 14, 10: 18}.get(n, max(n, 16)), *a, **k)

def macia(n, k):
    """Media das normais numa janela de k texels: a beira da sombra vira curva, sem seguir as faces."""
    for e in (0, 1):
        r = max(1, int(n.shape[e] * k)); 
        if n.shape[e] < 6: continue
        N = np.moveaxis(n, e, 0); N = np.concatenate([np.repeat(N[:1], r + 1, 0), N, np.repeat(N[-1:], r, 0)]); c = np.cumsum(N, 0); n = np.moveaxis((c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1), 0, e)
    return uni(n)

def liga(nome, sem=()):
    if 'forma' not in sem:
        Mascote.tubo = tubo
        def tinta(t, p, n, u, v): tinta0(t, p, macia(np.array(n), .09) if n.ndim == 3 and np.ptp(n.reshape(-1, 3), 0).max() > 1e-6 else n, u, v)
        Tinta.__init__ = tinta
    def ini(s, *a, **k): ini0(s, *a, **k); s.max_tri = 9000; s.atlas = np.maximum(s.atlas, 1024)
    Mascote.__init__ = ini
    if 'cor' not in sem:
        C = Cores(nome)
        def cor(t, r, onde=None, luz=None):
            if len(r) < 3 or Tinta.chapada: return cor0(t, r, onde, luz)
            L = t.luz if luz is None else np.broadcast_to(luz, t.u.shape); c = C.par(np.asarray(r))[(L > CORTE).astype(int)]; m = np.ones(t.u.shape, bool) if onde is None else onde; t.img[m] = c[m]; return t
        Tinta.cor = cor
    if 'olho' not in sem:
        def olho(t, c, normal, rx, ry, iris, giro=0., bravo=.35, branco=True):
            a, b, f = t.plano(c, normal); k, s = np.cos(giro), np.sin(giro); a, b = a * k + b * s, -a * s + b * k; e = lambda x, y, p, q: f & (((a - x) / p) ** 2 + ((b - y) / q) ** 2 < 1)
            reta = ry * .42 + (bravo + .12) * a; P = lowpoly.rampa('231f2e'); W = lowpoly.rampa('fbf8f2')
            t.cor(P, e(0, 0, rx + .0045, ry + .0045) & (b < reta + .011)); d = e(0, 0, rx, ry) & (b < reta); t.cor(W if branco else iris[1], d)
            ix, iy = -rx * .24, -ry * .06; t.cor(iris[0], d & e(ix, iy, rx * .46, ry * .60)); t.cor(iris[1], d & e(ix, iy - ry * .10, rx * .33, ry * .42)); t.cor(P, d & e(ix, iy + ry * .04, rx * .19, ry * .32)); t.cor(W, d & e(ix + rx * .17, iy + ry * .22, rx * .12, ry * .12))
        for md in [corpos, *sys.modules.values()]:
            if getattr(md, 'olho', None) is olho0: md.olho = olho

def folha(nome, L=420):
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): return foto.folha(nome, L)[:, :3 * L]

if __name__ == '__main__':
    nome, saida, *o = sys.argv[1:]; sem = [x[4:] for x in o if x.startswith('sem=')]; L = 420; antes = folha(nome, L); n0 = len(sys.modules[nome].m.dados['F'])
    ficam = {'lowpoly', 'corpos', 'foto', '__main__'}
    for k in [k for k, v in sys.modules.items() if k not in ficam and str(getattr(v, '__file__', '') or '').startswith(AQUI)]: del sys.modules[k]
    liga(nome, sem); depois = folha(nome, L); m = sys.modules[nome].m; a = Image.open(arte(nome)).convert('RGBA'); a = a.crop(a.getbbox()); k = (L - 20) / max(a.size); a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
    r = Image.new('RGB', (4 * L, 2 * L), (92, 98, 112)); r.paste(a, ((L - a.width) // 2, L - a.height // 2), a); r.paste(Image.fromarray(antes), (L, 0)); r.paste(Image.fromarray(depois), (L, L)); r.save(saida)
    print(nome, 'triangulos', n0, '->', len(m.dados['F']))
    if 'grava' in o: os.makedirs(AQUI + '/refinados', exist_ok=True); sys.exit(0 if m.salva(f'{AQUI}/refinados/{nome}.glb') else 1)
