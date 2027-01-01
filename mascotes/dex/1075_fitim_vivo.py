"""1075 Fitim, bebe: rolinho de fita que dorme enrolado na propria volta, preso por um no de ouro. Preguicoso: anda sem acordar. Nome da ficha e numero provisorio.
O volume mora em fitim_corpo.py; cores em seda_vivo.py; movimento em fita.py (frente e rolo se arrastam um de cada vez, como cobra que anda em linha reta)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from seda_vivo import *
import fitim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Fitim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (40, 420, 0)), ('capuz', 'quadril', (0, 400, 20)), ('cabeca', 'capuz', (0, 330, 90)), ('rolo', 'quadril', (158, 430, -104)), ('no', 'quadril', mc.NO), ('pontaa', 'no', (146, 262, 164)), ('pontab', 'no', (160, 258, 160))): m.osso(n_, pai, p(*c))
def corpo_t(t):
    a, Y, z = P_(A, t); s = t.n @ SD > .42; e = np.hypot(a / 150, (Y - 308) / 110); f = (e < 1) & (z > 108); t.cor(FT); t.cor(FTE, s | (Y > 352)); d = (e < 1.07) & (z > 100); t.cor(FTE, d); t.cor(FC, f); t.cor(FCE, f & (Y > 386)); t.cor(FVE, (abs(a + 92 + 34 * ((Y - 190) / 90) ** 2) < 2.4) & (Y < 300) & (z > -40) & ~f); sorriso(t, a, Y, z, (0, 350, 240), (0, .1, 1), 18); return t.img
def rolo_t(t):
    a, Y, z = P_(A, t); s = t.n @ SD > .30; t.cor(FT); t.cor(FTE, s | (Y > 330)); t.cor(FVE, Y > 415); n = uni(V(.42, .52, .74)); la = uni(np.cross((0, 1, 0), n)); al = np.cross(n, la); d = np.stack([a - 158, 250 - Y, z + 114], -1); u, v = d @ la, d @ al; h = d @ n > 0; k = np.maximum(abs(u + .22 * v - 10) / 72, abs(v + .16 * u - 34) / 84); t.cor(FC, h & (k < 1)); t.cor(FT, h & (k < .62)); t.cor(FC, h & (k < .32)); return t.img
FO = {'no': u1('no', amarela_, 1.), 'pontaa': u1('pontaa', amarela_, 1.), 'pontab': u1('pontab', amarela_, 1.)}
PL = A.monta(m, mc.TRI, lambda parte, *q: 'rolo' if parte == 'rolo' else 'quadril', dict(corpo=(corpo_t, 1.8), rolo=(rolo_t, 1.8)), FO); s_ = suave_
def pele(a, Y, z): c = s_((390 - Y) / 60); q = s_((1.22 - np.hypot(a / 150, (Y - 308) / 110)) / .30) * s_((z - 60) / 70) * c; return [c - np.minimum(c, q), q]
pesap(m, A, PL, 'corpo', ('quadril', 'capuz', 'cabeca'), pele)
M = Fita(m, molas={'pontaa': (2.6, .22, 22), 'pontab': (2.4, .22, 22)}); no = M.no
HE = lambda x=0, y=0, z=0: DS('cabeca', x, y, z); CP = lambda x=0, y=0, z=0: {'capuz': (x, y, z)}; RL = lambda x=0, y=0, z=0: {'rolo': (x, y, z)}; RD = lambda x=0, y=0, z=0: DS('rolo', x, y, z); ND = lambda x=0, y=0, z=0: DS('no', x, y, z)
def ar(t, k=1.): q = S(t, 1, -.2); return M.soma({}, HE(0, .004 * k * q, .003 * k * q), CP(-.9 * k * q, 0, 0), RD(0, .005 * k * S(t, 1, -.28), 0), RL(-1. * k * S(t, 1, -.28), 0, 0), ND(0, .004 * k * S(t, 1, -.24), .002 * k * q))      # respira fundo: capuz primeiro, rolo depois
esp = lambda t: M.soma({**no, **CB(2.5 * S(t, 1, -.1), 0, 1.5 * S(t, 1, .1))}, ar(t)); Z = esp(0)
def andar(t):                                                              # a frente escorrega, segura; o rolo vem atras e a volta incha entre os dois
    y1, z1 = pisada(t, .080, .010, .58); y2, z2 = pisada(t + .45, .080, .012, .58); g = (z1 - z2) / .08; return {**no, **PO(0, y1, z1), **RD(0, 1.4 * y2 - y1, z2 - z1), **RL(-2.2 * y2 / .012, 0, 0), **CP(2 - 5 * g, 0, 2.5 * S(t, 1, .2)), **CB(-4 * S(t, 1, .1), 4 * S(t, 1, .3), 3 * S(t, 1)), **HE(0, 0, .006 * g), **ND(0, .003, -.004 * g)}
arma = {**no, **PO(0, 0, -.045), **Q(-5), **CP(-9), **HE(0, .01, -.035), **CB(14), **RD(0, 0, -.02), **RL(-7), **ND(0, .005, -.01)}; vai = {**no, **PO(0, .055, .150), **Q(11), **CP(12), **HE(0, 0, .035), **CB(-9), **RD(0, .012, -.045), **RL(13), **ND(0, .01, .01)}
ataque = cena((0, Z), (.30, arma), (.40, {**arma, **PO(0, 0, -.055), **CP(-11), **CB(17)}), (.52, vai, 'bate'), (.62, {**no, **PO(0, 0, .160), **Q(3), **CP(5), **HE(0, -.008, .01), **CB(6), **RD(0, 0, .01), **RL(-7)}, 'cai'), (.76, {**no, **PO(0, .012, .08), **CP(-4), **RD(0, .008, -.02), **RL(4)}), (.88, {**no, **PO(0, 0, .02), **RD(0, 0, .01), **RL(-3)}), (1, Z))
bate = {**no, **PO(-.01, .02, -.08), **Q(-10, 6, 7), **CP(-10, 6, 5), **HE(0, .006, -.02), **CB(-12, 8, 9), **RD(0, 0, -.01), **RL(-10, 0, -4), **ND(0, .006, 0)}
dano = cena((0, Z), (.16, bate, 'bate'), (.36, {**no, **PO(0, 0, -.095), **Q(4, -3, -5), **CP(9, 0, -4), **HE(0, -.01, -.01), **CB(13, -6, -6), **RL(9, 0, 4)}, 'cai'), (.60, {**no, **PO(0, 0, -.05), **CP(-3, 0, 2), **CB(6, 3, 3), **RL(-3)}), (.82, {**no, **PO(0, 0, -.012), **CB(3), **RL(1.5)}), (1, Z))
def vitoria(t): h = abs(np.sin(2 * np.pi * t)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .085 * h}, Q(-5 * h, 0, 6 * e), CP(-7 * h + 6 * g, 0, 3 * e), HE(0, .012 * h - .010 * g, 0), CB(-8 * h + 7 * g, 0, 7 * e), RD(0, .012 * h - .006 * g, 0), RL(5 * h - 4 * g, 0, -6 * e), ND(0, .01 * h, 0))
murcha = {**no, **PO(0, -.0, 0), **Q(1, 0, 0), **CP(11, 0, 9), **HE(0, -.020, .006), **CB(12, 10, 16), **RD(.018, -.012, -.02), **RL(-4, 0, -13), **ND(.004, -.014, 0)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(.01, 0, -.05), **Q(5, 0, -5), **CP(8, 0, -6), **CB(10, 0, -8), **RL(7, 0, 5)}, 'cai'), (.46, {**no, **PO(-.005, .008, -.03), **Q(-4, 0, 5), **CP(-6, 0, 6), **CB(-6, 0, 8), **RL(-5, 0, -6)}), (.62, {**murcha, **CP(14, 0, 11), **CB(18, 10, 18), **RL(-6, 0, -16)}, 'cai'), (.72, {**murcha, **CP(8, 0, 7), **CB(8, 10, 13), **RL(-2, 0, -10)}, 'bate'), (.84, murcha, 'cai'), (1, murcha))
M.faz(dict(espera=3.6, andar=1.1, ataque=1.15, dano=1., vitoria=1.3, queda=2.), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: aperta a volta como cobertor, boceja e afunda a bochecha. reacao (corrente fria): puxa a volta sobre o rosto e esconde o nariz
M.gesto('natural', 72, (8, {**CP(-4), **CB(-5), **HE(0, .006, 0)}), (14, {**CP(-7), **CB(-15), **HE(0, .014, .008), **RL(3)}), (22, {**CP(-8), **CB(-18, 0, 4), **HE(0, .016, .010), **RL(4)}), (32, {**CP(4), **CB(5, 6, 6), **HE(0, -.004, 0), **RL(-6), **RD(-.012, 0, .012)}), (40, {**CP(6, 0, 3), **CB(7, 12, 13), **HE(.004, -.012, .002), **RL(-8, 0, 4), **RD(-.020, 0, .020), **ND(-.006, 0, .004)}), (46, {**CP(6, 0, 3), **CB(7, 12, 13), **HE(.004, -.012, .002), **RL(-8, 0, 4), **RD(-.020, 0, .020), **ND(-.006, 0, .004)}), (58, {**CP(5, 0, 1), **CB(5, 8, 9), **HE(0, -.007, 0), **RL(-3), **RD(-.008, 0, .008)}))
enc = {**CP(17), **CB(20), **HE(0, -.034, -.062), **RL(-9), **RD(-.016, 0, .024), **ND(-.004, -.004, .008), **Q(-2)}
M.gesto('reacao', 36, (4, {**CP(-4), **CB(-8, -10, 0), **HE(0, .008, 0)}, 'bate'), (10, {**enc, **CP(20)}, 'cai'), (13, {**enc, **CB(20, 0, 3)}), (16, {**enc, **CB(20, 0, -3)}), (19, {**enc, **CB(20, 0, 3)}), (23, enc), (30, {**CP(6), **CB(7), **HE(0, -.010, -.018), **RL(-3)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_d(m, A, PL, 'fitim', 86, 306, 42, 38, 2, volta='fdebc8', iris=BRASA, grosso=.034, z1=300)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_d(1.1), folga=2))
