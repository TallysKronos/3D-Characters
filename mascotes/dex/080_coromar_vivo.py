"""080 Coromar, refeito do zero pela ficha: filhote de baleia numa pele so do focinho a cauda, elmo de ondas com debrum laranja, sorriso aberto pintado (da arte, sem cavidade), nadadeiras inteiras com punho, vela de canas com ganchos aos pares, corda e concha; olho verde-agua.
Medidas lidas na ficha com regua (1 ponto = .00375). Do 080 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from vivo import *
import serpente as sp
K = .00375; Y = lambda y: (468 - np.asarray(y, float)) * K; Z = lambda x: (1100 - np.asarray(x, float)) * K
AZ, AZE, BR, BRE, MG, MGE, LA, LAE, CD, CDE, RX, RXE, TINTA, BOCA, LING = map(c1, ('23407c', '16294f', 'fef0e0', 'd9bfa8', 'b80d42', '7c0a30', 'fe9a62', 'cf6a3c', 'f7e4b8', 'c9a873', '54244e', '30142e', '0a0c1c', '7c1430', 'e8647a'))
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); lr, cd, mg, rx = duas(LA, LAE), duas(CD, CDE), duas(MG, MGE), duas(RX, RXE)
m = Mascote('Coromar', (1024, 1024), 14000, min_tri=300)
m.osso('corpo', None, (0, .48, .08)); m.osso('cauda1', 'corpo', (0, .450, -.120)); m.osso('cauda2', 'cauda1', (0, .500, -.340)); m.osso('asa', 'corpo', (.235, .455, .125), True); m.osso('ponta', 'asa', (.330, .245, .010), True); m.osso('fita1', 'cauda1', (0, .570, -.300)); m.osso('fita2', 'fita1', (0, .745, -.435))
# ---- corpo: fatias (ponto da ficha, topo, base, meia largura, altura do mais largo)
SC = np.array([(953, 341.9, 342.1, .0, 342), (955, 330, 354, .060, 342), (960, 323, 364, .098, 343), (970, 315, 371, .134, 344), (984, 308, 375, .166, 345), (1002, 303, 380, .198, 346), (1022, 300, 385, .224, 347), (1044, 303, 388, .238, 348), (1066, 311, 389, .236, 349), (1088, 320, 387, .218, 349), (1110, 326, 383, .188, 349), (1132, 329, 376, .148, 349), (1154, 326, 366, .106, 344), (1174, 321, 354, .070, 337), (1194, 322, 346, .048, 334), (1214, 328, 342, .030, 335), (1226, 334, 339, .010, 336)])
NG = 21; at = lambda px: [np.interp(px, SC[:, 0], SC[:, i]) for i in range(1, 5)]
def surf(px, g):
    """Ponto da pele: px = ponto da ficha no perfil, g = graus a partir do alto."""
    a, b, w, c = at(px); r = np.radians(g); co, si = np.cos(r), np.sin(r); return V(w * si ** .85 if 0 < g < 180 else 0, float(Y(c + ((a - c) if co > 0 else (b - c)) * abs(co) ** .95)), float(Z(px)))
def na_altura(px, y): g = np.linspace(0, 180, 361); h = np.array([surf(px, k)[1] for k in g]); return surf(px, g[abs(h - float(Y(y))).argmin()])
G = np.array([[surf(q[0], g) for g in np.linspace(0, 180, NG)] for q in SC]); OV = []
def onda_(a, b, r, s=1): d, g = np.hypot(a, b), np.arctan2(b, a * s) / (2 * np.pi); return (d < r) & (((d / r * 1.3 - g) % 1) < .52)
def pele(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(AZ); px = 1100 - z / K; py = 468 - y / K; base = np.interp(px, SC[:, 0], SC[:, 2])
    lim = np.interp(px, [950, 975, 990, 1010, 1040, 1075, 1110, 1160, 1230], [362, 362, 358, 366, 372, 376, 372, 356, 341]); claro = py > lim; t.cor(MG, (px > 1050) & (py > np.interp(px, [1050, 1075, 1100, 1135, 1165, 1230], [372, 352, 345, 342, 333, 328])) & ~claro); t.cor(BR, claro); t.cor(BRE, claro & (py > base - np.interp(px, [955, 1000, 1080, 1160], [2, 7, 9, 4])))
    elm = (px < 1062) & (py < np.interp(px, [950, 980, 1000, 1020, 1050, 1068], [341, 334, 331, 327, 331, 338])) & (px < 1018 + 46 * np.clip(a / .22, 0, 1) ** 1.2)      # elmo: ondas creme
    t.cor(BR, elm & onda_(a - .100, z - .385, .052)); t.cor(BR, elm & (abs(a - .030 - .35 * np.clip(z - .36, 0, 1)) < .011 * np.clip((z - .33) / .06, 0, 1))); t.cor(BR, elm & onda_(a - .185, z - .250, .034, -1)); t.cor(BR, elm & (abs(a - .150 + .5 * (z - .30)) < .008) & (z > .27) & (z < .36))
    fr = z > .30; s = np.clip(a / .112, 0, 1); cima = float(Y(355.5)) + .010 * s ** 2; baixo = float(Y(371)) + (cima - float(Y(371))) * s ** 2.0; b = fr & (a < .112) & (y < cima) & (y > baixo); t.cor(BOCA, b); t.cor(LING, b & (y < float(Y(362.5)) + .010 * (1 - (a / .075) ** 2))); t.cor(TINTA, fr & (a < .118) & ((abs(y - cima) < .0034) | (abs(y - baixo) < .0034) & (a < .112)))
    if OV:
        d = np.stack([a, y, z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; p = abs(d @ OV[1]) < .06; t.cor(BR, p & poli(u, v, [(-1.15, .75), (-.3, 1.45), (.9, 1.62), (2.35, 1.95), (1.75, 1.10), (1.05, .75), (.2, 1.05)])); t.cor(TINTA, p & poli(u, v, [(-.9, .45), (-.2, 1.12), (.6, 1.12), (1.62, 1.00), (1.04, -.02), (.82, .42), (.1, .95)]))
    return t.img
molde(m, 'corpo', G, pele, 1.); GIRO, A, B = 16, .044, .025; OC, NO = rv.pousa(m, pele, .136, .464, .022); m.pecas.pop(); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
z_ = G[..., 2]; w1, w2 = degrau(-z_, .04, .20), degrau(-z_, .27, .41); couro(m, ['corpo', 'cauda1', 'cauda2'], G, np.stack([1 - w1, w1 - w2, w2], -1), pele, 2.2, (0, .46, .1), (1, 1, .3))
# ---- debruns do elmo
br = [surf(954.6, 76)] + [na_altura(px, y) for px, y in ((957, 338), (964, 334), (975, 336), (988, 335), (1004, 330), (1022, 327), (1040, 328), (1056, 333), (1068, 340))]; br[0][0] = .001; br = suave(br, 2); friso(m, 'corpo', [(-.012, br[0][1], br[0][2] - .010)] + [tuple(p) for p in br], .0150, lr, True, 6)
friso(m, 'corpo', [tuple(surf(1020 + 48 * f ** 1.15, 88 * f)) for f in np.linspace(0, 1, 8)], .0140, lr, True, 6)
# ---- nadadeiras inteiras
n0, n1 = V(.225, .425, .170), V(.402, .008, -.045); ax = uni(n1 - n0); nn = V(.62, .30, .62); nn = uni(nn - ax * (nn @ ax)); fo = uni(np.cross(nn, ax)); fo = fo if fo[0] > 0 else -fo
KN = [(0, .050, .050), (.10, .062, .064), (.24, .070, .080), (.40, .072, .090), (.56, .066, .088), (.72, .054, .074), (.86, .036, .050), (.95, .018, .026), (1, .002, .002)]
def nada_(t):
    c, r, f = np.clip(t.u * 2, 0, 1), t.v, t.u < .5; q = np.where(f, c, np.clip(2 - 2 * t.u, 0, 1)); li = .50 + .05 * np.sin(r * 7); t.cor(AZ); t.cor(BR, q > li); t.cor(BRE, (q > li) & ((abs((q - li) / (1 - li) - .45) < .035) | ~f)); t.cor(LA, abs(q - li) < .040); d = t.p - n0; k = (d @ ax) / np.linalg.norm(n1 - n0); s = d @ fo
    for kc, sc, rr in ((.30, .038, .030), (.64, .034, .024)): t.cor(BR, (q < li - .06) & onda_((k - kc) * .5, s - sc, rr))
    return t.img
GN = [[n0 + (n1 - n0) * k + fo * (a - (a + b) * c) + nn * .016 * np.sin(np.pi * c) * (1 - k) for c in np.linspace(0, 1, 7)] for k, a, b in KN]; al = almofada(GN, .022, tuple(nn)); kk = np.clip((al - n0) @ ax / np.linalg.norm(n1 - n0), 0, 1); wp = degrau(kk, .36, .62); couro(m, ['asa_E', 'ponta_E'], al, np.stack([1 - wp, wp], -1), nada_, 2., tuple((n0 + n1) / 2 - nn * .05))
c0 = n0 + ax * .030; g_ = np.linspace(0, 2 * np.pi, 17); T = [-np.sin(g)[..., None] * fo + np.cos(g)[..., None] * nn for g in g_]; m.tubo('asa', [(*(c0 + fo * np.cos(g) * .094 + nn * np.sin(g) * .046), .021, .017) for g in g_], lr, 7, tuple(ax), True, tampa=False, tang=T, corte=uni(np.cross(T, ax)), dens=.9)
# ---- vela: cana do meio, ganchos e canas de tras aos pares
q3 = lambda *P_: suave([(x, float(Y(y)), float(Z(px))) for px, y, x in P_], 3); cana1 = q3((1019, 304, 0), (1021, 280, 0), (1031, 256, 0), (1050, 239, 0), (1075, 230, 0), (1102, 228, 0)); b2 = surf(1092, 24)
gan = q3((1102, 229, .004), (1126, 233, .040), (1142, 247, .074), (1147, 268, .084)); cana2 = suave([(.006, float(Y(233)), float(Z(1100))), (.036, float(Y(255)), float(Z(1089))), (.056, float(Y(280)), float(Z(1086))), tuple(b2 + V(0, .012, 0))], 3)
cano = lambda o, P_, r, par, pt=cd: m.tubo(o, [(*p, k, k) for p, k in zip(P_, r if np.ndim(r) else [r] * len(P_))], pt, 7, (1, 0, 0), par, livre=not par, tang=uni(np.gradient(np.array(P_), axis=0)), dens=1.)
cano('corpo', cana1, .0200, False); cano('corpo', gan, np.linspace(.020, .013, len(gan)), True); cano('corpo', cana2, .0180, True); elip(m, 'corpo', gan[-1], (.0155,) * 3, cd, n=7)
su = suave([surf(px, g) + V(.006, .008, 0) for px, g in ((1092, 24), (1104, 40), (1122, 48), (1142, 46), (1162, 34), (1178, 12))], 3); cano('cauda1', su, .0150, True)
no2 = V(0, float(Y(302)), float(Z(1090)))
def mem(t): d = np.hypot(t.y - no2[1], t.z - no2[2]) / K; t.cor(AZ); t.cor(BR, d < 60); t.cor(MG, d < 39); return t.img
i1, i2 = np.linspace(0, len(cana1) - 1, 9), np.linspace(len(cana2) - 1, 0, 9); pg = lambda P_, i: np.stack([np.interp(i, np.arange(len(P_)), P_[:, k]) for k in range(3)], 1); a_, b_ = pg(cana1, i1), pg(cana2, i2); chapa(m, 'corpo', [[p + (q - p) * k + V(.010 * np.sin(np.pi * k), 0, 0) for k in np.linspace(0, 1, 5)] for p, q in zip(a_, b_)], .010, mem, (1, 0, 0), True, 1.4)
ga, gb = pg(gan, np.linspace(0, len(gan) - 1, 7)), pg(cana2, np.linspace(0, len(cana2) * .42, 7)); chapa(m, 'corpo', [[p + (q - p) * k * (1 - .96 * f) for k in np.linspace(0, 1, 4)] for p, q, f in zip(ga, gb, np.linspace(0, 1, 7))], .009, lambda t: (t.cor(AZ), t.img)[-1], (1, 0, 0), True, 1.)
cu = suave([tuple(b2 + V(.004, .014, -.010)), (.092, float(Y(288)), float(Z(1105))), (.098, float(Y(282)), float(Z(1118))), (.100, float(Y(290)), float(Z(1130))), (.100, float(Y(304)), float(Z(1128)))], 3); cano('corpo', cu, np.linspace(.015, .010, len(cu)), True); elip(m, 'corpo', cu[-1], (.0125,) * 3, cd, n=7)
ci = suave([tuple(surf(1100, 34)), tuple(surf(1108, 40) + V(0, .008, 0)), (.100, float(Y(311)), float(Z(1112))), (.100, float(Y(301)), float(Z(1115))), (.100, float(Y(299)), float(Z(1122)))], 3); chapa(m, 'corpo', [[p, (p + q) / 2, q] for p, q in zip(cu, ci)], .010, lambda t: (t.cor(MG), t.img)[-1], (1, 0, 0), True, 1.)
sp.no_corda(m, 'corpo', (0, float(Y(227)), float(Z(1102))), .060, (1, .1, 0), mg); sp.no_corda(m, 'corpo', surf(1019, 0) + V(0, .014, 0), .040, (0, 1, .15), mg); sp.no_corda(m, 'cauda1', (0, float(Y(317)), float(Z(1180))), .046, (0, 1, .2), mg)
for s in (1, -1): sp.no_corda(m, 'corpo', (b2 + V(.004, .016, 0)) * V(s, 1, 1), .036, (s, .5, 0), rx)
# ---- corda e concha
def tr(t): t.cor(RX); t.cor(MG, (t.v * 8 + t.u) % 1 < .42); return t.img
f_ = suave([(0, .580, -.300), (0, .664, -.332), (0, .728, -.400), (0, .760, -.480), (0, .786, -.545), (0, .812, -.590)], 3); cano('fita1', f_[:8], .0135, False, tr); cano('fita2', f_[6:], .0135, False, tr); X_ = V(0, .818, -.596); D = uni(V(0, .80, -.60)); LT = uni(np.cross(V(1, 0, 0), D)); sp.argola(m, 'fita2', X_, D, .016, .0125, lr, 10, 6)
AN = np.linspace(-78, 78, 13); RR = [0, .25, .55, .85, 1.]
def concha(t): f = t.c * 6 % 1; t.cor(BR); t.cor(BRE, (f < .10) | (f > .90)); t.cor(BRE, (f > .55) & (t.u > .5)); t.cor(MG, (t.c < .035) | (t.c > .965)); return t.img
chapa(m, 'fita2', [[X_ + D * (.018 + r * (.142 - .012 * (i % 2 == 0)) * np.cos(np.radians(a * (.55 + .45 * r)))) + LT * r * .138 * np.sin(np.radians(a)) + V(.030 * np.sin(np.pi * min(1, r * .85 + .08)) * (.75 + .25 * (i % 2)), 0, 0) for i, a in enumerate(AN)] for r in RR], .030, concha, (1, 0, 0), False, 1.6)
# ---- cauda em leque
def leq(t): f = t.u < .5; q = np.minimum(t.u, 1 - t.u) * 2; o = .56 + .07 * np.sin(t.v * 9); t.cor(AZ); t.cor(MG, q > o); t.cor(BR, abs(q - o) < .085); t.cor(BR, (q < o - .10) & onda_(t.x - .125, t.z + .500, .034)); t.cor(MGE, ~f & (q > o + .085)); return t.img
le = suave([(.012, .512, -.330), (.062, .528, -.375), (.140, .545, -.425), (.225, .560, -.505), (.285, .572, -.610), (.300, .580, -.725)], 2); td = suave([(0, .488, -.455), (.030, .492, -.500), (.085, .508, -.575), (.155, .532, -.640), (.230, .556, -.695), (.299, .579, -.726)], 2); al = almofada([[p + (q - p) * k + V(0, .012 * np.sin(np.pi * k), 0) for k in np.linspace(0, 1, 5)] for p, q in zip(le, td)], .020, (0, 1, 0)); couro(m, ['cauda2'], al, np.ones(al.shape[:2] + (1,)), leq, 1.8, (.1, .4, -.5))
src = open(AQUI + '/080_coromar.py', encoding='utf8').read(); exec(compile(src[src.index('def ondada(Z)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); pinta, KO, OLHO = amendoa(m, 'corpo', OC + NO * .001, NO, A, B, GIRO, '46d2ae', '23407c', '0a0c1c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('coromar', OC, NO, KO, iris=[[136, 246, 212], [70, 210, 174], [24, 140, 118]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 6)
CARAS = rv.caras(dict(abre=1.7, bravo=.5, pupila=.8, boca=0, sorriso=0), bravo=dict(bravo=1.), assustado=dict(pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c_ in CARAS.values(): c_['boca'] = 0      # o sorriso e pintado
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
