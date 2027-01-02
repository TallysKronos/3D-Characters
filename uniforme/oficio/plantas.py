"""Lavoura: 8 plantas do canteiro em 4 fases (0 broto, 1 crescendo, 2 quase, 3 pronta), uma por pe. Veios: as 7 rochas de minerar."""
from malha import *
from insumos import frutosol, aboboraf, milhof, capulho, vagem, espiga, raiz as raizf, seixo, rng
class Pe(Peca):
    def __init__(s, n): super().__init__(n, gira=22, alto=18); s.massa((0, 0, -.005), (.115, .115, .04), 'terra', 16, 5)
def broto(o, t=1., c='verde'): o.cano([(0, 0, 0), (.004, 0, .05*t), (0, 0, .10*t)], [.010, .007], 'musgo', 6, 5); [o.folha_((0, 0, .095*t), (k, -.25, .55), .10*t, .034*t, x, (0, -.3, 1), -.25) for k, x in ((-1, c), (1, 'musgo'))]; return o
def caule(o, P, r=.012, cor='verde2'): o.cano(P, [r*1.15, r, r*.6], cor, 7, 9); return o
def roseta(o, n, c, l, z=.03, abre=.6, cores=('verde', 'verde2', 'musgo'), cai=-.3): [o.folha_((0, 0, z), (np.cos(a), np.sin(a), abre), c*(1-.25*(i % 2)), l, cores[i % len(cores)], (0, 0, 1), cai, 7) for i, a in enumerate(np.arange(n)*2.4+.5)]; return o
def trigo(o, f):
    g = rng(3)
    for i in range((0, 9, 12, 12)[f]):
        a = i*2.4; r = .018+.05*np.sqrt(i/12); H = (.0, .30, .48, .55)[f]*g.uniform(.88, 1.08); p = np.array([np.cos(a)*r, np.sin(a)*r, 0]); d = np.array([np.cos(a)*.16, np.sin(a)*.16, 1]); c = ('musgo', 'musgo', 'musgo', 'palha')[f]; o.cano([p, p+d*H*.5, p+d*H], [.007, .005, .004], c, 5, 4); o.folha_(p+d*H*.35, (np.cos(a+1), np.sin(a+1), .9), .15, .014, 'verde' if f < 3 else 'palha', (0, 0, 1), -.35, 5); f >= 2 and espiga(o, p+d*H, d+[np.cos(a)*.15*(f == 3), 0, 0], (.8, 1.05)[f-2], '#ffdc6e>#dd9a30' if f == 3 else '#cfe07a>#8fb04a')
def erva(o, f): roseta(o, (0, 8, 13, 18)[f], (.0, .15, .2, .24)[f], .05, .03, .9, cai=-.35); [caule(o, [(0, 0, .03), (x*.5, y*.5, .2), (x, y, z)], .006) and [o.folha_((x, y, z), (np.cos(a), np.sin(a), .4), .035, .013, 'branco', (0, 0, 1), -.1, 4) for a in np.arange(5)*1.257] and o.massa((x, y, z+.006), .011, 'amarelo', 7, 5) for x, y, z in ((-.09, -.04, .31), (.10, -.02, .33), (.01, .08, .36), (.02, -.10, .29))[:4 if f == 3 else 0]]
def raiz(o, f):
    roseta(o, (0, 6, 9, 11)[f], (.0, .18, .26, .32)[f], .055, .07 if f > 1 else .03, 1.1, cai=-.3); f and [o.cano([(0, 0, .0), (np.cos(a)*.05, np.sin(a)*.05, .09)], .009, '#c9476f', 6, 3) for a in np.arange(5)*1.257]; f > 1 and o.massa((0, 0, .03), (.05, .05, .05) if f == 2 else (.078, .078, .07), '#f27f9b>#c9476f', 18, 9); f == 3 and [o.aro((0, 0, z), r, .0045, '#d9587c', n=18, k=4) for z, r in ((.045, .082), (.07, .070))]
def milho(o, f):
    H = (0, .40, .75, .95)[f]; caule(o, [(0, 0, 0), (.01, 0, H*.5), (0, 0, H)], .018)
    for i in range((0, 5, 8, 9)[f]): a = i*2.5+.4; z = H*(.12+.8*i/9); o.folha_((0, 0, z), (np.cos(a), np.sin(a), .75), .36*(1 if f > 1 else .7), .038, ('verde', 'verde2', 'musgo')[i % 3], (0, 0, 1), -.75, 9)
    if f > 1: [o.cano([(0, 0, H-.03), (np.cos(a)*.03, np.sin(a)*.03, H+.07), (np.cos(a)*.075, np.sin(a)*.075, H+.13)], [.005, .006, .002], 'palha', 5, 6) for a in np.arange(7)*.9]
    if f == 3: milhof(o, (.055, -.05, .50), (.45, -.3, 1), .95); milhof(o, (-.055, -.035, .38), (-.5, -.3, 1), .85)
    if f == 2: [o.massa((k*.04, -.03, z), (.022, .022, .06), 'musgo', 10, 6, gira(0, k*18, 0)) for k, z in ((1, .42), (-1, .32))]
def abobora(o, f):
    L = ((.0, .0), (.16, -.06), (-.15, -.08), (.05, .17), (-.13, .12), (.24, .10), (-.26, .02))[:(0, 4, 6, 7)[f]]
    for i, (x, y) in enumerate(L): z = .13+.04*(i % 3); caule(o, [(x*.2, y*.2, .01), (x*.6, y*.6, z*.5), (x, y, z)], .009); a = np.arctan2(y, x+.01); o.chapa(curva([(0, -.02), (.06, -.06), (.10, .0), (.07, .04), (.05, .09), (0, .075), (-.05, .09), (-.07, .04), (-.10, 0), (-.06, -.06), (0, -.02)], 40)[:-1]*(1.1 if f > 1 else .8), (x, y, z), ('verde2', 'verde', 'musgo')[i % 3], .005, .008, (np.cos(a)*.35, np.sin(a)*.35-.15, 1), lado=(x+.01, y, 0), crista=[(0, .02, .014)])
    if f == 2: [o.folha_((.10, -.15, .07), (np.cos(a), np.sin(a)-.2, .6), .07, .026, 'amarelo', (0, 0, 1), -.3, 5) for a in np.arange(5)*1.257]; aboboraf(o, (-.13, -.16, .04), .045, '#b9cf5a>#6f9a3a', False)
    if f == 3: aboboraf(o, (.09, -.19, .095), .125); aboboraf(o, (-.19, -.15, .07), .09)
def fruto(o, f):
    H = (0, .30, .5, .6)[f]; caule(o, [(0, 0, 0), (.02, 0, H*.5), (0, 0, H*.8)], .024 if f > 1 else .014, 'casca'); R_ = (0, .12, .2, .25)[f]; [o.massa((np.cos(a)*R_*.55, np.sin(a)*R_*.55, H*.85+z*R_), R_*.68, c, 16, 10) for a, z, c in ((.4, 0, 'verde2'), (2.5, .05, 'verde'), (4.5, -.02, 'verde'), (0, .55, 'musgo'))]; g = rng(2)
    for i in range((0, 14, 26, 30)[f]): a, e = i*2.4, g.uniform(-.3, 1.2); u = np.array([np.cos(a)*np.cos(e), np.sin(a)*np.cos(e), np.sin(e)]); o.folha_(u*R_*1.02+[0, 0, H*.88], u+[0, 0, .3], R_*.42, R_*.15, ('verde', 'musgo')[i % 2], (0, 0, 1), -.3, 4)
    if f == 2: [o.massa((x, y, z), .022, 'branco', 8, 6) for x, y, z in ((-.12, -.17, .5), (.10, -.18, .42), (.02, -.19, .58))]
    if f == 3: [frutosol(o, p, .062) for p in ((-.15, -.20, .55), (.12, -.22, .48), (.01, -.20, .71), (.25, -.05, .62), (-.25, .02, .68))]
def algodao(o, f):
    H = (0, .28, .48, .56)[f]; caule(o, [(0, 0, 0), (-.01, 0, H*.5), (.01, 0, H)], .014, 'escura' if f > 1 else 'verde2'); P = ((.15, -.05, .30), (-.15, -.06, .36), (.09, .12, .42), (-.07, .11, .28), (.01, 0, .57))
    for i, (x, y, z) in enumerate(P[:(0, 2, 5, 5)[f]]): z = z*(H/.56); caule(o, [(0, 0, z*.55), (x*.6, y*.6, z*.8), (x, y, z)], .008, 'escura' if f > 1 else 'verde2'); o.folha_((x*.6, y*.6, z*.8), (x*3, y*3-.3, .2), .13, .05, ('verde', 'verde2')[i % 2], (0, 0, 1), -.3); f == 3 and capulho(o, (x, y, z+.03), .058, (x, y, .5)); f == 2 and o.massa((x, y, z+.02), (.026, .026, .034), 'musgo', 10, 7)
    roseta(o, (0, 4, 4, 4)[f], .15, .055, .08, .5)
def cacau(o, f):
    H = (0, .34, .60, .80)[f]; r = (0, .014, .026, .034)[f]; caule(o, [(0, 0, 0), (.02, 0, H*.5), (0, 0, H)], r, 'casca'); [o.folha_((0, 0, H*(.97-.05*(i % 3))), (np.cos(a), np.sin(a), .55-.25*(i % 3)), (0, .20, .30, .36)[f], (0, .05, .07, .08)[f], ('verde2', 'verde', 'musgo')[i % 3], (0, 0, 1), -.45, 8) for i, a in enumerate(np.arange((0, 6, 10, 13)[f])*2.4)]
    if f >= 2: [vagem(o, (x, y, z), (x*.5, y*.5, -1), (.45, .72)[f-2], '#e0873c>#9c4526' if f == 3 else '#b9cf5a>#6f9a3a') and o.cano([(x*.3, y*.3, z+.07), (x, y, z+.06)], .008, 'casca', 6, 3) for x, y, z in ((.075, -.045, .46), (-.075, -.05, .34), (.03, .08, .30), (-.02, -.08, .56))[:2+2*(f == 3)]]
PLANTAS = dict(trigo=trigo, erva=erva, raiz=raiz, milho=milho, abobora=abobora, fruto=fruto, algodao=algodao, cacau=cacau)
def planta(k, f):
    def g(n): o = Pe(n); broto(o, 1., ('verde', 'musgo', 'verde')[len(k) % 3]) if f == 0 else PLANTAS[k](o, f); return o
    return g
def veio(k):
    def g(n):
        o = Peca(n, gira=24, alto=18); b = dict(pedra='pedra', cobre='#a08a80:pedra', carvao='pedra2', ferro='pedra2', cristal='#7f89a8:pedra', obsidiana='#4a4256:pedra', gelo='#a9bcd6:pedra')[k]; P = (((0, .1, .42), (.62, .5, .50)), ((-.55, -.12, .22), (.34, .32, .28)), ((.56, -.10, .26), (.34, .30, .32)), ((.12, -.48, .13), (.26, .2, .17))); S_ = list('pedra cobre carvao ferro cristal obsidiana gelo'.split()).index(k); [seixo(o, p, np.array(r)*(1+.10*np.sin(S_*2+i)), b, i*3+S_*5+1, 16, 9, .20) for i, (p, r) in enumerate(P)]; [seixo(o, (np.cos(a)*.95, np.sin(a)*.72-.05, .04), (.09, .075, .07), b, i+S_, 10, 6) for i, a in enumerate((3.6+S_*.3, 4.3+S_*.2, 5.5+S_*.1))]
        G = rng(5); sup = ((-.30, -.36, .55, 1), (.05, -.42, .38, 1), (.30, -.33, .62, 1), (-.02, -.22, .86, 1), (-.62, -.40, .28, .8), (.66, -.35, .34, .85), (.14, -.64, .2, .6), (-.45, -.02, .62, .8), (.42, .05, .80, .8))
        if k == 'pedra': [o.massa((x, y, z), (rx, rx*.8, .05), 'musgo', 14, 5) for x, y, z in ((-.05, .1, .88), (-.55, -.1, .46), (.52, -.08, .54)) for rx in (.24 if x == -.05 else .16,)]; [o.folha_((x, y, .0), (a, -.3, 1), .22, .03, c, (0, -1, 0)) for x, y, a, c in ((-.35, -.45, -.3, 'verde'), (-.30, -.46, .2, 'musgo'), (.42, -.48, .1, 'verde'), (.48, -.46, .5, 'verde2'))]
        elif k in ('cobre', 'ferro', 'carvao'): [o.massa((x, y, z), (.13*t, .10*t, .115*t), dict(cobre='cobre', ferro='prata', carvao='carvao')[k], 8, 5, gira(*G.uniform(0, 90, 3)), None, .8) for x, y, z, t in sup]
        else: c = dict(cristal='alma', obsidiana='obsidiana', gelo='gelo')[k]; [o.cristal((x*.8, y*.8, z*.85), (x*1.2, y*.9, 1.0 if y > -.3 else .6), (.50, .42, .36)[i % 3]*t, .10*t, c) for i, (x, y, z, t) in enumerate((*sup, (-.18, .10, .80, 1.25), (.16, .14, .82, 1.1)))]
        if k == 'obsidiana': [o.cano(Q_, [.006, .022, .006], 'brasa', 6, 9) for Q_ in ([(-.42, -.30, .30), (-.2, -.41, .24), (0, -.42, .34)], [(.2, -.40, .34), (.40, -.36, .30), (.52, -.38, .18)])]
        if k == 'gelo': [o.massa(p, r, 'branco', 16, 6) for p, r in (((0, .1, .88), (.34, .28, .09)), ((-.56, -.1, .46), (.2, .18, .07)), ((.56, -.08, .55), (.2, .17, .07)))]
        z = 0.; o.P = [dict(p, V=np.c_[p['V'][:, :2], np.maximum(p['V'][:, 2], 0)]) for p in o.P]; return o
    return g
TODAS = {**{f'planta-{k}-{f}': planta(k, f) for k in PLANTAS for f in range(4)}, **{f'veio-{k}': veio(k) for k in ('pedra', 'cobre', 'carvao', 'ferro', 'cristal', 'obsidiana', 'gelo')}}
