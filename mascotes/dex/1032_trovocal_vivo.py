"""1032 Trovocal, adulto: sapo enorme de roxo camuflado, com duas cornetas de flor que saem das bochechas por um aro de ouro. Pesado e solene: move as cornetas, quase nao move o corpo. Boca pequena, pintada. Numero provisorio.
O volume mora em trovocal_corpo.py; cores, olho e movimento da familia em fole_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fole_vivo import *
import trovocal_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); CS_ = lambda t: tuple(mc.eixo_c(mc.C0, mc.N0, mc.C1, mc.N1, t)[0])
m = Mascote('Trovocal', (1024, 1024), 20000, min_tri=300)
patas_(m, quadril=p(0, 360, -130), tronco=p(0, 320, 10), cabeca=p(0, 176, 60), braco=p(146, 286, 80), antebraco=p(140, 360, 122), mao=p(112, 452, 190), coxa=p(178, 330, -120), canela=p(196, 420, -160), pe=p(200, 460, -96))
for n_, pai, c, d in (('corn', 'cabeca', CS_(.05), 1), ('sino', 'corn', CS_(.50), 1), ('papo', 'tronco', (0, 270, 170), 0), ('base', 'tronco', (0, 476, 0), 0), ('laco', 'papo', (64, 252, 232), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return 'tronco'
    if parte == 'maos': return 'pe' if z < 60 else 'mao'
    return nome if nome in ('coxa', 'canela') else 'braco' if Y < 350 else 'antebraco'
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); q = Y + 10 * np.cos(np.where(b > 150, z / 34. + 2.2, b / 30.)) * np.clip((150 - z) / 60, 0, 1) - .22 * np.maximum(-z - 40, 0); t.cor(RO2); s = t.n[..., 1] < -.35; h = 23 * np.sqrt(np.clip((66 - z) / 46, 0, 1)); e = (abs(q - 180) < h) | (q > 268 + 40 * np.clip((z - 30) / 60, 0, 1)); t.cor(NT, e); t.cor(NTE, e & (Y > 430 - .0009 * b ** 2) | e & s); t.cor(RO2E, ~e & s)
    c = (z > 60) & poli(b, Y, [(-1, 170), (0, 170), (14, 196), (34, 226), (44, 262), (70, 318), (108, 388), (112, 424), (92, 489), (-1, 489)]); t.cor(CM, c); t.cor(CME, c & (Y > 386 + .10 * b - 13 * np.maximum(0, 1 - abs(b - 40) / 40))); t.cor(CME, c & (abs(Y - 226 - .5 * b) < 1.4) & (b < 34)); t.cor(CML, c & (b < 1.3) & (Y > 176)); f = z > 150
    t.cor(LIN, f & (np.hypot(b / 12.5, (Y - 140) / 17.5) < 1)); t.cor(BO, f & (np.hypot(b / 10, (Y - 140) / 15) < 1)); t.cor(LI_, f & (np.hypot(b / 10, (Y - 140) / 15) < 1) & (np.hypot(b / 7.5, (Y - 149) / 9.5) < 1)); junta(t, a, Y, z, (184, 380, -142), (86, 102, 114)); return t.img
def pernas_(t):
    a, Y, z = P_(A, t); b = abs(a); c = t.eh('coxa'); s = t.n[..., 1] < -.35; q = Y + 11 * np.cos((z - .5 * b) / 30. + .6); e = np.where(c, (q > 372), (np.hypot((z - 74) / 34, (Y - 296) / 40) < 1) | (np.hypot((b - 186) / 26, (Y - 356) / 34) < 1) | (z < 92) & (Y > 330)); t.cor(RO2); t.cor(RO2E, s); t.cor(NT, e); t.cor(NTE, e & s); return t.img
FO = dict(corneta=(('corn', 'sino'), (.42,), flor_(10), .9), funil=(('sino', 'corn'), (.62,), flor_(10, True), 1.5), labio=u1('sino', labio_, .9), aro=u1('corn', aro_t, .8), laco=u1('laco', ouro_s, .9), lacon=u1('laco', ouro_s, .7), borla=u1('laco', borla_t, .8), cordao=u1('laco', ouro_s, .5))
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, 1.2), pernas=(pernas_, .8), maos=(pata_t(PT, PTE, RSL), 1.)), FO)
pesap(m, A, PL, 'corpo', ('tronco', 'cabeca', 'quadril', 'papo', 'base'), lambda a, Y, z: (lambda c, g, q, b: [c, (1 - c) * (1 - g) * q * (1 - b), (1 - c) * g * (1 - b), b])(suave_((196 - Y) / 60) * suave_((z + 70) / 130), .90 * mancha(a, Y, z, (0, 282, 200), (92, 96, 90)), suave_((-z + 10) / 200), suave_((Y - 375) / 90)))
CO = lambda x=0, y=0, z=0, s=0: {**par_('corn', x, y, z), **par_('sino', x * .5 + s, y * .5, z * .4)}; so = lambda e, x=0, y=0, z=0: {'corn_' + e: (x, y if e == 'E' else -y, z if e == 'E' else -z), 'sino_' + e: (x * .5, y * .5 if e == 'E' else -y * .5, 0)}; LA = lambda x=0, z=0: par_('laco', x, 0, z)
def golpe(Z, pn, P):                                                       # recolhe o corpo e as cornetas, planta as maos e solta a nota grave de frente
    puxa = {**P((.06, 0, .06, 0), None, (.05, 0, .04, 0)), 'pos': (0, 0, -.16), 'baixa': .06, 'quadril': (-5, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-8, 0, 0), **CO(-10, 20, 6), **LA(-10)}
    urra = {**P((.08, 0, .30, 0), (.08, 0, .30, 0), (.04, 0, -.12, 8)), 'pos': (0, 0, .20), 'baixa': .17, 'quadril': (3, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (3, 0, 0), **CO(5, -11, -4), **LA(16)}
    treme = [(.55 + .033 * i, {**urra, **CO(5 + 1.8 * (-1) ** i, -11 + 1.5 * (-1) ** i, -4), **LA(16 + 5 * (-1) ** i)}, 'reto') for i in range(6)]
    return cena((0, Z), (.26, puxa), (.40, {**puxa, 'pos': (0, 0, -.20), 'tronco': (-8, 0, 0), **CO(-13, 24, 8)}), (.51, urra, 'bate'), *treme, (.88, {**Z, 'baixa': .08, **CO(-2, 4, 0), **LA(-4)}), (1, Z))
Q = Quatro(m, 20, {'corn': (1.6, 2.2, 1.2), 'sino': (1.2, 1.4, 0), 'laco': (4, 0, 3)}, dict(espera=3.8, andar=1.5, ataque=1.9, dano=1.1, vitoria=1.9, queda=2.6), nuca=.35, marcha='passo', cenas=dict(ataque=golpe, queda=lambda Z, pn, P: murcha(Z, P, pn.L, .22, .62, 13, 6, **LA(12))), extra=dict(queda=lambda f: {k: tuple(x * float(np.interp(f, (.28, .56, .64, 1), (0, 1, .86, 1))) for x in v) for k, v in CO(4, 12, 10).items()}))
# natural: abre o peito, aponta as cornetas para lados opostos e sustenta uma nota grave. reacao (eco longe): vira uma corneta para ouvir e responde com a outra
peito = {'baixa': -.02, 'quadril': (-3, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-6, 0, 0)}; nota = {'baixa': .02, 'quadril': (-2, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-5, 0, 0), **CO(-6, 27, 3)}
Q.gesto('natural', 120, (10, {'baixa': .09, 'tronco': (3, 0, 0), 'cabeca': (4, 0, 0), **CO(0, -4, -2)}), (24, {**peito, **CO(-4, 5, 1), **LA(-6)}), (38, {**peito, **CO(-5, 14, 2), **LA(-7)}), (50, nota), *[(56 + 4 * i, {**nota, **CO(-6 + 1.5 * (-1) ** i, 28 + 1.2 * (-1) ** i, 3), **LA(3 * (-1) ** i)}, 'reto') for i in range(9)], (100, {'baixa': .10, 'tronco': (2, 0, 0), 'cabeca': (3, 0, 0), **CO(0, 6, 0), **LA(6)}), (110, {'baixa': .04, **CO(1, -2, 0), **LA(-3)}))
ouve = {'tronco': (0, 5, 0), 'cabeca': (-2, 16, 6), **so('E', -8, 30, 6), **so('D', 6, -8, -4)}
Q.gesto('reacao', 60, (4, {'cabeca': (-4, 4, 0), **so('E', -5, 8, 2)}, 'bate'), (13, {'tronco': (0, 3, 0), 'cabeca': (-2, 11, 4), **so('E', -8, 22, 5), **so('D', 4, -4, -2)}), (24, ouve), (29, {**ouve, 'cabeca': (-3, 17, 7), **so('E', -10, 32, 7)}), (36, {'tronco': (-3, -1, 0), 'cabeca': (-5, 0, 0), **so('E', 0, 12, 2), **so('D', -9, 10, 4)}), (42, {'baixa': .10, 'tronco': (3, -5, 0), 'cabeca': (1, -12, -3), **so('E', 2, 4, 0), **so('D', 4, 16, 0)}, 'bate'), (47, {'baixa': .08, 'tronco': (2, -5, 0), 'cabeca': (0, -11, -3), **so('E', 2, 3, 0), **so('D', 1, 18, 0)}), (54, {'cabeca': (0, -3, -1), **so('D', 0, 5, 0)}))
nz = uni(V(*mc.N1)) * [1, -1, 1]; CH = [('papo', (0, .03, .24), 0), ('sino', tuple(nz * .13), .02), ('corn', tuple(nz * .05), .0)]
infla(m, CH, espera=lambda t: .22 * S(t), andar=lambda t: .20 * S(t, 2), vitoria=lambda t: .5 - .5 * np.cos(4 * np.pi * t), ataque=chaves((0, 0), (.26, .8), (.40, 1.0), (.51, -.4), (.60, .5), (.72, .2), (.88, 0), (1, 0)), dano=chaves((0, 0), (.13, -.6), (.40, .4), (.64, -.1), (1, 0)), queda=chaves((0, 0), (.10, -.4), (.30, .3), (.52, -.7), (.62, -.4), (1, -.6)),
      natural=chaves((0, 0), (.08, -.3), (.20, .7), (.32, 1.0), (.42, .85), (.56, .95), (.70, .75), (.83, -.25), (.92, .05), (1, 0)), reacao=chaves((0, 0), (.07, .1), (.24, .25), (.45, .35), (.60, .85), (.70, -.35), (.80, .1), (.90, 0), (1, 0)))
erguidas(m); assoalho(m, gira=0); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'trovocal', 44, 107, 29, 14, 2, volta='aa79ca', z1=320, grosso=.052, sobe=3.2, malha=(13, 9))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.), folga=2))
