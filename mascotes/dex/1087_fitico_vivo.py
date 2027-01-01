"""1087 Fitico, bebe: filhote enrolado que dorme abracado na propria cauda. Aconchegado. Nome da ficha e numero provisorio.
O volume mora em fitico_corpo.py; cores em fitas_vivo.py; movimento em abraco.py (anda esticando e juntando, com um apoio sempre parado)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fitas_vivo import *
import fitico_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Fitico', (1024, 1024), 16000, min_tri=300)
for n_, pai, c in (('quadril', None, (20, 350, 0)), ('tras', 'quadril', (24, 350, -60)), ('frente', 'quadril', (0, 350, 110)), ('cabeca', 'frente', (0, 300, 70)), ('orelha_E', 'cabeca', (66, 134, 30)), ('orelhb_E', 'orelha_E', (104, 80, -14)), ('orelha_D', 'cabeca', (-88, 146, 66)), ('cauda1', 'tras', (180, 268, -78)), ('cauda2', 'frente', (150, 350, 112)), ('cauda3', 'cauda2', (0, 364, 130)), ('braco', 'frente', (176, 290, -10)), ('laco', 'cauda3', (0, 338, 174)), ('ponta', 'laco', (12, 346, 176))): m.osso(n_, pai, p(*c), *([True] if n_ == 'ponta' else []))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(TA); t.cor(TAE, (t.n[..., 1] < -.62) | (z < 30) & (t.n @ SD > .45)); duo(t, (b < 50 * np.clip((209 - Y) / 93, 0, 1) ** .85), VB2, z < 40)
    m_ = (z > 40) & (b > 27) & (b < 128) & (Y > np.interp(b, (27, 48, 74, 100, 118, 128), (332, 315, 300, 291, 298, 314))); duo(t, m_, CB2, Y > 322 - .0006 * (b - 80) ** 2)
    t.cor(TT, (z > 150) & (b < 27) & (abs(Y - np.interp(b, (0, 4, 11, 19, 27), (311, 315, 317.5, 315, 308))) < 1.7)); q = ((a + 108) * .80 + (Y - 172) * .60) / 10, ((Y - 172) * .80 - (a + 108) * .60) / 24; q = ((a + 108) * .88 + (Y - 172) * .47) / 10, ((Y - 172) * .88 - (a + 108) * .47) / 23; t.cor(c1('d3f8ea'), (z > 0) & (np.hypot(*q) < 1)); return t.img
def costas_t(t):
    a, Y, z = P_(A, t); b = t.n @ SD > .45; duo(t, t.v > -1, TA2, b); g = np.degrees(np.arctan2(a - 26, -(z + 60))); w = abs((g + 36) % 62 - 31) / 31; duo(t, (Y < 206 - 96 * w ** .7) & (abs(g) < 156), VB2, b); return t.img
def cauda_t(t): a, Y, z = P_(A, t); duo(t, t.v > -1, TA2, (Y > 366) | (t.n[..., 1] < -.35)); return t.img
def orelha_c(t): t.cor(CB1); t.cor(CB1E, np.sin(2 * np.pi * t.u) * mc.A.ladoo > .10 + .5 * (1 - t.v)); duo(t, t.v < .24, TA2, t.v < .10); return t.img
A.ladoo = -1
FO = {'costas': u1('tras', costas_t, 1.3), 'cauda': (('cauda1', 'cauda2', 'cauda3'), (.40, .66), cauda_t, 1.2), 'braco': (('braco', 'frente'), (.90,), cauda_t, 1.2), 'no': u1('laco', tom(CB2), 1.), 'laco': u1('ponta', tom(CB2, .35), 1.4), 'orelhac': (('orelha_E', 'orelhb_E'), (.45,), orelha_c, 1.3), 'orelhat': u1('orelha_D', tom(TA2, .30), 1.3)}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(corpo_t, 1.8)), FO); s_ = suave_
M = Rolinho(m, est=0., molas={'orelhb_E': (2.6, .24, 14), 'ponta': (3., .24, 16)}, leve=('orelh',)); no = M.no
DZ = lambda o, x=0, y=0, z=0: {'@~' + o: (x * K, y * K, z * K, 0, 1)}
def OR(e=0, d=0, g=0): return {'orelha_E': (e, 0, .5 * e + g), 'orelhb_E': (.5 * e, 0, .3 * e), 'orelha_D': (d, 0, -.4 * d - g)}      # positivo ergue
def AB(k=1.): return M.soma(DZ('cauda2', -3 * k, 2 * k, -6 * k), DZ('braco', -7 * k, -3 * k, 5 * k), DZ('cauda1', -5 * k, 0, 6 * k), {'cauda2': (0, 0, 2.5 * k), 'cauda3': (-7 * k, 0, 0), 'braco': (0, 5 * k, 3 * k)})      # aperta a cauda contra o peito
FL = lambda g=0, d=None: {'ponta_E': (0, 0, g), 'ponta_D': (0, 0, -(g if d is None else d))}
def sopro(t, k=1.):
    """Costas sobem ao inspirar; a cabeca vai junto e chega atrasada."""
    return M.soma(DZ('tras', 0, 4.5 * k * S(t, 1), 2 * k * S(t, 1)), DZ('frente', 0, 2.2 * k * S(t, 1, -.08), 0), CB(-3 * k - 1.6 * k * S(t, 1, -.12)), AB(-.35 * k * S(t, 1, -.05)), OR(3 * k * S(t, 1, -.18), 2 * k * S(t, 1, -.2)), FL(4 * k * S(t, 1, -.15)))
def torce(t): u = float(s_((t - .58) / .03) * s_((.72 - t) / .05)); return OR(10 * u * abs(np.sin(2 * np.pi * (t - .58) * 14)), 0)
esp = lambda t: M.soma({**no}, sopro(t), torce(t)); Z = esp(0)
def andar(t): c = np.cos(2 * np.pi * (t - .28)); return M.soma({**no, **M.arrasta(t, .072, .012, .56)}, Q(2.2 * S(t, 1, .02), 3.5 * S(t, 1, .22), 0), CB(-4 + 3 * S(t, 1, .1), -4 * S(t, 1, .22), 2 * S(t, 1, .3)), AB(.45 * S(t, 1, .35)), OR(4 + 6 * S(t, 1, -.1), 3 + 5 * S(t, 1, -.15)), FL(7 * S(t, 1, -.1)))
arma = M.soma({**no}, DZ('tras', 0, 3, 14), DZ('frente', 0, -1, -16), Q(-4), CB(-9), AB(1.3), OR(-16, -10), FL(-10)); vai = M.soma({**no, 'salto': .030}, DZ('tras', 0, 4, 34), DZ('frente', 0, 10, 62), Q(6), CB(12), AB(-.8), OR(20, 14), FL(22))
ataque = cena((0, Z), (.30, arma), (.41, M.soma(arma, DZ('frente', 0, 0, -5), CB(-3))), (.53, vai, 'bate'), (.64, M.soma({**no}, DZ('tras', 0, 0, 38), DZ('frente', 0, 0, 56), Q(3), CB(9), AB(.3), OR(-6, -4), FL(-6)), 'cai'), (.80, M.soma({**no}, DZ('tras', 0, 5, 10), DZ('frente', 0, 1, 20), CB(-3), OR(5, 3))), (1, Z))
bate = M.soma({**no}, DZ('tras', 0, 6, -22), DZ('frente', -4, 4, -34), Q(-6, 4, 6), CB(-12, 9, 9), AB(1.6), OR(24, 18), FL(18, 10))
dano = cena((0, Z), (.16, bate, 'bate'), (.38, M.soma({**no}, DZ('tras', 0, -3, -18), DZ('frente', 2, -2, -20), Q(3, -2, -3), CB(9, -7, -5), AB(1.9), OR(-14, -12), FL(-10)), 'cai'), (.62, M.soma({**no}, DZ('tras', 0, 3, -7), CB(-3, 3, 2), AB(.7), OR(5, 4))), (.82, M.soma({**no}, CB(1), AB(.2))), (1, Z))
def vitoria(t): h = abs(S(t, 1)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .070 * h}, DZ('tras', 0, 5 * h - 7 * g, 4 * g), DZ('frente', 0, 3 * h - 4 * g, -4 * g), Q(-5 * h, 0, 6 * e), CB(-5 * h + 4 * g, 0, 6 * e), AB(.9 * g - .3 * h), OR(16 * h - 10 * g, 12 * h - 9 * g), FL(16 * h - 8 * g))
fim = M.soma({**no}, DZ('tras', 0, -7, 4), DZ('frente', 0, -3, 2), Q(0, 0, -3), CB(9, 7, -11), AB(1.2), OR(-26, -18), FL(-6))
queda = cena((0, Z), (.12, bate, 'bate'), (.30, M.soma({**no}, DZ('tras', 0, 2, -10), DZ('frente', 0, 1, -12), Q(2, 0, -6), CB(6, 0, -8), OR(-8, -6))), (.45, M.soma({**no}, DZ('tras', 0, 3, -2), Q(-1, 0, 6), CB(-6, 0, 8), OR(8, 6))), (.62, M.soma(fim, CB(4, 0, -3), DZ('tras', 0, -3, 0), OR(-8, -6)), 'cai'), (.71, M.soma(fim, CB(-3), DZ('tras', 0, 4, 0), OR(8, 6)), 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.6, andar=1.05, ataque=1.15, dano=1., vitoria=1.2, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: inspira, aperta a cauda contra o peito e afrouxa ao soltar o ar. reacao (cheiro familiar): ergue uma orelha sem desfazer o circulo
ap = M.soma(AB(2.6), DZ('tras', 0, -3, 10), DZ('frente', 0, 0, -6), CB(10, 5, 5), OR(-12, -9), FL(-9))
M.gesto('natural', 72, (7, M.soma(AB(-.6), DZ('tras', 0, 5, 0), CB(-4), OR(5, 4))), (14, M.soma(AB(-1.), DZ('tras', 0, 8, -2), DZ('frente', 0, 3, 3), CB(-6, 0, 0), OR(8, 6), FL(8))), (30, ap), (40, M.soma(ap, AB(.3), CB(2, 3, 2))), (46, M.soma(ap, AB(.3), CB(2, 3, 2))), (58, M.soma(AB(-.9), DZ('tras', 0, -4, -3), CB(3, 1, 1), OR(-3, -2), FL(10))), (66, M.soma(AB(-.4), CB(1))))
M.gesto('reacao', 36, (4, M.soma(CB(-3, 4, 0), OR(10, 0)), 'bate'), (10, M.soma(CB(-5, 9, 4), OR(26, -3, 4), DZ('frente', 0, 2, 3))), (16, M.soma(CB(-6, 11, 6), OR(30, -4, 6), DZ('frente', 0, 3, 5), FL(6))), (20, M.soma(CB(-4, 11, 6), OR(22, -4, 2), DZ('frente', 0, 2, 5), FL(3))), (24, M.soma(CB(-6, 11, 6), OR(29, -4, 6), DZ('frente', 0, 3, 5), FL(6))), (31, M.soma(CB(1, 4, 2), OR(6, -1), AB(.4))))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'fitico', 77, 256, 41, 40, 12, volta='4bd2b9', iris=AMF, grosso=.040, z1=260, sobe=1.6, malha=(15, 11))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.05, bravo=dict(bravo=.75), desconfiado=dict(bravo=.4)), folga=2))
