"""1001 Trocim, bebe: caranguejinho vermelho escondido debaixo de uma moeda enorme de borda serrilhada. Avarento. Boca fechada, so o traco. Numero provisorio.
O volume mora em trocim_corpo.py; cores, olho e gestos da familia em cofre_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cofre_vivo import *
import trocim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Trocim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 400, -40), 0), ('cabeca', 'quadril', (0, 372, 30), 0), ('moeda', 'quadril', (0, 232, -90), 0), ('coxaf', 'quadril', (146, 372, 30), 1), ('pef', 'coxaf', (147, 392, 118), 1), ('coxat', 'quadril', (150, 376, -96), 1), ('pet', 'coxat', (165, 432, -128), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
N3 = mc.NM * [1, -1, 1]; C3 = A.p(*mc.CM); XX = uni(np.cross(V(0, 1, 0), N3)); XX = uni(V(1, 0, 0) - N3 * N3[0]); YY = np.cross(N3, XX)
def moeda_(t):
    q = (np.stack([t.x, t.y, t.z], -1) - C3) / K; h, x, y = q @ N3, q @ XX, q @ YY; r = np.hypot(x, y); g = np.degrees(np.arctan2(y, x)); topo = h > -7; topo &= r < 263; fundo = h < -50
    t.cor(c1('ffb52c')); t.cor(DOE, (h < -30) | (t.n[..., 1] < -.55)); t.cor(DOR, (abs((g / 8.) % 1 - .5) < .075) & (h > -46) & (h < -8)); t.cor(DOL, topo & (r > 240)); t.cor(DO, topo & (r <= 240)); w = x * .36 + y * .93
    for a, b in ((-96, 26), (-46, 9), (88, 12)): t.cor(DOL, topo & (abs(w - a) < b * np.clip(1.15 - abs(x + 10) / 190, 0, 1)) & (r < 226))
    t.cor(DOR, topo & (abs(r - 212) < 3.) & (abs(((g - 30) % 180) - 90) < 62)); e = np.hypot(np.maximum(abs(x) - 82, 0), y); t.cor(DOR, topo & (e < 15) & (abs(x) < 98)); t.cor(PT, topo & (e < 10) & (y < 7)); t.cor(c1('5a2c14'), fundo); return t.img
def concha_(t): a, Y, z = P_(A, t); t.cor(VR); t.cor(VRE, (Y > 356 - 22 * np.clip(-z / 160, 0, 1)) | (t.n[..., 1] < -.2)); t.cor(VRL, np.hypot((abs(a) - 128) / 14, (Y - 262) / 26) < 1) if 0 else None; t.cor(c1('b52a48'), (z < 0) & (np.hypot(a / 104, (Y - 386) / 48) < 1)); return t.img
def cara_(t): a, Y, z = P_(A, t); t.cor(VR); t.cor(VRE, Y > 404); return t.img
FO = dict(moeda=u1('moeda', moeda_, 1.5), concha=u1('quadril', concha_, 1.), cara=u1('cabeca', boca_(A, cara_, [(0, 382), (14, 383), (30, 389), (48, 386), (62, 376)]), 1.9), braco=u1('coxaf', liso(VR, VRE, -.25, VRL, .95), .9), garra=u1('pef', lambda t: (t.cor(CM), t.cor(CME, (t.n[..., 1] < -.25) | (abs(t.n[..., 0]) > .82) & (t.n[..., 0] * t.x < 0)), t.img)[-1], 1.), pe=(('coxat', 'pet'), (.45,), verm_, .9))
A.monta(m, mc.TRI, None, {}, FO)
M = Caranguejo(m, ['f_E', 'f_D', 't_E', 't_D'], {'f_E': 0, 't_D': .1, 'f_D': .5, 't_E': .6}, .040, lambda t, f: {'moeda': (1.2 * f * S(t, 1, -.1), 0, 1.0 * f * S(t, 1, .15))})
MO = lambda x, y=0, z=0, s=(0, 0, 0): {'moeda': (x, y, z), '@~moeda': (*s, 0, 1)}; F_ = lambda q: {'@f_E': (*q, 1), '@f_D': (-q[0], *q[1:], 1)}
def golpe(Z):                                                              # ergue a moeda como tampa e carimba a borda no chao
    arma = {**M.no, 'pos': (0, .008, -.05), 'quadril': (-12, 0, 0), **MO(-26, 0, 0, (0, .02, 0))}; bate = {**M.no, **F_((0, 0, .05, 0)), 'pos': (0, -.018, .07), 'quadril': (7, 0, 0), **MO(11, 0, 0, (0, -.004, .02))}
    return cena((0, Z), (.28, arma), (.40, {**arma, **MO(-30, 0, 0, (0, .024, 0))}), (.53, bate, 'bate'), (.66, {**bate, **MO(6, 0, 0, (0, .004, .02))}), (.84, {**M.no, 'pos': (0, -.01, .01), **MO(-4)}), (1, Z))
M.clipes(dict(espera=2.4, andar=.7, ataque=1.1, dano=.85, vitoria=1.2, queda=1.7), golpe, .5, vit=lambda t, h, g: MO(-14 * h + 3 * g, 0, 3 * S(t)), fim={**MO(1, 0, 4, (0, .012, .004)), **F_((.034, 0, -.012, 0))}, dor=MO(-14, 0, 6))
# natural: levanta a moeda so o suficiente para olhar em volta e a puxa rente ao chao. reacao (mao proxima): prende a borda com as pincas e vira a face lisa para fora
olha = lambda y: {'pos': (0, .010, .008), 'quadril': (-3, y * .25, 0), 'cabeca': (-5, y, 0), **MO(-17, 0, 3, (0, .012, 0))}
M.gesto('natural', 72, (8, {'pos': (0, -.010, 0), **MO(3)}), (14, {'pos': (0, -.014, 0), 'cabeca': (4, 0, 0), **MO(5)}), (24, olha(0)), (32, olha(17)), (40, olha(-15)), (46, olha(-17)), (55, {'pos': (0, -.022, 0), 'cabeca': (5, 0, 0), **MO(9, 0, 2, (0, -.012, .006))}, 'bate'), (63, {'pos': (0, -.018, 0), **MO(7, 0, 0, (0, -.010, .004))}))
M.gesto('reacao', 36, (4, {'cabeca': (-3, 9, 0), **MO(-4)}), (10, {**F_((.075, .060, .02, 6)), 'pos': (0, -.006, 0), **MO(5, 0, 0, (0, .02, .05))}), (16, {**F_((.105, .070, .035, 8)), 'pos': (0, -.016, -.012), 'quadril': (4, 0, 0), **MO(27, 0, 2, (0, .024, .105))}), (22, {**F_((.105, .066, .035, 8)), 'pos': (0, -.016, -.012), 'quadril': (4, 0, 0), **MO(26, 0, 2, (0, .024, .105))}), (29, {**F_((.05, .030, .012, 4)), **MO(5, 0, 0, (0, .02, .04))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_a(m, A, 'trocim', 50, 343, 29, 19, 26, False, longe=4.6, aperta=(.9, .66))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_a(.45, 1.25, .55), folga=2))
