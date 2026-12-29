"""Pecas das dez armaduras de refs/dobracula-e-companhia: placas facetadas, orelhas e focinhos em aneis, capa comprida, velas presas em varas, fitas soltas, dedos e cascos do pe.
Mesmas medidas de gala.py: linhas (y) e larguras (x) da prancha do masculino; angulo 0 = frente, positivo = esquerda da pessoa."""
from gala import *
# ---- pinturas
def vinco(P, c, borda=None, w=4., lado=1, mais=None, d=None):
    """folha dobrada ao meio: um lado na sombra; borda = cor do friso"""
    def f(T, g):
        P.mat(T, c, -.9); T.tinta(P.C[c][1], g['x']*lado); mais and mais(T, g)
        if borda: e = (g['d'] if d is None else d(g))-w; T.tinta(TINTA, e-1.); T.tinta(P.C[borda][0], e)
    return f
def ponta(P, c, c2, k=.7, inc=.0, borda=None, w=3.):
    """folha com a ponta de outra cor; inc = inclinacao da divisa"""
    def f(T, g):
        P.mat(T, c, -.24); P.forma(T, (k-g['v'])*g['L']+inc*g['x'], c2)
        if borda: e = g['d']-w; T.tinta(TINTA, e-.9); T.tinta(P.C[borda][0], e)
        T.tinta(TINTA, g['d']-1.5)                       # folha de lado para a luz nao ganha contorno do jogo: ele vai pintado
    return f
def faixas(P, cores, borda=None, w=3., torce=0.):
    """tiras de cor ao comprido: cores = [(cor, ate onde em u)]"""
    def f(T, g):
        P.mat(T, cores[0][0], -.24); u = g['u']+torce*np.sin(g['v']*4)
        for (c, _), (_, k) in zip(cores[1:], cores): T.tinta(P.C[c][0], (k-u)*2*np.maximum(g['h'], 1))
        if borda: e = g['d']-w; T.tinta(TINTA, e-.9); T.tinta(P.C[borda][0], e)
    return f
# ---- volumes
def aneis(nome, tipo, A, W, dens=1.8, tampa0=True, tampa1=True, c=None):
    A = np.asarray(A, float); V, F, U = anel(A, tampa0=tampa0, tampa1=tampa1, fora=None); m = A.mean(1); m = m if c is None else np.asarray(c, float)[None]; F, U = orienta(V, F, U, lambda K: K-m[((np.asarray(K)[:, None]-m[None])**2).sum(2).argmin(1)]); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def piram(nome, tipo, sup, C, e, h, W, c=None, n=2, friso=None, r=2.6, fundo=-1., dens=1.8, fr=None):
    """placa em piramide: contorno C = [(x, y)], quina no ponto c. sup(x, y, afastamento)"""
    C0 = np.asarray(C, float); c = C0.mean(0) if c is None else np.asarray(c, float); D = cheio(C0, n); f = lambda k, z: [sup(*(c+(p-c)*k), z) for p in D]; A = np.array([f(1., fundo), f(1., e), f(.55, e+h*.45), f(.03, e+h)]); fo = np.array(sup(*c, e+20))-np.array(sup(*c, e)) if fr is None else np.asarray(fr, float); V, F, U = anel(A, tampa1=True, fora=None); m = A[1].mean(0)-norma(fo)*18; F, U = orienta(V, F, U, lambda K: K-m); o = [cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)]
    if friso: X = np.array(f(1., e*.8)); o.append(aro(nome+'_f', friso, X, r, r, fora_de(X), W, 6))
    return o
def no_tronco(P, cs=False): return lambda x, y, z: P.R.f(x, y, z*P.R.r, cs)
def na_perna_(M, P): return lambda a, y, z: M.perna(P.R.Y(y), a, z*P.R.r)
def placa_t(M, P, L, nome, tipo, C, e=4., h=6., c=None, friso='ouro', r=2.4, cs=False, lados=True, W=None, n=2):
    """placa do tronco; lados = faz tambem o espelho"""
    for s in ((1, -1) if lados else (1,)): D = [(x*s, y) for x, y in C]; k = None if c is None else (c[0]*s, c[1]); L += piram(f'{nome}{s}{"t" if cs else ""}', tipo, no_tronco(P, cs), D, e, h, W or M.w_tronco, k, n, friso, r*P.R.r, fr=[0, 1. if cs else -1., 0])
def placa_p(M, P, L, nome, tipo, C, e=5., h=6., c=None, friso='ouro', r=2.6, n=2, W=None): par(L, piram(nome, tipo, na_perna_(M, P), C, e, h, W or M.w_perna, c, n, friso, r*P.R.r))
def joelho_(M, P, L, nome, tipo, C, e=6., h=9., c=(0, 0), friso='ouro', r=3., n=2):
    """joelheira: C em (angulo, linhas a partir do joelho)"""
    yk = M.D['juntas']['joelho'][1]; k = P.R.r; par(L, piram(nome, tipo, lambda a, y, z: M.perna(yk+y*k, a, z*k), C, e, h, M.w_perna, c, n, friso, r*k))
def placa_b(P, l, L, nome, tipo, C, e=5., h=5., c=None, friso='ouro', r=2.4, g=1., n=2):
    """placa do antebraco: C em (angulo, k), k: 0 no cotovelo, 1 no punho; k < 0 passa do cotovelo"""
    z_ = np.linalg.norm(l.J[2]-l.J[1]); par(L, piram(nome, tipo, lambda a, k, z: l.pt(float(np.clip(k, 0, 1)), a, z*g)+l.dw*(min(k, 0)+max(k-1, 0))*z_, C, e, h, l.W, c, n, friso, r*g))
def flor5(P, L, nome, tipo, c, fr, r, W, n=6, up=UP, miolo=None):
    """flor de corda: gomos redondos em volta de um miolo"""
    q, f, _, _ = plano(c, fr, up)
    for i in range(n): a = G(360/n*i); L.append(bola(f'{nome}{i}', tipo, q(np.sin(a)*r*.62, np.cos(a)*r*.62, 0), r*.40, W, 7))
    L.append(bola(nome+'m', miolo or tipo, q(0, 0, r*.18), r*.36, W, 7))
def corda_(nome, tipo, pts, r, W, m=10, lados=6): C = linha(pts, m); return cano(nome, tipo, C, r, r, norma(np.cross(C[-1]-C[0], [.1, .9, .3])), lados, W, 1.6)
def vela(P, nome, a, b, c, d, W, pinta, incha=0., n=(0, -1, 0), tras=None, nu=6, nv=6, vale=0.):
    """pano esticado entre quatro cantos (a-b em cima, d-c embaixo); vale = quanto a beira de baixo recua"""
    a, b, c, d = [np.asarray(x, float) for x in (a, b, c, d)]; n = np.asarray(n, float); G_ = [[(a*(1-u)+b*u)*(1-w)+(d*(1-u)+c*u)*w+n*incha*np.sin(np.pi*u)*np.sin(np.pi*min(w+.1, 1)) for u in np.linspace(0, 1, nu) for w in [v*(1-vale*4*u*(1-u))]] for v in np.linspace(0, 1, nv)]; return lamina(P, nome, G_, n, W, pinta, tras, 1.6)
def fitaf(P, nome, C, w, W, pinta, gira=(0., 0.), fr=(0, -1, .1), nv=22, nu=4, perfil=(1, 1, 1, .8, .5), tras=None):
    """fita solta que torce: gira = angulos no comeco e no fim"""
    C = linha(C, nv); t = np.linspace(0, 1, nv); T = norma(np.gradient(C, axis=0)); F = np.broadcast_to(np.asarray(fr, float), C.shape); F = norma(F-(F*T).sum(1, keepdims=True)*T); S = np.cross(T, F); a = G(np.interp(t, np.linspace(0, 1, len(gira)), gira))[:, None]; S, F = S*np.cos(a)+F*np.sin(a), F*np.cos(a)-S*np.sin(a); q = w/2*np.interp(t, np.linspace(0, 1, len(perfil)), perfil)
    perto = lambda K: F[((np.asarray(K, float)[:, None]-C[None])**2).sum(2).argmin(1)]
    return lamina(P, nome, [[c+s*x*h for x in np.linspace(-1, 1, nu)] for c, s, h in zip(C, S, q)], perto, W, pinta, tras, 1.7)
# ---- capa comprida
def capa_longa(M, P, nome, barra, pinta, tras, larg=((300, 54), (340, 84), (430, 100), (560, 140), (720, 174), (900, 214)), prof=((300, 8), (360, 18), (460, 44), (560, 66), (700, 78), (900, 100)), frente=((300, 26), (360, 28), (460, 44), (620, 72), (900, 100)), y0=304, ondas=3.5, amp=9., nu=25, nv=13, W=None, esp=2.6):
    """capa presa nas costas, atras dos bracos. barra(s) = linha da barra em s de -1 (direita da pessoa) a 1; frente = quanto as beiras vem para a frente"""
    R = P.R; k = R.r; tr = R.f(0, 330, 0, True)[1]; fx, fp, ff = [curva([p[0] for p in q], [p[1] for p in q]) for q in (larg, prof, frente)]; kx = lambda y: float(np.interp(y, [300, 460, 900], [float(R.k(R.Y(310))), float(R.k(R.Y(435))), (1+k)/2]))
    def b_(s, y): a = abs(s); return np.array([s*float(fx(y))*kx(y), tr+(float(fp(y))-float(ff(y))*a**2.4)*k+amp*k*float(suave(360, 700, y))*np.sin(s*np.pi*ondas), R.Z(y)])
    def sup(u, v, e): s = u*2-1; y = y0+(barra(s)-y0)*v; p = b_(s, y); n = norma(np.cross(b_(s, y+4)-b_(s, y-4), b_(s+.02, y)-b_(s-.02, y))); return p+n*np.sign(n[1] or 1)*e
    W = W or w_capa(M, 420, 560); q = placa(nome, nome, sup, nu, nv, esp, W, fundo=0., dens=1.3); P.liga(nome, q.V, nv, nu, 1, pinta); return [q, verso(nome+'_v', tras, sup, nu, nv, W, -.6)], sup
def zigue(pontos):
    """barra em bicos: [(s, linha)] com quinas"""
    q = np.array(pontos, float); return lambda s: float(np.interp(s, q[:, 0], q[:, 1]))
# ---- cabeca
def disco_orelha(M, L, q, perf, tipos, x=55, dy=-2, d=4, W={'Head': 1.}):
    """protetor de orelha redondo: perf = lista de perfis (altura, raio), um por tipo"""
    for s in (1, -1):
        c = q(x*s, dy, d); e = [s, -.18, .04]
        for i, (pf, t) in enumerate(zip(perf, tipos)): L.append(torno(f'disco{i}{s}', t, c, e, UP, [(z*q.f, r*q.f) for z, r in pf], W, 16, dens=1.8))
def rosto_(M, L, q, tipo, C, e=6., friso=None, r=1.8, W={'Head': 1.}, nome='face'):
    """protetor de bochecha: C = [(angulo, linhas a partir do olho)]"""
    for s in (1, -1): L += chapa(f'{nome}{s}', tipo, lambda y, a, z, s=s: q.sup(a*s, y, z), cheio(C, 2), e, W, 1., 1.9, friso, r*q.f, fr=np.array([s, -.4, 0]))
def orelha4(P, nome, base, topo, w, prof, W, pinta, perfil=((0, .72), (.30, 1.), (.62, .62), (1., .02)), fr=(0, -1, .1)):
    """orelha alta em quatro facetas, com o miolo afundado na frente; pinta(T, x, t): x = -1 a 1 na largura, t = altura"""
    base, topo = np.asarray(base, float), np.asarray(topo, float); d = norma(topo-base); H = np.linalg.norm(topo-base); fr = norma(np.asarray(fr, float)-d*(np.asarray(fr, float)@d)); la = np.cross(d, fr); X = ((-1, 0), (-.5, -.10), (0, -.55), (.5, -.10), (1, 0), (.45, -1.05), (0, -1.35), (-.45, -1.05)); f = lambda t: np.array([base+d*H*t+la*x*w*k+fr*z*prof*k for x, z in X for k in [np.interp(t, *zip(*perfil))]]); A = [f(t) for t in (0, .15, .30, .46, .62, .82, 1.)]; pw = lambda t: np.interp(t, *zip(*perfil))*w
    def g(T, _): v = T.P-base; t = v@d/H; pinta(T, (v@la)/np.maximum(pw(t), 1), t, (T.n@fr) > 0, (v@la))
    ponto(P, nome, g); return aneis(nome, nome, A, W)
# ---- pes
def dedos_(M, P, b, L, cor, n=3, r=11.5, abre=25., sobe=34, sai=16, nome='dedo', curto=0.):
    """dedos com garra que cobrem o bico do pe"""
    k = P.R.r; xs = np.linspace(-1, 1, n); w = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]
    for i, x in enumerate(xs): z = 1-.22*abs(x); av = (1-abs(x)*.55); par(L, chifre(f'{nome}{i}', cor, [b.pt(x*abre*.70*k, b.f+(44+curto)*k, b.so-(sobe+8)*k*z), b.pt(x*abre*.92*k, b.f+(22+curto)*k, b.so-(sobe+2)*k*z), b.pt(x*abre*k, b.f+(4-sai*.3*av)*k, b.so-(sobe-8)*k*z), b.pt(x*abre*1.04*k, b.f-(sai*.85*av)*k, b.so-13*k), b.pt(x*abre*1.04*k, b.f-(sai*av+4)*k, b.so-4*k)], r*k*(1 if x == 0 or n % 2 == 0 else .92), w, (.7, 1., 1.05, .8, .22), 9, 9))
def casco_(M, P, b, L, cor, w=17., comp=34., alto=25., sai=10, nome='casco'):
    """casco fendido: dois gomos lado a lado no bico"""
    k = P.R.r; W = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; fr = norma(b.pt(0, b.f, b.so)-b.pt(0, b.t, b.so)); la = np.cross(UP, fr); an = np.arange(14)*360/14
    for s in (1, -1):
        c = b.pt(s*(w*.93)*k, b.f+(comp-sai)*k, b.so); A = []
        for z, e, av in ((0, 1.08, 7), (2, 1.12, 8), (alto*.45, 1., 2), (alto*.8, .80, -5), (alto, .50, -11), (alto*1.06, .12, -14)): A.append([c+fr*(np.cos(G(a))*comp*e*(1 if np.cos(G(a)) > 0 else .7)+av)*k+la*np.sin(G(a))*w*e*k+UP*z*k for a in an])
        par(L, aneis(f'{nome}{s}', cor, A, W, 1.7))
# ---- corpo
def quilha(nome, tipo, C, w, esp, W, n=(1, 0, 0), forma=(1., .95, .8, .5, .04), m=9, lados=8, dens=1.7):
    """barbatana grossa: larga no plano, fina no sentido de n"""
    C = linha(C, m); t = np.linspace(0, 1, m); k = np.interp(t, np.linspace(0, 1, len(forma)), forma); return fitac(nome, tipo, C, w/2*k, esp/2*np.sqrt(k), n, W, lados, dens)
def veste(M, P, nome, pinta, tras, y0, y1, e, ab=8., W=None, nu=25, nv=6, a0=None, a1=None, esp=2.6):
    """casaquinho em volta do tronco, aberto na frente: y1(a) = linha da barra; e = [(v, afastamento)]"""
    R = P.R; f = y1 if callable(y1) else (lambda a: y1); g = curva([p[0] for p in e], [p[1] for p in e]); a0, a1 = ab if a0 is None else a0, 360-ab if a1 is None else a1
    def sup(u, v, z): a = a0+(a1-a0)*u; return M.tronco(R.Y(y0+(f(a if a <= 180 else 360-a)-y0)*v), a, float(g(v))*R.r+z)
    W = W or M.w_tronco; q = placa(nome, nome, sup, nu, nv, esp, W, fundo=0., dens=1.5); P.liga(nome, q.V, nv, nu, 1, pinta); return [q, verso(nome+'_v', tras, sup, nu, nv, W, -.6)], sup
def tubo_b(M, P, nome, tipo, L, W=None, n=16, dens=1.5):
    """manga postica: L = [(t, afastamento)], t: 0 no ombro, 1 no fim da manga"""
    k = P.R.r; return aneis(nome, tipo, [[braco_(M, t, a, e*k) for a in np.arange(n)*360/n] for t, e in L], W or M.w_braco, dens, False, False)
def pelucia(P, L, nome, C, fora, w, h, W, pinta, voltas=2, desce=.5, par_=False, sentido=None):
    """tufos de pelo ao longo de C. fora(p) = rumo para onde os tufos abrem"""
    C = np.asarray(C, float); n = len(C)
    for j in range(voltas):
        for i in range(n-(j % 2)):
            c = C[i] if j % 2 == 0 else (C[i]+C[i+1])/2; d = norma(np.asarray(fora(c), float)); s = norma(d*(.95-.35*j)+(np.asarray(sentido(c), float) if sentido else -UP)*desce*(1+.5*j)); q = petala(P, f'{nome}{j}_{i}', [c-s*h*.35+d*2, c+s*h*.15+d*(5+3*j), c+s*h*.6+d*(5+3*j), c+s*h+d*2], w, d, W, pinta, (.7, 1., .92, .60, .05), .30, 6, 5); par(L, q) if par_ else L.extend(q)
def nuvem(L, nome, tipo, C, r, W, voltas=2, fora=None, par_=False, var=.16):
    """gola de pelo fofo: bolas de tamanhos alternados encostadas umas nas outras"""
    C = np.asarray(C, float); n = len(C)
    for j in range(voltas):
        for i in range(n-(j % 2)):
            c = C[i] if j % 2 == 0 else (C[i]+C[i+1])/2; d = norma(np.asarray(fora(c), float)); k = r*(1+var*(-1)**(i+j))*(1-.12*j); q = ovo(f'{nome}{j}_{i}', tipo, c+d*r*(.10+.55*j)-UP*r*.75*j, k, k*.92, k, W, 9); par(L, q) if par_ else L.append(q)
def mao_(P, l, L, luva, dedo, dorso=None, infl=1.8):
    """luva com os dedos de outra cor: usa a pintura da luva sem dedos"""
    P._mao = (luva, dedo, dorso); par(L, l.mao('mao', infl))
class Dobra(Gala):
    gola_pele = False
    def p_mao(s, T):
        if not hasattr(s, '_mao'): return s.mat(T, 'pano', -.2)
        C = s.C; lu, de, do = s._mao; s.C = {**C, 'luva': C[lu], 'pele': C[de]}; Pano.p_mao(s, T); s.C = C
