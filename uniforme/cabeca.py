"""Cabeca: superficie (teta, linha) lida da prancha, com aneis de quads em volta dos olhos e da boca, palpebras, cilios, sobrancelhas, boca com interior, orelhas."""
import numpy as np
from base import *
G = np.radians
class Cabeca:
    def __init__(s, C):
        s.C = C; s.D = D = C.D; s.pecas = C.pecas; R = D['rosto']; q = np.arange(len(R)); s.f = [curva(q, [r[k] for r in R]) for k in range(9)]; s.nl = len(R); s.X0 = D['cxh']-D['cx']
        s.uz = np.r_[0, np.cumsum([max(abs(R[i+1][0]-R[i][0]), np.hypot(R[i+1][0]-R[i][0], R[i+1][1]-R[i][1])*(.9 if i < 6 or i > 15 else 1), abs(R[i+1][7]-R[i][7])*.6) for i in range(s.nl-1)])]
        s.rosto(); s.olhos(); s.orelhas()
    def sup(s, th, l, fundo=0.):
        """ponto da pele em (teta graus, linha). teta > 0 = lado esquerdo da pessoa. fundo > 0 entra na cabeca"""
        zf, fy, nz, w, zs, ys, by, zb, pt = [float(f(l)) for f in (s.f[0], s.f[1], s.f[2], s.f[3], s.f[4], s.f[5], s.f[6], s.f[7], s.f[8])]; a = abs(th); S, C = np.sin(G(a)), np.cos(G(a)); x = w*S
        if a <= 90: k = (1-pt)*C+pt*(1-S)**.85; n = 2.05+.70*float(suave(3, 6, l)*(1-suave(10.5, 15, l))); y = ys+(fy-ys)*max(1-S**n, 0)**(1/n); z = zs+(zf-zs)*k; y -= nz*np.exp(-(x/s.D['sigma'])**2)
        else: y = ys-(by-ys)*C; z = zs-(zb-zs)*C
        y += fundo*C if a < 90 else 0; x -= fundo*.6*S
        return np.array([np.sign(th)*x+s.X0, s.C.yy(y), s.C.zy(z)])
    def acha(s, x, y):
        """(teta, linha) do ponto da frente com esse x (relativo ao centro do rosto) e y da prancha"""
        l = float(np.interp(y, [r[0] for r in s.D['rosto'][:17]], range(17))); th = 0
        for _ in range(30):
            w = float(s.f[3](l)); th = np.degrees(np.arcsin(np.clip(x/w, -.985, .985))); z = s.D['sola']-s.sup(th, l)[2]; l = float(np.clip(l+(y-z)*.09, 0, 17))
        return th, l
    def frente(s, x, y, solta=0.): th, l = s.acha(x, y); return s.sup(th, l, -solta)
    def uv(s, th, l): return np.array([th*.80*(1 if abs(th) < 75 else 1), np.interp(l, range(s.nl), s.uz)])
    def rosto(s):
        D = s.D; h = D['colunas']; cols = [-a for a in h[:0:-1]]+h[:-1]+[180]; cols = [-180]+[-a for a in h[-2:0:-1]]+h; nc = len(cols); c0 = h.__len__()-1   # indice da coluna 0
        P, TL, F = [], [], []; cab = []; 
        def novo(th, l, fundo=0, uvl=None): P.append(s.sup(th, l, fundo)); TL.append((th, l) if uvl is None else uvl); return len(P)-1
        polo = novo(0, 0); g = {}
        for r in range(1, s.nl):
            for c in range(nc): g[r, c] = novo(cols[c], r)
        for c in range(nc-1): F.append([polo, g[1, c], g[1, c+1]])
        eo = [(6, 10, c0+2, c0+7), (6, 10, c0-7, c0-2)]; mo = (12, 14, c0-4, c0+4); fora = lambda r, c: any(a <= r < b and e <= c < d for a, b, e, d in eo+[mo])
        for r in range(1, s.nl-1):
            for c in range(nc-1):
                if not fora(r, c): F.append([g[r, c], g[r, c+1], g[r+1, c+1], g[r+1, c]])
        def per(a, b, e, d): return [g[a, c] for c in range(e, d+1)]+[g[r, d] for r in range(a+1, b+1)]+[g[b, c] for c in range(d-1, e-1, -1)]+[g[r, e] for r in range(b-1, a, -1)]
        def liga(A, B):
            n = len(A)
            for i in range(n): j = (i+1) % n; F.append([A[i], A[j], B[j], B[i]])
        s.morf = {}; mv = lambda n, i, d: s.morf.setdefault(n, {}).__setitem__(i, np.asarray(d, float)+s.morf.get(n, {}).get(i, 0))
        # ---- olhos: retangulo -> aneis -> contorno -> beira para dentro
        o = D['olho']; s.aro = {}
        for k, (a, b, e, d) in zip((1, -1), eo):
            A = per(a, b, e, d); n = len(A); pts = np.array([TL[i] for i in A]); cx, cy = o['c'][0]*k, o['c'][1]; q = []
            pc = np.array([[P[i][0]-s.X0, D['sola']-P[i][2]] for i in A]); mn, mx = pc.min(0), pc.max(0); un = (pc-(mn+mx)/2)/((mx-mn)/2); an = np.arctan2(-un[:, 1], un[:, 0]); ex = 2/o['q']
            ct = np.stack([cx+o['w']*np.sign(np.cos(an))*abs(np.cos(an))**ex, cy-o['h']*np.sign(np.sin(an))*abs(np.sin(an))**ex*np.where(np.sin(an) > 0, 1, .98)], 1)
            fe = cy+o['h']*.80; fecha = lambda x, cx=cx, fe=fe: fe+3.2*(1-((x-cx)/o['w'])**2)*.9-1.2   # linha do olho fechado, curva para baixo
            nm = 'eyeBlink'+('Left' if k > 0 else 'Right'); An = [A]
            for t, f in ((.55, 0), (1., 0)):
                L = []
                for i in range(n):
                    x, y = pc[i]*(1-t)+ct[i]*t; th, l = s.acha(x, y); j = novo(th, l, f); L.append(j); up = np.sin(an[i]); yy = y+(fecha(x)-y)*(1 if t == 1 else .45 if up > 0 else .15); mv(nm, j, s.frente(x, yy, .5 if t == 1 else 0)-P[j]) if (t == 1 or up > .1) else 0
                    q_ = 1. if t == 1 else .5; lb_ = 'Left' if k > 0 else 'Right'; mv('eyeSquint'+lb_, j, s.frente(x, y+q_*(-.42*o['h']*max(-up, 0) if up < 0 else .20*o['h']*up))-P[j]); mv('eyeWide'+lb_, j, s.frente(x, y-q_*(.15*o['h']*max(up, 0)-.05*o['h']*max(-up, 0)))-P[j])
                liga(An[-1], L); An.append(L)
            L = []
            for j in An[-1]:
                v = P[j]; i = An[-1].index(j); x, y = ct[i]; x, y = cx+(x-cx)*1.02, cy+(y-cy)*1.02; th, l = s.acha(x, y); m = novo(th, l, 2.6, TL[j]); L.append(m); [mv(n_, m, s.morf[n_].get(j, np.zeros(3))*1.) for n_ in (nm, nm.replace('Blink', 'Squint'), nm.replace('Blink', 'Wide'))]
            liga(An[-1], L); s.sem = getattr(s, 'sem', [])+An[-2]+An[-1]+L; s.aro[k] = dict(ct=ct, an=an, fecha=fecha, cx=cx, cy=cy, idx=An[-1])
        # ---- boca: retangulo -> anel -> labio, com o interior atras
        A = per(*mo); n = len(A); pc = np.array([[P[i][0]-s.X0, D['sola']-P[i][2]] for i in A]); m, my, ar = D['boca']; s.linhaboca = lambda x: my-ar*(np.clip(abs(x)/m, 0, 1.3)**2)*.8+ar*.35
        ul = np.array([(-1+2*i/8)*.94 for i in range(9)]+[1.]+[(1-2*i/8)*.94 for i in range(9)]+[-1.]); cima = np.array([1.]*9+[0]+[-1.]*9+[0]); lab = np.stack([ul*m, s.linhaboca(ul*m)-cima*.03], 1); An = [A]   # folga minima: a solda nao pode juntar os dois labios
        def abre(x, up, y, forca):
            """boca aberta: o labio de cima quase nao sobe, o de baixo desce com o queixo"""
            return forca*np.sqrt(max(1-(x/m)**2, 0))**.8*(-.16 if up > 0 else 1.)
        def mexe(j, xr, y, up, peso, borda):
            x = float(np.clip(xr, -m, m)); p = P[j]; H = m*1.02 if m < 16 else m*.72
            mv('jawOpen', j, (s.frente(xr*(.97 if borda else 1), y+abre(x, up, y, H)*peso)-p)); sx = np.sign(x)*(1.4+.1*m)*(abs(x)/m)**1.5; sy_ = -(abs(x)/m)**2*2.6; mv('mouthFunnel', j, s.frente(xr*(1-.42*peso), y+abre(x, up, y, m*.62)*peso)-p)
            for nm, sd in (('mouthSmileLeft', 1), ('mouthSmileRight', -1)):
                if x*sd > 0: mv(nm, j, (s.frente(xr+sx*peso, y+sy_*peso)-p))
        HM = m*1.02 if m < 16 else m*.72; ABRE = dict(fala_A=(.92, .96, 0), fala_E=(.50, 1.12, 0), fala_I=(.27, 1.20, 0), fala_O=(.74, .64, 1.), fala_U=(.36, .46, 1.8)); s.ABRE, s.HM = ABRE, HM
        def mais(x, xr, up):
            """controles que o jogo usa alem dos basicos: nome -> (lado, desce, para a frente), em pixels da prancha"""
            u = x/m; U = abs(u); sg = np.sign(x); c = max(1-u*u, 0)**.4; o = {}
            for nm, (h, w, f) in ABRE.items(): o[nm] = (xr*(w-1), c*h*HM*(-.16 if up > 0 else 1.), f)
            for l, sd in (('Left', 1), ('Right', -1)):
                k = max(u*sd, 0); d = .5+.5*np.clip(u*sd*1.6, -1, 1)
                o['mouthFrown'+l] = (0, (.30*m+.9*s.D['boca'][2])*k**1.6, 0); o['mouthDimple'+l] = (sd*.12*m*k, -.07*m*k*k, -.6*k); o['mouthStretch'+l] = (sd*.22*m*k**1.5, .10*m*k*k, 0); o['mouthPress'+l] = (-sd*.05*m*k, .07*m*k, -.4*k)
                o['mouthLowerDown'+l] = (0, c*.34*m*d*(up < 0), 0); o['mouthUpperUp'+l] = (0, -c*.24*m*d*(up > 0), 0)
            o['mouthClose'] = (0, -c*HM*(-.16 if up > 0 else 1.), 0); o['mouthPucker'] = (-xr*.50, c*.05*m*(-1 if up > 0 else 1), 2.); o['mouthLeft'] = (.30*m, 0, 0); o['mouthRight'] = (-.30*m, 0, 0)
            o['mouthRollLower'] = (0, -.05*m*c*(up < 0), -1.*(up < 0)); o['mouthRollUpper'] = (0, .05*m*c*(up > 0), -1.*(up > 0)); o['mouthShrugLower'] = (0, -.13*m*c, .6*c); o['mouthShrugUpper'] = (0, -.09*m*c, .6*c)
            b = 1. if up < 0 else .35; o['jawLeft'] = (.22*m*b, 0, 0); o['jawRight'] = (-.22*m*b, 0, 0); o['jawForward'] = (0, 0, 2.2*b); return o
        for t in (.5, 1.):
            L = []
            for i in range(n):
                x, y = pc[i]*(1-t)+lab[i]*t; th, l = s.acha(x, y); j = novo(th, l); L.append(j); mexe(j, x, y, cima[i], 1. if t == 1 else .5, t == 1)
                for nm, (dx, dy, f) in mais(float(np.clip(x, -m, m)), x, cima[i]).items(): p_ = 1. if t == 1 else .5; mv(nm, j, s.frente(x+dx*p_, y+dy*p_)-P[j]-[0, f*p_, 0])
            liga(An[-1], L); An.append(L)
        lb = An[-1]
        # queixo desce com a boca
        for (r, c), j in g.items():
            if 13 <= r <= 17 and abs(cols[c]) < 100: k = [.25, .7, .95, 1, .55][r-13]*suave(100, 25, abs(cols[c])); mv('jawOpen', j, [0, 1.2*k, -m*.62*k if m < 16 else -m*.42*k]); mv('mouthFunnel', j, [0, .5*k, -m*.3*k]); [mv(nm, j, [0, 1.1*h*k, -HM*.55*h*k]) for nm, (h, _, _) in ABRE.items()]; mv('jawLeft', j, [.18*m*k, 0, 0]); mv('jawRight', j, [-.18*m*k, 0, 0]); mv('jawForward', j, [0, -2.*k, 0])
        lb0 = s.D['boca'][1]
        for (r, c), j in g.items():                     # bochechas e nariz
            th = cols[c]; y_ = D['sola']-P[j][2]; al = np.exp(-((y_-(lb0-m*.35))/(m*.95))**2); a_ = np.exp(-((abs(th)-52)/22)**2); no = P[j]-np.array([s.X0, 0, P[j][2]])-[0, s.C.yy(D['rosto'][8][5]), 0]; no = no/max(np.linalg.norm(no), 1e-6)
            if al*a_ > .04 and abs(th) < 110: mv('cheekPuff', j, no*3.2*al*a_)
            for l, sd in (('Left', 1), ('Right', -1)):
                if th*sd <= 0: continue
                k = np.exp(-((y_-(D['olho']['c'][1]+D['olho']['h']*1.35))/(D['olho']['h']*.55))**2)*np.exp(-((abs(th)-32)/17)**2)
                if k > .05: mv('cheekSquint'+l, j, [0, -.5*k, 2.2*k])
                k = np.exp(-((y_-(lb0-m*1.05))/(m*.5))**2)*np.exp(-((abs(th)-9)/8)**2)
                if k > .05: mv('noseSneer'+l, j, [0, 0, 1.7*k])
        FI = len(F); prof = [(1.6, 1., .0), (6, .96, 4.0), (11, .7, 4.0)]; BO = [lb]; 
        for f, kx, hh in prof:
            L = []
            for i in range(n):
                x, y = lab[i]; x2 = x*kx; y2 = y-cima[i]*hh*np.sqrt(max(1-(x/m)**2, 0)) if hh else y; th, l = s.acha(x2, y2); j = novo(th, l, f, (400+x2*.9, 6+y2-my)); L.append(j)
                if hh == 0: [mv(nm, j, s.morf[nm][lb[i]]) for nm in list(s.morf) if lb[i] in s.morf[nm]]
                elif cima[i] <= 0: mv('jawOpen', j, [0, 0, -m*.75 if m < 16 else -m*.5]); mv('mouthFunnel', j, [0, 0, -m*.4]); [mv(nm, j, [0, 0, -HM*.72*h_]) for nm, (h_, _, _) in ABRE.items()]
                if hh: mv('mouthLeft', j, [.30*m, 0, 0]); mv('mouthRight', j, [-.30*m, 0, 0])
            BO.append(L); 
        s.lb = lb
        V = np.array(P); UVV = np.array([s.uv(*t) if t[0] < 300 else np.array(t) for t in TL]); 
        U = [[UVV[i] for i in f] for f in F]
        U[:nc-1] = [[(s.uv((cols[c]+cols[c+1])/2, 0)), UVV[g[1, c]], UVV[g[1, c+1]]] for c in range(nc-1)]
        F, U = orienta(V, F, U, lambda K: K-np.array([s.X0, 0, 0])-np.c_[np.zeros(len(K)), np.full(len(K), s.C.yy(s.D['rosto'][8][5])), np.minimum(K[:, 2], s.C.zy(s.D['rosto'][8][0]))])
        W = []; za, zb = s.C.zy(D['rosto'][-2][0]), s.C.zy(D['rosto'][17][0]); hp = s.C.p('Head')
        for v, t in zip(V, TL):
            l = t[1]; k = 1-suave(16.6, 19.2, l) if t[0] < 300 else 1; q = 1-suave(18.4, 20, l) if t[0] < 300 else 1; W.append(quatro({'Head': k, 'Neck': (1-k)*(.35+.65*q), 'Chest': (1-k)*(.65-.65*q)}))
        D_ = {nm: s.denso(len(V), d) for nm, d in s.morf.items()}
        p = Peca('rosto', 'pele', 'cabeca', V, F, U, 5.6, W, D_); p.TL = np.array(TL); p.semC = s.sem+An[-2]+lb; s.pecas.append(p); s.rostoP = p
        # interior da boca: peca propria, escura
        idx = {j: i for i, j in enumerate(sum(BO, []))}; VB = V[list(idx)]; F2, U2 = [], []; flat = lambda j: UVV[j] if TL[j][0] > 300 else np.array([400+(V[j][0]-s.X0)*.9, 6+(D['sola']-V[j][2])-my])
        for A_, B_ in zip(BO[:-1], BO[1:]):
            for i in range(n): j = (i+1) % n; f = [A_[i], A_[j], B_[j], B_[i]]; F2.append([idx[q] for q in f]); U2.append([flat(q) for q in f])
        L = BO[-1]; i, j = 0, n-1; L = L[-1:]+L[:-1]
        while j-i > 2: f = [L[i], L[i+1], L[j-1], L[j]]; F2.append([idx[q] for q in f]); U2.append([flat(q) for q in f]); i += 1; j -= 1
        if j-i == 2: f = [L[i], L[i+1], L[j]]; F2.append([idx[q] for q in f]); U2.append([flat(q) for q in f])
        cB = VB.mean(0); f0 = VB[-n:].mean(0); F2, U2 = orienta(VB, F2, U2, lambda K: np.where((K[:, 1:2] > f0[1]-1.5), [[0, -1., 0]], (cB-K)*[1, 0, 1]))
        s.pecas.append(Peca('boca', 'boca', 'cabeca', VB, F2, U2, 5, [{'Head': 1.} for _ in VB], {nm: s.denso(len(V), d)[list(idx)] for nm, d in s.morf.items() if any(q in idx for q in d)}))
        # dentes de cima e lingua
        def placa(xs, y0, y1, f, tipo, mo=None, arq=0):
            Q = np.array([[s.frente(x, s.linhaboca(x)*.0+my+y+arq*(1-(x/max(abs(np.array(xs))))**2)*(1 if y == y0 else .2), -f+(1.6*(x/m)**2)) for x in xs] for y in (y0, y1)]); V, F, U = anel(Q, fecha=False, fora=[0, -1, 0]); s.pecas.append(Peca(tipo, tipo, 'cabeca', V, F, U, 4, [{'Head': 1.} for _ in V], mo(V) if mo else None))
        xs = np.linspace(-m*.8, m*.8, 7); placa(xs, -3.4, 1.5, 4.0, 'dentes', lambda V: {'jawOpen': np.tile([0, 0, 1.2], (len(V), 1)), 'mouthLeft': np.tile([.3*m, 0, 0], (len(V), 1)), 'mouthRight': np.tile([-.3*m, 0, 0], (len(V), 1)), **{nm: (V-V.mean(0))*[min(w, 1)-1, 0, 0]+[0, 0, .8*h] for nm, (h, w, _) in s.ABRE.items()}}); q = m*.62 if m < 16 else m*.42
        placa(np.linspace(-m*.52, m*.52, 5), -1.8, 6, 5.6, 'lingua', lambda V: {'jawOpen': np.tile([0, 0, -q], (len(V), 1)), 'mouthFunnel': np.tile([0, 0, -q*.55], (len(V), 1)), 'mouthLeft': np.tile([.3*m, 0, 0], (len(V), 1)), 'mouthRight': np.tile([-.3*m, 0, 0], (len(V), 1)), 'tongueOut': np.stack([np.zeros(len(V)), np.where(V[:, 2] < V[:, 2].mean(), -10., -7.), np.where(V[:, 2] < V[:, 2].mean(), -m*.42, -m*.10)], 1), **{nm: (V-V.mean(0))*[min(w, 1)-1, 0, 0]+[0, 0, -s.HM*.6*h] for nm, (h, w, _) in s.ABRE.items()}}, -2.)
    def denso(s, n, d): A = np.zeros((n, 3)); A[list(d)] = np.array(list(d.values())); return A
    # ---------- olho: branco, iris (gira com o osso do olho), cilio e sobrancelha
    def olhos(s):
        D = s.D; o, ir = D['olho'], D['iris']; esq = lambda k: 'Left' if k > 0 else 'Right'
        for k in (1, -1):
            a = s.aro[k]; cx, cy = a['cx'], a['cy']; nm = 'eyeBlink'+esq(k); lado = lambda f: f
            # branco: placa curva atras da abertura
            Q = [[s.frente(cx+o['w']*1.06*u*np.sqrt(max(1-.55*v*v, 0)), cy+o['h']*1.06*v, -2.7) for u in np.linspace(-1, 1, 6)] for v in np.linspace(-1, 1, 5)]; V, F, U = anel(np.array(Q), fecha=False, fora=[0, -1, 0]); s.pecas.append(Peca('branco'+esq(k), 'branco', 'cabeca', V, F, U, 6, [{'Head': 1.} for _ in V]))
            ix, iy = ir['c'][0]*k, ir['c'][1]; an = np.arange(12)*30; Q = [[s.frente(ix+ir['w']*r*np.cos(G(t)), iy-ir['h']*r*np.sin(G(t)), -1.9) for t in an] for r in (1., .5)]; V, F, U = anel(np.array(Q), tampa1=True, fora=[0, -1, 0]); U = [[((V[i][0]-s.X0-ix)*1.+20, (V[i][2]-s.C.zy(iy))*-1.+20) for i in f] for f in F]
            s.pecas.append(Peca('iris'+esq(k), 'iris', 'cabeca', V, F, U, 9, [{esq(k)+'Eye': 1.} for _ in V], {'eyeLook'+d+esq(k): np.array([s.frente(v[0]-s.X0+dx, D['sola']-v[2]+dy, -1.9) for v in V])-V for d, dx, dy in (('Up', 0, -.26*o['h']), ('Down', 0, .24*o['h']), ('In', -k*.34*o['w'], 0), ('Out', k*.30*o['w'], 0))})); c = s.frente(ix, iy); s.C.J[esq(k)+'Eye'] = ('Head', c+[0, 34, 0])
            # cilio: fita em cima do contorno, mais grossa por fora, com rabinho
            up = [i for i in range(len(a['an'])) if np.sin(a['an'][i]) > -.12]; pts = a['ct'][up]; gr = a['an'][up]; gr = np.where(gr < -np.pi/2, gr+2*np.pi, gr); pts = pts[np.argsort(-gr*k)]; q = linha(pts, 11); q[:, 0] = np.clip(q[:, 0], cx-o['w'], cx+o['w']); f = np.linspace(0, 1, 11); fem = D['nome'] == 'feminino'
            esp = np.interp(f, [0, .15, .4, .75, .92, 1], [.9, 1.9, 2.9, 3.3, 2.9, 1.2])*(1.12 if fem else 1.); d = q-[cx, cy+3]; d = norma(d); ext = q+d*esp[:, None]; inte = q-d*.9; mid = (ext+inte)/2
            if fem: ext = np.vstack([ext, ext[-1]+[2.2*k, -1.4]]); inte = np.vstack([inte, ext[-1]+[-.1*k, .8]])
            def fch(p, b): x = p[0]; return s.frente(np.clip(x, cx-o['w']*1.35, cx+o['w']*1.35), a['fecha'](np.clip(x, cx-o['w'], cx+o['w']))+b, 1.0)
            Q = np.array([[s.frente(*p, .9) for p in ext], [s.frente(*p, .9) for p in inte]]); alvo = np.array([[fch(p, -1.1) for p in ext], [fch(p, 1.0) for p in inte]]); V, F, U = anel(Q, fecha=False, fora=[0, -1, 0]); s.pecas.append(Peca('cilio'+esq(k), 'tinta', 'cabeca', V, F, U, 1, [{'Head': 1.} for _ in V], {nm: (alvo-Q).reshape(-1, 3), 'eyeWide'+esq(k): np.array([[s.frente(p[0], p[1]-.15*o['h']*max(0, min(1, (cy-p[1])/o['h'])), .9) for p in E_] for E_ in (ext, inte)]).reshape(-1, 3)-Q.reshape(-1, 3), 'eyeSquint'+esq(k): np.array([[s.frente(p[0], p[1]+.20*o['h']*max(0, min(1, (cy-p[1])/o['h'])), .9) for p in E_] for E_ in (ext, inte)]).reshape(-1, 3)-Q.reshape(-1, 3)}))
            # sobrancelha
            B = np.array(D['sobr']); b = linha(B[:, :2]*[k, 1], 7); e = np.interp(np.linspace(0, 1, 7), np.linspace(0, 1, len(B)), B[:, 2])/2+.35; t = norma(np.gradient(b, axis=0)); nn = np.stack([-t[:, 1], t[:, 0]], 1)*k; nn *= np.sign(nn[:, 1:2]).max() if False else 1; A = b-abs(nn)*[0, 1]*e[:, None]; Z = b+abs(nn)*[0, 1]*e[:, None]; Q = np.array([[s.frente(*p, 1.0) for p in A], [s.frente(*p, 1.0) for p in Z]]); V, F, U = anel(Q, fecha=False, fora=[0, -1, 0]); u = np.linspace(0, 1, 7); de = lambda f: np.array([[s.frente(p[0], p[1]+f(t), 1.0) for p, t in zip(L, u)] for L in (A, Z)]).reshape(-1, 3)-Q.reshape(-1, 3)
            s.pecas.append(Peca('sobr'+esq(k), 'sobr', 'cabeca', V, F, U, 2, [{'Head': 1.} for _ in V], {'browInnerUp': de(lambda t, c=min(max(s.D['sobr'][0][1]-s.D['sobr'][-2][1]+3.5, 5.5), 13.5): -c*(1-t)**1.15+1.6*t), 'browDown'+esq(k): de(lambda t: 4.0*(1-t)+1.*t), 'browOuterUp'+esq(k): de(lambda t: -4.*t-1.)}))
    def orelhas(s):
        D = s.D; E = np.array(D['orelha'], float); n = len(E); x0, x1 = D['orelhax']; c = E.mean(0); ya = E[:, 0].min(); yb = E[:, 0].max()
        def pt(p, e, r=1.): q = c+(p-c)*r; t = (q[0]-ya)/(yb-ya); return [-(x0+(x1-x0)*t**1.0+e)+s.X0, s.C.yy(q[0]), s.C.zy(q[1])]
        L = np.array([[pt(p, -5.5, .8) for p in E], [pt(p, -1.2, 1.0) for p in E], [pt(p, 1.0, .97) for p in E], [pt(p, .9, .80) for p in E], [pt(p, -1.6, .62) for p in E]]); V, F, U = anel(L, tampa0=True, tampa1=True, fora=lambda K: np.stack([K[:, 0]-s.X0+x0+(x1-x0)*(K[:, 1]-s.C.yy(ya))/(yb-ya)-3., (K[:, 1]-s.C.yy(c[0]))*.06, (K[:, 2]-s.C.zy(c[1]))*.06], 1))
        U = [[((V[i][1]-s.C.yy(ya))*1.+(0 if V[i][0] < 0 else 0), s.C.zy(E[:, 1].min())-V[i][2]) for i in f] for f in F]
        s.C.par(Peca('orelha', 'orelha', 'cabeca', V, F, U, 5, [{'Head': 1.} for _ in V]))
