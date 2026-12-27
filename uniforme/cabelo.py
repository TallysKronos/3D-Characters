"""Cabelos em poucas massas. Pontos em pixels da prancha: (x relativo ao meio do rosto na frente, px do perfil, y)."""
import numpy as np
from base import *
G = np.radians
class Cabelo:
    def __init__(s, cab):
        s.K = cab; s.C = cab.C; s.D = cab.D; s.pecas = cab.pecas; s.n = 0; s.c = np.array([s.K.X0, s.C.yy(s.D['rosto'][5][5]), s.C.zy(s.D['rosto'][5][0])]); s.ossos(); getattr(s, s.D['nome'])()
    def H(s, p): p = np.asarray(p, float); return np.stack([p[..., 0]+s.K.X0, s.C.yy(p[..., 1]), s.C.zy(p[..., 2])], -1)
    def ossos(s):
        J = s.C.J; R = s.D['rosto']; h = lambda x, p, y: s.H((x, p, y)); y = R[4][0]; w = R[4][3]
        for n, p in (('HairFringe', h(0, R[3][1]+4, R[3][0]-2)), ('HairSideLeft', h(w, R[4][5], y)), ('HairSideRight', h(-w, R[4][5], y)), ('HairBack', h(0, R[5][6], y+4)), ('HairTop', h(0, R[4][5], R[1][0]))): J[n] = ('Head', p)
        J['HairSideLeft2'] = ('HairSideLeft', h(w+16, R[4][5]+20, y+44)); J['HairSideRight2'] = ('HairSideRight', h(-w-16, R[4][5]+20, y+44)); J['HairBack2'] = ('HairBack', h(0, R[5][6]+8, y+46))
    def pesos(s, V, t, osso, preso=.35, forca=1., osso2=None):
        W = []
        for q in t: k = float(suave(preso, 1., q))*forca; m = float(suave(.62, 1, q)) if osso2 else 0; W.append(quatro({'Head': 1-k, osso: k*(1-m), **({osso2: k*m} if osso2 else {})}))
        return W
    def mecha(s, P, larg, esp, osso, n=8, cor='cabelo', preso=.35, forca=1., osso2=None, perfil=None, fora=None, giro=0, dens=2.6, lados=6, cru=False):
        """mecha em lente: larga no meio, ponta fina. perfil = largura relativa ao longo do comprimento"""
        C = P if cru else s.H(P); C = linha(C, n); t = np.linspace(0, 1, n); pf = np.interp(t, *zip(*(perfil or [(0, .55), (.25, .95), (.5, 1), (.78, .72), (1, 0)]))); T = norma(np.gradient(C, axis=0)); o = C-s.c if fora is None else np.broadcast_to(np.asarray(fora, float), C.shape); o = norma(o-(o*T).sum(1, keepdims=True)*T); L = np.cross(T, o)
        if giro: a = G(giro); o, L = o*np.cos(a)+L*np.sin(a), L*np.cos(a)-o*np.sin(a)
        sec = [(1, 0), (.45, .95), (-.45, .95), (-1, 0), (-.45, -.55), (.45, -.55)] if lados == 6 else [(np.cos(G(a)), np.sin(G(a))) for a in np.arange(lados)*360/lados]
        Q = np.array([[c+l*x*larg*k+u*y*esp*max(k, 0)**.8 for x, y in sec] for c, l, u, k in zip(C, L, o, pf)]); V, F, U = anel(Q); s.n += 1
        p = Peca(f'mecha{s.n}', cor, 'cabeca', V, F, U, dens, s.pesos(V, np.repeat(t, len(sec)), osso, preso, forca, osso2)); p.cols = len(sec); p.lin = n; s.pecas.append(p); return p
    def casca(s, th, linhas, cor, osso, topo=None, dupla=False, dens=2., t0=.5, forca=.7):
        """casca por angulo: linhas[k](th) -> (raio x, frente/costas px, y) ja em pontos"""
        A = np.array([[l(a) for a in th] for l in linhas]); V, F, U = anel(s.H(A), fecha=False, fora=lambda K: K-s.c); 
        if dupla: V2 = V-norma(V-s.c)*1.2; n = len(V); V = np.vstack([V, V2]); F = F+[[i+n for i in f[::-1]] for f in F]; U = U+[u[::-1] for u in U]
        t = np.repeat(np.linspace(0, 1, len(linhas)), len(th)); t = np.r_[t, t] if dupla else t; s.n += 1; p = Peca(f'casca{s.n}', cor, 'cabeca', V, F, U, dens, s.pesos(V, t, osso, t0, forca)); p.cols = 0; s.pecas.append(p); return p
    def env(s, T): Y = [t[0] for t in T]; return [curva(Y, [t[k] for t in T]) for k in (1, 2, 3)]
    def volta(s, E, meio, a, y, d=0., n=2.1):
        S, C = np.sin(G(a)), np.cos(G(a)); w, f, b = [float(e(y)) for e in E]; x = (w+d)*np.sign(S)*abs(S)**(2/n); p = meio-(meio-f+d)*abs(C)**(2/n) if C > 0 else meio+(b-meio+d)*abs(C)**(2/n); return (x, p, y)
    def massa(s, E, meio, topo, y0, borda, linhas, cor, osso, pontas=(), dentro=9., n=2.1, solta=2.5, forca=0., nome='casca', cola=None, dens=2.2):
        """massa lisa de cabelo com a borda recortada. borda = [(angulo, y, 'p' ponta | 'v' vao)]; pontas = (angulo, y, alcance em graus, alcance em y, (dx, dp, dy)): puxa a propria superficie num espeto, sem peca solta"""
        th = [b[0] for b in borda]; A = np.zeros((len(linhas)+2, len(th), 3)); A[0] = topo; Y = np.zeros(A.shape[:2])
        for c, (g, yb, k) in enumerate(borda):
            for r, t in enumerate(linhas):
                y = y0+(yb-y0)*t; u = float(suave(.55, 1., t)); d = u*(solta if k == 'p' else -1.); q = np.array(s.volta(E, meio, g, y, d, n), float); A[r+1, c] = q if cola is None else cola(g, y, t, q); Y[r+1, c] = y
            A[-1, c] = np.array(s.volta(E, meio, g, yb-5, -dentro, n)) if cola is None else A[-2, c]
        for g, y, ra, ry, v in pontas:
            G2 = np.array(th, float); i, j = min(((i, j) for i in range(1, len(linhas)+1) for j in range(len(th))), key=lambda q: (abs((G2[q[1]]-g+180) % 360-180)/ra)**2+((Y[q]-y)/ry)**2); da = abs((G2-G2[j]+180) % 360-180)/ra; dy = (Y[1:-1]-Y[i, j])/ry; k = np.maximum(1-np.hypot(da[None], np.where(dy > 0, dy*1.0, dy*.8)), 0)**1.35; A[1:-1] += k[..., None]*np.array(v, float)
        A = A if cola is None else A[:-1]; V, F, U = anel(s.H(A), fecha=False, fora=lambda K: K-s.c); t = np.repeat(np.linspace(0, 1, len(A)), len(th)); s.n += 1; p = Peca(f'{nome}{s.n}', cor, 'cabeca', V, F, U, dens, s.pesos(V, t, osso, .5, forca)); p.cols = 0; s.pecas.append(p); return p
    # ---------------------------------------------------------------- masculino
    def masculino(s):
        # raspado escuro: um bloco so, com os espetos puxados da propria superficie
        E = s.env([(108, 42, 580, 658), (125, 50, 575, 666), (145, 54, 575, 669), (165, 54, 575, 671), (185, 51.5, 575, 666), (205, 47, 575, 657), (222, 41, 575, 650), (236, 31, 575, 641), (249, 22, 575, 636)]); q = lambda a: min(a, 360-a); fim = curva([80, 88, 97, 106, 120, 150, 166, 180], [207, 199, 197, 222, 232, 242, 250, 244])
        def cola(a, y, t, P):                            # encosta na pele na frente da orelha e na barra
            k = max(suave(94, 79, q(a)), suave(.86, 1., t)*.8); xs = s.K.sup(q(a), np.interp(y, [r[0] for r in s.D['rosto']], range(s.K.nl)), -1.2); x, p, y = P; return np.array([x*(1-k)+np.sign(x)*abs(xs[0]-s.K.X0)*k, p*(1-k)+(xs[1]+s.D['sy'])*k, y])
        th = [80, 88, 97, 106, 116, 127, 139, 152, 166, 180]; th += [360-a for a in th[-2::-1]]
        s.massa(E, 617, (0, 612, 112), 112, [(a, float(fim(q(a))), 'v') for a in th], (.05, .14, .23, .32, .41, .50, .59, .68, .78, .89, 1), 'escuro', 'HairBack', forca=.15, cola=cola, pontas=((127, 142, 26, 22, (19, 14, -27)), (117, 172, 24, 20, (22, 14, -26)), (180, 140, 30, 22, (0, 30, -24)), (166, 173, 26, 20, (4, 31, -20)), (180, 205, 28, 19, (0, 32, -15)), (233, 148, 24, 22, (-16, 15, -24)), (244, 178, 24, 20, (-18, 14, -24)), (152, 204, 22, 18, (10, 20, -14)), (205, 168, 24, 20, (-8, 26, -20)), (150, 156, 22, 20, (12, 22, -20))))
        # topo azul: massa com a franja recortada
        E2 = s.env([(74, 20, 598, 636), (80, 32, 582, 651), (89, 42, 569, 661), (102, 50, 557, 669), (118, 54, 550, 673), (136, 55, 547, 669), (152, 52, 549, 657), (164, 48, 551, 650)])
        b = [(-182, 155, 'p'), (-170, 139, 'v'), (-157, 154, 'p'), (-146, 141, 'v'), (-133, 157, 'p'), (-118, 140, 'v'), (-101, 149, 'p'), (-88, 139, 'v'), (-73, 155, 'p'), (-60, 146, 'v'), (-42, 164, 'p'), (-24, 150, 'v'), (3, 165, 'p'), (17, 152, 'v'), (33, 160, 'p'), (47, 147, 'v'), (64, 152, 'p'), (78, 143, 'v'), (98, 154, 'p'), (113, 135, 'v'), (131, 132, 'p'), (146, 122, 'v'), (162, 134, 'v'), (178, 155, 'p')]
        s.massa(E2, 612, (-2, 616, 71), 71.5, b, (.05, .13, .25, .40, .56, .72, .86, 1), 'cabelo', 'HairTop', solta=3.5)
        g = [(0, .85), (.3, 1), (.55, .84), (.8, .44), (1, 0)]
        for P, l, e, o, n in (([(-30, 584, 118), (-34, 580, 97), (-23, 595, 80), (-4, 619, 65)], 25, 9, 'HairTop', 10), ([(-12, 592, 116), (0, 606, 93), (24, 636, 82), (49, 665, 61)], 32, 11, 'HairTop', 11), ([(10, 606, 124), (30, 630, 104), (52, 660, 100), (68, 685, 82)], 27, 10, 'HairTop', 11), ([(24, 604, 138), (44, 624, 129), (60, 648, 128), (73, 665, 115)], 18, 8, 'HairTop', 9), ([(-12, 566, 150), (-20, 554, 136), (-24, 548, 121), (-20, 552, 105)], 13, 6, 'HairFringe', 8), ([(-40, 588, 140), (-49, 590, 128), (-55, 592, 116), (-58, 594, 101)], 12, 6, 'HairFringe', 8), ([(-44, 600, 156), (-55, 602, 150), (-63, 604, 141), (-69, 604, 126)], 11, 6, 'HairFringe', 8), ([(-34, 610, 126), (-50, 630, 121), (-64, 646, 124), (-75, 655, 114)], 18, 7, 'HairTop', 9), ([(-42, 604, 148), (-55, 622, 147), (-66, 636, 149), (-75, 644, 139)], 14, 6, 'HairTop', 8), ([(2, 640, 118), (2, 662, 105), (6, 682, 100), (10, 698, 86)], 27, 9, 'HairTop', 9), ([(-26, 628, 108), (-33, 650, 101), (-38, 670, 99), (-42, 684, 86)], 22, 8, 'HairTop', 9)): s.mecha(P, l, e, o, n, 'lisa', preso=.45, forca=.6, perfil=g)
    # ---------------------------------------------------------------- feminino
    def feminino(s):
        E = s.env([(76, 6, 604, 632), (80, 26, 586, 648), (90, 43, 565, 664), (104, 55, 550, 676), (122, 64, 540, 685), (142, 70, 535, 692), (162, 74, 545, 699), (182, 80, 555, 706), (200, 86, 560, 711), (216, 88, 565, 711), (232, 83, 570, 703), (242, 76, 575, 696)]); m = 616; X = lambda a, y, d=0: s.volta(E, m, a, y, d, 2.0)
        # massa: do topo ate a altura da nuca, na silhueta da prancha; o recorte de baixo e das mechas
        base = curva([0, 40, 62, 74, 86, 100, 180], [97, 103, 130, 156, 184, 208, 214]); th = np.linspace(-180, 180, 31)
        s.casca(th, [lambda a: (6, 616, 77)]+[(lambda t: lambda a: X(a, 79+(float(base(abs(a)))-79)*t, .5-5*suave(.8, 1, t)))(t) for t in (.03, .09, .19, .34, .5, .68, .85, 1)]+[lambda a: X(a, float(base(abs(a)))-3, -20)], 'cabelo', 'HairBack', forca=0)
        # cortina escura da nuca
        s.casca(np.linspace(98, 262, 13), [(lambda y, d: lambda a: X(a, y+(0 if y < 230 else 3*(int(a) % 2)), d))(y, d) for y, d in ((170, -14), (196, -18), (218, -24), (232, -29), (240, -33))], 'escuro', 'HairBack2', dupla=True, t0=.3, forca=.8)
        w = [(0, .12), (.12, .5), (.35, .95), (.62, 1), (.8, .72), (.91, .36), (1, 0)]; w2 = [(0, .72), (.25, 1), (.5, 1), (.72, .74), (.88, .38), (1, 0)]
        def queda(a, yt, l, inc, d=0.):
            """mecha de baixo: sai de dentro da massa e termina em ponta virada"""
            k = 'HairSideLeft' if 60 < a < 130 else 'HairSideRight' if -130 < a < -60 else 'HairBack'; A = [X(a-inc*.8, 158, -4.5), X(a-inc*.6, 176, -1), X(a-inc*.4, 194, 2+d), X(a-inc*.1, 211, 4+d), X(a+inc*.35, 226, 3.5+d), X(a+inc*1.0, yt-3, -1+d), X(a+inc*1.9, yt+3, -7+d)]; s.mecha(A, l, 5.5, k, 11, preso=.25, osso2=k+'2', perfil=w2)
        for a, yt, l, inc, d in ((178, 241, 18, 3, 1), (156, 238, 17, -5, 0), (-158, 240, 17, 5, 0), (136, 241, 16, -5, 2), (-138, 238, 16, 5, 2), (116, 238, 16, -6, 1), (-118, 241, 16, 6, 1), (-99, 238, 15, 6, 3), (98, 230, 14, 7, 3), (-82, 234, 13, 7, 1)): queda(a, yt, l, inc, d)
        # lado direito dela: mecha que desce na frente da orelha
        s.mecha([(-6, 572, 84), (-32, 562, 106), (-46, 566, 134), (-49, 578, 160), (-47, 586, 180), (-38, 588, 198)], 13, 5, 'HairSideRight', 9, preso=.45, forca=.6, perfil=w)
        s.mecha([(-14, 590, 82), (-46, 584, 108), (-62, 592, 140), (-66, 604, 170), (-64, 610, 200), (-54, 612, 226)], 14, 6, 'HairSideRight', 10, preso=.4, osso2='HairSideRight2', perfil=w)
        # lado esquerdo dela: preso pela presilha, passa por cima da orelha e vai para tras
        s.mecha([(16, 574, 88), (34, 562, 112), (48, 572, 140), (57, 598, 158), (68, 636, 172), (84, 672, 190), (92, 692, 210), (84, 696, 226)], 12, 5, 'HairSideLeft', 12, preso=.5, osso2='HairSideLeft2', perfil=w)
        s.mecha([(18, 584, 82), (44, 580, 104), (60, 594, 132), (68, 624, 154), (80, 660, 176), (96, 684, 196), (98, 696, 214), (90, 694, 230)], 13, 5.5, 'HairSideLeft', 12, preso=.5, osso2='HairSideLeft2', perfil=w)
        s.mecha([(14, 600, 78), (44, 608, 96), (63, 624, 126), (72, 654, 152), (84, 684, 178), (92, 706, 200), (90, 714, 218), (80, 708, 233)], 13, 5.5, 'HairSideLeft', 12, preso=.5, osso2='HairSideLeft2', perfil=w)
        # franja, repartida a esquerda dela
        f = [(0, .5), (.3, 1), (.6, .95), (.85, .5), (1, 0)]
        for P, l in (([(13, 592, 78), (-8, 558, 96), (-28, 544, 124), (-36, 543, 148), (-34, 549, 166)], 11), ([(13, 592, 78), (-2, 554, 98), (-18, 540, 124), (-26, 538, 148), (-28, 546, 163)], 10), ([(13, 592, 78), (4, 552, 98), (-6, 538, 122), (-13, 535, 145), (-18, 543, 164)], 10), ([(13, 592, 78), (10, 552, 100), (6, 539, 122), (0, 537, 144), (-7, 545, 165)], 9), ([(13, 592, 78), (15, 556, 100), (14, 545, 116), (11, 542, 134), (4, 546, 152)], 7), ([(13, 592, 78), (22, 558, 104), (30, 553, 124), (38, 558, 144), (44, 570, 163)], 7)): s.mecha(P, l, 5, 'HairFringe', 8, preso=.4, forca=.8, perfil=f)
        # fios soltos
        z = [(0, .4), (.3, 1), (.7, .8), (1, 0)]
        for P, l, o in (([(-60, 640, 122), (-84, 650, 140), (-100, 655, 160), (-103, 656, 172), (-98, 655, 178)], 3.2, 'HairSideRight'), ([(-70, 640, 158), (-92, 648, 174), (-109, 652, 190), (-112, 653, 202), (-106, 652, 214)], 5, 'HairSideRight'), ([(68, 640, 150), (86, 660, 166), (101, 674, 178), (106, 682, 190), (100, 684, 204)], 4.5, 'HairSideLeft'), ([(10, 682, 128), (6, 700, 152), (4, 718, 168), (2, 730, 184), (0, 724, 201)], 5, 'HairBack')): s.mecha(P, l*1.35, 3, o, 11, 'lisa', preso=.2, osso2=o+'2', perfil=z)
        # presilha de trevo na tempora esquerda dela
        c = s.H((64.5, 588, 125)); n = norma([.80, -.56, .24]); t = norma(np.cross([0, 0, 1.], n)); u = np.cross(n, t); 
        k = 30; fi = np.arange(k)*2*np.pi/k; r = np.maximum.reduce([[np.sqrt(max(rr*rr-(d*np.sin(q-a))**2, 0))+d*np.cos(q-a) if np.cos(q-a) > 0 and abs(d*np.sin(q-a)) < rr else 0 for q in fi] for a, d, rr in ((G(98), 7.6, 6.6), (G(212), 7.8, 6.8), (G(345), 7.4, 6.8))]+[np.full(k, 5.)]); r[np.argmin(abs(fi-G(292)))] = 12.5
        B = np.array([[c+t*rr*e*np.cos(q)+u*rr*e*np.sin(q)+n*z for q, rr in zip(fi, r)] for e, z in ((1., -5), (1., 1.4), (.8, 2.6))]); V = np.vstack([B.reshape(-1, 3), [c+n*2.8]]); F = [[m*k+j, m*k+(j+1) % k, m*k+k+(j+1) % k, m*k+k+j] for m in range(2) for j in range(k)]+[[2*k+j, 2*k+(j+1) % k, 3*k] for j in range(k)]; U = [np.array([[(V[i]-c)@t+16, (V[i]-c)@u+16] for i in f]) for f in F]; F, U = orienta(V, F, U, lambda K: K-c); s.pecas.append(Peca('trevo', 'trevo', 'cabeca', V, F, U, 5, [{'Head': 1.} for _ in V]))
    # ---------------------------------------------------------------- robusto
    def robusto(s):
        E = s.env([(80, 15, 612, 658), (84, 30, 597, 674), (92, 44, 584, 686), (102, 53, 578, 692), (116, 58, 574, 698), (132, 60.5, 574, 701), (150, 59, 577, 702), (170, 56, 578, 698), (190, 50, 580, 688)]); m = 638; fim = curva([0, 30, 60, 90, 115, 145, 180], [131, 131, 134, 141, 152, 172, 187]); th = np.linspace(-180, 180, 25); X = lambda a, y, d=0: s.volta(E, m, a, y, d, 2.1); onda = lambda a, t: 1.6*np.sin(G(a)*7+t*5)
        s.casca(th, [lambda a: (0, 636, 79)]+[(lambda t: lambda a: X(a, 81+(float(fim(abs(a)))-81)*t+(1.8*np.sin(G(a)*9) if t == 1 else 0), (onda(a, t) if t < 1 else -4)))(t) for t in (.08, .28, .55, .82, 1)], 'cabelo', 'HairTop', forca=0)
        # gomos: cada cacho e uma almofada achatada em cima da massa
        def gomo(a, y, r, h, gira=0.):
            r *= 1.18; h *= .85
            c = s.H(X(a, y, -1.5)); o = norma(c-s.c+[0, 0, 6]); t = norma(np.cross([0, 0, 1.], o)); u = np.cross(o, t); k = 10; L = []
            for rr, z in ((1, -3), (1.04, h*.35), (.74, h*.85), (.3, h)): L.append([c+t*r*rr*np.cos(q+gira)+u*r*.86*rr*np.sin(q+gira)+o*z for q in np.arange(k)*2*np.pi/k])
            V, F, U = anel(np.array(L), tampa1=True, fora=lambda K: K-(c-o*r)); s.n += 1; p = Peca(f'gomo{s.n}', 'cacho', 'cabeca', V, F, U, 2.6, s.pesos(V, np.full(len(V), .5), 'HairTop', .3, .0)); p.cols = 0; p.centro = c; s.pecas.append(p)
        for a, y, r, h in ((-38, 122, 16, 7), (36, 124, 15, 7), (-70, 130, 16, 7), (68, 130, 16, 7), (-102, 136, 16, 7), (100, 136, 16, 7), (-132, 150, 16, 7), (132, 150, 16, 7), (-160, 166, 15, 6), (160, 166, 15, 6), (180, 142, 18, 7), (-150, 122, 18, 7), (150, 122, 18, 7), (-20, 100, 16, 6), (26, 101, 15, 6), (-80, 104, 17, 6), (84, 105, 17, 6), (180, 106, 19, 6)): gomo(a, y, r, h)
        # pontas em gancho na silhueta: (x, perfil, y) da ponta, lida na prancha, e para onde ela vira
        def gancho(x, p, y, vira, l=9.5, r=1., o='HairTop'):
            c = s.H((x, p, y)); n = norma((c-s.c)*[1, 1, 1]+[0, 0, 4]); v = np.array(dict(cima=(0, 0, 1.), esq=(1., 0, .25), dir=(-1., 0, .25), tras=(0, 1., .3), frente=(0, -1., .3))[vira]); d = norma(v-n*(v@n)); P = [c-n*25*r-d*6*r, c-n*17*r-d*12*r, c-n*8.5*r-d*13.5*r, c-n*1.5*r-d*9.5*r, c+n*1.*r-d*3*r, c+d*3*r]; s.mecha(np.array(P), l*r, l*.75*r, o, 9, 'lisa', preso=.4, forca=.6, perfil=[(0, 1.05), (.35, 1.0), (.6, .72), (.82, .32), (1, 0)], cru=True, fora=np.cross(d, n))
        for x, p, y, v in ((-79, 640, 133, 'cima'), (-70, 672, 156, 'cima'), (-60, 636, 102, 'cima'), (-40, 630, 84, 'cima'), (-8, 634, 78, 'esq'), (26, 632, 85, 'cima'), (48, 638, 98, 'cima'), (70, 640, 121, 'cima'), (72, 670, 148, 'cima'), (8, 583, 91, 'cima'), (0, 603, 80, 'cima'), (-4, 678, 90, 'cima'), (4, 699, 110, 'cima'), (-2, 715, 135, 'cima'), (4, 714, 162, 'cima'), (-26, 662, 80, 'cima'), (30, 664, 82, 'cima'), (-56, 684, 128, 'cima'), (54, 686, 122, 'cima'), (-50, 594, 112, 'cima'), (52, 598, 112, 'cima'), (-46, 690, 164, 'cima'), (46, 692, 160, 'cima')): gancho(x, p, y, v)
        # mecha grande sobre a testa
        s.mecha([(22, 594, 122), (13, 580, 110), (-3, 570, 108), (-15, 564, 120), (-17, 563, 136), (-11, 561, 149), (0, 557, 152), (9, 553, 144)], 10, 8.5, 'HairFringe', 13, preso=.45, forca=.8, perfil=[(0, .8), (.2, 1), (.55, 1.0), (.8, .62), (1, 0)], lados=7, fora=[0, -1, .1])
        s.mecha([(20, 590, 118), (30, 584, 114), (42, 586, 122), (46, 592, 134), (40, 590, 142)], 9, 7, 'HairFringe', 8, preso=.6, forca=.4, perfil=[(0, .8), (.3, 1), (.7, .8), (1, 0)], lados=6, fora=[0, -1, .1])
