"""1049 Rufarao, adulto da linha do batuque: mestre de bateria de chifres em meia-lua, casaco de barra creme e um tambor vermelho no lugar da pinca. Imponente e festeiro. Numero provisorio.
O volume mora em rufarao_corpo.py; cores, olho e movimento da linha em batuque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import rufarao_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Rufarao', (1024, 1024), 26000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD); PL_ = mc.PT_L
for n_, pai, c in (('quadril', None, (0, 268, -2)), ('tronco', 'quadril', (0, 236, 0)), ('cabeca', 'tronco', (0, 134, 14)), ('queixo', 'cabeca', mc.f(0, 286, 70))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD); m.osso('couro', 'mao_E', p(*mc.TC))
for n_, pai, c in (('coxa', 'quadril', (44, 280, 0)), ('canela', 'coxa', (108, 336, 22)), ('pe', 'canela', (136, 430, 4)), ('aba', 'quadril', (76, 256, 20)), ('aba_', 'quadril', (44, 256, -52)), ('fio', 'quadril', (12, 262, 84)), ('franja', 'fio', (19, 308, 88))): m.osso(n_.replace('_', 'x'), pai, p(*c), True)
m.osso('longa', 'quadril', p(*PL_[0])); m.osso('longa2', 'longa', p(*PL_[2])); m.osso('longa3', 'longa2', p(*PL_[4]))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'pe' if nome == 'pe' else ('quadril' if a < 50 else 'coxa' if Y < 350 else 'canela' if Y < 428 else 'pe') if nome == 'coxa' else 'tronco' if Y < 246 else 'quadril'
def corpo_(t): a, Y, z = P_(A, t); pele_a(t); musculo_(t, a, Y, z, [126, 150, 172, 200, 222, 250], [26, 46, 50, 38, 32, 26], (183, 198, 212, 226), 1.7); return t.img
def cabeca_(t): a, Y, z = P_(A, t); return cara_c(t, a, Y, z, .47, 110, 46, mc.BOCA_C)
def nuvem__(t, x, y, R, lado, onde):
    """Nuvem do casaco: um caracol e a cauda em onda."""
    caracol(t, x, y, R, 200 if lado > 0 else -20, 1.25, .22, lado, CJ, onde); d = x * lado; t.cor(CJ, onde & (d > R * .2) & (d < R * 2.5) & (abs(y - R * .62 + R * .30 * np.sin((d / R - .2) * 2.4)) < R * .20 * np.clip((2.5 - d / R) / 1.6, 0, 1)))
def haori_(t):
    a, Y, z = P_(A, t); fora = t.v < .487; b = abs(a); t.cor(MR_); t.cor(MRE_, (t.n[..., 1] < -.12) | ~fora); ld = t.u if mc.F[0, 0, 0] > mc.F[0, -1, 0] else 1 - t.u; t.cor(CJ, (abs(t.v - .487) < .040) | (t.u < .050)); t.cor(CJE, (abs(t.v - .487) < .040) & (t.n[..., 1] < -.2))
    tr = fora & (z < -30); x = np.arctan2(b, z) * 150; ba = fora & (Y > 256); nuvem__(t, x - 172, Y - 294, 15, 1, ba & (x > 130)); nuvem__(t, x - 372, Y - 296, 16, -1, ba & (x > 300)); caracol(t, x - 126, Y - 288, 11, 180, 1.2, .22, 1, CJ, ba); caracol(t, b - 30, Y - 178, 25, 175, 1.2, .22, 1, CJ, tr); caracol(t, b - 66, Y - 214, 13, 0, 1.2, .22, -1, CJ, tr); return t.img
def gola_(t): t.cor(MR_); t.cor(MRE_, (t.n[..., 1] < -.2) | (t.v > .5)); t.cor(CJ, (abs(t.v - .5) < .12) | (t.u < .10) | (t.v < .06) & False); return t.img
def manga_(v0, v1):
    def f(t): t.cor(MR_); t.cor(MRE_, (t.n[..., 1] < -.25) | (t.v > v1)); t.cor(CJ, (t.v > v0) & (t.v < v1)); t.cor(CJE, (t.v > v0) & (t.v < v1) & (t.n[..., 1] < -.35)); return t.img
    return f
TB, TE = mc.TB, mc.TE
def tambor_(t):
    d = np.stack(P_(A, t), -1) - TB; h = d @ TE; q = d - h[..., None] * TE; f = uni(V(0, 0, 1) - TE * TE[2]); r = np.linalg.norm(q, axis=-1); w = np.degrees(np.arctan2(q[..., 1], q @ f)); y = np.radians(w) * 112; t.cor(VM); t.cor(VME, (w > 48) & (w < 150)); t.cor(VMF, h > 158); t.cor(VML, (abs(w + 62 - (h - 90) * .10) < 2.6) & (h > 52) & (h < 142)); y = np.where(abs(w) > 90, (np.radians(180) - abs(y / 112)) * np.sign(w) * 112, y); t.cor(CJ, np.hypot(h - 72, y - 8) < 42); caracol(t, h - 72, y - 8, 42, 250, 1.4, .13, -1, VM); t.cor(CJ, (np.hypot(h - 72, y - 8) < 42) & (np.hypot(h - 72, y - 8) > 37))
    for y0 in (-40, 4, 48): t.cor(PT_, oval(h, y, (135, y0), 12.5, 14.5))
    c = np.stack(P_(A, t), -1); return t.img
def couro_(t): t.cor(CJ); t.cor(CJE, (t.v < .26) & (t.n[..., 1] < -.1) | (abs(t.v - .275) < .018)); t.cor(CJF, abs(t.v - .245) < .008); return t.img
FO = {'lingua': u1('queixo', liso(LNG, LNGE, -.35), 1.), 'cenho': u1('cabeca', liso(MR_, MRE_, -.2), .9), 'mecha': u1('cabeca', mecha_, .9), 'topete': u1('cabeca', mecha_, .9), 'perna': u1('canela', perneira_(.05, .47), 1.2), 'garra': u1('pe', azul_, 1.), 'punho': u1('mao_D', pele_a, 1.), 'lamina': u1('antebraco_D', azul_, .9), 'baqueta': u1('mao_D', MAD, .8), 'baquetab': u1('mao_D', liso(CJ, CJE, -.30, c1('fffaf0'), .95), .8), 'bracoD': (('tronco', 'braco_D', 'antebraco_D'), (.14, .55), azul_, .9), 'bracoE': (('tronco', 'braco_E', 'antebraco_E'), (.18, .62), azul_, .7),
      'tambor': u1('mao_E', tambor_, 1.3), 'aro': u1('mao_E', liso(TINTAO, TINTAO, -.9), .6), 'couro': u1('couro', couro_, 1.), 'cravo': u1('mao_E', creme_, .8), 'haori': u1('quadril', haori_, 1.5), 'gola': u1('tronco', gola_, 1.), 'mangaD': (('tronco', 'braco_D'), (.10,), manga_(.46, .66), 1.), 'mangaE': (('tronco', 'braco_E'), (.12,), manga_(.44, .72), .8),
      'corda': u1('quadril', corda_(3), .9), 'no': u1('quadril', corda_(5), .9), 'longa': (('longa', 'longa2', 'longa3'), (.45, .95), corda_(4), .8), 'contaL': u1('longa3', liso(OR1, ORE, -.3, ORL_, .93), .8), 'borlaL': u1('longa3', franja__, 1.)}
for s in 'ED': FO.update({'rabicho' + s: (('quadril', 'fio_' + s), (.12,), corda_(3), .8), 'conta' + s: u1('franja_' + s, liso(OR1, ORE, -.3, ORL_, .93), .8), 'borla' + s: u1('franja_' + s, franja__, 1.)})
n0 = len(m.pecas); PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.3), corpo=(corpo_, 1.)), FO)
def pano_w(a, Y, z): b = np.abs(a); d = suave_((Y - 246) / 70); tr = suave_((20 - z) / 70); return [suave_((250 - Y) / 22), d * (1 - tr), d * tr]
from argila import Carta
quem = [q for q in m.pecas[n0:] if q.get('pinta') is haori_]; [q.update(osso='haori_') for q in quem]; pesos(m, A, 'haori_', ('quadril', 'tronco', 'aba', 'abax'), pano_w); [q.update(osso='quadril') for q in quem]
s_ = .47; y_ = lambda Y: mc.f(0, Y, 0)[1]; lab = labio(y_(276), y_(302), 32 * s_, mc.f(0, 0, 92)[2], 14 * s_); pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [lab(a, Y, z)])
T = Torto(m, A, JE, JD); TA = lambda x=0, y=0, z=0: {'mao_E': (x, y, z)}; PAN = lambda x=0, z=0: {**lados('aba', (x, 0, z)), **lados('abax', (x * 1.2, 0, z * .6))}; fio = lambda x=0, z=0: {**lados('fio', (x, 0, z)), **lados('franja', (x * .7, 0, z * .7)), 'longa': (x, z, z * .8), 'longa2': (x * .8, z, z * .6), 'longa3': (x * .8, z, z * .6)}; CO = lambda k: {'@~couro': (0, 0, 0, 0, 0)} if 0 else {}
NC = (-.45, .04, .89); GT = vira_g(TE, NC); BD = V(*mc.B1) - V(*mc.B0); COU = V(*mc.TC) + V(*TE) * 6
def couro_p(k, x=-42., y=-4.): e = uni(V(NC[2], 0, -NC[0])); return tuple(V(*CT) + V(*NC) * (22 + 78 * k) + e * (x - 26 * k) + V(0, y - 44 * k, 0))      # lugar da bola: k = 0 encosta no couro
CT = T.real('E', tuple(COU), (72, 222, 164), GT, (1., -.5, -.5)); segura = lambda: T.leva('E', tuple(COU), CT, GT, (1., -.5, -.5)); bola = lambda k, x=-42.: T.leva('D', mc.B1, couro_p(k, x), vira_g(BD, (.80 - .45 * k, .26 - .95 * k, .40 - .2 * k)), (1., -.55, -.1))
for XB in range(-30, -88, -4):
    bola(0., XB)
    if np.linalg.norm(T.falta) < 2: break
bola = lambda k, x=XB: T.leva('D', mc.B1, couro_p(k, x), vira_g(BD, (.80 - .45 * k, .26 - .95 * k, .40 - .2 * k)), (1., -.55, -.1)); print('couro em', np.round(CT), 'bola a', XB, 'do meio, falta', np.round(T.falta))
def golpe(Z, pn):                                                          # traz o tambor para a frente, antecipa pelo ombro direito e desce a baqueta no couro
    traz = {**Z, **segura(), **bola(.6), **pes((.04, 0, .10, 0), (.10, 0, -.14, 0)), 'baixa': .10, 'leva': -.03, 'quadril': (0, 8, 0), 'tronco': (-5, 12, 4), 'cabeca': (-2, -14, 0), **PAN(6, 3), **fio(8, 4)}
    alto = {**traz, **T.r(None, ((.80, .52, -.40), (.36, .90, -.34))), 'baixa': .06, 'tronco': (-10, 20, 6), 'cabeca': (-4, -20, 0)}
    bate = {**Z, **segura(), **bola(0.), **pes((.04, 0, .26, 0), (.10, 0, -.18, 8)), 'baixa': .20, 'leva': .08, 'quadril': (4, -8, 0), 'tronco': (11, -14, -3), 'cabeca': (-14, 14, 0), **PAN(-14, 6), **fio(-16, 6)}
    alto.update({k: v for k, v in segura().items()}); volta = {**bate, **bola(.55), 'baixa': .13, 'tronco': (2, -7, 0), 'cabeca': (-10, 7, 0), **PAN(10, 5), **fio(12, -4)}
    return cena((0, Z), (.24, traz), (.37, alto), (.53, bate, 'cai'), (.60, {**bate, 'baixa': .22}), (.72, volta), (.88, {**Z, 'baixa': .06, **PAN(-3), **fio(-5)}), (1, Z))
def festa(f, h, g): return {**T.r(((.85, .20 + .25 * h, .20), (.70, .60, .20)), ((.72, .45 + .3 * h, .25), (.38, .90, .10 - .4 * g))), **TA(0, -12, 10 * h), **PAN(-12 * h + 10 * g, 7 * h), **fio(-12 * h + 14 * g, 4 * h)}
T.anima(golpe, {'aba': (2.5, 0, 1.5), 'abax': (3, 0, 1.5), 'fio': (4, 0, 2), 'franja': (5, 0, 3), 'longa': (2.5, 2, 2), 'longa2': (2.5, 2.5, 2), 'longa3': (3, 3, 3), 'mao_E': (0, 1.2, 1.2)}, dict(espera=2.8, andar=1.15, ataque=1.6, vitoria=1.7), (((.84, .25, -.20), (.80, .40, -.10)), ((.80, .20, -.30), (.60, .75, .20))), (((.80, -.45, .30), (.86, -.42, .20)), ((.55, -.80, .30), (.42, -.45, .78))), festa, 17, .7); rv.fecha_boca(m)
# natural: afina o tambor com duas batidas leves, escuta e da um rufo. reacao: abre o casaco no peito e ergue a baqueta em saudacao
toca = lambda k, h=0.: {**segura(), **bola(k), 'baixa': .05 + .03 * (1 - min(k, 1)), 'quadril': (0, 0, 2 * h), 'tronco': (3, -6, -2 * h), 'cabeca': (-2, 10, 5 * h), **fio(3 * h, 2 * h), **PAN(2 * h)}
gesto_b(m, 'natural', 116, (14, toca(1.)), (21, toca(0.), 'bate'), (30, toca(.8, 1)), (36, toca(0., 1), 'bate'), (50, {**toca(.7), 'tronco': (8, -10, -4), 'cabeca': (6, 26, 14)}), (60, {**toca(.7), 'tronco': (8, -10, -4), 'cabeca': (4, 26, 11)}), *[(66 + 5 * i, toca(.30 * (i % 2 == 0), 1 if i % 4 < 2 else -1), 'suave' if i % 2 == 0 else 'bate') for i in range(6)], (102, {**T.r(((.84, .05, .20), (.80, .35, .30)), ((.80, .30, .10), (.20, .95, .15))), **TA(0, -14), 'baixa': .0, 'tronco': (-6, 0, 0), 'cabeca': (-9, 0, 4), **PAN(-5, 3), **fio(-6)}))
salve = {**T.r(((.86, -.10, -.10), (.88, .10, .05)), ((.74, .46, .25), (.32, .93, .05))), 'baixa': .02, 'quadril': (0, 0, 0), 'tronco': (-9, -5, 0), 'cabeca': (-7, 4, -4), **PAN(-6, 8), **fio(-6, 3)}
gesto_b(m, 'reacao', 66, (8, {'baixa': .10, 'tronco': (8, 0, 0), 'cabeca': (8, 0, 0), **PAN(5), **fio(6)}), (20, salve), (32, {**salve, 'tronco': (-11, -5, 0), 'cabeca': (-10, 4, -6)}), (44, {**salve, 'tronco': (12, 0, 0), 'cabeca': (12, 0, 0), 'baixa': .10, **PAN(8, 2), **fio(12)}), (56, {'baixa': .02, 'tronco': (-2, 0, 0), 'cabeca': (-3, 0, 0), **PAN(-3), **fio(-5)}))
rv.separa_forro(m); rv.margem(m); e_ = mc.f(56, 232, 0); pinta, MED, OC, NO = olho_n(m, A, PL, 'rufarao', 'cabeca', e_[0], e_[1], 16.5, 12.5, 24, foco=(-.22, -.05), pup=(.24, .64), brilho=(.12, .34, .12, .22), solta=(.95, .5, 1), iris=((255, 220, 50), (252, 200, 24), (240, 160, 14)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.9, 2.0, .55, 1.5, -.3), folga=2))
