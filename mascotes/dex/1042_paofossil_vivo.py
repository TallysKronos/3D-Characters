"""1042 Paofossil, crianca: bicho placido coberto de fatias de pao torrado em telha, com escudo de flor na testa. Numero provisorio.
O volume mora em paofossil_corpo.py; cores, olho e movimento da familia em pao_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from pao_vivo import *
import paofossil_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Paofossil', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 330, -40), 0), ('pescoco', 'quadril', (0, 280, 96), 0), ('cabeca', 'pescoco', (0, 250, 150), 0), ('queixo', 'cabeca', (0, 272, 130), 0), ('coxaa', 'quadril', (92, 360, 112), 1), ('pea', 'coxaa', (88, 440, 138), 1), ('coxab', 'quadril', (154, 370, -120), 1), ('peb', 'coxab', (166, 446, -120), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
T = Telhas(m, A, dict(elmo='cabeca', topo='quadril', tb='quadril', tc='quadril', td='quadril', te='quadril', tf='quadril', tg='quadril', th='quadril', ca='quadril', cb='quadril', cc='quadril'))
def corpo_(t): a, Y, z = P_(A, t); b = abs(a); t.cor(MR); t.cor(MRE, (t.n[..., 1] < -.30) | (Y < 250) & (z > 60) | (z < 60)); f = (z > 70) & (t.n[..., 2] > .1); e = np.hypot(b / 64, (Y - 362) / 62); t.cor(MRL, f & (e < 1.0)); t.cor(CM, f & (e < .82)); flor_(t, a, Y - 366, 43, onde=f); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CM); t.cor(CME, (t.n[..., 1] < -.62)); foc = (b < 58 - .5 * np.maximum(214 - Y, 0)) & (Y > 205) & (z > 236); t.cor(CR, ((Y < 236 + .10 * b) & ~foc) | (z < 168) & (Y < 276)); t.cor(MRE, z < 128)
    t.cor(UNH, (z > 250) & (np.hypot((b - 13) / 3.6, (Y - 219) / 2.6) < 1)); t.cor(BL, (z > 150) & (np.hypot((b - 88) / 16, (Y - 260) / 8.5) < 1)); boca_p(t, b, Y, z > 190, mc.BO, 7, z < 218); return t.img
def pernas_(t):
    a, Y, z = P_(A, t); b = abs(a); f = z > 0; cx, cz = np.where(f, 88, 166), np.where(f, 150, -108); t.cor(MR); t.cor(MRE, (t.n[..., 1] < -.30) | (Y < 388) | (t.n[..., 0] * np.sign(a) < -.72)); pe = Y > 434 - .10 * (z - cz) + .004 * (b - cx) ** 2; t.cor(CM, pe); t.cor(CME, pe & (t.n[..., 1] < -.35)); t.cor(UNH, (abs(abs(b - cx) - 13) < 1.6) & (Y > 449) & (z > cz + 8)); return t.img
FO = dict(lingua=u1('queixo', liso(LG, LGE, -.35), 1.), **T.folhas(A, {'elmo': (0, .12, 46)}))
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'quadril' if parte == 'corpo' else 'cabeca' if parte == 'cabeca' else (('coxa' if q[1] < 425 else 'pe') + ('a' if q[2] > 0 else 'b')), dict(corpo=(corpo_, .9), cabeca=(cabeca_, 2.2), pernas=(pernas_, 1.)), FO)
pesap(m, A, PL, 'corpo', ('quadril', 'pescoco'), lambda a, Y, z: [suave_((z - 60) / 90) * suave_((330 - Y) / 60)]); fecha_labio(m, A, PL, 'cabeca', 254, 296, 36, 175, cai=16)
FI = [('topo',), ('tb', 'ca'), ('tc', 'td'), ('te', 'cb'), ('tf', 'tg'), ('th', 'cc')]                 # fileiras, de cima para baixo
def onda(t, f): return T.gira({k: 1.6 * f * S(t, 1, .1 - .07 * i) for i, r in enumerate(FI) for k in r}) | T.sai({k: .004 * f * S(t, 1, -.07 * i) for i, r in enumerate(FI) for k in r})
def fil(*g, **s): return T.gira({k: x for r, x in zip(FI, g) for k in r}) | T.sai({k: s.get('sai', 0.) for r in FI for k in r})
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; PC = lambda x=0, y=0, z=0, f=0., h=0.: {'pescoco': (x, y, z), '@~cabeca': (0, h, f, 0, 1)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; EL = lambda g: T.gira({'elmo': g})
M = Rocha(m, ['a_E', 'a_D', 'b_E', 'b_D'], {'a_E': 0, 'b_D': .10, 'a_D': .5, 'b_E': .60}, .15, onda); H = .15
def golpe(Z):                                                              # recolhe a cabeca, eriça as fatias e investe de testa
    arma = {**M.no, 'pos': (0, -.05, -.16), **Q(-3), **PC(6, 0, 0, -.07), **CB(8), **EL(-3), **fil(5, 8, 11, 13, 15, 16)}; bate = {**M.no, **M.pe('a_E', 0, 0, .10), **M.pe('a_D', 0, 0, .10), 'pos': (0, -.02, .26), **Q(5), **PC(-6, 0, 0, .09), **CB(12), **fil(-1, -1, -2, -2, -2, -2)}
    return cena((0, Z), (.26, arma), (.39, {**arma, 'pos': (0, -.06, -.19), **fil(6, 9, 13, 15, 17, 18)}), (.54, bate, 'bate'), (.65, {**bate, 'pos': (0, -.04, .22), **CB(6), **fil(3, 4, 6, 7, 8, 8)}), (.83, {**M.no, 'pos': (0, .01, .04), **CB(-4), **fil(1, 2, 2, 3, 3, 3)}), (1, Z))
M.clipes(dict(espera=3., andar=1.1, ataque=1.4, dano=.9, vitoria=1.5, queda=2.), golpe, .55, vit=lambda t, h, g: {**CB(-12 * h + 3 * g, 0, 6 * S(t)), **fil(*[(5 + 2 * i) * h for i in range(6)])}, fim={**PC(6, 0, 0, -.03, -.05), **CB(10, 6, 5), **EL(3), **fil(-1, -1, -1, 0, 2, 5)}, dor={**fil(4, 7, 9, 11, 12, 12)}); rv.fecha_boca(m)
# natural: levanta as fatias em sequencia para arejar e esconde o focinho debaixo do escudo. reacao (garoa): as fatias se fecham em telha e as patas encolhem
ar_ = lambda x: fil(*[24 * float(suave_(x - .55 * i)) * float(suave_(4.6 + .30 * i - x)) for i in range(6)])
esconde = {**PC(10, 0, 0, -.10, -.035), **CB(15), **EL(-9), 'pos': (0, -.035, -.02)}
M.gesto('natural', 84, (8, {**CB(-5, 0, 3), 'pos': (0, .012, 0), **ar_(.3)}), (17, {**CB(-8, 6, 0), 'pos': (0, .02, 0), **ar_(1.3)}), (26, {**CB(-6, -5, 0), **ar_(2.3)}), (36, {**esconde, **CB(9), **PC(6, 0, 0, -.06, -.02), **ar_(3.2)}), (47, {**esconde, **ar_(4.0)}), (53, {**esconde, **CB(16, 4), **ar_(4.5)}), (62, {**esconde, **CB(8), **PC(5, 0, 0, -.05, -.015), **ar_(5.3)}), (72, {**CB(-5), 'pos': (0, .012, 0), **fil(-1, -1, -1, 1, 2, 3)}), (79, {**CB(1), **fil(1, 1, 1, 0, -1, -1)}))
encolhe = {**M.pe('a_E', -.035, 0, -.05), **M.pe('a_D', .035, 0, -.05), **M.pe('b_E', -.05, 0, .06), **M.pe('b_D', .05, 0, .06), 'pos': (0, -.075, 0), **PC(4, 0, 0, -.085, -.03), **CB(5), **EL(4), **fil(-1, -2, -2.5, -3, -3, -3)}
M.gesto('reacao', 42, (4, {**CB(-10, 0, 4), **fil(4, 4, 4, 4, 4, 4)}, 'bate'), (11, {**encolhe, 'pos': (0, -.045, 0), **fil(2, 1, 0, -1, -1, -1)}), (19, encolhe), (25, {**encolhe, **CB(4, 7, 0)}), (31, {**encolhe, **CB(4, -6, 0), 'pos': (0, -.068, 0)}), (37, {**CB(-3), 'pos': (0, .006, 0), **fil(1, 2, 2, 2, 2, 2)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'paofossil', 65, 216, 28, 28, 0, volta='fbae4f', solta=(1.1, .5, 1.), dx=-.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(-.1, 1.45, f=.82), folga=2))
