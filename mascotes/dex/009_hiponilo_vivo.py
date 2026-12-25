"""009 Hiponilo com rosto vivo: cabeca nova pela arte (cranio em bola, focinho curto) com mandibula, orelhas com osso, textura limpa e 10 caras. O corpo vem de 009_hiponilo.py, com o acabamento de refina.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('009_hiponilo', sem=('olho',))
import rosto_vivo as rv
from lowpoly import V, rampa, Tinta
from voo import *
base = importlib.import_module('009_hiponilo'); m = base.m; m.nome = 'Hiponilo'; ROXO, VERM, CR, TINTA = base.ROXO, base.VERM, base.CR, base.TINTA
m.pecas = [q for q in m.pecas if q['osso'] != 'cabeca' and q['pinta'] is not base.corda]          # a cabeca e as cordas sao todas novas
um = lambda h: rampa(h)                                                  # um tom so: a sombra da cabeca e desenhada, como na arte
_t = refina.Cores('009_hiponilo').par(np.asarray(ROXO)); _h = lambda c: '%02x%02x%02x' % tuple(int(v) for v in c); PELE, ESC, CLARO = um(_h(_t[1])), um(_h(_t[1] * .60 + _t[0] * .40)), um(_h(np.minimum(_t[1] * 1.0 + V(22, 30, 24), 255)))
FUNDO, GOELA, LINGUA, LINGUA2, ROSA, ROSA2 = um('7a2040'), um('3a0c24'), um('f08494'), um('c85a70'), um('f0607c'), um('c03c60')
m.osso('queixo', 'cabeca', (0, .420, .440)); m.osso('orelha', 'cabeca', (.165, .745, .350), par=True)
# --- forma: cranio em bola + bochechas + focinho curto, somados numa pele so
C0 = V(0, .545, .360); R0 = .252; F0 = V(0, .455, .545); LABIO = .372
def raio(z, a):
    """Distancia do eixo (0, .455) ate a pele, na direcao a (0 = para cima), na fatia z."""
    dx, dy = np.sin(a), np.cos(a); r = []
    q = R0 ** 2 - (z - C0[2]) ** 2
    if q > 0: b = dy * (C0[1] - F0[1]); d = b * b - (C0[1] - F0[1]) ** 2 + q; r.append(np.where(d > 0, b + np.sqrt(np.maximum(d, 0)), 0))
    q = 1 - ((z - .465) / .150) ** 2                                      # bochecha
    if q > 0: cx, cy, ra = .118, -.030, .128 * np.sqrt(q); b = dx * cx + dy * cy; d = b * b - cx * cx - cy * cy + ra * ra; r.append(np.where(d > 0, b + np.sqrt(np.maximum(d, 0)), 0))
    q = 1 - abs((z - F0[2]) / (.170 if z > F0[2] else .22)) ** 2.5         # focinho
    if q > 0: k = q ** (1 / 2.3); rx, ry = .212 * k, np.where(dy > 0, .108, .150) * k; r.append((abs(dx / rx) ** 2.3 + abs(dy / ry) ** 2.3) ** (-1 / 2.3))
    return (sum(np.maximum(x, 1e-6) ** 9 for x in r)) ** (1 / 9)
def fatia(z):
    a = np.linspace(0, np.pi, 400); r = raio(z, a); return np.c_[r * np.sin(a), F0[1] + r * np.cos(a)]
def passo(P, n):
    l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, l[-1], n); return np.c_[np.interp(t, l, P[:, 0]), np.interp(t, l, P[:, 1])]
def cima(z, n=11):
    P = fatia(z)
    if z < .458 or P[-1, 1] > LABIO - .003: return [(*q, z) for q in passo(P, n + 3)]       # atras da boca e na ponta do focinho a pele fecha inteira
    LB = LABIO; k = np.argmax((P[:, 1] <= LB) & (np.arange(400) > 100)); P = P[:k + 1]; P[-1, 1] = LB; w = P[-1, 0]; c = .036 * np.clip((.692 - z) / .035, 0, 1); A = passo(P, n)
    return [(*q, z) for q in A] + [(w * .88, LB + c * .6, z), (w * .55, LB + c, z), (0, LB + c * 1.1, z)]
ZS = [.160, .220, .290, .360, .415, .450, .462, .495, .525, .550, .570, .590, .610, .640, .665, .682, .692, .6965, .704, .711]
NARIZ = (0, .445, .7155)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PELE); n = t.n; dentro = (t.u > .79) & (z > .458) & (z < .680)
    t.cor(ESC, (z < .52) & (y < .47 - .5 * np.clip(.40 - z, 0, 1)) & (n[..., 1] < -.02))                                      # sombra sob a bochecha
    t.cor(CLARO, (z > .585) & ((a / .125) ** 2 + ((y - .566) / .030) ** 2 < 1)); t.cor(CLARO, (z < .50) & (y > .735) & (a < .14 - .5 * abs(z - .44)))    # brilho do focinho e do cocuruto
    q = (a - .070) * .80 + (y - .520) * .60; w = -(a - .070) * .60 + (y - .520) * .80; t.cor(TINTA, (z > .62) & ((q / .021) ** 2 + ((w + 6 * q * q) / .0105) ** 2 < 1), luz=0.)              # narinas em virgula
    t.cor(FUNDO, dentro); t.cor(GOELA, dentro & (z < .53)); return t.img
molde(m, 'cabeca', [cima(z) for z in ZS] + [[NARIZ] * 14], cabeca, 1.7); m.pecas[-1]['solido'] = True
OL, NO = rv.pousa(m, cabeca, .114, .638, .045)
# --- mandibula: o mesmo contorno, do labio para baixo
def baixo(z, piso=LABIO - .022):
    P = fatia(z); k = np.argmax((P[:, 1] <= LABIO - .001) & (np.arange(400) > 100)); Q = P[k:] if P[-1, 1] < LABIO - .006 else np.array([(.02, LABIO), (0, LABIO - .006)]); w = Q[0, 0]; piso = max(piso, Q[-1, 1] + .012); e = .985
    return [(0, piso, z), (w * .50, piso, z), (w * .84, piso + .006, z), (w * .92, LABIO, z)] + [(x * e, y, z) for x, y in passo(Q, 7)]
def queixo(t):
    t.cor(PELE); t.cor(ESC, (t.y < .335) | (t.z < .50)); t.cor(FUNDO, (t.u < .297) & (t.z < .672)); t.cor(GOELA, (t.u < .297) & (t.z < .53)); return t.img
ZQ = [.400, .450, .510, .565, .610, .645, .668, .682]
molde(m, 'queixo', [baixo(z) for z in ZQ] + [baixo(.691, LABIO - .003), [(0, LABIO - .003, .6955)] * 11], queixo, 1.3, tampa=True); m.pecas[-1]['solido'] = True
def lingua(t): t.cor(LINGUA); t.cor(LINGUA2, (abs(t.x) < .005) & (t.n[..., 1] > .4) & (t.z < .63)); return t.img
m.tubo('queixo', [(0, .346, .470, .070, .012), (0, .350, .540, .096, .018), (0, .352, .600, .094, .018), (0, .350, .640, .072, .015), (0, .348, .662, .040, .010), (0, .346, .670, 0, 0)], lingua, 8, (0, 1, 0))
CREME, CREME2 = um('fff4dc'), um('ecc898')
def presa(t): t.cor(CREME); t.cor(CREME2, t.y < .372 - .5 * (abs(t.x) - .205)); return t.img
m.tubo('queixo', [(.186, .328, .612, .020, .020), (.202, .352, .616, .043, .040), (.212, .392, .618, .046, .042), (.215, .440, .616, .032, .030), (.210, .484, .612, .014, .014), (.206, .506, .610, 0, 0)], presa, 8, par=True)
# --- orelhas em disco, corda em faixa na testa e joia
def orelha(t):
    a, y = abs(t.x), t.y; f = t.n[..., 2] > .25; t.cor(PELE); t.cor(ESC, t.n[..., 2] < -.3); d = ((a - .206) / .040) ** 2 + ((y - .812) / .046) ** 2; t.cor(ROSA, f & (d < 1)); t.cor(ROSA2, f & (d < 1) & (y > .838 - .6 * (a - .206))); return t.img
m.tubo('orelha', [(.158, .722, .350, .044, .030), (.186, .764, .350, .073, .036), (.204, .812, .350, .080, .034), (.216, .856, .350, .062, .028), (.222, .884, .350, .030, .016), (.224, .892, .350, 0, 0)], orelha, 10, par=True)
CORDA, CORDA2 = um('f4d8a0'), um('c08c50')
def trama(t): t.cor(CORDA); t.cor(CORDA2, (t.v * t.voltas + t.u * 1.0) % 1 < .16); return t.img
def faixa(n):
    def p(t): t.voltas = n; return trama(t)
    return p
A_, B_ = uni(V(0, .190, .165)), uni(V(.250, .045, -.050)); an = np.arccos(A_ @ B_)
lado = [C0 + (np.sin((1 - f) * an) * A_ + np.sin(f * an) * B_) / np.sin(an) * (R0 + .010) for f in (.18, .36, .54, .72, .88, 1.)] + [V(.238, .520, .285), V(.215, .455, .262)]
frente = C0 + A_ * (R0 + .010); corda = refina.tubo0; corda(m, 'cabeca', [(*(q * V(-1, 1, 1)), .023, .023) for q in lado[::-1]] + [(*frente, .023, .023)] + [(*q, .023, .023) for q in lado], faixa(26), 7, (0, 0, 1), livre=True, tampa=False)
gola = np.radians(np.linspace(58, 302, 11)); corda(m, 'tronco', [(.232 * np.sin(a), .500 + .222 * np.cos(a), .325 - .05 * np.cos(a), .021, .021) for a in gola], faixa(20), 7, (0, 0, 1), livre=True, tampa=False)
TG = uni(np.cross(V(1, 0, 0), A_)) * -1; TG = TG if TG[1] > 0 else -TG; G = C0 + A_ * (R0 + .034)
def joia(t):
    t.cor(um('ffd034')); b = np.minimum.reduce(t.borda); t.cor(um('c88410'), b < .005); t.cor(um('18a8d0'), b > .017); t.cor(um('7ce4f4'), (b > .017) & (t.x < 0) & (t.y > G[1])); t.cor(um('0c7ca8'), (b > .017) & (t.x > 0) & (t.y < G[1])); return t.img
m.placa('cabeca', [tuple(G + TG * .070), (.054, *G[1:]), tuple(G - TG * .076), (-.054, *G[1:])], joia, joia, tuple(A_), livre=True, dens=1.6)

MED = rv.medidas('hiponilo', OL, NO, .50, dict(y=LABIO + .007, z=.712, l=.040, fim=.672, k=.27, teto=.47, pintada=0), iris=[[255, 208, 60], [244, 156, 20], [140, 70, 8]], longe=4.4)
CARAS = dict(neutro=dict(rv.NEUTRO, abre=1.95, bravo=.7, sorriso=.15), feliz=dict(abre=0, arco=1, sorriso=1, boca=.45, corado=.6, orelhaD=8, orelhaE=8, inclina=-4, tomba=4), animado=dict(abre=2.1, pupila=1.2, bravo=0, baixo=.12, sorriso=1, boca=1, corado=.4, orelhaD=10, orelhaE=10, inclina=-7),
    bravo=dict(abre=1.7, bravo=1.25, baixo=.15, pupila=.8, sorriso=-.5, boca=.5, orelhaD=-16, orelhaE=-16, inclina=5), triste=dict(abre=1.8, bravo=-.9, olharY=-.5, pupila=1.15, sorriso=-.45, lagrima=1, orelhaD=-18, orelhaE=-18, inclina=8),
    assustado=dict(abre=2.3, bravo=-.5, pupila=.6, sorriso=-.4, boca=.65, orelhaD=-22, orelhaE=-22, inclina=-6), desconfiado=dict(abre=.5, bravo=.45, baixo=.35, olharX=.6, sorriso=-.25, orelhaD=6, orelhaE=-10, tomba=5),
    piscadinha=dict(abre=1.9, bravo=0, pisca=1, arco=1, sorriso=1, boca=.25, corado=.3, orelhaE=10, tomba=-6), dormindo=dict(abre=0, arco=0, bravo=0, sorriso=.25, orelhaD=-12, orelhaE=-12, inclina=12), ferido=dict(abre=.34, bravo=-.3, baixo=.3, sorriso=-.7, boca=.45, orelhaD=-20, orelhaE=-20, inclina=6, tomba=6))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
