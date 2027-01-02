"""Bases de transporte, em pecas que se trocam: casco (o corpo), assento, motor (o que gira ou bate), adorno (vela, balao, toldo, carga) e proa (um Soulmonster entalhado).
 casco('nome', '#a #b #c #d', 'bote', pinta=f, enfeita=f)    mesma ideia das armas; a = principal, b = dentro, c = detalhe, d = madeira ou metal
Frente em -y. No casco, z = 0 e o chao (ou o fundo, no que boia: a linha da agua esta em o.E['agua']). Nas outras pecas a origem e o ponto de prender.
Encaixe do casco: o.E['roda1'] = (x, y, z, giro). monta_(casco, [(peca, 'roda1'), ...], x, y, giro) poe tudo no lugar, para a cena.
python transporte.py   -> _prova/transporte_em_cena.jpg, com bichos para dar o tamanho;  python transporte.py montado   -> _prova/transporte_montado.jpg, cada casco com todos os encaixes ocupados"""
from marco import *
def solta(P, n): return curva(np.array([(i/(len(P)-1), v) for i, v in enumerate(P)]), n)[:, 1]                       # valores ao longo do comprimento, sem quina
class Carro(Marco):
    gira, alto = 52, 20
    def plana(s, f): p = s.P[-1]; q = p['V'][p['T']]; p['U'] = np.clip(np.stack(f(q[:, :, 0], q[:, :, 1], q[:, :, 2]), 2), 0, 1); return p   # a area vista de frente, de lado ou de cima
    def dupla(s, A, para, area, f=None, cor=None):
        """pano fino, pintado dos dois lados"""
        A = np.asarray(A, float); para = np.asarray(para, float)
        for d in (1, -1): s.pele(A+para*d*.008, para*d, area, cor, liso=True); f and s.plana((lambda x, y, z, d=d: f(x, y, z, d)))
    def almofada(s, w, d, h, onde, area=None, cor=None, R=None, k=.42):
        """estofado de quina redonda, w x d x h; onde = meio do fundo"""
        s.gira_([(0, .005), (0, k-.04), (.12, .48), (.5, .5), (.84, .46), (.98, .33), (1.04, .005)], 30, area, cor, onda=lambda g: QUAD(g, 4)); p = s.P[-1]; q = p['V'][p['T']]; p['U'] = np.stack([.5+q[:, :, 0]*.94, .5-q[:, :, 1]*.94], 2); V = p['V']*[w, d, h]; p['V'] = np.asarray(onde)+(V if R is None else V@np.asarray(R).T)
        if area: s.ESTICA[area] = (d/s.AREAS[area][3])/(w/s.AREAS[area][2])
    def tabua_(s, C, esp, z, cor=None, area=None): s.placa(C, esp/2, min(.03, esp*.4), esp/2-.012, (), area, cor, (0, 0, z+esp/2), roda((1, 0, 0), -90), .3)
# ---- casco: o corpo de cada transporte
class Casco(Carro):
    AREAS = dict(esquerda=(20, 20, 980, 190, 'LADO ESQUERDO', 'visto de fora: a frente fica à direita|em cima: a beirada'), direita=(20, 230, 980, 190, 'LADO DIREITO', 'visto de fora: a frente fica à esquerda|em cima: a beirada'), chao=(20, 440, 300, 455, 'PISO', 'visto de cima|em cima: a frente'), cabine=(340, 440, 660, 215, 'CABINE, CESTO OU TORA', 'dá a volta|a frente fica no meio'), teto=(340, 675, 660, 220, 'TETO', 'dá a volta|em cima: o meio'))
def casco(nome, cores, forma='bote', pinta=None, enfeita=None):
    s = Casco(nome, 'casco', cores); s.solto = True; s.E = E = {}; s.ESTICA = dict(esquerda=1., direita=1., chao=1., cabine=1., teto=1.); O = s.ovo; G_ = s.gira_
    def cuba(L, w, k, g, piso, p=2.2, e=.06, n=30, m=9, beira=.05, y0=0., cb='d'):
        """casco liso: w = meia largura, k = quilha e g = beirada, da frente para tras"""
        t = np.linspace(0, 1, n); W, K, G = np.maximum(solta(w, n), .004), solta(k, n), solta(g, n); y = y0-L/2+L*t; a = np.linspace(0, np.pi/2, m); c = np.maximum(np.cos(a), 0)**(2/p); z_ = 1-np.sin(a)**(2/p); K = np.minimum(K, G-.01)
        F = lambda d, k_, e_=0.: np.array([[(k_*max(W[j]-e_, .002)*c[i], y[j], max(K[j]+e_+(G[j]-K[j]-e_)*z_[i], -9 if not e_ else min(piso, G[j]))) for j in range(n)] for i in range(m)])
        for k_, ar in ((1, 'direita'), (-1, 'esquerda')):
            A = F(0, k_); para = np.array([[(k_*c[i], 0, -np.sin(a[i])) for j in range(n)] for i in range(m)]); s.pele(A, para, ar, u=t if k_ > 0 else 1-t, liso=True); s.ESTICA[ar] = (np.linalg.norm(np.diff(A[:, n//2], axis=0), axis=1).sum()/190)/(L/980); s.pele(F(0, k_, e), -para, None, 'b', liso=True)
        f = np.clip((piso-K-e)/np.maximum(G-K-e, 1e-3), 0, 1); q = np.maximum(W-e, 0)*(1-(1-f)**p)**(1/p); mx = q.max(); v = (y-y.min())/L
        ok = [j for j in range(n) if q[j] > .01]; s.pele([[(x*q[j], y[j], piso+.006) for x in (-1, -.5, 0, .5, 1)] for j in ok], (0, 0, 1), 'chao'); s.plana(lambda x, yy, zz: (.5+x/mx/2, (yy-y.min())/L)); s.ESTICA['chao'] = (L/455)/(2*mx/300)
        for j, d in ((0, -1), (-1, 1)):                                                                              # ponta cortada ganha tampa
            if W[j] > .05: A = F(0, 1)[:, j]; C = np.vstack([A, (A*[-1, 1, 1])[::-1][1:]]); s.poli(C, (0, d, 0), None, 'b'); s.poli(C*[.94, 1, 1]-[0, d*e, 0], (0, -d, 0), None, 'b')
        B = np.vstack([np.c_[W, y, G], np.c_[-W, y, G][::-1]]); B = B[np.r_[True, np.linalg.norm(np.diff(B, axis=0), axis=1) > .02]]; s.tubo(B, beira, 8, None, cb, volta=True, liso=True, lado=(0, 0, 1)); return lambda q_: (np.interp(q_, t, W), y0-L/2+L*q_, np.interp(q_, t, G), np.interp(q_, t, K))
    def caracol(p, k=1, r=.05, T_=.5, cor='d'): x, y, z = p; s.cano([(x, y, z-.10), (x, y+k*T_*.12, z+T_*.35), (x, y+k*T_*.02, z+T_*.80), (x, y-k*T_*.36, z+T_*.86), (x, y-k*T_*.42, z+T_*.56), (x, y-k*T_*.18, z+T_*.52)], [r*1.2, r*1.1, r, r*.8, r*.6, r*.3], 9, None, 24, cor=cor)
    def eixo(y, x, z, r=.05): s.viga((-x, y, z), (x, y, z), r, None, 'd', 8)
    def rodas(x, Y, z): [E.update({f'roda{i+1}': (k*x, y, z, 0 if k > 0 else 180)}) for i, (y, k) in enumerate((y, k) for y in Y for k in (1, -1))]
    if forma == 'canoa': cuba(3.8, [.02, .34, .50, .53, .50, .34, .02], [.42, .10, .01, 0, .01, .10, .42], [.86, .58, .48, .46, .48, .58, .86], .12); [O(.06, 10, None, (0, k*1.90, .90), m=7, cor='c') for k in (-1, 1)]; [s.viga((-w, y, .46), (w, y, .46), .035, None, 'd', 7) for y, w in ((-1.15, .30), (1.15, .30))]; E.update(assento1=(0, -.50, .15, 0), assento2=(0, .55, .15, 0), remo1=(.53, .1, .50, 0), remo2=(-.53, .1, .50, 180), proa=(0, -1.72, .76, 0), lanterna=(0, 1.72, .76, 0), agua=(0, 0, .10, 0))
    if forma == 'bote': cuba(3.2, [.03, .46, .68, .74, .72, .64, .54], [.50, .10, .01, 0, .01, .04, .12], [.96, .78, .66, .62, .62, .66, .74], .16, 2.4); [(s.corpo([(0, .035), (.10, .035)], 8, None, (k*.74, -.10, .64), cor='c'), s.argola(.055, .018, .76, None, 'c', 14, 6, (k*.74, -.10))) for k in (-1, 1)]; caracol((0, -1.60, .92), 1, .05, .42); E.update(assento1=(0, .25, .16, 0), assento2=(0, 1.0, .16, 0), remo1=(.74, -.10, .76, 0), remo2=(-.74, -.10, .76, 180), leme=(0, 1.66, .66, 0), mastro=(0, -.55, .16, 0), proa=(0, -1.30, .84, 0), lanterna=(0, -1.30, .84, 0), toldo=(0, .25, .50, 0), agua=(0, 0, .14, 0))
    if forma == 'folha':
        cuba(3.4, [.01, .42, .70, .80, .76, .48, .01], [.66, .18, .03, 0, .04, .22, .80], [.90, .62, .52, .50, .54, .70, 1.06], .14, 1.9, cb='a'); caracol((0, 1.70, 1.0), -1, .045, .62, 'd'); s.cano([(0, -1.68, .86), (0, -1.0, .16), (0, 0, -.0), (0, 1.0, .18), (0, 1.68, 1.0)], .035, 8, None, 26, cor='d')
        E.update(assento1=(0, -.30, .15, 0), assento2=(0, .48, .19, 0), remo1=(.80, .1, .54, 0), remo2=(-.80, .1, .54, 180), mastro=(0, -.75, .14, 0), toldo=(0, .0, .53, 0), lanterna=(0, 1.55, .86, 0), proa=(0, -1.45, .74, 0), agua=(0, 0, .12, 0))
    if forma == 'barco':
        f = cuba(6.2, [.03, .66, 1.02, 1.14, 1.12, 1.02, .84], [1.0, .16, .01, 0, .01, .08, .30], [1.94, 1.46, 1.18, 1.10, 1.18, 1.44, 1.72], .50, 2.5, .08, 36, 10, .07); n = len(s.P); s.oco([(0, .78), (.7, .80), (1.45, .74)], (.36, 1.15), 'cabine', 26, .08); G_([(1.40, .92), (1.46, .95), (1.60, .80), (1.80, .48), (1.92, .14), (1.94, .005)], 30, 'teto'); O(.08, 10, None, (0, 0, 1.98), m=7, cor='c'); [q.update(V=q['V']+[0, 1.65, .50]) for q in s.P[n:]]; E.pop('porta', None)
        s.cano([(0, -3.12, 1.50), (0, -3.16, 1.80), (0, -3.22, 2.02)], [.06, .09, .12], 10, None, 8, cor='d'); s.corpo([(0, .09), (.05, .09), (.10, .05), (.95, .045), (1.0, .07)], 12, None, (0, .48, .50), cor='d'); [s.argola(.10, .03, f(q)[2]+.09, None, 'c', 16, 6, (k*f(q)[0], f(q)[1])) for k in (-1, 1) for q in (.38, .56)]
        E.update(mastro=(0, -.75, .50, 0), timao=(0, .40, 1.45, 0), assento1=(0, -1.30, .50, 0), ancora=(1.12, -1.75, 1.10, 0), leme=(0, 3.18, 1.35, 0), proa=(0, -3.22, 2.08, 0), lanterna=(0, 3.10, 1.76, 0), carga=(0, -2.0, .54, 0), balao=(0, 0, 1.3, 0), agua=(0, 0, .46, 0))
    if forma == 'jangada':
        for i in range(7): x = (i-3)*.31; l = 1.62+.13*np.sin(i*2.3); s.cano([(x, -l, .17), (x, -.5, .165), (x, .6, .175), (x, l+.05*np.cos(i*3), .165)], [.155, .165, .16, .155], 11, 'cabine', 5, liso=True); [s.corpo([(0, .158), (.02, .15)], 11, None, (x, k*(l if k < 0 else l+.05*np.cos(i*3)), .167), (0, k, 0), True, 'c') for k in (-1, 1)]
        for y in (-1.05, 1.05): s.cano([(-1.16, y, .36), (0, y, .38), (1.16, y, .36)], .065, 9, None, 7, cor='d'); [s.tubo([((i-3)*.31+np.cos(a)*.06, y+np.sin(a)*.105, .33+np.cos(a)*.10) for a in np.arange(10)*np.pi/5], .022, 5, None, 'c', volta=True, liso=True, lado=(1, 0, 0)) for i in range(7)]
        s.tabua_(macio(1.7, 1.5, 5, 40), .05, .32, None, 'chao'); s.ESTICA['chao'] = 1.; E.update(mastro=(0, -.45, .36, 0), assento1=(0, .35, .37, 0), toldo=(0, .1, .36, 0), remo1=(1.08, .9, .46, 0), remo2=(-1.08, .9, .46, 180), leme=(0, 1.75, .50, 0), lanterna=(.95, -1.25, .33, 0), carga=(-.55, .9, .36, 0), proa=(0, -1.35, .33, 0), agua=(0, 0, .15, 0))
    if forma == 'cesto':
        G_([(.06, .005), (.06, .52), (.10, .58), (.22, .62), (.60, .68), (1.0, .72), (1.02, .68), (.98, .655), (.60, .62), (.16, .56), (.16, .005)], 36, 'cabine', onda=lambda g: QUAD(g, 5)); s.disco(.57, (0, 0, .172), 'chao', n=28, topo=True); a = np.radians(np.arange(40)*9); s.tubo([(np.sin(g)*.70*(1+QUAD(g, 5)), -np.cos(g)*.70*(1+QUAD(g, 5)), 1.02) for g in a], .065, 9, None, 'd', volta=True, liso=True, lado=(0, 0, 1)); [s.tubo([(np.sin(g)*r*(1+QUAD(g, 5)), -np.cos(g)*r*(1+QUAD(g, 5)), z) for g in a], .028, 7, None, 'd', volta=True, liso=True, lado=(0, 0, 1)) for r, z in ((.635, .30), (.69, .74))]
        [O(.075, 9, None, (x*.45, y*.45, .05), (1, 1, .7), 6, 'd') for x in (-1, 1) for y in (-1, 1)]; [s.massa(.11, (k*.80, y, .70), (.8, 1, 1.35), None, 9, 6, i+2, .05, 'c') for i, (k, y) in enumerate(((1, -.28), (1, .28), (-1, 0)))]; E.update(balao=(0, 0, 1.02, 0), assento1=(0, .22, .17, 0), lanterna=(.0, -.70, 1.06, 0), ancora=(-.80, .35, 1.0, 180), helice=(0, .82, .62, 0))
    if forma == 'carroca':
        cuba(2.3, [.56, .64, .68, .70, .70, .68, .62], [.58, .53, .50, .50, .50, .52, .56], [1.02, 1.0, .98, .98, 1.0, 1.06, 1.16], .60, 3.6, .06, 22, 8, .05); eixo(.15, .86, .45); [s.cano([(k*.42, -.9, .55), (k*.46, -1.5, .56), (k*.44, -2.3, .72), (k*.40, -2.9, .80), (k*.36, -3.05, .92)], [.055, .05, .045, .04, .02], 8, None, 20, cor='d') for k in (-1, 1)]; [s.cano([(k*.50, .15, .45), (k*.50, .0, .52), (k*.48, -.1, .56)], .05, 7, None, 5, cor='d') for k in (-1, 1)]; rodas(.90, (.15,), .45); E.update(assento1=(0, -.55, .60, 0), toldo=(0, .15, .84, 0), carga=(0, .5, .60, 0), puxa=(0, -2.3, 0, 0), lanterna=(.60, -1.08, 1.04, 0))
    if forma == 'carruagem':
        n = len(s.P); s.oco([(0, .52), (.20, .80), (.75, .98), (1.25, .88), (1.50, .70)], (.36, 1.20), 'cabine', 30, .07); [q.update(V=q['V']@roda((0, 0, 1), 90).T+[0, 0, .62]) for q in s.P[n:]]; E.pop('porta', None); G_([(2.06, .84), (2.12, .87), (2.26, .74), (2.44, .44), (2.54, .14), (2.56, .005)], 32, 'teto'); O(.09, 11, None, (0, 0, 2.62), m=8, cor='c'); [s.cano([(0, 0, 2.54), U(g, .18, 2.64), U(g, .30, 2.54), U(g, .24, 2.44)], [.03, .028, .022, .01], 7, None, 10, cor='c') for g in (45, 135, 225, 315)]
        for d in (-1, 1): s.corpo([(0, .30), (.05, .30), (.06, .24)], 24, None, (0, d*.93, 1.50), (0, d, .0), True, 'd'); s.disco(.235, (0, d*.995, 1.50), None, 'noite', n=22, vira_=-d)
        [(s.cano([(k*.50, -1.75, .98), (k*.52, -1.55, .66), (k*.52, -.8, .56), (k*.50, 0, .60), (k*.52, .8, .56), (k*.52, 1.20, .72), (k*.50, 1.24, .98), (k*.50, 1.05, 1.0)], [.03, .055, .06, .065, .06, .05, .04, .02], 9, None, 34, cor='d')) for k in (-1, 1)]; [eixo(y, .84, .45) for y in (-1.05, .95)]; s.tabua_(macio(1.15, .52, 5, 28)+[0, 1.32], .08, .68, 'd'); s.tabua_(macio(.34, .42, 4, 20)+[.98, 0], .05, .42, 'd'); [s.cano([(.52, y, .58), (.80, y, .55), (.96, y, .45)], .035, 7, None, 7, cor='d') for y in (-.14, .14)]; rodas(.88, (-1.05, .95), .45); s.cano([(0, -1.5, .62), (0, -2.3, .66), (0, -3.0, .84)], [.05, .045, .03], 8, None, 10, cor='d'); E.update(assento1=(0, .30, .66, 0), assento2=(0, -1.32, .76, 0), lanterna=(.50, -1.72, .94, 0), lanterna2=(-.50, -1.72, .94, 0), puxa=(0, -2.5, 0, 0), proa=(0, -1.72, .80, 0))
    if forma == 'bonde':
        C = macio(2.1, 5.0, 4.5, 72); C = C[np.argsort(np.arctan2(C[:, 0], -C[:, 1]))]; H_ = C[C[:, 0] > 1e-6]; H_ = np.vstack([[0, -2.5], H_, [0, 2.5]]); z0, z1 = .44, 1.24; d_ = np.hypot(*np.diff(H_, axis=0).T); vao = (-.45, .45)
        for k, ar in ((1, 'direita'), (-1, 'esquerda')):
            for L in (H_[H_[:, 1] <= vao[0]], H_[H_[:, 1] >= vao[1]]):
                L = np.vstack([L, [1.05, vao[0]]]) if L[0, 1] < -1 else np.vstack([[1.05, vao[1]], L]); M_ = np.array([(k*x, y) for x, y in L]); N = un(M_*[1, .12]); PZ = [(z1, .0), (1.0, .015), (.72, .035), (.54, .01), (z0, -.06)]
                s.pele([[(*(q+n*a), z) for q, n in zip(M_, N)] for z, a in PZ], np.array([[(*n, 0) for n in N]]*5), ar, liso=True); s.plana((lambda x, y, z, k=k: ((y+2.52)/5.04 if k > 0 else 1-(y+2.52)/5.04, 1-(z-z0)/(z1-z0)))); s.ESTICA[ar] = (.82/190)/(5.04/980); s.pele([[(*(q-n*.07), z) for q, n in zip(M_, N)] for z in (z1, z0)], -np.array([[(*n, 0) for n in N]]*2), None, 'b', liso=True); s.tubo([(*(q-n*.03), z1) for q, n in zip(M_, N)], .055, 8, None, 'd', liso=True, lado=(0, 0, 1))
            s.viga((k*1.0, vao[0], z0), (k*1.0, vao[0], 2.34), .05, None, 'd', 8); s.viga((k*1.0, vao[1], z0), (k*1.0, vao[1], 2.34), .05, None, 'd', 8); [s.viga((k*x, y, z1), (k*x, y, 2.34), .042, None, 'd', 8) for x, y in ((1.01, -1.25), (.96, -1.95), (.50, -2.43), (1.01, 1.25), (.96, 1.95), (.50, 2.43))]; s.tabua_(macio(.34, .80, 4, 22)+[k*1.12, 0], .06, .26, 'd')
        s.tabua_(C*[.97, .985], .10, z0-.06, None, 'chao'); s.ESTICA['chao'] = 1.
        Q = np.vstack([C, C[:1]]); rg = [(2.30, .96), (2.32, 1.07), (2.38, 1.09), (2.46, 1.05), (2.56, .90), (2.62, .68), (2.64, .01)]; A = np.array([[(x*q, y*(1-(1-q)*.55), z) for x, y in Q] for z, q in rg[::-1]]); s.pele(A, np.array([[(x*.4, y*.1, 1.2 if z > 2.40 else .2 if z > 2.32 else -1) for x, y in Q] for z, q in rg[::-1]]), 'teto', liso=True); s.ESTICA['teto'] = (1.4/220)/(11/660); s.pele([[(x*q, y*q, 2.30) for x, y in Q] for q in (.97, .01)], (0, 0, -1), None, 'b')
        A = np.array([[(x*q*.42, y*q*.50, z) for x, y in Q] for z, q in ((2.86, .01), (2.84, .75), (2.78, .96), (2.58, 1.0))]); s.pele(A, np.array([[(x, y*.3, .8) for x, y in Q]]*4), None, 'c', liso=True); [s.corpo([(0, .15), (.06, .16), (.09, .12)], 16, None, (0, d*2.52, .92), (0, d, 0), True, 'c') for d in (-1, 1)]; [s.viga((-.62, y, .32), (.62, y, .32), .05, None, 'd', 8) for y in (-1.45, 1.45)]; [s.tabua_(macio(.9, .9, 4, 20)+[0, y], .12, .28, 'd') for y in (-1.45, 1.45)]
        rodas(.68, (-1.45, 1.45), .32); E.update(assento1=(0, -1.35, .48, 0), assento2=(0, 1.05, .48, 0), assento3=(0, 1.85, .48, 0), timao=(0, -2.18, 1.35, 0), sino=(0, -2.5, 2.3, 0), lanterna=(0, -2.5, 1.24, 0), flamula=(0, 0, 2.84, 0), proa=(0, -2.2, 2.56, 0)); s.cano([(0, -2.34, 1.20), (0, -2.24, 1.35)], .035, 7, None, 3, cor='d')
    if forma == 'treno':
        cuba(2.3, [.40, .52, .56, .58, .58, .56, .50], [.74, .46, .36, .34, .34, .40, .62], [1.12, .74, .62, .62, .80, 1.20, 1.42], .44, 2.8, .06, 28, 9, .05)
        for k in (-1, 1): s.cano([(k*.50, 1.15, .05), (k*.50, 0, .04), (k*.50, -1.0, .05), (k*.50, -1.55, .24), (k*.50, -1.68, .62), (k*.50, -1.46, .86), (k*.50, -1.26, .70), (k*.50, -1.40, .58)], [.035, .045, .045, .045, .045, .04, .03, .012], 9, None, 40, cor='d'); [s.cano([(k*.50, y, .05), (k*.48, y, .24), (k*.38, y, .44)], .035, 7, None, 6, cor='d') for y in (-.65, .1, .8)]
        O(.06, 10, None, (0, 1.15, 1.46), m=7, cor='c'); E.update(assento1=(0, .42, .44, 0), carga=(0, -.35, .44, 0), puxa=(0, -2.6, 0, 0), lanterna=(.50, -1.52, .84, 0), proa=(0, -1.0, 1.0, 0))
    if forma == 'nave':
        z = .42; cuba(4.6, [.02, .58, .90, .98, .84, .48, .10], [z+.62, z+.16, z+.02, z, z+.06, z+.34, z+.82], [z+.84, z+1.02, z+1.02, z+.98, z+1.0, z+1.08, z+1.24], z+.30, 2.1, .07, 36, 10, .06)
        n = 30; t = np.linspace(0, 1, n); W = solta([.02, .58, .90, .98, .84, .48, .10], n); G = solta([.84, 1.02, 1.02, .98, 1.0, 1.08, 1.24], n)+z; y = -2.3+4.6*t
        for a_, b_, lo in ((0, 11, .30), (20, 29, .34)): J_ = range(a_, b_+1); A = [[(x*W[j], y[j], G[j]+lo*(1-x*x)*min(1, W[j])*(1 if 0 < j < 29 else 0)) for x in np.linspace(-1, 1, 11)] for j in J_]; s.pele(A, (0, 0, 1), 'teto', liso=True); s.plana(lambda x, yy, zz: (.5+x/2.0, (yy+2.3)/4.6)); j = b_ if a_ == 0 else a_; d = 1 if a_ == 0 else -1; s.poli([(x*W[j], y[j], G[j]+lo*(1-x*x)*W[j]) for x in np.linspace(-1, 1, 11)], (0, d, 0), None, 'b')
        s.ESTICA['teto'] = (4.6/220)/(2.0/660); a = np.linspace(-1, 1, 15); q = np.linspace(0, 1, 7); s.dupla([[(x*.74*(1-.35*v*v), y[11]-.05-.30*np.sqrt(1-x*x*.8)+.55*v*v, G[11]+.22*(1-x*x)+v*.46) for x in a] for v in q[::-1]], (0, -1, .5), None, None, 'vidro'); s.cano([(-.74*.65, y[11]+.50-.13, G[11]+.46), (0, y[11]+.50-.30, G[11]+.68), (.74*.65, y[11]+.50-.13, G[11]+.46)], .03, 7, None, 10, cor='c')
        for k in (-1, 1): s.cano([(k*.55, -.95, z+.10), (k*.62, -.95, .16), (k*.62, -1.15, .04), (k*.62, -.4, .04)], .045, 8, None, 12, cor='d'); s.cano([(k*.55, .75, z+.14), (k*.62, .75, .16)], .045, 8, None, 4, cor='d'); s.cano([(k*.62, -.5, .04), (k*.62, .5, .04), (k*.62, 1.05, .05), (k*.62, 1.25, .16)], [.045, .045, .04, .02], 8, None, 12, cor='d')
        s.placa(suave(np.array([(-.40, 0), (.30, 0), (.62, .62), (.70, 1.02), (.34, .84), (-.10, .36)]), 36), .05, .05, .01, (), None, 'a', (0, 1.75, G[25]+.05), roda((0, 0, 1), 90), .25); s.cano([(0, .30-.5, z+.30), (0, -.42, z+.80), (0, -.50, z+.98)], .045, 8, None, 6, cor='d'); O(.13, 14, None, (0, -2.28, z+.76), m=9, cor='c')
        E.update(assento1=(0, .12, z+.30, 0), assento2=(0, .70, z+.30, 0), timao=(0, -.56, z+1.02, 0), asa_direita=(.92, -.15, z+.72, 0), asa_esquerda=(-.92, -.15, z+.72, 0), helice=(0, 2.38, z+1.02, 0), balao=(0, .1, z+1.0, 0), proa=(0, -1.55, G[5]+.16, 0), lanterna=(0, -1.9, G[2]+.04, 0))
    E.setdefault('frente', (0, -1, .6, 0)); s.extra['encaixes'] = {k: [*(round(float(x), 3)+0. for x in vrm.EIX@np.array(v[:3], float)), v[3]] for k, v in E.items()}      # vai no .glb (extras): x, y, z do jogo e giro em graus
    return s.fim(pinta, enfeita, chao='b', cabine='a', teto='c')
# ---- assento: senta virado para -y; origem no meio, no piso
class Assento(Carro):
    gira, alto = 30, 20
    AREAS = dict(estofo=(20, 20, 480, 480, 'ASSENTO', 'visto de cima|em cima: o encosto'), encosto=(520, 20, 480, 480, 'ENCOSTO', 'visto de frente'), corpo=(20, 520, 980, 370, 'CORPO', 'dá a volta|a frente fica no meio'))
def assento(nome, cores, forma='banco', pinta=None, enfeita=None, tam=1.):
    """tam diminui o assento para caber em casco estreito, como a canoa (.7)"""
    s = Assento(nome, 'assento', cores); s.E = {}; s.ESTICA = dict(estofo=1., encosto=1., corpo=1.); O, A_ = s.ovo, s.almofada; z = .42
    def costas(C, y, z_, esp=.05, inc=12, cor=None, area='encosto'): s.placa(C, esp, .05, .02, (), area, cor, (0, y, z_), roda((1, 0, 0), -inc), .2)
    if forma == 'tabua': A_(1.10, .36, .09, (0, 0, .33), 'estofo'); [s.placa(suave(np.array([(-.14, 0), (.14, 0), (.10, .18), (.15, .34), (-.15, .34), (-.10, .18)]), 24), .03, .02, .012, (), None, 'd', (x, 0, 0), roda((0, 0, 1), 90), .3) for x in (-.40, .40)]
    if forma == 'banco':
        A_(1.10, .46, .10, (0, 0, .34), 'estofo'); costas(suave(np.array([(-.55, 0), (0, -.02), (.55, 0), (.58, .34), (.30, .46), (0, .54), (-.30, .46), (-.58, .34)]), 40), .24, .40)
        for k in (-1, 1): s.cano([(k*.50, -.18, 0), (k*.48, -.17, .20), (k*.50, -.20, .40)], [.045, .035, .045], 8, None, 8, cor='d'); s.cano([(k*.50, .24, 0), (k*.48, .20, .20), (k*.52, .24, .44), (k*.56, .33, .74)], [.045, .035, .045, .03], 8, None, 10, cor='d'); s.cano([(k*.57, .28, .64), (k*.60, .02, .68), (k*.60, -.20, .66), (k*.60, -.27, .58), (k*.60, -.20, .54)], [.03, .035, .035, .03, .012], 8, None, 14, cor='d')
    if forma == 'sofa':
        s.gira_([(0, .005), (0, .44), (.5, .5), (1, .49), (1.02, .005)], 32, 'corpo', onda=QUAD); s.P[-1]['V'] = s.P[-1]['V']*[1.20, .66, .28]+[0, .02, .04]; A_(.92, .56, .18, (0, -.04, .30), 'estofo'); A_(1.14, .62, .22, (0, .30, .66), 'encosto', R=roda((1, 0, 0), 78)); [A_(.20, .62, .34, (k*.55, 0, .26), None, 'a') for k in (-1, 1)]; [O(.05, 9, None, (x*.45, y*.22, .02), (1, 1, .9), 6, 'd') for x in (-1, 1) for y in (-1, 1)]; O(.035, 8, None, (0, .165, .70), m=6, cor='c')
    if forma == 'almofada': A_(.72, .72, .22, (0, 0, 0), 'estofo'); [(O(.045, 8, None, (x*.33, y*.33, .11), m=6, cor='c'), s.cano([(x*.34, y*.34, .11), (x*.39, y*.39, .09), (x*.42, y*.42, .05)], [.014, .022, .028], 6, None, 4, cor='c')) for x in (-1, 1) for y in (-1, 1)]; z = .22
    if forma == 'concha':
        g = np.radians(np.linspace(-118, 118, 50)); C = np.stack([np.sin(g)*.56, .46+np.cos(g)*.56], 1)*(1+.06*np.abs(np.cos(g*4.5)))[:, None]; C = np.vstack([C, [(.22, .0), (-.22, .0)]]); costas(C, .22, .26, .06, 16); s.gira_([(0, .30), (.05, .32), (.16, .22), (.26, .40), (.36, .47), (.40, .44), (.38, .005)], 28, 'corpo'); A_(.74, .66, .13, (0, -.03, .34), 'estofo'); [O(.07, 10, None, (k*.24, .10, .34), m=7, cor='c') for k in (-1, 1)]; z = .46
    if forma == 'piloto':
        s.gira_([(0, .26), (.04, .28), (.09, .10), (.30, .07), (.34, .14), (.35, .005)], 22, None, 'd'); A_(.62, .60, .16, (0, -.02, .32), 'estofo'); costas(suave(np.array([(-.24, 0), (.24, 0), (.34, .30), (.30, .62), (.16, .82), (-.16, .82), (-.30, .62), (-.34, .30)]), 40), .24, .40, .08, 12); A_(.34, .22, .10, (0, .37, 1.16), None, 'c', R=roda((1, 0, 0), 78)); [s.cano([(k*.28, .20, .40), (k*.36, .10, .58), (k*.36, -.16, .60), (k*.36, -.20, .56)], [.03, .035, .035, .015], 8, None, 10, cor='d') for k in (-1, 1)]; z = .48
    if forma == 'bicho':
        s.gira_([(0, .005), (0, .42), (.10, .50), (.24, .52), (.32, .47), (.30, .40), (.16, .36), (.15, .005)], 34, 'corpo'); A_(.70, .70, .12, (0, 0, .14), 'estofo'); s.cano([(-.46, .18, .28), (-.34, .34, .62), (0, .44, .78), (.34, .34, .62), (.46, .18, .28)], [.04, .035, .035, .035, .04], 8, None, 20, cor='d'); O(.06, 9, None, (0, .44, .80), m=7, cor='c'); z = .26
    for p in s.P: p['V'] = p['V']*tam
    s.E.update(senta=(0, -.02, z*tam), frente=(0, -.35, .2)); return s.fim(pinta, enfeita, encosto='a', corpo='b', estofo='c')
# ---- motor: o que gira, rema ou bate. A origem e o eixo
class Motor(Carro):
    gira, alto, solto = 50, 12, True
    AREAS = dict(corpo=(20, 20, 980, 380, 'ARO OU CABO', 'dá a volta'), face=(20, 420, 470, 470, 'DISCO', 'visto de frente'), pa=(510, 420, 490, 470, 'PÁ, ASA OU LEME', 'vista de frente|em cima: a ponta'))
def motor(nome, cores, forma='roda', pinta=None, enfeita=None, tam=1.):
    """roda de .45 m e trilho de .32 m de raio, com tam = 1"""
    s = Motor(nome, 'motor', cores); s.E = {}; s.ESTICA = dict(corpo=1., face=1., pa=1.); O = s.ovo; X = (1, 0, 0)
    def face(r, x): s.disco(r, (0, 0, 0), 'face', n=28); p = s.P[-1]; p['V'] = p['V']@roda((0, 0, 1), 90).T+[x, 0, 0]; s.disco(r, (0, 0, 0), 'face', n=28); p = s.P[-1]; p['V'] = p['V']@roda((0, 0, 1), -90).T-[x, 0, 0]
    def pa_(C, R, onde, esp=.02): s.placa(C, esp, .025, .008, (), 'pa', onde=onde, R=R, passo=.25)
    if forma in ('roda', 'roda-flor'):
        s.gira_([(-.055, .36), (-.06, .43), (-.03, .45), (.03, .45), (.06, .43), (.055, .36), (-.055, .36)], 36, 'corpo', eixo=X); s.corpo([(-.09, .05), (-.07, .10), (.07, .10), (.09, .05)], 16, None, eixo=X, cor='d', liso=True); [O(.05, 9, None, (k*.09, 0, 0), m=7, cor='c') for k in (-1, 1)]
        if forma == 'roda': [s.cano([(0, np.sin(g)*.07, np.cos(g)*.07), (0, np.sin(g)*.22, np.cos(g)*.22), (0, np.sin(g)*.38, np.cos(g)*.38)], [.036, .026, .036], 7, None, 5, cor='d') for g in np.arange(8)*np.pi/4]
        else: [s.placa(suave(np.array([(0, .05), (.07, .15), (.085, .27), (0, .385), (-.085, .27), (-.07, .15)]), 20), .026, .02, .010, (), None, 'b', R=roda(X, g)@roda((0, 0, 1), 90), passo=.3) for g in np.arange(6)*60]
    if forma == 'roda-cheia': s.gira_([(-.06, .34), (-.07, .43), (-.03, .45), (.03, .45), (.07, .43), (.06, .34)], 36, 'corpo', eixo=X); face(.36, .052); s.corpo([(-.11, .04), (-.09, .09), (.09, .09), (.11, .04)], 16, None, eixo=X, cor='c', liso=True)
    if forma == 'trilho': s.gira_([(-.08, .20), (-.085, .36), (-.06, .375), (-.035, .33), (.05, .32), (.06, .30), (.05, .24)], 32, 'corpo', eixo=X); face(.25, .045); s.corpo([(-.09, .04), (-.07, .08), (.07, .08), (.09, .04)], 14, None, eixo=X, cor='c', liso=True)
    if forma in ('helice', 'catavento'):
        n = 3 if forma == 'helice' else 6; C = suave(np.array([(-.05, .06), (-.14, .34), (-.13, .62), (0, .78), (.12, .60), (.10, .30), (.05, .06)]), 28) if n == 3 else suave(np.array([(-.04, .06), (-.20, .40), (-.16, .62), (0, .70), (.16, .62), (.20, .40), (.04, .06)]), 26); [pa_(C, roda((0, 1, 0), g)@roda((0, 0, 1), 24), (0, 0, 0)) for g in np.arange(n)*360/n]; s.corpo([(-.10, .08), (-.04, .11), (.06, .10), (.14, .05), (.17, .004)], 18, None, eixo=(0, 1, 0), cor='c', liso=True); s.gira = 28
    if forma == 'remo': s.cano([(-.62, 0, .28), (0, 0, 0), (.9, 0, -.40)], [.032, .030, .028], 9, 'corpo', 10); s.corpo([(0, .045), (.05, .05), (.10, .03)], 10, None, (-.66, 0, .30), (-.9, 0, .4), True, 'c'); s.argola(.045, .014, 0, None, 'c', 14, 6); s.P[-1]['V'] = s.P[-1]['V']@roda((0, 1, 0), 66).T; pa_(suave(np.array([(-.03, 0), (-.13, -.20), (-.14, -.46), (0, -.62), (.14, -.46), (.13, -.20), (.03, 0)]), 32), np.stack([[0, 1., 0], un(np.array([-.40, 0, -.9])), un(np.array([-.9, 0, .40]))], 1), (.86, 0, -.38)); s.gira = 10
    if forma == 'leme': s.cano([(0, 0, .30), (0, 0, -.9)], .045, 9, None, 4, cor='d'); pa_(suave(np.array([(.0, .05), (.30, .0), (.46, -.34), (.44, -.78), (.20, -.96), (0, -.92)]), 34), roda((0, 0, 1), 90), (0, 0, 0), .03); s.cano([(0, 0, .28), (0, -.34, .36), (0, -.72, .34)], [.04, .035, .03], 8, 'corpo', 9)
    if forma == 'timao': s.tubo([(np.sin(g)*.26, 0, np.cos(g)*.26) for g in np.arange(32)*np.pi/16], .032, 9, 'corpo', volta=True, liso=True, lado=(0, 1, 0)); [(s.cano([(np.sin(g)*.05, 0, np.cos(g)*.05), (np.sin(g)*.24, 0, np.cos(g)*.24), (np.sin(g)*.38, 0, np.cos(g)*.38)], [.022, .018, .024], 7, None, 5, cor='d'), O(.032, 8, None, (np.sin(g)*.38, 0, np.cos(g)*.38), m=6, cor='d')) for g in np.arange(8)*np.pi/4]; s.corpo([(-.04, .05), (-.02, .075), (.02, .075), (.04, .05)], 16, None, eixo=(0, 1, 0), cor='c', liso=True); s.gira = 24
    if forma.startswith('asa'):
        k = -1 if forma.endswith('esquerda') else 1; L = ((94, 1.95, .46, 16), (106, 1.75, .44, 13), (120, 1.45, .42, 10), (136, 1.10, .40, 7), (154, .80, .36, 4)); [s.folhona((.02+.05*i, .05+.07*i, -.012*i), g, c_, l_, e, .22, 'pa', m=9, perfil=(.55, .8, .95, 1, .9, .65, .04), calha=.06) for i, (g, c_, l_, e) in enumerate(L)]; s.cano([(0, 0, .03), (.55, -.06, .20), (1.15, -.04, .30), (1.75, .06, .28)], [.085, .07, .05, .015], 9, 'corpo', 14); O(.10, 11, None, (0, 0, .03), m=8, cor='c')
        if k < 0:
            for p in s.P: p['V'] = p['V']*[-1, 1, 1]; p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
        s.gira, s.alto = 24*k, 55
    for p in s.P: p['V'] = p['V']*tam
    return s.fim(pinta, enfeita, pa='b', face='b', corpo='a')
# ---- adorno: o que enfeita, leva no ar ou protege. Origem onde prende
class Adorno(Carro):
    gira, alto, solto = 34, 10, True
    AREAS = dict(pano=(20, 20, 980, 560, 'VELA, BALÃO OU TOLDO', 'vela: vista de frente|balão e toldo: dá a volta, em cima o alto'), corpo=(20, 600, 480, 295, 'MASTRO OU CAIXA', 'dá a volta'), detalhe=(520, 600, 480, 295, 'BANDEIRA', 'vista de lado|presa à esquerda'))
def adorno(nome, cores, forma='vela-ponta', pinta=None, enfeita=None):
    s = Adorno(nome, 'adorno', cores); s.E = {}; s.ESTICA = dict(pano=1., corpo=1., detalhe=1.); O, G_ = s.ovo, s.gira_; u = np.linspace(-1, 1, 13); v = np.linspace(0, 1, 13)
    def mastro(h, r=.065): s.cano([(0, 0, 0), (0, 0, h*.5), (0, 0, h)], [r, r*.9, r*.6], 10, 'corpo', 8); s.corpo([(0, r*1.9), (.05, r*1.9), (.10, r*1.1)], 14, None, cor='d', liso=True); O(r*1.15, 10, None, (0, 0, h+.03), m=7, cor='c')
    def bandeira(p, L=.55, h=.26, cor=None): s.dupla([[(.05*np.sin(a*5)*a+p[0], p[1]+a*L, p[2]-h/2+b*h*(1-.75*a)+.03*np.sin(a*4)) for a in v] for b in (1, .5, 0)], (1, 0, 0), None if cor else 'detalhe', None if cor else (lambda x, y, z, d: ((y-p[1])/L, .5-(z-p[2])/h)), cor)
    def cordas(r0, r1, z1, n=8, k=0): [s.cano([(*U(g, r0*(1+QUAD(np.radians(g)) if k else 1))[:2], 0), (*U(g, (r0+r1)/2)[:2], z1*.5), (*U(g, r1)[:2], z1)], .014, 5, None, 5, cor='d') for g in np.arange(n)*360/n+(360/n/2)]
    if forma == 'vela-ponta':
        mastro(3.3); s.cano([(0, .02, .62), (0, 1.0, .58), (0, 1.95, .62)], [.045, .04, .03], 8, None, 8, cor='d'); A = lambda d: [[(.34*np.sin(np.pi*b)**.8*np.sin(np.pi*min(a*1.15, 1))*(1-b*.3)+.02, .07+a*(1.84*(1-b)**.85+.03), .68+b*2.45+.10*a*(1-b)) for a in v] for b in v[::-1]]; s.dupla(A(1), (1, 0, 0), 'pano', lambda x, y, z, d: (.5+d*(y-1.0)/2.6*.57*1.0, 1-(z-.66)/2.55)); s.ESTICA['pano'] = 1.; bandeira((0, .05, 3.22)); s.gira = 62
    if forma == 'vela-cheia':
        mastro(3.5); [s.cano([(-w, 0, z), (0, -.02, z+.02), (w, 0, z)], [.03, .045, .03], 8, None, 8, cor='d') for z, w in ((3.10, .98), (1.05, 1.14))]; A = [[(a*(1.06-.16*b), -.07-.52*np.sin(np.pi*(.10+.80*b))*(1-.55*a*a), 1.08+b*2.0+.12*(1-b)*(1-a*a)) for a in u] for b in v[::-1]]; s.dupla(A, (0, -1, 0), 'pano', lambda x, y, z, d: (.5+x/2.2*.57*1.07*(1 if d > 0 else -1), 1-(z-1.05)/2.06)); bandeira((0, .05, 3.42)); s.gira = 30
    if forma == 'vela-folha':
        s.cano([(0, .10, 0), (0, -.05, 1.1), (0, -.02, 2.2), (0, .30, 3.25), (0, .46, 3.45)], [.075, .06, .05, .025, .01], 10, 'corpo', 22); w = solta([.03, .55, .92, .98, .74, .36, .015], 15); q = np.linspace(0, 1, 15); ey = lambda b: -.06+.42*b**2.4; A = [[(a*w[j], ey(b)-.30*np.sin(np.pi*b)*(1-a*a)-.09, .72+b*2.66) for a in u] for j, b in list(enumerate(q))[::-1]]; s.dupla(A, (0, -1, 0), 'pano', lambda x, y, z, d: (.5+x/2.0*.43*(1 if d > 0 else -1), 1-(z-.70)/2.70)); [s.folhona((0, .06, .16), g, .42, .22, 40, .5, cor='b', m=6) for g in (70, -80, 170)]; s.corpo([(0, .14), (.05, .14), (.10, .08)], 14, None, (0, .10, 0), cor='d', liso=True); s.gira = 30
    if forma in ('balao', 'balao-gota', 'balao-flor'):
        n = dict(zip(('balao', 'balao-gota', 'balao-flor'), (12, 8, 6)))[forma]; PF = {'balao': [(1.55, .42), (1.75, .62), (2.5, 1.45), (3.5, 2.0), (4.5, 1.90), (5.3, 1.25), (5.62, .45), (5.66, .005)], 'balao-gota': [(1.5, .36), (1.9, .78), (2.7, 1.55), (3.5, 1.78), (4.4, 1.42), (5.2, .72), (5.9, .22), (6.3, .005)], 'balao-flor': [(1.5, .40), (1.7, .70), (2.3, 1.55), (3.1, 2.05), (3.9, 2.02), (4.5, 1.48), (4.75, .60), (4.72, .005)]}[forma]; P_ = curva(np.array(PF), 20); P_[:, 1] = np.maximum(P_[:, 1], .005); amp = .05 if n > 6 else .11
        G_(P_, n*5 if n > 6 else 48, 'pano', onda=lambda g: amp*(abs(np.cos(g*n/2))**.7-.6)); s.argola(.42, .05, 1.52, None, 'd', 24, 7); cordas(.66, .40, 1.5, 8, 1); s.corpo([(0, .10), (.05, .14), (.22, .12), (.26, .07)], 14, None, (0, 0, .95), cor='d', liso=True); O(.11, 12, None, (0, 0, 1.27), (1, 1, 1.5), 8, 'c'); O(.09, 10, None, (0, 0, P_[-1, 0]+.02), m=7, cor='c'); [s.viga((*U(g, .10)[:2], 1.0), (*U(g, .42)[:2], 1.50), .015, None, 'd', 5) for g in (45, 135, 225, 315)]; s.alto = 2
    if forma == 'balao-comprido':
        L = curva(np.array([(-2.9, .005), (-2.7, .36), (-1.9, .95), (-.4, 1.22), (1.0, 1.08), (2.2, .58), (2.9, .12), (2.98, .005)]), 24); L[:, 1] = np.maximum(L[:, 1], .005); G_([(-a, b) for a, b in L[::-1]], 40, 'pano', onde=(0, 0, 2.7), eixo=(0, -1, 0), onda=lambda g: .035*(abs(np.cos(g*5))**.7-.6)); [s.cano([(k*.72, y, 0), (k*.95, y, 1.2), (k*np.interp(y, *L.T)*.92, y, 2.35)], .018, 5, None, 7, cor='d') for k in (-1, 1) for y in (-1.3, -.2, .9)]; O(.13, 12, None, (0, -2.92, 2.7), m=8, cor='c')
        [s.placa(suave(np.array([(0, .30), (.55, .40), (.98, .92), (1.02, 1.22), (.62, 1.08), (.16, .62)]), 30), .04, .05, .01, (), None, 'b', (0, 1.85, 2.7), roda((0, 1, 0), g)@roda((0, 0, 1), 90), .25) for g in (0, 90, 180, 270)]; s.gira, s.alto = 52, 8
    if forma == 'toldo':
        for x in (-.62, .62):
            for y in (-.72, .72): s.cano([(x, y, 0), (x*1.02, y, .8), (x, y, 1.62)], .032, 8, 'corpo', 6); O(.05, 9, None, (x, y, 1.70), m=7, cor='c')
        a = np.linspace(-1, 1, 41); A = [[(x*.78, y*.90, 1.60+.36*(1-x*x)**.8-(0 if not b else .17+.05*abs(np.cos(y*6*np.pi/2)))) for y, b in [(q, 0) for q in np.linspace(-1, 1, 41)]] for x in np.linspace(-1, 1, 17)]; A = np.array(A); ab = np.array([[(k*.80, y*.90, 1.60-.15-.06*abs(np.cos(y*5*np.pi/2))) for y in np.linspace(-1, 1, 41)] for k in (-1, 1)]); A = np.concatenate([ab[:1], A, ab[1:]]); N = np.array([[(-1, 0, .1)]*41]+[[(x*1.1, 0, 1)]*41 for x in np.linspace(-1, 1, 17)]+[[(1, 0, .1)]*41]); [s.pele(A+un(N)*d*.01, N*d, 'pano', liso=True) for d in (1, -1)]; s.ESTICA['pano'] = (2.3/560)/(1.8/980); s.alto = 22
    if forma in ('lanterna', 'lanterna-gancho'):
        z = 0 if forma == 'lanterna' else .62; z and (s.cano([(0, 0, 0), (0, 0, .7), (0, -.10, 1.02), (0, -.32, 1.06), (0, -.40, .96)], [.035, .03, .028, .024, .018], 8, 'corpo', 18), s.corpo([(0, .075), (.03, .075), (.06, .04)], 12, None, cor='d', liso=True)); o = (0, -.40 if z else 0, z-.10 if z else 0); G_([(0, .005), (0, .12), (.04, .13), (.07, .10)], 18, None, 'd', o); G_([(.07, .10), (.14, .145), (.24, .15), (.32, .11)], 18, None, 'c', o); G_([(.32, .15), (.35, .15), (.42, .07), (.46, .02), (.465, .005)], 18, None, 'd', o); [s.cano([np.array(o)+U(g, .125, .05), np.array(o)+U(g, .172, .19), np.array(o)+U(g, .135, .33)], .012, 5, None, 6, cor='d') for g in (45, 135, 225, 315)]; s.E['luz'] = tuple(np.array(o)+[0, 0, .2])
    if forma == 'flamula': s.cano([(0, 0, 0), (0, 0, 1.5)], [.03, .02], 8, 'corpo', 4); O(.045, 9, None, (0, 0, 1.53), m=7, cor='c'); bandeira((0, .03, 1.28), .95, .42); s.gira = 62
    if forma == 'boia':
        [s.tubo([(.045, np.sin(x)*.30, -.38+np.cos(x)*.30) for x in np.linspace(i*np.pi/4, (i+1)*np.pi/4, 7)], .085, 11, None, 'ca'[i % 2], liso=True, lado=(1, 0, 0)) for i in range(8)]; s.cano([(.02, 0, .02), (.05, 0, -.08)], .02, 6, None, 3, cor='d'); s.gira = 66
    if forma == 'ancora': s.cano([(.06, 0, -.16), (.06, 0, -.85)], [.035, .045], 9, None, 4, cor='d'); s.tubo([(.06, np.sin(x)*.075, -.09+np.cos(x)*.075) for x in np.arange(16)*np.pi/8], .022, 7, None, 'd', volta=True, liso=True, lado=(1, 0, 0)); s.cano([(.06, -.22, -.25), (.06, .22, -.25)], [.028, .032, .028], 8, None, 4, cor='d'); s.cano([(.06, -.36, -.58), (.06, -.27, -.80), (.06, 0, -.92), (.06, .27, -.80), (.06, .36, -.58)], [.008, .05, .055, .05, .008], 9, None, 18, cor='d'); s.cano([(.02, 0, .03), (.05, 0, -.03)], .024, 7, None, 3, cor='c'); s.gira = 66
    if forma == 'carga':
        s.caixa((.52, .46, .42), (-.20, .08, 0), dict(frente='corpo', lado='corpo', costas='corpo', topo='corpo'), 'd', ch=.05); s.massa(.24, (.28, .02, .22), (1, .95, 1.1), None, 12, 8, 3, .06, 'a'); s.P[-1]['V'][:, 2] = np.maximum(s.P[-1]['V'][:, 2], 0); s.corpo([(0, .05), (.05, .075), (.10, .10)], 10, None, (.28, .02, .43), cor='a', liso=True); s.argola(.065, .018, .46, None, 'c', 14, 6, (.28, .02)); s.corpo([(0, .10), (.04, .12), (.52, .12), (.56, .10)], 14, None, (-.46, .0, .54), (1, 0, .0), True, 'b'); [s.tubo([(x, np.cos(g)*.128, .54+np.sin(g)*.128) for g in np.arange(16)*np.pi/8], .016, 6, None, 'c', volta=True, liso=True, lado=(1, 0, 0)) for x in (-.32, -.06)]; s.alto = 20
    s.E.setdefault('topo', (0, 0, max(p['V'][:, 2].max() for p in s.P))); return s.fim(pinta, enfeita, corpo='d', detalhe='c', pano='a')
# ---- proa: a figura da frente, sempre um Soulmonster, entalhada em madeira ou metal
class Proa(Estatua):
    gira, alto, solto = 34, 10, True
    AREAS = dict(figura=(20, 20, 980, 490, 'SOULMONSTER', 'a pintura dele, em tons de madeira|sai sozinha: pinte por cima só se precisar'), base=(20, 530, 980, 180, 'SUPORTE', 'dá a volta|a frente fica no meio'))
def proa(nome, cores, forma='dober', pinta=None, enfeita=None, pose=None, tam=.75, alvo=6000):
    from escultura import escultura, pedra, tons; s = Proa(nome, 'proa', cores); s.E = {}; V, T, uv, im = escultura(forma, pose, alvo); corte = tons(im, uv); V = V*(tam/np.ptp(V[:, 2])); pe = V[V[:, 2] < .16*tam]; r = max(.16, np.hypot(pe[:, 0], pe[:, 1]).max()*1.05)
    s.gira_([(-.12, r*.45), (-.06, r*.70), (0, r*1.02), (.04, r*1.06), (.07, r), (.07, .005)], 26, 'base'); s.P.append(dict(V=V+[0, 0, .065], T=T, U=uv, area='figura', cor=None, liso=True, W=None))
    def tudo(o): x, y, w, h = s.AREAS['figura'][:4]; s.folha.paste(pedra(im, (w-5, h-5), s.C['a'], corte), (x+2, y+2)); pinta and pinta(o)
    s.ESTICA = dict(figura=1., base=s.ESTICA['base']); s.E.update(topo=(0, 0, tam+.07)); return s.fim(tudo, enfeita, base='d')
BASES = dict(casco=(casco, 'canoa bote folha barco jangada cesto carroca carruagem bonde treno nave'), assento=(assento, 'tabua banco sofa almofada concha piloto bicho'), motor=(motor, 'roda roda-flor roda-cheia trilho helice catavento remo leme timao asa-direita asa-esquerda'), adorno=(adorno, 'vela-ponta vela-cheia vela-folha balao balao-gota balao-flor balao-comprido toldo lanterna lanterna-gancho flamula boia ancora carga'), proa=(proa, 'dober grifim rabbito najarcal_bebe corolho lupisco'))
def monta_(c, L, x=0., y=0., giro=0., z=0.):
    """poe o casco e as pecas no lugar: L = [(peca, 'encaixe')] ou [(peca, (x, y, z, giro))]. Serve em masmorra.cena"""
    R = roda((0, 0, 1), giro); o = [(c, x, y, giro, z)]
    for p, e in L: q = c.E[e] if isinstance(e, str) else e; w = R@np.array(q[:3]); o.append((p, x+w[0], y+w[1], giro+(q[3] if len(q) > 3 else 0), z+w[2]))
    return o
def em_cena():
    from criatura import Criatura; M = {}; B = {k: f for k, (f, _) in BASES.items()}
    def o(k, f): M.setdefault((k, f), B[k](f, LISA, f)); return M[k, f]
    D, R_ = Criatura('dober'), Criatura('rabbito'); W = lambda f, n: [(o('motor', f), f'roda{i+1}') for i in range(n)]
    L = monta_(o('casco', 'barco'), [(o('adorno', 'vela-cheia'), 'mastro'), (o('motor', 'timao'), 'timao'), (o('motor', 'leme'), 'leme'), (o('proa', 'grifim'), 'proa'), (o('adorno', 'ancora'), 'ancora'), (o('assento', 'banco'), 'assento1'), (o('adorno', 'lanterna'), 'lanterna')], -6.5, 7.5, 55)
    L += monta_(o('casco', 'cesto'), [(o('adorno', 'balao'), 'balao'), (R_, (0, 0, .5, 20))], .6, 8.2, 20, 1.4)+monta_(o('casco', 'nave'), [(o('motor', 'asa-direita'), 'asa_direita'), (o('motor', 'asa-esquerda'), 'asa_esquerda'), (o('motor', 'helice'), 'helice'), (o('assento', 'piloto'), 'assento1'), (o('motor', 'timao'), 'timao')], 7.0, 8.0, 40)
    L += monta_(o('casco', 'bonde'), [*W('trilho', 4), *[(o('assento', 'banco'), f'assento{i}') for i in (1, 2, 3)], (o('adorno', 'flamula'), 'flamula')], 6.2, .6, 62)+monta_(o('casco', 'carroca'), [*W('roda', 2), (o('adorno', 'carga'), 'carga'), (o('assento', 'tabua'), 'assento1'), (D, 'puxa')], -1.6, .6, 48)
    L += monta_(o('casco', 'jangada'), [(o('adorno', 'vela-folha'), 'mastro'), (o('assento', 'almofada'), 'assento1'), (o('motor', 'leme'), 'leme')], -8.0, -1.8, 40)+monta_(o('casco', 'bote'), [(o('motor', 'remo'), 'remo1'), (o('motor', 'remo'), 'remo2'), (o('assento', 'tabua'), 'assento1'), (o('adorno', 'lanterna'), 'lanterna')], -3.4, -5.6, 50)+monta_(o('casco', 'carruagem'), [*W('roda-flor', 4), (o('assento', 'sofa'), 'assento1'), (o('assento', 'tabua'), 'assento2')], 2.6, -5.0, 50)
    return cena(L, 0, 26, 2000, 1400, arq=f'{AQ}/_prova/transporte_em_cena.jpg')
# ---- todo casco com pecas em todos os encaixes, para conferir se cada uma cai no lugar
CHEIO = dict(roda='roda', assento='banco', remo='remo', leme='leme', timao='timao', helice='helice', asa_direita='asa-direita', asa_esquerda='asa-esquerda', mastro='vela-ponta', balao='balao', toldo='toldo', lanterna='lanterna', flamula='flamula', ancora='ancora', carga='carga', proa='rabbito')
TROCA = {('bonde', 'roda'): 'trilho', ('bonde', 'timao'): 'timao', ('canoa', 'assento'): 'almofada', ('bote', 'assento'): 'tabua', ('folha', 'assento'): 'tabua', ('nave', 'assento'): 'piloto', ('cesto', 'assento'): 'bicho', ('barco', 'mastro'): 'vela-cheia', ('jangada', 'mastro'): 'vela-folha', ('carruagem', 'assento'): 'tabua', ('carroca', 'assento'): 'tabua', ('treno', 'assento'): 'sofa', ('nave', 'balao'): 'balao-comprido'}
def completo(f, cores=LISA, ang=52, sem=('balao', 'toldo')):
    """sem = encaixes que ficam vazios quando ha mastro (toldo, mastro e balao nao cabem juntos)"""
    from criatura import Criatura; c = casco(f, cores, f); L = []; tem = {k.rstrip('0123456789') for k in c.E}
    for e in c.E:
        k = e.rstrip('0123456789'); x = TROCA.get((f, k), CHEIO.get(k))
        if k == 'puxa': L.append((Criatura('dober'), e))
        if x is None or ('mastro' in tem and k in sem): continue
        L.append((next(g for g, n in BASES.values() if x in n.split())(x, cores, x, **(dict(tam=.7 if k == 'assento' else .5) if f == 'canoa' and k in ('assento', 'proa') else {})), e))
    return cena(monta_(c, L), ang, 22, 760, 620)
def inteiros():
    """_prova/transporte_montado.jpg"""
    from concurrent.futures import ProcessPoolExecutor; N = BASES['casco'][1].split()
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(completo, N))
    im = Image.new('RGB', (760*4, 660*3), '#e8ecf2'); d = ImageDraw.Draw(im)
    for i, (q, n) in enumerate(zip(R, N)): im.paste(q, (i % 4*760, i//4*660)); d.text((i % 4*760+380, i//4*660+640), n, font=fonte(26), fill='#3b2140', anchor='mm')
    im.save(f'{AQ}/_prova/transporte_montado.jpg', quality=90); print(len(R), 'montados')
if __name__ == '__main__': inteiros() if 'montado' in sys.argv else em_cena()
