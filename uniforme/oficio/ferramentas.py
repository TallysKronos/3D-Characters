"""As 13 ferramentas do oficio. A mao fica na origem; a cabeca da ferramenta aponta para +x."""
from malha import *
def cabo(o, a, b, r=.016, cor='madeira', pega='couro', ponta='ouro', torto=.0):
    z = np.linspace(a, b, 12); t = (z-a)/(b-a); P = np.stack([torto*np.sin(t*np.pi*1.6), z*0, z], 1); o.cano(P, [r*1.15, r*.95, r, r*.92, r*1.02, r*1.0], cor, 10)
    if pega: [o.aro((torto*np.sin((k-a)/(b-a)*np.pi*1.6), 0, k), r*1.08, r*.36, pega, (0, .18, 1), 12, 5) for k in np.linspace(-.055, .055, 8)]
    if ponta: o.vira([(-.016, r*.5), (-.012, r*1.25), (.006, r*1.45), (.016, r*1.15)], (P[0][0], 0, a), ponta, 10)
    return P
def amarra(o, z, r, h=.05, cor='fibra'): o.corda((0, 0, z), r, h, cor, n=4, cr=12); [o.cano([(-r*1.1, -r*1.25, z-h*.5*k), (0, -r*1.75, z), (r*1.1, -r*1.25, z+h*.5*k)], h*.085, cor, 5, 5) for k in (1, -1)]; o.cano([(r*.6, -r*1.5, z-h*.4), (r*1.3, -r*2, z-h*.9), (r*1.1, -r*2.1, z-h*1.5)], [h*.08, h*.06, h*.03], cor, 5, 6)
def eco(o, p, r, d=(0, -1, 0), aro='ouro', cor='ciano'): o.aro(p, r, r*.24, aro, d, 16, 6); o.vira([(0, r*.8), (r*.35, r*.6), (r*.5, 0)], p, cor, 12, d)
def machado(n, metal=None):
    o = Peca(n, rola=28); cabo(o, -.16, .36, .0165, torto=.012, ponta=metal and 'cobre')
    L = [(-.045, .245), (-.05, .31), (.02, .325), (.075, .345), (.125, .385), (.155, .335), (.168, .27), (.150, .205), (.115, .165), (.08, .215), (.03, .24)]
    if metal:
        o.chapa(curva(L+L[:1], 60)[:-1], cor='cobre', esp=.022, bis=.026, borda=.0015, crista=[(0, .28, .026)]); C = curva([(.128, .378), (.150, .335), (.161, .27), (.145, .21), (.118, .172)], 20); o.chapa(np.vstack([C, (C*[1, 1]-[.016, 0])[::-1]]), (0, 0, 0), 'ouro', .0125, .004); o.vira([(-.045, .024), (-.038, .029), (.038, .029), (.045, .024)], (0, 0, .28), 'aco', 12)
        for k in (-1, 1): eco(o, (.062, k*.0195, .275), .019, (0, k, 0)); o.simbolo('losango', (0, k*.029, .28), .016, 'ouro', (0, k, 0))
        o.vira([(0, .019), (.012, .021), (.03, .010), (.036, 0)], (0, 0, .36), 'cobre', 10)
    else: o.chapa(np.array([(-.07, .25), (-.075, .30), (-.03, .322), (.05, .335), (.115, .372), (.15, .33), (.16, .27), (.145, .215), (.115, .18), (.05, .232), (-.03, .236)]), cor='pedra', esp=.03, bis=.03, borda=.003, crista=[(.02, .285, .036), (-.045, .28, .03), (.09, .28, .02)]); amarra(o, .28, .03, .075)
    return o
def picareta(n, metal=None):
    o = Peca(n, rola=28); cabo(o, -.16, .36, .0165, torto=-.008, ponta=metal and 'cobre'); P = [(-.205, 0, .245), (-.12, 0, .305), (0, 0, .325), (.12, 0, .305), (.205, 0, .245)]
    if metal:
        o.cano(P, [.002, .014, .022, .025, .022, .014, .002], 'cobre', 6, 17, chato=.72); [o.cano([P[2*k+2][0] and (k*.145, 0, .2905), (k*.18, 0, .267), (k*.207, 0, .243)], [.0155, .010, .001], 'ouro', 6, 5, chato=.75) for k in (-1, 1)]; o.bloco((.062, .062, .075), (0, 0, .288), 'aco', .016); o.vira([(0, .02), (.02, .021), (.032, 0)], (0, 0, .36), 'cobre', 10)
        for k in (-1, 1): eco(o, (0, k*.032, .325), .016, (0, k, 0)); [o.rebite((j*.022, k*.031, .325), .004, 'ouro', (0, k, 0)) for j in (-1, 1)]
    else: o.cano(P, [.004, .020, .031, .033, .031, .020, .004], 'pedra', 5, 9, chato=.8); amarra(o, .32, .034, .07)
    return o
def foice(n, metal=None):
    o = Peca(n, rola=24); cabo(o, -.13, .17, .0165, torto=.01, ponta=metal and 'cobre'); a = np.radians(np.linspace(196, 12, 26)); E = np.stack([.125+.145*np.cos(a), .255+.150*np.sin(a)], 1); w = np.interp(np.linspace(0, 1, 26), [0, .25, .7, 1], [.020, .034, .030, .0015]); I = E-np.stack([np.cos(a), np.sin(a)], 1)*w[:, None]; cor = 'cobre' if metal else 'pedra'
    o.chapa(np.vstack([E, I[::-1]]), cor=cor, esp=.008 if metal else .011, bis=.010, borda=.001)
    if metal: J = E-np.stack([np.cos(a), np.sin(a)], 1)*(w*.72)[:, None]; o.chapa(np.vstack([J[3:-3], I[3:-3][::-1]]), cor='ouro', esp=.0092, bis=.002); o.vira([(-.03, .021), (-.02, .026), (.02, .026), (.034, .018)], (0, 0, .185), 'aco', 12); eco(o, (0, -.026, .185), .013); eco(o, (0, .026, .185), .013, (0, 1, 0))
    else: amarra(o, .185, .021, .055)
    return o
def vara(n, metal=None):
    o = Peca(n, rola=42, gira=12); t = np.linspace(0, 1, 16); P = np.stack([.10*t**2.4, t*0, -.22+1.12*t], 1); o.cano(P, [.0165, .0145, .011, .007, .0035], 'madeira' if metal else 'clara', 8)
    for k in (.30, .45, .60, .74, .87, .98): q = P[int(k*15)]; r = np.interp(k, [0, 1], [.0165, .0035]); o.aro(q, r*1.02, r*.35, 'cobre' if metal else 'fibra', P[int(k*15)]-P[int(k*15)-1], 10, 5); k > .4 and o.aro(q+[.0, -r-.008, 0], .0075, .0018, 'ferro' if metal else 'escura', (0, 0, 1), 10, 4)
    [o.aro((0, 0, k), .0172, .0052, 'marinho' if metal else 'rolha', (0, 0, 1), 12, 5) for k in np.linspace(-.17, .05, 17 if metal else 13)]; o.vira([(-.02, .008), (-.014, .019), (.008, .021), (.018, .016)], (0, 0, -.22), 'cobre' if metal else 'escura', 10)
    c = np.array([.012, -.036, .10]); d = (1, 0, 0); o.vira([(-.022, .026), (-.018, .034), (-.014, .034), (-.011, .02), (.011, .02), (.014, .034), (.018, .034), (.022, .026)], c, 'ferro' if metal else 'madeira', 16, d); o.vira([(-.011, .027), (.011, .027)], c, 'branco', 14, d); o.cano([c+[.02, 0, 0], c+[.036, 0, 0], c+[.038, 0, -.03]], .004, 'ouro' if metal else 'escura', 6, 6); o.massa(c+[.041, 0, -.034], .0085, 'vermelho' if metal else 'clara', 8, 6); o.bloco((.014, .022, .03), (0, -.018, .088), 'aco' if metal else 'escura', .004)
    f = P[-1]; b = f+[.055, -.012, -.44]; o.cano([c+[0, -.026, .01], P[5]+[0, -.02, 0], P[8]+[0, -.018, 0], P[11]+[0, -.014, 0], f+[0, -.006, 0]], .0013, 'branco', 4, 14); o.cano([f+[0, -.006, 0], f+[.03, -.01, -.14], b], .0013, 'branco', 4, 8)
    o.vira([(-.028, .003), (-.02, .012), (0, .0175), (.0, .0175)], b, 'branco', 12); o.vira([(0, .0175), (.016, .013), (.026, .004), (.038, .003)], b, 'vermelho', 12); h = b-[0, 0, .028]; o.cano([h, h-[0, 0, .06]], .0011, 'branco', 4, 3); h = h-[0, 0, .055]
    o.cano([h, h-[0, 0, .03], h+[.012, 0, -.046], h+[.026, 0, -.034], h+[.024, 0, -.016]], [.0026, .0026, .0026, .0008], 'ferro' if metal else 'osso', 6, 14)
    if metal: o.massa(h-[0, 0, .002], (.006, .006, .010), 'ouro', 8, 6); o.folha_(h, (-.5, 0, -1), .03, .006, 'ciano')
    return o
def martelo(n, metal=None):
    o = Peca(n, rola=28); cabo(o, -.15, .27, .0165, torto=.006, ponta=metal and 'ferro')
    if metal:
        o.bloco((.075, .066, .072), (0, 0, .232), 'aco', .014); o.vira([(0, .026), (.012, .026), (.02, .038), (.048, .040), (.056, .034)], (.032, 0, .268), 'ferro', 16, (1, 0, 0)); o.cano([(-.03, 0, .268), (-.075, 0, .272), (-.125, 0, .245)], [.030, .024, .004], 'ferro', 6, 8, chato=1.); o.aro((.05, 0, .268), .034, .006, 'ouro', (1, 0, 0), 18); o.vira([(0, .019), (.014, .021), (.026, 0)], (0, 0, .302), 'ouro', 10)
        for k in (-1, 1): eco(o, (0, k*.034, .268), .019, (0, k, 0))
    else: o.bloco((.17, .078, .082), (.005, 0, .225), 'pedra', .02, seg=1, f=lambda V: V*(1+.05*np.sin(V[:, :1]*60+1))); amarra(o, .266, .0455, .05); o.vira([(0, .016), (.02, .014)], (0, 0, .30), 'madeira', 8)
    return o
def lanterna(n, metal=None):
    o = Peca(n, alto=10); m = 'ferro' if metal else 'escura'; z = -.24
    o.cano([(-.052, 0, z+.165), (-.05, 0, z+.215), (0, 0, z+.245), (.05, 0, z+.215), (.052, 0, z+.165)], .0048, 'ouro' if metal else 'ferro', 6, 16); o.cano([(-.024, 0, z+.243), (.024, 0, z+.243)], .0105, 'couro2', 8, 4)
    o.vira([(0, .058), (.006, .064), (.018, .064), (.024, .052), (.028, .046)], (0, 0, z), m, 18); o.vira([(.140, .048), (.146, .066), (.152, .066), (.170, .042), (.186, .020), (.192, .020), (.198, .010), (.202, 0)], (0, 0, z), 'marinho' if metal else 'aco', 18); o.aro((0, 0, z+.149), .0655, .0045, 'ouro' if metal else 'ferro', n=22)
    for a in range(4): q = np.radians(a*90+45); u = np.array([np.cos(q), np.sin(q), 0]); o.cano([u*.05+[0, 0, z+.02], u*.062+[0, 0, z+.08], u*.05+[0, 0, z+.145]], .0055, 'ouro' if metal else m, 6, 7)
    if metal: o.cristal((0, 0, z+.03), (0, 0, 1), .105, .026, 'alma'); [o.cristal((.018*np.cos(a), .018*np.sin(a), z+.028), (np.cos(a)*.6, np.sin(a)*.6, 1), c, .012, 'alma') for a, c in ((.4, .06), (2.5, .07), (4.4, .055), (5.4, .045))]; [o.simbolo('losango', (.046*np.sin(a), -.046*np.cos(a), z+.168), .011, 'ciano', (np.sin(a), -np.cos(a), .9)) for a in (0, 2.1, 4.2)]
    else: o.vira([(0, .030), (.01, .032), (.02, .028), (.03, .012)], (0, 0, z+.022), 'creme', 14); o.vira([(0, .006), (.018, .021), (.040, .017), (.062, .006), (.074, 0)], (0, 0, z+.05), 'fogo', 12, m=12); o.vira([(0, .003), (.012, .011), (.030, .006), (.040, 0)], (0, -.012, z+.05), 'branco', 8)
    return o
def sela(n):
    o = Peca(n, 'oficio', gira=32, alto=24); s_ = lambda V: np.stack([V[:, 0], V[:, 1], V[:, 2]-.9*V[:, 0]**2+.55*np.abs(V[:, 1])**2.0], 1)
    o.bloco((.54, .56, .03), (0, 0, .02), 'marinho', .014, seg=5, f=lambda V: np.stack([V[:, 0], V[:, 1], V[:, 2]-2.3*V[:, 0]**2], 1)); q = o.P[-1]
    def manta(u, v, e=.0): x = u*.30; return np.array([x, v, .10-1.9*x*x+.25*v*v+e])
    o.P.clear(); g = np.linspace(-1, 1, 13); h = np.linspace(-.29, .29, 9)
    def pano(u, v, e, cor, esp=.014): A = np.array([[manta(a, b, e) for b in v] for a in u]); B = A-[0, 0, esp]; R = np.concatenate([A, B[:, ::-1]], 1); o.grade(R, cor=cor, fecha=True, tampas=True)
    pano(g*1.12, h, 0, 'marinho'); pano(np.r_[-1.12, -1.03], h, .006, 'ouro'); pano(np.r_[1.03, 1.12], h, .006, 'ouro'); pano(g*1.12, np.array([-.295, -.27]), .006, 'ouro'); pano(g*1.12, np.array([.27, .295]), .006, 'ouro')
    A = []
    for v in np.linspace(-.20, .21, 12):
        w = .125+.05*np.sin((v+.2)/.41*np.pi)+.03*(v > .05); al = .135+2.2*max(0, v-.06)**2+2.2*max(0, -v-.10)**2; A.append([(x*w, v, al-.045*(x*x)*1.6-(.035 if abs(x) == 1 else 0)) for x in (-1, -.8, -.45, 0, .45, .8, 1)]+[(x*w*.9, v, al-.085) for x in (1, 0, -1)])
    o.grade(np.array(A), cor='couro2', fecha=True, tampas=True); o.cano([(-.165, .205, .12), (-.12, .222, .20), (0, .23, .23), (.12, .222, .20), (.165, .205, .12)], .017, 'couro', 8, 16); o.cano([(-.10, -.20, .15), (-.06, -.21, .20), (0, -.212, .215), (.06, -.21, .20), (.10, -.20, .15)], .014, 'couro', 8, 12)
    o.cano([(0, -.205, .20), (0, -.225, .265)], [.017, .013], 'couro', 8, 4); o.massa((0, -.228, .28), (.026, .026, .016), 'ouro', 12, 6); eco(o, (0, -.228, .212), .019)
    for k in (-1, 1):
        o.massa((k*.20, .02, .05), (.012, .085, .085), 'couro', 14, 8, gira(0, k*-38, 0)); o.cano([(k*.19, -.02, .07), (k*.262, -.03, -.06), (k*.272, -.03, -.17)], .012, 'couro', 6, 8, chato=.4); o.cano([(k*.272+a, -.03+b, c-.17) for a, b, c in ((0, -.045, -.10), (0, -.04, -.03), (0, 0, 0), (0, .04, -.03), (0, .045, -.10))], .0055, 'ouro', 6, 12); o.bloco((.045, .11, .012), (k*.272, -.03, -.277), 'aco', .005)
        b = np.array([k*.235, .175, -.02]); o.bloco((.075, .115, .105), b-[0, 0, .055], 'couro2', .022, seg=3); o.bloco((.083, .121, .045), b+[0, 0, .018], 'couro', .018, seg=3); o.rebite(b+[k*.042, 0, .03], .011, 'ouro', (k, 0, 0))
    o.cano([(-.11, .19, .36-.03), (0, .195, .345), (.11, .19, .33)], .0, 'couro', 4, 4); o.P.pop(); o.cano([(-.17, .262, .165), (.17, .262, .165)], .047, 'lona', 14, 6); [o.aro((x, .262, .165), .048, .006, 'couro', (1, 0, 0), 16) for x in (-.09, .09)]; [o.aro((k*.172, .262, .165), .024, .006, 'creme', (k, 0, 0), 14) for k in (-1, 1)]
    return o.chao()
TODAS = {'machado': lambda n: machado(n), 'picareta': lambda n: picareta(n), 'foice': lambda n: foice(n), 'vara': lambda n: vara(n), 'martelo': lambda n: martelo(n), 'lanterna': lambda n: lanterna(n), 'machado-cobre': lambda n: machado(n, 1), 'picareta-cobre': lambda n: picareta(n, 1), 'foice-cobre': lambda n: foice(n, 1), 'martelo-ferro': lambda n: martelo(n, 1), 'vara-ferro': lambda n: vara(n, 1), 'lanterna-alma': lambda n: lanterna(n, 1), 'selaViagem': sela}
