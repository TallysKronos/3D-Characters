"""100 Gambalhote bebe com rosto vivo: pipa em coracao de olho todo ambar, sem branco, como na arte; boquinha que abre e 10 caras. O corpo vem de 100_gambalhote_bebe.py com outra pintura; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('100_gambalhote_bebe', sem=('olho',))
from lowpoly import Mascote, V, rampa, uni
rv.avesso(Mascote)
from voo import poli
c1 = lambda h: rampa(h); CR, CRE, GR, GRE, CZ, TEAL, TEALE, TINTA, BOCA, LING = map(c1, ('fef4e4', 'ead2b4', '3c3034', '2e2428', '56504f', '0f949a', '0b7076', '140c12', '8c2c38', 'f08c88'))
riso = lambda a: .4345 + .017 * (a / .040) ** 2                             # sorriso
lente = lambda u: np.clip(1 - abs(u) ** 1.75, 0, 1)                         # amendoa: arco que fecha em ponta nos dois cantos
def pinta(t):
    a, y, f = abs(t.x), t.y, t.n[..., 2] > .05; o = t.eh('orelha', 'miolo'); f = f & ~o; t.cor(CR); t.cor(GR, ~o & ~f); t.cor(TEAL, o); t.cor(TEALE, o & (t.n[..., 2] < 0)); miolo = o & (np.hypot(a - .300, y - .760) < .166) & (t.n[..., 2] > -.3); t.cor(GR, miolo); t.cor(GRE, miolo & (np.hypot(a - .335, y - .725) > .150) & (a < .30))
    lado = np.interp(y, [.225, .33, .43, .53, .62, .70, .80, .95], [.010, .075, .165, .222, .232, .205, .128, .0]); t.cor(CZ, f & (a > lado)); t.cor(CRE, f & (a <= lado) & (y < .300 + .5 * a))
    t.cor(TINTA, f & (abs(a - lado) < .0030) & (y < .52)); t.cor(TINTA, f & (a > .070) & (a < .175) & (abs(y - (.690 + .026 * np.sin((a - .070) / .105 * np.pi))) < .0070 * np.sin(np.clip((a - .070) / .105, .12, 1) * np.pi)))
    t.cor(TINTA, f & poli(a, y, [(.186, .606), (.215, .637), (.178, .634)])); t.cor(TINTA, f & poli(a, y, [(.078, .586), (.050, .577), (.080, .600)]))      # cantos do olho em ponta
    g_ = np.radians(9); U, W = ((a - .134) * np.cos(g_) + (y - .604) * np.sin(g_)) / .070, ((y - .604) * np.cos(g_) - (a - .134) * np.sin(g_)) / .039; q_ = W - lente(U); t.cor(TINTA, f & (abs(U) < 1) & (W > 0) & (q_ > -.15) & (q_ < .05 + .20 * lente(U)))      # cilio grosso de cima
    M = f & (a < .034) & (y < riso(a)) & ((a / .034) ** 2 + ((y - .436) / .036) ** 2 < 1); t.cor(BOCA, M); t.cor(LING, M & (y < .418)); t.cor(TINTA, f & (a < .040) & (abs(y - riso(a)) < .0040)); return t.img
src = open(AQUI + '/100_gambalhote_bebe.py', encoding='utf8').read(); assert src.count("p.faz(cara,") == 1
base = types.ModuleType('bebe_corpo'); base.__file__ = AQUI + '/100_gambalhote_bebe.py'; base.CARA = pinta; exec(compile(src.replace("p.faz(cara,", "p.faz(CARA,"), base.__file__, 'exec'), base.__dict__); m = base.m; p = base.p; m.max_tri = 6000; m.atlas = (1024, 1024); rv.margem(m)
def toca(x, y, d=0.):
    q = V(abs(x), y, .30)
    for _ in range(40): q[2] -= float(p.campo(q[None])[0]) * .8
    n = p.normal(q[None])[0]; q = q + n * d; return V(q[0] if x >= 0 else -q[0], q[1], q[2])
# olho: folha oval um tico abaulada do tamanho da iris do jogo; o ambar enche tudo e a palpebra desce por cima
A_, B_, GIRO, C0 = .070, .039, np.radians(9), toca(.134, .604)
q = np.array([toca(.134 + dx, .604 + dy) for dx in (-.055, 0, .055) for dy in (-.018, 0, .018)]); NO = np.linalg.svd(q - q.mean(0))[2][2]; NO = NO if NO[2] > 0 else -NO; OC = q.mean(0); OC = OC + NO * (max((q - OC) @ NO) + .001)
LA = uni(V(NO[2], 0, -NO[0])); AL = np.cross(NO, LA); AL = AL if AL[1] > 0 else -AL; LA, AL = LA * np.cos(GIRO) + AL * np.sin(GIRO), AL * np.cos(GIRO) - LA * np.sin(GIRO)
def olho(t):
    d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A_, d @ AL / B_; r = np.maximum(abs(v) / np.maximum(lente(u), 1e-3), abs(u)); t.cor(CR)
    if not rv.LIMPA: t.cor(TINTA); t.cor(c1('d8862a'), r < .88); t.cor(TINTA, np.hypot(u / .2, v / .6) < 1)
    return t.img
g = np.linspace(0, 2 * np.pi, 25); g[-1] = 0; P = [[OC + (LA * np.cos(x) * A_ + AL * np.sign(np.sin(x)) * lente(np.cos(x)) * B_) * r + NO * h for x in g] for r, h in ((1., -.022), (1., .001), (.85, .0035), (.45, .006), (0, .007))]
m.pecas.append(dict(osso='cabeca', P=np.array(P), n=24, pinta=olho, par=True, dens=3., tampa=False, livre=False, solido=True))
KO = B_ / .092; s_ = .070 * KO / A_; MED = rv.medidas('gambalhoteBebe', OC, NO, KO, iris=[[244, 172, 72], [214, 130, 40], [176, 96, 24]], longe=4.4)
MED['olho'][0] = [round(float(x), 5) for x in OC + LA * .026 * KO / s_ + AL * .002 * KO]; MED['olho'][2] = [round(float(x), 5) for x in LA * s_]; MED['olho'][3] = [round(float(x), 5) for x in AL]
# boquinha: folhas rentes a pele no osso do queixo, que descem e destapam a boca pintada
m.osso('queixo', 'cabeca', (0, .440, .060)); X = np.linspace(0, .040, 7)
def queixo(t): t.cor(CR); t.cor(TINTA, t.y > riso(abs(t.x)) - .0042); return t.img
rv.casca(m, 'queixo', [[tuple(toca(x * (1 - .2 * k * k), float(riso(x)) * (1 - k) + .385 * k, .0030)) for x in X] for k in (0, .15, .4, .7, 1)], queixo, 3.)
CARAS = rv.caras(dict(abre=2.6, bravo=0, pupila=.62), feliz=dict(boca=.4), animado=dict(abre=3.2, boca=.8, pupila=.8), bravo=dict(abre=2.4, bravo=.5, boca=.4, pupila=.5), triste=dict(abre=2.2, olharY=0), assustado=dict(abre=3.2, pupila=.4), desconfiado=dict(abre=.62, olharX=0, bravo=.2, baixo=.2), piscadinha=dict(abre=2.6), dormindo=dict(arco=.35))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', olho, MED, CARAS, folga=2) else 1)
