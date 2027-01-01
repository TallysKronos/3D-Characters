"""Bases de cavernas e ruinas: gruta (rocha natural), ruina (pedra construida) e mecanismo (pecas de jogo). Tudo em quadras de 2 m, com parede de 2,6 m e piso de 12 cm, iguais aos do cenario.
 gruta('nome', '#a #b #c #d', 'parede', pinta=f, enfeita=f)    mesma ideia das armas; a = principal, b = segunda, c = detalhe, d = topo, musgo ou metal
Onde por: a parede e o abismo ficam na beira da quadra, com a frente (-y) para o lado vazio. canto = a sala faz a curva por dentro; quina = a rocha avanca. Os dois cobrem duas beiras, com a ponta na origem.
O teto tem z = 0 no alto da parede. A escada sobe meio andar (1,3 m). Porta e grade cabem no arco da ruina e na boca da gruta. cena([...]) junta pecas numa foto so."""
from natureza import *
ALTO, PISO, VAO = 2.6, .12, np.array([(-.65, 0), (-.65, 1.70), (-.40, 2.10), (.40, 2.10), (.65, 1.70), (.65, 0)])
class Bloco(Mato):
    gira, alto = 28, 20
    def pele(s, A, para, area=None, cor=None, u=None, v=None, liso=False):
        """superficie por fileiras, com a face virada para o lado 'para' (um vetor, ou um por ponto)"""
        A = np.asarray(A, float); s.grade(A, area, cor, u=u, v=v, volta=False, liso=liso); p = s.P[-1]; T = p['T']; V = p['V']; n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); d = np.broadcast_to(np.asarray(para, float), A.shape).reshape(-1, 3)[T].mean(1)
        if (n*d).sum() < 0: p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        return p
    def poli(s, P, para, area=None, cor=None, U=None):
        """face lisa de contorno convexo"""
        p = s._(P, [tuple(range(len(P)))], None if U is None else [U], area, cor); T, V = p['T'], p['V']; n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]).sum(0)
        if n@np.asarray(para, float) < 0: p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        return p
# ---- gruta: rocha que se emenda. Nas pontas o perfil e sempre o mesmo; no meio, k muda o amassado
class Gruta(Bloco):
    AREAS = dict(parede=(20, 20, 980, 430, 'ROCHA DA PAREDE', 'em cima: alto|2 m ocupam a metade do meio; canto e quina usam tudo'), chao=(20, 470, 320, 420, 'CHÃO', 'visto de cima|embaixo: lado da frente'), teto=(350, 470, 320, 420, 'TETO', 'visto de baixo'), topo=(680, 470, 320, 420, 'TOPO E BEIRADA', 'musgo, neve ou areia')); LUZ, CORTE = un(np.array([-.62, -.26, .74])), .17      # luz mais de lado: mostra as facetas da parede
PERFIL = np.array([(0, .52), (.46, .46), (.56, .26), (1.20, .30), (1.32, .10), (2.02, .14), (2.6, .32)])            # altura e quanto a rocha avanca para a sala
FUNDO = np.array([(-2.6, .16), (-1.9, .22), (-1.7, .12), (-1.0, .15), (-.85, .26), (-.22, .24), (PISO+.03, .30)])
def caminho(forma):
    """linha da parede no chao e o lado da sala em cada ponto"""
    if forma == 'reta': x = np.linspace(-1, 1, 8); return np.stack([x, 0*x], 1), np.tile([0, -1.], (8, 1))
    r = 1.0 if forma == 'canto' else .55; a = np.linspace(0, np.pi/2, 4); t = np.linspace(0, 2-r, 4)[:-1]
    if forma == 'canto': C = [(2-q, 0) for q in t]+[(r-np.sin(b)*r, -r+np.cos(b)*r) for b in a]+[(0, -2+q) for q in t[::-1]]; N = [(0, -1)]*3+[(np.sin(b), -np.cos(b)) for b in a]+[(1, 0)]*3
    else: C = [(-2+q, 0) for q in t]+[(-r+np.sin(b)*r, r-np.cos(b)*r) for b in a]+[(0, 2-q) for q in t[::-1]]; N = [(0, -1)]*3+[(np.sin(b), -np.cos(b)) for b in a]+[(1, 0)]*3
    return np.array(C, float), np.array(N, float)
def gruta(nome, cores, forma='parede', pinta=None, enfeita=None, k=1, musgo=False):
    s = Gruta(nome, 'gruta', cores); R = np.random.default_rng(k); t = ALTO; s.E = {}; s.ESTICA = dict(parede=(2.6/430)/(4/980), chao=320/420, teto=320/420, topo=1.)
    def rocha_(PF, modo):
        C, N = caminho(modo); n = len(C); w = np.sin(np.linspace(0, np.pi, n)); gomo = np.repeat(R.uniform(-.10, .26, (len(PF), n))[:, ::2], 2, 1)[:, :n]; gomo[1::2] = gomo[0::2][:gomo[1::2].shape[0]]; J = (gomo*(1 if modo == 'reta' else .7)+R.uniform(-.04, .04, (len(PF), n)))*np.minimum(1, w*1.6); Z = R.uniform(-.10, .10, (len(PF), n)); J[:, [0, -1]] = Z[:, [0, -1]] = 0; Z[[0, -1]] = 0; J[-1] *= .5; c3 = lambda C, z: np.c_[C, np.broadcast_to(z, len(C))]
        A = np.array([c3(C+N*(d+j)[:, None], z+q) for (z, d), j, q in zip(PF, J, Z)])[::-1]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L /= L[-1]; u = .25+L*.5 if modo == 'reta' else L; zs = PF[::-1, 0]; s.pele(A, c3(N, .15), 'parede', u=u, v=(zs[0]-zs)/(zs[0]-zs[-1]))
        musgo and s.cobre('topo', .5, 1.); topo = A[0]; fundo = c3(C-N*.30, topo[0, 2]); s.pele([topo, fundo], (0, 0, 1), 'topo', u=L); base = c3(C-N*.30, PF[0, 0]); s.pele([fundo, base], c3(-N, 0), None, 'b')
        for e, d in ((0, 1), (-1, -1)):                   # tampas das pontas, para a peca solta nao ficar oca
            B = A[:, e]; g = (C[1]-C[0])*-1 if e == 0 else C[-1]-C[-2]; s.pele([B, np.c_[np.repeat([base[e][:2]], len(B), 0), B[:, 2]]], (*g, 0), None, 'b')
        m = n//2; s.E.update(frente=tuple(A[3, m]), topo=tuple(topo[m]))
    liga = {'parede': 'reta', 'canto': 'canto', 'quina': 'quina', 'abismo': 'reta', 'abismo-canto': 'canto', 'abismo-quina': 'quina'}
    def chapa(h0, amp, area, sinal, tam=(2, 2), m=7):
        """quadra amassada no meio e reta na beira"""
        x = np.linspace(-tam[0]/2, tam[0]/2, m); y = np.linspace(tam[1]/2, -tam[1]/2, m); H = R.uniform(0, 1, (m, m))*amp; H[[0, -1]] = 0; H[:, [0, -1]] = 0; X = x[None]+np.pad(R.uniform(-.08, .08, (m-2, m-2)), 1); Y = y[:, None]+np.pad(R.uniform(-.08, .08, (m-2, m-2)), 1); return s.pele(np.stack([X, Y, h0+H*sinal], 2), (0, 0, sinal), area), np.stack([X, Y, h0+H*sinal], 2)
    if forma in liga: rocha_(PERFIL if '-' not in forma and forma != 'abismo' else FUNDO, liga[forma])
    if forma in ('abismo', 'abismo-canto', 'abismo-quina'): s.solto = True; t = PISO
    if forma == 'boca':
        V = VAO*[1, 1]; q = np.linspace(0, 1, 15); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(V, axis=0), axis=1))]; I = np.stack([np.interp(q*d[-1], d, V[:, i]) for i in (0, 1)], 1); I[[3, 4, 10, 11]] = [(-.65, 1.25), (-.65, 1.70), (.65, 1.70), (.65, 1.25)]; I[5:10] = [(-.40, 2.10), (-.2, 2.10), (0, 2.10), (.2, 2.10), (.40, 2.10)]; I[0:3] = [(-.65, 0), (-.65, .42), (-.65, .85)]; I[12:15] = I[0:3][::-1]*[-1, 1]; O = np.array([(-1, 0), (-1, .56), (-1, 1.18), (-1, 1.7), (-1, 2.2), (-1, 2.6), (-.5, 2.6), (0, 2.6), (.5, 2.6), (1, 2.6), (1, 2.2), (1, 1.7), (1, 1.18), (1, .56), (1, 0)]); g = np.interp(O[:, 1], *PERFIL.T)
        anel = [np.c_[O, -g]]+[np.c_[O*(1-w)+I*w+(R.uniform(-.05, .05, (15, 2)) if 0 < w < 1 else 0)*(np.arange(15)[:, None] % 14 > 0), -(g*(1-w)+.52*w+R.uniform(-.08, .08, 15)*(0 < w < 1))] for w in (.45, .8)]+[np.c_[I, np.full(15, -.34)]]; A = np.array(anel)[:, :, [0, 2, 1]]; A[:, [0, -1], 2] = 0
        uv = lambda P: np.stack([.5+P[..., 0]*.25, 1-P[..., 2]/ALTO], -1); p = s.pele(A, (0, -1, 0), 'parede'); W = A.reshape(-1, 3); p['U'] = uv(p['V'][p['T']]); s.pele([A[-1], np.c_[I[:, 0], np.full(15, .30), I[:, 1]]], np.c_[-I[:, 0], 0*I[:, 0], 1-I[:, 1]], None, 'b'); B = np.array([O, I]); s.pele(np.stack([B[..., 0], np.full(B.shape[:2], .30), B[..., 1]], 2), (0, 1, 0), None, 'b')
        for i, j, pa in ((0, 6, (-1, 0, 0)), (9, 15, (1, 0, 0)), (5, 10, (0, 0, 1))): P = A[0, i:j]; s.pele([P, P*[1, 0, 1]+[0, .30, 0]], pa, 'topo' if pa[2] else None, None if pa[2] else 'b')
        s.E = dict(frente=(0, -.5, 2.3), topo=(0, 0, ALTO), vao=(0, 0, 0))
    if forma == 'chao': chapa(PISO, .07, 'chao', 1); t = PISO; [s.pele([[(a*1, b*1, PISO), (c*1, d*1, PISO)], [(a, b, 0), (c, d, 0)]], ((a+c)/2, (b+d)/2, 0), None, 'b') for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))]; s.E = dict(topo=(0, 0, t))
    if forma == 'rampa':
        m = 8; x = np.linspace(-1, 1, 7); y = np.linspace(-1, 1, m); H = np.repeat(R.uniform(-.13, .13, (m, 7))[:, ::2], 2, 1)[:, :7]; H[[0, -1]] = 0; H[:, [0, -1]] = 0; z = PISO+1.3*(y+1)/2; A = np.stack([np.broadcast_to(x, (m, 7)), np.broadcast_to(y[:, None], (m, 7)), z[:, None]+H], 2)[::-1]; s.pele(A, (0, -.5, 1), 'chao'); [s.pele([A[:, e], A[:, e]*[1, 1, 0]], (d, 0, 0), None, 'b') for e, d in ((0, -1), (-1, 1))]; s.pele([A[0], A[0]*[1, 1, 0]], (0, 1, 0), None, 'b'); s.pele([A[-1], A[-1]*[1, 1, 0]], (0, -1, 0), None, 'b'); [s.massa(r, (x, q, PISO+1.3*(q+1)/2+r*.25), (1.1, 1, .8), 'parede', 7, 5, k+i, .12) for i, (x, q, r) in enumerate(((-.84, -.62, .17), (.86, -.15, .20), (-.86, .30, .22), (.80, .70, .15), (-.62, -.80, .10)))]; t = 1.42; s.E = dict(topo=(0, 1, t))
    if forma == 'teto':
        p, A = chapa(0, .30, 'teto', -1); [s.pele([[(a, b, 0), (c, d, 0)], [(a, b, .30), (c, d, .30)]], ((a+c)/2, (b+d)/2, 0), None, 'b') for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))]; s.poli([(-1, -1, .3), (1, -1, .3), (1, 1, .3), (-1, 1, .3)], (0, 0, 1), 'topo', None, [(0, 1), (1, 1), (1, 0), (0, 0)])
        for i, (x, y, h, r) in enumerate(((.05, .1, 1.0, .24), (-.45, -.25, .62, .17), (.48, -.30, .70, .18), (-.30, .48, .45, .15), (.50, .45, .36, .13))): s.corpo([(0, r), (h*.25, r*.72), (h*.6, r*.34), (h, .004)], 7, 'teto', (x, y, -.05), (0, 0, -1), False); s.ESTICA['teto'] = 320/420
        s.solto = True; s.alto = -18; t = 0; s.E = dict(ponta=(.05, .1, -1.05))
    if forma == 'coluna': s.corpo([(0, .62), (.22, .50), (.70, .31), (1.35, .23), (1.95, .30), (2.35, .46), (2.6, .60)], 9, 'parede', liso=False); f = [R.uniform(0, 6) for _ in range(3)]; s.mexe(lambda x, y, z: (x*(1+.10*np.sin(z*5+f[0]+y*9)), y*(1+.10*np.sin(z*4+f[1]+x*9)), z+.05*np.sin(x*9+f[2])*(.1 < z < 2.5))); [s.corpo([(0, r), (h*.4, r*.6), (h, .004)], 6, 'parede', (x, y, 0), (0, 0, 1), False) for x, y, h, r in ((.55, -.35, .55, .16), (-.58, -.25, .38, .14))]; s.E = dict(frente=(0, -.3, 1.3))
    if forma == 'ponte':
        y = np.linspace(-1, 1, 7); a = np.radians([-90, -45, 0, 30, 60, 90, 120, 150, 180, 225]); SC = [(-.62, 0), (-.30, .03), (.0, .0), (.30, .03), (.62, 0), (.60, -.22), (.25, -.46), (-.25, -.44), (-.60, -.20)]; A = np.array([[(x*(1+j*(.12 if 0 < i < 6 else 0)), q, PISO+z*(1+(.0 if z >= 0 else .5*(abs(q)**2)))+(j*.05 if 0 < i < 6 else 0)) for (x, z), j in zip(SC, R.uniform(-1, 1, 9))] for i, q in enumerate(y)])
        s.pele(A[::-1, :5], (0, 0, 1), 'chao'); s.pele(A[:, [4, 5, 6, 7, 8, 0]], np.array([(1, 0, 0), (1, 0, -.5), (.3, 0, -1), (-.3, 0, -1), (-1, 0, -.5), (-1, 0, 0)])[None], 'parede'); [s.poli(A[e], (0, d, 0), None, 'b') for e, d in ((0, -1), (-1, 1))]; s.solto = True; t = PISO; s.E = dict(topo=(0, 0, t))
    return s.fim(pinta, enfeita, teto='b', topo='d')
# ---- ruina: blocos de pedra lavrada, com soco e cornija
class Ruina(Bloco):
    AREAS = dict(frente=(20, 20, 480, 430, 'FRENTE', 'parede e abismo|as pontas emendam na vizinha'), costas=(520, 20, 480, 430, 'COSTAS', 'o outro lado da parede'), topo=(20, 470, 320, 420, 'PISO', 'visto de cima|embaixo: lado da frente'), lado=(350, 470, 320, 420, 'LADO E DEGRAU', ''), coluna=(680, 470, 320, 420, 'COLUNA E CANTO', 'dá a volta'))
def ruina(nome, cores, forma='parede', pinta=None, enfeita=None, k=1):
    s = Ruina(nome, 'ruina', cores); R = np.random.default_rng(k); t = ALTO; e = .15; s.ESTICA = dict(frente=(2.6/430)/(2/480), costas=(2.6/430)/(2/480), topo=320/420, lado=320/420, coluna=1.); s.E = {}
    def painel(C, y=e, lados=True):
        """parede de contorno livre C (x, z): frente, costas e a grossura"""
        for d, ar in ((-1, 'frente'), (1, 'costas')):
            p = s._([(x, d*y, z) for x, z in C], [tuple(range(len(C)))], [[(.5-d*x/2, 1-z/ALTO) for x, z in C]], ar); p['T'], p['U'] = (p['T'][:, ::-1], p['U'][:, ::-1]) if np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]]).sum(0)[1]*d < 0 else (p['T'], p['U'])
        c = np.mean(C, 0)
        for (a, b), (q, r) in zip(C, [*C[1:], C[0]]): (b == r == 0) or s.poli([(a, -y, b), (q, -y, r), (q, y, r), (a, y, b)], ((a+q)/2-c[0], 0, (b+r)/2-c[1]), None, 'b')
    soco = lambda a, b: s.caixa((b-a, .44, .30), ((a+b)/2, 0, 0), cor='b', ch=.03); corn = lambda a=-1, b=1, z=ALTO: (s.caixa((b-a, .40, .12), ((a+b)/2, 0, z-.24), cor='b', ch=.02), s.caixa((b-a, .48, .12), ((a+b)/2, 0, z-.12), cor='b', ch=.02))
    def pedra_(x, y, r, i, z=0): n = len(s.P); s.caixa((r*1.35, r, r*.8), (0, 0, 0), cor='ab'[i % 2], ch=r*.12, R=roda((0, 0, 1), i*67+20)@roda((1, .3, 0), (i % 3-1)*9)); [q.update(V=q['V']+[x, y, z]) for q in s.P[n:]]
    def salta(L):                                         # blocos que saem da parede, dos dois lados
        for i, (x, z, w) in enumerate(L): s.caixa((w, .36+.03*(i % 2), .26), (x, 0, z), cor='b' if i % 3 == 0 else 'a', ch=.03)
    if forma == 'parede': painel([(-1, 0), (1, 0), (1, ALTO), (-1, ALTO)]); soco(-1, 1); corn(); salta(((-.62, .46, .44), (-.18, .74, .36), (.66, 1.02, .40), (.30, 1.30, .46), (-.70, 1.86, .36), (-.34, 1.58, .30)))
    if forma == 'nicho':
        N = np.array([(-.42, .60), (-.42, 1.55), (-.24, 1.88), (.24, 1.88), (.42, 1.55), (.42, .60)]); [painel(C) for C in ([(-1, 0), (1, 0), (1, .6), (-1, .6)], [(-1, .6), (-.42, .6), (-.42, 1.55), (-.24, 1.88), (-.24, ALTO), (-1, ALTO)], [(1, .6), (1, ALTO), (.24, ALTO), (.24, 1.88), (.42, 1.55), (.42, .6)], [(-.24, 1.88), (.24, 1.88), (.24, ALTO), (-.24, ALTO)])]
        s.poli([(x, .10, z) for x, z in N], (0, -1, 0), None, 'd'); s.caixa((1.04, .46, .10), (0, -.03, .52), cor='b', ch=.02); soco(-1, 1); corn(); s.E['nicho'] = (0, -.05, .62)
    if forma == 'arco':
        V = VAO; [painel(C) for C in ([(-1, 0), (-.65, 0), (-.65, 1.7), (-1, 1.7)], [(.65, 0), (1, 0), (1, 1.7), (.65, 1.7)], [(-1, 1.7), (-.65, 1.7), (-.40, 2.10), (-.40, ALTO), (-1, ALTO)], [(.65, 1.7), (1, 1.7), (1, ALTO), (.40, ALTO), (.40, 2.10)], [(-.40, 2.10), (.40, 2.10), (.40, ALTO), (-.40, ALTO)])]; soco(-1, -.65); soco(.65, 1); corn()
        for a, b in zip(V, V[1:]):                        # moldura de blocos em volta do vao
            d = b-a; L = np.linalg.norm(d); n = np.array([-d[1], d[0]])/L; m = max(1, round(L/.42))
            for i in range(m): c = a+d*(i+.5)/m+n*.07; (i == 0 and a[1] == 0 or i == m-1 and b[1] == 0) or s.caixa((L/m-.015, .42, .17), (*np.array([c[0], 0]), c[1]), cor='b', ch=.02, R=roda((0, 1, 0), -np.degrees(np.arctan2(d[1], d[0])))@np.diag([1., 1, 1])); q = s.P[-8:]
        s.E['vao'] = (0, 0, 0); s.E['chave'] = (0, -.24, 2.26)
    if forma == 'caida':
        T = [(-1, ALTO-.24), (-.78, ALTO-.24), (-.78, 2.05), (-.45, 2.05), (-.45, 1.62), (-.10, 1.62), (-.10, 1.20), (.28, 1.20), (.28, 1.36), (.60, 1.36), (.60, .86), (1, .86)]
        for (a, b), (c, d) in zip(T[::2], T[1::2]): painel([(a, 0), (c, 0), (c, b), (a, b)])
        salta(((-.60, .46, .44), (.50, .46, .40), (-.20, .74, .34), (-.70, 1.30, .38))); soco(-1, 1); [pedra_(x, y, r, i) for i, (x, y, r) in enumerate(((.55, -.50, .30), (.15, -.62, .20), (.85, -.72, .17), (.35, .52, .26), (-.20, -.45, .14)))]
    if forma == 'canto': s.caixa((.56, .56, .36), cor='b', ch=.03); s.caixa((.46, .46, 2.0), (0, 0, .34), dict(frente='coluna', costas='coluna', lado='coluna'), 'a', 'a', .03); s.caixa((.52, .52, .14), (0, 0, ALTO-.28), cor='b', ch=.02); s.caixa((.60, .60, .14), (0, 0, ALTO-.14), cor='b', ch=.03); s.ESTICA['coluna'] = (2/420)/(.46/320)
    if forma in ('coluna', 'coluna-caida'):
        ok = forma == 'coluna'; z1 = 2.18 if ok else 1.15; s.caixa((.76, .76, .16), cor='b', ch=.03); s.corpo([(.16, .33), (.24, .35), (.32, .29)], 12, None, cor='b'); r = lambda z: .27-.05*(z-.3)/1.9; s.corpo([(.30, .27), (1.0, r(1.)), (z1, r(z1))], 12, 'coluna', liso=False); s.ESTICA['coluna'] = (1.9/420)/(1.6/320)
        if ok: s.corpo([(2.16, .24), (2.30, .35), (2.38, .36)], 12, None, cor='b'); s.caixa((.80, .80, .22), (0, 0, 2.38), cor='b', ch=.04)
        else: s.mexe(lambda x, y, z: (x, y, z+(x*.9+y*.4 if z > 1.1 else 0))); d = un(np.array([1, -.25, 0])); [(s.corpo([(0, .235), (.55, .225)], 12, 'coluna', (a, b, .235), d, False)) for a, b in ((.48, -.42),)]; pedra_(-.45, -.48, .20, 1); pedra_(.15, -.62, .15, 2); t = 1.4
    if forma == 'chao': s.caixa((2, 2, PISO), areas=dict(topo='topo', frente='lado', lado='lado', costas='lado'), cor='b', canto='b', ch=.012); t = PISO
    if forma == 'chao-quebrado':                          # lajes soltas, com buracos no meio; a beira continua inteira
        t = PISO; s.caixa((2, 2, .05), cor='d', ch=.01); n = 4; w = 2/n
        for i in range(n):
            for j in range(n):
                if (i, j) in ((1, 2), (2, 2), (2, 1)): continue
                b = 0 if i in (0, n-1) or j in (0, n-1) else 7; m = len(s.P); s.caixa((w-.02, w-.02, PISO-.02), (-1+w*(i+.5), -1+w*(j+.5), .02), dict(topo='topo'), 'b', 'b', .02, roda((1, .4, 0), b)); U = s.P[m:]; [q.update(U=np.stack([(i+q['U'][:, :, 0])/n, (n-1-j+q['U'][:, :, 1])/n], 2)) for q in U if q['area']]
        pedra_(.18, .22, .20, 1, .05); pedra_(.42, -.20, .13, 2, .05); pedra_(-.1, .35, .11, 4, .05)
    if forma == 'teto':
        s.solto = True; s.alto = -24; t = 0; s.caixa((2, 2, .10), (0, 0, .14), dict(base='topo', topo='topo'), 'b', 'b', .01); [s.caixa((2, .22, .16), (0, y, 0), cor='a', ch=.02) for y in (-.89, .89)]; [s.caixa((.22, 1.56, .16), (x, 0, 0), cor='a', ch=.02) for x in (-.89, .89)]; [s.caixa((1.56, .12, .09), (0, 0, .06), cor='b', ch=.015), s.caixa((.12, 1.56, .09), (0, 0, .055), cor='b', ch=.015)]; s.E['meio'] = (0, 0, .05)
    if forma == 'escada':
        n = 6; t = PISO+1.3; [s.caixa((1.64, 2/n, PISO+1.3*(i+1)/n), (0, -1+2/n*(i+.5), 0), dict(topo='topo', frente='lado'), 'b', 'b', .012) for i in range(n)]
        for x in (-.91, .91): s.P and [s.caixa((.18, 2/3, PISO+1.3*(i+1)/3+.10), (x, -1+2/3*(i+.5), 0), dict(lado='lado'), 'a', 'a', .02) for i in range(3)]
    if forma == 'bloco': t = PISO+1.3; s.caixa((2, 2, t), areas=dict(topo='topo', frente='frente', lado='lado', costas='costas'), cor='a', canto='b', ch=.012); s.caixa((2.06, 2.06, .14), (0, 0, t-.15), cor='b', ch=.02); s.caixa((2.06, 2.06, .20), cor='b', ch=.03)
    if forma in ('ponte', 'ponte-quebrada'):
        s.solto = True; t = PISO; ok = forma == 'ponte'; Y = [(-1, 1)] if ok else [(-1, -.38), (.52, 1)]
        for a, b in Y:
            c, L = (a+b)/2, b-a; s.caixa((1.5, L, .26), (0, c, PISO-.26), dict(topo='topo', lado='lado'), 'b', 'b', .012); [s.caixa((.16, L, .34), (x, c, PISO), dict(lado='lado'), 'a', 'a', .02) for x in (-.67, .67)]
            [s.caixa((1.1, L/2 if ok else L*.6, .22), (0, c+(d*L/4*1.01 if ok else 0), PISO-.46), cor='b', ch=.03) for d in ((-1, 1) if ok else (0,))]
        if ok: [s.caixa((.26, .26, .50), (x, y, PISO), cor='b', ch=.03) for x in (-.67, .67) for y in (0,)]
        else: [s.caixa((w, .20, .24), (x, y, PISO-.25), cor='ab'[i % 2], ch=.02, R=roda((0, 0, 1), g)) for i, (x, y, w, g) in enumerate(((-.42, -.30, .5, 6), (.25, -.33, .34, -8), (.45, .45, .5, 5), (-.30, .46, .3, -6)))]
    if forma == 'ponte-corda':
        s.solto = True; t = PISO; z = lambda q: PISO-.05-.16*(1-q*q); n = 9
        for i, q in enumerate(np.linspace(-.9, .9, n)): s.caixa((1.15+.05*(i % 2), .185, .05), (.02*(i % 3-1), q, z(q)), dict(topo='lado'), 'a', 'a', .012, roda((1, 0, 0), np.degrees(np.arctan(.32*q))))
        for x in (-.52, .52): [s.cano([(x*(1+.12*(h > 0)), q, z(q)+h-(.10*(1-q*q) if h else .03)) for q in np.linspace(-1, 1, 7)], .032, 5, None, 10, cor='d') for h in (0, .85)]; [s.viga((x, q, z(q)), (x*1.12, q, z(q)+.85-.10*(1-q*q)), .016, None, 'd', 4) for q in np.linspace(-.9, .9, 5)]
    if forma == 'abismo':
        s.solto = True; t = PISO+.02; p = s.poli([(-1, -.02, -2.6), (1, -.02, -2.6), (1, -.02, 0), (-1, -.02, 0)], (0, -1, 0), 'frente', None, [(0, 1), (1, 1), (1, 0), (0, 0)]); s.poli([(-1, .30, -2.6), (1, .30, -2.6), (1, .30, 0), (-1, .30, 0)], (0, 1, 0), None, 'b'); [s.poli([(x, -.02, -2.6), (x, .30, -2.6), (x, .30, 0), (x, -.02, 0)], (x, 0, 0), None, 'b') for x in (-1, 1)]
        [s.caixa((.495, .42+.05*(i % 2), .20), (-.75+.5*i, .06, PISO+.02-.20), cor='ab'[i % 2], ch=.025) for i in range(4)]; s.caixa((2, .16, .18), (0, -.04, -1.35), cor='b', ch=.02)
    s.E.setdefault('frente', (0, -e-.01, 1.5)); s.E.setdefault('topo', (0, 0, t)); return s.fim(pinta, enfeita, lado='b' if forma != 'ponte-corda' else 'a')
# ---- mecanismo: o que o jogador usa, abre, aciona ou evita
class Mecanismo(Bloco):
    AREAS = dict(frente=(20, 20, 480, 430, 'FRENTE', 'porta, altar e caixa'), disco=(520, 20, 430, 430, 'DISCO', 'selo e placa de pressão, vistos de cima|tambem o disco da porta'), corpo=(20, 470, 640, 420, 'CORPO', 'totem, pedestal e braseiro|dá a volta, a frente fica no meio'), cristal=(680, 470, 320, 420, 'CRISTAL OU CHAMA', 'dá a volta'))
def mecanismo(nome, cores, forma='porta', pinta=None, enfeita=None):
    s = Mecanismo(nome, 'mecanismo', cores); t = 1.; s.E = {}; s.ESTICA = dict(frente=1., corpo=1., disco=1., cristal=1.); X = s.corpo
    if forma == 'porta':
        t = 2.1; C = VAO*[.985, .99]; c = C.mean(0)
        for d in (-1, 1): P = [(x, d*.08, z) for x, z in C]; s.poli(P, (0, d, 0), 'frente', None, [(.5-d*x/1.3, 1-z/2.1) for x, z in C])
        [s.poli([(a[0], -.08, a[1]), (b[0], -.08, b[1]), (b[0], .08, b[1]), (a[0], .08, a[1])], (a[0]+b[0], 0, a[1]+b[1]-2), None, 'd') for a, b in zip(C, [*C[1:], C[0]])]; s.ESTICA['frente'] = (2.1/430)/(1.3/480); [s.caixa((1.26, .24, .14), (0, 0, z), cor='d', ch=.02) for z in (.06, 1.58)]; X([(0, .34), (.05, .34), (.07, .29)], 12, None, (0, -.08, 1.02), (0, -1, 0), False, 'b'); s.disco(.28, (0, -.155, 1.02), 'disco', n=12); s.E['meio'] = (0, -.16, 1.02)
    if forma == 'grade':
        t = 2.1; lim = lambda x: 2.08 if abs(x) < .40 else 2.08-(abs(x)-.40)*1.6; [(s.viga((x, 0, .08), (x, 0, lim(x)), .038, None, 'a', 6), X([(0, .045), (.10, .002)], 6, None, (x, 0, .09), (0, 0, -1), False, 'd')) for x in np.linspace(-.54, .54, 6)]; [s.caixa((1.27 if z < 1.7 else .9, .09, .09), (0, 0, z), cor='b', ch=.015) for z in (.42, 1.10, 1.78)]; s.caixa((.26, .15, .34), (0, -.03, .98), dict(frente='frente'), 'd', 'd', .03); s.ESTICA['frente'] = (.34/430)/(.26/480); s.E['meio'] = (0, -.11, 1.15)
    if forma.startswith('alavanca'):
        g = -38 if forma == 'alavanca' else 38; t = 1.1; s.caixa((.56, .40, .14), cor='b', ch=.03); s.caixa((.42, .28, .34), (0, 0, .12), dict(frente='frente', costas='frente'), 'a', 'b', .03, afina=.85); s.ESTICA['frente'] = (.34/430)/(.42/480); d = np.array([np.sin(np.radians(g)), 0, np.cos(np.radians(g))]); p = np.array([0, 0, .44]); s.caixa((.28, .10, .03), (0, 0, .45), cor='noite', ch=.008); X([(-.10, .09), (.10, .09)], 10, None, (0, 0, .44), (0, 1, 0), False, 'd'); s.viga(p, p+d*.56, .032, None, 'd'); s.bola(p+d*.60, .075, 'c'); s.E['mao'] = tuple(p+d*.6)
    if forma.startswith('placa'):
        h = .11 if forma == 'placa' else .035; t = PISO; s.caixa((1.2, 1.2, .04), cor='b', ch=.01); [s.caixa((1.2, .10, .07), (0, y, 0), cor='b', ch=.02) for y in (-.55, .55)]; [s.caixa((.10, 1.0, .07), (x, 0, 0), cor='b', ch=.02) for x in (-.55, .55)]; s.caixa((.94, .94, h), (0, 0, .025), dict(topo='disco'), 'a', 'a', .025); s.alto = 34
    if forma.startswith('tocha'):
        acesa = forma == 'tocha'; s.solto = True; t = .5; s.placa([(-.10, -.26), (.10, -.26), (.14, .0), (.10, .20), (0, .28), (-.10, .20), (-.14, 0)], .03, .02, .01, (), cor='d', onde=(0, -.02, 0), passo=.2); s.tubo([(0, -.03, -.08), (0, -.17, -.14), (0, -.24, -.02)], .025, 6, cor='d', m=6); X([(-.10, .045), (.10, .075), (.20, .115), (.24, .115), (.24, .09)], 8, 'corpo', (0, -.24, 0), liso=False)
        acesa and s.chama_((0, -.24, .22), .13, .42); acesa or X([(.22, .09), (.25, .05), (.27, .01)], 7, None, (0, -.24, 0), cor='noite'); s.E['fogo'] = (0, -.24, .34)
    if forma.startswith('braseiro'):
        t = 1.; [s.viga((np.sin(a)*.30, -np.cos(a)*.30, 0), (np.sin(a)*.16, -np.cos(a)*.16, .62), .035, None, 'd', 5) for a in G(0, 120, 240)]; s.anel((0, 0, .26), .24, .03, 'd'); X([(.50, .10), (.58, .28), (.78, .42), (.84, .42)], 10, 'corpo', liso=False); X([(.80, .36), (.86, .22), (.88, .02)], 9, None, cor='noite'); forma == 'braseiro' and (s.chama_((0, 0, .80), .30, .85)); s.E['fogo'] = (0, 0, 1.1)
    if forma == 'altar': t = .95; s.caixa((1.9, 1.05, .14), cor='b', ch=.03); s.caixa((1.5, .70, .66), (0, 0, .13), dict(frente='frente', costas='frente', lado='frente'), 'a', 'b', .04, afina=.90); s.caixa((1.8, .92, .16), (0, 0, .78), cor='b', ch=.04); X([(0, .30), (.02, .30)], 14, None, (0, 0, .935), cor='d'); s.disco(.27, (0, 0, .958), 'disco', n=14, topo=True); s.ESTICA['frente'] = (.66/430)/(1.45/480); [s.caixa((.16, .16, .16), (x, -.30, .93), cor='d', ch=.03) for x in (-.74, .74)]
    if forma == 'totem':
        t = 2.3; X([(0, .44), (.12, .44), (.16, .36)], 8, None, cor='b'); X([(.16, .29), (.70, .33), (.76, .27), (.80, .31), (1.34, .31), (1.40, .25), (1.44, .30), (1.95, .25), (2.02, .16)], 8, 'corpo', liso=False); [s.placa(np.array([(0, 0), (.42, .10), (.52, .30), (.30, .24), (.0, .20)])*[k, 1], .05, .03, .02, (), cor='b', onde=(k*.26, 0, 1.52), passo=.2) for k in (-1, 1)]; [X([(0, .07), (.18, .002)], 6, None, (k*.13, 0, 1.98), (k*.4, 0, 1), False, 'd') for k in (-1, 1)]; [(s.chifre((0, -.27, z), (0, -1, -.15), .22, .085, 'd', (0, 0, -.5), 5, 4), [s.bola((k*.125, -.255, z+.16), .055, 'c', 7) for k in (-1, 1)], s.caixa((.40, .10, .055), (0, -.25, z+.225), cor='b', ch=.015)) for z in (.36, .96, 1.58)]; s.E['testa'] = (0, -.30, 1.82)
    if forma == 'selo': t = .05; X([(0, .98), (.03, .98), (.045, .95)], 24, None, cor='b'); s.disco(.94, (0, 0, .046), 'disco', n=24, topo=True); [s.caixa((.20, .16, .11), (np.sin(g)*.98, -np.cos(g)*.98, 0), cor='d', ch=.03, R=roda((0, 0, 1), np.degrees(g))) for g in G(0, 90, 180, 270)]; s.alto = 38; s.E['meio'] = (0, 0, .05)
    if forma == 'pedestal': t = 1.0; s.caixa((.72, .72, .14), cor='b', ch=.03); X([(.14, .28), (.22, .20), (.74, .18), (.84, .28), (.86, .30)], 8, 'corpo', liso=False); s.caixa((.66, .66, .12), (0, 0, .86), cor='b', ch=.03); s.disco(.24, (0, 0, .982), 'disco', n=12, topo=True)
    if forma.startswith('cristal'):
        t = 2.; X([(0, .62), (.14, .58), (.22, .44), (.30, .40)], 9, None, cor='b', liso=False); L = ((1.55, .24, 0, 0, 0, 0), (.95, .15, .28, .04, .42, 0), (.85, .14, -.27, 0, -.45, .05), (.60, .11, .08, -.26, .15, -.55)); q = forma == 'cristal'
        for h, r, x, y, a, b in L: h = h if q else h*.42; X([(0, r*.7), (h*.66, r), (h, .001 if q else r*.62)], 6, 'cristal', (x, y, .22), (a, b, 1), False)
        q or [X([(-.10*m, .001), (0, .055*m), (.10*m, .001)], 5, 'cristal', (x, y, .05), (1, .4, .3), False) for x, y, m in ((.72, -.30, 1), (-.62, -.42, .8), (.30, -.72, .9))]; [s.tubo([(np.cos(a)*.50, np.sin(a)*.50, .25), (np.cos(a)*.46, np.sin(a)*.46, .55), (np.cos(a)*.34, np.sin(a)*.34, .72)], [.05, .04, .012], 5, cor='d') for a in G(35, 145, 270)]; t = 1.8 if q else .95; s.E['meio'] = (0, 0, 1.)
    s.E.setdefault('topo', (0, 0, t)); s.E.setdefault('frente', (0, -.3, t/2)); return s.fim(pinta, enfeita, disco='a', cristal='c', corpo='a')
def _chama(s, p, r, h):
    """fogo de tres linguas, uma dentro da outra"""
    for x, y, a, b in ((0, 0, 1, 1), (r*.45, .01, .62, .66), (-r*.42, -.02, .55, .58)): s.corpo([(0, r*.55*b), (h*.22*a, r*b), (h*.55*a, r*.62*b), (h*a, .002)], 7, 'cristal', np.asarray(p, float)+[x, y, 0], (x*.5, 0, 1), False)
Bloco.chama_ = _chama
BASES = dict(gruta=(gruta, 'parede canto quina boca chao rampa teto coluna ponte abismo abismo-canto abismo-quina'), ruina=(ruina, 'parede nicho arco caida canto coluna coluna-caida chao chao-quebrado teto escada bloco ponte ponte-quebrada ponte-corda abismo'), mecanismo=(mecanismo, 'porta grade alavanca alavanca-acionada placa placa-apertada tocha tocha-apagada braseiro braseiro-apagado altar totem selo pedestal cristal cristal-partido'))
def cena(L, ang=28, alto=32, W=1500, H=900, fundo=(232, 236, 242), arq=None):
    """foto de varias pecas juntas: L = [(peca, x, y, giro, z), ...] em metros e graus"""
    V, N, T, TU, TM, tex, ix = [], [], [], [], [], [], {}; b = 0
    for o, x, y, g, *z in L:
        m = o.m if hasattr(o, 'm') else o.monta(); Q = roda((0, 0, 1), g); V.append(m['V']@Q.T+[x, y, z[0] if z else 0]); N.append(m['N']@Q.T); T.append(m['T']+b); TU.append(m['TU']); b += len(m['V'])
        if id(o) not in ix: ix[id(o)] = len(tex); tex += getattr(o, 'tex', None) or [m['tex']]                     # criatura traz as texturas dela
        TM.append(ix[id(o)]+m['TM'])
    V, N = np.vstack(V), np.vstack(N); R = roda((1, 0, 0), alto)@roda((0, 0, 1), -ang); V = V@R.T; c = (V.max(0)+V.min(0))/2; d = np.ptp(V, axis=0); e = min(H*.94/d[2], W*.94/d[0]); im = Image.fromarray(raster.render(dict(V=V, N=N@R.T, T=np.vstack(T), TU=np.concatenate(TU), TM=np.concatenate(TM), C=np.ones(len(V))), tex, 0, 0, c[2], e, W, H, contorno=1.5/e, fundo=fundo, V=V-[c[0], c[1], 0]))
    if arq: im.save(arq, quality=92)
    return im
