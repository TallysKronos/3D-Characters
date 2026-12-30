"""1056 Aurivento, lendario do vento: dragao-passaro branco e dourado de asas gigantes que arrastam no chao quando ele esta parado. Montaria voadora de Kronasta. Nome e numero provisorios.
O volume mora em aurivento_corpo.py; as asas, em voo_vivo.py; os clipes de voo montado, em 1056_aurivento_voo.py. Bico sempre fechado, como na arte."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import voo_vivo as vv
import aurivento_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Aurivento', (2048, 2048), 34000, min_tri=300)
JE = (mc.OM, mc.CO_, tuple(mc.PC)); JD = tuple((-q[0], q[1], q[2]) for q in JE); CA = mc.CAUDA
for n_, pai, c in (('quadril', None, (0, 298, 10)), ('tronco', 'quadril', (0, 262, 26)), ('pesc1', 'tronco', (0, 182, 27)), ('pesc2', 'pesc1', (0, 150, 9)), ('cabeca', 'pesc2', (0, 125, 16)), ('halo', 'cabeca', (0, 120, 10)), ('c1', 'quadril', (0, 306, -12)), ('c2', 'c1', CA[2]), ('c3', 'c2', CA[4]), ('c4', 'c3', CA[6]), ('c5', 'c4', CA[8])): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD)
for n_, pai, c in (('coxa', 'quadril', (24, 292, 8)), ('canela', 'coxa', (41, 370, -12)), ('pe', 'canela', (43, 440, -5)), ('asa1', 'tronco', (46, 195, -10)), ('asa2', 'asa1', (113, 132, -88)), ('asa3', 'asa2', (112, 30, -72))): m.osso(n_, pai, p(*c), True)
PAI = dict(p1='asa3', p2='asa3', p3='asa3', p4='asa3', pu='asa3', pm='asa3', pc='asa3', sa='asa2', sd='asa2', sf='asa3', se='asa1', sb='asa1', sc='asa1')
for c, L in mc.CAD.items():
    for i, q in enumerate(L): m.osso(f"{c}{'abc'[i]}", PAI[c] if not i else f"{c}{'abc'[i - 1]}", p(*q), True)
BR, BR2, LI, LI2, LM, LMF, LC, OU, OUE, OUF, OUL, AZ_, AZC, AZE_, TT_ = map(c1, ('fcf0e8', 'eee2e4', 'b5a5c4', '9a89b0', '9c8db8', '75669a', 'cdbfda', 'f2b92f', 'c07f16', '8f5a14', 'ffe58a', '7fb2f6', 'd8ecff', '4a7fd8', '2c1c24'))
def ouro(t, k=-.18, y=.95): n = t.n; t.cor(OU); t.cor(OUE, (n[..., 1] < k) | (n @ uni(V(.55, -.25, -.35)) > .55)); t.cor(OUF, n[..., 1] < -.72); t.cor(OUL, n @ uni(V(-.35, .75, .5)) > y); return t.img
def pena_(b, s, f, bi, si, linha=.0, corte=.70):
    """Pena: lado de fora b com a beira s, raiz f; por dentro bi e si."""
    def g(t):
        fora = t.u < .5; x = np.where(fora, t.u * 2, 2 - t.u * 2); q = corte + .16 * np.sin(np.pi * t.v); t.cor(b); t.cor(s, (x > q) | (t.v < .16)); t.cor(f, t.v < .09); d = ~fora; t.cor(bi, d); t.cor(si, d & ((x < 1 - q + .10) | (t.v < .20))); t.cor(s, fora & (abs(x - .40 - .05 * t.v) < .022) & (t.v > .30) & (t.v < .86)); return t.img
    return g
branca = pena_(BR, LI, LI2, BR, LI); lilas_ = pena_(LM, LMF, LMF, LC, LM, corte=.66); clara = pena_(LC, LM, LM, BR, LI)
def pena_ouro(t): fora = t.u < .5; x = np.where(fora, t.u * 2, 2 - t.u * 2); t.cor(OU); t.cor(OUE, x > .62); t.cor(OUF, x > .90); t.cor(OUL, (abs(x - .34) < .07 * np.sin(np.pi * np.clip((t.v - .2) / .7, 0, 1))) & (t.v > .2) & (t.v < .9)); return t.img
def pluma(t): t.cor(BR); t.cor(LI, (t.n[..., 1] < -.25) | (t.v < .10)); t.cor(LI2, t.n[..., 1] < -.70); return t.img
def fita_(t): q = abs((t.u * 4) % 1 - .5); t.cor(BR); t.cor(LI, (t.n[..., 1] < -.35) | (q > .42)); t.cor(LI2, t.n[..., 1] < -.80); return t.img
def pesc_(t):
    x = abs(t.n[..., 0]); f = t.n[..., 2] > .30; q = (t.v * 7 - .55 * x) % 1; ouro(t, -.45); t.cor(OUF, q < .10); t.cor(OUE, (q > .10) & (q < .34)); g = f & (x < .62); h = (t.v * 7 + .9 * x) % 1; t.cor(BR, g); t.cor(LI, g & (h < .36)); t.cor(LI2, g & (h < .08)); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); n = t.n[..., 1]; t.cor(BR); t.cor(LI, (n < -.42) | (Y > 356) | (t.oc > .60)); t.cor(LI2, (n < -.75) | (Y > 366)); fr = t.n[..., 2] > .05
    y = poli(b, Y, [(-1, 200), (14, 198), (26, 201), (30, 209), (25, 221), (18, 235), (10, 250), (-1, 262)]) & fr; t.cor(OU, y); t.cor(OUE, y & ((n < -.12) | (b > I(Y, [198, 209, 221, 235, 262], [22, 26, 20.5, 14, 0])))); t.cor(OUL, y & (abs(b - I(Y, [198, 209, 221, 235, 262], [16, 21, 16, 10, -3])) < 1.) & (Y < 246))
    w = I(Y, [236, 262, 290, 326], [21, 15, 15, 0]); v = fr & (Y > 232) & (Y < 326) & (b < w) & ~y; t.cor(BR, v); k = Y + b * 1.5
    for y0 in (262, 292): t.cor(OU, v & (abs(k - y0) < 5)); t.cor(OUE, v & (k - y0 > 2) & (k - y0 < 5))
    t.cor(OU, v & (b > w - 5.5)); t.cor(OUE, v & (b > w - 2)); t.cor(OU, v & (Y > 304)); t.cor(OUE, v & (Y > 304) & (n < -.2)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); ouro(t, -.35, .93); j = (Y > 130 - np.clip((z - 20) * .06, 0, 3)) & (z < 52) | (Y > 137 + (z - 52) * .30) & (z < 60); t.cor(BR, j); t.cor(LI, j & (t.n[..., 1] < -.30)); t.cor(LI2, j & (t.n[..., 1] < -.75))
    t.cor(OUF, (abs(Y - (137.2 + (z - 50) * .33)) < .75) & (z > 42) & (z < 79)); t.cor(TT_, (np.hypot((z - 68) / 2.4, (Y - 133.5) / .9) < 1) & (b > 2)); t.cor(OUE, (b < 1.2) & (Y < 126) & (z > 40)); t.cor(OUF, poli(b, Y, [(4, 121), (9, 118), (19, 113), (19, 116), (10, 121.4), (5, 124)]) & (z > 30)); return t.img
def gema(t): n = t.n; t.cor(AZ_); t.cor(AZE_, (n[..., 1] < -.25)); t.cor(AZC, (n[..., 1] > .30) & (abs(n[..., 0]) < .60)); t.cor(BCO, n @ uni(V(-.30, .55, .70)) > .955); return t.img
def gema_c(t): x, y = t.v, t.u; t.cor(AZ_); t.cor(AZE_, t.v < .55); t.cor(AZC, t.v > .78); t.cor(BCO, (t.v > .66) & (t.v < .92) & (abs(t.u - .60) < .10)); return t.img
def frac(tag, nos):                                                       # onde, no comprimento da pena, cai cada junta
    C = mc.A.PENA[tag]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; return tuple(float(s[np.linalg.norm(C - q, axis=1).argmin()] / s[-1]) for q in nos)
def fp(tag, c, pinta, dens=1.1): k = mc.CAD[c]; os_ = tuple(f"{c}{'abc'[i]}" for i in range(len(k))); on = [min(x, .84) for x in frac(tag, k[1:])]; return ((os_, tuple(on), pinta, dens) if len(k) > 1 else u1(os_[0], pinta, dens))
FO = {**{t: fp(t, c, q) for t, c, q in (('lA', 'p1', branca), ('lB', 'p1', branca), ('ouA', 'p1', pena_ouro), ('ouC', 'p2', pena_ouro), ('lC', 'p2', branca), ('lD', 'p3', branca), ('lE', 'p3', branca), ('sF', 'p4', clara), ('uA', 'pu', branca), ('uB', 'pu', branca), ('mA', 'pm', branca), ('ouB', 'pm', pena_ouro), ('ouD', 'pc', pena_ouro), ('cC', 'pc', branca), ('cA', 'pc', branca), ('cB', 'pc', branca), ('sA', 'sa', lilas_), ('vA', 'sa', clara), ('wE', 'sf', clara), ('iA', 'pu', branca), ('iB', 'pm', branca), ('iG', 'pc', pena_ouro), ('iC', 'pc', branca), ('wA', 'sd', clara), ('wB', 'sd', lilas_), ('wC', 'sb', lilas_), ('wD', 'se', lilas_), ('sB', 'sb', lilas_), ('vB', 'se', clara), ('sC', 'sc', lilas_), ('sD', 'sc', lilas_), ('vC', 'sc', clara))},
      'arco': (('asa1', 'asa2', 'asa3'), (.50, .92), ouro, 1.1), 'foice': u1('asa3', ouro, 1.1), 'arcogA': u1('asa2', ouro, .9), 'arcogB': u1('asa1', ouro, .9), 'pesc': u1('pesc1', pesc_, 1.5), 'coroa': u1('cabeca', ouro, 1.1), 'bochecha': u1('cabeca', pluma, 1.1), 'halo': u1('halo', ouro, 1.1), 'halog': u1('halo', gema, 1.3), 'gemap': u1('tronco', gema, 1.5), 'mold': u1('tronco', ouro, 1.), 'mold2': u1('tronco', ouro, .9), 'gola': u1('tronco', pluma, 1.1), **{f'dorso{l}{q}': u1('tronco' if q == 'T' else 'quadril', branca, 1.) for l in ('', 'l') for q in 'TQ'}, 'coxap': u1('coxa', branca, 1.), 'cauda': u1('c1', fita_, 1.1), **{f'cp{x}': (('quadril', 'c1', 'c2'), (.20, .60), branca, 1.) for x in 'ABC'}, 'anelc': u1('c5', ouro, 1.1), 'anele': u1('c5', ouro, 1.), 'gemac': u1('c5', gema, 1.4),
      'braco': (('tronco', 'braco', 'antebraco'), (.10, .50), lambda t: (ouro(t), t.cor(BR, (abs(t.n[..., 0] - .2) < .34) & (t.n[..., 2] > 0) & (t.v > .08) & (t.v < .44)), t.img)[-1], 1.2), 'cotov': u1('antebraco', ouro, .9), 'punho': u1('mao', ouro, 1.1), 'gemam': u1('mao', gema, 1.3), 'palma': u1('mao', ouro, 1.), 'dedo': u1('mao', ouro, .9), 'dedou': u1('mao', ouro, 1.), 'canela': u1('canela', ouro, 1.), 'arop': u1('canela', ouro, .9), 'arope': u1('canela', ouro, .8), 'peito': u1('pe', ouro, .9), 'dedop': u1('pe', ouro, .9), 'dedopu': u1('pe', ouro, 1.), 'sela': u1('tronco', pluma, 1.), 'alca': u1('tronco', ouro, .9)}
def osso(parte, nome, q):
    a, Y, z = q
    return 'cabeca' if parte == 'cabeca' else 'tronco' if nome == 'ombro' or nome == 'tronco' and Y < 268 else 'quadril' if nome == 'tronco' or a < 28 else 'coxa'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 3.4), corpo=(corpo_, 1.5)), FO)
cadeia(m, 'pesc1', [(0, 'tronco'), (.30, 'pesc1'), (.68, 'pesc2'), (.98, 'cabeca')]); cadeia(m, 'c1', [(0, 'c1'), (.30, 'c2'), (.53, 'c3'), (.80, 'c4'), (1., 'c5')])
# ---- asas: direcao de repouso e angulo aberto de cada osso
o3 = {n: V(*c) for n, _, c in m.ossos}; dif = lambda a, b: uni(o3[b + '_E'] - o3[a + '_E']); N0 = V(mc.NF[0], 0, mc.NF[2]); PT = {'p1c': (54, 22, -88), 'p2c': (70, 16, -108), 'p3c': (30, 28, -34), 'p4c': (-46, 26, 10), 'pub': (72, 122, -96), 'pmb': (80, 165, -112), 'pcb': (30, 200, -50), 'sab': (8, 96, -8), 'sdb': (4, 150, 0), 'sfb': (8, 180, -6), 'sea': (10, 130, -10), 'sba': (22, 144, -14), 'sca': (10, 80, -18)}
PT = {k: uni(V(v[0], -v[1], v[2])) for k, v in PT.items()}
NOS = dict(asa1=('tronco', dif('asa1', 'asa2'), -30, 0., 0), asa2=('asa1', dif('asa2', 'asa3'), -42, .03, .05), asa3=('asa2', uni(V(86, -84, -92)), 6, .06, .10))
for c, a, b_, c_ in (('p1', 10, 15, 24), ('p2', 26, 32, 42), ('p3', 42, 48, 56), ('p4', 58, 63, 68), ('pu', 1, 7, 0), ('pm', 17, 23, 0), ('pc', 33, 38, 0), ('sf', 66, 69, 0), ('sd', 73, 76, 0), ('sa', 81, 84, 0), ('sb', 87, 0, 0), ('se', 92, 0, 0), ('sc', 98, 0, 0)):
    k = len(mc.CAD[c]); q = [f"{c}{'abc'[i]}" for i in range(k)]
    for i, (o, g) in enumerate(zip(q, (a, b_, c_))): NOS[o] = (PAI[c] if not i else q[i - 1], dif(o, q[i + 1]) if i + 1 < k else PT[o], g, (.05 if c[0] == 's' else .10) + .055 * i, .15 + .12 * i)
_u = lambda n, k=.5: tuple(uni(V(*n) * (1 - k) + V(0, k, 0)))
for c in ('p1c', 'p2c', 'p3c'): NOS[c] = (*NOS[c], _u(N0))
for c, k in (('p4a', 0), ('p4b', .1), ('p4c', .5)): NOS[c] = (*NOS[c], _u((.30, 0, .95), k))
W = vv.Asas(m, K, N0, NOS, ('p1', 'p2', 'p3', 'p4'), dict(p1={'pua': .55, 'pma': .85}, p2={'pca': .85}, p3={'saa': .6}), ('c1', 'c2', 'c3'), {c: V(*A.p(*mc.A.PENA[t][-1])) for c, t in (('p1', 'lA'), ('p2', 'ouC'), ('p3', 'lD'), ('p4', 'sF'))}); vv.liga(W); from voo_vivo import PernasAsa
def rumo_c(*D):
    """Cauda solta: para onde aponta cada pedaco, no mundo do quadril."""
    q = [V(*A.p(*c)) for c in (CA[0], CA[2], CA[4], CA[6], CA[8], mc.AN)]; R, g = {}, (0., 0., 0., 1.)
    for i, d in enumerate(D): d0 = uni(q[i + 1] - q[i]); h = vira(d0, uni(V(*d))); R[f'c{i + 1}'] = qmul(inv(g), h); g = h
    return R
from anima import inv
from lowpoly import qmul, vira
ATRAS = rumo_c((0, -.78, -.62), (0, -.42, -.90), (0, -.10, -1), (0, .02, -1), (0, .10, -1))
RB = lambda x=0, y=0, z=0: {'c4': (x, y, z), 'c5': (x * 1.4, y * 1.4, z)}; HA = lambda x=0, y=0, z=0: {'halo': (x, y, z)}
class Ave(Torto):
    def anima(s, golpe, mexe, tempos, dor, fim, festa, passo=20, pesado=0.):
        from corpos import pula
        soma = lambda q, d: tuple(uni(V(*q) + V(*d)))
        def par_(f, k):
            a, b = S(f, k), S(f, k, -.13); (cE, fE), (cD, fD) = s.R['E'], s.R['D']; q = .05 if k == 1 else .10; return s.r((soma(cE, (0, q * a, q * .6 * b)), soma(fE, (0, q * 1.3 * b, q * a))), (soma(cD, (0, q * b, -q * .6 * a)), soma(fD, (q * 1.2 * S(f, k, -.25), 0, q * 1.6 * b))))
        esp = lambda f: {**par_(f, 1), **W.pousa(f, 1, (7, 5)), **lados('asa1', (1.2 * S(f, 1, -.1), 0, 1.4 * S(f, 1, -.06)))}
        def anda(f): return {**par_(f, 1), **W.pousa(f, 2, (5, 9), 34), '@rabo': (0, 0, 0, 0, 0), **{o: qmul(q, quat((0, (6 + 4 * i) * S(f, 1, -.12 * i), 2 * S(f, 2, -.1 * i)))) for i, (o, q) in enumerate(ATRAS.items())}, **lados('asa1', (2 * S(f, 2, -.1), 0, 2 * S(f, 2, -.05)))}
        def dano(f): w = suave_(f / .24) * (1 - suave_((f - .5) / .5)); v_ = suave_(f / .40) * (1 - suave_((f - .45) / .55)); return {**s.r(dor[0], dor[1], w, w), **W.pousa(0, 1, (7, 5), 24 * v_), **lados('asa1', (0, 0, -7 * v_))}
        def queda(f): w = suave_((f - .04) / .40); return {**s.r(fim[0], fim[1], w, w), **W.pousa(0, 1, (7, 5), 0, 0), **lados('asa1', (0, 0, -14 * w))}
        s.base = esp(0); base = s.base
        def ataque(Z, pn): return golpe({**Z, **base}, pn)
        anima_bipede(s.m, ((.6, -.6, .3), (.3, -.3, .9)), queda='joelho', passo=passo, pesado=pesado, mexe=mexe, tempos=tempos, cenas=dict(ataque=ataque), troca=dict(espera=esp, andar=anda, dano=dano, queda=queda, vitoria=lambda f: (lambda hg: festa(f, *hg))(pula(f))))
T = Ave(m, A, JE, JD); solto = {**{k: (0, 0, 0, 0, 0) for k in W.pousa()}, '@rabo': (0, 0, 0, 0, 1)}; par2 = lambda c, f: ((c, f), (c, f))
def golpe(Z, pn):                                                          # abre as asas como um brasao, ergue-se e bate as duas para a frente: vendaval com as garras
    sobe = {**Z, **solto, **W.abre(30, fecha=-9), **T.r(*par2((.86, .10, -.40), (.70, .70, -.10))), **pes((.08, 0, .06, 0), (.10, 0, -.14, 0)), 'baixa': .03, 'leva': -.03, 'quadril': (-6, 0, 0), 'tronco': (-13, 0, 0), 'cabeca': (4, 0, 0), **HA(8)}
    alto = {**sobe, **W.abre(40, fecha=-12), 'tronco': (-16, 0, 0), 'cabeca': (0, 0, 0), 'baixa': .10}
    bate = {**sobe, **W.abre(-50, leque=.6, fecha=-12, inclina=26), **T.r(*par2((.30, -.20, .93), (-.18, .10, .98))), **pes((.08, 0, -.20, 12), (.08, 0, .34, 0)), 'baixa': .20, 'leva': .16, 'quadril': (6, 0, 0), 'tronco': (16, 0, 0), 'cabeca': (-24, 0, 0), **HA(-12)}
    segue = {**bate, **W.abre(-66, leque=.55, fecha=-8, inclina=30), 'tronco': (19, 0, 0), 'baixa': .24, **HA(6)}
    return cena((0, Z), (.20, sobe), (.29, alto), (.50, bate), (.60, segue), (.72, {**segue, **W.abre(-40, leque=.7, fecha=-4, inclina=20), 'baixa': .18}), (.93, {**Z, 'baixa': .05, **HA(-3)}), (1, Z))
def festa(f, h, g): return {**T.r(*par2((.80, .20 + .5 * h, .20), (.42, .88, .25))), **solto, **W.abre(pulso=lambda at: 14 + 26 * S(f, 2, -.02 - at), fecha=-9), **RB(2 * S(f, 2), 6 * S(f, 1, -.1)), **HA(-8 * h + 6 * g)}
T.anima(golpe, {'halo': (2, 0, 1.6), 'c4': (0, 4, 0), 'c5': (3, 6, 0), 'pub': (1, 0, .8), 'pmb': (1, 0, .8), 'pcb': (1, 0, .8), 'sba': (2, 0, 1.4), 'sca': (2, 0, 1.4), 'sab': (2, 0, 1.4), 'sdb': (1, 0, 1), 'sfb': (1, 0, 1), 'sea': (2, 0, 1.4)}, dict(espera=3.4, andar=1.3, ataque=2.7, vitoria=1.9), par2((.86, -.10, .40), (.60, .55, .60)), par2((.42, -.80, .42), (.10, -.80, .58)), festa, 18, .3); rv.fecha_boca(m)
# natural: abre as asas inteiras, sacode as penas e deixa cair de volta no chao. reacao: abaixa o pescoco e oferece as costas para montar
GP = lambda n, k, *c: gesto_b(m, n, k, *[(q[0], {**W.pousa(), **q[1]}) for q in c])
ab = lambda f=0., **k: {**solto, **W.abre(f, **{'fecha': -9, **k})}
GP('natural', 150, (22, {**ab(14), 'baixa': .02, 'tronco': (-8, 0, 0), 'cabeca': (-10, 0, 0), **HA(6)}), (34, {**ab(24, frente=6), 'baixa': -.01, 'tronco': (-11, 0, 0), 'cabeca': (-14, 0, 0), **HA(8)}), (46, {**ab(-4), 'baixa': .08, 'tronco': (2, 0, 0), 'cabeca': (6, 0, 0), **HA(-6)}), (58, {**ab(18), 'baixa': .01, 'tronco': (-8, 0, 0), 'cabeca': (-8, 6, 0), **HA(5)}), (72, {**ab(2), 'baixa': .06, 'tronco': (0, 0, 0), 'cabeca': (4, 0, 0), **HA(-3)}), (98, {'baixa': .05, 'tronco': (3, 0, 0), 'cabeca': (6, 0, 0)}), (114, {'baixa': .02, 'cabeca': (4, 26, 0)}), (128, {'baixa': .02, 'cabeca': (10, 30, 6)}), (140, {'baixa': .015, 'cabeca': (0, 6, 0)}))
of = {'baixa': .42, 'leva': .02, 'quadril': (18, 0, 0), 'tronco': (24, 0, 0), 'cabeca': (4, 0, 0), **T.r(*par2((.50, -.80, .35), (.22, -.95, .25))), **HA(-6)}
GP('reacao', 110, (12, {'baixa': .0, 'tronco': (-3, 0, 0), 'cabeca': (-6, 10, 0), **HA(4)}), (36, of), (56, {**of, 'cabeca': (2, 34, 4)}), (74, {**of, 'cabeca': (6, 30, -4)}), (92, {'baixa': .10, 'tronco': (5, 0, 0), 'cabeca': (-4, 0, 0), **HA(3)}))
CX = caras_g(.55, .95, 1.0, .3, -.35, {})
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'aurivento', 'cabeca', 10.6, 124.0, 5.0, 3.1, 18, de=(48.5, (.80, .16, .58)), foco=(-.05, .0), pup=(.12, .60), volta='8f5a14', cor='a9d8ff', brilho=(.20, .36, .16, .24), solta=(.8, .5, 1), iris=((176, 222, 255), (96, 160, 240), (28, 58, 150)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CX, folga=2))
