"""1083 Breuzim, bebe: rostinho de capuz de arlequim, deitado de bruços, que espreita por cima das maos e acena com uma ponta. Carente. Nome da ficha e numero provisorio.
O volume mora em breuzim_corpo.py; cores em arlequim_vivo.py; movimento em sombra.py (engatinha em pares cruzados, com as patas presas ao chao)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from arlequim_vivo import *
import breuzim_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Breuzim', (1024, 1024), 16000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 408, -50), 0), ('cabeca', 'quadril', (0, 372, -20), 0), ('queixo', 'cabeca', (0, 366, 60), 0), ('bico', 'cabeca', (0, 168, 26), 0), ('guizo', 'bico', (0, 92, 24), 0), ('aba', 'cabeca', (128, 262, -104), 1), ('guizb', 'aba', (196, 257, -178), 1), ('ombro', 'quadril', (86, 366, 60), 1), ('mao', 'ombro', (92, 412, 86), 1), ('anca', 'quadril', (112, 366, -80), 1), ('pe', 'anca', (126, 412, -92), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
TAN = np.degrees(np.arctan2(200, -184))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CR_); t.cor(CRE_, Y > 404 + .0011 * b * b); g = np.degrees(np.arctan2(b, z)); tr = g > TAN
    lado = (z < 40 - .0040 * (Y - 335) ** 2 * (Y > 285) - (Y < 285) * 0 + 8) & (Y > 257 + 38 * np.clip((z + 184) / 224, 0, 1)); atras = Y > 329 - 72 * np.clip(b / 200, 0, 1); m_ = np.where(tr, atras, lado); t.cor(AM_, m_); t.cor(AME, m_ & (Y > np.where(tr, 372., 345 + .30 * (z + 60))))
    w = np.interp(Y, (82, 186, 259), (13, 51, 0)); d = (z > 0) & (b < w) & (Y < 259); t.cor(AMC, d)
    boca_p(t, b, Y, z > 60, mc.BO, 3., None, (4.2, 1.)); return t.img
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'guizo': u1('guizo', guizo_v((0, 60, 24), 31), 1.2), 'guizob': u1('guizb', guizo_v((221, 257, -201), 31), 1.2), 'gota': u1('cabeca', verm_a, 1.), 'mao': (('ombro', 'mao'), (.05,), pata_c((92, 88, 43), 367, 428), 1.4), 'pe': (('anca', 'pe'), (.05,), pata_c((127, -88, 43), 367, 428), 1.3)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.8)), FO); s_ = suave_; lb_ = labio(352, 402, 46, 60, 18.)
def pele(a, Y, z):
    c = s_((424 - Y) / 60); u = s_((190 - Y) / 80); g = s_((112 - Y) / 24); w = s_((abs(a) - 104) / 70) * s_((-z - 70) / 80) * s_((Y - 190) / 40); e = (a >= 0); q = lb_(a, Y, z) * (1 - u) * (1 - w); k = c * (1 - u) * (1 - w) * (1 - q); return [k, c * q, c * u * (1 - g), c * u * g, c * w * e, c * w * (1 - e)]
pesap(m, A, PL, 'corpo', ('quadril', 'cabeca', 'queixo', 'bico', 'guizo', 'aba_E', 'aba_D'), pele)
M = Regente(m, pernas={'bE': ('ombro_E', [], 'mao_E', []), 'bD': ('ombro_D', [], 'mao_D', []), 'E': ('anca_E', [], 'pe_E', []), 'D': ('anca_D', [], 'pe_D', [])}, molas={'guizo': (3.4, .24, 16), 'guizb': (3.2, .24, 15)}); no = M.no
MA = lambda y=0, z=0, y2=None, z2=None, x=0: {'@bE': (x, y, z, 0, 1), '@bD': (-x, y if y2 is None else y2, z if z2 is None else z2, 0, 1)}
AB = lambda E=0, D=None, sobe=None: {'aba_E': (0, 0, E), 'aba_D': (0, 0, -(E if D is None else D))}      # graus: positivo ergue a ponta
BI = lambda x=0, z=0: {'bico': (.45 * x, 0, .5 * z), 'guizo': (.8 * x, 0, .9 * z)}
def olha(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.18, .07) - f(.46, .08); v = f(.56, .07) - f(.86, .08); return M.soma(CB(0, 9 * u - 9 * v, 4 * u - 4 * v), AB(9 * u, 9 * v))
esp = lambda t: M.soma({**no, **PO(0, .003 * S(t, 1, -.1), 0), **CB(-1.6 * S(t, 1, -.1)), **BC(1.5 * S(t, 1)), **AB(3.5 * S(t, 1, -.2)), **BI(2 * S(t, 1, -.22), 2 * S(t, 1, .05))}, olha(t)); Z = esp(0)
C_, AP = .085, .60
def andar(t):
    P = {}
    for k, d in (('bE', 0), ('D', .04), ('bD', .5), ('E', .54)): y, z = pisada(t - d, C_, .036, AP); P['@' + k] = (0, y, z, 0, 1)
    c = np.cos(2 * np.pi * (t - AP / 2)); return {**no, **P, **PO(-.007 * c, .014 + .007 * S(t, 2, .05), .004 * S(t, 2)), **Q(1.4 * S(t, 2, .1), 4 * S(t, 1, .1), 4.5 * c), **CB(-3 + 1.4 * S(t, 2, -.1), -4 * S(t, 1, .1), -2.5 * c), **AB(4 + 7 * S(t, 2, -.15) + 4 * S(t, 1), 4 + 7 * S(t, 2, -.15) - 4 * S(t, 1)), **BI(5 * S(t, 2, -.15), 5 * S(t, 1, -.2)), **BC(-3)}
arma = {**no, **PO(0, -.002, -.045), **Q(-5), **CB(-11), **AB(-14), **BI(-10), **BC(-8), **MA(0, .004)}; vai = {**no, **PO(0, .055, .085), **Q(9), **CB(5), **AB(24), **BI(20), **BC(5), **MA(.055, .10), '@E': (0, .012, .02, 0, 1), '@D': (0, .012, .02, 0, 1)}
ataque = cena((0, Z), (.30, arma), (.41, {**arma, **PO(0, -.003, -.052), **CB(-14), **AB(-18)}), (.53, vai, 'bate'), (.64, {**vai, **PO(0, .004, .080), **Q(5), **CB(7), **MA(0, .085), **AB(-10), **BI(-8)}, 'cai'), (.80, {**no, **PO(0, .014, .03), **CB(-3), **AB(6), **MA(.028, .035)}), (1, Z))
bate = {**no, **PO(-.008, .030, -.050), **Q(-9, 4, 6), **CB(-10, 8, 7), **AB(22, 16), **BI(-16, 6), **BC(4), **MA(.045, -.01, .03, -.02)}
dano = cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **PO(0, 0, -.045), **Q(3, -2, -3), **CB(8, -6, -5), **AB(-18), **BI(14, -4), **BC(-9), **MA(0, -.030)}, 'cai'), (.62, {**no, **PO(0, .008, -.02), **CB(-3, 3, 2), **AB(6), **BI(-4), **MA(.016, -.015, 0, -.012)}), (.82, {**no, **CB(1)}), (1, Z))
def vitoria(t): h = abs(S(t, 1)); g = (1 - h) ** 2; e = S(t, 1); return {**no, 'salto': .085 * h, **MA(.045 * h, .035 * h, x=.02 * h), '@E': (0, .02 * h, -.02 * h, 0, 1), '@D': (0, .02 * h, -.02 * h, 0, 1), **Q(-7 * h + 2 * g, 0, 5 * e), **CB(-4 * h + 4 * g, 0, 5 * e), **AB(20 * h - 14 * g), **BI(8 * h - 8 * g, 8 * e), **BC(3 * h)}
fim = {**no, **PO(0, 0, .01), **Q(2, 0, 4), **CB(7, 8, 8), **AB(-26, -20), **BI(24, 8), **BC(-10), **MA(0, .040, 0, .030, .018)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(0, .004, -.02), **Q(2, 0, -5), **CB(6, 0, -7), **AB(-10), **BI(8)}), (.45, {**no, **PO(0, .010, 0), **CB(-6, 0, 7), **AB(9), **BI(-9), **MA(0, .02)}), (.62, {**fim, **CB(9, 6, 7), **AB(-34, -28), **BI(32, 6)}, 'cai'), (.71, {**fim, **CB(4, 8, 7), **AB(-16, -10)}, 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.2, andar=.92, ataque=1.15, dano=1., vitoria=1.2, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: baixa e espreita por cima das maos, acena com uma ponta e espera resposta. reacao (sombra proxima): leva a mao ate a sombra e relaxa
es = {**PO(0, -.001, .012), **CB(7, 0, 0), **BC(-8), **MA(.034, -.022, x=-.022), **AB(-8), **BI(10)}
def acena(t): k = float(s_((t - .44) / .05) * s_((.70 - t) / .06)); w = np.sin(2 * np.pi * 3.2 * (t - .44) * 3); return {'aba_E': (0, 9 * k * w, 13 * k * w), 'guizb_E': (0, 0, 9 * k * np.sin(2 * np.pi * 3.2 * (t - .47) * 3))}
M.gesto('natural', 72, (7, {**PO(0, .004, -.01), **CB(-4), **AB(5), **MA(.02, -.008, x=-.01)}), (14, es), (26, {**es, **CB(8, 5, 3)}), (32, {**es, **CB(-3, -4, 9), **AB(38, -4), **BC(0), **MA(.01, -.008, x=-.006)}), (40, {**CB(-4, -4, 10), **AB(42, -4)}), (46, {**CB(-4, -4, 10), **AB(42, -4)}), (56, {**CB(-3, 5, -7), **AB(8, 12), **BC(-8)}), (64, {**CB(0, 2, -3), **AB(3)}), mais=acena)
mo = lambda y, x, z: {'@bE': (x, y, z, 0, 1)}
M.gesto('reacao', 36, (4, {**CB(-3, 13, 0), **AB(14, 6), **BC(-7)}, 'bate'), (10, {**CB(2, 17, 5), **mo(.050, .045, .035), **AB(18, 4), **Q(0, 3, -3)}), (16, {**CB(2, 18, 8), **mo(.004, .075, .060), **AB(6, 0), **BC(-3), **Q(1, 4, -4)}), (23, {**CB(3, 17, 10), **mo(0, .075, .060), **AB(-9), **BI(6, 3), **Q(1, 4, -4), **PO(0, -.002, 0)}), (30, {**CB(2, 6, 4), **mo(.030, .025, .02), **AB(-2)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'breuzim', 80, 288, 45, 52, -9, volta='ffebcd', iris=((200, 90, 130), (138, 58, 92), (40, 14, 30)), grosso=.040, z1=230, sobe=1.8, malha=(13, 9))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.1, **{n: dict(bravo=-.7) for n in ('neutro', 'feliz', 'triste', 'dormindo', 'ferido')}, animado=dict(bravo=-.35), assustado=dict(bravo=-.7), bravo=dict(bravo=.75), desconfiado=dict(bravo=.5), piscadinha=dict(bravo=-.4)), folga=2))
