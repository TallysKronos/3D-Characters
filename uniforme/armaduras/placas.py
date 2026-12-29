"""Pecas dos sets Basalto, Pastor e Vitarraia: regua do desenho para os tres corpos, abas e petalas com pintura propria, garras, blocos de la, asas de um plano so.
Todas as linhas (y) e larguras (x) sao as da prancha do masculino; a regua leva para o corpo de cada tamer pelos mesmos marcos (olho, pescoco, cinto, joelho, sola)."""
from oficio import *
from pintar import sdf, dseg
from ferruguelra import piramide
LZ = norma([-.28, -.42, .86]); MARCO = (100, 197.2, 278, 435, 464, 574, 712, 824, 920, 985)
class Regua:
    def __init__(s, M):
        D = M.D; s.M = M; s.y_ = [D['rosto'][0][0], D['olho']['c'][1], M.yt, M.yb, M.yb1, max(t[0] for t in D['saia']), D['juntas']['joelho'][1], D['bota'][0][0], D['bota'][-1][0], D['sola']]; q = (M.yt+30, (M.yt+M.yb)/2, M.yb); s.q = q; s.k_ = [float(M.tronco(y, 90)[0])/w for y, w in zip(q, (74, 61, 55))]; s.r = M.g**.6; s.cx = M.yy(D['ym'])
    def Y(s, y): return float(np.interp(y, MARCO, s.y_)) if np.ndim(y) == 0 else np.interp(y, MARCO, s.y_)
    def I(s, y): return np.interp(y, s.y_, MARCO)        # linha do corpo -> linha do desenho
    def k(s, y): return np.interp(y, s.q, s.k_)          # largura do tronco em relacao ao masculino, na linha do corpo
    def Z(s, y): return s.M.zy(s.Y(y))
    def f(s, x, y, e=0., costas=False): Y = s.Y(y); return frente(s.M, x*float(s.k(Y)), Y, e, costas)
class Tinta2(Tinta):
    def __init__(s, M, C): super().__init__(M, C); s.R = Regua(M); s.geo = {}
    def __call__(s, t, T): s.geo[t][0](T, s.uv(T, t)) if t in s.geo else getattr(s, 'p_'+t)(T)
    def forma(s, T, d, c, onde=None, ink=1.1, corte=-.22):
        """area d < 0 com contorno de tinta, cor e sombra chapadas"""
        b, so, _ = s.C[c]; ink and T.tinta(TINTA, d-ink, onde); T.tinta(b, d, onde); T.tinta(so, np.maximum(d, (T.n@LZ-corte)*13), onde)
    def tronco(s, T): y = T.y; return np.stack([T.x/s.R.k(y), s.R.I(y)], 1), (T.n[:, 1] < 0)*1.
    def listra(s, T, A, pts, r, c, onde=None, ponta=(.15, 1., .1), ink=0): C = linha(pts, 22); k = r*np.interp(np.linspace(0, 1, 22), np.linspace(0, 1, len(ponta)), ponta); d = np.full(len(A), 1e9); [np.minimum(d, np.linalg.norm(A-p, axis=1)-q, out=d) for p, q in zip(C, k)]; s.forma(T, d, c, onde, ink)
    def na_perna(s, T): y = T.y; o, i, f, t = [g(y) for g in s.M.fp]; return np.degrees(np.arctan2(T.P[:, 0]+(o+i)/2, -(T.P[:, 1]-s.M.yy((f+t)/2)))), s.R.I(y)      # angulo (0 = frente, negativo = fora), linha
    def no_braco(s, T):
        """k: 0 no ombro, 1 no cotovelo, 2 no pulso; a: 0 = por fora, 90 = frente"""
        J = [s.M.p(f'Right{x}') for x in ('UpperArm', 'LowerArm', 'Hand')]; r = []
        for a, b in zip(J, J[1:]): d = norma(b-a); r.append(((T.P-a)@d/np.linalg.norm(b-a), d, a))
        q = r[0][0] < 1; k = np.where(q, r[0][0], 1+r[1][0]); an = []
        for t, d, a in r: v = T.P-a; o = norma(np.cross(d, [0, 1., 0])); o = o*(-1 if o[0] > 0 else 1); an.append(np.degrees(np.arctan2(-v[:, 1], v@o)))
        return k, np.where(q, *an)
    def az(s, T): c = centro(s.M); return np.degrees(np.arctan2(T.P[:, 0]-c[0], -(T.P[:, 1]-c[1]))), T.y-s.M.D['olho']['c'][1]
    # ---- pecas com u, v proprios
    def liga(s, nome, V, nv, nu, dobra, pinta):
        G_ = np.asarray(V).reshape(nv+2*dobra, nu+2*dobra, 3); cu, cv = [np.r_[0, np.cumsum(np.linalg.norm(np.diff(G_, axis=a), axis=2).max(1-a))] for a in (1, 0)]; m = G_[dobra:dobra+nv, dobra:dobra+nu]; ix = lambda n: np.clip(np.arange(n+2*dobra)-dobra, 0, n-1)/(n-1); s.geo[nome] = (pinta, cu/cu[-1], ix(nu), cv/cv[-1], ix(nv), np.linalg.norm(np.diff(m, axis=1), axis=2).sum(1)/2, np.linalg.norm(np.diff(m, axis=0), axis=2).sum(0).max())
    def uv(s, T, t):
        _, cu, iu, cv, iv, w, L = s.geo[t]; q = lambda x, c, i: np.interp(x, c+np.arange(len(c))*1e-7, i); u, v = q(T.s, cu, iu), q(T.t, cv, iv); h = np.interp(v, np.linspace(0, 1, len(w)), w); return dict(u=u, v=v, x=(u-.5)*2*h, h=h, L=L, lado=np.minimum(u, 1-u)*2*h, fim=(1-v)*L, topo=v*L, d=np.minimum(np.minimum(u, 1-u)*2*h, (1-v)*L))
    def beirada(s, T, g, dentro, borda, w, corte=-.22, d=None): s.mat(T, dentro, corte); s.forma(T, (g['d'] if d is None else d)-w, borda, corte=corte)
def curva2(P): P = np.asarray(P, float); q = np.linspace(0, 1, len(P)); return lambda v: np.array([np.interp(v, q, P[:, 0]), np.interp(v, q, P[:, 1])])
def aba(M, P, nome, E, D, e0, W, pinta, nu=7, nv=7, esp=2.8, tras='noite', dens=1.7, lisa=True):
    """aba da saia: E e D = beiras [(angulo, linha)], do cinto para a ponta; e0(v) = afastamento"""
    R = P.R; T = T_(M); f, g = [curva2(linha(x, 12) if lisa else x) for x in (E, D)]; e_ = e0 if callable(e0) else (lambda v: e0)
    def sup(u, v, e): a, y = f(v)*(1-u)+g(v)*u; return T(R.Y(y), a, e_(v)+e)
    q = placa(nome, nome, sup, nu, nv, esp, W, fundo=0., dens=dens); P.liga(nome, q.V, nv, nu, 1, pinta); o = [q]
    if callable(tras): t = verso(nome+'_v', nome+'_v', sup, nu, nv, W, -.6, 1.2); P.liga(nome+'_v', t.V, nv, nu, 0, tras); return [q, t], sup
    if tras: o.append(verso(nome+'_v', tras, sup, nu, nv, W, -.6))
    return o, sup
def lamina(P, nome, G_, n, W, pinta, tras=None, dens=1.7):
    """folha de dois lados com pintura por u, v"""
    G_ = np.asarray(G_, float); o = folha(nome, nome, G_, n, W, dens, tras or nome); P.liga(nome, o[0].V, *G_.shape[:2], 0, pinta); return o
def petala(P, nome, C, w, fora, W, pinta, perfil=(.55, .95, 1., .74, .04), curv=.22, nv=8, nu=5, tras=None, dens=1.8):
    """folha pontuda pela curva C; fora = para onde o meio incha (vetor ou centro)"""
    C = linha(C, nv); t = np.linspace(0, 1, nv); T = norma(np.gradient(C, axis=0)); F = np.broadcast_to(np.asarray(fora, float), C.shape); F = norma(F-(F*T).sum(1, keepdims=True)*T); S = np.cross(T, F); k = w/2*np.interp(t, np.linspace(0, 1, len(perfil)), perfil); G_ = [[c+s*x*q-f*x*x*q*curv*2 for x in np.linspace(-1, 1, nu)] for c, s, f, q in zip(C, S, F, k)]; return lamina(P, nome, G_, F.mean(0), W, pinta, tras, dens)
def garra(nome, tipo, pts, r, lado, W, n=8, m=9, forma=(.62, .96, 1., .72, .40, .03), dens=1.8): C = linha(pts, m); k = r*np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(forma)), forma); return cano(nome, tipo, C, k, k, lado, n, W, dens)
def laje(nome, tipo, sup, C, W, e=(-4., 2., 6.), k=.84, dens=1.8, segue=False):
    """placa facetada: contorno C = [(a, s)], quina chanfrada e tampo chato (segue=True: o tampo acompanha a curva)"""
    C = np.asarray(C, float); c = C.mean(0); q = lambda z, x: [sup(*(c+(p-c)*z), x) for p in C]; A = np.array([q(1., e[0]), q(1., e[1]), q(k, e[2])]+([q(k*.55, e[2]), q(.04, e[2])] if segue else [])); n = np.array(sup(*c, 20.))-np.array(sup(*c, 0.)); V, F, U = anel(A, tampa1=True, fora=None); F, U = orienta(V, F, U, lambda K: K-np.array(sup(*c, -14.)));
    if segue:                                            # textura plana: em aneis, o lado espelhado triangula pela outra diagonal e entorta o desenho
        t0 = np.array(sup(*c, e[2])); ex, ey = [np.array(sup(*(c+d), e[2]))-t0 for d in np.eye(2)*[[1.], [.05]]]; X = np.concatenate([(C-c)*z*[np.linalg.norm(ex), np.linalg.norm(ey)*20] for z in (1.08, 1., k, k*.55, .04)]); X -= X.min(0); U = [X[f] for f in F]
    return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def sinal(nome, tipo, c, fr, up, pts, W, e=(-3., 1.5, 4.), k=.86, dens=2.2):
    """chapinha plana de contorno livre: pts = [(x, y)] no plano, y para cima"""
    fr = norma(fr); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); return laje(nome, tipo, lambda x, y, z: np.asarray(c)+la*x+up*y+fr*z, pts, W, e, k, dens)
ESPIRAL = np.array([(-.98, .62), (.50, .56), (.56, -.50), (-.46, -.50), (-.46, .10), (.08, .10), (.08, -.06)])
def bloco(P, nome, c, fora, up, w, h, prof, W, giro=0., dens=1.4, vira=1):
    """almofada de la: quadrado de cantos redondos com a espiral desenhada na face"""
    fr = norma(fora); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); g = G(giro); la, up = la*np.cos(g)+up*np.sin(g), up*np.cos(g)-la*np.sin(g); c = np.asarray(c, float); a = G(np.array([0, 24, 45, 66, 90, 114, 135, 156, 180, 204, 225, 246, 270, 294, 315, 336])); q = lambda k, z: [c+fr*z+(la*w*np.sign(np.sin(x))*abs(np.sin(x))**.62+up*h*np.sign(np.cos(x))*abs(np.cos(x))**.62)*k for x in a]
    A = np.array([q(.62, -prof), q(.94, -prof*.55), q(1., 0), q(.90, prof*.55), q(.62, prof*.86), q(.03, prof)]); V, F, U = anel(A, tampa0=True, tampa1=True); F, U = orienta(V, F, U, lambda K: K-c)
    def pinta(T, g_): s = P; s.mat(T, 'la', -.10); v = T.P-c; X = np.stack([v@la/w*vira, v@up/h], 1); r = (w+h)/2; d = dseg(X, ESPIRAL*.80)*r; T.tinta(s.C['fio'][0], d-1.5, (v@fr > 0)*1.)
    P.geo[nome] = (pinta,)+(np.array([0, 1.]),)*4+(np.ones(2), 1.); return cola(Peca(nome, nome, 'uniforme', V, F, U, dens), W)
def losan(P, nome, c, fr, up, hu, w, W, cor, linha_=None, e=(-4., 2., 5.), k=.88):
    """losango liso com um losango desenhado dentro"""
    fr = norma(fr); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); c = np.asarray(c, float); q = sinal(nome, nome, c, fr, up, [(0, hu), (w*.52, hu*.48), (w, 0), (w*.52, -hu*.48), (0, -hu), (-w*.52, -hu*.48), (-w, 0), (-w*.52, hu*.48)], W, e, k)
    def pinta(T, g): v = T.P-c; r = abs(v@la)/w+abs(v@up)/hu; P.mat(T, cor, -.24); m = np.hypot(w, hu)**-1*w*hu; linha_ and T.tinta(linha_[0], abs(r-linha_[1])*m-linha_[2])
    P.geo[nome] = (pinta,)+(np.array([0, 1.]),)*4+(np.ones(2), 1.); return q
def faceta(cores_):                                      # joelheira lapidada: quatro faces, quatro tons
    def f(s, T): k = np.floor(np.mod(T.s*4, 4)).astype(int); T.tinta(cores_[0], T.t*0-9); [T.tinta(cores_[i], np.where(k == i, -9., 9.)) for i in (1, 2, 3)]
    return f
class Ombro:
    """pontos em volta do ombro direito, na escala do corpo: q(x para fora, y para tras, z para cima)"""
    def __init__(s, M): s.o = M.p('RightUpperArm'); s.k = dict(masculino=1., feminino=.95, robusto=1.32)[M.n]; s.W = {'RightShoulder': .45, 'RightUpperArm': .55}
    def __call__(s, x, y, z): return s.o+np.array([-x, y, z])*s.k
def w_ombro(M, k0=.62, k1=1.35, braco=.5):
    """anda com o peito e, para fora, com o ombro e o braco"""
    b = abs(M.p('RightUpperArm')[0]); return lambda V: [mistura((1-k, {'Chest': 1.}), (k*(1-braco), {s+'Shoulder': 1.}), (k*braco, {s+'UpperArm': 1.})) for v in np.atleast_2d(V) for s in ['Right' if v[0] < 0 else 'Left'] for k in [float(suave(b*k0, b*k1, abs(v[0])))*.85]]
def solado2(b, tipo, alto, e, bico=12, gomo=6., n=36, dens=1.5):
    """sola tratorada que avanca sob a ponta do pe: a beira de baixo sobe entre os gomos"""
    x = G(np.repeat(np.arange(n//2)*360/(n//2), 2)+np.tile([-.5, .5], n//2)); s_ = lambda z, p=.8: np.sign(z)*abs(z)**p; mi, me = (b.f-bico+b.t)/2, (b.t-b.f+bico)/2+e; q = lambda k, y: [b.pt((b.w+e)*k*s_(np.sin(z)), mi-me*k*s_(np.cos(z)), y-(gomo if g and i//2 % 2 else 0)) for i, z in enumerate(x) for g in [y > b.so-4]]
    A = np.array([q(.3, b.so-alto-1.5), q(.95, b.so-alto), q(1., b.so-alto+3), q(1.02, b.so-3), q(.97, b.so), q(.5, b.so)]); V, F, U = anel(A, tampa0=True, tampa1=True, fora=None); return cola(Peca('solado', tipo, 'uniforme', V, F, U, dens), b.W)
def vivo_sola(b, tipo, alto, e, r, bico=12):
    x = G(np.arange(24)*15.); s_ = lambda z: np.sign(z)*abs(z)**.8; mi, me = (b.f-bico+b.t)/2, (b.t-b.f+bico)/2+e; C = np.array([b.pt((b.w+e)*s_(np.sin(z)), mi-me*s_(np.cos(z)), b.so-alto) for z in x]); return aro('vivo', tipo, C, r, r*.86, UP, b.W, 5)
def kite(P, nome, tipo, w, y0, y1, e, W, costas=False, vinco=9, ombro=.42, alto=5., dens=1.8, dy=0):
    """escama em ponta sobre o tronco: larga em cima, vinco no meio, ponta embaixo"""
    R = P.R; h = y1-y0; C = [(0, y0+vinco), (-w*.55, y0+vinco*.35), (-w, y0), (-w*.98, y0+h*ombro*.5), (-w*.62, y0+h*(ombro+.10)), (0, y1), (w*.62, y0+h*(ombro+.10)), (w*.98, y0+h*ombro*.5), (w, y0), (w*.55, y0+vinco*.35)]; C = cheio(C, 2); c = np.array([0, y0+h*.38]); q = lambda k, z: [R.f(*(c+(p-c)*k), e+z, costas) for p in C]; A = np.array([q(1., -5.), q(1., 1.), q(.88, alto), q(.5, alto+.8), q(.04, alto+1.)]); V, F, U = anel(A, tampa1=True, fora=np.array([0, 1. if costas else -1., 0])); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def faixa(M, nome, tipo, pts, r, W, e=2.4, chata=.34, n=15, dens=1.6):
    """tira chata na perna direita: pts = [(linha, angulo)]"""
    C = np.array([M.perna(y, a, e) for y, a in linha([(y, a) for y, a in pts], n)]); c = np.array([M.perna(y, a, e-6) for y, a in linha([(y, a) for y, a in pts], n)]); T = norma(np.gradient(C, axis=0)); return cano(nome, tipo, C, r, r*chata, norma(np.cross(T, C-c)), 8, W, dens)
def manto(M, P, nome, tipo, a0, a1, y2, W, pinta, tras, abre=1., nu=29, nv=8, larg=lambda a: 1., y1=287, esp=2.6, e0=7., fora=None):
    """capa curta em volta dos ombros. a = angulo em graus (0 = frente, positivo = esquerda da pessoa); y2(a) = linha da barra"""
    R = P.R; o = M.p('RightUpperArm'); X = abs(o[0]); zt = o[2]; r = R.r; fr, tr = [lambda a, k=k: M.tronco(R.Y(330), k, 0)[1] for k in (0, 180)]; cy = R.cx; F, B = cy-fr(0), tr(0)-cy; X0 = X*(1.24 if M.n == 'robusto' else 1.10)
    def pt(a, rx, f, b, z): s, c = np.sin(G(a)), np.cos(G(a)); q = lambda t: np.sign(t)*abs(t)**.86; return np.array([q(s)*rx, cy-q(c)*(f if c > 0 else b), z])
    def sup(u, v, e):
        a = a0+(a1-a0)*u; c = abs(np.cos(G(a))); p0 = M.tronco(M.yt+4, a, e0); p1 = pt(a, X0, F+11, B+13, zt+(29-24*c)*r); k = larg(a); p2 = pt(a, X0+(46*k)*r, F+11+9*k, B+13+16*k, M.zy(R.Y(y2(a)))); p15 = p1*.42+p2*.58+norma(pt(a, 1, 1, 1, 0)-[0, cy, 0])*7*r*(1-c*.6); Q = linha([p0, p1, p15, p2], 25); i = v*24; j = min(int(i), 23); p = Q[j]+(Q[j+1]-Q[j])*(i-j); d = np.array([np.sin(G(a)), -np.cos(G(a)), 0]); p = p if fora is None else p+d*max(0, (M.tronco(M.D['sola']-p[2], a, fora)-p)@d); n = norma(np.cross(pt(a+1, 1, 1, 1, 0)-pt(a-1, 1, 1, 1, 0), Q[j+1]-Q[j])); n = n*(1 if n@(p-np.array([0, cy, zt-60])) > 0 else -1); return p+n*e
    q = placa(nome, nome, sup, nu, nv, esp, W, fundo=0., dens=1.5); P.liga(nome, q.V, nv, nu, 1, pinta); return [q, verso(nome+'_v', tras, sup, nu, nv, W, -.6)], sup
def mascara(M, nome, tipo, W, e=2.4):
    """mascara de tecido justa ao rosto, com o buraco dos olhos"""
    D = M.D; (ex, ey), kx, ky = D['olho']['c'], D['olho']['c'][0]/26, D['olho']['h']/13.2; an = np.linspace(-85, 85, 69); X0 = M.cab.X0       # a cabeca pode nao estar no eixo do corpo: cada lado e medido no rosto
    def f(x, y, z, s): l = M.linha(ey+(y-197.2)*ky); X = np.array([M.cabeca(a, l, z)[0] for a in an]); a = float(np.interp(X0+s*x*kx, X, an)); return M.cabeca(a, l, z)
    fora = cheio([(0, 154), (22, 150), (46, 152), (64, 168), (66, 190), (58, 208), (44, 217), (28, 220), (13, 217), (6, 208), (0, 205), (0, 180)], 3); c = np.array([26, 197.2]); t = np.arctan2(fora[:, 1]-c[1], fora[:, 0]-c[0]); ox, oy = D['olho']['w']/kx+2.2, 15.; dentro = np.stack([c[0]+ox*np.sign(np.cos(t))*abs(np.cos(t))**.86, c[1]-.5+oy*np.sign(np.sin(t))*abs(np.sin(t))**.9], 1); o = []
    for lado in (1, -1):
        A = np.array([[f(*(dentro*(1-k)+fora*k)[i], z, lado) for i in range(len(fora))] for k, z in ((0, .6), (0, e), (.34, e), (.68, e), (1, e), (1, .4))]); A[:, :, 0] = X0+lado*np.maximum((A[:, :, 0]-X0)*lado, 0); V, F, U = anel(A, fora=None); F, U = orienta(V, F, U, lambda K: K-centro(M)); o.append(cola(Peca(nome+'_e'*(lado < 0), tipo, 'uniforme', V, F, U, 2.4), W))
    return o
def orelha_lobo(P, L, c, topo, w, prof, tipo, dentro, W):
    """orelha em pe: casco pontudo e o miolo colorido na frente"""
    c, topo = np.asarray(c, float), np.asarray(topo, float); d = norma(topo-c); fr = norma(np.array([-.30, -.95, .0])-d*(np.array([-.30, -.95, 0])@d)); la = np.cross(d, fr); H = np.linalg.norm(topo-c); an = G(np.arange(12)*30.); R = [(0, 1.), (.22, 1.), (.5, .74), (.78, .37), (1., .02)]; A = np.array([[c+d*H*t+fr*(-4*np.sin(np.pi*t))+(la*np.sin(x)*w+fr*np.cos(x)*prof)*k for x in an] for t, k in R]); V, F, U = anel(A); par(L, cola(Peca('orelha', tipo, 'uniforme', V, F, U, 1.7), W)); X = [(-.70, .06), (.70, .06), (.62, .26), (.36, .52), (.0, .86), (-.36, .52), (-.62, .26)]; q = [c+d*H*t+la*x*w+fr*(prof*np.sqrt(max(1-(x/(1.02*np.interp(t, [0, .22, .5, .78, 1], [1, 1, .74, .37, .05])))**2, 0))*np.interp(t, [0, .22, .5, .78, 1], [1, 1, .74, .37, .05])-4*np.sin(np.pi*t)+1.6) for x, t in X]; m = np.mean(q, 0)+fr*4; V, F, U = anel(np.array([q, [p*.5+m*.5 for p in q]]), tampa1=True, fora=None); F, U = orienta(V, F, U, lambda K: np.broadcast_to(fr, np.shape(K))); par(L, cola(Peca('orelha_d', dentro, 'uniforme', V, F, U, 1.8), W))
def chifre_espiral(M, W, tipo='chifre', dx=9, dy=-42, r=1., giro=33, ra=1., frente=0.):
    D = M.D; e0 = D['olho']['c'][1]; o = np.mean([q[0] for q in D['orelha']])+4; R = float(max(q[3] for q in D['rosto'])); ce = np.array([-(R+ELMO+dx), M.yy(o)-frente, M.zy(e0+dy)]); g = G(giro); u = np.array([-np.sin(g), np.cos(g), 0]); fo = np.array([-np.cos(g), -np.sin(g), 0]); t = np.linspace(0, 1, 30); an = G(200-t*560); rr = np.interp(t, [0, .2, .5, .8, 1], [30, 31, 25, 11, 3])*r; C = ce+np.outer(np.cos(an)*rr, u)+np.outer(np.sin(an)*rr, UP)+np.outer(np.interp(t, [0, .3, 1], [-13, 0, 9]), fo); k = np.interp(t, [0, .3, .7, 1], [15.5, 15.5, 9.5, 3.2])*r*ra; return cano('chifre', tipo, C, k, k, fo, 10, W, 1.6)
