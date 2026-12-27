"""Set Ferruguelra (1000), pelo concept refs/ferruguelra_*.png: elmo com broca e barbatanas, couraca de escamas, ombreiras de laminas, bolsas no quadril, manoplas com alavanca, botas de tratorado com garras.
Escala da argila: 0,96 px da prancha por px do desenho."""
from oficio import *
COR = dict(pano=('553437', '38211F', '6E484A'), elmo=('EE7124', 'B24A16', 'FF9C56'), gola=('553437', '38211F', '6E484A'), ouro=('FAC02E', 'C1801A', 'FFE380'), verde=('6E9A8C', '4F776D', '8DB8A9'), noite=('2B1819', '1E1011', '43292A'))
class Pinta(Tinta):
    LISO = dict(cobre=('elmo', -.10, .93), pano=('pano', -.22), sola=('pano', -.45))
    def __init__(s, M): super().__init__(M, COR)
    def patina(s, T, k=.66, esc=.075):
        """manchas de oxido em poucas ilhas de borda dura"""
        f = .75*ruido(T.P, esc)+.25*ruido(T.P, esc*3.1); T.tinta(COR['verde'][0], (k-f)*22)
    def p_ferrugem(s, T): s.p_cobre(T); s.patina(T, .63)
    def p_membrana(s, T): s.mat(T, 'elmo', -.45); T.tinta(COR['verde'][0], (abs(T.t-.36)-.13-.05*np.sin(T.s*17)-.05*np.sin(T.s*7+T.t*9))*T.ext[1])
    def p_escama(s, T):                                  # beira dourada no recorte, tinta por dentro
        s.mat(T, 'elmo', -.40); s.patina(T, .66, .05); T.tinta(COR['elmo'][1], (T.t-.09-.34*abs(2*T.s-1))*T.ext[1]); w = np.interp(T.t, [0, .24, .5, .69, .9], [.88, 1, .98, .7, .06]); d = np.minimum(T.s, 1-T.s)*T.ext[0]*w*np.interp(T.t, [.5, .7], [1, .72]); T.tinta(TINTA, d-4.); T.tinta(COR['ouro'][0], d-3.); T.tinta(COR['ouro'][1], (.90-T.t)*T.ext[1])
    def p_disco(s, T): s.p_ouro(T); T.tinta(TINTA, np.minimum(abs(T.t-.52), abs(T.t-.36))*T.ext[1]-.8)
    def p_broca(s, T): s.mat(T, 'ouro', -.10, .93)
    def p_dedos(s, T):                                   # manopla: luva de cobre com as juntas marcadas
        s.p_cobre(T); l = s.luva
        for f in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'):
            for q in ('Intermediate', 'Distal'):
                J, d = l[f+q]; r = T.P-J; a = r@d; T.tinta(TINTA, abs(a)-1.0, (np.linalg.norm(r-np.outer(a, d), axis=1) < 9.5)*1.)
def _bordas(M): e = M.D['olho']['c'][1]; k = (e-M.D['rosto'][0][0])/97; return curva([0, 16, 34, 56, 76, 92, 120, 180], [e-74*k, e-66*k, e-62*k, e-58*k, e-50*k, e-46*k, e-46*k, e-50*k]), curva([0, 12, 27, 44, 56, 63, 69, 76, 88, 115, 180], [e-28, e-36, e-42, e-38, e-20, e+12, e+42, e+46, e+38, e+30, e+20])
def capacete(M, P):
    D = M.D; W = {'Head': 1.}; e0 = D['olho']['c'][1]; B = _bordas(M); c, b = B; A, th, f = concha(M, B); L = []; V, F, U = anel(A, fora=None); L.append(cola(Peca('elmo', 'elmo', 'uniforme', V, F, U, 1.5), W))
    for n, g, r, t in (('beira_c', c, 3.6, 'cobre'), ('beira_b', b, 4.8, 'ouro')): C = np.array([f(a, float(g(abs(a))), ELMO-.4) for a in th]); L.append(aro(n, t, C, r*.85, r, fora_de(C), W, 7))
    for i, y in enumerate((-44, -14, 12)): L.append(bola(f'rebite{i}', 'ouro', f(180, e0+y, ELMO+.5), 3.2, W, 6))
    for s in (1, -1): L.append(cano(f'faixa{s}', 'cobre', np.array([f(180-s*13, y, ELMO+.6) for y in np.linspace(e0-46, e0+16, 5)]), 2.2, 2.2, [1, 0, 0], 5, W))
    # broca: cone dentado que sai da testa para a frente e para cima
    ei = norma(np.array([0, -.60, .80])); c0 = f(0, e0-52, ELMO-3); pf = [(-4, 15), (3, 17), (8, 16.5), (10, 12), (15, 11.5)]; z = np.linspace(17, 112, 9)
    for i, h in enumerate(z): r = 12.5*(1-i/9.); pf += [(h, r*.80), (h+5.5, r*1.10+1.2)] if i < 8 else [(h, r*.8), (128, .4)]
    L.append(torno('broca', 'broca', c0, ei, FR, pf, W, 9, dens=2.))
    # barbatana da orelha: disco e quatro varetas em leque para fora e para tras
    R = float(max(r[3] for r in D['rosto'])); o = np.mean([q[0] for q in D['orelha']]); ce = np.array([-(R+ELMO+8), M.yy(o)+2, M.zy(e0-1)]); ex = np.array([-1., .0, 0]); n = norma(np.array([-.80, -.62, 0])); d = np.array([-.60, .80, 0]); par(L, torno('disco', 'ouro', ce, ex, UP, [(-9, 15), (0, 16.5), (5, 16), (7, 13), (6.5, 11.5), (10, 9.5), (11, 3)], W, 14, 1., 2.)); vs = [(100, 62, 14), (116, 26, 8), (99, -9, 2), (67, -38, -6)]; Rs = [linha([ce+ex*3, ce+ex*3+d*x*.5+UP*(z*.5+q), ce+ex*3+d*x+UP*(z+q*.2)], 8) for x, z, q in vs]
    m, _ = leque('barba', 'membrana', Rs, n, W, .30, 6, 5); t = np.linspace(0, 1, 8)
    for i, C in enumerate(Rs): m.append(cano(f'vareta{i}', 'ouro', C, 4.6*np.interp(t, [0, .75, 1], [1, .8, .10]), 4.6*np.interp(t, [0, .75, 1], [1, .8, .10]), n, 6, W, 1.7))
    par(L, m); return L
def cabelo(M, m): return cabelo_do_elmo(M, m, concha(M, _bordas(M)), 2.4, dict(masculino=1., feminino=1.05, robusto=1.05))
def peitoral(M, P):
    L = malha_tronco(M)+gola(M, P, 13, 6, 30., False); g = M.g; yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; W = M.w_tronco; D = M.D
    # escamas: fileiras alternadas, de baixo para cima; cada uma acaba em bico e levanta na ponta
    fl = 6; n = 12; ah = (h+4)/fl
    def escama(i, a0, y0, la):
        pu = (-1., -.55, 0, .55, 1.); larg = (.90, 1., 1.02, .74, .08); G_ = []; q = lambda x, y, e: M.tronco(y, a0+x*la, e)
        for v, w, e in ((0, .9, -.5), (.30, 1.02, 2.2), (.60, 1., 4.2), (.88, .66, 5.6), (1.22, .06, 6.4)): G_.append([q(x*w, y0+ah*1.18*v-(2.5*x*x if v > .3 else 0), e) for x in pu])
        G_.append([q(x*.10, y0+ah*1.18*1.19, 1.) for x in pu]); V, F, U = anel(np.array(G_), fecha=False, fora=lambda K: (K-[0, M.yy(D['ym']), 0])*[1, 1, 0]); return cola(Peca(f'escama{i}', 'escama', 'uniforme', V, F, U, 1.7), W)
    k = 0
    for f_ in range(fl):
        for j in range(n):
            a = (j+.5*(f_ % 2))*360/n
            if f_ < 3 and 60 < a % 180 < 120: continue   # debaixo do braco
            L.append(escama(k, a, yt+3+f_*ah*.93, 360/n*.55)); k += 1
    # gola de armadura e engrenagem
    for s in (1, -1): C = linha([frente(M, s*13, yt+34, 5.), frente(M, s*17, yt+17, 5.), M.tronco(yt+4, s*52, 5.), M.tronco(yt+1, s*92, 5.), M.tronco(yt+2, s*136, 5.), M.tronco(yt+3, s*180, 5.)], 14); L.append(cano(f'colar{s}', 'ouro', C, 5.4, 4.4, UP, 7, W)); C = linha([M.tronco(yt+13, s*46, 3.), M.tronco(yt+12, s*92, 3.), M.tronco(yt+14, s*136, 3.), M.tronco(yt+15, s*180, 3.)], 10); L.append(cano(f'colar_b{s}', 'cobre', C, 9., 4., UP, 7, W))
    c = frente(M, 0, yt+45*h/157, 3.); no = norma(np.array([0, -1, .10])); w = presa(M, c); q = g**.6; L.append(torno('engrenagem', 'disco', c, no, UP, [(-6, 25*q), (4, 27*q), (8, 26*q), (9, 19*q), (6.5, 17.5*q), (10, 16*q), (12.5, 13*q), (13, 3)], w, 20, dens=2.)); up = norma(UP-no*(UP@no)); la = np.cross(up, no)
    for i in range(8): x = G(22.5+45*i); L.append(rebite(f'reb{i}', 'ouro', c+no*8.3+(up*np.cos(x)+la*np.sin(x))*22.5*q, no, 2.8, w))
    # ombreiras: tres laminas em telhado, cada uma com duas costelas douradas que acabam em ponta
    o = M.p('RightUpperArm'); s = dict(masculino=1., feminino=.95, robusto=1.30)[M.n]; WO = {'RightShoulder': .45, 'RightUpperArm': .55}; pt = lambda x, y, z: o+np.array([x*s, y*s, z*s])
    for i, (r, m, p, al) in enumerate((((18, 36, 13), (-34, 50, -12), (-66, 40, -53), 34), ((20, 34, 24), (-34, 47, 14), (-73, 33, -24), 26), ((22, 30, 33), (-30, 38, 37), (-70, 22, 9), 17))):
        F_ = linha([pt(r[0], -r[1], r[2]), pt(m[0], -m[1], m[2]), pt(p[0], -p[1], p[2])], 9); B = F_*[1, -1, 1]+[0, 2*o[1], 0]; t = np.linspace(0, 1, 9); us = np.linspace(0, 1, 9); G_ = [[F_[j]*(1-u)+B[j]*u+np.array([-.45, 0, .89])*al*s*(1-(2*u-1)**2)**.6*(1-.35*v)-np.array([-.8, 0, -.6])*16*s*v**2*np.sin(np.pi*u) for u in us] for j, v in enumerate(t)]
        par(L, folha(f'lamina{i}', 'ferrugem', G_, lambda K: K-pt(-10, 0, -40), WO, 1.4)); r_ = 5.2*s**.5*np.interp(t, [0, .3, .75, 1], [.9, 1, .75, .08])
        for nm, C in (('f', F_), ('t', B)): par(L, cano(f'costela{i}{nm}', 'ouro', C, r_, r_, FR, 7, WO, 1.7))
        par(L, cano(f'raiz{i}', 'ouro', np.array(G_[0]), 4.4, 4.4, [1, 0, 0], 6, WO, 1.5)); par(L, cano(f'fim{i}', 'ouro', np.array(G_[-1]), 2.6, 2.6, [1, 0, 0], 5, WO, 1.5))
    return L+punho(M, 'teal', None)
def calca(M, P):
    D = M.D; g = M.g; L = pernas(M); T = T_(M); yb, y1 = M.yb, M.yb1; ye = max(t[0] for t in D['saia']); hs = (ye-y1)/110; W = lambda V: w_saia(M, V); a = np.arange(26)*360/26
    A = np.array([[T(y, x, e) for x in a] for y, e in ((yb+1, 0), (yb+1, 5.5), (y1-4, 6.5), (y1-4, 0))]); V, F, U = anel(A); L.append(cola(Peca('cinto', 'pano', 'uniforme', V, F, U, 1.4), W)); yc = (yb+y1)/2-1
    q = [frente(M, x, yc+y, 8.5) for x, y in ((-15, -13), (15, -13), (15, 13), (-15, 13))]; L.append(cano('fivela', 'ouro', cheio(q, 2), 3.6, 3.6, FR, 6, W, volta=True)); L.append(cano('pino', 'ouro', np.array([frente(M, x, yc, 9.5) for x in (-15, -4, 6)]), 2.6, 2.6, UP, 5, W))
    for x in (30, 40): par(L, cano(f'passador{x}', 'ouro' if x == 30 else 'pano', np.array([M.tronco(yc+y, -x, 8.) for y in (-14, 0, 14)]), 3.2, 2.6, [1, 0, 0], 5, W))
    # placas do quadril, por fora da saia do casaco
    ya, yz = yb+2, y1+62*hs; pl = lambda u, v, e: T(ya+(yz-ya)*v+6*(u-.5)*0, 57+58*u-4*v+0*u, 7+e+7*v)
    def quad(nome, sup, W, frisos): o = [placa(nome, 'cobre', sup, 8, 6, 3.5, W, fundo=-1., dens=1.6), verso(nome+'_v', 'noite', sup, 8, 6, W, -1.)]; C = [sup(u, v, 3.5) for u, v in [(x, 0) for x in np.linspace(0, 1, 6)]+[(1, x) for x in (.33, .66)]+[(x, 1) for x in np.linspace(1, 0, 6)]+[(0, x) for x in (.66, .33)]]; o.append(cano(nome+'_f', 'ouro', C, 4.8*g**.5, 4.2, fora_de(np.array(C)), 6, W, 1.6, volta=True)); o += [cano(f'{nome}_t{i}', 'ouro', [sup(x, v, 4.) for x in np.linspace(0, 1, 6)], 3.6, 3., UP, 6, W) for i, v in enumerate(frisos)]; return o
    par(L, quad('bolsa', pl, W, (.58,))); par(L, [bola(f'bre{i}', 'ouro', pl(u, v, 4.), 3.4, W, 6) for i, (u, v) in enumerate(((.18, .28), (.82, .28), (.18, .80), (.82, .80)))])
    # coxa e joelho
    e0 = D['olho']['c'][1]; yk = D['juntas']['joelho'][1]; yp = D['perna'][0][0]; k = (yk-yp)/137; C = [(258, yp-24*k), (304, yp-26*k), (338, yp-4*k), (356, yp+24*k), (336, yp+52*k), (292, yp+92*k), (270, yp+106*k), (246, yp+66*k), (228, yp+20*k), (236, yp-10*k)]; par(L, chapa('coxa', 'ferrugem', M.perna, cheio(C, 2), 4.5, M.w_perna, 0., 1.8, 'ouro', 4.2*g**.5, (.93, .66, .33, .03)))
    c = M.perna(yk+1, 350, 2.); n = norma(np.array([-.17, -1, .02])); W2 = {'RightUpperLeg': .5, 'RightLowerLeg': .5}; par(L, piramide('joelho', c, n, 41*g, 41*g, 27*g, W2)); return L
def piramide(nome, c, n, hu, hd, w, W):
    """joelheira em losango lapidado: friso dourado e quatro facetas de cobre"""
    up = norma(UP-n*(UP@n)); la = np.cross(up, n); q = lambda k, z: [c+n*z+up*hu*k, c+n*z+la*w*k, c+n*z-up*hd*k, c+n*z-la*w*k]; V, F, U = anel(np.array([q(1., -10), q(1.02, 2), q(1., 6), q(.82, 8), q(.78, 6.5)]), fora=None); F, U = orienta(V, F, U, lambda K: K-c+n*3); a = cola(Peca(nome+'_m', 'ouro', 'uniforme', V, F, U, 2.), W); V, F, U = anel(np.array([q(.80, 6), q(.02, 17)]), fora=n); return [a, cola(Peca(nome, 'faceta', 'uniforme', V, F, U, 2.4), W)]
Pinta.p_faceta = lambda s, T: s.joia(T)
def _joia(s, T): b, so, br = COR['elmo']; k = np.floor(np.mod(T.s*4, 4)).astype(int); T.tinta(b, T.t*0-9); T.tinta('C9561B', np.where(k == 1, -9., 9.)); T.tinta(so, np.where(k == 2, -9., 9.)); T.tinta(br, np.where(k == 3, -9., 9.))
Pinta.joia = _joia
def luvas(M, P):
    l = Luva(M); g = M.g**.5; L = []; P.luva = {}
    for f in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'):
        J = [M.p(f'Right{f}{q}') for q in ('Proximal', 'Intermediate', 'Distal')]; ds = [norma(J[1]-J[0]), norma(J[2]-J[1]), norma(J[2]-J[1])]; P.luva.update({f+q: (j+d*(9 if q == 'Proximal' else 0), d) for q, j, d in zip(('Proximal', 'Intermediate', 'Distal'), J, ds)})
    par(L, l.mao('dedos', 1.8)); par(L, l.tubo('cobre', .07, 9., None, 12, 4.)); par(L, l.aro('boca', 'ouro', .07, 6.4*g, 5*g, 8.5)); par(L, l.aro('boca2', 'ouro', .30, 4.4*g, 3.6*g, 6.4)); par(L, l.aro('meio', 'ouro', .70, 5.4*g, 4.6*g, 5.)); par(L, l.aro_m('punho', 'cobre', -3, 9*g, 5.4*g, 3.)); par(L, l.aro_m('punho2', 'ouro', 9, 4*g, 4*g, 3.))
    # alavanca do lado de fora
    p = [l.pt(k, 350, e) for k, e in ((-.06, 17), (.48, 15))]; par(L, cano('haste', 'ouro', np.array([p[0], (p[0]+p[1])/2, p[1]]), 4.*g, 4.*g, FR, 7, l.W)); par(L, [bola('bola0', 'ouro', p[0], 7*g, l.W, 8), bola('bola1', 'ouro', p[1], 7*g, l.W, 8), cano('eixo', 'ouro', np.array([p[1], l.pt(.48, 350, 2)]), 4., 4., UP, 6, l.W)]); return L
def botas(M, P):
    b = Bota(M); g = M.g**.5; L = []; yk = M.D['juntas']['joelho'][1]; y0 = yk+30; yn = b.yf-14; par(L, b.pe('cobre', 'sola', 1.6)); par(L, b.solado('sola', 32, 3.5)); par(L, b.cano('cobre', [(y0, 6.5), (y0+28, 5.5), (y0+31, 3.6), (b.y0+6, 3.8), (yn, 3.6)])); an = np.arange(8)*45.+10
    for i, (y, r, e) in enumerate(((y0, 4.4, 7.), (y0+30, 4.2, 5.5), (y0+72, 5.4, 4.4), (y0+122, 5.4, 4.4))): par(L, b.aro(f'aro{i}', 'ouro', y, r*g, r*.85*g, e)); y_ = y0+15 if i == 0 else y; par(L, [rebite(f'reb{i}_{j}', 'ouro', M.perna(y_, a, e+(4 if i else -.4)), M.perna(y_, a, 9.)-M.perna(y_, a, 0.), 3.4, b.W) for j, a in enumerate(an)] if i != 1 else [])
    # correia do peito do pe e garras
    z_ = 9*(M.n == 'robusto'); C = linha([b.pt(-b.w*.93, b.t-24, b.so-50), b.pt(-b.w*.93-z_, b.t-50-z_, b.so-66-z_), b.pt(0, b.t-72-2*z_, b.so-74-z_), b.pt(b.w*.93+z_, b.t-50-z_, b.so-66-z_), b.pt(b.w*.93, b.t-24, b.so-50)], 13); par(L, [bola(f'pino{i}', 'ouro', C[i], 6.5*g, M.c.peso_pe, 8) for i in (0, -1)]); par(L, cano('correia', 'ouro', C, 5.4*g, 4., UP, 7, M.c.peso_pe))
    for i, d in enumerate((-.64, 0, .64)): z = 7*abs(d); par(L, b.garra(f'garra{i}', 'ouro', d*b.w, [(b.f+40+z, b.so-46), (b.f+20+z, b.so-53), (b.f-1+z, b.so-45), (b.f-15+z, b.so-26), (b.f-17+z, b.so-10)], 9.4))
    return L
TEX = dict(calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
