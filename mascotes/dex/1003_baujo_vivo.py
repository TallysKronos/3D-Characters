"""1003 Baujo, jovem: caranguejo que carrega um bau roxo de cintas douradas, com alca de mala, argolas e uma chavinha na pinca. Colecionador. Boca fechada. Numero provisorio.
O volume mora em baujo_corpo.py; cores, olho e gestos da familia em cofre_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cofre_vivo import *
import baujo_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Baujo', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 380, -10), 0), ('cabeca', 'quadril', (0, 340, 60), 0), ('caixa', 'quadril', (0, 312, -10), 0), ('tampa', 'caixa', (0, 226, -152), 0), ('alca', 'tampa', (0, 102, -8), 0), ('argola', 'caixa', (198, 230, -14), 1), ('tira', 'caixa', (-186, 206, 34), 0), ('mao', 'quadril', (108, 372, 70), 0), ('polegar', 'mao', (144, 354, 130), 0), ('chave', 'mao', (118, 420, 134), 0), ('coxaf_D', 'quadril', (-72, 372, 60), 0), ('pef_D', 'coxaf_D', (-164, 416, 130), 0), ('coxal', 'quadril', (104, 370, -4), 1), ('pel', 'coxal', (228, 430, -12), 1), ('coxam', 'quadril', (90, 374, -60), 1), ('pem', 'coxam', (190, 434, -111), 1), ('coxat', 'quadril', (56, 376, -90), 1), ('pet', 'coxat', (117, 436, -171), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def tampa_(t):
    a, Y, z = P_(A, t); t.cor(RX_); t.cor(RXE, (Y > 176) | (abs(a) > 146) & (Y > 172)); fx = (abs(z + 14) < 19) & (abs(a) > 153); t.cor(FC, (abs(z + 14) < 21.5) & (abs(a) > 153)); t.cor(DO, fx); t.cor(DOE, fx & (z > -1)); d = np.hypot((abs(a) - 72) / 24, (Y - 128 + (z - 110) * 0) / 9); t.cor(RXL, (d < 1) & (z > 60)); t.cor(RXL, (np.hypot((abs(a) - 72) / 24, (Y - 128) / 9) < 1) & (z < -60)); t.cor(RXF, t.n[..., 1] < -.55); return t.img
def caixa_(t):
    a, Y, z = P_(A, t); t.cor(RX_); t.cor(RXE, Y > np.interp(z, [-148, 174], [296, 252])); fx = (abs(z + 14) < 19) & (abs(a) > 172); t.cor(FC, (abs(z + 14) < 21.5) & (abs(a) > 172)); t.cor(DO, fx); t.cor(DOE, fx & (z > -1)); t.cor(FC, t.n[..., 1] < -.6); s = (t.n[..., 1] > .6); t.cor(c1('4a2040'), s); q = s & (abs(a) < 160) & (z < 134) & (z > -132); r = (z // 26) % 2; u = np.hypot(((a / 32 + r * .5) % 1 - .5) * 32, (z % 26) - 13); t.cor(DOE, q); t.cor(DO, q & (u < 14)); t.cor(DOL, q & (u < 14) & (u > 9.5) & (((a / 32 + r * .5) % 1) < .5)); return t.img
def alca_(t): a, Y, z = P_(A, t); t.cor(RX_); t.cor(RXE, t.n[..., 1] < -.2); t.cor(RXL, (t.n[..., 1] > .85) & (abs(a) < 58)); t.cor(DO, (np.hypot(abs(a) - 85, Y - 58) < 6.5) & (abs(t.n[..., 2]) > .5)); return t.img
def reb_(L, rr=4.6, base=None):
    def f(t):
        a, Y, z = P_(A, t); t.cor(DO); t.cor(DOE, t.n[..., 1] < -.25); t.cor(DOL, (t.n @ LUZ > .975))
        for x, y, zz in L: d = np.sqrt((abs(a) - x) ** 2 + (Y - y) ** 2 + (z - zz) ** 2); t.cor(DOE, d < rr * 1.7); t.cor(DOL, d < rr)
        return t.img
    return f
def tira_(t): t.cor(VR); t.cor(VRE, (t.u > .25) & (t.u < .5)); a, Y, z = P_(A, t); [t.cor(FC, np.hypot((a - x) / 4, (Y - y) / 7) < 1) for x, y in ((-197, 246), (-206, 290), (-213, 334))]; return t.img
def corpo_(t): a, Y, z = P_(A, t); t.cor(c1('c22c4a')); t.cor(VRE, (Y > 388) | (t.n[..., 1] < -.4)); [t.cor(FC, abs(Y - y) < 1.6) for y in (356, 388, 410)]; return t.img
def cara_(t): a, Y, z = P_(A, t); t.cor(VR); t.cor(VRE, (Y > 354) | (t.n[..., 1] < -.55)); return t.img
CV, pt_, F1 = u1('chave', ouro__, .8), pata_(.56, .05, 3, (.17, .28)), reb_([(0, 118, 118), (0, 150, 142), (134, 150, 142), (134, 118, 110), (0, 120, -90), (0, 160, -134), (134, 160, -134)])
FO = dict(buraco=u1('tampa', buraco_, .5), tampa=u1('tampa', tampa_, 1.), caixa=u1('caixa', caixa_, 1.), cinta=u1('tampa', F1, 1.), cintab=u1('caixa', reb_([(134, 226, 164), (134, 258, 174), (134, 250, -155), (134, 296, -155), (0, 250, -155), (0, 296, -155)]), 1.2), faixa=u1('caixa', reb_([(60, 198, 159), (134, 198, 159), (134, 226, -160), (0, 226, -160), (190, 200, 60), (190, 224, -90)]), 1.1), barra=u1('caixa', liso(DO, DOE, -.25, DOL, .975), .8), chapa=u1('tampa', placa_(A, 0, 180, 17, 86, (163, 229), 4.4, (196, 44)), 1.6), alca=u1('alca', alca_, .8), gancho=u1('caixa', ouro__, .6), argolaE=u1('argola_E', ouro__, .7), argolaD=u1('argola_D', ouro__, .7), tira=u1('tira', tira_, .9), corpo=u1('quadril', corpo_, .9), cara=u1('cabeca', boca_(A, cara_, [(0, 353), (10, 350), (22, 350)], 1.6), 1.9), ombro=u1('mao', verm_, .7), braco=u1('mao', verm_, .8), mao=u1('mao', pata_(.34, .04), .9), polegar=u1('polegar', pata_(.30, .0), .8), pataf=(('coxaf_D', 'pef_D'), (.45,), pt_, 1.), patal=(('coxal', 'pel'), (.45,), pt_, .9), patam=(('coxam', 'pem'), (.45,), pt_, .9), patat=(('coxat', 'pet'), (.45,), pt_, .8), volta=CV, haste=CV, aroc=CV, dente=CV)
A.monta(m, mc.TRI, None, {}, FO)
M = Caranguejo(m, ['f_D', 'l_E', 'l_D', 'm_E', 'm_D', 't_E', 't_D'], {'f_D': 0, 'l_E': .04, 'm_D': .08, 't_E': .12, 'l_D': .5, 'm_E': .55, 't_D': .60}, .16, lambda t, f: {'caixa': (.7 * f * S(t, 1, -.1), 0, .7 * f * S(t, 1, .1)), 'alca': (2.2 * f * S(t, 2, -.15), 0, 0), **lados('argola', (3 * f * S(t, 1, -.2), 0, 0)), 'tira': (4 * f * S(t, 1, -.25), 0, 2 * f * S(t, 1, -.2)), 'mao': (1.5 * f * S(t, 1, .2), 0, 0), 'polegar': (0, 0, -1.5 * f * max(0, S(t, 1, -.2)))})
def G_(tp=0., cx=(0, 0, 0), al=0., s=(0, 0, 0), mao=(0, 0, 0), ch=(0, 0, 0), po=0., cab=(0, 0, 0)): return {'tampa': (-tp, 0, 0), 'caixa': cx, 'alca': (al, 0, 0), '@~mao': (*s, 0, 1), 'mao': mao, 'chave': ch, 'polegar': (-po * .5, 0, -po), 'cabeca': cab}
def golpe(Z):                                                              # abre a tampa como boca e morde para a frente
    arma = {**M.no, 'pos': (0, -.05, -.16), 'quadril': (-9, 0, 0), **G_(38, (-6, 0, 0), 20, (0, .02, -.03))}; morde = {**M.no, '@f_D': (0, 0, .12, 0, 1), 'pos': (0, -.02, .24), 'quadril': (10, 0, 0), **G_(0, (9, 0, 0), -26, (.02, .04, .02), (-10, 0, 0))}
    return cena((0, Z), (.24, arma), (.38, {**arma, **G_(46, (-8, 0, 0), 24, (0, .02, -.03))}), (.50, {**morde, **G_(24, (8, 0, 0), 10, (.02, .04, .02))}), (.56, morde, 'bate'), (.66, {**morde, 'pos': (0, -.03, .22), **G_(7, (6, 0, 0), 12, (.01, .03, .02))}), (.73, {**morde, 'pos': (0, -.03, .20), **G_(0, (6, 0, 0), -6, (.01, .02, .01))}), (.88, {**M.no, 'pos': (0, -.02, .04), **G_()}), (1, Z))
M.clipes(dict(espera=2.8, andar=.9, ataque=1.25, dano=.95, vitoria=1.4, queda=2.), golpe, .45, vit=lambda t, h, g: G_(20 * h, (-3 * h, 0, 0), 22 * S(t, 2, -.1), (0, .06 * h, .02), (-14 * h, 0, 0), po=10 * h), fim=G_(8, (6, 0, 6), 34, (.03, -.05, .02), (8, 0, 0), po=6, cab=(5, 8, 5)), dor=G_(16, (-6, 0, 5), 26, (0, .04, 0)))
# natural: inclina o bau para contar pelo som, abre uma fresta e ajeita o conteudo. reacao (objeto brilhante): mede o achado com as pincas antes de abrir a tampa
soma_ = lambda z: {'pos': (.035 * np.sign(z), -.03, 0), 'quadril': (0, 0, -z * .35), **G_(0, (0, 0, -z), 8, cab=(-3, -8 * np.sign(z), z * .5))}
fresta = lambda x=0.: {'pos': (0, -.02, 0), 'quadril': (3, 0, 0), **G_(21, (2, 0, x), 10, (.01, .10, .05), (-16, 0, 0), po=8, cab=(-8, 0, 0))}
M.gesto('natural', 96, (9, soma_(4)), (19, soma_(9)), (25, soma_(8)), (33, soma_(-9)), (39, soma_(-8)), (46, {'pos': (0, .01, 0), **G_(4, al=-4, s=(0, .04, .02))}), (54, fresta()), (60, fresta()), (67, fresta(5)), (73, fresta(-5)), (79, fresta(3)), (86, {'pos': (0, -.05, 0), **G_(0, (3, 0, 0), -12)}, 'bate'))
mede = lambda po, z=0.: {'pos': (0, -.05, .06), 'quadril': (4, -5, 0), **G_(0, s=(-.03, .05, .15 + z), mao=(-14, -8, 0), po=po, cab=(3, -6, 0))}
M.gesto('reacao', 48, (4, {**G_(cab=(-4, 7, 0), al=6)}), (10, mede(22)), (16, mede(4, .02)), (22, mede(26, .02)), (27, mede(8)), (34, {'pos': (0, -.02, .02), **G_(27, (-2, 0, 0), 14, (0, .03, .03), cab=(-4, 0, 0))}), (40, {**G_(20, (-1, 0, 0), 6, (0, .02, .01))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_a(m, A, 'baujo', 41, 330, 31, 11.5, 30, longe=5.4)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_a(.85, 1.7), folga=2))
