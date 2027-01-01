"""Bases dos objetos: pote, bau, caixa, placa, medalha, ferramenta e movel. Chao em z = 0 e meio em x = y = 0 (ferramenta: pe do cabo na origem, como a picareta e o machado do jogo).
 pote('nome', '#a #b #c #d', forma='redondo', tampa='rolha', pinta=f, enfeita=f)   mesma ideia das armas"""
from kit import *
def fim(s, pinta, enfeita): pinta and pinta(s); enfeita and enfeita(s); return s
POTES = dict(redondo=([(0, .035), (.008, .052), (.035, .074), (.070, .074), (.100, .046), (.115, .024)], 12), alto=([(0, .034), (.010, .044), (.110, .044), (.135, .022)], 10), cone=([(0, .060), (.010, .076), (.030, .072), (.115, .022)], 10), facetado=([(0, .030), (.045, .070), (.085, .062), (.120, .024)], 6), vaso=([(0, .060), (.02, .075), (.11, .125), (.20, .105), (.25, .070), (.28, .085)], 12), barril=([(0, .23), (.05, .255), (.30, .30), (.55, .255), (.60, .23)], 14), saco=([(0, .09), (.02, .125), (.09, .140), (.17, .095), (.205, .040)], 10), balde=([(0, .13), (.26, .17)], 12), tigela=([(0, .05), (.01, .06), (.05, .12), (.085, .135)], 12), lampiao=([(0, .07), (.02, .085), (.05, .065), (.19, .065), (.21, .085), (.24, .05)], 6))
class Pote(Base):
    AREAS = dict(corpo=(20, 20, 980, 560, 'CORPO', 'dá a volta|a frente fica no meio|as pontas se encontram nas costas'), boca=(20, 610, 480, 130, 'GARGALO', 'dá a volta'), tampa=(530, 610, 470, 130, 'TAMPA', 'dá a volta'), topo=(20, 770, 120, 120, 'TOPO', ''))
def pote(nome, cores, forma='redondo', tampa='rolha', pinta=None, enfeita=None, tam=1.):
    s = Pote(nome, 'pote', cores); P, n = POTES[forma]; P = np.array(P)*tam; z, r = P[-1]; s.torno(P, n, area='corpo', liso=n > 6)
    d = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); s.ESTICA = dict(corpo=(d/560)/(2*np.pi*P[:, 1].max()/980))
    if tampa == 'rolha': s.torno([(-.004, r), (.022, r), (.024, r*1.35), (.034, r*1.35), (.036, r*.9)], n, (0, 0, z), area='boca'); s.torno([(0, r*.80), (.028, r*.95), (.032, r*.6)], n, (0, 0, z+.030), area='tampa')
    if tampa == 'gema': s.torno([(-.004, r), (.018, r), (.020, r*1.35), (.030, r*1.35), (.032, r*.9)], n, (0, 0, z), area='boca'); s.torno([(0, r*.5), (r*.9, r*1.15), (r*2.2, .001)], 6, (0, 0, z+.030), area='tampa')
    if tampa == 'aberta': s.torno([(-.012*tam, r*1.02), (-.008*tam, r*1.10), (.008*tam, r*1.10), (.012*tam, r*1.0)], n, (0, 0, z), area='boca'); s.torno([(.0115*tam, r*.80), (.0130*tam, r*.78)], n, (0, 0, z), cor='noite')
    if tampa == 'chata': s.torno([(-.01*tam, r*1.01), (.012*tam, r*1.01), (.014*tam, r*.9)], n, (0, 0, z), area='tampa')
    if tampa == 'no': s.torno([(-.012, r*1.15), (0, r*1.25), (.012, r*1.1)], n, (0, 0, z), area='boca'); s.torno([(0, r*.9), (.03, r*1.5), (.055, r*1.9), (.050, r*.6)], n, (0, 0, z+.010), area='corpo')
    if tampa == 'telhado': s.torno([(0, r*2.0), (.015, r*2.0), (.07, r*.6), (.08, r*.3)], n, (0, 0, z-.01), area='tampa'); s.tubo([(-.02, 0, z+.06), (-.025, 0, z+.10), (.025, 0, z+.10), (.02, 0, z+.06)], .006, 5, cor='ouro', m=9)
    R = float(P[:, 1].max()); zm = float(P[P[:, 1].argmax(), 0]); s.E = dict(topo=(0, 0, z+.03*tam), frente=(0, -R, zm), colar=(0, -r*1.3, z), lado_d=(R, 0, zm), lado_e=(-R, 0, zm)); s.R, s.z = R, z
    s.pinta('corpo', lambda q: q.fundo('a')); s.pinta('boca', lambda q: q.fundo('ouro')); s.pinta('tampa', lambda q: q.fundo('madeira')); return fim(s, pinta, enfeita)
class Bau(Base):
    AREAS = dict(frente=(20, 20, 560, 300, 'FRENTE', 'o fecho cobre o meio de cima'), tampa=(20, 340, 560, 430, 'TAMPA', 'de baixo para cima: frente, topo, costas'), lado=(610, 20, 390, 300, 'LADO', 'vale nos dois'), costas=(610, 340, 390, 220, 'COSTAS', ''), curva=(610, 590, 390, 200, 'LADO DA TAMPA', 'meia-lua'))
def bau(nome, cores, tampa='redonda', pinta=None, enfeita=None, tam=(.62, .42, .30), fecho='gema', pes=True):
    s = Bau(nome, 'bau', cores); x, y, z = tam; p = .03 if pes else 0; s.caixa(tam, (0, 0, p), dict(frente='frente', lado='lado', costas='costas'), 'd', 'd', .016); h = dict(redonda=.5, alta=.72, chata=.22)[tampa]; n = dict(redonda=8, alta=8, chata=3)[tampa]; a = np.linspace(np.pi, 0, n+1); S = [(-np.cos(t_)*0+np.cos(t_)*y*.515, np.sin(t_)*y*h) for t_ in a] if tampa != 'chata' else [(-y*.515, 0), (-y*.42, y*h), (y*.42, y*h), (y*.515, 0)]
    S = np.array(S); z1 = p+z+.006; A = np.array([[(-x*.515, v, z1+w), (x*.515, v, z1+w)] for v, w in S]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=0), axis=1))]; A = A[::-1]; s.grade(A, 'tampa', v=(d/d[-1]), volta=False); s.P[-1]['T'] = vira(s.P[-1], (0, 0, z1)); s.P[-1]
    for k in (-1, 1): V = [(k*x*.515, v, z1+w) for v, w in S]; m = (k*x*.515, 0, z1); V = np.array([m]+V); F = [(0, i, i+1) if k < 0 else (0, i+1, i) for i in range(1, len(V)-1)]; q = s._(V, F, [[(.5+V[j][1]/y/1.03, 1-(V[j][2]-z1)/(y*h)) for j in f] for f in F], 'curva'); q['T'], q['U'] = (q['T'], q['U']) if np.cross(V[F[0][1]]-V[0], V[F[0][2]]-V[0])[0]*k > 0 else (q['T'][:, ::-1], q['U'][:, ::-1])
    for k in (-1, 1): Q = [(k*x*.36, v*1.03, z1+w*1.03) for v, w in S]; s.tubo(Q, .020, 4, cor='d', chato=.5); s.caixa((.045, y+.02, z), (k*x*.36, 0, p), cor='d', ch=.008)
    s.caixa((x*1.06, y*1.07, .030), (0, 0, z1-.016), cor='d', ch=.008)
    if pes: [s.caixa((.07, .07, .05), (a_*x*.44, b*y*.42, 0), cor='d', ch=.012) for a_ in (-1, 1) for b in (-1, 1)]
    f = (0, -y*.54, z1-.03); fecho and s.caixa((.10, .03, .12), (0, -y*.53, z1-.085), cor='d', ch=.01); fecho == 'gema' and s.gema((0, -y*.53-.018, z1-.025), .026, 'c', (0, -1, 0), .8); fecho == 'chave' and (s.torno([(0, .014), (.006, .012)], 8, (0, -y*.53-.014, z1-.018), (0, -1, 0), cor='noite'), s.caixa((.010, .006, .03), (0, -y*.53-.018, z1-.050), cor='noite', ch=.001))
    s.E = dict(topo=(0, 0, z1+y*h), fecho=f, frente=(0, -y/2, p+z/2), canto_d=(x*.48, -y*.48, z1+.02), canto_e=(-x*.48, -y*.48, z1+.02)); [s.pinta(k, lambda q: q.fundo('a')) for k in s.AREAS]; return fim(s, pinta, enfeita)
def vira(p, c):                                           # faces para fora do ponto c
    V, T = p['V'], p['T']; n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); k = np.einsum('ij,ij->i', n, V[T].mean(1)-np.asarray(c)) < 0; p['U'] = np.where(k[:, None, None], p['U'][:, ::-1], p['U']); return np.where(k[:, None], T[:, ::-1], T)
class Caixa(Base):
    AREAS = dict(frente=(20, 20, 480, 420, 'FRENTE', ''), lado=(520, 20, 480, 420, 'LADO', 'vale nos dois'), topo=(20, 460, 480, 420, 'TOPO', 'embaixo: lado da frente'), costas=(520, 460, 480, 420, 'COSTAS', ''))
def caixa(nome, cores, tam=(.5, .5, .5), canto='b', pinta=None, enfeita=None, quina=.02, afina=1.):
    s = Caixa(nome, 'caixa', cores); s.caixa(tam, areas={k: k for k in s.AREAS}, cor=canto, canto=canto, ch=quina, afina=afina); x, y, z = tam; pr = lambda a, b: (b/420)/(a/480); s.ESTICA = dict(frente=pr(x, z), costas=pr(x, z), lado=pr(y, z), topo=pr(x, y)); s.E = dict(topo=(0, 0, z), frente=(0, -y/2, z/2), lado_d=(x/2, 0, z/2), lado_e=(-x/2, 0, z/2)); s.tam = tam; [s.pinta(k, lambda q: q.fundo('a')) for k in s.AREAS]; return fim(s, pinta, enfeita)
PLACAS = dict(reta=[(-.34, -.14), (.34, -.14), (.34, .14), (-.34, .14)], seta=[(-.34, -.13), (.24, -.13), (.42, 0), (.24, .13), (-.34, .13)], arco=[(-.34, -.15), (.34, -.15), (.34, .08), (.2, .17), (0, .20), (-.2, .17), (-.34, .08)], lasca=[(-.35, -.12), (-.1, -.15), (.33, -.13), (.36, .02), (.32, .14), (.05, .12), (-.33, .15), (-.30, .02)], brasao=[(-.24, .22), (0, .27), (.24, .22), (.24, -.05), (0, -.26), (-.24, -.05)])
class Placa(Base):
    AREAS = dict(tabua=(20, 20, 980, 560, 'TÁBUA', 'vista de frente|o texto ou símbolo vai no meio|o que passa do contorno some'), poste=(20, 610, 300, 280, 'POSTE', 'dá a volta'))
def placa(nome, cores, forma='reta', pinta=None, enfeita=None, alto=1.25, postes=1, tam=1.):
    s = Placa(nome, 'placa', cores); C = np.array(PLACAS[forma], float)*tam; z = alto-C[:, 1].max()*.9; X = [0] if postes == 1 else [-.24*tam, .24*tam]
    for x in X: s.torno([(0, .050), (.06, .040), (alto+.06, .034), (alto+.09, .012)], 6, (x, .035, 0), area='poste')
    s.placa(C, .022, .012, .012, (), 'tabua', onde=(0, -.015, z), quad=(0, 0, .44*tam), passo=.12); s.E = dict(topo=(0, .035, alto+.09), pe=(0, 0, 0), canto_d=(C[:, 0].max(), -.03, z), canto_e=(C[:, 0].min(), -.03, z), tabua=(0, -.04, z)); s.pinta('tabua', lambda q: (q.fundo('madeira'), [q.traco([(-.1, y), (1.1, y+.01)], '#8a5a31', 4) for y in (.38, .62)])); s.pinta('poste', lambda q: q.fundo('#8f5f38')); return fim(s, pinta, enfeita)
class Medalha(Base):
    AREAS = dict(face=(20, 20, 560, 560, 'FACE', 'o símbolo vai no meio'), verso=(610, 20, 390, 390, 'VERSO', ''), aro=(20, 610, 980, 120, 'ARO', 'dá a volta'))
def medalha(nome, cores, n=18, r=.16, pinta=None, enfeita=None, esp=.02, aro=.018):
    s = Medalha(nome, 'medalha', cores); C = regular(n, r); z = r+aro
    for a, sg in (('face', -1), ('verso', 1)):
        V = np.vstack([[(0, sg*esp*.9, z)], np.stack([C[:, 0], np.full(n, sg*esp*.6), z+C[:, 1]], 1)]); F = [(0, i+1, (i+1) % n+1) if sg < 0 else (0, (i+1) % n+1, i+1) for i in range(n)]; u = np.stack([.5-sg*V[:, 0]/r/2*-1 if sg > 0 else .5+V[:, 0]/r/2, .5-(V[:, 2]-z)/r/2], 1); q = s._(V, F, [u[list(f)] for f in F], a); q['T'] = vira(q, (0, 0, z))
    s.tubo([(x, 0, z+y) for x, y in C], aro, 6, 'aro', volta=True, chato=1.2); s.E = dict(topo=(0, 0, 2*z), centro=(0, -esp, z), pe=(0, 0, 0)); s.pinta('face', lambda q: q.fundo('a')); s.pinta('verso', lambda q: q.fundo('a')); s.pinta('aro', lambda q: q.fundo('ouro')); return fim(s, pinta, enfeita)
CABECAS = dict(machado=[(-.03, .06), (-.05, -.05), (.05, -.05), (.14, -.13), (.20, -.10), (.22, .01), (.19, .11), (.13, .14), (.05, .05)], picareta=[(-.30, -.09), (-.17, .04), (0, .075), (.17, .04), (.30, -.09), (.15, -.02), (.04, -.005), (.04, -.04), (-.04, -.04), (-.04, -.005), (-.15, -.02)], pa=[(-.085, 0), (.085, 0), (.09, -.13), (.05, -.20), (0, -.23), (-.05, -.20), (-.09, -.13)], enxada=[(-.03, .03), (.03, .04), (.19, .02), (.21, -.10), (.13, -.09), (.03, -.04), (-.03, -.03)], foice=[(-.03, .05), (.12, .11), (.27, .06), (.36, -.06), (.25, .00), (.12, .02), (.03, -.03), (-.03, -.04)], ancinho=[(-.14, -.11), (-.14, .03), (.14, .03), (.14, -.11), (.11, -.11), (.095, -.02), (.055, -.02), (.045, -.11), (.015, -.11), (.0, -.02), (-.015, -.11), (-.045, -.11), (-.055, -.02), (-.095, -.02), (-.11, -.11)])
class Ferramenta(Base):
    ESTICA = dict(cabo=1.8)
    AREAS = dict(cabeca=(20, 20, 700, 560, 'CABEÇA', 'vista de lado|vale nos dois lados'), cabo=(750, 20, 250, 860, 'CABO', 'em cima: cabeça|dá a volta'), luva=(20, 610, 340, 130, 'ENCAIXE', 'dá a volta'), bloco=(390, 610, 330, 270, 'BLOCO DO MARTELO', 'os quatro lados'))
def ferramenta(nome, cores, cabeca='machado', pinta=None, enfeita=None, cabo=.72, grosso=.018):
    s = Ferramenta(nome, 'ferramenta', cores); z1 = cabo; baixo = cabeca in ('pa', 'ancinho'); k = -1 if baixo else 1
    s.torno([(z1-cabo, grosso*1.25), (z1-cabo+.05, grosso), (z1, grosso*1.05)], 8, area='cabo')
    if cabeca == 'martelo': s.caixa((.22, .11, .11), (0, 0, z1-.055), dict(frente='bloco', costas='bloco', topo='bloco', base='bloco'), 'd', 'd', .016)
    else: s.placa(np.array(CABECAS[cabeca])*[1, k], .013, .016, .003, [(0, 0, .024)] if cabeca in ('machado', 'picareta') else (), 'cabeca', onde=(0, 0, z1), quad=(.02 if cabeca != 'foice' else .15, 0, .30), passo=.06)
    s.torno([(-.045, grosso*1.3), (-.035, grosso*1.7), (.030, grosso*1.7), (.045, grosso*1.2)], 8, (0, 0, z1), area='luva'); s.E = dict(cabeca=(0, -.03, z1), pe=(0, 0, z1-cabo), topo=(0, 0, z1+.05)); s.extra = dict(encaixe='ferramenta'); s.pinta('cabeca', lambda q: q.fundo('a')); s.pinta('cabo', lambda q: q.fundo('madeira')); s.pinta('luva', lambda q: q.fundo('ouro')); s.pinta('bloco', lambda q: q.fundo('a')); return fim(s, pinta, enfeita)
class Movel(Base):
    AREAS = dict(tampo=(20, 20, 480, 420, 'TAMPO', 'visto de cima|embaixo: lado da frente'), frente=(520, 20, 480, 420, 'FRENTE', 'porta, gaveta ou encosto'), pano=(20, 460, 480, 420, 'PANO', 'colcha, almofada ou toalha'), lado=(520, 460, 480, 420, 'LADO', 'vale nos dois'))
def movel(nome, cores, tipo='mesa', pinta=None, enfeita=None, tam=None, perna='madeira'):
    s = Movel(nome, 'movel', cores); T = dict(mesa=(1.1, .7, .72), banco=(.42, .36, .44), cadeira=(.46, .46, .46), cama=(.95, 1.9, .34), armario=(.9, .46, 1.5), estante=(.9, .34, 1.4), balcao=(1.2, .5, .85)); x, y, z = tam or T[tipo]; pernas = lambda h, r, rx=.43, ry=.40: [s.torno([(0, r*.75), (h*.2, r), (h, r*1.15)], 6, (a*x*rx, b*y*ry, 0), cor=perna) for a in (-1, 1) for b in (-1, 1)]
    if tipo in ('mesa', 'banco', 'cadeira'):
        e = .06 if tipo == 'mesa' else .05; pernas(z-e, .034 if tipo == 'mesa' else .025); s.caixa((x, y, e), (0, 0, z-e), dict(topo='tampo'), perna, perna, .014); tipo == 'mesa' and s.caixa((x*.86, y*.80, .07), (0, 0, z-e-.07), cor=perna, ch=.006)
        if tipo == 'cadeira': [s.torno([(0, .022), (.50, .022), (.53, .030), (.56, .010)], 6, (a*x*.42, y*.43, z-.02), cor=perna) for a in (-1, 1)]; s.caixa((x*.78, .035, .30), (0, y*.43, z+.16), dict(frente='frente', costas='frente'), perna, perna, .010)
    if tipo == 'cama':
        pernas(z*.6, .05, .46, .46); s.caixa((x, y, .14), (0, 0, z-.16), dict(lado='lado'), perna, perna, .012); s.caixa((x*.94, y*.95, .14), (0, 0, z-.03), cor='creme', ch=.05); s.caixa((x*1.0, y*.64, .15), (0, -y*.17, z-.025), dict(topo='pano'), 'b', 'b', .05); s.caixa((x*.62, .30, .11), (0, y*.36, z+.10), cor='creme', ch=.045)
        s.caixa((x*1.06, .07, .74), (0, y*.5, .0), dict(frente='frente', costas='frente'), perna, perna, .02); s.caixa((x*1.06, .07, .46), (0, -y*.5, 0), dict(frente='frente', costas='frente'), perna, perna, .02)
    if tipo in ('armario', 'balcao'): s.caixa((x*1.04, y*1.04, .07), (0, 0, 0), cor=perna, ch=.01); s.caixa((x, y, z-.12), (0, 0, .07), dict(frente='frente', lado='lado'), 'a', perna, .018); s.caixa((x*1.07, y*1.09, .06), (0, 0, z-.05), dict(topo='tampo'), perna, perna, .014); [s.bola((k*x*.06, -y*.53, z*.52), .022, 'ouro') for k in (-1, 1)]
    if tipo == 'estante':
        for k in (-1, 1): s.caixa((.05, y, z), (k*(x/2-.025), 0, 0), dict(lado='lado'), perna, perna, .008)
        s.caixa((x*.96, .03, z*.98), (0, y/2-.015, 0), dict(frente='frente'), perna, perna, .004); [s.caixa((x*.98, y*.96, .04), (0, 0, q), dict(topo='tampo'), perna, perna, .006) for q in np.linspace(.06, z-.04, 4)]
    s.E = dict(topo=(0, 0, z), frente=(0, -y/2, z/2)); s.tam = (x, y, z); [s.pinta(k, lambda q, c=c: q.fundo(c)) for k, c in dict(tampo='madeira', frente='a', pano='b', lado='a').items()]; return fim(s, pinta, enfeita)
