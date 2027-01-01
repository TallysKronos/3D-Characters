"""Bases dos itens de bolsa: pedra, chapa, ponta, fruto, concha, papel, comida, joia, peca, fibra e nucleo. Cabem em uns 25 cm, de pe em z = 0, frente em -y.
 pedra('nome', '#a #b #c #d', forma='cristal', pinta=f, enfeita=f)   mesma ideia das armas; sai o .glb e o icone. Frasco, saco e barril: pote, em objetos.py"""
from kit import *; from kit import _esp, _estrela; from objetos import vira
G = lambda *g: np.radians(g)
class Item(Base):
    gira, alto, solto = 20, 12, False                     # de onde o icone olha; solto = nao encosta no chao
    def mexe(s, f): p = s.P[-1]; p['V'] = np.array([f(*v) for v in p['V']]); return p
    def area_(s, k, comp, volta): a = s.AREAS[k]; s.ESTICA = dict(s.ESTICA); s.ESTICA.setdefault(k, (comp/a[3])/(volta/a[2]))
    def corpo(s, perf, n=10, area='corpo', onde=(0, 0, 0), eixo=(0, 0, 1), liso=None, cor=None, **k):
        P = np.array(perf, float); cor or s.area_(area, np.linalg.norm(np.diff(P, axis=0), axis=1).sum(), 2*np.pi*P[:, 1].max()); s.torno(P, n, onde, eixo, None if cor else area, cor, n > 8 if liso is None else liso, **k); return s
    def ovo(s, r, n=12, area='corpo', onde=None, achata=(1, 1, 1), m=7, cor=None, eixo=(0, 0, 1), liso=None):
        o = np.array((0, 0, r*achata[2]) if onde is None else onde, float); a = np.linspace(0, np.pi, m); s.corpo([(-np.cos(x)*r, max(np.sin(x)*r, 1e-4)) for x in a], n, area, (0, 0, 0), eixo, liso, cor); s.mexe(lambda x, y, z: o+np.array([x, y, z])*achata); return s
    def cano(s, P, r, n=8, area='corpo', m=12, cor=None, **k):
        q = curva(P, m); cor or s.area_(area, np.linalg.norm(np.diff(q, axis=0), axis=1).sum(), 2*np.pi*np.max(r)); s.tubo(P, r, n, None if cor else area, cor, m, **dict(dict(lado=(0, 1, 0)), **k)); return s
    def fim(s, pinta, enfeita, **cs):
        for k in s.AREAS: s.pinta(k, lambda q: q.fundo(cs.get(k, 'a')))
        pinta and pinta(s); enfeita and enfeita(s); z = 0 if s.solto else min(p['V'][:, 2].min() for p in s.P)
        for p in s.P: p['V'] = p['V']-[0, 0, z]
        return s
def sujo(k, n=.14):                                       # amassa sempre do mesmo jeito
    R = np.random.default_rng(k); W = R.normal(size=(4, 3))*16; F = R.uniform(0, 6, 4); return lambda x, y, z: np.array([x, y, z])*(1+n*np.sin(W@np.array([x, y, z])+F).sum()/2)
class Pedra(Item):
    AREAS = dict(corpo=(20, 20, 980, 420, 'PEDRA', 'dá a volta|a frente fica no meio|em cima: ponta'), miolo=(20, 470, 420, 420, 'MIOLO', 'só no geodo'), base=(470, 470, 530, 200, 'BASE', 'rocha onde a pedra nasce'))
def pedra(nome, cores, forma='cristal', pinta=None, enfeita=None):
    s = Pedra(nome, 'pedra', cores); K = lambda h, r, o=(0, 0, 0), e=(0, 0, 1): s.corpo([(0, r*.7), (h*.10, r*.9), (h*.66, r), (h, .001)], 6, 'corpo', o, e)
    if forma == 'cristal': K(.24, .052, e=(.16, 0, 1))
    if forma == 'cacho': [K(h, r, (x, y, .02), (a, b, 1)) for h, r, x, y, a, b in ((.21, .042, 0, .01, .05, 0), (.15, .034, -.045, -.01, -.55, -.1), (.14, .032, .05, -.01, .60, -.1), (.10, .027, .005, -.045, .1, -.55))]; s.ovo(.075, 7, 'base', (0, 0, .018), (1.15, 1, .45), 5)
    if forma == 'lapidada': s.corpo([(0, .001), (.105, .100), (.125, .100), (.160, .060)], 8)
    if forma == 'seixo': s.ovo(.09, 12, achata=(1.2, .8, .85)); s.mexe(lambda x, y, z: (x+.12*(z-.08), y, z*(1+.9*x)))
    if forma == 'bruto': s.ovo(.095, 7, achata=(1.1, .9, 1), m=6); q = sujo(3, .16); s.mexe(lambda x, y, z: q(x, y, z-.095)+[0, 0, .095])
    if forma == 'geodo':
        s.corpo([(-.085, .02), (-.065, .070), (-.02, .102), (.012, .108)], 9, 'corpo', (0, 0, .11), (0, -1, .1), False); s.corpo([(.0, .104), (.013, .104), (-.012, .078), (-.03, .001)][::-1], 9, 'miolo', (0, 0, .11), (0, -1, .1), False); s.P[-1]['T'] = vira(s.P[-1], (0, .4, .11)); [s.gema((x, -.004, .11+z), .025*t, 'c', (x*6, -1, z*6), 1.9) for x, z, t in ((0, .01, 1.4), (-.045, .02, 1), (.045, .03, 1.1), (.03, -.04, 1), (-.03, -.04, 1.1), (0, .06, .9))]
        V = s.P[1]['V']; u = V[s.P[1]['T']]; s.P[1]['U'] = np.stack([.5+u[:, :, 0]/.215, .5-(u[:, :, 2]-.11)/.215], 2); s.ESTICA['miolo'] = 1.
    if forma == 'lasca': s.placa([(-.05, 0), (.03, .015), (.075, .10), (.045, .17), (.01, .25), (-.035, .19), (-.075, .09)], .030, .020, .006, [(.0, .13, .046), (-.02, .07, .040)], 'corpo', quad=(0, .125, .30), passo=.07, gordo=.8); s.ESTICA = dict(corpo=1.)
    if forma == 'perola': s.ovo(.09, 14, m=9)
    s.E = dict(topo=(0, 0, .2), frente=(0, -.09, .1)); return s.fim(pinta, enfeita, miolo='b', base='d')
CHAPAS = dict(pena=([(0, .035), (.022, .045), (.040, .085), (.028, .092), (.052, .115), (.056, .165), (.040, .168), (.050, .195), (.035, .245), (.008, .285), (-.020, .262), (-.040, .215), (-.047, .165), (-.034, .155), (-.046, .135), (-.040, .080), (-.020, .045)], 0), folha=([(0, .04), (.06, .075), (.082, .13), (.055, .20), (0, .27), (-.055, .20), (-.082, .13), (-.06, .075)], 0), escama=([(0, 0), (.06, .035), (.088, .10), (.08, .17), (.04, .205), (0, .215), (-.04, .205), (-.08, .17), (-.088, .10), (-.06, .035)], 0), petala=([(0, 0), (.05, .06), (.085, .14), (.07, .21), (.025, .235), (0, .215), (-.025, .235), (-.07, .21), (-.085, .14), (-.05, .06)], 0), tabua=([(-.075, 0), (.07, .005), (.085, .03), (.08, .19), (.055, .225), (-.05, .22), (-.08, .195), (-.085, .02)], 0), retalho=([(-.09, .01), (-.03, .025), (.03, 0), (.09, .02), (.075, .10), (.095, .18), (.03, .20), (-.02, .18), (-.085, .205), (-.07, .11)], 0), asa=([(-.095, 0), (-.060, .035), (-.030, .005), (.0, .055), (.040, .030), (.055, .085), (.100, .075), (.088, .140), (.125, .175), (.06, .215), (-.01, .235), (-.085, .255), (-.105, .225), (-.085, .13)], 0))
class Chapa(Item):
    AREAS = dict(face=(20, 20, 560, 560, 'FACE', 'vista de frente|o que passa do contorno some|vale nos dois lados'), cabo=(610, 20, 180, 560, 'CABO', 'nervura ou cálamo|em cima: ponta'))
def chapa(nome, cores, forma='folha', pinta=None, enfeita=None, torce=10, grossa=1.):
    s = Chapa(nome, 'chapa', cores); C = np.array(CHAPAS[forma][0], float); dura = forma in ('escama', 'tabua'); c = curva(np.vstack([C, C[:1]]), len(C)*3)[:-1] if forma in ('folha', 'petala', 'escama') else C; cx = [(0, z, (.030 if forma == 'escama' else .020)*grossa) for z in ((.10, .15) if dura else (.10, .16, .21))]
    if forma == 'tabua': cx = []
    R = roda((0, 1, 0), torce); dobra = (lambda x, z: 2.2*x*x+1.2*(z-.12)**2) if not dura else (lambda x, z: 1.5*x*x if forma == 'escama' else 0); s.placa(c, (.024 if dura else .012)*grossa, .012, (.008 if dura else .003)*grossa, cx if forma not in ('retalho', 'asa') else (), 'face', R=R, quad=(0, .135, .14), passo=.05, bojo=lambda x, z: -dobra(x, z)); s.ESTICA = dict(face=1.)
    if forma in ('pena', 'folha'): P = [np.array([0, -.018*grossa+dobra(0, z), z])@R.T for z in (-.01, .05, .12, .18, .235)]; s.cano(P, [.008, .007, .006, .004, .002], 5, 'cabo', 9)
    s.R = R; s.E = dict(pe=(0, 0, .02), topo=tuple(np.array([0, 0, .24])@R.T), frente=(0, -.03, .12)); return s.fim(pinta, enfeita, cabo='b')
PONTAS = dict(garra=([(-.06, 0, .05), (-.045, 0, .13), (.01, 0, .18), (.07, 0, .16), (.095, 0, .09)], [.040, .037, .028, .016, .0006]), dente=([(0, 0, .17), (.004, 0, .12), (.012, 0, .06), (.03, 0, 0)], [.050, .050, .036, .0006]), presa=([(-.055, 0, .22), (-.05, 0, .15), (-.02, 0, .08), (.03, 0, .035), (.09, 0, .03)], [.036, .035, .028, .017, .0006]), espinho=([(-.03, 0, 0), (-.01, 0, .09), (.01, 0, .17), (.035, 0, .26)], [.036, .026, .014, .0006]), chifre=([(-.05, 0, 0), (-.075, 0, .07), (-.045, 0, .14), (.03, 0, .18), (.065, 0, .25)], [.044, .040, .032, .020, .0006]), osso=([(-.06, 0, .05), (-.02, 0, .10), (.02, 0, .14), (.06, 0, .19)], [.022, .017, .017, .022]))
class Ponta(Item):
    AREAS = dict(corpo=(20, 20, 600, 860, 'PONTA', 'dá a volta|em cima: raiz|embaixo: ponta'), raiz=(650, 20, 350, 200, 'RAIZ', 'anel onde prende'))
def ponta(nome, cores, forma='garra', pinta=None, enfeita=None, raiz=True):
    s = Ponta(nome, 'ponta', cores)
    if forma == 'molar':
        s.corpo([(0, .050), (.02, .070), (.07, .074), (.095, .055), (.088, .02)], 8, 'corpo', (0, 0, .10), liso=False); s.mexe(lambda x, y, z: (x, y*.85, z+(.018*np.cos(4*np.arctan2(y, x)) if z > .17 and np.hypot(x, y) > .04 else 0))); [s.cano([(x*.8, y, .115), (x, y, .06), (x*1.25, y, 0)], [.030, .024, .004], 6, 'raiz', 6) for x, y in ((-.038, -.01), (.038, -.01), (0, .03))]; raiz = False
    else:
        P, r = PONTAS[forma]; s.cano(P, r, 7, 'corpo', 13); P = np.array(P); d = un(P[1]-P[0])
        if forma == 'osso': [s.ovo(.030, 8, 'raiz', p+np.array(q), (1, .9, 1), 6) for p, q in ((P[0], (-.022, 0, .012)), (P[0], (.010, 0, -.022)), (P[-1], (.022, 0, -.010)), (P[-1], (-.012, 0, .020)))]; raiz = False
        if raiz: s.corpo([(-.012, r[0]*.9), (-.008, r[0]*1.25), (.016, r[0]*1.25), (.022, r[0]*1.0)], 8, 'raiz', P[0], d, False)
        s.E = dict(raiz=tuple(P[0]), ponta=tuple(P[-1]), frente=(float(P[1][0]), -r[0], float(P[1][2])))
    return s.fim(pinta, enfeita, raiz='a' if forma in ('osso', 'molar') else 'b')
class Fruto(Item):
    AREAS = dict(corpo=(20, 20, 980, 420, 'CORPO', 'dá a volta|em cima: ponta'), chapeu=(20, 470, 700, 250, 'CHAPÉU', 'noz, cogumelo e cálice|dá a volta'), cabo=(750, 470, 250, 250, 'CABO', 'dá a volta'))
def fruto(nome, cores, forma='semente', pinta=None, enfeita=None):
    s = Fruto(nome, 'fruto', cores); t = .2
    if forma == 'semente': s.corpo([(0, .001), (.02, .045), (.07, .075), (.12, .058), (.17, .024), (.20, .001)], 10, eixo=(.25, 0, 1)); s.mexe(lambda x, y, z: (x, y*.72, z))
    if forma == 'noz': s.corpo([(0, .001), (.03, .045), (.08, .070), (.13, .072)], 12); s.corpo([(.115, .080), (.125, .088), (.155, .075), (.180, .035), (.185, .01)], 12, 'chapeu'); s.cano([(0, 0, .18), (.01, 0, .205), (.03, 0, .225)], [.009, .008, .010], 5, 'cabo', 5); t = .2
    if forma == 'bulbo': s.corpo([(0, .02), (.02, .065), (.06, .085), (.10, .060), (.14, .022), (.16, .014)], 10); s.leque((0, 0, .145), [-38, 0, 36], [.085, .115, .08], .034, 'b', forma='folha'); [s.chifre((x, 0, .01), (x*9, 0, -1), .035, .006, 'creme', (x*3, 0, 0), 4, 4) for x in (-.02, 0, .02)]; t = .15
    if forma == 'fruta': s.ovo(.085, 12); s.mexe(lambda x, y, z: (x, y, z-.022*np.exp(-(x*x+y*y)/.0009)*(z > .1))); s.cano([(0, 0, .145), (.004, 0, .18), (.018, 0, .205)], [.006, .007, .009], 5, 'cabo', 5); s.lamina_((.006, 0, .18), (1, 0, .35), .085, .045, 'b'); t = .17
    if forma == 'bagas': [s.ovo(r, 10, onde=(x, y, z)) for r, x, y, z in ((.050, -.045, -.01, .05), (.050, .050, 0, .055), (.046, .0, .01, .115))]; s.leque((0, .0, .15), [-65, 0, 65], .075, .045, 'b', forma='folha'); t = .16
    if forma == 'cogumelo': s.corpo([(0, .034), (.03, .030), (.10, .026)], 9, 'cabo'); s.corpo([(.085, .03), (.080, .092), (.100, .100), (.145, .072), (.170, .030), (.174, .001)], 12, 'chapeu'); t = .17
    if forma == 'capulho': [s.ovo(.048, 9, onde=(x, y, z)) for x, y, z in ((-.045, -.01, .10), (.045, -.01, .10), (0, -.03, .085), (0, .02, .145), (0, .045, .09))]; s.corpo([(.0, .010), (.03, .030), (.055, .050)], 8, 'chapeu'); s.leque((0, -.03, .035), [-70, 0, 70], .085, .045, 'd', forma='folha'); s.cano([(0, 0, .03), (.01, 0, 0), (-.005, 0, -.04)], .008, 5, 'cabo', 5); t = .19
    if forma == 'broto': s.ovo(.058, 10, achata=(1.15, .9, .9)); s.cano([(0, 0, .09), (.005, 0, .13), (0, 0, .165)], [.010, .008, .007], 5, 'cabo', 5); s.leque((0, 0, .16), [-62, 58], [.11, .12], .062, 'b', forma='folha'); t = .17
    s.E = dict(topo=(0, 0, t), frente=(0, -.08, .07)); return s.fim(pinta, enfeita, chapeu='c', cabo='d')
class Concha(Item):
    AREAS = dict(casca=(20, 20, 980, 560, 'CASCA', 'leque: em cima a beira, embaixo o pé|espiral: dá a volta, em cima a boca'), boca=(20, 610, 480, 200, 'BOCA', 'beira de dentro'))
def concha(nome, cores, forma='leque', pinta=None, enfeita=None):
    s = Concha(nome, 'concha', cores)
    if forma == 'leque':
        n = 21; a = np.radians(np.linspace(-82, 82, n)); R = np.array([.190, .175, .13, .08, .03, .012]); h = np.array([.004, .020, .040, .042, .028, .014]); B = lambda k: np.array([[(r*np.sin(x)*.62*(1+.25*r/.19), k*(q+(.007*(r/.19) if i % 2 else 0)), .03+r*np.cos(x*.62)*(1 if r > .05 else .9)) for i, x in enumerate(a)] for r, q in zip(R*(1), h)])
        A = np.concatenate([B(-1), B(1)[:, ::-1]], 1); w = np.linspace(0, 1, n); s.grade(A, 'casca', fecha=True, tampas=True, u=np.r_[w, w[::-1], 0])
        for k in (-1, 1): s.lamina_((k*.008, 0, .042), (k, 0, -.12), .055, .045, 'c', forma='petala', esp=.012)
        s.ESTICA = dict(casca=.6)
    if forma == 'espiral':
        t = np.linspace(0, 1, 34); q = t*2.35*2*np.pi; r = .088*np.exp(-t*2.3); P = np.stack([-np.cos(q)*r+.005, -.045*t, .10+np.sin(q)*r*1.05], 1); P[0] += [0, 0, -.02]; s.cano(P, .056*np.exp(-t*2.25), 9, 'casca', 34, chato=.9); d = un(P[0]-P[1]); s.corpo([(0, .050), (.006, .060), (.012, .054), (.0, .040)], 10, 'boca', P[0], d, False); s.corpo([(.002, .038), (.004, .036)], 10, None, P[0], d, False, 'noite'); s.ESTICA = dict(casca=2.2)
    if forma == 'torre':
        t = np.linspace(0, 1, 40); q = t*4*2*np.pi-1.6; r = .052*(1-t)**1.0+.001; P = np.stack([np.cos(q)*r, np.sin(q)*r, .045+.20*t**.85], 1); s.cano(P, .044*(1-t)**.9+.002, 7, 'casca', 40); d = un(P[0]-P[1]); s.corpo([(0, .038), (.006, .048), (.012, .042)], 9, 'boca', P[0], d, False); s.ESTICA = dict(casca=3.)
    s.E = dict(topo=(0, 0, .2), frente=(0, -.06, .1)); return s.fim(pinta, enfeita, boca='b')
class Papel(Item):
    AREAS = dict(frente=(20, 20, 560, 560, 'FOLHA', 'texto, desenho ou carimbo'), rolo=(20, 610, 560, 280, 'ROLO', 'dá a volta|em pé, de ponta a ponta'), verso=(610, 20, 390, 390, 'VERSO', 'aba da carta'), ponta=(610, 440, 390, 200, 'PONTEIRA', 'dá a volta'))
def papel(nome, cores, forma='rolo', pinta=None, enfeita=None, selo='c'):
    s = Papel(nome, 'papel', cores)
    if forma == 'rolo':
        e = un([.62, 0, 1]); o = np.array([-.065, 0, .03]); s.corpo([(0, .034), (.001, .040), (.209, .040), (.21, .034)], 10, 'rolo', o, e, True); [s.corpo([(-.012, .012), (-.008, .024), (.008, .024), (.012, .018)], 8, 'ponta', o+e*z, e*k) for z, k in ((-.012, -1), (.222, 1))]; c = o+e*.105; s.corpo([(-.016, .043), (-.015, .0445), (.015, .0445), (.016, .043)], 10, None, c, e, True, 'b'); s.corpo([(0, .024), (.006, .024), (.010, .018)], 9, None, c+[0, -.043, 0], (0, -1, 0), False, selo); s.E = dict(selo=tuple(c+[0, -.055, 0]), topo=tuple(o+e*.23)); s.ESTICA['frente'] = 1.
    if forma == 'aberto':
        z = np.linspace(0, 1, 9); A = np.array([[(x, .012*np.sin(q*np.pi)+0, .215-.19*q) for x in (-.078, .078)] for q in z]); pr = (.19/560)/(.156/560)
        for k in (1, -1): s.grade(A+[0, -.002*k, 0], 'frente', volta=False, u=[0, 1] if k > 0 else [1, 0]); s.P[-1]['T'] = vira(s.P[-1], (0, k, .12))
        for zz in (.222, .018): s.corpo([(-.088, .018), (-.086, .021), (.086, .021), (.088, .018)], 8, 'rolo', (0, .004, zz), (1, 0, 0)); [s.corpo([(0, .012), (.006, .016), (.018, .015), (.024, .006)], 7, 'ponta', (k*.088, .004, zz), (k, 0, 0)) for k in (-1, 1)]
        s.ESTICA['frente'] = pr; s.E = dict(selo=(0, -.006, .05), topo=(0, 0, .24))
    if forma == 'carta':
        R = roda((0, 1, 0), 8); s.caixa((.24, .020, .165), (0, 0, .02), dict(frente='frente', costas='verso'), 'a', 'a', .006, R); s.placa([(-.118, .163), (-.004, .072), (.004, .072), (.118, .163)], .006, .006, .002, (), cor='d', onde=(0, -.012, .02), R=R, passo=.2); p = np.array([0, -.020, .078])@R.T+[0, 0, .02]; selo and s.corpo([(0, .027), (.007, .026), (.011, .018)], 9, None, p, (0, -1, 0), False, selo); s.ESTICA['frente'] = .69; s.E = dict(selo=tuple(p+[0, -.011, 0]), topo=(0, 0, .2))
    if forma == 'bilhete':
        k = .018; C = [(-.07, 0), (.07, 0), (.07, k), (.088, k), (.088, .22-k), (.07, .22-k), (.07, .22), (-.07, .22), (-.07, .22-k), (-.088, .22-k), (-.088, k), (-.07, k)]; R = roda((0, 1, 0), 8); s.placa(C, .008, .006, .004, (), 'frente', R=R, quad=(0, .11, .115), passo=.1); p = np.array([.045, -.010, .045])@R.T; selo and s.corpo([(0, .027), (.006, .026), (.010, .018)], 9, None, p, (0, -1, 0), False, selo); s.ESTICA['frente'] = 1.; s.E = dict(selo=tuple(p+[0, -.011, 0]), topo=(0, 0, .22))
    return s.fim(pinta, enfeita, ponta='ouro')
class Comida(Item):
    alto = 24
    AREAS = dict(corpo=(20, 20, 980, 420, 'CORPO', 'dá a volta|em cima: cobertura'), topo=(20, 470, 420, 420, 'TOPO', 'visto de cima'), lado=(470, 470, 530, 250, 'FORMINHA E LADOS', 'dá a volta'))
def comida(nome, cores, forma='pao', pinta=None, enfeita=None):
    s = Comida(nome, 'comida', cores); t = .12
    if forma == 'pao': s.ovo(.075, 12, eixo=(1, 0, 0), m=9, onde=(0, 0, .062), achata=(1.75, .95, .85)); s.mexe(lambda x, y, z: (x, y, max(z, .012))); [s.cano([(x-.03, -.045, .098), (x, 0, .131), (x+.03, .045, .098)], [.003, .009, .003], 4, None, 6, cor='b') for x in (-.065, 0, .065)]
    if forma == 'bolinho': s.corpo([(0, .052), (.075, .078)], 14, 'lado', liso=False); s.corpo([(.068, .080), (.078, .094), (.105, .092), (.135, .060), (.150, .020), (.152, .001)], 12); t = .15
    if forma == 'bolo': s.corpo([(0, .098), (.004, .100), (.082, .100), (.086, .097)], 14, 'lado'); s.corpo([(.060, .103), (.088, .104), (.100, .094), (.104, .001)], 14); t = .104
    if forma == 'fatia':
        C = [(-.11, .03), (.10, -.055), (.11, .0), (.09, .06)]; V = [(x, y, z) for z in (0, .085) for x, y in C]; s._(V, [(4, 5, 6, 7)], [[((V[i][0]+.12)/.24, .5-V[i][1]/.24) for i in (4, 5, 6, 7)]], 'topo', volta=False); s._(V, [(3, 2, 1, 0)], cor='b'); q = s._(V, [(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)], [[(0, 1), (1, 1), (1, 0), (0, 0)]]*4, 'lado'); q['T'] = vira(q, (0, 0, .04)); s.ESTICA = dict(lado=.85*530/250*.45, topo=1.); t = .085
    if forma == 'favo': s.placa(regular(6, .098)[:, ::1]*[1, 1]+[0, .1], .028, .008, .022, (), 'topo', R=roda((0, 1, 0), 15), quad=(0, .1, .102), passo=.2); [s.ovo(r, 8, None, (x, -.026, z), (1, .7, 1.5), 6, 'b') for r, x, z in ((.020, .02, .020), (.014, -.025, .035))]; s.ESTICA = dict(topo=1.); s.alto = 8; t = .2
    if forma == 'espeto': e = un([.45, 0, 1]); s.cano([e*0, e*.13, e*.27], [.003, .007, .007], 5, None, 4, cor='madeira'); [s.ovo(.037, 10, onde=e*z+[0, 0, 0], achata=(1.05, 1, .9)) for z in (.085, .150, .215)]; s.alto = 8; t = .25
    if forma == 'bala':
        s.ovo(.055, 10, onde=(0, 0, .06), achata=(1.1, 1, 1), eixo=(1, 0, 0)); s.alto = 8
        for k in (-1, 1): s.corpo([(.0, .012), (.022, .020), (.062, .056), (.055, .004)], 9, 'lado', (k*.050, 0, .06), (k, 0, 0), False)
    if forma == 'rosca': a = np.arange(16)*2*np.pi/16; P = np.stack([np.cos(a)*.082, np.sin(a)*.082, a*0+.04], 1); s.tubo(P, .037, 8, 'corpo', volta=True, liso=True, lado=(0, 0, 1)); U = s.P[-1]['U']; s.P[-1]['U'] = np.stack([U[:, :, 1], 1-abs(2*U[:, :, 0]-1)], 2); s.ESTICA = dict(corpo=.4); s.alto = 34; t = .08
    s.E = dict(topo=(0, 0, t), frente=(0, -.08, .05)); return s.fim(pinta, enfeita, topo='a', lado='b')
MOLDES = dict(disco=regular(18), gota=_esp([[0, 1], [.30, .45], [.72, -.25], [.45, -.85], [-.45, -.85], [-.72, -.25], [-.30, .45]], 28), coracao=SIMB['coracao'][::2], estrela=_estrela(5, .55), lua=SIMB['lua'][::2], folha=_esp([[0, 1], [.5, .3], [.5, -.4], [0, -1], [-.5, -.4], [-.5, .3]], 24), losango=SIMB['losango']*[1.25, 1], brasao=np.array([[-.75, .8], [0, 1], [.75, .8], [.72, -.1], [0, -1], [-.72, -.1]]), sol=_estrela(8, .74), flor=np.array([[np.cos(t)*(.82+.18*np.cos(5*t)), np.sin(t)*(.82+.18*np.cos(5*t))] for t in np.linspace(0, 2*np.pi, 31)[:-1]+np.pi/2]), octo=regular(8))
class Joia(Item):
    AREAS = dict(face=(20, 20, 560, 560, 'FACE', 'vista de frente|o que passa do contorno some'), aro=(20, 610, 980, 130, 'ARO', 'dá a volta pelo aro'), cordao=(20, 770, 980, 120, 'CORDÃO', 'de ponta a ponta'))
def joia(nome, cores, forma='pingente', molde='disco', pinta=None, enfeita=None, gema='c'):
    s = Joia(nome, 'joia', cores); anel = lambda R, r, z, e=(0, 1, 0), q=7, ch=1.: s.tubo([(np.cos(x)*R, 0, z+np.sin(x)*R) if e[1] else (np.cos(x)*R, np.sin(x)*R, z) for x in np.arange(18)*2*np.pi/18], r, q, 'aro', volta=True, lado=e, chato=ch); M = np.array(MOLDES[molde], float)
    def face(r, z, y=0., moldura=True): s.placa(M*r+[0, z], .016, r*.12, .010, (), 'face', onde=(0, y, 0), quad=(0, z, r*1.03), passo=.05 if r > .07 else .035, bojo=lambda x, zz: .010*(1-min(1, (x*x+(zz-z)**2)/r/r))); moldura and s.tubo([(x, y-.006, zz) for x, zz in M*r*1.02+[0, z]], r*.075, 5, 'aro', volta=True)
    if forma == 'anel': anel(.072, .016, .088, (0, 1, 0), 7, 1.5); s.corpo([(-.004, .022), (.012, .032), (.018, .034)], 8, 'aro', (0, 0, .160)); gema and s.gema((0, 0, .186), .034, gema, alto=.85, n=8); s.E = dict(topo=(0, 0, .21), frente=(0, -.02, .09))
    if forma == 'pingente': face(.070, .075); s.cano([(0, 0, .155), (-.045, .01, .20), (-.085, .03, .255), (0, .055, .30), (.085, .03, .255), (.045, .01, .20), (0, 0, .155)], .0055, 5, 'cordao', 26); s.anel((0, 0, .158), .013, .010, 'ouro', (0, 0, 1), 8); gema and s.gema((0, -.024, .075), .024, gema, (0, -1, 0), .7); s.E = dict(topo=(0, 0, .155), frente=(0, -.03, .075), pe=(0, 0, 0))
    if forma == 'broche': face(.098, .10); gema and s.gema((0, -.028, .10), .032, gema, (0, -1, 0), .7); s.E = dict(topo=(0, 0, .2), frente=(0, -.035, .10), pe=(0, 0, 0))
    if forma == 'bracelete': s.tubo([(np.cos(x)*.092, np.sin(x)*.092, .03) for x in np.arange(18)*2*np.pi/18], .024, 7, 'aro', volta=True, lado=(0, 0, 1)); gema and s.gema((0, -.118, .034), .030, gema, (0, -1, .2), .8); s.alto = 28; s.E = dict(topo=(0, 0, .05), frente=(0, -.12, .03))
    if forma == 'fivela': C = np.array([(-.10, .02), (-.08, 0), (.08, 0), (.10, .02), (.10, .15), (.08, .17), (-.08, .17), (-.10, .15)]); s.tubo([(x, 0, z) for x, z in C], .017, 5, 'aro', volta=True); s.caixa((.022, .020, .175), (0, -.008, 0), cor='d', ch=.005); s.caixa((.35, .012, .095), (0, .016, .037), cor='b', ch=.005); gema and s.gema((0, -.024, .085), .024, gema, (0, -1, 0), .7); s.E = dict(topo=(0, 0, .18), frente=(0, -.03, .085))
    s.ESTICA = dict(face=1.); return s.fim(pinta, enfeita, aro='ouro', cordao='couro')
class Peca(Item):
    AREAS = dict(face=(20, 20, 560, 560, 'FACE', 'mostrador, engrenagem ou vidro'), corpo=(610, 20, 390, 560, 'CORPO', 'dá a volta|em cima: topo'), aro=(20, 610, 980, 130, 'ARO', 'dá a volta'))
def peca(nome, cores, forma='engrenagem', pinta=None, enfeita=None, n=9):
    s = Peca(nome, 'peca', cores); roda_ = lambda R, r, z, ch=1.: s.tubo([(np.cos(x)*R, 0, z+np.sin(x)*R) for x in np.arange(18)*2*np.pi/18], r, 7, 'aro', volta=True, lado=(0, 1, 0), chato=ch); R = .1
    if forma == 'engrenagem': a = np.arange(n)*2*np.pi/n; p = np.pi/n; C = [(np.cos(x+d)*r, np.sin(x+d)*r+.11) for x in a for d, r in ((-.78*p, .082), (-.48*p, .110), (.48*p, .110), (.78*p, .082))]; s.placa(C, .022, .008, .016, (), 'face', quad=(0, .11, .115), passo=.12); s.corpo([(-.030, .034), (-.024, .042), (.024, .042), (.030, .034)], 10, None, (0, 0, .11), (0, 1, 0), False, 'b'); s.corpo([(0, .020), (.001, .019)], 10, None, (0, -.0305, .11), (0, -1, 0), False, 'noite')
    if forma == 'valvula': roda_(.088, .018, .11); [s.cano([(0, 0, .11), (np.cos(x)*.088, 0, .11+np.sin(x)*.088)], .012, 6, None, 2, cor='d') for x in G(90, 210, 330)]; s.corpo([(-.02, .024), (-.014, .034), (.014, .034), (.020, .020)], 8, 'corpo', (0, 0, .11), (0, -1, 0), False)
    if forma == 'sino': s.corpo([(.02, .098), (.035, .100), (.055, .080), (.11, .062), (.15, .050), (.175, .025), (.178, .001)], 14); s.corpo([(.018, .080), (.021, .078)], 14, None, cor='noite'); s.ovo(.024, 8, None, (0, 0, .012), cor='b'); s.tubo([(np.cos(x)*.022, 0, .195+np.sin(x)*.022) for x in np.arange(10)*2*np.pi/10], .007, 5, 'aro', volta=True, lado=(0, 1, 0))
    if forma in ('bussola', 'lente'):
        z = .11 if forma == 'bussola' else .175; r = .088 if forma == 'bussola' else .070; roda_(r, .016, z, 1.3); D = regular(18, r); q = .012 if forma == 'bussola' else .006
        for k in (-1, 1): V = np.vstack([[(0, k*q*1.3, z)], np.stack([D[:, 0], np.full(18, k*q*.6), z+D[:, 1]], 1)]); p = s._(V, [(0, i+1, (i+1) % 18+1) for i in range(18)], [[(.5+V[j][0]/r/2, .5-(V[j][2]-z)/r/2) for j in (0, i+1, (i+1) % 18+1)] for i in range(18)], 'face'); p['T'] = vira(p, (0, 0, z))
        if forma == 'bussola': s.corpo([(-.012, .016), (.012, .016)], 8, 'aro', (0, 0, z+r+.024)); s.tubo([(np.cos(x)*.018, 0, z+r+.050+np.sin(x)*.018) for x in np.arange(10)*2*np.pi/10], .006, 5, 'aro', volta=True, lado=(0, 1, 0)); [s.lamina_((0, -.020, z), np.array(d)*k, .062, .030, c, forma='espinho') for d in [un([.5, 0, 1])] for k, c in ((1, 'b'), (-1, 'creme'))]; s.bola((0, -.024, z), .010, 'ouro', 7)
        else: s.corpo([(0, .012), (.01, .018), (.075, .014), (.09, .020), (.10, .014)], 8)
    if forma == 'chave': e = un([.42, 0, 1]); o = np.array([-.05, 0, .01]); L = np.cross(e, [0, 1, 0]); s.corpo([(0, .012), (.005, .015), (.15, .013), (.16, .020), (.17, .014)], 8, 'corpo', o, e); c = o+e*.212; s.tubo([c+(e*np.cos(x)+L*np.sin(x))*.040 for x in np.arange(14)*2*np.pi/14], .012, 6, 'aro', volta=True, lado=(0, 1, 0)); Ry = np.stack([L, [0, 1, 0], e], 1); [s.caixa((w, .016, .020), o+e*z-L*(w/2+.006)*np.sign(L[0])*-1, cor='d', ch=.003, R=Ry) for z, w in ((.008, .050), (.046, .036))]
    if forma == 'mola': t = np.linspace(0, 1, 61); q = t*4.5*2*np.pi; s.cano(np.stack([np.cos(q)*.062, np.sin(q)*.062, .015+.19*t], 1), .012, 6, 'corpo', 61, liso=True); s.ESTICA['corpo'] = 9.
    if forma == 'cravo': e = un([-.35, 0, 1]); o = np.array([.04, 0, 0]); s.corpo([(0, .001), (.05, .013), (.17, .022)], 4, 'corpo', o, e, False); s.corpo([(.165, .030), (.172, .046), (.190, .046), (.205, .024)], 8, 'aro', o, e, False)
    if forma == 'rebite': s.corpo([(0, .046), (.006, .052), (.075, .052)], 12); s.corpo([(.070, .092), (.080, .098), (.092, .098), (.096, .080), (.120, .066), (.138, .035), (.142, .001)], 14, 'aro'); s.ESTICA['aro'] = 1.
    s.E = dict(topo=(0, 0, .22), frente=(0, -.03, .11)); s.ESTICA['face'] = 1.; return s.fim(pinta, enfeita, aro='ouro')
class Fibra(Item):
    AREAS = dict(corpo=(20, 20, 980, 560, 'FIO OU PANO', 'dá a volta|novelo: listras de fio'), amarra=(20, 610, 560, 150, 'AMARRA', 'dá a volta'), outra=(610, 610, 390, 280, 'SEGUNDO FIO', 'mecha do meio da trança'))
def fibra(nome, cores, forma='novelo', pinta=None, enfeita=None):
    s = Fibra(nome, 'fibra', cores); t = .18
    if forma == 'novelo': s.ovo(.088, 14, m=9, eixo=(.5, -.3, 1)); [s.tubo([np.array([0, 0, .088])+(np.array(u)*np.cos(x)+np.cross(w, u)*np.sin(x))*.089 for x in np.arange(18)*2*np.pi/18], .0075, 4, None, c, volta=True) for w, u, c in ((un([1, 0, .5]), un([-.5, 0, 1]), 'b'), (un([-.7, .3, 1]), un([1, 0, .7]), 'b'), (un([.2, 1, .3]), un([1, -.2, 0]), 'a'))]; s.cano([(.06, -.06, .02), (.12, -.07, .008), (.15, -.03, .008), (.19, -.05, .008)], .007, 5, None, 10, cor='b')
    if forma == 'tufo': [s.chifre((x*.02, y, .045), (x*.55, y*4, 1), h, .028, c, (x*.85, 0, -.28*abs(x)), 6, 8) for x, y, h, c in ((-1, 0, .12, 'a'), (1, 0, .12, 'a'), (-.72, .014, .155, 'b'), (.74, .014, .155, 'b'), (-.40, -.010, .165, 'a'), (.42, -.010, .160, 'a'), (.05, .008, .19, 'a'), (-.18, -.024, .125, 'b'), (.22, -.026, .115, 'a'))]; s.corpo([(0, .020), (.012, .034), (.05, .036), (.064, .030)], 9); s.corpo([(.030, .038), (.032, .042), (.052, .042), (.054, .038)], 9, 'amarra'); t = .22
    if forma == 'tranca':
        for i in range(6):
            for k in (-1, 1): s.ovo(.040, 8, 'corpo' if k < 0 else 'outra', (0, 0, 0), (1, 1, 1), 6, eixo=(k*.75, 0, 1)); q = np.array([k*.024, -.004*k, .058+.026*i+.013*(k > 0)]); R = roda((0, 1, 0), k*37); s.mexe(lambda x, y, z: (R@(np.array([x, y, z])@R*[.62, .75, 1.05]))+q)
        for z in (.030, .222): s.corpo([(-.014, .030), (-.011, .038), (.011, .038), (.014, .030)], 9, 'amarra', (0, 0, z), liso=False)
        [s.chifre((x, 0, .024), (x*16, 0, -1), .050, .016, c, (0, 0, 0), 5, 4) for x, c in ((-.014, 'a'), (.014, 'b'), (0, 'a'))]; s.chifre((0, 0, .228), (.1, 0, 1), .035, .022, 'a', (0, 0, 0), 6, 4); t = .25
    if forma == 'bandagem': s.corpo([(-.045, .060), (-.043, .078), (.043, .078), (.045, .060)], 14, 'corpo', (0, 0, .078), (.45, -1, 0)); [s.corpo([(0, r), (.0012*(i+1), r*.98)], 14, None, np.array([0, 0, .078])+un([.45, -1, 0])*.0448, (.45, -1, 0), False, c) for i, (r, c) in enumerate(((.070, 'a'), (.054, 'b'), (.040, 'a'), (.022, 'noite')))]; s.fita([(.03, .01, .006), (.09, .0, .010), (.13, .01, .004), (.18, .0, .012)], .06, 'a'); t = .155
    if forma == 'meada': [s.tubo([(np.sin(x)*(.060+d)*(1-.25*np.cos(2*x)), y, .115+np.cos(x)*(.095+d)) for x in np.arange(20)*2*np.pi/20], .020, 6, 'corpo' if c == 'a' else None, None if c == 'a' else c, volta=True) for d, y, c in ((0, 0, 'a'), (-.022, -.014, 'b'), (.008, .018, 'a'))]; s.corpo([(-.022, .046), (-.018, .056), (.018, .056), (.022, .046)], 9, 'amarra', (0, 0, .115)); s.mexe(lambda x, y, z: (x*1.15, y*.85, z)); s.ESTICA['corpo'] = 4.; t = .22
    s.E = dict(topo=(0, 0, t), frente=(0, -.08, .09)); return s.fim(pinta, enfeita, amarra='c', outra='b')
class Nucleo(Item):
    AREAS = dict(alma=(20, 20, 980, 560, 'ALMA', 'dá a volta|o símbolo vai no meio'), aro=(20, 610, 980, 130, 'ARO', 'dá a volta'), pe=(20, 770, 560, 120, 'PÉ', 'dá a volta'))
def nucleo(nome, cores, forma='orbe', pinta=None, enfeita=None, aros=1):
    s = Nucleo(nome, 'nucleo', cores); z = .135
    if forma == 'orbe': s.ovo(.076, 14, 'alma', (0, 0, z), m=9)
    if forma == 'prisma': s.corpo([(-.105, .001), (-.03, .064), (.03, .064), (.105, .001)], 6, 'alma', (0, 0, z))
    if forma == 'cubo': s.corpo([(-.07, .048), (-.055, .060), (.055, .060), (.07, .048)], 8, 'alma', (0, 0, 0), liso=False); q = lambda x, y, zz: np.hypot(x, y)/max(abs(x), abs(y), 1e-9) if np.hypot(x, y) > .01 else 1; s.mexe(lambda x, y, zz: (x*q(x, y, zz), y*q(x, y, zz), zz+z))
    if forma == 'gota': s.corpo([(-.075, .001), (-.060, .045), (-.02, .072), (.02, .060), (.07, .022), (.11, .001)], 12, 'alma', (0, 0, z))
    for i in range(aros): w = un([(-.45, .55)[i], -.25, 1]); u = un(np.cross(w, [0, 1, 0])); v = np.cross(w, u); s.tubo([np.array([0, 0, z])+(u*np.cos(x)+v*np.sin(x))*(.104+.012*i) for x in np.arange(22)*2*np.pi/22], .0085, 6, 'aro', volta=True, lado=w, chato=.6)
    s.corpo([(0, .050), (.010, .054), (.022, .036), (.030, .030)], 8, 'pe', liso=False); [s.chifre((np.sin(a)*.034, -np.cos(a)*.034, .018), (np.sin(a), -np.cos(a), .9), .075, .012, 'd', (-np.sin(a)*.35, np.cos(a)*.35, .35), 5, 5) for a in G(60, 180, 300)]
    s.E = dict(topo=(0, 0, z+.08), frente=(0, -.08, z), lado_d=(.1, 0, z), lado_e=(-.1, 0, z)); return s.fim(pinta, enfeita, aro='ouro', pe='d')
BASES = dict(pedra=(pedra, 'cristal cacho lapidada seixo bruto geodo lasca perola'), chapa=(chapa, ' '.join(CHAPAS)), ponta=(ponta, ' '.join([*PONTAS, 'molar'])), fruto=(fruto, 'semente noz bulbo fruta bagas cogumelo capulho broto'), concha=(concha, 'leque espiral torre'), papel=(papel, 'rolo aberto carta bilhete'), comida=(comida, 'pao bolinho bolo fatia favo espeto bala rosca'), joia=(joia, 'anel pingente broche bracelete fivela'), peca=(peca, 'engrenagem valvula sino bussola lente chave mola cravo rebite'), fibra=(fibra, 'novelo tufo tranca bandagem meada'), nucleo=(nucleo, 'orbe prisma cubo gota'))
