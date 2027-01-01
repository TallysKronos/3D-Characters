"""1088 Mimifita, crianca: dragaozinho de quatro patas com duas fitas no peito, que cumprimenta com uma e abraca com as duas. Afetuoso. Nome da ficha e numero provisorio.
O volume mora em mimifita_corpo.py; cores em fitas_vivo.py; movimento em abraco.py (trote de lagarto, fitas com onda e ponta por IK)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fitas_vivo import *
from goma_vivo import olho_b
import mimifita_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Mimifita', (1024, 1024), 22000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 284, -22), 0), ('peito', 'quadril', (0, 268, 14), 0), ('bacia', 'quadril', (0, 288, -56), 0), ('cabeca', 'peito', (0, 218, 58), 0), ('queixo', 'cabeca', (0, 176, 62), 0), ('orelha_E', 'cabeca', (52, 116, 30), 0), ('orelha_D', 'cabeca', (-50, 116, 32), 0), ('braco', 'peito', (35, 256, 28), 1), ('antebraco', 'braco', (41, 314, 24), 1), ('mao', 'antebraco', (42, 364, 30), 1), ('coxa', 'bacia', (35, 288, -72), 1), ('canela', 'coxa', (42, 328, -90), 1), ('pe', 'canela', (43, 364, -86), 1), ('rabo', 'bacia', (0, 296, -94), 0), ('rabo2', 'rabo', (18, 296, -138), 0), ('rabo3', 'rabo2', (32, 246, -145), 0), ('seta', 'rabo3', (42, 214, -148), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
LUG = [0, .15, .31, .47, .63, .80]; F1, V1 = ossos_fita(m, A, 'fitae', 'fi_E', LUG, 'peito', False, 1); F2, V2 = ossos_fita(m, A, 'fitad', 'fi_D', LUG, 'peito', False, -1)
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); cab = Y < 221 - 8 * np.clip((40 - z) / 40, 0, 1); s = t.n @ SD > .46; t.cor(TA); t.cor(TAE, s | cab & (t.n[..., 1] < -.45))
    c = cab & (z > 24) & (b < np.interp(Y, (170, 176, 190, 206, 222), (0, 64, 62, 50, 40))) & (Y > 172 + .05 * np.maximum(0, b - 42) ** 2 * .6); duo(t, c, CB2, Y > 210 - .004 * b * b)
    d = cab & (z > 20) & (b < 32 * np.clip((130 - Y) / 44, 0, 1)); d |= cab & (z <= 20) & (b < 32 * np.clip((132 - Y) / 44, 0, 1)); duo(t, d, VB2, z < -10); t.cor(TT, cab & (z > 140) & (np.hypot(b - 8, (Y - 142) * 1.1) < 1.5))
    co = ~cab; x = co & (z > 10) & (b < np.interp(Y, (214, 236, 270, 300, 332), (13, 22, 29, 28, 20))); x |= co & (Y > 312) & (b < 26); duo(t, x, CB2, (Y < 238) | (Y > 306)); w = np.minimum((z + 80) / 46, (2 - z) / 30); r = co & (Y < 300) & (b < 38 * np.clip(w, 0, 1)) & (t.n[..., 1] > .0); duo(t, r, VB2, s)
    boca_p(t, b, Y, z > 78, mc.BO, 2.6, None, (3., .8)); return t.img
def pata_t(z0):
    def f(t): a, Y, z = P_(A, t); x = abs(a) - 42; b = t.n @ SD > .44; duo(t, t.v > -1, TA2, b | (Y > 378)); t.cor(TT, (z > z0 + 8) & (Y > 362) & (Y < 381) & (np.minimum(abs(x - 10), abs(x + 10)) < 1.2)); return t.img
    return f
def orelha_c(t): b = t.n @ SD > .55; duo(t, t.v > -1, CB2, b); q = np.sin(2 * np.pi * t.u) * A.ladoo; duo(t, t.v < .46 + .20 * q, (CZ, CZE), b); return t.img
A.ladoo = 1
RZ = ((TA, TAE), .20, .16)
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'patab': (('braco', 'antebraco', 'mao'), (.40, .72), pata_t(30), 1.3), 'patat': (('coxa', 'canela', 'pe'), (.40, .70), pata_t(-85), 1.3), 'orelhat': u1('orelha_D', tom(TA2, .40), 1.3), 'orelhac': u1('orelha_E', orelha_c, 1.3), 'rabo': (('rabo', 'rabo2', 'rabo3'), (.36, .70), tom(TA2), 1.), 'seta': u1('seta', seta_f(CB2, VB2, TA2), 1.4), 'fitae': u1('fi_E0', pano_(A, 'fitae', CB2, VB2, .88, .20, 1, RZ), 1.2), 'fitad': u1('fi_D0', pano_(A, 'fitad', CB2, VB2, .88, .16, 1, ((TA, TAE), .30, .06)), 1.2)}
PL = A.monta(m, mc.TRI, lambda *q: 'peito', dict(corpo=(corpo_t, 1.9)), FO); s_ = suave_; lb_ = labio(174, 212, 36, 70, 14.); veste(m, A, {**V1, **V2})
def pele(a, Y, z): c = s_((230 - Y) / 18); q = lb_(a, Y, z); r = (1 - c); f = s_((z + 6) / 40); g = s_((-30 - z) / 40); return [r * (1 - f) * (1 - g), r * g, c * (1 - q), c * q]
pesap(m, A, PL, 'corpo', ('peito', 'quadril', 'bacia', 'cabeca', 'queixo'), pele)
M = Fiteiro(m, fitas={**F1, **F2}, piso=.065, est=.0, molas={'rabo3': (2.6, .26, 14), 'seta': (2.4, .24, 16), 'fi_E4': (2.4, .28, 12), 'fi_E5': (2.0, .24, 18), 'fi_D4': (2.4, .28, 12), 'fi_D5': (2.0, .24, 18)}, leve=('fi_', 'rabo', 'seta')); no = M.no; L = M.L
RA = lambda x=0, y=0: {'rabo': (.6 * x, .6 * y, 0), 'rabo2': (x, y, 0), 'rabo3': (1.2 * x, 1.2 * y, 0), 'seta': (.6 * x, y, 0)}
OR = lambda e=0, d=None: {'orelha_E': (-e, 0, -.25 * e), 'orelha_D': (-(e if d is None else d), 0, .25 * (e if d is None else d))}      # positivo deita para tras
def FI(e=(0, 0, 0), d=(0, 0, 0)): return {**M.puxa('fi_E', *e), **M.puxa('fi_D', *d)}
def ON(t, a=5., k=.7, v=1): return {**M.ondula('fi_E', t, a, k, v), **M.ondula('fi_D', t, a, k, v, .15)}
BZ = M.soma(FI((0, .05, 0), (0, 0, 0)))
def olhada(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.16, .07) - f(.44, .08); v = f(.56, .07) - f(.84, .08); return M.soma(CB(2 * u, 16 * u - 14 * v, 5 * u - 6 * v), OR(-6 * u, -6 * v))
esp = lambda t: M.soma({**no, **PO(.010 * L * S(t, 1, .1), -.03 * L + .014 * L * S(t, 2), 0)}, BZ, {'peito': (-1.2 * S(t, 2, -.05), 0, .8 * S(t, 1, .1))}, CB(-1.6 * S(t, 2, -.14)), OR(2 * S(t, 2, -.2)), RA(3 * S(t, 2, .1), 12 * S(t, 2, .2)), ON(t, 5., .7, 1), BC(1.2 * S(t, 2, -.1)), olhada(t)); Z = esp(0)
def andar(t): return M.soma({**no, **M.trote(t, .80, .20, .56, 4, 18, 16)}, M.dobra(t, 8.), PO(.012 * L * np.cos(2 * np.pi * (t - .28)), -.055 * L + .030 * L * S(t, 2, .10), 0), Q(1.4 * S(t, 2, -.08), 0, 1.4 * np.cos(2 * np.pi * (t - .28))), BZ, CB(-2 + 1.8 * S(t, 2, -.05), -7 * np.cos(2 * np.pi * (t - .02)), 0), OR(6 + 5 * S(t, 2, -.1)), RA(4 * S(t, 2, -.05), 13 * S(t, 1, .02)), ON(t, 8., .9, 1), FI((0, .10, -.14), (0, -.02, -.12)), BC(1.5 * S(t, 2)))
arma = M.soma({**no, **PO(0, -.14 * L, -.20 * L)}, Q(-5), {'peito': (-5, 0, 0)}, CB(-8), OR(18), RA(-10), FI((.10, .42, -.62), (-.10, .10, -.55)), M.curva('fi_E', 8), BC(-8))
vai = M.soma({**no, **PO(0, -.08 * L, .32 * L)}, Q(5), {'peito': (6, 0, 0)}, CB(4), OR(-10), RA(12), FI((-.36, .30, .30), (.26, -.16, .34)), PE('bE', .04, 0, .42), PE('bD', .04, 0, .36), BC(6))
ataque = cena((0, Z), (.30, arma), (.40, M.soma(arma, PO(0, -.03 * L, -.03 * L), PE('bE', 0, .14, .12))), (.52, vai, 'bate'), (.62, M.soma(vai, PO(0, -.02 * L, .02 * L), CB(4), FI((-.06, -.14, -.06), (.06, -.10, -.05)))), (.78, M.soma({**no, **PO(0, -.06 * L, .12 * L)}, CB(-3), FI((0, .10, 0)), PE('bE', .03, .14, .22), PE('bD', .03, 0, .26))), (.89, M.soma({**no, **PO(0, -.04 * L, .03 * L)}, PE('bD', .03, .12, .10))), (1, Z))
bate = M.soma({**no, **PO(-.03 * L, -.06 * L, -.16 * L)}, Q(-6, 4, 6), {'peito': (-6, 4, 0)}, CB(-14, 10, 9), OR(24, 18), RA(-16, 12), FI((.06, .34, -.20), (-.06, .06, -.22)), PE('bE', .05, .24, -.04, -8), BC(6))
dano = cena((0, Z), (.16, bate, 'bate'), (.38, M.soma({**no, **PO(.04 * L, -.13 * L, -.12 * L)}, Q(4, -3, -5), CB(12, -8, -6), OR(-10, -14), RA(12, -8), FI((-.04, -.10, .05), (.05, -.16, .02)), PE('bE', .12, 0, -.20), PE('D', .10, 0, -.10), BC(-12))), (.62, M.soma({**no, **PO(0, -.05 * L, -.04 * L)}, CB(-3, 3, 0), PE('bE', .05, .12, -.10), PE('D', .05, 0, -.05))), (.82, M.soma({**no, **PO(0, -.03 * L, 0)}, BZ, PE('D', .03, .10, -.02))), (1, Z))
def vitoria(t): h = abs(S(t, 1)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .20 * L * h, **PO(0, -.12 * L * g, 0), **P4(.03 * h, 0, 0, 18 * h)}, Q(-6 * h, 0, 5 * e), CB(-7 * h + 6 * g, 0, 7 * e), OR(-8 * h + 12 * g), RA(-10 * h, 16 * e), BZ, FI((.05 * h, .42 * h - .05 * g, .02), (-.05 * h, .12 * h - .16 * g, 0)), ON(t, 7., .8, 2), BC(3 * h))
fim = M.soma({**no, **PO(0, -.55 * L, -.04 * L)}, Q(2, 0, 4), CB(20, 12, 12), {'@E': (.38, 0, -.24, 0, 1), '@D': (.38, 0, -.24, 0, 1), '@bE': (.40, 0, .40, 0, 1), '@bD': (.40, 0, .40, 0, 1)}, OR(34, 28), RA(20, 8), FI((.10, -.40, .06), (-.10, -.62, .05)), BC(-18))
queda = cena((0, Z), (.12, bate, 'bate'), (.30, M.soma({**no, **PO(.03 * L, -.12 * L, -.10 * L)}, Q(4, 0, -6), CB(10, 0, -7), OR(12), PE('bE', .14, 0, -.10), PE('D', .14, 0, -.05), FI((0, .06, 0), (0, -.10, 0)))), (.46, M.soma(fim, PO(0, .22 * L, 0), CB(-14), FI((0, .26, 0), (0, .12, 0)))), (.60, M.soma(fim, PO(0, -.03 * L, 0), CB(7)), 'cai'), (.70, M.soma(fim, PO(0, .05 * L, 0), CB(-7), OR(-12)), 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.2, andar=.80, ataque=1.15, dano=1., vitoria=1.2, queda=2.), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: estende uma fita como cumprimento e a segunda completa o abraco no ar. reacao (aceno): retribui com a ponta da fita mais proxima
cu = M.soma({**PO(0, -.03 * L, .08 * L)}, {'peito': (-4, 8, 0)}, CB(-5, 8, 5), OR(-8), FI((-.02, .74, .34), (0, -.04, -.04)), RA(-6, 10)); ab = M.soma({**PO(0, -.05 * L, -.04 * L)}, {'peito': (-3, 0, 0)}, CB(8, 0, 4), OR(8), FI((-.08, .62, .10), (.10, -.06, .10)), M.une('fi', 1., 0, -.30, .12), RA(-4, 0))
def rabo_f(t): k = float(s_((t - .20) / .10) * s_((.90 - t) / .10)); return RA(0, 14 * k * np.sin(2 * np.pi * 7 * t))
M.gesto('natural', 84, (9, M.soma({**PO(0, -.07 * L, -.06 * L)}, CB(4), OR(8), FI((.02, .10, -.20), (0, 0, -.05)))), (17, M.soma({**PO(0, -.07 * L, -.08 * L)}, CB(5), OR(10), FI((.02, .16, -.26), (0, 0, -.06)))), (28, cu), (34, M.soma(cu, CB(-2, 0, 2))), (47, ab), (53, M.soma(ab, CB(3, 0, 2))), (66, M.soma({**PO(0, -.02 * L, 0)}, CB(-3), FI((.06, .42, .05), (-.08, .16, .05)))), (76, M.soma(CB(1), FI((0, .10, 0), (0, .02, 0)))), mais=rabo_f)
ac = M.soma({**PO(-.03 * L, -.02 * L, 0)}, {'peito': (-3, -8, 0)}, CB(-4, -12, -8), OR(-9), FI((0, .10, 0), (-.06, .20, .02)))
def acena(t): k = float(s_((t - .22) / .08) * s_((.74 - t) / .10)); w = np.sin(2 * np.pi * 4 * (t - .22)); return M.soma(M.curva('fi_D', 1.5 * k * w, 13 * k * w), RA(0, 16 * k * np.sin(2 * np.pi * 5 * t)))
M.gesto('reacao', 42, (4, M.soma(CB(-4, -8, 0), OR(-10)), 'bate'), (11, ac), (19, M.soma(ac, CB(0, 0, -3))), (30, ac), (37, M.soma(CB(1, -3, -1), FI((0, .02, 0), (-.01, .05, 0)))), mais=acena)
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'mimifita', 49, 146, 23, 26, 0, parte='corpo', iris=AMF, volta='4eddc3', z1=240)
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, caras_p4(0., 1.25, 1., .9), folga=2); print('fitas: juntam a %s cm; ponta fora do alcance %.1f cm' % ({k: round(100 * v, 2) for k, v in M.junto.items()}, 100 * M.sobra)); sys.exit(r)
