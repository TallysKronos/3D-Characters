"""1057 Tigre de Basalto (nome da ficha), adulto: dentes-de-sabre laranja de juba escura, asas de lona e duas manoplas de colunas de basalto com lava. Numero provisorio.
O volume mora em basalto_corpo.py. O punho direito carrega o peso do corpo (punho_vivo.finca); a bocarra e aberta em repouso, como na ficha."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from bolor_vivo import serra
from punho_vivo import finca
import basalto_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Tigre de Basalto', (2048, 2048), 34000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD); BASE = (-187, 465, 143)
for n_, pai, c in (('quadril', None, (0, 306, 0)), ('tronco', 'quadril', (0, 280, 10)), ('cabeca', 'tronco', (0, 172, 66)), ('queixo', 'cabeca', (0, 162, 92)), ('nuca', 'cabeca', (0, 104, 16)), ('laco', 'tronco', tuple(mc.NO_)), ('r1', 'quadril', (0, 292, -36)), ('r2', 'r1', (40, 306, -74))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD)
for n_, pai, c in (('vela', 'tronco', tuple(mc.B1)), ('vela2', 'vela', tuple(mc.B2)), ('coxa', 'quadril', (46, 304, 2)), ('canela', 'coxa', (91, 366, -8)), ('pe', 'canela', (97, 424, -36))): m.osso(n_, pai, p(*c), True)
LA, LAE, CR, CRE, BA, BAE, BAL, JU, JUE, JUL, LV, LVE, VE_, VEE, VR, VRE, VRL, OU, OUL, OUE, GO1, GO2, PR = map(c1, ('ff7a24', 'c9531a', 'f9e0bd', 'd2ab86', '484a68', '2e2f48', '6e7098', '4a4b69', '32334d', '686b92', 'ff9d10', 'd84a06', 'd8382c', 'a02219', '2f9e5c', '1b6c3e', '56c983', 'ffc21c', 'fff08a', 'd98a10', '4a1016', 'ec7474', '2a2838'))
def par3(b, s, l, y=.94, k=-.22): return lambda t: (t.cor(b), t.cor(s, t.n[..., 1] < k), t.cor(l, t.n @ uni(V(-.35, .75, .5)) > y), t.img)[-1]
def faceta(b, s, l):                                                       # uma cor por faceta: luz de cima e da esquerda
    def f(t): q = t.n @ uni(V(-.45, .70, .55)); t.cor(b); t.cor(s, q < -.02); t.cor(l, q > .70); return t.img
    return f
osso_, garra_c, verde_, juba_ = par3(CR, CRE, BCO, .97, -.30), faceta(CR, CRE, BCO), par3(VR, VRE, VRL, .93), par3(JU, JUE, JUL, .90, -.20)
def traco(t, x, y, a, b, w, onde, barriga=4.):
    """Listra em lente de a ate b (planos x, y), com a barriga para cima."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.hypot(*d); d /= L; u = ((x - a[0]) * d[0] + (y - a[1]) * d[1]) / L; v = (x - a[0]) * d[1] - (y - a[1]) * d[0]; M = onde & (u > 0) & (u < 1) & (abs(v - barriga * np.sin(np.pi * np.clip(u, 0, 1))) < w * np.sin(np.pi * np.clip(u, 0, 1)) ** .7); t.cor(PR, M)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(LA); t.cor(LAE, t.n[..., 1] < -.38); f = z > I(Y, [180, 260, 330], [36, 16, 0]); T_ = Y < 300
    t.cor(LAE, T_ & ~f & (b < 2) & (Y > 190) & (Y < 262))
    c = T_ & f & (b < I(Y, [170, 200, 240, 280, 330], [30, 40, 36, 24, 20]) + 6 * serra(Y / 24, 1)); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.30))
    c = (Y >= 296) & (z > -30) & poli(b, Y, [(-1, 290), (16, 304), (34, 326), (56, 340), (72, 356), (58, 362), (40, 352), (22, 346), (-1, 350)]) & (t.n[..., 0] * np.sign(a) < .55); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.35))
    F, C = t.n[..., 2] > -.25, t.n[..., 2] < .15
    for q0, q1, w in (((50, 300), (108, 336), 6.5), ((48, 322), (100, 354), 6)): traco(t, b, Y, q0, q1, w, F & (Y > 286) & (z > 0))
    for q0, q1, w in (((12, 230), (54, 206), 5.5), ((4, 254), (44, 224), 6), ((22, 262), (56, 250), 5), ((-20, 280), (20, 280), 4.5), ((42, 300), (92, 318), 5.5), ((44, 320), (98, 344), 5.5)): traco(t, b, Y, q0, q1, w, C & (z < 6), 4)
    for q0, q1, w in (((0, 318), (-34, 352), 6), ((-14, 306), (-48, 334), 6)): traco(t, z, Y, q0, q1, w, (t.n[..., 0] * np.sign(a) > .55) & (b > 78), 4)
    g_ = np.arctan2(b - 95, z + 36) / (2 * np.pi); e = Y > 412 - 20 * serra(g_, 6); t.cor(BA, e); t.cor(BAE, e & (t.n[..., 1] < -.20)); t.cor(BAL, e & (t.n @ uni(V(-.3, .85, .45)) > .955)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.45) & (Y > 100)); f = z > 78
    o = f & poli(b, Y, [(8, 107), (15, 94), (24, 88), (42, 90), (56, 98), (46, 106), (54, 114), (43, 118), (48, 128), (36, 128), (30, 121), (20, 122), (12, 116)]); t.cor(LA, o); t.cor(LAE, o & (t.n[..., 1] < -.30)); t.cor(CR, f & poli(b, Y, [(9, 107), (15, 100), (26, 97), (33, 100), (26, 104), (14, 109)]))
    c = (Y < I(b, [0, 5, 15, 24, 40], [84, 85, 95, 91, 97])) | (z < 84) & (Y < 128); t.cor(JU, c); t.cor(JUE, c & (t.n[..., 1] < -.2)); t.cor(GO1, (z > 88) & (Y > 131) & (Y < 176) & (b < 22) & ((t.n[..., 1] < -.35) & (Y < 150) | (t.n[..., 1] > .35) & (Y > 160) | (z < 131) & (Y > 135))); t.cor(CRE, (z > 160) & (b < 1.2) & (Y > 121) & (Y < 132)); return t.img
def orelha_(t): t.cor(JU); t.cor(JUE, t.n[..., 2] < -.4); t.cor(CR, (t.n[..., 2] > .60) & (t.v > .06) & (t.v < .72)); return t.img
def braco_(lado):
    def f(t):
        t.cor(LA); t.cor(LAE, t.n[..., 1] < -.35); q = np.cos(2 * np.pi * (t.u - .02))
        for v0, w in ((.24, .034), (.40, .030)): t.cor(PR, (abs(t.v - v0 - .05 * q) < w * np.clip(q - .15, 0, 1) ** .6) & (t.n[..., 0] * lado > .1))
        return t.img
    return f
def vela_(t):
    """Lona vermelha com o raio creme: t.v da raiz a ponta, t.u da vara a beira."""
    t.cor(VE_); t.cor(VEE, (t.u < .10) | (t.v < .05)); z_ = I(t.v, [0, .10, .20, .34, .44, .58, .66, .80, .86, .97], [.62, .44, .60, .38, .60, .40, .60, .42, .58, .46]); w = I(t.v, [.06, .12, .5, .9, .97], [0, .085, .115, .10, 0]); t.cor(CR, abs(t.u - z_) < w); return t.img
def rabo_(t): t.cor(LA); t.cor(LAE, t.n[..., 1] < -.30); c = t.v > .60 + .10 * serra(t.u, 5); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.30)); return t.img
laranja_ = liso(LA, LAE, -.25)
FO = dict(goela=u1('cabeca', liso(GO1, c1('30080e'), -.2), 1.), nariz=u1('cabeca', par3(BA, BAE, c1('8c8fb4'), .90), 1.), lingua=u1('queixo', liso(GO2, c1('bf4c52'), -.2), 1.), dentec=u1('cabeca', osso_, .9), denteb=u1('queixo', osso_, .9), sabre=u1('cabeca', osso_, 1.1), gema=u1('cabeca', faceta(OU, OUE, OUL), 1.2), orelha=u1('cabeca', orelha_, 1.), faixaD=u1('mao_D', liso(LV, LVE, -.80), .9), faixaE=u1('mao_E', liso(LV, LVE, -.80), .9), bochecha=u1('cabeca', par3(CR, CRE, CR, 2, -.25), .9), juba=u1('cabeca', juba_, .9), jubam=u1('cabeca', liso(JUE, JUE, -.9), .4), nuca=(('cabeca', 'nuca'), (.42,), juba_, .9), peito=u1('tronco', par3(CR, CRE, CR, 2, -.22), .9),
          vara=(('vela', 'vela2'), (.42,), osso_, .9), alca=(('tronco', 'vela'), (.90,), osso_, .8), alcat=(('vela', 'tronco'), (.15,), osso_, .8), bolav=u1('vela', osso_, .9), bolat=u1('vela2', osso_, .9), aneisv=u1('vela', osso_, .7), aneist=u1('vela2', osso_, .7), vela=(('vela', 'vela2'), (.42,), vela_, 1.5), laco=u1('laco', verde_, .9), pontal=u1('laco', verde_, .9), rabo=(('r1', 'r2'), (.42,), rabo_, 1.), rabop=u1('r2', par3(CR, CRE, CR, 2, -.25), .9), rabob=u1('r1', laranja_, .9), unha=u1('pe', garra_c, 1.),
          bracoD=(('tronco', 'braco_D', 'antebraco_D'), (.14, .62), braco_(-1), 1.1), bracoE=(('tronco', 'braco_E', 'antebraco_E'), (.14, .60), braco_(1), 1.1), tufo=u1('antebraco_D', par3(CR, CRE, CR, 2, -.25), .9), colD=u1('mao_D', faceta(BA, BAE, BAL), .9), colE=u1('mao_E', faceta(BA, BAE, BAL), .9), lavaD=u1('mao_D', liso(LV, LVE, -.75), .6), lavaE=u1('mao_E', liso(LV, LVE, -.75), .6), palmaE=u1('mao_E', liso(BA, BAE, -.2), .8), garraD=u1('mao_D', garra_c, 1.1), garraE=u1('mao_E', garra_c, 1.1))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'queixo' if nome in ('queixo', 'barba') else 'cabeca'
    return 'pe' if nome in ('pe', 'dedo') else ('quadril' if a < 34 else 'coxa' if Y < 364 else 'canela' if Y < 424 else 'pe') if nome == 'coxa' else 'tronco' if Y < 280 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.2), corpo=(corpo_, 1.2)), FO)
pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [suave_((Y - 146) / 24) * suave_((z - 84) / 18)])
T = Torto(m, A, JE, JD); RB = lambda x=0, y=0, z=0: {'r1': (x * .6, y, z), 'r2': (x, y * 1.5, z)}; VE = lambda x=0, y=0, z=0, k=1.4: {**lados('vela', (x, y, z)), **lados('vela2', (x * k, y * k, z * k))}; NU = lambda x=0, z=0: {'nuca': (x, 0, z)}; LC = lambda x=0, z=0: {'laco': (x, 0, z)}
ALTO = ((.62, .72, .10), (.18, .98, .10))
def golpe(Z, pn):                                                          # ergue o punho apoiado acima da cabeca e o crava no chao, mais a frente
    arma = {**Z, **T.r(((.97, -.08, -.22), (.95, -.34, .12)), ALTO), **pes((.08, 0, .16, 0), (.12, 0, -.20, 0)), 'baixa': .10, 'leva': -.06, 'quadril': (-4, -10, 0), 'tronco': (-16, -20, 0), 'cabeca': (2, 26, 0), **RB(-8, 8), **VE(-6, -8, 10), **NU(7), **LC(-9)}
    bate = {**Z, **T.r(((.95, -.10, -.28), (.96, -.30, -.05)), ((.10, -.60, .80), (.0, -.95, .30))), **pes((.10, 0, -.16, 10), (.08, 0, .26, 0)), 'baixa': .30, 'leva': .14, 'quadril': (6, 10, 0), 'tronco': (22, 16, 0), 'cabeca': (-22, -18, 0), **RB(12, -8), **VE(8, 10, -9), **NU(-8), **LC(16)}
    return cena((0, Z), (.27, arma), (.35, {**arma, 'baixa': .14, 'tronco': (-19, -23, 0), **VE(-7, -10, 12)}), (.52, bate, 'cai'), (.59, {**bate, 'baixa': .26, 'tronco': (19, 15, 0), **RB(-5, -4), **VE(-4, -4, 5), **NU(5), **LC(-8)}, 'bate'), (.68, {**bate, **RB(3, -3), **VE(2, 2, -2), **LC(4)}), (.86, {**Z, 'baixa': .08, **pes((.02, .05, -.05, 0), (.02, 0, .08, 0)), **RB(0, 2)}), (1, Z))
def festa(f, h, g): return {**T.r(((.97, .02 + .22 * h, .06), (.96, -.30 + .12 * h, .16)), ((.78, .35 + .5 * h, .10), (.42, .88, .20))), **RB(-9 * h + 7 * g, 10 * S(f, 1)), **VE(-5 * h, -8 * h + 5 * g, 12 * h - 6 * g), **NU(7 * h - 5 * g), **LC(-14 * h + 12 * g)}
T.anima(golpe, {'nuca': (1.6, 0, 1.2), 'laco': (4, 0, 3), 'r1': (2, 4, 0), 'r2': (3, 7, 0), 'vela': (1, 1.6, 2), 'vela2': (1.2, 2.4, 2.6)}, dict(espera=3.2, andar=1.5, ataque=1.9, vitoria=1.9, queda=2.4), (((.95, -.10, -.25), (.95, -.38, .10)), None), (((.70, -.62, .34), (.30, -.72, .62)), None), festa, 17, .5); rv.fecha_boca(m)
# natural: fareja, ergue o punho livre, bate no peito e ruge para o alto com as asas abertas. reacao: abaixa a cabeca, encosta e balanca o rabo
pt = lambda e: {**T.r(((.55, -.72, .42 + .10 * e), (-.72, .12 + .1 * e, .68)), None), 'baixa': .05 - .02 * e, 'tronco': (2 - 3 * e, 4 * e, 0), 'cabeca': (-3 - 4 * e, 0, 3 * e), **LC(7 * e), **NU(3 * e)}
ru = {**T.r(((.97, .04, -.10), (.97, -.24, .12)), None), 'baixa': .10, 'quadril': (2, 0, 0), 'tronco': (-7, 6, 0), 'cabeca': (-20, 0, 0), **RB(-9, 0), **VE(-6, -12, 13), **LC(-8), **NU(9)}
gesto_b(m, 'natural', 144, (16, {'baixa': .06, 'tronco': (5, -4, 0), 'cabeca': (15, -12, 0), **RB(2, 5)}), (28, {'baixa': .05, 'tronco': (4, 3, 0), 'cabeca': (13, 10, 3), **RB(2, -5)}), (44, pt(1)), (52, pt(-1), 'cai'), (60, pt(1)), (68, pt(-1), 'cai'), (80, {'baixa': .13, 'tronco': (9, 2, 0), 'cabeca': (15, 0, 0), **VE(4, 6, -6)}), (94, ru, 'bate'), (103, {**ru, 'cabeca': (-21, 6, 2), **VE(-4, -9, 10)}), (112, {**ru, 'cabeca': (-21, -6, -2), **VE(-6, -12, 13)}), (120, {**ru, 'cabeca': (-18, 0, 0), **LC(4)}), (134, {'baixa': .02, 'tronco': (1, 0, 0), 'cabeca': (2, 0, 0), **LC(-2)}))
af = {'baixa': .16, 'quadril': (4, 0, 0), 'tronco': (12, 8, 0), 'cabeca': (12, 10, 10), **RB(-6, 16), **VE(3, 5, -5), **LC(5)}
gesto_b(m, 'reacao', 96, (10, {'baixa': .055, 'tronco': (-1, 0, 0), 'cabeca': (-6, 4, 0), **VE(-3, -3, 4)}), (30, af), (40, {**af, 'cabeca': (9, 12, 14), **RB(-6, -16)}), (50, {**af, 'cabeca': (13, 8, 8), **RB(-6, 16)}), (60, {**af, 'cabeca': (9, 12, 13), **RB(-6, -14)}), (70, {**af, 'cabeca': (12, 9, 9), **RB(-5, 12)}), (85, {'baixa': .05, 'tronco': (0, 0, 0), 'cabeca': (-2, 0, 0), **LC(-2)}))
# ---- o punho direito: plantado no parado e nos gestos, terceira perna ao andar, martelo no golpe
su = suave_; fixo = lambda f: (1., 0, 0, 0, 0, 0)
def passo_p(f):
    from anima import passada
    L = (424 - 304.); c = np.sin(np.radians(17)) * 1.9 * L; x = passada(f + .02, c / L, .15, .62); return (1., 20, x[1] * L, x[2] * L + 14, 6 * np.sin(np.pi * np.clip(((f + .02) % 1 - .62) / .38, 0, 1)), 0)
def martelo(f):
    sobe, desce = su(f / .13), su((f - .39) / .14); volta = su((f - .70) / .20); w = 1 - sobe + desce * (1 - 0); fz = 44 * desce * (1 - volta); return (float(np.clip(w, 0, 1)), 28 * desce * (1 - volta), 34 * np.sin(np.pi * volta) + 30 * sobe * (1 - desce), fz, 8 * np.sin(np.pi * volta), 0)
def pulo_v(f): return (float(1 - su(f / .16) + su((f - .84) / .16)), 0, 0, 0, 0, 0)
finca(m, A, 'D', BASE, dict(espera=fixo, natural=fixo, reacao=fixo, dano=lambda f: (1., 0, 10 * np.sin(np.pi * np.clip(f / .3, 0, 1)), -16 * su(f / .16) * (1 - su((f - .55) / .45)), 0, 0), queda=lambda f: (1., 0, 0, 16 * su((f - .1) / .3), 0, 0), andar=passo_p, ataque=martelo, vitoria=pulo_v))
CX = caras_n(1.05, 1.8, .7, .75, -.3)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'basalto', 'cabeca', 18.5, 113, 9.8, 5.6, 20, foco=(-.02, .0), pup=(.15, .50), volta='ff7a24', cor='7fe0a4', brilho=(.16, .36, .14, .22), de=(134, (.46, .12, .88)), iris=((150, 238, 180), (52, 176, 104), (16, 92, 54)))
if __name__ == '__main__': ok = grava(m, __file__, pinta, MED, CX, folga=2); print('punho cede %.1f pontos, tomba %.1f graus' % (m.finca['cede'], m.finca['tomba'])); sys.exit(ok)
