"""Pecas dos dez trajes de refs/outras-areas: saia em cone com paineis e petalas, colar de penas nos ombros, bambu com nos, aro das costas, volutas, cauda de pano, chifre liso e a pintura por faixas.
Linhas (y) e larguras (x) na prancha do masculino, como em placas.py. Angulos: 0 = frente, positivo = esquerda da pessoa, 180 = costas."""
from roupa import *
class Gala(Pano):
    """toda cor da tabela vira um tipo de peca liso com o mesmo nome"""
    def __init__(s, M, C):
        super().__init__(M, C)
        for k in C:
            if not hasattr(type(s), 'p_'+k): setattr(s, 'p_'+k, lambda T, k=k: s.mat(T, k, -.2))
    def risco(s, T, d, c, w=2.4, ink=.9, onde=None): ink and T.tinta(TINTA, abs(d)-w-ink, onde); T.tinta(s.C[c][0], abs(d)-w, onde)
    def listra(s, T, A, pts, r, c, onde=None, ponta=(.15, 1., .1), ink=0):
        """como em placas.py, com passo curto: risco fino nao vira fileira de bolinhas"""
        C = linha(pts, 56); k = r*np.interp(np.linspace(0, 1, 56), np.linspace(0, 1, len(ponta)), ponta); d = np.full(len(A), 1e9); [np.minimum(d, np.linalg.norm(A-p, axis=1)-q, out=d) for p, q in zip(C, k)]; s.forma(T, d, c, onde, ink)
    def tira(s, T, A, p, w, c='ouro', o=None, ink=.9): ink and T.linha(A, p, w+ink, TINTA, o); T.linha(A, p, w, s.C[c][0], o)
def espi(c, r0, r1, a0, giro, n=16):
    """espiral de r0 a r1 em volta de c; a0 = rumo de saida em graus (0 = para cima), giro = quanto roda"""
    t = np.linspace(0, 1, n); a = G(a0+giro*t); r = r0+(r1-r0)*t; return np.stack([c[0]+np.sin(a)*r, c[1]-np.cos(a)*r], 1)
# ---- pinturas prontas para pecas com u, v
def liso(P, c):
    """pano de uma cor com um fio de sombra na beira, para uma pena nao sumir na outra"""
    return lambda T, g: (P.mat(T, c, -.24), T.tinta(P.C[c][1], g['d']-1.5))
def bordo(P, dentro, borda, w, mais=None, d=None, ink=1.):
    """pano com beira colorida; mais(T, g) desenha por cima do fundo; d(g) = distancia propria ate a beira"""
    def f(T, g):
        P.mat(T, dentro, -.24); mais and mais(T, g); e = (g['d'] if d is None else d(g))-w; T.tinta(TINTA, e-ink); T.tinta(P.C[borda][0], e)
    return f
def duplo(P, dentro, b1, w1, b2, w2, mais=None):
    def f(T, g): bordo(P, dentro, b2, w1+w2, mais)(T, g); e = g['d']-w1; T.tinta(TINTA, e-.8); T.tinta(P.C[b1][0], e)
    return f
def meio(P, dentro, c, w): return lambda T, g: (P.mat(T, dentro, -.24), T.tinta(P.C[c][0], abs(g['x'])-w*(1-g['v'])))
def ponto(P, nome, f): P.geo[nome] = (f,)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
# ---- saia
class Cone:
    """superficie que os paineis da saia dividem: perfil = [(linha, abertura para os lados, abertura para frente e tras)]. Como todos medem daqui, uma camada nunca cruza a outra"""
    def __init__(s, M, P, perfil): s.M, s.R = M, P.R; s.T = T_(M); L = np.array(perfil, float); s.x = curva(L[:, 0], L[:, 1]); s.z = curva(L[:, 0], L[:, 2])
    def __call__(s, y, a, e=0.):
        q = abs(np.sin(G(a))); k = s.R.r; p = s.T(s.R.Y(y), a, 0); X = float(s.x(y))*k*q**1.15+float(s.z(y))*k*(1-q*q); p1 = s.T(s.R.Y(y), a, 6.); n = (p1-p)*[1, 1, 0]; n = n/max(np.linalg.norm(n), 1e-6); d = norma([np.sin(G(a)), -np.cos(G(a)), 0]); return p+d*X+n*e
def painel(M, P, S, nome, E, D, e0, W, pinta, nu=7, nv=8, esp=2.6, tras='noite', dens=1.7, barra=None):
    """painel da saia: E e D = beiras [(angulo, linha)] de cima para a ponta; e0 = distancia do cone (numero ou funcao de v); barra(u) = quanto a barra desce no meio"""
    f, g = [curva2(linha(x, 14)) for x in (E, D)]; e_ = e0 if callable(e0) else (lambda v: e0); k = P.R.r
    def sup(u, v, e): a0, y0 = f(v); a1, y1 = g(v); return S(y0*(1-u)+y1*u+(barra(u)*v**2 if barra else 0), a0*(1-u)+a1*u, e_(v)*k+e)
    q = placa(nome, nome, sup, nu, nv, esp, W, fundo=0., dens=dens); P.liga(nome, q.V, nv, nu, 1, pinta); o = [q]
    if callable(tras): t = verso(nome+'_v', nome+'_v', sup, nu, nv, W, -.6, 1.2); P.liga(nome+'_v', t.V, nv, nu, 0, tras); o.append(t)
    elif tras: o.append(verso(nome+'_v', tras, sup, nu, nv, W, -.6))
    return o
def gomo(M, P, S, nome, a0, a1, a2, y0, y1, e0, e1, W, pinta, nu=5, nv=7, tras='noite', gordo=.55):
    """petala da saia: raiz de a0 a a1 na linha y0, ponta em a2 na linha y1"""
    m = lambda a, k: a+(a2-a)*k; h = y1-y0; return painel(M, P, S, nome, [(a0, y0), (m(a0, .10), y0+h*.40), (m(a0, 1-gordo), y0+h*.74), (a2-.4, y1)], [(a1, y0), (m(a1, .10), y0+h*.40), (m(a1, 1-gordo), y0+h*.74), (a2+.4, y1)], lambda v: e0+(e1-e0)*v, W, pinta, nu, nv, tras=tras)
def pendente(P, L, S, nome, cor, a0, a1, y0, y1, W, r=5., e=14, borla_=(11, 56), conta='ouro'):
    """cordao que desce por cima da saia, com conta e borla na ponta"""
    k = P.R.r; C = np.array([S(y0+(y1-y0)*t, a0+(a1-a0)*t, (e+3*t)*k) for t in np.linspace(0, 1, 6)]); L.append(cano(nome, cor, C, r*k, r*k, FR, 6, W, 1.5)); p = C[-1]
    if conta: L.append(bola(nome+'_c', conta, p, borla_[0]*.78*k, W, 9)); p = p-UP*10*k
    if borla_: L.extend(borla(nome+'_b', cor, p, borla_[0]*k, borla_[1]*k, W))
    return p
# ---- ombros
def capa_base(M, P, y2=lambda a: 360, larg=lambda a: 1., e0=7.):
    """so a superficie do manto, para apoiar penas e petalas: s(angulo, v, afastamento), v = 0 no pescoco e 1 na linha y2"""
    g = dict(P.geo); _, sm = manto(M, P, '_x', 'noite', 0, 360, lambda a: y2(a if a <= 180 else a-360), {'Chest': 1.}, lambda *k: 0, 'noite', larg=lambda a: larg(a if a <= 180 else a-360), nu=5, nv=3, e0=e0); P.geo.clear(); P.geo.update(g); return lambda a, v, e: sm((a % 360)/360, v, e)
def pena_ombro(P, sm, nome, a, v0, v1, w, e0, e1, W, pinta, da=0., perfil=(.5, .95, 1., .72, .04), nv=7, nu=5, tras=None, curv=.22, sobe=0.):
    """petala apoiada no ombro: sai de (a, v0) e acaba em (a+da, v1), levantando de e0 para e1; sobe = a ponta vira para cima"""
    k = P.R.r; C = [sm(a+da*t, v0+(v1-v0)*t, (e0+(e1-e0)*t**1.5)*k)+UP*sobe*k*t**2.2 for t in (0, .33, .66, 1.)]; m = np.array(sm(a+da*.5, (v0+v1)/2, 30))-np.array(sm(a+da*.5, (v0+v1)/2, 0)); return petala(P, nome, C, w*k, m, W, pinta, perfil, curv, nv, nu, tras)
def leque_ombro(M, P, L, nome, pontas, w, pinta, base=(-24, .30, 15), arco=5., tras=None, perfil=(.45, .85, 1., .74, .04), esc=1.):
    """penas em leque que saem do alto do ombro: pontas = [(para fora, para tras, para cima)] medidas da junta"""
    o = Ombro(M); W = w_ombro(M)
    for i, (x, y, z) in enumerate(pontas): x, y, z = x*esc, y*esc, z*esc; b = np.array([base[0], y*base[1], base[2]+z*.18]); t = np.array([x, y, z]); n = norma([-.25, y*.022-(.55 if abs(y) < 14 else 0), .5]); par(L, petala(P, f'{nome}{i}', [o(*(b+(t-b)*k+np.array([0, 0, 4*arco*k*(1-k)]))) for k in (0, .33, .66, 1.)], (w[i] if hasattr(w, '__len__') else w)*o.k, n, W, pinta[i % len(pinta)] if isinstance(pinta, list) else pinta, perfil, .2, 7, 5, tras))
def w_vestido(M, V, abre=44, passo=4):
    """w_saia espalhado para os lados: vestido fechado, sem abertura na frente, estica entre as pernas em vez de rasgar no meio"""
    c = np.array([0, M.yy(M.D['ym']), 0]); R = []; giros = [(g, 1-abs(g)/(abre+passo)) for g in range(-abre, abre+1, passo)]; soma = sum(k for _, k in giros)   # muitos giros: com poucos a saia dobra em degraus
    for g, k in giros: q = V-c; s, o = np.sin(G(g)), np.cos(G(g)); R.append((k, w_saia(M, c+np.stack([q[:, 0]*o-q[:, 1]*s, q[:, 0]*s+q[:, 1]*o, q[:, 2]], 1))))
    return [mistura(*[(k/soma, r[i]) for k, r in R]) for i in range(len(V))]
def w_capa(M, y0=400, y1=470):
    """pano que nasce no peito e passa do quadril: em cima anda com o peito, embaixo com as abas do casaco"""
    R = Regua(M); a, b = M.zy(R.Y(y0)), M.zy(R.Y(y1)); return lambda V: [mistura((1-k, {'Chest': 1.}), (k, w)) if k > 0 else {'Chest': 1.} for v, w in zip(V, w_saia(M, V)) for k in [float(suave(-a, -b, -v[2]))]]
def cauda(M, P, L, nome, pts, larg, fr, W, pinta, tras=None, nv=12, nu=5, curv=.12, perfil=(.5, .85, 1., .8, .03)):
    """pano comprido que cai das costas ou do ombro: pts = [(x, linha, para tras do meio do corpo)]; faz o par"""
    R = P.R; k = R.r; C = [np.array([-x*k, R.cx+d*k, R.Z(y)]) for x, y, d in pts]; C = linha(C, nv); t = np.linspace(0, 1, nv); T = norma(np.gradient(C, axis=0)); F = np.broadcast_to(np.asarray(fr, float), C.shape); F = norma(F-(F*T).sum(1, keepdims=True)*T); S = np.cross(T, F); q = larg*k/2*np.interp(t, np.linspace(0, 1, len(perfil)), perfil)
    # cada face olha para o lado do seu trecho: com um rumo so, a face que vira de lado nasce ao contrario e fura preto
    perto = lambda K: F[((np.asarray(K, float)[:, None]-C[None])**2).sum(2).argmin(1)]
    A = np.array([[c+s*x*h-f*x*x*h*curv*2 for x in np.linspace(-1, 1, nu)] for c, s, f, h in zip(C, S, F, q)]); X = A.reshape(-1, 3); w = W(A[:, nu//2]); w = [mistura((.25, w[max(i-1, 0)]), (.5, w[i]), (.25, w[min(i+1, nv-1)])) for i in range(nv)]; WX = [w[i//nu] for i in range(nv*nu)]
    # um peso so por fileira, na frente e no verso: com pesos soltos o pano torce e um lado fura o outro
    igual = lambda V: [dict(WX[i]) for i in ((np.asarray(V)[:, None]-X[None])**2).sum(2).argmin(1)]
    par(L, lamina(P, nome, A, perto, igual, pinta, tras, 1.8))
def faixa_saia(M, P, S, nome, A, w, e, W, pinta, nv=14, nu=4, tras='noite'):
    """banda enrolada na saia: A = [(angulo, linha do meio)], w = altura (numero ou lista)"""
    A = np.asarray(A, float); w = np.broadcast_to(np.asarray(w, float), len(A)); return painel(M, P, S, nome, [(a, y-q/2) for (a, y), q in zip(A, w)], [(a, y+q/2) for (a, y), q in zip(A, w)], e, W, pinta, nu, nv, tras=tras)
# ---- tubos
def fitac(nome, tipo, C, w, esp, n, W, lados=8, dens=1.7):
    """tira grossa deitada num plano de normal n (numero ou lista de larguras)"""
    C = np.asarray(C, float); T = norma(np.gradient(C, axis=0)); S = norma(np.cross(T, np.broadcast_to(np.asarray(n, float), C.shape))); return cano(nome, tipo, C, w, esp, S, lados, W, dens)
def plano(c, fr, up):
    """(x, y, z) no plano que olha para fr: y para cima, z para fora"""
    fr = norma(np.asarray(fr, float)); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); c = np.asarray(c, float); return (lambda x, y, z=0.: c+la*x+up*y+fr*z), fr, up, la
def voluta(nome, tipo, c, fr, up, pts, w, esp, W, forma=(.25, .8, 1., .8, .5, .3), m=22, lados=8, z=0.):
    """desenho em relevo no plano: pts = [(x, y)] com y para cima"""
    q, f, _, _ = plano(c, fr, up); L = linha(pts, m); k = w*np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(forma)), forma); return fitac(nome, tipo, [q(x, y, z) for x, y in L], k, np.minimum(esp, k), f, W, lados)
def virgula(nome, tipo, c, fr, up, r, rumo, W, vira=1, esp=8., z=0., cheia=.36):
    """virgula de tomoe: cabeca redonda enrolada e cauda que afina"""
    t = np.linspace(0, 1, 20); a = G(rumo+vira*(330*t)); R = r*np.interp(t, [0, .3, .7, 1], [.40, .60, .84, 1.]); return voluta(nome, tipo, c, fr, up, np.stack([np.sin(a)*R, np.cos(a)*R], 1), r*cheia, esp, W, (.55, .95, 1., .8, .46, .04), 20, 8, z)
def no_(nome, tipo, c, eixo, r, h, W, n=9): return torno(nome, tipo, np.asarray(c, float), eixo, FR if abs(norma(eixo)[1]) < .8 else UP, [(-h, r*.80), (-h*.72, r*1.22), (h*.72, r*1.22), (h, r*.80)], W, n, dens=1.7)
def bambu(nome, tipo, C, r, W, nos, lados=8, h=5., tipo_no=None, dens=1.7):
    """vara com nos: r = raio (numero ou lista) ao longo de C; nos = fracoes do comprimento"""
    C = np.asarray(C, float); m = len(C); k = np.broadcast_to(np.asarray(r, float), m); T = norma(np.gradient(C, axis=0)); o = [cano(nome, tipo, C, k, k, norma(np.cross(T.mean(0)+[.01, .02, 0], [0, 1., 0.1])), lados, W, dens)]
    for i, t in enumerate(nos): x = t*(m-1); j = min(int(x), m-2); f = x-j; o.append(no_(f'{nome}_n{i}', tipo_no or tipo, C[j]*(1-f)+C[j+1]*f, T[j]*(1-f)+T[j+1]*f, k[j]*(1-f)+k[j+1]*f, h, W, lados+1))
    return o
def roda(nome, tipo, c, fr, up, r, ra, W, n=32, a0=0., a1=360.):
    """aro (inteiro ou aberto) no plano que olha para fr"""
    q, f, _, _ = plano(c, fr, up); v = abs(a1-a0) >= 360; an = np.linspace(a0, a1, n, endpoint=not v); C = np.array([q(np.sin(G(a))*r, np.cos(G(a))*r) for a in an]); return cano(nome, tipo, C, ra, ra, f, 8, W, 1.5, volta=v), (lambda a: q(np.sin(G(a))*r, np.cos(G(a))*r)), (lambda a: norma(q(np.cos(G(a)), -np.sin(G(a)))-q(0, 0)))
def chifre(nome, tipo, C, r, W, forma=(.9, 1., .92, .74, .45, .03), m=12, lados=9, dens=1.7): C = linha(C, m); k = r*np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(forma)), forma); return cano(nome, tipo, C, k, k, norma(np.cross(C[-1]-C[0], [0, 1., .1])), lados, W, dens)
def ovo(nome, tipo, c, rx, ry, rz, W, n=12, dens=1.6): p = bola(nome, tipo, [0, 0, 0], 1., W, n); p.V = p.V*[rx, ry, rz]+np.asarray(c, float); p.dens = dens; return p
def guizo(P, nome, c, r, W, tipo='ouro', eixo=UP):
    """guizo com a fenda e o furo na frente"""
    c = np.asarray(c, float)
    def f(T, g): P.p_ouro(T); v = T.P-c; T.tinta(TINTA, np.minimum(np.hypot(v[:, 0], v[:, 2]+.38*r)-.17*r, np.maximum(abs(v[:, 0])-.07*r, abs(v[:, 2]+.62*r)-.30*r)), (T.n[:, 1] < 0)*1.); T.tinta(TINTA, abs(v[:, 2]-.02*r)-.8)
    ponto(P, nome, f); return bola(nome, nome, c, r, W, 14)
def pingente(P, L, nome, p, W, r=1., c1='rosa', c2='branco', n=2, h=24., w=15.):
    """conta dourada e losangos bicolores pendurados em p"""
    p = np.asarray(p, float); L.append(bola(nome+'_c', 'ouro', p, 7.5*r, W, 9)); z = -8.*r
    for i in range(n):
        hh = h*r*(1+.22*i); c = p+UP*(z-hh); L.append(cristal(f'{nome}{i}', f'{nome}{i}', c, UP, [1, 0, 0], hh, -hh, w*r*(1+.15*i), 6*r, W)); ponto(P, f'{nome}{i}', lambda T, g, c=c, hh=hh, ww=w*r*(1+.15*i): (P.mat(T, c2, -.3), T.tinta(P.C[c1][0], np.minimum(-(T.P[:, 0]-c[0])/ww-(T.P[:, 2]-c[2])/hh*.0-.0, 9)*ww+(abs(T.P[:, 2]-c[2])/hh)*ww*.35-ww*.05))); z -= 2*hh+2*r
# ---- cabeca
class Topo:
    """pontos da cabeca: q(x, dy, d): x para a esquerda da pessoa, dy = linhas em relacao ao olho (negativo = acima), d = para tras do centro"""
    def __init__(s, M): s.M = M; D = M.D; s.e = D['olho']['c'][1]; s.t = D['rosto'][0][0]; s.k = (s.e-s.t)/97; s.c = centro(M); s.R = float(max(r[3] for r in D['rosto'])); s.f = s.R/47
    def __call__(s, x, dy, d=0.): return np.array([s.M.cab.X0+x*s.f, s.c[1]+d, s.M.zy(s.e+dy*s.k)])
    def sup(s, a, dy, e=0.): return s.M.cabeca(a, s.M.linha(s.e+dy*s.k), e)
def espelha(M, C): return np.asarray(C, float)*[-1, 1, 1]+np.array([2*M.cab.X0, 0, 0])
def dois(M, L, q):
    """junta a peca da cabeca e o espelho dela, em torno do meio da cabeca (que nao fica no zero)"""
    for p in q if isinstance(q, list) else [q]:
        e = p.espelho(p.nome+'_e'); e.V = e.V+np.array([2*M.cab.X0, 0, 0]); L += [p, e]
def capacho(M, P, B, beira=('ouro', 4.6), dens=1.7):
    from basalto import fechado
    return fechado(M, P, B, beira, dens)
def cabelo_capacho(M, m, B, frente=6., topo=0., atras=62):
    """cabelo dentro de um casco que cobre o alto; a franja e as pontas saem soltas. Quem tem cabelo comprido ou cacheado mantem o volume abaixo da beira, a partir do angulo atras"""
    V, W = cabelo_do_elmo(M, m, concha(M, B, True, 1.6), frente, dict(masculino=1., feminino=1., robusto=1.)); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); V[k, 2] = np.minimum(V[k, 2], M.zy(M.D['rosto'][0][0])-1+topo)
    if M.n != 'masculino':
        c = centro(M); d = m['V'][k]-c; az = abs(np.degrees(np.arctan2(d[:, 0], -d[:, 1]))); y = M.D['sola']-m['V'][k][:, 2]; f = suave(0, 26, y-np.array([float(B[1](a)) for a in az]))*suave(atras-12, atras+6, az); V[k] = V[k]*(1-f[:, None])+m['V'][k]*f[:, None]
        for i, t in zip(k, f): W[i] = mistura((1-float(t), W[i]), (float(t), m['W'][i])) if t > 0 else W[i]
    return V, W
def cachinho(P, L, nome, c, fr, r, W, cor='rosa', traco='roxo', passo=.36, chato=.8, up=UP, n=12):
    """cacho em bola achatada com a espiral desenhada na face que olha para fr"""
    c = np.asarray(c, float); fr = norma(np.asarray(fr, float)); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); p = bola(nome, nome, [0, 0, 0], r, W, n); p.V = p.V-np.outer(p.V@fr, fr)*(1-chato)+c; p.dens = 1.7
    def f(T, g):
        P.mat(T, cor, -.2); v = T.P-c; x, y = v@la/r, v@up/r; q = np.hypot(x, y); d = np.mod(q/passo-np.arctan2(y, x)/2/np.pi, 1); T.tinta(P.C[traco][0], np.maximum(abs(d-.5)*passo*r-.055*r-.6, (q-.80)*r), (v@fr > 0)*1.)
    ponto(P, nome, f); L.append(p)
# ---- corpo comum
def gola_aberta(M, P, nome, h, abre, ab, pinta, tras, W=None, n=25, bico=1.):
    """gola alta que abre para fora, aberta na frente; ab = metade da abertura em graus"""
    r = P.R.r; Q = []; I = []
    for a in np.linspace(ab, 360-ab, n):
        q = min(a, 360-a); p = np.array(M.tronco(M.yt+5, a, 3.)); d = np.array([np.sin(G(a)), -np.cos(G(a)), 0]); hh = h*r*(1-.25*bico*np.exp(-((q-ab)/22)**2)); Q.append([p+UP*hh*v+d*(abre*r*v**1.6-k) for k, vs in ((0, np.linspace(0, 1, 5)), (3.4, np.linspace(1, 0, 5))) for v in vs])
    A = np.array(Q).transpose(1, 0, 2); c = A[0].mean(0); V, F, U = anel(A, fecha=False, fora=None); m = len(A[0]); F, U = orienta(V, F, U, lambda K: (K-c)*[1, 1, 0]*np.where(np.arange(len(K)) < 4*(m-1), 1, -1)[:, None]); bd = A[4]; ponto(P, nome, lambda T, g: pinta(T, np.min([np.linalg.norm(T.P-x*(1-t)-y*t, axis=1) for x, y in zip(bd, bd[1:]) for t in (0, .34, .67)], 0))); W = W or {'Chest': 1.}; return [cola(Peca(nome, nome, 'uniforme', V, F, U, 1.5), W), cano(nome+'_f', tras, bd, 3.2*r, 3.2*r, UP, 6, W, 1.6)]
def tronco_(M, P, g=(9, 26, 15.), beira=True, tipo='pano'):
    L = malha_tronco(M)+gola(M, P, *g, beira)
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else 'camisa' if p.nome == 'tronco' else p.tipo
    return L
def bota_(M, P, y0, sola='sola', pe=1.6, alto=21, cano_=((0, 5.), (.4, 3.8), (1., 4.2)), dy=None, tipo='bota', bico=6, gomo_=0.):
    """bota comum: pe, sola grossa e cano da linha y0 ate o tornozelo. Bota curta traz uma meia escura: a calca do uniforme acaba na linha 824 e, sem ela, a canela some"""
    b = P.bota = Bota(M); L = []; Y0 = P.R.Y(y0); yn = b.yf-8; y0 > 830 and par(L, perna_ate(M, P, 'noite', 808, y0+16, -9. if M.n == 'robusto' else -5., 6, 'meia')); par(L, b.pe('pe', sola, pe)); par(L, [desvira(solado2(b, sola, alto, 4., bico, gomo_))]); par(L, b.cano(tipo, [(Y0+(yn-Y0)*t, e*P.R.r) for t, e in cano_]+[(yn+9, 1.)], dy)); return b, L, Y0, yn
def luva_(M, P, tipo='mao', cor='braco', k0=.10, e0=5., meio_=3.2, dy=None):
    l = Luva(M); L = []; par(L, l.mao(tipo, 1.8)); cor and par(L, l.tubo(cor, k0, e0, dy, 12, meio_)); return l, L, M.g**.5
def perna_ate(M, P, tipo, y0, y1, e=0., n=6, nome='perna_b'):
    """a perna da calca segue por dentro da bota curta"""
    an = np.arange(16)*22.5; V, F, U = anel(np.array([[M.perna(y, a, e) for a in an] for y in np.linspace(P.R.Y(y0), P.R.Y(y1), n)])); return cola(Peca(nome, tipo, 'uniforme', V, F, U, 1.1), M.w_perna)
def lamina_braco(P, l, nome, a, ks, w, W, pinta, perfil=(.3, .8, 1., .7, .04), nv=8, curv=.25):
    """petala presa ao antebraco: ks = [(k, afastamento)], k: 0 no cotovelo, 1 no punho"""
    C = [l.pt(max(k, .0), a, e) if k >= 0 else l.pt(0., a, e)-l.dw*(-k*100) for k, e in ks]; o = norma(l.pt(.3, a, 9)-l.pt(.3, a, 0)); return petala(P, nome, C, w, o, W, pinta, perfil, curv, nv, 5)
