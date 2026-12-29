"""Pecas dos dez trajes Mage de refs/mage-10: casco de capuz ou chapeu, aba de chapeu, manga larga aberta, pano recortado no plano do desenho, bota de bico enrolado, luas e ondas pintadas.
Mesmas medidas de gala.py e dobra.py: linhas (y) e larguras (x) da prancha do masculino; angulo 0 = frente, positivo = esquerda da pessoa."""
from dobra import *
H1 = {'Head': 1.}; CH = {'Chest': 1.}; HP = {'Hips': 1.}
# ---- pinturas
def lua(X, c, r, dx, dy, r2): X = np.asarray(X); return np.maximum(np.hypot(X[:, 0]-c[0], X[:, 1]-c[1])-r, r2-np.hypot(X[:, 0]-c[0]-dx, X[:, 1]-c[1]-dy))
def onda(P, T, X, c, r, a0, giro, w, cor, cauda=None, onde=None, ink=0):
    """onda enrolada: espiral que abre e, se houver, continua pela cauda [(x, y)]"""
    P.listra(T, X, np.concatenate([espi(c, r*.12, r, a0, giro, 9)]+([np.asarray(cauda, float)] if cauda else [])), w, cor, onde, (.5, .75, 1., 1., .8, .04) if cauda else (.45, .8, 1., .5, .04), ink)
def sombra(P, c, passo=26., w=1.): return lambda T, g: (P.mat(T, c, -.24), T.tinta(P.C[c][1], abs(np.mod(g['x']/passo+.5, 1)-.5)*passo-w), T.tinta(TINTA, g['d']-1.3))
def pregas(P, c, n=6, borda=None, w=4., tom=1):
    """pano pregueado: faixas de sombra ao comprido"""
    def f(T, g):
        P.mat(T, c, -.24); T.tinta(P.C[c][tom], (np.mod(g['u']*n, 1)-.42)*2*g['h']/n); T.tinta(TINTA, abs(np.mod(g['u']*n+.5, 1)-.5)*2*g['h']/n-.7)
        if borda: e = g['fim']-w; T.tinta(TINTA, e-1.); T.tinta(P.C[borda][0], e)
        T.tinta(TINTA, g['d']-1.2)
    return f
# ---- pano no plano do desenho
class Quadro:
    """(x para fora, linha y, d para tras das costas). xy(T) devolve o ponto pintado nas medidas do desenho"""
    def __init__(s, M, P, y0=300, y=None): r = P.R.r; s.k = r**.8; s.y = P.R.f(0, 330, 0, True)[1] if y is None else y; s.z = P.R.Z(y0); s.y0 = y0
    def __call__(s, x, y, d=0.): return np.array([-x*s.k, s.y+d*s.k, s.z+(s.y0-y)*s.k])
    def xy(s, T): return np.stack([abs(T.P[:, 0])/s.k, s.y0-(T.P[:, 2]-s.z)/s.k], 1)
def arcos(P, f=.2, m=4):
    """beira em meias-luas: entre dois bicos a linha recua f do comprimento, para o lado do centro"""
    P = np.asarray(P, float); o = []; f = np.broadcast_to(f, len(P)-1)
    for a, b, q in zip(P, P[1:], f): d = b-a; n = np.array([d[1], -d[0]]); o += [a+d*t+n*q*4*t*(1-t) for t in np.arange(m)/m]
    return np.array(o+[P[-1]])
def recorte(P, nome, Q, A, B, dep, W, pinta, nv=7, tras=None, liso_=True, dens=1.6):
    """pano entre a beira A e a beira B (B manda no numero de pontos). dep(x, y) = profundidade; pinta(T, X) recebe os pontos nas medidas do desenho"""
    B = np.asarray(B, float); A = linha(np.asarray(A, float), len(B)) if liso_ else np.stack([np.interp(np.linspace(0, 1, len(B)), np.linspace(0, 1, len(A)), np.asarray(A, float)[:, j]) for j in (0, 1)], 1); G_ = np.array([[Q(*(a+(b-a)*v), dep(*(a+(b-a)*v))) for a, b in zip(A, B)] for v in np.linspace(0, 1, nv)]); return tela(P, nome, G_, W, lambda T, g: pinta(T, Q.xy(T), g), tras, dens)
def tela(P, nome, G_, W, pinta, tras=None, dens=1.6, up=None):
    """folha de grade livre: cada face olha para o lado do seu trecho; up = para onde fica a face da frente"""
    G_ = np.asarray(G_, float); N = norma(np.cross(np.gradient(G_, axis=1), np.gradient(G_, axis=0))+1e-9); up = np.array([0, -1., 0]) if up is None else np.asarray(up, float); m = N.reshape(-1, 3).mean(0); N = N*(1 if m@up > 0 else -1); X, N = G_.reshape(-1, 3), N.reshape(-1, 3); return lamina(P, nome, G_, lambda K: N[((np.asarray(K, float)[:, None]-X[None])**2).sum(2).argmin(1)], W, pinta, tras, dens)
# ---- manga larga
def w_manga(M):
    """o pano segue o antebraco, nunca a mao"""
    def f(V):
        o = []
        for w in M.w_braco(V):
            w = dict(w)
            for k in list(w):
                if 'Hand' in k: s = 'Right' if k.startswith('Right') else 'Left'; w[s+'LowerArm'] = w.get(s+'LowerArm', 0)+w.pop(k)
            o.append(w)
        return o
    return f
def sino(M, P, nome, t0, barra_, folga, abre, pinta, tras, nu=25, nv=9, W=None, esp=2.4, ini=180., amp=0., ondas=5):
    """manga aberta em sino. t = 0 no ombro, .5 no cotovelo, 1.16 no pulso; barra_(a) = onde acaba, a = 0 por fora, 90 na frente; folga = [(v, afastamento)]; abre(a) = quanto a boca se afasta. Devolve pecas e sup(a, v, e)"""
    k = P.R.r; g = curva([x for x, _ in folga], [x for _, x in folga])
    def s_(a, v, z=0.): q = a if a <= 180 else a-360; t = t0+(barra_(q)-t0)*v; return braco_(M, t, a, (float(g(v))+abre(q)*v**1.7+amp*np.sin(G(a*ondas))*v**2)*k+z)
    sup = lambda u, v, z: s_((ini+360*u) % 360, v, z); W = W or w_manga(M); q = placa(nome, nome, sup, nu, nv, esp, W, fundo=0., dens=1.5); P.liga(nome, q.V, nv, nu, 1, lambda T, g_: pinta(T, dict(g_, a=(g_['u']*360+ini+180) % 360-180))); return [q, verso(nome+'_v', tras, sup, nu, nv, W, -.6)], s_
# ---- cascos e chapeus
class Cupula:
    """superficie em volta da cabeca: L = [(linha em relacao ao olho, meia largura, frente, tras)]"""
    def __init__(s, M, L, x0=0., d0=0.): s.q = Topo(M); L = np.array(L, float); s.L = L; s.fs = [curva(L[:, 0], L[:, i]) for i in (1, 2, 3)]; s.x0, s.d0 = x0, d0
    def rs(s, dy): dy = float(np.clip(dy, s.L[0, 0], s.L[-1, 0])); return [max(float(f(dy)), .2) for f in s.fs]
    def __call__(s, a, dy, e=0.):
        x, c = np.sin(G(a)), np.cos(G(a)); f = s.q.f; rx, rf, rt = s.rs(dy); ry = rf if c > 0 else rt; p = s.q(s.x0+x*rx, dy, (s.d0-c*ry)*f)
        if e: u, l = s.rs(dy-1.5), s.rs(dy+1.5); n = norma(np.array([x/rx, -c/ry, 0])); p = p+norma(n+UP*(l[0]-u[0])/3)*e*f
        return p
    def pol(s, T): q = s.q; X = (T.P[:, 0]-q.c[0])/q.f-s.x0; Y = -(T.P[:, 1]-q.c[1])/q.f+s.d0; return np.degrees(np.arctan2(X, Y)), (q(0, 0)[2]-T.P[:, 2])/q.k
def casca_c(M, P, L, nome, S, topo, hem, pinta, tras=None, nu=36, nv=11, g=1.6, dens=1.7, esp=4., W=H1, a0=None, a1=None):
    """casco de topo a hem(a). pinta(T, a, dy, falta) onde falta = linhas ate a beira; a0, a1 = casco aberto entre esses rumos. Devolve beira(e)"""
    ab = a0 is not None; an = np.linspace(a0, a1, nu) if ab else np.arange(nu)*360./nu; t_ = topo if callable(topo) else (lambda a: topo); q_ = lambda a: a if a <= 180 else a-360; gr = lambda e: np.array([[S(a, t_(q_(a))+(hem(q_(a))-t_(q_(a)))*v**g, e) for a in an] for v in np.linspace(0, 1, nv)])
    z = np.array([hem(x) for x in np.arange(-180, 181, 3)]); cen = S.q(S.x0, (S.L[0, 0]+S.L[-1, 0])/2, S.d0*S.q.f); perto = lambda s_: (lambda K: (np.asarray(K)-cen)*np.array([1, 1, .35])*s_)
    def pt(T, _): a, dy = S.pol(T); pinta(T, a, dy, np.interp(a, np.arange(-180, 181, 3), z)-dy)
    A = gr(0.); V, F, U = anel(A, fecha=not ab, tampa0=not ab and not callable(topo), fora=None); F, U = orienta(V, F, U, perto(1)); L.append(cola(Peca(nome, nome, 'uniforme', V, F, U, dens), W)); ponto(P, nome, pt)
    if tras: A = gr(-esp); V, F, U = anel(A, fecha=not ab, tampa0=not ab and not callable(topo), fora=None); F, U = orienta(V, F, U, perto(-1)); L.append(cola(Peca(nome+'_v', tras, 'uniforme', V, F, U, .9), W))
    return lambda e=0., n=48, d=0.: np.array([S(a, hem(q_(a))+d, e) for a in (np.linspace(a0, a1, n) if ab else np.arange(n)*360./n)])
def aba_c(M, P, L, nome, dentro, fora, pinta, tras, borda=None, r=4., nu=41, nv=6, sobe=lambda a: 0., W=H1, perfil=1., n0=0., n1=360.):
    """aba de chapeu: dentro(a) e fora(a) = pontos; sobe(a) = barriga para cima; pinta(T, g) com g v = 0 na copa e 1 na ponta"""
    an = np.linspace(n0, n1, nu); G_ = []
    for v in np.linspace(0, 1, nv): G_.append([dentro(a)*(1-v**perfil)+fora(a)*v**perfil+UP*sobe(a)*np.sin(np.pi*v) for a in an])
    L += tela(P, nome, G_, W, lambda T, g: pinta(T, dict(g, a=(g['u']*(n1-n0)+n0+180) % 360-180)), tras, 1.6, UP); C = np.array([fora(a) for a in an]); v = abs(n1-n0) >= 360
    if borda: C = C[:-1] if v else C; f = P.R.r**.5; L.append(cano(nome+'_o', borda, C, r*f, r*f, UP, 7, W, 1.5, volta=v))
def fio_(nome, tipo, pts, r, W, lados=6, m=None, dens=1.5): C = linha(pts, m or max(6, 3*len(pts))); return cano(nome, tipo, C, r, r, norma(np.cross(C[-1]-C[0], [.13, .3, .9]) if abs(norma(C[-1]-C[0])[2]) < .8 else np.array([.2, -1., .1])), lados, W, dens)
def olho_gema(L, nome, c, fr, up, h0, h1, w, W, cor='gema', aro_='ouro', folga=5.):
    """gema em losango com moldura"""
    fr = norma(np.asarray(fr, float)); L += losango(nome+'_m', aro_, np.asarray(c, float), fr, up, h0+folga*1.5, h1+folga*1.5, w+folga, W); L += losango(nome, cor, np.asarray(c, float)+fr*2.6, fr, up, h0, h1, w, W)
# ---- pes
def bico_curvo(M, P, b, L, cor, bola_=None, r=16., alto=1.):
    """bico de bota que sobe e enrola"""
    k = P.R.r; W = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; q = lambda f, y: b.pt(0, b.f+f*k, b.so-y*k); C = [q(46, 20), q(18, 17), q(-8, 14), q(-29, 20*alto), q(-40, 38*alto), q(-34, 55*alto), q(-20, 58*alto), q(-13, 47*alto), q(-20, 39*alto)]; par(L, chifre('bico', cor, C, r*k, W, (1.5, 1.45, 1.1, .8, .60, .46, .36, .28, .14), 18, 10))
    if bola_: par(L, bola('bico_b', bola_, C[-1], 5*k, W, 8))
def coroa_perna(P, M, L, nome, tipo, y0, y1, w, e0, e1, n=6, a0=0., borda=None, larg=(.9, 1., .72, .4, .04), tras=None):
    """folhas em volta da perna: raiz na linha y0, ponta em y1"""
    r = P.R.r; X = []
    for i in range(n):
        a = a0+360/n*i; C = [M.perna(P.R.Y(y0+(y1-y0)*t), a, (e0+(e1-e0)*t**1.5)*r) for t in (0, .33, .66, 1.)]; X += petala(P, f'{nome}{i}', C, w*r, C[1]-M.perna(P.R.Y(y0+(y1-y0)*.33), a+180, 0), M.w_perna, bordo(P, tipo, borda, 3.4) if borda else liso(P, tipo), larg, .24, 6, 5, tras)
    par(L, X)
class Mage(Dobra): pass
