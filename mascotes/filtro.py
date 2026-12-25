"""Visualizador com pos-producao em tempo real: python mascotes/filtro.py anubitie  ->  anubitie_filtro.html"""
import base64, importlib, io, json, os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']
import lowpoly
from lowpoly import uni, V

nome = sys.argv[1]; mod = importlib.import_module(nome); m = mod.m
lowpoly.Tinta.chapada = True; chapada = m.textura(); lowpoly.Tinta.chapada = False
pintada, P, U, J, F = m.prepara(); A, B, C = (P[F[:, i]] for i in range(3)); fn = np.cross(B - A, C - A); un = uni(fn); viz = {}
for i, f in enumerate(F):                                          # normais suaves entre faces vizinhas da mesma peca
    for v in f: viz.setdefault((*P[v].round(4), J[v]), []).append(i)
N = np.zeros((len(F), 3, 3))
for i, f in enumerate(F):
    for c, v in enumerate(f): k = np.array(viz[(*P[v].round(4), J[v])]); N[i, c] = fn[k[un[k] @ un[i] > .64]].sum(0)
pele = getattr(m, 'pele', None) is not None; J4 = np.where(m.W4 > 0, m.J4, 0)
if pele:                                                           # normais do volume liso, onde o triangulo e da pele
    k = (np.linalg.norm(N, axis=2) > 0); X = P[F].reshape(-1, 3); d = abs(m.pele.campo(X)); n_ = m.pele.normal(X); g = uni(N).reshape(-1, 3); na = ((m.W4[F].reshape(-1, 3) > 0).sum(1) > 1) | (d < .003); usa = na & ((n_ * g).sum(1) > .45); N = np.where(usa[:, None], n_, g).reshape(-1, 3, 3)
vert = np.c_[P[F].reshape(-1, 3), uni(N).reshape(-1, 3), U[F].reshape(-1, 2), *((J4[F].reshape(-1, 3), m.W4[F].reshape(-1, 3)) if pele else (J[F].reshape(-1),))].astype('<f4')
anims = {}; H = float(P[:, 1].max()); lim = [H * .5, 0., H]; raio = 0.; ca, sa = np.cos(np.radians(18)), np.sin(np.radians(18))   # quadro que cabe todas as poses, de 8 lados
for n, t, poses in m.anims:
    Q = []
    for ps in poses:
        R, T, pos = {}, {}, {o[0]: o[2] for o in m.ossos}
        for o, pai, p in m.ossos:
            r = lowpoly.matriz(ps.get(o, (0, 0, 0)))
            R[o], T[o] = (R[pai] @ r, R[pai] @ (p - pos[pai]) + T[pai]) if pai else (r, p + V(*ps.get('pos', (0, 0, 0))))
            Q.append(np.c_[R[o], T[o] - R[o] @ p])
        G_ = np.array(Q[-len(m.ossos):]); M = np.einsum('nk,nkij->nij', m.W4, G_[J4]) if pele else G_[J.astype(int)]; X = np.einsum('nij,nj->ni', M[:, :, :3], P) + M[:, :, 3]; raio = max(raio, float(np.linalg.norm(X - V(0, .35 * H, 0), axis=1).max()))
        for g in np.arange(8) * np.pi / 4: c_, s_ = np.cos(g), np.sin(g); a_ = X[:, 0] * c_ + X[:, 2] * s_; b_ = X[:, 0] * sa * s_ + X[:, 1] * ca - X[:, 2] * sa * c_; lim = [max(lim[0], float(abs(a_).max())), min(lim[1], float(b_.min())), max(lim[2], float(b_.max()))]
    anims[n] = dict(dur=float(t[-1]), n=len(poses), repete=n in ('espera', 'andar', 'vitoria'), m=base64.b64encode(np.array(Q, '<f4').tobytes()).decode())
# paletas: cores chapadas nos tres tons, pesadas pela area pintada
c, q = np.unique(chapada[chapada.any(2)], axis=0, return_counts=True); tons = np.r_[c * V(.66, .57, .74), c, c * .68 + V(255, 246, 222) * .32].clip(0, 255).astype(np.uint8); peso = np.r_[q * .5, q, q * .12]
am = np.repeat(tons, np.maximum(1, np.sqrt(peso)).astype(int), 0); pal = {}
for k in (16, 24, 32, 48): x = Image.fromarray(am[None]).quantize(k, Image.Quantize.MAXCOVERAGE, kmeans=8).getpalette()[:k * 3]; pal[k] = np.unique(np.array(x).reshape(-1, 3), axis=0).tolist()
# alfa menor = detalhe raro (olho, brilho, nariz): ganha peso quando a imagem encolhe
cr, iv, qt = np.unique(chapada.reshape(-1, 3), axis=0, return_inverse=True, return_counts=True); raro = (qt < .004 * chapada.any(2).sum())[iv.ravel()].reshape(chapada.shape[:2])
chapada = np.dstack([chapada, np.where(raro, 200, 255)]).astype(np.uint8)
def png(T): o = io.BytesIO(); Image.fromarray(T).save(o, 'PNG', optimize=True); return 'data:image/png;base64,' + base64.b64encode(o.getvalue()).decode()
D = dict(nome=m.nome, vert=base64.b64encode(vert.tobytes()).decode(), ossos=len(m.ossos), altura=H, lim=lim, raio=raio, pintada=png(pintada), chapada=png(chapada), anims=anims, pal=pal, **(dict(pele=1) if pele else {}))
if getattr(m, 'espelho', None): import espelho; D['espelho'] = espelho.dados(m)
h = open(os.path.join(AQUI, 'filtro.html'), encoding='utf-8').read(); s = os.path.splitext(mod.__file__)[0] + '_filtro.html'
open(s, 'w', encoding='utf-8', newline='\n').write(h.replace('/*DADOS*/null', json.dumps(D)).replace('NOME', m.nome)); print(os.path.basename(s), os.path.getsize(s) // 1024, 'KB', len(vert) // 3, 'triangulos', {k: len(v) for k, v in pal.items()})
