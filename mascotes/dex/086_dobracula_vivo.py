"""086 Dobracula, adulto: lorde vampiro dobermann de papel dobrado, com capa, rede de cordao e espada na mao esquerda. Refeito do zero em 31/12/2026 pelas pranchas aprovadas.
O volume mora em dobracula_corpo.py; movimento em correio.py (pernas e bracos por IK). No jogo Godot quem anima e o motor de movimento; a primeira pose da espera e a base dele."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lacre_vivo import *
from batuque_vivo import olho_n, caras_n
import dobracula_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Dobracula', (2048, 2048), 30000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 332, 12), 0), ('tronco', 'quadril', (0, 288, 20), 0), ('pescoco', 'tronco', (0, 164, -12), 0), ('cabeca', 'pescoco', (0, 128, -16), 0), ('braco', 'tronco', mc.OM, 1), ('antebraco', 'braco', mc.CO, 1), ('mao', 'antebraco', mc.PU, 1), ('espada', 'mao_E', tuple(mc.MC), 0),
                      ('coxa', 'quadril', mc.QU, 1), ('canela', 'coxa', mc.JO, 1), ('pe', 'canela', mc.TO_, 1), ('orelha', 'cabeca', (16, 92, -10), 1), ('saiam', 'quadril', (0, 312, 56), 0), ('saiaf', 'quadril', (12, 314, 56), 1), ('saial', 'quadril', (30, 312, 36), 1), ('saiat', 'quadril', (14, 312, -10), 1), ('saiaw', 'quadril', (0, 312, -12), 0),
                      ('capa1', 'tronco', (0, 182, -56), 0), ('capa2', 'capa1', (0, 390, -124), 0), ('lado1', 'tronco', (62, 188, -42), 1), ('lado2', 'lado1', (116, 390, -80), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
for n_, pai, c in (('fita1', 'braco_D', (-138, 190, -36)), ('fita2', 'fita1', (-192, 142, -58)), ('laco1', 'braco_D', (-138, 196, -36)), ('laco2', 'laco1', (-196, 208, -60))): m.osso(n_, pai, p(*c))
CR, PT, PC, LJ, NO_, VI = C2_ = [(c1(a), c1(b)) for a, b in (('ffeed4', 'eebd98'), ('3b3546', '221d2b'), ('564c70', '332b47'), ('ff9f1c', 'd96a0c'), ('473d62', '2d2540'), ('a3173b', '610a22'))]; VF = c1('3e0416'); RI, RIE = c1('f3b98c'), c1('dd9466'); CB2_ = (c1('7b3a24'), c1('4d2016'))
creme_, preto_, ouro_, vinho_ = tom(CR, .42), tom(PT, .40), tom(LJ, .34), tom(VI, .42)
def risco(t, x, w, onde): t.cor(RI, onde & (abs(x) < w))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .44; f = z > 8; duo(t, t.v > -9, PT, s)
    t.cor(c1('4b4459'), (t.n @ uni(V(-.35, .55, .76)) > .93) & (Y < 480) & ~t.eh('dedo'))                 # um plano claro no musculo
    lado = (b > 30) & (b < 66) & (Y < 280) & t.eh('tronco', 'dorsal', 'peitoral') & (z < 34); duo(t, lado & poli(z, Y, [(20, 206), (26, 222), (10, 228), (-2, 262), (-14, 244), (-6, 226), (2, 214)]), CR, s)
    co = t.eh('coxa') & (Y > 405); duo(t, co & (z > 2) & poli(b, Y, [(44, 412), (80, 448), (84, 470), (38, 468), (50, 442)]), CR, s)
    ca = t.eh('canela'); g = np.arctan2(b - np.interp(Y, (480, 522, 585, 650), (64, 73, 85, 96)), z - np.interp(Y, (480, 522, 585), (14, 0, -4))); ag = abs(g); duo(t, ca & (Y > 500) & (Y < 590) & (ag > np.interp(Y, (500, 530, 575), (.30, .55, 1.5))), CR, s); duo(t, ca & (Y > 488) & (Y < 528) & (ag < np.interp(Y, (488, 528), (.42, .02))), VI, s)
    duo(t, t.eh('calcanhar', 'pe', 'canela') & (Y > 672) & (z < 4 - .8 * (700 - Y)), CR, s); duo(t, (Y > 694) & t.eh('pe', 'dedo', 'calcanhar'), PT, t.v > -9)
    duo(t, t.eh('pescoco', 'tronco') & (Y > 146) & (Y < 186) & (z > 0) & poli(b, Y, [(14, 166), (27, 149), (32, 164), (20, 176)]), CR, s)
    for y in (252, 266, 280): t.cor(PT[1], t.eh('tronco') & (z > 20) & (b > 10) & (abs(Y - y - .28 * (b - 20)) < 1.1) & (b < 34))
    return t.img
def cab_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; duo(t, t.v > -9, PT, s)
    fo = (z > 2) & ((Y > np.interp(z, (4, 20, 30, 44, 60), (107, 107.5, 109, 113.5, 117))) | (t.n[..., 1] < -.2) & (Y > 112)); duo(t, fo & ~t.eh('nuca'), CR, t.n[..., 1] < -.50)
    t.cor(PT[0], (z > 14) & (b < np.interp(z, (16, 30, 46, 58), (11, 6.5, 4.5, 4))) & (t.n[..., 1] > .2)); duo(t, t.eh('maca', 'cranio', 'focinho') & poli(z, Y, [(6, 106), (-8, 110), (-9, 124), (2, 132), (7, 118)]) & (b > 12), CR, s)
    t.cor(RIE, (z > 12) & (abs(Y - np.interp(z, (10, 26, 44, 60), (126, 124.5, 125.2, 125))) < .75) & (b > 1.5)); t.cor(PT[1], (z > 50) & (b < .8) & (Y > 120) & (Y < 126))
    cl = (z > 2) & poli(b, Y, [(6, 96.5), (14, 91), (25, 87.5), (23, 92), (15, 95)]) & (t.n[..., 2] > -.2); t.cor(CR[0], cl)
    if not rv.LIMPA: pass
    t.cor(c1('15111c'), (z > 3 + .9 * abs(Y - 99)) & poli(b, Y, [(4, 100), (9, 96.5), (24, 95), (27, 99), (21, 106), (10, 106)])); return t.img
def orelha_t(t, lado=1):
    q = (t.u if lado > 0 else 1 - t.u) * 12; duo(t, t.v > -1, NO_, t.n @ SD > .30); f = q < 3; duo(t, f, CR, (q < 1.5 - 1.6 * abs(t.v - .32) / .30) & (abs(t.v - .32) < .28)); t.cor(LJ[0], f & (q > 2.55 - .15 * (t.v > .9))); risco(t, q - 1.5 - .5 * (t.v - .3), .045, f & (t.v > .1) & (t.v < .9)); return t.img
def casca_t(C, D, fu=None):
    """Placa de papel: face de fora C, avesso D, com vincos fu(t, a, Y, z)."""
    def f(t):
        a, Y, z = P_(A, t); o = t.v < .5; s = t.n @ SD > .46; duo(t, o, C, s); duo(t, ~o, D, s)
        if fu: fu(t, a, Y, z, o & (t.v > .01))
        return t.img
    return f
def vinco(*L):
    """Quinas de papel: linha fina e, de um lado dela, uma faceta mais escura."""
    def f(t, a, Y, z, o):
        for u0, k, lado, v0, v1 in L:
            d = t.u - u0 - k * (t.v * 2 - .5); q = o & (t.v * 2 > v0) & (t.v * 2 < v1); risco(t, d, .006, q)
            if lado: t.cor(CR[1], q & (d * lado > .006) & (d * lado < .16 * (1 - abs(t.v * 2 - (v0 + v1) / 2) * 2 / (v1 - v0))))
    return f
def peito_f(t, a, Y, z, o): b = abs(a); risco(t, b, .7, o & (Y > 190)); risco(t, Y - 206 - .30 * (b - 20), .6, o & (b > 4)); t.cor(CR[1], o & (Y > 250 - .9 * b) & (Y < 262 - 1.7 * b)); risco(t, Y - 190 - .55 * b, .5, o & (b < 30))
def gola_t(t): o = t.v < .5; s = t.n @ SD > .52; fo = o; duo(t, fo, NO_, s | (abs(np.sin(2.5 * np.pi * t.u)) < .25)); duo(t, ~fo, VI, abs(np.sin(2.5 * np.pi * t.u)) < .35); t.cor(VF, ~fo & (t.v > .84)); return t.img
def capa_t(t):
    a, Y, z = P_(A, t); o = t.v < .5; q = t.u * 7; k = np.minimum(q % 1, 1 - q % 1); par = np.floor(q) % 2 == 0; duo(t, o, NO_, par & (Y > 250 + 60 * k)); duo(t, ~o, VI, par); t.cor(VF, ~o & ((Y < 300 + 90 * k) | par & (k < .18))); return t.img
def folha_t(C=CR, v1=2., beira=0):
    def f(t):
        q = np.sin(2 * np.pi * t.u); s = t.n @ SD > .58; duo(t, t.v > -1, C, s); dup = C is CR
        if dup: t.cor(RI, (abs(q) < .05) & (t.v > .12) & (t.v < .92)); t.cor(CR[1], (q > .10) & (q < .55) & (t.v > .55) & (t.v < .55 + .5 * q))
        if beira: duo(t, (q * beira > .86 - .25 * np.clip(t.v - .6, 0, 1)) & (t.v > .45), LJ, s)
        return t.img
    return f
def garra_t(t): duo(t, t.v > -1, CR, t.n @ SD > .30); duo(t, t.v < .10, PT, t.v > -1); return t.img
def cabo_t(t): q = (t.v * 9 + t.u * 2) % 1; r = (t.v * 9 - t.u * 2) % 1; duo(t, t.v > -1, CB2_, t.n @ SD > .4); t.cor(CB2_[1], (q < .16) | (r < .16)); return t.img
def lamina_t(t): w = abs(np.cos(2 * np.pi * t.u)); duo(t, t.v > -1, CR, np.sin(4 * np.pi * t.u) > 0); t.cor(LJ[0], (w < .22) & (t.v > .03)); return t.img
def fita_t_(t): s = t.n @ SD > .52; duo(t, t.v > -1, (CR[0], c1('d9c4cf')), s); duo(t, t.v > .70 - .12 * np.cos(2 * np.pi * t.u), LJ, s); return t.img
LO = vinco((.5, 0, 0, .1, .95), (.24, .05, 0, .2, .9)); bo = lambda o, f, d=1.: u1(o, f, d); cre, pla = casca_t(CR, PT), casca_t(CR, PT, LO)
FO = {'nariz': bo('cabeca', preto_, 1.6), 'tufo': bo('cabeca', preto_), 'bochecha': bo('cabeca', folha_t(), 1.6), 'presa': bo('cabeca', creme_, 1.4), 'orelhe': bo('orelha_E', orelha_t, 1.5), 'orelhd': bo('orelha_D', lambda t: orelha_t(t, -1), 1.5), 'dobra': bo('orelha_E', casca_t(LJ, LJ), 1.4),
      'garra': bo('pe', garra_t, 1.2), 'dedod': bo('mao_D', preto_), 'falange': bo('mao_D', creme_), 'falangee': bo('mao_E', creme_), 'dorso': bo('mao_D', folha_t()), 'dorsoe': bo('mao_E', folha_t()), 'punho': bo('mao_E', preto_),
      'cabo': bo('espada', cabo_t), 'ourof': bo('espada', ouro_), 'guarda': bo('espada', ouro_), 'gema': bo('espada', creme_), 'asag': bo('espada', creme_), 'asav': bo('espada', vinho_), 'lamina': bo('espada', lamina_t, 1.2),
      'peito': bo('tronco', casca_t(CR, PT, peito_f), 1.5), 'ourop': bo('tronco', ouro_), 'cordao': bo('tronco', ouro_), 'flor': bo('tronco', ouro_, 1.2), 'florm': bo('tronco', ouro_, 1.2), 'cordaob': (('tronco', 'braco'), (.35,), ouro_, 1.), 'ombra': bo('tronco', casca_t(CR, PT, vinco((.5, 0, 1, .05, 1), (.2, .04, 0, .1, 1), (.8, -.04, 0, .1, 1))), 1.2), 'ombrb': bo('braco', casca_t(CR, PT, vinco((.5, 0, -1, .3, 1), (.25, .03, 0, .3, 1))), 1.2), 'ombrc': bo('braco', casca_t(PT, PT)), 'ourobr': bo('braco', ouro_),
      'cotov': bo('antebraco', pla, 1.1), 'bracal': bo('antebraco', pla, 1.2), 'ouroa': bo('antebraco', ouro_), 'pulso': bo('antebraco', ouro_), 'cinto': bo('quadril', ouro_), 'lacoc': bo('quadril', folha_t()), 'lacop': bo('quadril', preto_), 'ouroc': bo('quadril', ouro_), 'florg': bo('quadril', ouro_, 1.3), 'florgm': bo('quadril', ouro_, 1.3),
      'saiam': bo('saiam', folha_t(), 1.3), 'saian': bo('saiam', preto_), 'ourom': bo('saiam', ouro_), 'saiaf': bo('saiaf', folha_t(beira=1), 1.3), 'saiav': bo('saiaf', vinho_), 'saial': bo('saial', folha_t(beira=-1), 1.3), 'saiab': bo('saial', folha_t(beira=1), 1.2), 'saiac': bo('saial', folha_t(), 1.2), 'saiat': bo('saiat', folha_t(beira=1), 1.1), 'saiau': bo('saiat', folha_t(beira=1), 1.1), 'saiaw': bo('saiaw', folha_t(), 1.1),
      'coxote': bo('coxa', pla, 1.1), 'joelho': bo('canela', casca_t(CR, PT, vinco((.5, 0, 1, 0, 1), (.25, .1, 0, .1, .9), (.75, -.1, 0, .1, .9))), 1.3), 'pant': bo('canela', pla, 1.1), 'torna': bo('canela', casca_t(CR, PT, vinco((.5, 0, 0, 0, 1))), 1.1), 'caneb': bo('canela', casca_t(CR, PT, vinco((.5, 0, 0, 0, 1), (.28, .1, 0, .5, 1))), 1.1), 'canet': bo('canela', pla), 'ourocn': bo('canela', ouro_), 'ouropt': bo('pe', ouro_),
      'gola': bo('tronco', gola_t, 1.1), 'ourogo': bo('tronco', ouro_), 'capa': bo('capa1', capa_t, 1.1), 'ourob': bo('capa2', ouro_, 1.01), 'ourol': bo('lado1', ouro_, 1.02), 'florf': bo('braco_D', ouro_), 'florfm': bo('braco_D', ouro_), 'cordaof': bo('braco_D', ouro_), 'fita': (('fita1', 'fita2'), (.42,), fita_t_, 1.1), 'laco': (('laco1', 'laco2'), (.42,), fita_t_, 1.1)}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca' if q[0] == 'cab' else 'tronco', dict(corpo=(corpo_t, 1.2), cab=(cab_t, 2.4)), FO); s_ = suave_
# ---------------- pesos da pele por lugar: transicao larga no ombro e no quadril, curta nas dobradicas
def seg(P, a, b): a, b = V(*a), V(*b); d = b - a; H = np.linalg.norm(d); d = d / H; t = (P - a) @ d; return t, H, np.linalg.norm(P - a - np.clip(t, 0, H)[..., None] * d, axis=-1)
def pc(a, Y, z):
    b = abs(a); P = np.stack([b, Y, z], -1); t1, H1, d1 = seg(P, mc.OM, mc.CO); t2, H2, d2 = seg(P, mc.CO, mc.PU); da = np.minimum(d1, d2) / 21; w = np.interp(Y, (140, 176, 200, 225, 260, 300, 340), (20, 40, 52, 50, 40, 36, 42)); dt = np.hypot(b / w, (z - 8) / 42)
    br = s_((dt - da) * .85 + .42) * (Y < 400) * (b > 30); an = s_(t2 / 16 + .5) * (b > 92); ma = s_((t2 - H2) / 12 + .5) * (b > 150); no = (1 - br)
    qu = s_((Y - 262) / 52) * no; cx = s_((Y - 334 + .35 * (b - 30)) / 46) * s_((b - 1) / 16) * (b > 0) * (Y > 320) * no; cn = s_((Y - 466) / 28); pe = s_((Y - 640) / 24); pk = s_((182 - Y) / 24) * s_((44 - b) / 16) * no; cb = s_((146 - Y) / 14) * pk
    return [qu * (1 - cx), pk - cb, cb, br * (1 - an), br * an * (1 - ma), br * ma, cx * (1 - cn), cx * cn * (1 - pe), cx * pe]
def pesa9(parte, ossos, f):
    from argila import Carta
    nm = [o[0] for o in m.ossos]; k = np.array([nm.index(o if o in nm else o + '_E') for o in ossos])
    def pesos(P): W = np.stack([np.clip(np.asarray(w, float) * np.ones(P.shape[:-1]), 0, 1) for w in f(P[..., 0] / K, A.chao - P[..., 1] / K, P[..., 2] / K)], -1); W = np.concatenate([np.clip(1 - W.sum(-1, keepdims=True), 0, 1), W], -1); i = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, i, -1); return k[i], (w / w.sum(-1, keepdims=True)).round(3)
    if parte in PL: m.pesa_pele = {**getattr(m, 'pesa_pele', {}), parte: pesos}
    for q in m.pecas:
        if 'carta' in q and ((isinstance(q['pele'], Carta) and parte in PL and q['pele'].q['pele'] is PL[parte]) or q['pinta'] is parte or (parte == 'debrum' and q['dens'] in (1.01, 1.02))): q['J'], q['W'] = pesos(q['carta'])
pesa9('corpo', ('tronco', 'quadril', 'pescoco', 'cabeca', 'braco', 'antebraco', 'mao', 'coxa', 'canela', 'pe'), pc)
pesa9('cab', ('cabeca', 'pescoco', 'tronco'), lambda a, Y, z: [s_((Y - 128) / 22) * (z < 4), 0 * Y])
def pcapa(a, Y, z): b = abs(a); x = b / np.interp(Y, (175, 380, 560, 660), (68, 130, 190, 215)); l = s_((x - .22) / .42); v = s_((Y - 330) / 130); o = s_((Y - 176) / 40); return [o * (1 - l) * (1 - v), o * (1 - l) * v, o * l * (1 - v), o * l * v]
for q in (capa_t, 'debrum'): pesa9(q, ('tronco', 'capa1', 'capa2', 'lado1', 'lado2'), pcapa)
# ---------------- movimento: pernas e bracos por IK; capa, saiote e fitas com mola
M = Correio(m, est=.30, leve=('capa', 'lado', 'saia', 'fita', 'laco'), sem_peso=('capa', 'lado', 'fita', 'laco'), molas={'capa2': (1.4, .28, 15), 'lado2': (1.5, .28, 15), 'saiaf': (2.0, .30, 10), 'saial': (1.9, .30, 10), 'saiat': (1.8, .30, 10), 'saiam': (2.0, .30, 10), 'saiaw': (1.8, .30, 10), 'fita2': (1.7, .24, 20), 'laco2': (1.6, .24, 20)}); no = M.no; L = M.L
TO = lambda x=0, y=0, z=0: {'tronco': (x, y, z)}; MO = lambda l, x=0, y=0, z=0, f=0.: {'@g_' + l: (x, y, z, f, 1)}; ME = lambda l, x=0, y=0, z=0: {'@h_' + l: (x, y, z, 0, 1)}; PS = lambda x=0, y=0, z=0: {'pescoco': (x, y, z)}
CP = lambda x=0, z=0, c=0: {'capa1': (x, 0, 0), 'capa2': (c, 0, 0), **lados('lado1', (x, 0, z)), **lados('lado2', (c, 0, z * .4))}
SA = lambda f=0, l=0, t=0: {**lados('saiaf', (-f, 0, .3 * f)), **lados('saial', (0, 0, l)), **lados('saiat', (t, 0, .3 * t)), 'saiam': (-f, 0, 0), 'saiaw': (t, 0, 0)}
FT = lambda x=0, z=0: {'fita1': (x, 0, z), 'fita2': (x * .6, 0, z * 1.2), 'laco1': (x * .8, 0, z * .8), 'laco2': (x * .5, 0, z)}
GU = {**MO('E', -.20, -.045, .15), **ME('E', 24, -6, -26), **MO('D', -.19, -.03, .11), **ME('D', -4, 8, 26)}      # guarda: bracos junto do corpo, espada baixa a frente
VO_ = lambda e=0, d=0: {}
def olha_(t): u = float(s_((t - .30) / .05) - s_((t - .66) / .06)); return CB(1.5 * u, 20 * u, -3 * u)
base = {**no, **PO(0, -.030 * L, 0)}
esp = lambda t: M.soma(base, GU, PO(.008 * L * S(t, 1, .1), .007 * L * S(t, 2), 0), PE('E', .01, 0, .05), PE('D', .01, 0, -.04), TO(1. * S(t, 2, -.06) - 1, 3 + 1.2 * S(t, 1, .05), 0), PS(-.6 * S(t, 2, -.1)), CB(1, -3, 0), MO('E', 0, .008 * S(t, 2, -.12), 0), MO('D', 0, .008 * S(t, 2, -.14), 0), CP(2 * S(t, 2, -.2), 1 * S(t, 1), 1.5 * S(t, 2, -.3)), SA(1 * S(t, 2, -.2), 1 * S(t, 2, -.25), 1 * S(t, 2, -.3)), FT(3 * S(t, 2, -.2), 3 * S(t, 1, -.1)), olha_(t)); Z = esp(0)
C_, AP = .95, .62
def andar(t):
    b = np.sin(2 * np.pi * (t - AP / 2)); c = M.corpo(t, .030 * L, .024 * L, 2., 5, AP); return M.soma({**no, **M.passo(t, C_, .22, AP, 8, 26, 20, -.03), **c}, GU, PO(0, -.045 * L), TO(3 + S(t, 2, .1), -7 * b, 0), CB(-2 + 1. * S(t, 2, .2), 4 * b, 0), MO('E', 0, .010 * S(t, 2, -.1), -.08 * b), MO('D', 0, .012 * S(t, 2, -.12), .14 * b), CP(14 + 4 * S(t, 2, -.15), 2 * S(t, 1), 5 + 3 * S(t, 2, -.3)), SA(4 + 4 * S(t, 2, -.1), 3, 6 + 4 * S(t, 2, -.2)), FT(10 + 4 * S(t, 2, -.2), 4 * S(t, 1)))
arma = M.soma(base, GU, PO(0, -.10 * L, -.12 * L), Q(0, 14, 0), TO(0, 26, 0), CB(0, -34, 0), PE('E', .04, 0, -.20), PE('D', .05, 0, .18), MO('E', .10, .45, -.42, .7), ME('E', -48, 12, 10), MO('D', .10, .16, .26, .5), CP(5, 4, 3), SA(4, 5, 3), FT(6))
vai = M.soma(base, GU, PO(0, -.22 * L, .32 * L), Q(3, -16, 0), TO(12, -26, 0), CB(-12, 38, 0), PE('E', .05, 0, .70), PE('D', .05, 0, -.30, 30), MO('E', -.02, .30, .44, .8), ME('E', -34, 0, 0), MO('D', .24, .16, -.30, .4), CP(32, 2, 10), SA(10, 8, 15), FT(24))
ataque = cena((0, Z), (.28, arma), (.38, M.soma(arma, PO(0, -.02 * L, .01 * L), PE('E', 0, .12, .16, -8), MO('E', 0, .02, -.04))), (.50, vai, 'bate'), (.61, M.soma(vai, MO('E', 0, 0, .02), CP(-8, 0, -6))), (.80, M.soma(base, GU, PO(0, -.06 * L, .10 * L), TO(2, -4, 0), CB(-2, 4, 0), PE('E', .02, .10, .30, 6), PE('D', .02, 0, -.08), MO('E', 0, .08, .08, .5), CP(6, 0, 2))), (1, Z))
bate = M.soma(base, GU, PO(.02 * L, -.07 * L, -.13 * L), Q(-4, -6, -4), TO(-13, -8, -6), CB(-12, -10, -8), PE('D', .04, 0, .02), PE('E', .06, .16, -.10, 4), MO('D', .14, .16, .14, .3), MO('E', .12, .10, .08, .3), ME('E', -12, 0, 8), CP(-4, 6, -3), SA(12, 8, 4), FT(-14))
rec = M.soma(base, GU, PO(-.01 * L, -.13 * L, -.09 * L), TO(11, 5, 4), CB(9, 6, 5), PE('D', .04, 0, .02), PE('E', .06, 0, -.26), MO('D', .02, .14, .14, .4), MO('E', .02, .10, .02, .3), CP(10, 2, 4), SA(-3, 2, 6))
dano = cena((0, Z), (.17, bate, 'bate'), (.40, rec), (.66, M.soma(base, GU, PO(0, -.05 * L, -.03 * L), CB(-2), PE('D', .02, 0, 0), PE('E', .03, .12, -.12, 12))), (.86, M.soma(base, GU, PO(0, -.02 * L, 0))), (1, Z))
def vitoria(t): h = s_(S(t, 1, 0) * .5 + .5); g = 1 - h; return M.soma(base, GU, PO(0, -.08 * L * g, 0), PE('E', .05 * g, 0, .05 * g), PE('D', .05 * g, 0, -.05 * g), TO(-7 * h + 4 * g, 6 * h), CB(-8 * h + 6 * g), MO('E', .10 * h, .62 * h, .10 * h, .6), ME('E', -72 * h, 0, 14 * h), MO('D', .18 * h, .16 * h, .10 * h, .5), CP(6 * h, 12 * h, 3 * h), SA(5 * h, 6 * h, 5 * h), FT(10 * h, 8 * h))
joelho_ = M.soma(base, GU, PO(0, -.50 * L, -.06 * L), Q(4, 0, 2), TO(18, 4, 3), CB(20, 8, 6), PE('E', .06, 0, .30), PE('D', .10, .02, -.40, 48), MO('E', .04, .16, .20, .9), ME('E', -26, 0, 0), MO('D', .05, .16, .06, .9), CP(10, 3, 4), SA(30, 22, 34), FT(6))
fim = M.soma(base, PO(0, -.99 * L, .10 * L), Q(84, 0, 4), TO(4, 0, 4), PS(-14, 0, 0), CB(-26, 38, 8), PE('E', .05, -.14, -1.34, 80), PE('D', .14, -.14, -1.28, 80), MO('E', .20, .22, .26, 1.), MO('D', .16, .22, .10, 1.), ME('E', -12, 0, 0), ME('D', -30, 0, 0), CP(-9, 2, -3), SA(-4, 6, 4), FT(4))
queda = cena((0, Z), (.10, bate, 'bate'), (.26, rec), (.44, joelho_, 'cai'), (.54, M.soma(joelho_, TO(-5), CB(-8))), (.74, M.soma(fim, PO(0, .02 * L, 0)), 'cai'), (.82, M.soma(fim, PO(0, .035 * L, 0), CB(-5)), 'bate'), (.90, fim, 'cai'), (1, fim))
def pano_no_chao(m, folga=.012):
    """Roda por ultimo: a barra da capa que entraria no chao dobra para tras e se deita nele, sem levantar o corpo."""
    if m.molas is not None: return
    from lowpoly import qmul, quat
    nm = [o[0] for o in m.ossos]; J = m.J4[np.arange(len(m.J4)), m.W4.argmax(1)]; gx = lambda g: (np.sin(np.radians(g) / 2), 0., 0., np.cos(np.radians(g) / 2))
    for _, tt, Q_ in m.anims:
        for a, b in (('capa1', 'capa2'), ('lado1_E', 'lado2_E'), ('lado1_D', 'lado2_D')):
            k = np.isin(J, [nm.index(a), nm.index(b)]); gira = lambda p, g: {**p, a: qmul(quat(p.get(a, (0, 0, 0))), gx(g * .30)), b: qmul(quat(p.get(b, (0, 0, 0))), gx(g))}; G = []
            for p in Q_:
                g = 0.
                if m.pose_pontos(p)[k, 1].min() < folga:
                    L_ = [(m.pose_pontos(gira(p, x))[k, 1].min(), x) for x in range(0, 100, 7)]; g = next((x for y, x in L_ if y >= folga), max(L_)[1])
                G.append(float(g))
            G = np.array(G)
            if not G.any(): continue
            n = len(G); G = np.array([max(G[max(0, i - 2):i + 3]) for i in range(n)]); G = np.array([np.mean(G[max(0, i - 2):i + 3]) for i in range(n)])
            for i, g in enumerate(G):
                if g > .1: Q_[i] = gira(Q_[i], g)
m.depois = [*m.depois, pano_no_chao]
M.faz(dict(espera=4.0, andar=1.20, ataque=1.35, dano=1.15, vitoria=1.9, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC_, NO_L = olho_n(m, A, PL, 'dobracula', 'cab', 14.5, 101.5, 8.4, 4.1, -16, foco=(-.10, 0), pup=(.22, .62), cor='ffb020', iris=((255, 214, 84), (255, 160, 26), (196, 84, 8)), volta='15111c', osso='cabeca')
if __name__ == '__main__':
    import io, contextlib; r = grava(m, __file__, pinta, MED, caras_n(.45, 1.4, .55, 0., -.3), folga=2); print('braco: fora do alcance %.1f cm' % (100 * M.curto))
    for n_, tt, Q_ in m.anims: y = [float(m.pose_pontos(q).min(0)[1]) for q in Q_[::3]]; print(n_, 'mais baixo', round(min(y), 3), 'em', round(float(tt[::3][int(np.argmin(y))]), 2))
    sys.exit(r)
