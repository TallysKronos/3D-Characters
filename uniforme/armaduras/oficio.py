"""Pecas que os sets repetem: desenho sobre o peito, asas e leques com varetas, cera que escorre, saia, pano da frente, luva, cano da bota, garras.
Rumos: x negativo = lado direito da pessoa; y negativo = frente; z = alto. As funcoes devolvem listas; use par(L, ...) para espelhar."""
from forja import *
import brasalvor as BR
from brasalvor import aro, torno, losango, fora_de, bordas, concha, juba, cabelo_do_elmo, malha_tronco, gola, punho, w_saia
UP = np.array([0, 0, 1.]); FR = np.array([0, -1., 0])
def cores(p, C):
    """liga cada tipo de peca a uma cor chapada: C = {tipo: (cor, corte da sombra, luz)}"""
    for t, v in C.items(): setattr(p, 'p_'+t, lambda T, v=v: p.mat(T, *v))
_T = np.random.default_rng(7).random((32, 32, 32))
def ruido(P, esc):
    """manchas irregulares de 0 a 1, sempre no mesmo lugar do corpo"""
    q = P*esc+100; i = np.floor(q).astype(int); f = q-i; f = f*f*(3-2*f); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r+_T[(i[:, 0]+a) % 32, (i[:, 1]+b) % 32, (i[:, 2]+c) % 32]*abs(1-a-f[:, 0])*abs(1-b-f[:, 1])*abs(1-c-f[:, 2])
    return r
class Tinta(Tinteiro):
    """tipos comuns; cada set acrescenta os seus metodos p_tipo"""
    LISO = {}
    def __init__(s, M, C): super().__init__(C); s.M = M; cores(s, s.LISO)
    def __call__(s, t, T): getattr(s, 'p_'+t)(T)
    def p_ouro(s, T): s.mat(T, 'ouro', -.16, .95)
    def p_noite(s, T): s.mat(T, 'noite', 2.)
    def p_teal(s, T): s.mat(T, 'pano', -.22)
    def p_elmo(s, T): s.mat(T, 'elmo', -.12, .95); T.tinta(s.C['noite'][0], (.5-T.t)*T.ext[1])
    def p_gola(s, T): s.mat(T, 'gola', -.30); T.tinta(s.C['noite'][0], (s.fg-T.t)*T.ext[1])
def frente(M, x, y, e=0., costas=False):
    """ponto do tronco que fica na coluna x e na linha y da prancha"""
    a = np.linspace(0, 88, 45); b = 180-a if costas else a; k = np.array([M.tronco(y, q, e)[0] for q in b]); return M.tronco(y, (lambda q: (180-q if costas else q)*np.sign(x or 1))(np.interp(abs(x), k, a)), e)
def presa(M, p): W = M.w_tronco(np.array([p])); return W[0]            # peca dura presa ao tronco num ponto
def disco(M, nome, tipo, x, y, raio, e, W, n=36, costas=False, fundo=-1.):
    """desenho em relevo no peito: raio(angulo) da o contorno"""
    t = np.arange(n)*2*np.pi/n; A = [[frente(M, x+np.sin(q)*raio(q)*k, y-np.cos(q)*raio(q)*k, z, costas) for q in t] for k, z in ((1., fundo), (.985, e), (.5, e+.8), (.03, e+1.))]; V, F, U = anel(np.array(A), tampa1=True, fora=FR*(-1 if costas else 1)); return cola(Peca(nome, tipo, 'uniforme', V, F, U, 2.4), W)
def folha(nome, tipo, G_, n, W, dens=1.5, tipo2=None):
    """pano fino visto dos dois lados. n = para que lado olha a face de cima (vetor ou funcao)"""
    o = []; f = n if callable(n) else (lambda K: np.asarray(n, float)); G_ = np.asarray(G_, float); N = norma(np.cross(np.gradient(G_, axis=0), np.gradient(G_, axis=1))+1e-9); s = np.sign((N*np.broadcast_to(f(G_.reshape(-1, 3)), (G_[..., 0].size, 3)).reshape(G_.shape)).sum(2)); N *= np.where(s == 0, 1, s)[..., None]
    # os dois lados ficam 2,8 px separados: colados, o contorno de um aparece por cima do outro
    for k, t in ((1, tipo), (-1, tipo2 or tipo)): V, F, U = anel(G_+N*1.4*k, fecha=False, fora=lambda K: f(K)*k); o.append(cola(Peca(f'{nome}{"" if k > 0 else "_v"}', t, 'uniforme', V, F, U, dens), W))
    return o
def leque(nome, tipo, R, n, W, vale=.25, nv=6, nu=5, fecha=False, gota=None, dens=1.5):
    """membrana entre varetas vizinhas; R = caminhos com o mesmo numero de pontos. vale = quanto a beira recua entre as pontas; gota(u) > 0 faz escorrer"""
    o = []; m = len(R[0]); q = np.linspace(0, 1, m); at = lambda r, v: np.array([np.interp(v, q, r[:, k]) for k in range(3)]); B = []
    for i in range(len(R)-1+fecha):
        a, b = R[i], R[(i+1) % len(R)]; us = np.linspace(0, 1, nu); G_ = []
        for v in np.linspace(.02, 1, nv): G_.append([at(a, v*c)*(1-u)+at(b, v*c)*u-UP*(gota(u)*v**3 if gota else 0) for u in us for c in [1-vale*4*u*(1-u)]])
        o += folha(f'{nome}{i}', tipo, G_, n, W, dens); B.append(np.array(G_[-1]))
    return o, B
def asa(nome, tm, to, ap, pontas, centro_, W, r=5., arco=12., vale=.28, no=8., m=9, nu=5, gota=None):
    """ombreira de asa: varetas que saem do no 'ap' e caem ate as pontas, com membrana entre elas"""
    f = lambda K: K-centro_; R = []
    for p in pontas: p = np.asarray(p, float); k = (ap+p)/2; d = norma(k-centro_); R.append(linha([ap, ap*.55+p*.45+d*arco, p], m))
    o, B = leque(nome, tm, R, f, W, vale, 6, nu, gota=gota); t = np.linspace(0, 1, m)
    for i, c in enumerate(R): ra = r*np.interp(t, [0, .7, 1], [1, .8, .22 if not gota else .8]); o.append(cano(f'{nome}_r{i}', to, c, ra, ra, norma(ap-centro_), 6, W, 1.6))
    if no: o.append(bola(f'{nome}_no', to, ap, no, W))
    return o, R, B
def rebite(nome, tipo, c, fora, r, W): return torno(nome, tipo, np.asarray(c, float), norma(fora), UP if abs(norma(fora)[2]) < .9 else FR, [(-1, r), (r*.55, r*.8), (r, r*.2)], W, 6, dens=1.8)
def bola(nome, tipo, c, r, W, n=10): a = G(np.array([8, 40, 70, 100, 135, 172])); return torno(nome, tipo, np.asarray(c, float), UP, FR, [(-np.cos(x)*r, np.sin(x)*r) for x in a], W, n, dens=1.8)
def gotas(L, base=0.):
    """perfil da cera que escorre: L = [(angulo, comprimento, meia largura)]. Devolve os angulos das colunas e a funcao comprimento(angulo)"""
    dif = lambda a, b: (a-b+180) % 360-180
    def f(a): return base+max(h*max(1-abs(dif(a, c)/w)**4, 0)**.5 for c, h, w in L)
    A = np.sort(np.unique(np.round([(c+k*w) % 360 for c, h, w in L for k in (-1, -.93, -.6, 0, .6, .93, 1)], 1))); A = A[np.r_[True, np.diff(A) > 1.2]]; f.base = base; return A, f
def cera(nome, tipo, sup, y0, A, L, W, e=4., labio=3., dens=1.5, fecha=True, dentro=0.):
    """anel de cera com beirada redonda em cima e gotas embaixo; sup(y, angulo, afastamento). dentro < 0: a mesma casca volta por dentro ate o alto (saia)"""
    R = []; b = getattr(L, 'base', 14.); meio = ((b*.32, 0, e), (b*.56, 0, e)) if dentro else ()
    for dy, k, z in ((2., 0, -3.), (-e*.4, 0, e*.6), (1.5, 0, e+labio), (8., 0, e+labio*.8), *meio, (0, .5, e), (-5., 1, e+labio*.8), (0, 1, e*.6), (-1., 1, -1.)): R.append([sup(y0+(dy if not k else b*.8 if k < 1 else max(L(a)+dy, b+1)), a, z) for a in A])
    if dentro:
        for y in (None, b*.8, b*.56, b*.32, 8., 0.): R.append([sup(y0+(max(L(a)-5, b+1) if y is None else y), a, dentro) for a in A])
        V, F, U = anel(np.array(R)); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
    R = np.array(R); c = R.mean(1); fo = lambda K: (K-c.mean(0))*[1, 1, 0]
    # beira de baixo olha para baixo e para fora: a conta pela media da peca basta
    V, F, U = anel(R, fecha=fecha, fora=fo); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
# ---------------- quadril
def T_(M):
    """superficie da saia do casaco (com ela por baixo), e daí para baixo reta"""
    ye = max(t[0] for t in M.D['saia']); return lambda y, a, e: M.tronco(min(y, ye), a, e)-UP*max(y-ye, 0)
def w_frente(M, w):
    def f(V): z0 = M.zy(M.yb+26); return [mistura((1-k, {'Hips': 1.}), (k*x, {'LeftCoatFront1': .55, 'LeftCoatFront2': .45}), (k*(1-x), {'RightCoatFront1': .55, 'RightCoatFront2': .45})) for v in V for k, x in [(float(suave(0, 60, z0-v[2])), float(suave(-w, w, v[0])))]]
    return f
def pano(M, nome, tipo, w, y0, y1, bico, e0, alto=.62, tv='noite', nu=9, nv=8):
    T = T_(M); W = w_frente(M, w)
    def sup(u, v, e): x = (u-.5)*2; y = y0+(y1-y0)*bico(x)*v; b = T(y, 0, e0+e); return np.array([x*w*(alto+(1-alto)*float(suave(0, .5, v))), b[1]+abs(x)*3, b[2]])
    return [verso(nome+'_v', tv, sup, nu, nv, W), placa(nome, tipo, sup, nu, nv, 2.6, W, fundo=0., dens=1.6)], sup, W
def pernas(M, tipo='teal'): L = [infla(M.org['bacia'], 0, tipo, grupo='calca'), infla(M.org['perna'], 0, tipo, grupo='calca')]; L[0].dens = L[1].dens = 1.2; return L+[L[1].espelho('perna_e')]
def sobre(M, y, a, e): return M.perna(y, a, e)
def chapa(nome, tipo, sup, C, e, W, fundo=0., dens=1.8, anel_=None, r=3.6, furo=(.96, .5, .04), fr=None):
    """placa de contorno livre: C = [(angulo, y)] em volta; sup(y, a, e). anel_ = tipo do friso"""
    C = np.asarray(C, float); c = C.mean(0); f = lambda k, z: [sup(*(c+(p-c)*k)[::-1], z) for p in C]; A = np.array([f(1., fundo), f(1., e)]+[f(k, e+1.2*(1-k)) for k in furo]); m = A[2].mean(0); V, F, U = anel(A, tampa1=True, fora=fr if fr is not None else np.array(sup(c[1], c[0], e+10))-np.array(sup(c[1], c[0], e))); o = [cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)]
    if anel_: X = np.array(f(1., e+.8)); o.append(aro(nome+'_f', anel_, X, r, r, fora_de(X), W, 6))
    return o
def cheio(C, n):
    """reparte um contorno em n pontos sem perder as quinas"""
    C = np.asarray(C, float); D = np.roll(C, -1, 0); o = []
    for a, b in zip(C, D): o += [a+(b-a)*t for t in np.arange(n)/n]
    return np.array(o)
# ---------------- luva
class Luva:
    """k: 0 no cotovelo, 1 no punho. s.a(k, e) = volta do antebraco; s.m(k, e) = volta do punho do casaco"""
    def __init__(s, M):
        D = s.D = M.D; s.M = M; s.J = J = [M.p(f'Right{x}') for x in ('UpperArm', 'LowerArm', 'Hand')]; q = np.linspace(0, 1, 60); m = np.array([(M.braco(t, 0)+M.braco(t, 180))/2 for t in q]); k = np.maximum.accumulate((m-J[1])@norma(J[2]-J[1])/np.linalg.norm(J[2]-J[1])); s.tt = lambda x: float(np.interp(x, k, q)); s.dw = norma(J[2]-J[1]); s.an = np.arange(16)*22.5; s.fim = float(k[-1]); s.W = M.w_braco; s.WL = {'RightLowerArm': 1.}
        (o1, p1, i1, r1), (o2, p2, i2, r2) = D['punho']; O, I = np.array([(o1+o2)/2, (p1+p2)/2]), np.array([(i1+i2)/2, (r1+r2)/2]); s.h, s.c = (O-I)/2, (O+I)/2; s.my = D['mangay'][1]; s.hl = np.linalg.norm([(o2-o1+i2-i1)/2, (p2-p1+r2-r1)/2])/2
    def pt(s, k, a, e): return s.M.braco(s.tt(k), a, e)
    def a(s, k, e, an=None): return np.array([s.pt(k, x, e) for x in (s.an if an is None else an)])
    def m(s, k, z, e=2.): h = s.h*(1+e/np.linalg.norm(s.h))*k; return np.array(s.M.c.anelmanga(*(s.c+h), *(s.c-h), (s.D['punhod']+e)*k, s.my, s.an))+s.dw*z
    def mao(s, tipo, e=.9): m = infla(s.M.org['mao'], e, tipo); m.dens = 1.8; return m
    def tubo(s, tipo, k0, e0=3., dy=None, ponta=11, meio=2.6):
        """do cotovelo ate cobrir o punho da manga; a boca fecha na mao"""
        g = lambda k, e: np.array([s.pt(k+(dy(x) if dy else 0), x, e) for x in s.an]); A = [g(k0, -3), g(k0-.01, e0), g(k0+.25, meio), g(.72, meio), s.m(1., -14, 1.5), s.m(1., s.hl+2, 1.5), s.m(.86, s.hl+4), s.m(.5, s.hl+4)]; V, F, U = anel(np.array(A)); return cola(Peca('tubo', tipo, 'uniforme', V, F, U, 1.5), s.W)
    def aro(s, nome, tipo, k, ra, rb, e=3.4): return aro(nome, tipo, s.a(k, e), ra, rb, s.dw, s.W)
    def aro_m(s, nome, tipo, z, ra, rb, e=3., n=8): return aro(nome, tipo, s.m(1., z, e), ra, rb, s.dw, s.WL, n)
    def dedos(s):
        """(nome do osso, junta, rumo, comprimento ate a ponta)"""
        o = []; p = s.M.org['mao']
        for f in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'): b = f'Right{f}Distal'; J = s.M.p(b); d = norma(J-s.M.p(f'Right{f}Intermediate')); q = np.array([w.get(b, 0) > .5 for w in p.W]); o.append((b, J, d, float(((p.V[q]-J)@d).max())))
        return o
def garras_mao(l, tipo, r=5.6, c=15.):
    o = []
    for b, J, d, z in l.dedos(): q = norma(d-np.array([0, .10, .0])); o.append(cano('garra_'+b[5:], tipo, linha([J+d*(z-9), J+d*(z+1), J+d*(z+c*.6)+q*0, J+d*(z+c)-UP*1.5], 6), r*np.array([.8, 1.06, 1, .8, .45, .06]), r*np.array([.8, 1.02, .95, .75, .42, .06]), FR, 7, {b: 1.}, 2.2))
    return o
# ---------------- bota
class Bota:
    def __init__(s, M): D = M.D; s.M = M; s.D = D; s.y0, s.yf = D['bota'][0][0], D['bota'][-1][0]; pe = D['pe'][-1]; s.w, s.f, s.t = pe[1], pe[2], pe[3]; s.so = D['sola']; s.jz = M.p('RightFoot'); s.gi = -G(D['vira']); s.an = np.arange(18)*20.; zc = M.zy(s.y0+10); s.W = lambda V: [a if v[2] > zc else b for v, a, b in zip(V, M.w_perna(V), M.c.peso_pe(V))]
    def pt(s, dx, p, y):
        """ponto do pe: dx = do meio do pe (negativo = fora), p = perfil da prancha, y = linha; ja virado como a bota"""
        q = np.array([-s.D['pex']+dx, s.M.yy(p), s.M.zy(y)]); d = q[:2]-s.jz[:2]; c, n = np.cos(s.gi), np.sin(s.gi); return np.array([s.jz[0]+d[0]*c-d[1]*n, s.jz[1]+d[0]*n+d[1]*c, q[2]])
    def pe(s, tipo, sola, e=1.2): a, b = infla(s.M.org['bota'], e, tipo), infla(s.M.org['sola'], e+.6, sola); a.dens = b.dens = 1.6; z = s.M.zy(s.yf-34); k = [i for i, f in enumerate(a.F) if a.V[f][:, 2].min() < z]; a.F, a.U = [a.F[i] for i in k], [a.U[i] for i in k]; return [a, b]           # o cano do set cobre dali para cima
    def volta(s, y, e, dy=None): return np.array([s.M.perna(y+(dy(a) if dy else 0), a, e) for a in s.an])
    def cano(s, tipo, P, dy=None, dens=1.4):
        """P = [(y, afastamento)]; dy(a) recorta so a boca"""
        A = [s.volta(P[0][0]+10, -3., dy)]+[s.volta(y, e, dy if i == 0 else None) for i, (y, e) in enumerate(P)]; V, F, U = anel(np.array(A)); return cola(Peca('cano', tipo, 'uniforme', V, F, U, dens), s.W)
    def aro(s, nome, tipo, y, ra, rb, e=3.6, dy=None): return aro(nome, tipo, s.volta(y, e, dy), ra, rb, UP, s.W)
    def solado(s, tipo, alto, e, dens=1.4, bico=1.):
        """sola grossa em volta do pe"""
        x = G(np.arange(22)*360/22); mi, me = (s.f+s.t)/2, (s.t-s.f)/2+e; q = lambda k, y: [s.pt((s.w+e)*k*np.sign(np.sin(z))*abs(np.sin(z))**.8, mi-me*k*np.sign(np.cos(z))*abs(np.cos(z))**.8, y) for z in x]; A = np.array([q(.3, s.so-alto-1.5), q(.95, s.so-alto), q(1., s.so-alto+3), q(1.02, s.so-3), q(.97, s.so), q(.5, s.so)]); V, F, U = anel(A, tampa0=True, tampa1=True, fora=None); return cola(Peca('solado', tipo, 'uniforme', V, F, U, dens), s.W)
    def garra(s, nome, tipo, dx, P, r, W=None): C = linha([s.pt(dx, p, y) for p, y in P], 8); t = np.linspace(0, 1, 8); k = np.interp(t, [0, .2, .5, .8, 1], [.75, 1, .85, .45, .04]); return cano(nome, tipo, C, r*k, r*k*1.08, [1, 0, 0], 8, W or s.M.c.peso_pe(np.array([s.pt(dx, s.f+14, s.so-30)]))[0], 2.)   # garra dura: gira inteira com os dedos
