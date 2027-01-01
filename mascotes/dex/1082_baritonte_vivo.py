"""1082 Baritonte, adulto: guerreiro elefante com leques nas orelhas, presas grandes e um diapasao gigante nas duas maos. Sentinela: escuta o mundo pelo chao. Nome da ficha e numero provisorio.
O volume mora em baritonte_corpo.py; cores em concha_vivo.py; movimento em tromba.py (maos presas a haste em todo quadro) e ave.py (pernas ate o apoio)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from concha_vivo import *
from batuque_vivo import olho_n, junta_b, caras_p
from seda import em
import baritonte_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Baritonte', (2048, 2048), 34000, min_tri=300); MEIO = tuple((mc.GD + mc.GE) / 2)
for n_, pai, c, d in (('quadril', None, (0, 230, -8), 0), ('tronco', 'quadril', (0, 200, -8), 0), ('cabeca', 'tronco', (0, 124, -12), 0), ('orelha', 'cabeca', (62, 106, -24), 1), ('orelhb', 'orelha', (116, 74, -46), 1), ('arma', 'tronco', MEIO, 0), ('coxa', 'quadril', (42, 238, -10), 1), ('canela', 'coxa', (56, 298, 2), 1), ('pe', 'canela', (69, 352, -2), 1), ('saia', 'quadril', (34, 204, 12), 1), ('saib', 'quadril', (32, 206, -36), 1), ('capa', 'quadril', (54, 208, -32), 0), ('capa2', 'capa', (106, 286, -62), 0), ('capb', 'quadril', (52, 206, -22), 0), ('plumae', 'tronco', (106, 164, -14), 0), ('plumad', 'tronco', (-106, 164, -14), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
junta_b(m, A, 'tronco', (mc.OE, mc.CE_, tuple(mc.GE)), (mc.OD, mc.CD, tuple(mc.GD))); ant = 'cabeca'; JT = [.10, .42, .70]
for i, s in enumerate(JT): m.osso(f'tr{i}', ant, p(*em(A, 'tromba', s))); ant = f'tr{i}'
VZ = lambda t: t.n @ uni(V(-.45, .55, .70)) > .90
def ind_v(t): t.cor(IN); t.cor(INE, t.n @ SD > .30); t.cor(INC, VZ(t)); return t.img
def chapa_v(borda=.0, cor=CM2, ponta=False):
    def f(t): ind_v(t); q = abs(np.sin(2 * np.pi * t.u)); (duo(t, q > 1 - borda, cor, t.n @ SD > .4) if borda else None); return t.img
    return f
def torso_t(t):
    a, Y, z = P_(A, t); b = abs(a); ind_v(t); f = z > 4; t.cor(INE, f & (abs(b - 3 - .10 * abs(Y - 176)) < 1.2) & (Y > 156) & (Y < 200)); t.cor(INE, f & (abs(Y - 172 - .35 * b) < 1.4) & (b < 44)); t.cor(INE, f & (abs(Y - 186 - .15 * b) < 1.2) & (b < 38)); t.cor(INE, (Y > 212)); return t.img
def cab_t(t): a, Y, z = P_(A, t); ind_v(t); t.cor(INE, (Y > 116) | (z < -6)); return t.img
def tromba_t(t): k = (t.v * 6.) % 1; f = (t.n[..., 2] > .30) & (t.v > .16); ind_v(t); duo(t, f & (abs(t.x) / K < 7.2 * (1.25 - t.v)), CM2, k > .80); return t.img
def pano_v(b0=.74, faixa=.14, n=4.):
    """Pano da saia: carmim, ziguezague creme, carmim e borda creme."""
    def f(t):
        s = t.n @ SD > .46; w = np.sin(2 * np.pi * t.u); z_ = zig(w * n / 2 + .25, 1.) * .09; v = t.v + z_; duo(t, t.v > -1, VM2, s); duo(t, (v > b0) & (v < b0 + .065), CM2, s); duo(t, (t.v > .955) | (abs(w) > .93) & (t.v > .25), CM2, s); t.cor(VMF, (abs(abs(w) - .38) < .035) & (t.v < b0 - .1) & (t.v > .10)); return t.img
    return f
def gola_v(t): s = t.n @ SD > .46; w = np.sin(2 * np.pi * t.u); duo(t, t.v > -1, VM2, s); q = abs(np.sin(2 * np.pi * t.u)); v = t.v + .10 * zig(w * 2.2, 1.); duo(t, v > .74, CM2, s); return t.img
def leque_t(t):
    a, Y, z = P_(A, t); d = V(*mc.PT[0]) - V(*mc.RZ); g = lambda x, y: np.degrees(np.arctan2(-(y - mc.RZ[1]), x - mc.RZ[0])); G = g(abs(a), Y); GP = [float(g(q[0], q[1])) for q in mc.PT]; fr = t.v < A.rim['leque']; r = np.where(fr, t.v / A.rim['leque'], (1 - t.v) / (1 - A.rim['leque'])); s = np.zeros(G.shape, bool)
    t.cor(VM_); t.cor(VME, ~fr)
    for x, y in zip(GP, GP[1:]): f = (G - y) / (x - y); s |= (abs(f - .5) < .17 * r) & (r > .1)
    t.cor(VMF, s); duo(t, r > .87, CM2, ~fr); duo(t, (t.u < .10) | (t.u > .92), CM2, ~fr); return t.img
def tambor_v(t): ouro2_(t); t.cor(ORE_, abs((t.v * 5) % 1 - .5) > .43); return t.img
def gema_v(t): t.cor(VM_); u = (t.u * 4) % 1; t.cor(VME, (t.u % .5) > .25); t.cor(BOC, (t.u % 1 > .5) & (t.u % 1 < .75) & (abs(t.v - .5) < .2)); return t.img
def fivela_v(t): t.cor(OR_); t.cor(ORE_, t.n[..., 1] < -.3); return t.img
def joia_v(t): t.cor(VM_); t.cor(VME, t.n[..., 1] < -.1); t.cor(BOC, t.n @ uni(V(-.4, .6, .7)) > .93); return t.img
def arco_t(t):
    q = np.stack(P_(A, t), -1) - mc.GD; s = q @ mc.DX; w = q @ mc.W1; b = t.n @ SD > .30; ind_v(t); z_ = zig(w / 26, 1.) * 13; d = s - .0065 * w * w * 1.6; duo(t, d > 70 + z_ - 4, CM2, b); duo(t, d > 76 + z_, VM2, b); duo(t, d > 96 + z_, CM2, b); duo(t, s > 146, CM2, b); return t.img
def dente_t(t):
    q = np.stack(P_(A, t), -1) - mc.GD; s = q @ mc.DX; w = q @ mc.W1; f = q @ mc.W2; b = t.n @ SD > .30; duo(t, s > -999, CM2, b); w = w - np.sign(w) * 47; ponta = s > 199; e = mc.W1[1]
    for k in (-11, 0, 11): t.cor(OR_, ponta & (abs(f - k + .035 * w * w - 3) < 2.0) & (abs(w) < 13))
    return t.img
def mao_v(t): s = t.n @ SD > .45; duo(t, t.v > -1, CM2, s); x = (t.v * 4.6) % 1; t.cor(INE, (abs(x - .5) > .455) & (t.v > .16) & (t.v < .84)); return t.img
def ante_v(t): ind_v(t); duo(t, (abs(t.v - .30) < .035) | (t.v > .80) & (t.v < .87), CM2, t.n @ SD > .45); return t.img
def canela_v(t): ind_v(t); s = t.n @ SD > .45; f = (t.v > .50) & (t.v < .86); duo(t, f, VM2, s); x = (t.u * 9) % 1; y = (t.v - .50) / .36; duo(t, f & (abs(y - .24 - .52 * abs(x - .5) * 2) < .13), CM2, s); duo(t, f & ((y < .10) | (y > .90)), CM2, s); return t.img
def pe_t(t): a, Y, z = P_(A, t); ind_v(t); dedos_(t, a, Y, z, (75, 17), 362, 398, 3, 62, t.n @ SD > .45); return t.img
FO = {'elmo': u1('cabeca', chapa_v(), 1.), 'coroa': u1('cabeca', joia_v, 1.2), 'coroab': u1('cabeca', creme_, 1.), 'tromba': u1('cabeca', tromba_t, 1.3), 'presa': u1('cabeca', marfim_, 1.), 'anelp': u1('cabeca', ouro2_, 1.), 'tambor': u1('cabeca', tambor_v, 1.), 'leque': (('orelha', 'orelhb', 'orelha'), (.24, .76), leque_t, 1.5), 'bola': u1('orelhb', bola_, 1.), **{'gola' + k: u1('tronco', gola_v, 1.2) for k in ('', 'b', 'c', 'd')}, **{'braco' + l: u1('braco_' + l, ind_v, 1.) for l in 'ED'}, **{'ante' + l: u1('antebraco_' + l, ante_v, 1.) for l in 'ED'}, **{'punho' + l: u1('mao_' + l, mao_v, 1.2) for l in 'ED'}, **{'ombreira' + l: u1('tronco', chapa_v(), 1.) for l in 'ED'}, **{f'pluma{l}{i}': u1('pluma' + l.lower(), ind_v, .9) for l in 'ED' for i in range(3)}, 'cabo': u1('arma', ind_v, 1.), 'anel': u1('arma', ouro2_, 1.), 'gema': u1('arma', gema_v, 1.), 'arco': u1('arma', arco_t, 1.4), 'dentea': u1('arma', dente_t, 1.4), 'denteb': u1('arma', dente_t, 1.4), 'sino': u1('arma', tambor_v, 1.),
      'cinto': u1('quadril', ouro2_, 1.), 'fivela': u1('quadril', fivela_v, 1.), 'fivelab': u1('quadril', joia_v, 1.), 'coxa': (('coxa', 'canela'), (.92,), ind_v, 1.), 'canela': u1('canela', canela_v, 1.3), 'pe': (('canela', 'pe'), (.12,), pe_t, 1.2), 'joelho': u1('canela', creme_, 1.), 'joelhob': u1('canela', joia_v, 1.), 'saiaa': u1('saia', pano_v(), 1.3), 'saiab': u1('saib', pano_v(), 1.3), 'capa': (('capa', 'capa2'), (.50,), pano_v(.70), 1.4), 'capab': u1('capb', pano_v(.70), 1.2)}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca' if q[0] == 'cabeca' else 'tronco', dict(corpo=(torso_t, 1.4), cabeca=(cab_t, 1.6)), FO); s_ = suave_; veste(m, A, {'tromba': (['cabeca', 'tr0', 'tr1', 'tr2'], [0, .14, .42, .70])}); pesap(m, A, PL, 'corpo', ('quadril', 'tronco'), lambda a, Y, z: (lambda u: [u, 1 - u])(s_((Y - 190) / 30)))
LV = ('arma', 'orelh', 'capa', 'capb', 'sai', 'pluma', 'braco', 'antebraco', 'mao')
M = Arauto(m, {'E': V(*p(*mc.GE)), 'D': V(*p(*mc.GD))}, molas={'orelhb': (2.6, .28, 10), 'tr2': (2.6, .3, 12), 'capa': (1.7, .30, 13), 'capa2': (1.5, .24, 20), 'capb': (1.8, .26, 16), 'saia': (2., .32, 11), 'saib': (1.9, .30, 12), 'plumae': (2.6, .3, 8), 'plumad': (2.6, .3, 8)}, fios=('fio',), leve=LV); no = M.no; L = M.L; TR = M.curva
TO = lambda x=0, y=0, z=0: {'tronco': (x, y, z)}
def AR(x=0, y=0, z=0, *g): gx, gy, gz = g or (0, 0, 0); return {'@arma': (x * K, y * K, z * K, 0, 1), 'arma': (gx, gy, gz)}      # pontos do desenho (y para cima) e graus
SI = lambda a=0, c=None: {'saia_E': (a, 0, 0), 'saia_D': (a, 0, 0), 'saib_E': (-a if c is None else c, 0, 0), 'saib_D': (-a if c is None else c, 0, 0)}
CP = lambda x=0, y=0, z=0: {'capa': (x, y, z), 'capa2': (x * 1.2, y * 1.1, z), 'capb': (x, y, z)}
BZ = {**PO(0, -.045 * L, 0)}
def ronda(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.16, .07) - f(.42, .08); v = f(.54, .07) - f(.84, .08); return M.soma(CB(1 * u, 20 * u - 16 * v), TO(0, 3 * u - 2.4 * v, 0), orelhas(7 * u + 3 * v, 3 * u + 7 * v))
esp = lambda t: M.soma({**no, **PO(.010 * L * S(t, 1, .1), -.045 * L + .012 * L * S(t, 2), 0), **TO(-1.3 * S(t, 2, -.06), 0, .5 * S(t, 1, .1)), **CB(.9 * S(t, 2, -.14)), **orelhas(3 * S(t, 2, -.2)), **AR(0, 7 + 1.6 * S(t, 2, -.10), 0, 0, 0, .7 * S(t, 2, -.12)), **CP(2.4 * S(t, 1), 0, 1.5 * S(t, 1, .1)), **SI(1.4 * S(t, 2, -.1))}, M.sopro(t, 2.4, 2, 1.5, .1), ronda(t)); Z = esp(0)
C_, AP = .78, .64
def andar(t): c = M.corpo(t, .030 * L, .050 * L, 2.6, 6, AP); return M.soma({**no, **M.passo(t, C_, .20, AP, 6, 30, 22, 0.), **c}, PO(0, -.055 * L), TO(3 + .8 * S(t, 2, .1), -9 * np.sin(2 * np.pi * (t - AP / 2)), 1.6 * np.cos(2 * np.pi * (t - AP / 2))), CB(-2 + 1. * S(t, 2, .2), 3 * np.sin(2 * np.pi * (t - AP / 2)), 0), AR(0, 8 + 2.2 * S(t, 2, -.10), 0, 0, 0, 1.6 * S(t, 2, -.14)), orelhas(4 * S(t, 2, -.1)), M.sopro(t, 5, 2, 2, .1), CP(5 + 4 * S(t, 2, .1), 0, 3 * S(t)), SI(3 * S(t, 2, .2), 5))
# ataque: recua o diapasao para o lado, da um passo e varre com o corpo inteiro
arma = {**no, **PO(-.06 * L, -.12 * L, -.10 * L), **Q(0, -12, 0), **TO(-3, -24, 0), **CB(2, 30, 0), **AR(-4, 12, -4, 0, -10, -8), **orelhas(-12), **PE('E', .05, 0, .10), **PE('D', .08, 0, -.16), **CP(4, 10, 0)}
vai = {**no, **PO(.05 * L, -.17 * L, .20 * L), **Q(2, 14, 0), **TO(11, 30, 0), **CB(-8, -36, 0), **AR(6, 2, 14, 0, 18, 8), **orelhas(16), **PE('E', .05, 0, .02), **PE('D', .08, 0, .42), **CP(10, -14, 0)}
ataque = cena((0, Z), (.30, arma), (.41, {**arma, **PO(-.07 * L, -.15 * L, -.12 * L), **TO(-4, -28, 0), **AR(-5, 14, -5, 0, -12, -9), **PE('D', .08, .10, .02, -6)}), (.54, vai, 'bate'), (.63, {**vai, **TO(12, 34, 0), **AR(6, 1, 13, 0, 21, 9)}), (.77, {**no, **PO(.02 * L, -.09 * L, .10 * L), **TO(3, 10, 0), **CB(-2, -10, 0), **AR(1, 4, 4, 0, 5, 2), **PE('D', .05, .13, .20, 10)}), (.89, {**no, **PO(0, -.06 * L, .01 * L), **TO(-1), **PE('D', .02, 0, .02)}), (1, Z))
bate = {**no, **PO(-.03 * L, -.08 * L, -.16 * L), **Q(-3, 5, 2), **TO(-11, 9, 5), **CB(-14, 8, 6), **AR(-4, 8, 2, -5, 5, -8), **orelhas(18, 14), **PE('E', .05, .16, -.18, -10), **PE('D', .06, 0, .02), **CP(-8, 0, 0), **TR(-10, -10)}
dano = cena((0, Z), (.17, bate, 'bate'), (.40, {**no, **PO(.02 * L, -.17 * L, -.14 * L), **TO(12, -5, -4), **CB(9, -5, -4), **AR(2, 2, 5, 0, -3, 5), **orelhas(-14), **PE('E', .05, 0, -.36), **PE('D', .06, 0, 0), **CP(8)}), (.66, {**no, **PO(0, -.08 * L, -.05 * L), **TO(1, 0, 1), **CB(-2), **PE('E', .03, .12, -.16, 14), **PE('D', .03, 0, 0)}), (.86, {**no, **PO(0, -.06 * L, 0), **PE('D', .01, 0, 0)}), (1, Z))
def vitoria(t): h = s_(S(t, 1, 0) * .5 + .5); g = 1 - h; k = float(np.sin(np.pi * np.clip((t - .62) / .30, 0, 1)) ** 2); return M.soma({**no, **PO(0, -.11 * L * g + .0 * h, .02 * L * g)}, TO(-7 * h + 8 * g, 6 * S(t, 1, .1), 0), CB(-9 * h + 7 * g), AR(4 * h, 38 * h - 6 * g, 10, 0, 0, -16 * h), orelhas(20 * h - 10 * g), CP(8 * h - 8 * g), SI(4 * h - 3 * g), TR(-9 * h + 4 * g, -12 * h + 4 * g))
fim = {**no, **PO(0, -.52 * L, .02 * L), **Q(4, 0, 2), **TO(20, 4, 3), **CB(24, 10, 6), **AR(-2, 4, 10, 0, 0, 6), **orelhas(-22, -16), **PE('E', .08, 0, .20), **PE('D', .10, 0, -.16, 34), **CP(20), **SI(10, 16), **TR(10, 8)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(.02 * L, -.19 * L, -.12 * L), **TO(9, -3, -4), **CB(10, 0, -4), **AR(0, 0, 4, 0, 0, 4), **PE('E', .06, 0, -.24), **PE('D', .07, 0, -.02), **CP(8)}), (.44, {**fim, **PO(0, -.34 * L, -.02 * L), **TO(8, 0, 2), **CB(6, 0, 2), **PE('E', .08, .12, .02, 0), **PE('D', .10, 0, -.12, 20)}), (.60, {**fim, **PO(0, -.55 * L, .02 * L), **TO(24, 4, 3), **CB(29, 8, 5)}, 'cai'), (.70, {**fim, **PO(0, -.50 * L, .02 * L), **TO(16, 4, 3), **CB(16, 10, 6)}, 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=4., andar=1.30, ataque=1.45, dano=1.1, vitoria=1.8, queda=2.3), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: desce a cabeca do diapasao ate encostar no solo, espera a vibracao subir e ergue os leques. reacao (passos distantes): o tronco gira para o som e as maos ficam na haste
to = {**PO(0, -.14 * L, .05 * L), **TO(12, -5, 0), **CB(10, -9, 0), **AR(0, -12, 4, 0, 0, 9), **PE('D', .05, 0, .10), **orelhas(-14)}
def treme(t): k = float(s_((t - .25) / .04) * s_((.56 - t) / .22)); return {'arma': (0, 0, .7 * k * np.sin(2 * np.pi * 20 * t)), 'orelhb_E': (0, -2.4 * k * np.sin(2 * np.pi * 15 * t), 0), 'orelhb_D': (0, 2.4 * k * np.sin(2 * np.pi * 15 * t), 0)}
M.gesto('natural', 120, (12, {**PO(0, -.02 * L, -.03 * L), **TO(-4, 3, 0), **CB(-4), **AR(0, 12, 2, 0, 0, -5), **PE('D', .05, .12, .05, -4)}), (24, {**to, **TO(10, -5, 0)}), (30, to, 'bate'), (50, {**to, **CB(13, -9, -4), **orelhas(-4)}), (67, {**to, **CB(0, 4, 0), **TO(8, -3, 0), **orelhas(26)}), (74, {**to, **CB(-2, 6, 0), **TO(8, -3, 0), **orelhas(27)}), (98, {**PO(0, -.03 * L, .01 * L), **TO(-2, 1, 0), **CB(-3), **AR(0, 5, 2, 0, 0, -2), **PE('D', .03, .10, .06, 6), **orelhas(8)}), mais=treme)
gi = {**PO(.03 * L, -.09 * L, .02 * L), **Q(0, 10, 0), **TO(3, 26, 0), **CB(2, 22, 0), **orelhas(26, 12), **AR(0, 5, 2, 0, 0, -3), **CP(2, -10, 0)}
M.gesto('reacao', 60, (4, {**CB(-3, 20, 0), **orelhas(14, 4)}, 'bate'), (14, {**gi, **TO(2, 17, 0), **CB(0, 30, 0)}), (27, gi), (38, {**gi, **TO(4, 27, 0), **CB(3, 23, 4), **orelhas(30, 14)}), (50, {**PO(0, -.03 * L, 0), **TO(-1, 5, 0), **CB(-1, 4, 0), **orelhas(6, 4)}))
CX = caras_p(1.0, 1.9, .5, -.3); CX['dormindo'].update(abre=0., arco=.3, baixo=0); CX['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC_, NO_ = olho_n(m, A, PL, 'baritonte', 'cabeca', 12.5, 99, 9.5, 5.8, 22, foco=(.08, 0), pup=(.26, .56), volta='272b56', solta=(.45, .4, 1), iris=((255, 226, 60), (252, 206, 30), (238, 160, 14)))
print('mao solta ate %.2f cm (%s); arma erguida do chao ate %.1f cm' % (M.solta * 100, getattr(M, 'onde', '-'), M.ergue * 100))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CX, folga=2))
