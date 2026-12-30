"""Luz pintada na textura (Breuivo, 1062): o modelo e posado como na espera, e cada ponto da textura recebe a luz do ceu que consegue ver (oclusao) e a luz principal com sombra projetada.
instala(m) entra antes de rv.grava. O que brilha sozinho (ciano) quase nao escurece. Pecas espelhadas dividem a mesma textura: a luz principal fica no meio, para valer nos dois lados."""
import hashlib, os, tempfile
import numpy as np
from lowpoly import V, uni
def _dirs(n):
    i = np.arange(n) + .5; y = 1 - 2 * i / n; r = np.sqrt(1 - y * y); a = np.pi * (1 + 5 ** .5) * i; return np.stack([r * np.cos(a), y, r * np.sin(a)], 1)
def _mapas(m, clipe, lado, luz, n):
    P, U, J, F = m.malha(); P = P.copy()
    if m.no_eixo: P[:, 2] -= m.dz
    velho = getattr(m, 'dados', None); m.dados = dict(P=P, U=U, J=J, F=F); X = m.pose_pontos(next(a[2] for a in m.anims if a[0] == clipe)[0])
    if velho is not None: m.dados = velho
    h = hashlib.md5(b'v4' + X.round(4).tobytes() + U.round(5).tobytes() + repr((lado, luz, n)).encode()).hexdigest(); arq = os.path.join(tempfile.gettempdir(), f'luz_{h}.npz')
    try: z = np.load(arq); return z['ceu'], z['sol']
    except Exception: pass
    fn = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); _, sol = np.unique(P.round(4), axis=0, return_inverse=True); sol = sol.ravel(); N = np.zeros((sol.max() + 1, 3)); [np.add.at(N, sol[F[:, k]], fn) for k in range(3)]; N = N[sol]; fu = fn / (np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    I, Q, M = [], [], []; uv = U * lado - .5                                   # cada ponto da textura -> lugar e normal na pose
    for f, nf in zip(F, fu):
        t = uv[f]; x0, y0 = np.maximum(0, np.floor(t.min(0) - .6)).astype(int); x1, y1 = np.minimum(lado - 1, np.ceil(t.max(0) + .6)).astype(int); gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); e1, e2 = t[1] - t[0], t[2] - t[0]; d = e1[0] * e2[1] - e1[1] * e2[0]
        if abs(d) < 1e-9: continue
        px, py = gx - t[0, 0], gy - t[0, 1]; b = (px * e2[1] - py * e2[0]) / d; c = (e1[0] * py - e1[1] * px) / d; fol = .6 * (abs(e1).max() + abs(e2).max()) / abs(d); ok = (b > -fol) & (c > -fol) & (b + c < 1 + fol)
        if not ok.any(): continue
        b, c = np.clip(b[ok], 0, 1), np.clip(c[ok], 0, 1); a = np.clip(1 - b - c, 0, 1); w = np.stack([a, b, c], 1); w /= w.sum(1, keepdims=True); I.append(gy[ok] * lado + gx[ok]); Q.append(w @ X[f]); nn = np.where(((N[f] @ nf) > .15)[:, None], N[f], nf); M.append(w @ nn)
    I, Q, M = np.concatenate(I), np.concatenate(Q), np.concatenate(M); M /= np.linalg.norm(M, axis=1, keepdims=True) + 1e-12
    k = 14; ij = [(i / k, j / k) for i in range(k + 1) for j in range(k + 1 - i)]; tri = X[F]; pts = np.concatenate([tri[:, 0] * (1 - i - j) + tri[:, 1] * i + tri[:, 2] * j for i, j in ij]); R = 300; meio = (X.min(0) + X.max(0)) / 2; esc = R / (np.linalg.norm(X.max(0) - X.min(0)) * 1.02)
    def ve(d):                                                                 # quem enxerga na direcao d
        l = uni(np.cross(V(0, 1, .013), d)); o = np.cross(d, l); pr = lambda A: (((A - meio) @ l * esc + R / 2).astype(int).clip(0, R - 1) * R + ((A - meio) @ o * esc + R / 2).astype(int).clip(0, R - 1)); Z = np.full(R * R, -9.); np.maximum.at(Z, pr(pts), pts @ d); A = Q + M * .014; return (A @ d + .010 > Z[pr(A)]).astype(np.float32)
    ceu = np.zeros(len(I)); tot = np.zeros(len(I))
    for d in _dirs(n):
        w = np.maximum(0, M @ d); g = .22 + .78 * max(0, d[1] * .6 + .4); tot += w
        if w.any(): ceu += w * g * ve(d)
    ceu /= tot + 1e-9; L = uni(V(*luz)); som = np.mean([ve(uni(L + V(*q) * .10)) for q in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (.7, .5, .7), (-.7, .5, -.7))], 0); dif = np.clip(M @ L * .85 + .15, 0, 1) * som
    def junta(v):
        S, C = np.bincount(I, v, lado * lado), np.bincount(I, minlength=lado * lado); S = S.reshape(lado, lado); C = C.reshape(lado, lado).astype(float); G = np.where(C > 0, S / np.maximum(C, 1), 0); c = (C > 0).astype(float)
        for _ in range(6):
            sg = sum(np.roll(G * c, s, e) for s in (1, -1) for e in (0, 1)); sc = sum(np.roll(c, s, e) for s in (1, -1) for e in (0, 1)); nv = (c == 0) & (sc > 0); G[nv] = sg[nv] / sc[nv]; c[nv] = 1
        sg, sc = G * c, c.copy()
        for e in (0, 1): sg = sg * 2 + np.roll(sg, 1, e) + np.roll(sg, -1, e); sc = sc * 2 + np.roll(sc, 1, e) + np.roll(sc, -1, e)
        return np.where(c > 0, sg / np.maximum(sc, 1e-6), 0).astype(np.float32)
    r = junta(ceu), junta(dif); np.savez(arq, ceu=r[0], sol=r[1]); return r
def instala(m, clipe='espera', lado=1024, luz=(0, .82, .52), n=56, escuro=(.30, .28, .40), claro=(1.42, 1.40, 1.38), ganho=(1.02, .62, -.20), passos=48, max_cores=60000):
    """escuro/claro multiplicam a cor pintada na sombra funda e na luz cheia; ganho = peso do ceu e da luz principal."""
    from PIL import Image
    pura = m.textura; mem = {}; m.max_cores = max_cores
    def textura():
        T = pura(); W, H = m.atlas
        if not mem: c, s = _mapas(m, clipe, lado, luz, n); l = np.clip((c * ganho[0] + s * ganho[1] + ganho[2]) * 1.10, 0, 1); l = np.asarray(Image.fromarray(l.astype(np.float32)).resize((W, H), Image.BILINEAR)); mem['l'] = np.round(l * passos) / passos
        l = mem['l'][..., None]; f = np.where(l < .5, V(*escuro) + (1 - V(*escuro)) * (l / .5), 1 + (V(*claro) - 1) * ((l - .5) / .5)); C = T.astype(float); aceso = np.clip((np.minimum(C[..., 1] - C[..., 0], C[..., 2] - C[..., 0]) - 50) / 50, 0, 1)[..., None]; f = f * (1 - aceso) + (.93 + .14 * l) * aceso
        m.tex = np.clip(C * f, 0, 255).astype(np.uint8); return m.tex
    m.textura = textura
# ---- pelo pintado: fatores que multiplicam a cor
def ruido(x, y, s=0, volta=None):
    """Ruido suave de 0 a 1; volta = periodo em x, para fechar em tubos."""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); f, g = x - i, y - j; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    def h(a, b):
        if volta: a = a % volta
        q = np.sin(a * 127.1 + b * 311.7 + s * 74.7) * 43758.5453; return q - np.floor(q)
    return (h(i, j) * (1 - f) + h(i + 1, j) * f) * (1 - g) + (h(i, j + 1) * (1 - f) + h(i + 1, j + 1) * f) * g
def fios(u, v, n=14, curto=2.2, s=0, forca=.16): return 1 + forca * 2 * (.6 * ruido(u * n, v * curto, s, n) + .4 * ruido(u * n * 2, v * curto * 1.7, s + 3, n * 2) - .5)
def mecha_f(t, n=10, raiz=.62, ponta=1.16, s=0, forca=.17):
    """Mecha: raiz escura, meio na cor, ponta clara, fios ao comprido e dois sulcos."""
    v = t.v; b = np.interp(v, [0, .18, .45, .80, 1], [raiz, .5 * raiz + .46, 1., ponta * .97, ponta]); su = np.minimum(abs(((t.u + .08 * np.sin(v * 3)) % .5) - .18), .06) / .06; return b * fios(t.u, v, n, 2., s, forca) * (.84 + .16 * np.clip(su + v * .35, 0, 1))
def tufos_f(x, y, larg, alto, s=0, forca=.26, bico=.62):
    """Pelo em camadas: fileiras de pontas viradas para baixo (y cresce para a ponta), cada ponta clara sobre a raiz escura da de baixo."""
    r = np.ones(x.shape)
    k = np.floor(y / alto); melhor = np.full(x.shape, 9.)
    for d in (1, 0):
        l = k + d - 1; xx = x / larg + (l % 2) * .5 + .25 * np.sin(l * 2.1); c = abs(xx - np.floor(xx) - .5) * 2; ini = l * alto; compr = alto * (2 - bico * 1. * c * 1.55); q = (y - ini) / compr; ok = (q >= 0) & (q < 1); r = np.where(ok, 1 - forca + forca * 1.7 * q - .10 * (c > .86), r)
    return r * (1 + .5 * forca * (ruido(x / larg * 4, y / alto * .9, s) - .5) * 2)
def instala_chapada(m, sombras, clipe='espera', corte=.50, lado=1024, luz=(0, .82, .52), n=56, ganho=(1.02, .62, -.20)):
    """Pintura de manga: a mesma luz da pose de espera, cortada em dois tons. sombras = {cor chapada: cor da sombra}; cor fora da lista (ciano, olho, tinta) nao recebe sombra."""
    from PIL import Image, ImageFilter
    pura = m.textura; mem = {}; tab = [(np.array(a, int), np.array(b, np.uint8)) for a, b in sombras.items()]
    def textura():
        T = pura(); W, H = m.atlas
        if not mem:
            c, s = _mapas(m, clipe, lado, luz, n); l = np.clip((c * ganho[0] + s * ganho[1] + ganho[2]) * 1.10, 0, 1); q = Image.fromarray((l * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(2.4)).resize((W, H), Image.BICUBIC); mem['e'] = np.asarray(q) < corte * 255
        T = T.copy(); Ti = T.astype(int)
        for a, b in tab: T[(np.abs(Ti - a).max(-1) <= 2) & mem['e']] = b
        m.tex = T; return T
    m.textura = textura
