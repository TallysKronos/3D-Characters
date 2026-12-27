"""Corpo vestido: casaco, mangas, punhos, maos, calca, joelheiras, botas, cinto, bolsa, gola, dragonas, puxador, oculos. Tudo sai das tabelas de medidas.py."""
import numpy as np
from base import *
G = np.radians
class Corpo:
    def __init__(s, D):
        s.D = D; s.pecas = []; s.zy = lambda y: D['sola']-np.asarray(y, float); s.yy = lambda p: np.asarray(p, float)-D['sy']; s.junta()
        s.casaco(); s.cinto(); s.calca(); s.botas(); s.maos(); s.gola(); s.dragonas(); s.puxador(); s.bolsa()
        s.J['Goggles'] = ('Chest', np.array([0, s.yy(D['gola']['alto'][0][1]-10), s.zy(D['gola']['alto'][0][2]+13)]))   # fixacao dos oculos existe nos tres
        if D['nome'] == 'masculino': s.oculos()
        # barra do casaco: seis cadeias de dois ossos, frente, lados e costas
        y0, y1 = D['cinto']['y'][1]+3, D['saia'][-1][0]; n = 2.3
        for lado, k in (('Left', 1), ('Right', -1)):
            for nome, a in (('Front', 28), ('Side', 90), ('Back', 155)):
                pai = 'Hips'
                for i, t in ((1, 0), (2, .52)): y = y0+(y1-y0)*t; q = np.array(s.secao(*[float(g(y)) for g in s.fT], D['ym'], a, y+s.cai(y, a), n)); s.J[f'{lado}Coat{nome}{i}'] = (pai, q*[k, 1, 1]); pai = f'{lado}Coat{nome}{i}'
    def add(s, p): s.pecas.append(p); return p
    def par(s, p):
        """p e a peca do lado direito da pessoa (x negativo); cria tambem a esquerda"""
        s.add(p); return s.add(p.espelho(p.nome+'_e'))
    # ---------- esqueleto
    def junta(s):
        D, j = s.D, s.D['juntas']; P = lambda x, y, p: np.array([x, s.yy(p), s.zy(y)], float); cor = D['tronco']; f = curva([t[0] for t in cor], [t[2] for t in cor]); b = curva([t[0] for t in cor], [t[3] for t in cor]); meio = lambda y, k=.55: f(y)*(1-k)+b(y)*k
        yc = D['cinto']['y']; yg = D['gola']['pe'][1]; J = {'Root': (None, np.zeros(3))}
        J['Hips'] = ('Root', P(0, (yc[1]+j['quadril'][1])/2, meio(yc[1]))); J['Spine'] = ('Hips', P(0, yc[0]+4, meio(yc[0]))); J['Chest'] = ('Spine', P(0, yc[0]-(yc[0]-yg)*.42, meio(yc[0]-(yc[0]-yg)*.42)))
        R = D['rosto']; J['Neck'] = ('Chest', P(0, yg+2, meio(yg+6, .5))); J['Head'] = ('Neck', P(0, R[17][0]-1, R[18][5]+2))
        for l, k in (('Left', 1), ('Right', -1)):
            q = lambda n: P(k*j[n][0], j[n][1], j[n][2])
            J[l+'Shoulder'] = ('Chest', q('clav')); J[l+'UpperArm'] = (l+'Shoulder', q('ombro')); J[l+'LowerArm'] = (l+'UpperArm', q('cotovelo')); J[l+'Hand'] = (l+'LowerArm', q('punho'))
            J[l+'UpperLeg'] = ('Hips', q('quadril')); J[l+'LowerLeg'] = (l+'UpperLeg', q('joelho')); J[l+'Foot'] = (l+'LowerLeg', q('tornozelo'))
            a = G(D['vira'])*k; d = P(0, j['dedos'][1], j['dedos'][0])-P(0, j['dedos'][1], j['tornozelo'][2]); t = J[l+'Foot'][1]*[1, 1, 0]+[0, 0, s.zy(j['dedos'][1])]; J[l+'Toes'] = (l+'Foot', t+[-d[1]*np.sin(a), d[1]*np.cos(a), 0])
        s.J = J; s.p = lambda n: J[n][1]
    # ---------- casaco: um so tecido, da gola a barra, com o furo do braco costurado na manga
    def casaco(s):
        D = s.D; hem = D['barra']; cin = D['cinto']; T = D['tronco']+[(cin['y'][0]+4, cin['w'][0]-2.5, cin['f'][0]+2.5, cin['t'][0]-2.5), (cin['y'][1]-4, cin['w'][1]-2.5, cin['f'][1]+2.5, cin['t'][1]-2.5)]+D['saia'][1:]; nt = len(D['tronco'])
        s.TH = [0, 4.5, 14, 26, 38, 50, 62, 76, 90, 104, 118, 132, 148, 164, 180]; th = np.array(s.TH+[360-a for a in s.TH[-2::-1]], float); ym = D['ym']
        ys = np.array([t[0] for t in T], float); yb = cin['y']; inc = cin['inc']
        def cai(y, a):
            """quanto cada ponto sobe no desenho: cinto inclinado (barriga) e barra mais curta atras"""
            k = (1-np.cos(G(a)))/2; r = suave(yb[0]-(45 if inc > 5 else 12), yb[0], y)*(1-suave(yb[1], yb[1]+50, y)); m = suave(yb[1]+20, ys[-1], y); return -inc*r*k+m*((hem[0]-ys[-1])*(1-k)+(hem[1]-ys[-1])*k)
        s.cai = cai; s.ombro_linhas = D['ombro']
        P = np.zeros((len(T), len(th), 3)); s.fT = [curva(ys, [t[i] for t in T]) for i in (1, 2, 3)]
        for r, (y, w, f, b) in enumerate(T):
            for c, a in enumerate(th): P[r, c] = s.secao(w, f, b, ym, a, y+cai(y, a), 2.35 if D['nome'] != 'robusto' else 2.25)
        # cava arredondada: os quatro cantos do furo entram para o meio
        a0, a1 = D['ombro']
        for r, dy in ((a0, .55), (a1, -.55)):
            for c, da in ((6, 9), (10, -9), (18, 9), (22, -9)): r2 = r+int(np.sign(dy)); y = ys[r]+(ys[r2]-ys[r])*abs(dy); a = th[c]+da; P[r, c] = s.secao(*[float(g(y)) for g in s.fT], ym, a, y+cai(y, a), 2.35 if D['nome'] != 'robusto' else 2.25)
            for c, da in ((7, 2), (9, -2), (19, 2), (21, -2)): r2 = r+int(np.sign(dy)); y = ys[r]+(ys[r2]-ys[r])*.12; a = th[c]+da; P[r, c] = s.secao(*[float(g(y)) for g in s.fT], ym, a, y+cai(y, a), 2.35 if D['nome'] != 'robusto' else 2.25)
        # as linhas do ombro sobem no meio do corpo: o tecido cai do pescoco para o ombro
        s.anelcasaco = P.copy(); y0, gd, ge = D['fenda']
        for r, y in enumerate(ys):                       # fenda da frente: as duas bordas se afastam ate a barra
            if y > y0: k = (y-y0)/(ys[-1]-y0); P[r, 0, 0] = ge*k; P[r, 1, 0] = max(P[r, 1, 0], ge*k+5); P[r, -1, 0] = -gd*k; P[r, -2, 0] = min(P[r, -2, 0], -gd*k-5); P[r, 0, 1] = P[r, 1, 1]; P[r, -1, 1] = P[r, -2, 1]
        a0, a1 = D['ombro']; C = len(th); furo = lambda r, c: a0 <= r < a1 and (6 <= c < 10 or 18 <= c < 22)
        V, F, U = anel(P, fecha=False, pula=furo)
        W = s.peso_tronco(V, np.repeat(ys, C), np.tile(th, len(T))); s.diagcasaco = F[-1]
        s.add(Peca('casaco', 'casaco', 'uniforme', V, F, U, 2.35, W, grupo='casaco'))
        # forro da saia
        r0 = nt+2; Q = P[r0:].copy(); cx = np.array([0, ym-D['sy'], 0]); 
        for r in range(len(Q)): k = 2.4+.8*(r/(len(Q)-1)); d = Q[r]-cx; d[:, 2] = 0; Q[r] -= norma(d)*k
        L = np.concatenate([P[-1:], Q[::-1]]); V, F, U = anel(L, fecha=False, fora=lambda K: (cx-K)*[1, 1, 0]); W2 = s.peso_tronco(V, np.r_[ys[-1:].repeat(C), np.repeat(ys[r0:][::-1], C)], np.tile(th, len(L)))
        dg = lambda f: np.sign((f[2]//C-f[0]//C)*(f[2] % C-f[0] % C)); alvo = -dg(s.diagcasaco)   # corta os quads do forro na mesma diagonal do casaco: nao se cruzam
        gx = [dg(f) != alvo for f in F]; F = [f[1:]+f[:1] if q else f for f, q in zip(F, gx)]; U = [list(u[1:])+list(u[:1]) if q else u for u, q in zip(U, gx)]
        s.add(Peca('forro', 'forro', 'uniforme', V, F, U, .8, W2, grupo='forro'))
        # manga direita da pessoa: col 18..22 = lado x negativo
        c0, c1 = 18, 22; m = (c0+c1)//2; per = [(a0, c) for c in range(m, c1+1)]+[(r, c1) for r in range(a0+1, a1+1)]+[(a1, c) for c in range(c1-1, c0-1, -1)]+[(r, c0) for r in range(a1-1, a0-1, -1)]+[(a0, c) for c in range(c0+1, m)]
        A = np.array([P[r, c] for r, c in per]); n = len(A); RG = [A]; ang = np.linspace(0, 360, n, endpoint=False); my = D['mangay']; q = len(D['manga'])
        for i, (ox, oy, ix, iy, d) in enumerate(D['manga']):
            RG.append(s.anelmanga(ox, oy, ix, iy, d, my[0]+(my[1]-my[0])*i/(q-1), ang))
        RG = np.array(RG); V, F, U = anel(RG); s.linhas_manga = len(RG); arm = [s.p('RightUpperArm'), s.p('RightLowerArm'), s.p('RightHand')]
        base = s.peso_tronco(A, np.array([ys[r] for r, c in per]), np.array([th[c] for r, c in per])); W = []
        cw = cadeia(V, [arm[0], arm[1], arm[2]], ['RightUpperArm', 'RightLowerArm'], [0, 17, 0])
        for i, v in enumerate(V):
            r = i//n; k = [0, .42, .78, .97][min(r, 3)] if r < 4 else 1; W.append(mistura((1-k, base[i % n]), (k, cw[i])))
        s.par(Peca('manga', 'manga', 'uniforme', V, F, U, 2.1, W, grupo='casaco'))
        # punho dobrado
        (o1, p1, i1, r1), (o2, p2, i2, r2) = D['punho']; d = D['punhod']; e = lambda k, f=0: [o1+(o2-o1)*k-f*(o1-i1), p1+(p2-p1)*k-f*(p1-r1), i1+(i2-i1)*k+f*(o1-i1), r1+(r2-r1)*k+f*(p1-r1)]; ang = np.arange(16)*22.5
        L = [e(.03, .11), e(0, .01), e(.5, 0), e(.98, 0), e(1, .035), e(.72, .10)]; dd = [d*.8, d*.98, d, d, d*.94, d*.8]; Q = np.array([s.anelmanga(*l, x, my[1], ang) for l, x in zip(L, dd)])
        V, F, U = anel(Q); s.par(Peca('punho', 'punho', 'uniforme', V, F, U, 2., [{'RightLowerArm': 1.} for _ in V]))
    def secao(s, w, f, b, ym, a, y, n):
        S, C = np.sin(G(a)), np.cos(G(a)); e = 2/n; x = w*np.sign(S)*abs(S)**e; p = ym+(ym-f if C > 0 else b-ym)*(-np.sign(C))*abs(C)**e; return [x, s.yy(p), s.zy(y)]
    def anelmanga(s, ox, oy, ix, iy, d, py, ang):
        O, I = np.array([-ox, s.zy(oy)]), np.array([-ix, s.zy(iy)]); c, h = (O+I)/2, (O-I)/2; R = []
        for a in ang: q = c+h*np.cos(G(a)); R.append([q[0], s.yy(py)-d*np.sin(G(a)), q[1]])
        return R
    def peso_tronco(s, V, ys, th):
        D = s.D; yb = D['cinto']['y']; zc = [s.p(n)[2] for n in ('Hips', 'Spine', 'Chest', 'Neck')]; W = []; ye = max(t[0] for t in D['saia']); 
        for v, y, a in zip(V, ys, th):
            z = v[2]; k1 = suave(zc[1]-10, zc[1]+16, z); k2 = suave(zc[2]-24, zc[2]+24, z); w = {'Hips': 1-k1, 'Spine': k1*(1-k2), 'Chest': k1*k2}; lado = 'Left' if v[0] > 0 else 'Right'
            if y < D['tronco'][8][0]:                      # perto do ombro, a clavicula puxa o tecido
                k = suave(D['tronco'][1][1]*.75, D['tronco'][3][1], abs(v[0]))*suave(D['tronco'][8][0], D['tronco'][5][0], y); w = mistura((1-.62*k, w), (.62*k, {lado+'Shoulder': 1})); 
                k = suave(38, 0, abs((a if a <= 180 else 360-a)-90))*suave(D['tronco'][8][0], D['tronco'][4][0], y); w = mistura((1-.22*k, w), (.22*k, {lado+'UpperArm': 1}))
            if y > yb[1]-2:                                # saia do casaco: seis cadeias de dois ossos
                t = (y-yb[1])/(ye-yb[1]); q = a if a <= 180 else a-360; C = [(-155, 'CoatBack', 'Right'), (-90, 'CoatSide', 'Right'), (-28, 'CoatFront', 'Right'), (28, 'CoatFront', 'Left'), (90, 'CoatSide', 'Left'), (155, 'CoatBack', 'Left')]; h = suave(0, .3, t); m = suave(.38, .72, t); r = {'Hips': 1-h}
                if y > D['fenda'][0] and abs(q) < 28: par = [(1, 3 if q > 0 or (q == 0 and v[0] >= 0) else 2)]
                elif abs(q) >= 155: x = (q-155 if q > 0 else q+360-155)/50; par = [(1-x, 5), (x, 0)]
                else:
                    i = max(i for i in range(6) if C[i][0] <= q); x = float(suave(0, 1, (q-C[i][0])/(C[i+1][0]-C[i][0]))) if i < 5 else 0; par = [(1-x, i), (x, min(i+1, 5))]
                for x, i in par:
                    for nome, f in ((1, 1-m), (2, m)): b = f'{C[i][2]}{C[i][1]}{nome}'; r[b] = r.get(b, 0)+h*x*f
                w = quatro(r)
            W.append(quatro(w))
        return W
    def frente(s, x, y, solta=0., lado=0):
        """ponto na superficie do casaco com o x e o y da prancha de frente"""
        w, f, b = [g(y) for g in s.fT]; n = 2.35 if s.D['nome'] != 'robusto' else 2.25; S = min(abs(x)/w, .999)**(n/2); a = np.degrees(np.arcsin(S)); 
        P = np.array(s.secao(w, f, b, s.D['ym'], a, y, n)); P[0] *= 1 if x >= 0 else -1; d = np.array([P[0]*.8, P[1]-s.yy(s.D['ym']), 0]); return P+norma(d)*solta
    def cinto(s):
        D = s.D; c = D['cinto']; th = np.arange(28)*360/28; n = 2.35 if D['nome'] != 'robusto' else 2.25; L = []
        for k, e in ((.02, -3.), (0, 1.2), (.5, 1.8), (1, 1.2), (.98, -3.)):
            y = c['y'][0]+(c['y'][1]-c['y'][0])*k; w, f, b = [c[q][0]+(c[q][1]-c[q][0])*k for q in 'wft']; L.append([s.secao(w+e, f-e, b+e, D['ym'], a, y+s.cai(c['y'][0]+(c['y'][1]-c['y'][0])*k, a), n) for a in th])
        V, F, U = anel(np.array(L)); k = .8; s.add(Peca('cinto', 'cinto', 'uniforme', V, F, U, 1.5, [quatro({'Hips': k, 'Spine': 1-k}) for _ in V]))
    # ---------- calca: bacia que se divide em duas pernas
    def calca(s):
        D = s.D; b = D['bacia']; N = 24; th = np.arange(N)*15.; L = []; ym = D['juntas']['quadril'][2]
        for y, w, f, t in b: L.append([s.secao(w, f, t, ym, a, y+s.cai(y, a)*.7, 2.3) for a in th])
        yc = D['cavalo']; p = curva([q[0] for q in D['perna']], [(q[1]-q[2])/2 for q in D['perna']]); L = np.array(L); V, F, U = anel(L)
        W = s.peso_bacia(V); s.add(Peca('bacia', 'calca', 'uniforme', V, F, U, 1., W, grupo='calca'))
        # perna direita: meia volta de tras (180) ate a frente (360) + 3 pontos do cavalo
        top = [L[-1][c % N] for c in range(12, 25)]; A, B = top[-1], top[0]; cav = [A+(B-A)*t+[0, 0, -(yc-b[-1][0])-9*np.sin(np.pi*t)] for t in (.25, .5, .75)]; R0 = np.array(top+cav); n = len(R0); RG = [R0]
        a16 = np.r_[np.linspace(180, 360, 13), [22, 90, 158]]                    # angulo de cada coluna (0 = frente, 270 = fora)
        a16 = np.r_[np.linspace(195, 345, 13), [25, 90, 155]]
        for y, o, i, f, t in D['perna']:
            c, w = -(o+i)/2, (o-i)/2; m = (f+t)/2; RG.append([[c+w*np.sin(G(a)), s.yy(m)-(t-f)/2*np.cos(G(a)), s.zy(y)] for a in a16])
        RG = np.array(RG); V, F, U = anel(RG); J = [s.p('RightUpperLeg'), s.p('RightLowerLeg'), s.p('RightFoot')]; cw = cadeia(V, J, ['RightUpperLeg', 'RightLowerLeg'], [0, 24, 0]); bw = s.peso_bacia(V); W = []
        for i in range(len(V)): r = i//n; k = [0, .72, .95][min(r, 2)] if r < 3 else 1; W.append(mistura((1-k, bw[i]), (k, cw[i])))
        s.par(Peca('perna', 'perna', 'uniforme', V, F, U, 1.45, W, grupo='calca'))
        # joelheira: placa so na frente
        J = D['joelho']; jo = curva([q[0] for q in J], [q[1] for q in J]); ji = curva([q[0] for q in J], [q[2] for q in J]); jy = np.interp(np.linspace(0, 1, 7), [0, 1/3, 2/3, 1], [q[0] for q in J]); LP = D['perna']; fc = [curva([q[0] for q in LP], [q[k] for q in LP]) for k in range(1, 5)]
        lin = lambda q, y: np.interp(y, [z[0] for z in J], [z[q] for z in J]); G2 = []
        for r, y in enumerate(jy):
            o, i, f, t = [g(y) for g in fc]; c, w = -(o+i)/2, (o-i)/2; m = (f+t)/2; x0, x1 = lin(1, y), lin(2, y); t0, t1 = np.arcsin(np.clip([(x0-c-3)/w, (x1-c)/w], -.995, .97)); L = []
            for k, u in enumerate(np.linspace(0, 1, 7)):
                S = np.sin(t0+(t1-t0)*u); borda = r in (0, 6) or k in (0, 6); e = 2.4 if borda else 5.8; q = np.array([c+w*S, s.yy(m)-(t-f)/2*np.sqrt(1-S*S), s.zy(y)]); nrm = norma([S/w, -np.sqrt(1-S*S)/((t-f)/2), 0]); L.append(q+nrm*e)
            G2.append(L)
        V, F, U = anel(np.array(G2), fecha=False, fora=[0, -1, 0]); cw = cadeia(V, [s.p('RightUpperLeg'), s.p('RightLowerLeg'), s.p('RightFoot')], ['RightUpperLeg', 'RightLowerLeg'], [0, 24, 0]); s.par(Peca('joelheira', 'joelheira', 'uniforme', V, F, U, 1.8, cw))
    def peso_bacia(s, V):
        W = []; h = s.p('RightUpperLeg'); 
        for v in V: k = .5*suave(h[2]+34, h[2]-14, v[2]) if False else .55*(1-suave(h[2]-14, h[2]+34, v[2])); l = suave(-14, 14, v[0]); W.append(quatro({'Hips': 1-k, 'RightUpperLeg': k*(1-l), 'LeftUpperLeg': k*l}))
        return W
    # ---------- botas
    def botas(s):
        D = s.D; n = 16; an = np.arange(n)*22.5; L = []; tz = s.p('RightFoot'); vira = D['vira']; top = D['bota'][0]
        def reta(y, o, i, f, t, e=0): c, w, m = -(o+i)/2, (o-i)/2-e, (f+t)/2; h = (t-f)/2-e; return [[c+w*np.sin(G(a)), s.yy(m)-h*np.cos(G(a)), s.zy(y)] for a in an]
        L.append(reta(top[0]+9, *top[1:], 5)); L.append(reta(top[0]-1.5, *top[1:], 2.5)); 
        for q in D['bota']: L.append(reta(*q))
        w0 = D['bota'][-1]
        def pe(y, w, f, t, n=2.5, aponta=1.):
            """fatia do pe: elipse larga na ponta, girada para fora em volta do tornozelo"""
            c, m = -D['pex'], (f+t)/2; R = []
            for a in an:
                S, C = np.sin(G(a)), np.cos(G(a)); x = w*np.sign(S)*abs(S)**(2/n)*(1+.06*C); yq = -(t-f)/2*np.sign(C)*abs(C)**(2/n); R.append([c+x, s.yy(m)+yq, s.zy(y)])
            R = np.array(R); g = -G(vira)*suave(D['bota'][-2][0], D['pe'][1][0], y); d = R[:, :2]-tz[:2]; R[:, 0] = tz[0]+d[:, 0]*np.cos(g)-d[:, 1]*np.sin(g); R[:, 1] = tz[1]+d[:, 0]*np.sin(g)+d[:, 1]*np.cos(g); return R
        for q in D['pe']: L.append(pe(*q))
        V, F, U = anel(np.array(L)); so = D['solado']; s.par(Peca('bota', 'bota', 'uniforme', V, F, U, 1.5, s.peso_pe(V)))
        q = [pe(so[0], so[1]-3, so[2]+3, so[3]-3, 2.7), pe(so[0], so[1], so[2], so[3], 2.7), pe(D['sola']-1, so[1], so[2], so[3], 2.7), pe(D['sola'], so[1]-1, so[2]+1.5, so[3]-1, 2.7)]; q = np.array(q)
        for r in (2, 3):                                  # recorte do salto
            for c in range(n):
                d = q[r, c, 1]-s.yy(sum(D['salto'])/2)
                if abs(d) < 14 and 2 <= c <= 14: q[r, c, 2] += 5.5
        V, F, U = anel(q, tampa1=True); s.par(Peca('sola', 'sola', 'uniforme', V, F, U, 1.2, s.peso_pe(V)))
    def peso_pe(s, V):
        t, d, k = s.p('RightFoot'), s.p('RightToes'), []; e = norma((d-t)*[1, 1, 0])
        for v in V: a = 1-suave(t[2]-14, t[2]+16, v[2]); b = suave(-9, 9, (v-d)@e); k.append(quatro({'RightLowerLeg': 1-a, 'RightFoot': a*(1-b), 'RightToes': a*b}))
        return k
    # ---------- maos com cinco dedos separados
    def maos(s):
        D = s.D; h = D['mao']; W0 = np.array([-h['W'][0], s.p('RightHand')[1], s.zy(h['W'][1])]); d = norma([-h['dir'][0], 0, h['dir'][1]]); lat = norma(np.cross(d, [0, 1, 0])); lat = lat if lat[0] > 0 else -lat; ph = G(h['phi']); e1 = norma(np.cos(ph)*lat+np.sin(ph)*np.array([0, -1, 0])); nr = np.cross(e1, d); nr = nr if nr[1] < 0 else -nr
        # e1 aponta para o polegar; nr sai pelas costas da mao
        L, w, rf = h['L'], h['larg'], h['raio']; pal = L*.50; PT = lambda a, b, c: W0+d*a+e1*b+nr*c; rw, rt = h['pulso']; N = 9; lin = np.linspace(1, -1, N)
        def cor(a, lw, esp, arco): return [PT(a, x*lw, esp*(np.sqrt(max(1-abs(x)**2.6, 0))*.9+.1)+arco*(1-x*x)) for x in lin]+[PT(a, x*lw, -esp*(np.sqrt(max(1-abs(x)**2.6, 0))*.9+.1)+arco*(1-x*x)) for x in lin[::-1]]
        A = [cor(-L*.14, rw*.92, rt*.95, 0), cor(L*.03, rw, rt, 0), cor(pal*.42, w*1.02, rf*1.5, .6), cor(pal*.78, w*1.04, rf*1.35, 1.2)]
        # nos dos dedos: 4 tubos de 6 lados que nascem da mesma borda da palma
        K = []; cent = np.array([.75, .25, -.25, -.75])*w*1.02; alt = np.array([-.02, .0, -.02, -.075])*L
        kt = [];  
        for x in lin: i = np.interp(x, [-1, -.5, 0, .5, 1], [0, 1, 2, 3, 4]); a = pal+np.interp(x, [-1, -.75, -.25, .25, .75, 1], [alt[3]-1, alt[3], alt[2], alt[1], alt[0], alt[0]-1]); meio = abs(i-round(i)) < .01; kt.append((a-(2.2 if meio and 0 < round(i) < 4 else 0), x*w*1.04, meio))
        A.append([PT(a, b, rf*(.55 if m else 1.)+1.2*(1-(b/w)**2)) for a, b, m in kt]+[PT(a, b, -rf*(.55 if m else 1.)+1.2*(1-(b/w)**2)) for a, b, m in kt[::-1]])
        A = np.array(A); V, F, U = anel(A); V = list(V); base = 4*18; s.dedos = {}; Wm = []
        hand = 'RightHand'; 
        for i, v in enumerate(V): k = suave(-L*.14, L*.02, (v-W0)@d); Wm.append(quatro({'RightLowerArm': 1-k, hand: k}))
        u0 = max(u[:, 0].max() for u in U)+4; comp = np.array([.42, .46, .43, .345])*L; ab = np.array([1.1, .35, -.45, -1.25])*h['abre']; NM = ['Index', 'Middle', 'Ring', 'Little']
        for i in range(4):
            t0 = 2*i; ring = [base+t0, base+t0+1, base+t0+2, base+17-t0-2, base+17-t0-1, base+17-t0]; dd = norma(d*np.cos(G(ab[i]))+e1*np.sin(G(ab[i]))); c0 = np.mean([V[k] for k in ring], 0); s.dedo(NM[i], c0, dd, nr, e1, comp[i], rf*(.92 if i == 3 else 1), ring, V, F, U, Wm, u0, h['curva']); u0 += rf*8
        # polegar: nasce dentro da lateral da palma
        dp = norma(d*.80+e1*.52-nr*.30); c0 = PT(pal*.30, w*.55, -rf*.45); s.dedo('Thumb', c0, dp, norma(nr*.8+e1*.35), norma(np.cross(dp, nr)), L*.46, rf*1.12, None, V, F, U, Wm, u0, h['curva']*.4)
        s.par(Peca('mao', 'mao', 'uniforme', np.array(V), F, U, 2.1, Wm))
        for n, js in s.dedos.items():
            for l, k in (('Right', 1), ('Left', -1)):
                pai = l+'Hand'
                for sg, p in zip(('Proximal', 'Intermediate', 'Distal'), js): s.J[l+n+sg] = (pai, p*[k, 1, 1]); pai = l+n+sg
    def dedo(s, nome, c0, d, nr, e1, comp, r, ring, V, F, U, W, u0, curva_):
        seg = [0, .40, .70, 1.]; e1 = norma(e1-d*(e1@d)); nr = np.cross(e1, d)*np.sign(np.cross(e1, d)@nr); js = [c0]; dirs = []; q = d; p = c0
        for k in range(3): g = G(curva_*[.5, 1.1, 1.0][k]); q = norma(q*np.cos(g)-np.cross(e1, q)*np.sign(np.cross(e1, q)@nr)*np.sin(g)); dirs.append(q); p = p+q*comp*(seg[k+1]-seg[k]); js.append(p)
        s.dedos[nome] = js[:3]; js = np.array(js); est = [(.13, .97), (.34, 1.), (.46, .98), (.64, .97), (.76, .94), (.92, .8), (1., .42)]
        if ring is None: est = [(0, 1.05)]+est
        A = []; ac = [0, .4, .7, 1.]
        for t, k in est:
            i = min(int(np.searchsorted(ac, t, side='right')-1), 2); c = js[i]+(js[i+1]-js[i])*(t-ac[i])/(ac[i+1]-ac[i]); n2 = norma(np.cross(e1, dirs[i])); n2 = n2 if n2@nr > 0 else -n2; a = G(np.array([30, 90, 150, 210, 270, 330])); A.append([c+e1*r*k*np.cos(x)*.98+n2*r*k*np.sin(x) for x in a])
        A = np.array(A); i0 = len(V); nm = [f'Right{nome}{g}' for g in ('Proximal', 'Intermediate', 'Distal')]; V.extend(A.reshape(-1, 3)); W.extend(cadeia(A.reshape(-1, 3), js, nm, [0, comp*.07, comp*.06, 0])); s_ = r*1.05; f, u = [], []
        lin = [ring]+[[i0+6*k+j for j in range(6)] for k in range(len(A))] if ring else [[i0+6*k+j for j in range(6)] for k in range(len(A))]; tt = ([0]+[e[0]*comp for e in est]) if ring else [e[0]*comp for e in est]
        for k in range(len(lin)-1):
            for j in range(6): b = (j+1) % 6; f.append([lin[k][j], lin[k][b], lin[k+1][b], lin[k+1][j]]); u.append([(u0+j*s_, tt[k]), (u0+(j+1)*s_, tt[k]), (u0+(j+1)*s_, tt[k+1]), (u0+j*s_, tt[k+1])])
        l = lin[-1]; f += [[l[0], l[1], l[2], l[3]], [l[0], l[3], l[4], l[5]]]; y = tt[-1]+1; u += [[(u0, y), (u0+s_, y), (u0+2*s_, y+3), (u0+3*s_, y+3)], [(u0, y), (u0+3*s_, y+3), (u0+4*s_, y+3), (u0+5*s_, y)]]
        AV = np.array(V); f, u = orienta(AV, f, u, lambda K: K-js[np.argmin(((K[:, None]-js[None])**2).sum(2), 1)]); F += f; U += [np.array(z, float) for z in u]
        if ring:
            for v in ring: W[v] = mistura((.55, W[v]), (.45, {nm[0]: 1}))
    # ---------- gola, dragonas, ziper
    def gola(s):
        D = s.D; g = D['gola']; T = g['alto']; cs = [curva([t[0] for t in T], [t[k] for t in T]) for k in range(1, 5)]; w = g['w']; py = curva([0, 180], [T[0][1], T[-1][1]]); ym = np.interp(90, [t[0] for t in T], [t[1] for t in T])
        def centro(a):
            q = abs(a if a <= 180 else 360-a); S = np.sin(G(a)); return np.array([w*np.sign(S)*abs(S)**.9, s.yy(cs[0](q)), s.zy(cs[1](q))])
        # pele: rolo de la em gomos, aberto na frente
        AN = np.r_[1.5, np.linspace(12, 348, 25), 358.5]; C = np.array([centro(a) for a in AN]); q = np.minimum(AN, 360-AN); L = np.array([1+.07*(-1)**i for i in range(len(AN))]); ra = cs[2](q)*L; rb = cs[3](q)*L; L[[0, -1]] = 1; C[0, 0] = 2.6; C[-1, 0] = -2.6
        B = tubo(C, ra, rb, C*[1, 1, 0]-[0, s.yy(ym), 0], 10); B[0, :, 0] = np.maximum(B[0, :, 0], .5); B[-1, :, 0] = np.minimum(B[-1, :, 0], -.5)
        V, F, U = anel(B, tampa0=True, tampa1=True); s.add(Peca('pelo', 'pelo', 'uniforme', V, F, U, 1.6, [{'Chest': .75, 'Neck': .25} for _ in V]))
        # faixa verde escura entre o casaco e a pele
        th = np.arange(20)*18.; t0 = D['tronco'][0]; t1 = D['tronco'][1]; E = []; m = lambda i, k: t0[i]*(1-k)+t1[i]*k
        E.append([s.secao(m(1, .9), m(2, .9)-1.5, m(3, .9)+1, D['ym'], a, m(0, .9)+(g['pe'][0]-t0[0])*0-(0 if a in () else 0)+(1+np.cos(G(a)))*3.0, 2.2) for a in th])
        E.append([centro(a)+[0, 0, 0]-np.array([0, 0, 2.])+norma((centro(a)-[0, s.yy(ym), 0])*[1, 1, 0])*3. for a in th]); V, F, U = anel(np.array(E)); s.add(Peca('faixa', 'faixa', 'uniforme', V, F, U, 1.2, [{'Chest': 1.} for _ in V]))
    def dragonas(s):
        D = s.D; (x0, y0), (x1, y1), py, d, e = D['dragona']; k = np.array([0, .06, .35, .68, .94, 1.]); C = np.array([[-(x0+(x1-x0)*t), s.yy(py), s.zy(y0+(y1-y0)*t**1.15)+(1 if .1 < t < .9 else 0)] for t in k]); m = np.array([.72, .9, 1, 1, .92, .74])
        B = tubo(C, d*m, e*m**2, [0, 1, 0], 10); V, F, U = anel(B, tampa0=True, tampa1=True); W = [quatro({'Chest': .38, 'RightShoulder': .62}) for _ in V]; s.par(Peca('dragona', 'dragona', 'uniforme', V, F, U, 1.7, W))
        (cx, cy), a, b, py, dd = D['insignia']; t = norma([-(x1-x0), 0, -(y1-y0)]); up = np.array([t[2], 0, -t[0]]); up = up if up[2] > 0 else -up; c = np.array([-cx, s.yy(py), s.zy(cy)]); an = np.arange(10)*36.
        B = np.array([[c+t*a*r*np.cos(G(x))+np.array([0, 1, 0])*dd*r*np.sin(G(x))+up*h for x in an] for r, h in ((1, -b*.6), (.98, b*.35), (.62, b))]); V, F, U = anel(B, tampa1=True, fora=lambda K: K-(c-up*b*2)); s.par(Peca('insignia', 'insignia', 'uniforme', V, F, U, 2., [quatro({'Chest': .38, 'RightShoulder': .62}) for _ in V]))
    def puxador(s):
        D = s.D; a, b, y0, y1 = D['puxador']; f = s.fT[1]; g = D['gola']['alto'][0]; p0 = min(g[1]-g[3]-1.5, f(max(y0, D['tronco'][0][0]))-2.5); p1 = f(y1)-2.6; e = 1.8
        L = [[(-w, s.yy(p-e), s.zy(y)), (w, s.yy(p-e), s.zy(y)), (w, s.yy(p+e), s.zy(y)), (-w, s.yy(p+e), s.zy(y))] for y, w, p in ((y0, a*.6, p0), (y0+3, a, p0), (y1-5, b, p1), (y1, b*.92, p1))]
        V, F, U = anel(np.array(L), tampa0=True, tampa1=True); s.add(Peca('puxador', 'puxador', 'uniforme', V, F, U, 2.6, [{'ZipperPull': 1.} for _ in V])); s.J['ZipperPull'] = ('Chest', np.array([0, s.yy(p0), s.zy(y0+2)]))
    # ---------- bolsa: uma so, no quadril direito da pessoa
    def bolsa(s):
        D = s.D; b = D['bolsa']; cx, cy = b['c']; w, h, e = b['w'], b['h'], b['e']; g = G(b['giro']); sf = s.frente(cx, D['cinto']['y'][1], 0); n = np.array([-np.sin(g), -np.cos(g), 0]); t = np.array([np.cos(g), -np.sin(g), 0]); c = np.array([cx, sf[1], s.zy(cy)])+n*(e+3); up = np.array([0, 0, 1.]); up = norma(up+n*.04)
        def ret(k, z, f0, f1, r=.16):
            """contorno retangular de cantos chanfrados, na altura z"""
            q = [(-1, f1), (-1+r, f0), (1-r, f0), (1, f1), (1, -1), (-1, -1)]; return [c+t*w*k*a+n*e*bq+up*z for a, bq in q]
        L = [ret(.90, -h, .55, .35), ret(1.0, -h*.92, .95, .75), ret(.98, h*.05, 1, .8), ret(.95, h*.86, .95, .75), ret(.86, h, .55, .3)]; V, F, U = anel(np.array(L), tampa0=True, tampa1=True); s.add(Peca('bolsa', 'bolsa', 'uniforme', V, F, U, 2.2, [{'Bag': 1.} for _ in V]))
        # aba por cima
        pr = [(-.9, h*1.0), (.2, h*1.07), (.98, h*.98), (1.22, h*.82), (1.24, h*.1), (1.2, h*.02), (1.0, h*.05)]; xs = [-1.03, -1.0, 1.0, 1.03]; Q = []
        for k, x in enumerate(xs): dn = 1.0 if k in (1, 2) else .93; Q.append([c+t*w*x+n*e*(a if k in (1, 2) else a*.93-.05)+up*(z if k in (1, 2) else z-1.2) for a, z in pr])
        V, F, U = anel(np.array(Q).transpose(1, 0, 2), fecha=False, fora=lambda K: K-c); p = Peca('aba', 'aba', 'uniforme', V, F, U, 2.2, [{'Bag': 1.} for _ in V]); p.dupla = True; s.add(p); s.J['Bag'] = ('Hips', c+up*h*.9-n*e)
        B = np.array([[c+t*(r*np.cos(G(a)))+up*(r*np.sin(G(a))+h*.42)+n*(e*1.24+z) for a in np.arange(8)*45] for r, z in ((4.4, 0), (4, 1.6), (2, 2.5))]); V, F, U = anel(B, tampa1=True, fora=n); s.add(Peca('botaob', 'botao', 'uniforme', V, F, U, 2, [{'Bag': 1.} for _ in V]))
    def oculos(s):
        D = s.D; W = lambda V: [{'Goggles': 1.} for _ in V]; 
        c = np.array([-25.5, s.yy(566), s.zy(297)]); g = G(30); n = norma([-np.sin(g), -np.cos(g), .10]); t = norma(np.cross(n, [0, 0, 1])); t = t if t[0] > 0 else -t; up = np.cross(t, n); up = up if up[2] > 0 else -up; an = np.arange(14)*360/14
        el = lambda a, b, z, dx=0: [c+t*(a*np.cos(G(x))+dx)+up*b*np.sin(G(x))+n*z for x in an]
        B = np.array([el(14, 16, -8), el(17.5, 20, -3), el(18, 20.5, 3), el(14.5, 17, 6.5), el(12.6, 15.2, 5)]); V, F, U = anel(B, fora=lambda K: K-(c-n*6)); s.par(Peca('aro', 'aro', 'uniforme', V, F, U, 1.8, W(V)))
        B = np.array([el(12.8, 15.4, 4.6), el(9, 11, 6.6), el(3, 4, 7.4)]); V, F, U = anel(B, tampa1=True, fora=n); s.par(Peca('lente', 'lente', 'uniforme', V, F, U, 3., W(V)))
        # tira que da a volta por fora da gola
        an = np.linspace(38, 322, 17); T = D['tronco'][1]; L = []
        for r, (dy, e) in enumerate(((-5, 0), (-4, 2.5), (4, 2.5), (5, 0))): L.append([s.secao(47+e, 566-e, 655+e, 616, a, 283-10*(1-np.cos(G(a)))/2+dy, 2.1) for a in an])
        V, F, U = anel(np.array(L), fecha=False, fora=lambda K: K-[0, s.yy(616), s.zy(280)]); s.add(Peca('tira', 'tira', 'uniforme', V, F, U, 1.2, W(V)))
