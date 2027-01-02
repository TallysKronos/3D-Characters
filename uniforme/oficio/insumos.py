"""Os 24 materiais da bolsa de oficio."""
from malha import *
rng = lambda s: np.random.default_rng(s)
def tora(o, a, b, r, casca='casca'):
    a, b = np.array(a, float), np.array(b, float); d = un(b-a); o.cano([a, a*.7+b*.3, a*.3+b*.7, b], [r*1.04, r*.97, r, r*.98], casca, 14, 5)
    for p, k in ((a, -1), (b, 1)): o.vira([(0, r*.9), (r*.07, r*.84), (r*.07, 0)], p, 'clara', 14, d*k); [o.aro(p+d*k*r*.075, r*q, r*.035, 'madeira', d*k, 14, 4) for q in (.62, .34)]; o.massa(p+d*k*r*.08, r*.09, 'madeira', 6, 4)
def seixo(o, p, r, cor='pedra', s=0, n=14, m=8, j=.13):
    g = rng(s); k = g.normal(size=(5, 3)); f = lambda V: V*(1+j*np.sin(V@k.T*2.2+g.random(5)*6).mean(1, keepdims=True)*1.8); return o.massa(p, r, cor, n, m, gira(0, 0, s*40), f, .86)
def frutosol(o, p, r, folha=True):
    p = np.asarray(p, float); o.massa(p, (r, r, r*.94), '#ffc23d>#f47a24', 18, 10, None, lambda V: V*(1+.035*np.cos(np.arctan2(V[:, 1], V[:, 0])*8)*(1-V[:, 2]**2))[:, None]-[0, 0, .0]); t = p+[0, 0, r*.9]
    for a in range(5): q = np.radians(a*72+20); o.folha_(t, (np.cos(q), np.sin(q), .12), r*.62, r*.2, 'amarelo', (0, 0, 1), -.35, 4)
    o.cano([t-[0, 0, r*.1], t+[0, 0, r*.15], t+[r*.12, 0, r*.36]], [r*.1, r*.07, r*.09], 'escura', 6, 5); folha and o.folha_(t+[0, 0, r*.1], (.8, -.3, .45), r*.95, r*.3, 'verde', (0, -.3, 1), -.3, 6); return o
def madeira(n): o = Peca(n, gira=38, alto=24); [tora(o, (x, -.22+e, z), (x, .22+e, z), r) for x, z, r, e in ((-.085, .08, .08, .01), (.082, .077, .077, -.015), (0, .212, .074, .0))]; [o.cano([(-.172, y, .07), (-.12, y, .2), (0, y, .295), (.12, y, .2), (.17, y, .07), (.08, y, -.006), (-.08, y, -.006)], .012, 'corda', 6, 22, volta=True) for y in (-.09, .09)]; o.folha_((.05, -.12, .28), (.5, -.3, .8), .09, .028, 'verde', (0, -1, .4)); return o.chao()
def pedra(n): o = Peca(n, alto=22); [seixo(o, p, r, c, s) for p, r, c, s in (((0, .03, .1), (.15, .12, .11), 'pedra', 3), ((-.15, -.05, .065), (.085, .08, .07), 'pedra3', 5), ((.135, -.075, .055), (.08, .07, .058), 'pedra2', 7), ((-.01, -.14, .035), (.05, .045, .038), 'pedra3', 9))]; o.massa((-.03, .02, .185), (.085, .07, .022), 'musgo', 12, 5); [o.folha_((-.06+i*.03, -.02, .195), (np.sin(i*2), -.3, 1), .05, .014, 'verde', (0, -1, 0)) for i in range(3)]; return o.chao()
def erva(n):
    o = Peca(n, alto=10); g = rng(2)
    for i in range(11): a = (i-5)/5; d = un((a*.75, g.uniform(-.25, .25), 1)); p = np.array([a*.02, d[1]*.05, 0]); c = .19+.05*np.cos(a*1.5); o.cano([p-d*.11, p, p+d*c], [.006, .006, .003], 'verde2', 5, 5); [o.folha_(p+d*c*t, un(d+np.array([k*.9, -.2, .1])), .085*(1.1-t*.4), .024, ('verde', 'musgo', 'verde2')[i % 3], (0, -1, .2)) for t, k in ((.45, 1), (.58, -1), (.72, 1), (.84, -1))]; o.folha_(p+d*c*.92, d, .085, .026, 'musgo', (0, -1, 0))
    o.corda((0, 0, 0), .034, .035, 'corda', n=3); o.cano([(0, -.04, 0), (.03, -.05, -.03), (.02, -.05, -.07)], .005, 'corda', 5, 6); [o.vira([(0, .004), (.012, .016), (.02, 0)], (x, -.08, z), 'branco', 8, (0, -1, .2)) or o.massa((x, -.098, z), .006, 'amarelo', 6, 4) for x, z in ((-.07, .17), (.06, .2))]; return o.chao()
def fruto(n): o = Peca(n, alto=20); frutosol(o, (-.075, .03, .1), .105); frutosol(o, (.1, -.02, .082), .088); frutosol(o, (-.02, -.13, .06), .063, False); return o.chao()
def fibra(n):
    o = Peca(n, alto=14); g = rng(4)
    for i in range(26): a = i*2.4; r = .012+.05*np.sqrt(i/26); x, y = np.cos(a)*r, np.sin(a)*r; o.cano([(x*2.6, y*2.6, -.16+g.uniform(0, .02)), (x*.9, y*.9, -.04), (x*.8, y*.8, .03), (x*3, y*2.6, .17+g.uniform(-.02, .04))], [.007, .012, .012, .004], ('fibra', 'palha', '#c9d28a:veio')[i % 3], 5, 9)
    o.corda((0, 0, 0), .05, .045, 'corda', n=4); return o.chao()
def semente(n):
    o = Peca(n, alto=30); o.vira([(0, .06), (.01, .085), (.05, .105), (.10, .085), (.125, .062), (.14, .066), (.165, .095), (.16, .085), (.135, .05)], (0, .02, 0), 'lona', 22, m=26); o.corda((0, .02, .13), .062, .016, 'couro2', n=2); g = rng(1); o.massa((0, .02, .135), (.06, .06, .022), '#a8743c', 14, 5)
    def gr(p, a, e): o.massa(p, (.013, .010, .021), ('#e7b45a>#a8662f', '#f0cf86>#b98845')[e % 2], 8, 6, gira(g.uniform(40, 100), 0, a))
    [gr((.04*np.cos(i*2.4)*np.sqrt(i/9), .02+.04*np.sin(i*2.4)*np.sqrt(i/9), .157), i*50, i) for i in range(9)]; [gr(p, i*70, i) for i, p in enumerate(((-.09, -.10, .012), (-.045, -.125, .012), (.03, -.115, .012), (.085, -.095, .012), (.06, -.145, .012)))]; o.folha_((0, .0, .16), (.15, -.1, 1), .075, .024, 'verde'); o.folha_((0, .0, .16), (-.7, -.1, .8), .06, .02, 'musgo'); o.simbolo('folha', (0, -.085, .06), .032, 'verde2', (0, -1, .15)); return o.chao()
def espiga(o, p, d, t=1., cor='#ffdc6e>#dd9a30'):
    d = un(d); p = np.asarray(p, float); x = un(np.cross(d, (0, 1, 0.01)))
    for i in range(7):
        for k in (-1, 1): q = p+d*i*.016*t; e = un(d+x*k*.75); o.massa(q+e*.012*t, (.0085*t, .0085*t, .016*t), cor, 5, 4, olha((0, -1, 0), e))
        i > 2 and o.cano([p+d*i*.016*t, p+d*(i*.016+.075)*t+x*(i % 2*2-1)*.018*t], [.0016*t, .0006], 'palha', 3, 3)
    o.massa(p+d*.118*t, (.0085*t, .0085*t, .016*t), cor, 7, 5, olha((0, -1, 0), d))
def trigo(n):
    o = Peca(n, alto=8); 
    for i in range(11): a = (i-5)/5; y = .035*np.cos(i*2.1); d = un((a*.5, y*2, 1)); p = np.array([a*.025, y*.6, 0]); o.cano([p*2.2-[0, 0, .13], p, p+d*.13], .0048, 'palha', 4, 3); espiga(o, p+d*.13, d, .95)
    o.corda((0, 0, 0), .036, .036, 'vermelho', n=3); o.laco((0, -.045, 0), .05, 'vermelho'); return o.chao()
def raiz(n, o=None, p=(0, 0, 0), t=1.):
    q = Peca(n, rola=0, alto=12); q.cano([(0, 0, .0), (.008, 0, -.05), (-.006, 0, -.12), (.01, 0, -.19), (.03, 0, -.25)], [.03, .058, .050, .026, .002], '#f27f9b>#c9476f', 14, 16); [q.aro((.002, 0, z), r, .0035, '#d9587c', (.05, 0, 1), 14, 4) for z, r in ((-.055, .055), (-.10, .049), (-.15, .038))]; [q.cano([(0, 0, z), (k*.07, -.01, z-.03), (k*.09, -.01, z-.06)], [.012, .006, .001], '#e36c8c', 5, 5) for z, k in ((-.14, 1), (-.10, -1))]
    for i, a in enumerate((-60, -30, 0, 28, 55)): d = (np.sin(np.radians(a)), -.12*(i % 2), np.cos(np.radians(a))); q.cano([(0, 0, -.01), np.array(d)*.07], [.008, .005], '#c9476f', 5, 3); q.folha_(np.array(d)*.05, d, .13, .034, ('verde', 'musgo')[i % 2], (0, -1, 0), .15)
    return q.chao() if o is None else o.junta(q, p, None, t)
def aboboraf(o, p, r, cor='#ffa63a>#d9611f', tal=True):
    p = np.asarray(p, float); o.massa(p, (r, r, r*.78), cor, 32, 10, None, lambda V: V*(1-.15*(1-abs(np.sin(np.arctan2(V[:, 1], V[:, 0])*4)))**1.5*(1-V[:, 2]**2)**.5)[:, None]); [o.cano([p+[np.cos(a)*np.cos(e)*r*(1-.15*np.cos(e))*1.0, np.sin(a)*np.cos(e)*r*(1-.15*np.cos(e))*1.0, np.sin(e)*r*.78] for e in np.linspace(1.35, -1.2, 11)], [r*.012, r*.026, r*.012], '#b8481c', 4, 11) for a in np.arange(8)*np.pi/4]; t = p+[0, 0, r*.72]
    if tal: o.cano([t-[0, 0, r*.1], t+[0, 0, r*.15], t+[r*.18, -r*.05, r*.38]], [r*.17, r*.1, r*.12], 'verde2', 7, 6); o.folha_(t, (-.9, -.5, .35), r*.75, r*.3, 'verde', (0, -.4, 1), -.3); o.cano([t+[0, 0, r*.08]]+[t+[r*(.25+.05*i)+r*.10*np.cos(i*1.3), -r*.25+r*.1*np.sin(i*1.3), r*.15-r*.02*i] for i in range(9)], r*.022, 'verde', 4, 24)
def abobora(n): o = Peca(n, alto=18); aboboraf(o, (0, 0, .1), .145); return o.chao()
def milhof(o, p, d, t=1., palha=True, cor='#ffe272>#f3ab2c'):
    d = un(d); R = olha((0, -1, 0), d) if abs(d[1]) < .9 else np.eye(3); q = Peca('m')
    for l in range(12):
        z = -.075+l*.0145; r = .034*np.sqrt(max(.05, 1-((l-3.5)/9.4)**2)); [q.massa((r*np.cos(a), r*np.sin(a), z), (.0108, .0108, .0088), cor, 5, 3) for a in np.arange(10)*2*np.pi/10+l % 2*.314]
    q.vira([(-.08, .026), (.05, .030), (.09, .012), (.1, 0)], (0, 0, 0), '#f3b93c', 10)
    if palha: [q.folha_((.01*np.cos(a), .01*np.sin(a), -.105), (np.cos(a)*.42, np.sin(a)*.42, 1), c, .036, v, (np.cos(a), np.sin(a), 0), .45) for a, c, v in ((3.6, .17, 'verde'), (5.9, .19, 'musgo'), (4.75, .10, 'musgo'), (1.6, .2, 'verde'))]; q.cano([(0, 0, -.14), (0, 0, -.09)], [.013, .016], 'verde2', 8, 3)
    return o.junta(q, p, R, t)
def milho(n): o = Peca(n, alto=12); milhof(o, (-.05, .03, .14), (-.35, 0, 1)); milhof(o, (.06, -.03, .12), (.45, 0, 1), .92); return o.chao()
def capulho(o, p, r, d=(0, 0, 1)):
    p = np.asarray(p, float); R = olha((0, -1, 0), d); [o.massa(p+R@np.array([np.cos(a)*r*.5, np.sin(a)*r*.5, z*r]), r*.62, 'branco', 10, 7) for a, z in ((.3, 0), (1.9, .05), (3.4, 0), (5, .05))]; o.massa(p+R@np.array([0, 0, r*.5]), r*.55, 'branco', 10, 7); [o.folha_(p-R@np.array([0, 0, r*.55]), R@np.array([np.cos(a), np.sin(a), .25]), r*1.5, r*.34, 'escura', R@np.array([np.cos(a)*-.3, np.sin(a)*-.3, 1]), .45) for a in np.arange(5)*1.257]
def algodao(n): o = Peca(n, alto=14); o.cano([(0, 0, -.16), (.01, 0, -.05), (0, 0, .03)], .008, 'escura', 6, 6); o.cano([(.005, 0, -.08), (.07, -.01, -.03), (.10, -.02, .0)], .006, 'escura', 6, 6); capulho(o, (0, 0, .07), .066); capulho(o, (.115, -.025, .035), .048, (.5, -.1, 1)); capulho(o, (-.1, -.04, -.03), .044, (-.6, -.1, 1)); o.cano([(0, 0, -.12), (-.06, -.02, -.085), (-.09, -.035, -.06)], .006, 'escura', 6, 6); o.folha_((0, -.01, -.1), (.6, -.4, -.2), .1, .035, 'verde', (0, -1, .5)); return o.chao()
def vagem(o, p, d, t=1., cor='#e0873c>#9c4526', R=None): R = olha((0, -1, 0), d) if R is None else R; return o.massa(p, (.058*t, .058*t, .115*t), cor, 30, 12, R, lambda V: V*(1-.10*abs(np.sin(np.arctan2(V[:, 1], V[:, 0])*5)))[:, None]*np.array([1, 1, 1])*(1-.18*np.maximum(V[:, 2:], 0)))
def cacau(n):
    o = Peca(n, alto=24); vagem(o, (-.07, .05, .1), (-.35, .1, 1)); o.cano([(-.105, .06, .19), (-.12, .062, .235)], [.012, .010], 'escura', 6, 3); o.folha_((-.11, .06, .21), (.9, -.2, .5), .11, .032, 'verde', (0, -1, .6)); c = np.array([.075, -.05, .045]); d = un((1, -.25, .25)); R = olha((-.05, -.72, .7), d)
    def meia(V): W = V.copy(); W[:, 1] = np.maximum(W[:, 1], 0.); return W
    o.massa(c, (.06, .05, .115), '#e0873c>#9c4526', 22, 12, R, meia); o.massa(c-R@np.array([0, .002, 0]), (.051, .004, .102), 'miolo', 16, 8, R); [o.massa(c+R@np.array([k*.018, -.006, z]), (.016, .014, .019), 'creme' if (i+k) % 3 else '#a5623a', 9, 6, R) for i, z in enumerate((-.06, -.025, .01, .045)) for k in (-1, 1)]; [o.massa((x, y, .012), (.019, .013, .012), '#8a4a2c', 10, 6, gira(0, 0, a)) for x, y, a in ((-.09, -.11, 20), (-.045, -.135, -30), (-.12, -.07, 70))]; return o.chao()
def peixef(o, p=(0, 0, 0), d=(1, 0, 0), t=1., cor='#3f9fd8>#eaf7ff', nad='laranja', R=None, olho=True):
    """peixe de lado, com a cabeca em +x"""
    q = Peca('p'); x = np.linspace(-.13, .13, 14); h = np.interp(x, [-.13, -.10, -.03, .05, .10, .13], [.012, .016, .05, .058, .042, .004]); A = [[(a, np.cos(b)*k*.52, np.sin(b)*k) for b in np.arange(14)*2*np.pi/14+np.pi/2] for a, k in zip(x, h)]; q.grade(np.array(A), cor=cor, fecha=True, tampas=True); z = q.P[-1]; z['U'][..., 1] = .5-z['V'][z['T']][..., 2]/.116
    C = curva([(-.118, 0), (-.165, .055), (-.19, .05), (-.168, 0), (-.185, -.052), (-.16, -.048)], 24); q.chapa(C, cor=nad, esp=.005, bis=.006); q.chapa(curva([(-.05, .04), (-.045, .082), (.0, .088), (.05, .05)], 14), cor=nad, esp=.004, bis=.005); q.chapa(curva([(-.02, -.045), (-.04, -.076), (-.01, -.07), (.02, -.05)], 12), cor=nad, esp=.004, bis=.005)
    for k in (-1, 1):
        q.folha_((.045, k*.029, -.01), (-1, k*.5, -.25), .055, .016, nad, (0, k, 0)); q.cano([(.068, k*.027, .034), (.056, k*.033, .0), (.066, k*.025, -.034)], .0022, '#2b6f9e', 4, 8)
        if olho: q.massa((.093, k*.0175, .012), (.0115, .007, .0115), 'branco', 10, 6); q.massa((.096, k*.0225, .012), (.007, .004, .0075), 'tinta', 8, 5); q.massa((.0985, k*.0262, .0155), .0022, 'branco', 5, 4)
        [q.cano([(a, k*.0275*s_, b), (a-.008, k*.029*s_, b-.008), (a, k*.0275*s_, b-.016)], .0017, '#2b6f9e', 4, 5) for a, b, s_ in ((.02, .026, .95), (-.005, .012, 1.0), (.02, .002, 1.05), (-.03, .022, .8), (-.03, 0, .86))]
    return o.junta(q, p, np.eye(3) if R is None else R, t)
def peixe(n): o = Peca(n, gira=12, alto=8); peixef(o, (0, 0, .1), R=gira(0, -14, 0)); return o.chao()
def carvao(n): o = Peca(n, alto=26); [o.massa(p, r, 'carvao', 7, 4, gira(s*37, s*23, s*50), None, .8) for s, (p, r) in enumerate((((-.07, .03, .06), .075), ((.07, .035, .055), .07), ((0, -.07, .05), .066), ((.0, .01, .125), .066), ((.13, -.06, .032), .038), ((-.13, -.07, .03), .036)))]; [o.massa(p, r, 'brasa', 6, 4) for p, r in (((.0, .01, .05), .062), ((.035, -.01, .085), .034), ((-.04, -.02, .085), .034))]; return o.chao()
def minerio(n, cor, k): 
    o = Peca(n, alto=22); seixo(o, (0, .02, .11), (.155, .13, .115), 'pedra2' if k else '#a08a80:pedra', 3); seixo(o, (.14, -.09, .045), (.065, .055, .048), 'pedra2' if k else '#a08a80:pedra', 8); g = rng(7+k)
    for p, r in (((-.07, -.095, .13), .042), ((.02, -.118, .085), .036), ((.07, -.07, .165), .038), ((-.02, -.04, .208), .04), ((-.125, -.03, .07), .032), ((.155, -.14, .055), .024), ((.115, -.015, .11), .03)): o.massa(p, (r, r, r*.9), cor, 7, 5, gira(*g.uniform(0, 90, 3)), None, .75 if k else .95)
    return o.chao()
def drusa(n, cor, base, L): o = Peca(n, alto=18); seixo(o, (0, .01, .035), (.13, .10, .045), base, 4); [o.cristal((x, y, .03), (a, b, 1), c, r, cor) for x, y, a, b, c, r in L]; return o.chao()
cristal = lambda n: drusa(n, 'alma', '#6f7a98:pedra', [(0, .02, .02, .05, .29, .045), (-.055, 0, -.42, 0, .2, .034), (.06, .0, .4, .05, .22, .036), (.02, -.05, .12, -.45, .14, .028), (-.035, -.05, -.25, -.5, .11, .024), (.10, -.03, .9, -.2, .10, .02)])
def _obs(n):
    o = drusa(n, 'obsidiana', '#4a4256:pedra', [(0, .02, .1, 0, .25, .06), (-.06, 0, -.55, .05, .18, .045), (.065, 0, .6, .05, .17, .042), (.01, -.05, -.1, -.6, .13, .036)]); [o.cano(P, [.0035, .006, .002], 'brasa', 5, 6) for P in ([(-.1, -.062, .05), (-.05, -.09, .065), (-.02, -.088, .045)], [(.05, -.082, .06), (.08, -.072, .045), (.115, -.05, .05)])]; return o
def gelo(n): o = Peca(n, alto=24); o.bloco((.2, .18, .18), (-.02, .03, 0), 'gelo', .022, gira(0, 0, 14), 1); o.bloco((.11, .11, .10), (.12, -.08, 0), 'gelo', .015, gira(0, 0, -20), 1); [o.cristal(p, d, c, r, 'gelo') for p, d, c, r in (((-.05, .04, .17), (-.25, 0, 1), .13, .026), ((.01, .05, .17), (.3, .1, 1), .10, .022), ((-.11, -.07, .02), (-.7, -.5, .8), .11, .022))]; o.simbolo([(np.cos(np.radians(a))*r, np.sin(np.radians(a))*r) for i in range(6) for a, r in ((i*60-9, .26), (i*60-6, 1), (i*60+6, 1), (i*60+9, .26))], (-.048, -.073, .095), .055, 'branco', gira(0, 0, 14)@np.array([0, -1, 0])); [o.massa(p, (r, r, r*.4), 'branco', 10, 5) for p, r in (((-.02, .03, .178), .06), ((.12, -.08, .099), .035))]; return o.chao()
def barra(o, p, cor, g=0, t=1., selo='ouro', gema=None): q = Peca('b'); q.bloco((.24, .105, .06), cor=cor, r=.012, afina=.78); q.bloco((.155, .052, .006), (0, 0, .058), cor, .003); q.aro((0, 0, .064), .017, .0036, selo, (0, 0, 1), 16, 5); gema and q.vira([(0, .014), (.006, .009), (.008, 0)], (0, 0, .062), gema, 10); return o.junta(q, p, gira(0, 0, g), t)
def lingote(n, cor='cobre', selo='ouro', gema=None): o = Peca(n, gira=34, alto=28); barra(o, (-.0, -.062, 0), cor, 3, selo=selo, gema=gema); barra(o, (0, .062, 0), cor, -2, selo=selo, gema=gema); barra(o, (.0, 0, .0605), cor, 24, selo=selo, gema=gema); return o.chao()
def liga(n):
    o = Peca(n, gira=30, alto=26); q = Peca('b'); q.bloco((.27, .125, .075), cor='#3aa7e8>#1c4b9a:metal', r=.016, afina=.78); [q.bloco((.022, .135, .083), (x, 0, -.004), 'ouro', .008, afina=.79) for x in (-.095, .095)]; q.cristal((0, 0, .068), (0, 0, 1), .055, .024, 'alma', 6); q.aro((0, 0, .077), .034, .006, 'ouro', (0, 0, 1), 18); [q.cano([(k*.042, 0, .077), (k*.062, .012, .077), (k*.074, -.008, .076), (k*.062, -.018, .077)], .0035, 'ciano', 5, 10) for k in (-1, 1)]; [q.simbolo('losango', (x, -.0585, .038), .017, 'ciano', (0, -1, .25)) for x in (-.05, 0, .05)]; o.junta(q); return o.chao()
def tabua(n):
    o = Peca(n, gira=36, alto=26); [o.bloco((.46, .105, .03), (x, y, z), c, .006, gira(0, 0, a), 1) for x, y, z, a, c in ((0, -.058, 0, 0, 'clara'), (.01, .058, 0, 1, 'madeira'), (-.005, -.055, .032, -1, 'madeira'), (.008, .06, .032, 1, 'clara'), (0, 0, .064, 9, 'clara'))]; [o.rebite((x, y, .094), .006, 'escura', (0, 0, 1)) for x, y in ((-.2, -.03), (.2, .03))]; o.vira([(0, .016), (.0015, .014)], (.05, .012, .0935), 'madeira', 10, chato=.6); return o.chao()
def tecido(n):
    o = Peca(n, gira=30, alto=26); o.bloco((.30, .21, .05), (0, 0, 0), 'azul', .024, seg=4); o.bloco((.29, .20, .045), (0, 0, .05), 'creme', .021, seg=4); o.bloco((.28, .19, .04), (0, 0, .095), 'marinho', .019, seg=4); [o.bloco((.014, .216, .054), (x, 0, -.002), 'ouro', .02, seg=3) for x in (-.11, .11)]
    o.cano([(-.15, .02, .168), (.15, .02, .168)], .036, 'creme', 16, 3); [o.cano([(k*.151+.0, .02+a*np.cos(b), .168+a*np.sin(b)) for a, b in zip(np.linspace(.004, .03, 20), np.linspace(0, 13, 20))], .0022, '#c9a877', 4, 26) for k in (-1, 1)]; [o.aro((x, .02, .168), .037, .005, 'ouro', (1, 0, 0), 18, 5) for x in (-.07, .07)]; [o.simbolo('losango', (x, -.096, .115), .014, 'ouro') for x in (-.07, 0, .07)]; return o.chao()
TODAS = dict(madeira=madeira, pedra=pedra, erva=erva, fruto=fruto, fibra=fibra, semente=semente, trigo=trigo, raiz=raiz, abobora=abobora, milho=milho, algodao=algodao, cacau=cacau, peixe=peixe, carvao=carvao, cobre=lambda n: minerio(n, 'cobre', 0), ferro=lambda n: minerio(n, 'prata', 1), cristal=cristal, obsidiana=_obs, gelo=gelo, lingote=lingote, liga=liga, tabua=tabua, tecido=tecido); TODAS['lingote-ferro'] = lambda n: lingote(n, 'ferro', 'aco')
