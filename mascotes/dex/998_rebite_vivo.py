"""998 Rebite, crianca: passaro de ferro com bico de agulha, crista de cinco pontas, pernas de pua e asas que sao leques com dobradica de latao. Apressado. Sem boca aberta. Numero provisorio.
O volume mora em rebite_corpo.py; cores, olho e gestos da familia em ferro_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from ferro_vivo import *
import rebite_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); O = mc.O; R = mc.R
m = Mascote('Rebite', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 302, -18), 0), ('tronco', 'quadril', (0, 268, -12), 0), ('pescoco', 'tronco', (0, 222, 20), 0), ('cabeca', 'pescoco', (0, 188, 48), 0), ('asa', 'tronco', (40, 244, -4), 1), ('dobra', 'asa', tuple(O), 1), *((f'raio{i}', 'dobra', tuple(O), 1) for i in (1, 2, 3, 4)), ('coxa', 'quadril', (36, 306, -12), 1), ('canela', 'coxa', (82, 336, 70), 1), ('pe', 'canela', (52, 394, 41), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def mascara_(t): Y, z, x = A.chao - t.y / K, t.z / K, t.x / K; t.cor(FE); t.cor(FEE, (t.n[..., 1] < -.12) | (z < 52)); t.cor(FEL, (abs(x) < 2.6) & (t.n[..., 1] > 0) & (z > 80)); t.cor(FEF, (abs(z - 146 - abs(x) * .55) < 1.3) & (t.n[..., 1] > -.2)); return t.img
def lamina_f(t): t.cor(FE); t.cor(FEE, (t.n[..., 1] < -.05) | (t.n[..., 2] < -.62)); t.cor(FEL, (abs((t.u + .5) % 1 - .5) < .06) & (t.v > .1) & (t.v < .9)); return t.img
c0 = A.p(*O)
def pano_(t):
    P = np.stack([t.x, t.y, t.z], -1) - c0; d = np.linalg.norm(P, axis=-1) / K; g = np.degrees(np.arctan2(P[..., 0] * .8 - P[..., 2] * .6, P[..., 1])); w = (g * .11 + d * .008) % 1; t.cor(AZ); t.cor(AZE, d < 62); t.cor(FE, (abs(w - .5) < .09 * np.clip((d - 112) / 60, 0, 1)) & (d > 112) & (d < 172)); t.cor(FE, d > 214 + 5 * np.sin(g * .5)); return t.img
FR = ('raio1',)
FO = dict(cabeca=u1('cabeca', mascara_, 2.), nuca=u1('cabeca', vinho_, .8), crista=u1('cabeca', lamina_f, 1.1), pescoco=u1('pescoco', vinho_, .8), peito=u1('tronco', listrado_(FE, FEE, FEL, .8), 1.), placa=u1('tronco', latao_, .9), cintura=u1('tronco', vinho_, .7), bacia=u1('quadril', metal_f(FE, FEE, FEL, .05, .95), .9), coxa=u1('coxa', ferro_, 1.), joelho=u1('coxa', latao_, .8), canela=u1('canela', ferro_, .8), tornoz=u1('canela', ferro_, .7), pua=u1('pe', metal_f(FE, FEE, FEL, -.2, .93), .8), braco=u1('asa', listrado_(FE, FEE, FEL, .5), .8), dobra=u1('dobra', lambda t: (t.cor(LA_C), t.cor(LAE, (t.n[..., 1] < -.45) | (abs(t.v - .22) < .022) | (abs(t.v - .78) < .022)), t.cor(LAL, (t.n @ LUZ > .93) & (abs(t.v - .5) > .16)), t.img)[-1], 1.2), pano1=(FR, (), pano_, 1.1), pano2=(FR, (), pano_, 1.1), pano3=(FR, (), pano_, 1.1), beira=(FR, (), ferro_, .8), vara=(FR, (), latao_, .8), aro_v=(FR, (), ferro_, .8), pino=(FR, (), latao_, .8))
A.monta(m, mc.TRI, None, {}, FO)
D = [V(*r[2]) - O for r in R]; u = uni(D[0]); nn = uni(np.cross(D[0], D[3])); v = np.cross(nn, u); AN = [float(np.degrees(np.arctan2(d @ v, d @ u))) for d in D]; print('raios', np.round(AN)); reparte(m, A, tuple(O), u, v, [(g, f'raio{i + 1}') for i, g in enumerate(AN)])
W_ = np.cross(u * [1, -1, 1], uni(D[3]) * [1, -1, 1])
def leque(k, alvo=.5):
    """Fecha o leque: k = 0 aberto, 1 todos os raios juntos; k < 0 abre mais."""
    a = AN[0] + (AN[3] - AN[0]) * alvo; r = {}
    for i, g in enumerate(AN): r.update(espelha(f'raio{i + 1}', eixo_((W_[0], -W_[1], W_[2]), k * (a - g))))
    return r
AS = lambda E, k=0., D_=(0, 0, 0): {**lados('asa', E), **lados('dobra', D_), **leque(k)}; H_ = lambda x, y=0, z=0, n=0: {'cabeca': (x, y, z), 'pescoco': (n, 0, 0)}
Q = Passaro(m, {'asa': (0, 1, 2)})
ar = lambda x=0, c=0: {'@E': (0, 0, 0, 0, 0), '@D': (0, 0, 0, 0, 0), **lados('coxa', (x, 0, 0)), **lados('canela', (c, 0, 0))}
espera = lambda t: {**Q.no, 'baixa': .05 - .045 * S(t), 'tronco': (1.6 * S(t), 0, 0), **H_(-2 * S(t, 1, -.1), 6 * S(t, 1, .3), 0, S(t)), **AS((0, 3 * S(t, 1, -.1), 3 * S(t, 1, -.15)), .03 + .03 * S(t, 1, -.2))}; Z = espera(0)
def andar(t): return {'@E': (*passada(t, .72, .34, .56, 1e-6)[:3], 0, 1), '@D': (*passada(t + .5, .72, .34, .56, 1e-6)[:3], 0, 1), 'baixa': .10 + .05 * S(t, 2, .1), 'quadril': (3, 6 * S(t, 1, .25), 3 * S(t)), 'tronco': (5, -8 * S(t, 1, .25), -3 * S(t)), **H_(-7 + 4 * S(t, 2, .1), 0, 0, 3 * S(t, 2)), **AS((0, 5, 7 * S(t, 2, -.1)), .16 + .06 * S(t, 2, -.2))}
arma = {**Q.no, 'baixa': .30, 'pos': (0, 0, -.10), 'quadril': (6, 0, 0), 'tronco': (-16, 0, 0), **H_(-8, 0, 0, -8), **AS((0, 14, 26), -.06)}; voa = {**ar(24, 34), 'salto': .13, 'pos': (0, 0, .06), 'quadril': (8, 0, 0), 'tronco': (6, 0, 0), **H_(-4, 0, 0, 2), **AS((0, 6, -20), .06)}; crava = {'@E': (.05, 0, .14, 0, 1), '@D': (.05, 0, .14, 0, 1), 'baixa': .24, 'pos': (0, 0, .13), 'quadril': (10, 0, 0), 'tronco': (10, 0, 0), **H_(-22, 0, 0, -10), **AS((0, 34, 6), .42)}
ataque = cena((0, Z), (.22, arma), (.32, {**arma, 'baixa': .36, 'tronco': (-19, 0, 0)}), (.45, voa), (.58, crava), (.67, {**crava, **H_(-26, 0, 0, -8)}), (.82, {**Q.no, 'baixa': .12, **AS((0, 8, 6), .14)}), (1, Z))
dano = cena((0, Z), (.14, {**Q.no, 'baixa': .10, 'pos': (0, 0, -.07), 'quadril': (-6, 0, 0), 'tronco': (-14, 12, 6), **H_(-12, 12, 10), **AS((0, 16, 14), .30)}, 'bate'), (.40, {**Q.no, 'baixa': .30, 'pos': (0, 0, -.05), 'tronco': (12, -4, -4), **H_(14, 0, -7, 6), **AS((0, 12, -12), .5)}), (.64, {**Q.no, 'baixa': .16, 'tronco': (5, 0, 3), **H_(5, 0, 5), **AS((0, 5, -5), .24)}), (1, Z))
def vitoria(t): h = max(0., S(t, 2)); g = max(0., -S(t, 2)); f = S(t, 4, -.05); return {'@E': (0, 1.05 * h, 0, 0, 1), '@D': (0, 1.05 * h, 0, 0, 1), 'baixa': .05 + .24 * g - .05 * h, 'leva': 0, 'salto': .15 * h, 'tronco': (-8 * h + 6 * g, 0, 6 * S(t)), **H_(-12 * h, 0, 8 * S(t, 1, -.08)), **AS((0, 0, 14 * f + 8 * h), .10 * g - .04 * h)}
fim = {**ar(-58, 96), **lados('coxa', (-58, 0, 26)), **lados('pe', (26, 0, 0)), 'quadril': (22, 0, 0), 'tronco': (14, 0, 0), **H_(-34, 14, 12, -20), **AS((0, 26, -26), .22, (0, 0, -10))}
queda = cena((0, Z), (.12, {**Q.no, 'baixa': .10, 'pos': (0, 0, -.06), 'tronco': (-14, 0, 6), **H_(-12, 0, 8), **AS((0, 8, 18), .1)}, 'bate'), (.32, {**Q.no, 'baixa': .42, 'tronco': (8, 0, -6), **H_(6, 0, -8), **AS((0, 10, 2), .3)}), (.52, {**fim, **H_(-6, 10, 10)}, 'cai'), (.60, {**fim, 'quadril': (17, 0, 0), 'salto': .012, **H_(-39, 14, 12, -21)}, 'bate'), (.70, fim), (1, fim))
Q.faz(dict(espera=2.2, andar=.62, ataque=1.1, dano=.85, vitoria=1.3, queda=1.8), espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: abre os leques de uma vez, erra a altura do pouso e corrige com duas batidas curtas. reacao (brilho de metal): alinha o bico e paira com as pernas dobradas
no_ar = {**ar(-10, 24), 'tronco': (-4, 0, 0), **H_(4, 0, 0)}; peso = lambda w: {'@E': (0, 0, 0, 0, w), '@D': (0, 0, 0, 0, w)}
Q.gesto('natural', 84, (9, {'baixa': .16, 'tronco': (6, 0, 0), **AS((0, 14, -8), .62)}), (17, {'baixa': .30, 'tronco': (9, 0, 0), **H_(-8), **AS((0, 18, -12), .74)}), (25, {**no_ar, 'salto': .16, **AS((0, -4, 20), -.06)}), (34, {**no_ar, 'salto': .22, **AS((0, 0, -6), -.03)}), (42, {**no_ar, 'salto': .10, 'tronco': (-9, 0, 5), **H_(10, 0, -4), **AS((0, 0, 22), -.05)}), (47, {**no_ar, 'salto': .13, 'tronco': (-7, 0, 5), **H_(9, 0, -4), **AS((0, 0, -10), -.02)}), (50, {**no_ar, 'salto': .11, 'tronco': (-7, 0, 3), **H_(9, 0, 0), **AS((0, 0, 18), -.04)}), (53, {**no_ar, 'salto': .11, 'tronco': (-6, 0, 0), **H_(8), **AS((0, 0, -8), -.02)}), (63, {'baixa': .28, 'tronco': (8, 0, 0), **H_(-5), **AS((0, 8, 10), .10)}), (73, {'baixa': .06, 'tronco': (-2, 0, 0), **AS((0, 4, -3), .10)}))
paira = {**ar(-34, 52), 'salto': .17, 'quadril': (8, 0, 0), 'tronco': (10, 0, 0), **H_(-22, 0, 0, -4)}
Q.gesto('reacao', 42, (4, {**H_(-6, 10, 7)}), (9, {'baixa': .22, 'tronco': (5, 0, 0), **H_(-6, 4, 0), **AS((0, 6, 14), -.03)}), (15, {**paira, 'salto': .14, **AS((0, 0, -10), 0)}), (19, {**paira, **AS((0, 0, 14), -.04)}), (23, {**paira, **AS((0, 0, -9), 0)}), (27, {**paira, 'salto': .15, **AS((0, 0, 13), -.04)}), (35, {'baixa': .22, 'tronco': (5, 0, 0), **AS((0, 5, 2), .08)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_f(m, A, 'cabeca', 'rebite', 22, 206, 21, 10, 56, 28, solta=(.9, .8, 1.3), longe=5.)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_f(.5, 1.8), folga=2))
