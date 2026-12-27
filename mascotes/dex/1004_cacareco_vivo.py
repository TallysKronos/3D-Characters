"""1004 Cacareco, adulto: caranguejo-cofre de cupula roxa cheia de argolas, que mostra o tesouro pela fresta e segura uma chave de ouro. Negociante. Boca fechada. Numero provisorio.
O volume mora em cacareco_corpo.py; cores, olho e gestos da familia em cofre_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cofre_vivo import *
import cacareco_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Cacareco', (1024, 1024), 15000, min_tri=300)
Q0, V0 = mc.no(-46, 58)[0], mc.no(-66, 58)[0]
for n_, pai, c, d in (('quadril', None, (0, 384, -10), 0), ('cabeca', 'quadril', (0, 356, 60), 0), ('tampa', 'quadril', (0, 312, -176), 0), ('panoc', 'tampa', tuple(mc.no(-46, 80)[0]), 0), ('panov', 'tampa', tuple(mc.no(-66, 80)[0]), 0), ('solta', 'quadril', (-62, 270, 118), 0), ('pendulo', 'quadril', (0, 440, 0), 0), ('mao', 'quadril', (72, 374, 66), 0), ('chave', 'mao', (159, 398, 114), 0), ('coxaf_D', 'quadril', (-70, 372, 74), 0), ('pef_D', 'coxaf_D', (-176, 410, 208), 0), ('coxal', 'quadril', (92, 374, 0), 1), ('pel', 'coxal', (218, 406, -60), 1), ('coxam', 'quadril', (82, 378, -52), 1), ('pem', 'coxam', (190, 420, -127), 1), ('coxat', 'quadril', (50, 382, -76), 1), ('pet', 'coxat', (95, 426, -170), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
up, fr = mc.UP * [1, -1, 1], mc.FR * [1, -1, 1]; c0 = A.p(*mc.C0)
def cupula_(t):
    q = (np.stack([t.x, t.y, t.z], -1) - c0) / K; h, x, y = q @ up, q[..., 0] / mc.RX, (q @ fr) / mc.RZ; r = np.hypot(x, y); g = np.degrees(np.arctan2(x, y)); f = np.degrees(np.arctan2(r, np.maximum(h, 0) / mc.HT)); t.cor(RX_); t.cor(RXE, t.n[..., 1] < -.30); t.cor(RXL, (np.hypot((abs(g) - 24) / 9, (f - 38) / 4) < 1))
    larg = np.maximum(r, .12) * mc.RX * np.pi / 180
    for G, w in ((42, 8), (98, 7), (142, 7), (180, 10)): d = np.minimum(abs(abs(g) - G), abs(360 - abs(g) - G)) * larg; t.cor(FC, (d < w + 2.4) & (f > 12)); t.cor(VR, (d < w) & (f > 12))
    for F, w in ((36, 1.7), (60, 1.9)): d = abs(f - F); t.cor(FC, d < w + .7); t.cor(VR, d < w)
    for G in (42, 180):
        for F in (36, 60): d = np.hypot(np.minimum(abs(abs(g) - G), abs(360 - abs(g) - G)) * larg, (f - F) * 3.3); t.cor(FC, d < 15); t.cor(c1('ff8a2c') if G == 42 else DO, d < 12.5)
    for G, F in ((70, 74), (118, 72), (160, 74), (160, 48), (14, 26)): u, w = (abs(g) - G) * larg, (f - F) * 3.3; t.cor(RXE, (abs(u + w * .6) < 2.2 * np.clip(1.2 - abs(w) / 11, 0, 1)))
    bar = (h < 30); t.cor(FC, abs(h - 30) < 1.6); t.cor(RX_, bar & (h < 28.6)); t.cor(RXE, bar & (h < 12)); d = np.hypot(((g / 24) % 1 - .5) * 24 * mc.RX * np.pi / 180, h - 15); t.cor(DOE, d < 6.4); t.cor(DO, d < 4.6); t.cor(DO, h < 1); t.cor(DOE, (h < -8)); t.cor(RXF, h < -13.5); return t.img
def bacia_(t):
    a, Y, z = P_(A, t); t.cor(RXE); t.cor(RXF, (Y > 420) | (t.n[..., 1] < -.35)); [t.cor(PT, abs(Y - y) < 1.5) for y in (376, 400, 422)]; b = (Y < 317); t.cor(RX_, b); t.cor(DOE, b & (Y < 288)); t.cor(RXE, b & (Y > 308)); g = np.degrees(np.arctan2(a, z - 15)); d = np.hypot(((g / 22 + .5) % 1 - .5) * 22 * 2.9, Y - 299); t.cor(DOE, b & (d < 6)); t.cor(DO, b & (d < 4.2)); return t.img
def moeda_(t): t.cor(DO); t.cor(DOE, (t.v < .55)); t.cor(DOL, (t.v > .74) & (t.v < .86)); return t.img
def ouro_(t): a, Y, z = P_(A, t); r = (z // 24) % 2; u = np.hypot(((a / 34 + r * .5) % 1 - .5) * 34, (z % 24) - 6); t.cor(DOE); t.cor(DO, u < 14.5); return t.img
def pano_(c, e, L=()):
    def f(t): t.cor(c); t.cor(e, (t.u > .25) & (t.u < .48)); a, Y, z = P_(A, t); [t.cor(FC if c is VR else RX_, np.hypot((a - x) / 3.4, (Y - y) / 7) < 1) for x, y in L]; return t.img
    return f
def cara_(t): a, Y, z = P_(A, t); t.cor(VR); t.cor(VRE, (Y > 376) | (Y < 318) | (t.n[..., 1] < -.55)); return t.img
c, _ = mc.no(0, 72, 6); escudo_ = placa_(A, 0, c[1] - 9, 12, 68, (), 4, (c[1] - 2, 30))
def chapa_c(t):
    a, Y, z = P_(A, t); t.cor(DO); t.cor(DOE, (t.n[..., 1] < -.35) | (abs(a) > 47)); [t.cor(q, np.hypot(abs(a) - 41, abs(Y - c[1]) - 34) < r) for q, r in ((DOE, 7), (DOL, 4.4))]; return t.img
CV, pt_ = u1('chave', ouro__, .8), pata_(.58, .055, 2, (.16, .27)); T_ = lambda f, d=.7: u1('tampa', f, d)
FO = dict(buraco=u1('tampa', buraco_, .5), cupula=T_(cupula_, 1.3), forro=T_(liso(c1('4a1c40'), RXF, -.99), .5), argola=T_(ouro__, .6), borla0=T_(verm_, .6), borla1=T_(verm_, .6), borla2=T_(verm_, .6), borla3=T_(verm_, .6), alca=T_(roxo_, .8), pealca=T_(ouro__, .6), pino=T_(verm_, .6), chapa=T_(chapa_c, 1.), escudo=T_(escudo_, 2.4), trinco=T_(ouro__, .6), panoc=u1('panoc', pano_(CM, CME, [(-128, 220), (-140, 250)]), .8), panov=u1('panov', pano_(VR, VRE, [(-172, 250), (-176, 290)]), .8), bacia=u1('quadril', bacia_, 1.), ouro=u1('quadril', ouro_, .8), moeda=u1('quadril', moeda_, .6), solta=u1('solta', moeda_, .6), bico=u1('quadril', ouro__, .7), pendulo=u1('pendulo', verm_, .5), cara=u1('cabeca', boca_(A, cara_, [(0, 374), (14, 374), (27, 379)], 1.6), 1.9), mao=u1('mao', pata_(1.2, .0, 3, (.30, .52)), .8), pulso=u1('chave', verm_, .7), pataf=(('coxaf_D', 'pef_D'), (.46,), pt_, 1.), patal=(('coxal', 'pel'), (.45,), pt_, .9), patam=(('coxam', 'pem'), (.45,), pt_, .8), patat=(('coxat', 'pet'), (.45,), pt_, .8), volta=CV, haste=CV, aroc=CV, dente=CV)
A.monta(m, mc.TRI, None, {}, FO)
M = Caranguejo(m, ['f_D', 'l_E', 'l_D', 'm_E', 'm_D', 't_E', 't_D'], {'f_D': 0, 'l_E': .04, 'm_D': .08, 't_E': .12, 'l_D': .5, 'm_E': .55, 't_D': .60}, .24, lambda t, f: {'tampa': (-1.4 * f * max(0, S(t, 1, -.1)), 0, 0), 'panoc': (3 * f * S(t, 1, -.2), 0, 1.5 * f * S(t, 1, -.25)), 'panov': (3 * f * S(t, 1, -.3), 0, 2 * f * S(t, 1, -.3)), 'pendulo': (4 * f * S(t, 1, -.2), 0, 4 * f * S(t, 1, -.1)), 'mao': (1.2 * f * S(t, 1, .2), 0, 0), 'chave': (0, 0, 1.2 * f * S(t, 1, -.1))})
def G_(tp=0., s=(0, 0, 0), mao=(0, 0, 0), ch=(0, 0, 0), cab=(0, 0, 0), pano=0.): return {'tampa': (-tp, 0, 0), '@~mao': (*s, 0, 1), 'mao': mao, 'chave': ch, 'cabeca': cab, 'panoc': (pano, 0, 0), 'panov': (pano * 1.2, 0, 0)}
def golpe(Z):                                                              # ergue a pinca grande e crava, com a cupula batendo junto
    arma = {**M.no, '@f_D': (-.04, .62, .02, -34, 1), 'pos': (0, .02, -.18), 'quadril': (-9, 12, 3), **G_(16, (.02, .03, -.04), (-8, 0, 0), pano=14)}; crava = {**M.no, '@f_D': (.16, 0, .42, 6, 1), 'pos': (0, -.06, .26), 'quadril': (9, -10, -3), **G_(-9, (.03, .02, -.03), (6, 0, 0), pano=-10)}
    return cena((0, Z), (.26, arma), (.40, {**arma, '@f_D': (-.04, .68, .0, -38, 1), 'quadril': (-11, 14, 3)}), (.54, crava, 'bate'), (.66, {**crava, 'pos': (0, -.09, .25), **G_(3, (.03, .02, -.03), (4, 0, 0), pano=8)}), (.78, {**M.no, '@f_D': (.06, .16, .20, 0, 1), 'pos': (0, -.02, .10), **G_()}), (.90, {**M.no, 'pos': (0, -.03, .02), **G_()}), (1, Z))
M.clipes(dict(espera=3.2, andar=1.05, ataque=1.45, dano=1.05, vitoria=1.7, queda=2.3), golpe, .42, vit=lambda t, h, g: G_(17 * h - 5 * g, (.02, .16 * h, .04), (-12 * h, 0, 0), (0, 0, 9 * S(t)), pano=12 * h), fim=G_(-10, (.05, -.05, .05), (10, 0, 0), (8, 0, -16), (5, 8, 5)), dor=G_(14, (0, .06, 0), (-8, 0, 0), pano=14))
# natural: mostra uma parte do tesouro, pesa uma moeda na pinca e torna a trancar. reacao (visitante proximo): estende a chave como oferta e a retira
def pesa(y, x=0.): return {'@f_D': (-.02, 1.02 + y, -.40, -30, 1), '@~solta': (SX + x, SY + y, SZ, 0, 1), 'solta': (82, 0, 8), 'pos': (.03, -.02, 0), **G_(13, cab=(-6, -14, 3))}
SX, SY, SZ = -.50, .36, .64
pega = {'@f_D': (.38, .95, -.66, -30, 1), 'pos': (.03, -.03, .02), **G_(15, cab=(-3, -8, 0))}
M.gesto('natural', 120, (12, {'pos': (0, -.04, 0), **G_(3)}), (24, {'pos': (0, .02, 0), **G_(17, cab=(-3, 0, 0), pano=8)}), (36, {'@f_D': (.12, .86, -.30, -28, 1), 'pos': (.03, -.01, 0), **G_(17, cab=(-3, -8, 0))}), (46, pega), (56, pesa(.03)), (62, pesa(-.05)), (67, pesa(.02)), (73, pesa(.02)), (84, {**pega, 'solta': (0, 0, 0)}), (94, {'@f_D': (.06, .30, .10, -8, 1), **G_(10)}), (103, {'pos': (0, -.07, 0), 'quadril': (2, 0, 0), **G_(-12, pano=-8)}, 'bate'), (110, {'pos': (0, -.04, 0), **G_(-9, (0, .02, 0), ch=(0, 0, 8))}))
oferta = {'pos': (0, -.05, .10), 'quadril': (6, -6, 0), **G_(4, (-.05, .16, .34), (-10, 0, 0), (0, 0, 14), (4, -4, 0))}
M.gesto('reacao', 60, (4, {**G_(3, cab=(-4, 7, 0))}), (14, {'pos': (0, -.02, .05), 'quadril': (3, -3, 0), **G_(4, (-.02, .09, .18), (-5, 0, 0), (0, 0, 7))}), (27, oferta), (34, {**oferta, 'cabeca': (6, 2, 5)}), (43, {'pos': (0, .01, -.05), 'quadril': (-4, 9, 0), **G_(2, (.06, .05, -.06), (0, 0, 0), (0, 0, -8), (-2, -6, 7))}), (51, {'quadril': (-2, 5, 0), **G_(1, (.03, .02, -.03), cab=(0, -3, 4))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_a(m, A, 'cacareco', 34, 346, 28, 11.5, 30, longe=6.)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_a(.85, 1.7), folga=2))
