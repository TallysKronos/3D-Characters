"""Os tres guardas de rota: corpo, rosto e pintura de uniforme/ mais o que so eles tem: quepe, capa com ossos, oculos e emblema, cabelo, bigode, barba e brincos.
uso: python guarda.py nome  -> _dados/nome.pkl e saida/nome/*.png"""
import os, sys, pickle, numpy as np
import medidas_g as mg
from base import *
import medidas, corpo, cabeca, cabelo, montagem, pintar, raster
from pintar import dseg, sdf, risco, rgb
from PIL import Image
AQ = mg.AQ; montagem.TAM['uniforme'] = 2048; G = np.radians
def sup(w, f, b, a, n, d=0.):
    """ponto da elipse cheia: (x, perfil)"""
    S, C = np.sin(G(a)), np.cos(G(a)); m, h = (f+b)/2, (b-f)/2+d; return (w+d)*np.sign(S)*abs(S)**(2/n), m-h*np.sign(C)*abs(C)**(2/n)
class Capa:
    """superficie da capa: angulo a (0 = frente, positivo = esquerda da pessoa) e fracao t da gola a barra; na longa, u = 0 a 1 continua da linha da manta ate o chao"""
    def __init__(s, D, corpo=None):
        s.corpo = corpo; c = s.c = D['capa']; s.D = D; s.n = c['n']; q = lambda T, k=1: curva([t[0] for t in T], [t[k] for t in T]); s.w, s.f, s.b, s.h = q(c['larg']), q(c['frente']), q(c['costas']), q(c['barra']); s.L = c['longa']; s.a0 = s.L['a'] if s.L else 180.; s.y0 = c['gola'][0]; s.tomba = curva([0, 60, 120, 180], [18, 0, -9, -8])
        if s.L: s.hl = q(s.L['barra']); s.ae = curva([330, 380, 452, 564, 690, 826], [100, 119, 127, 121, 115, 112])
    def topo(s, a): return s.y0+float(s.tomba(min(abs(a), 180)))
    def fim(s, a): return float(s.h(min(abs(a), s.a0)))
    def ponto(s, a, t):
        y0, y1 = s.topo(a), s.fim(a); y = y0+(y1-y0)*t; e = y-float(s.tomba(min(abs(a), 180)))*(1-t)**2; x, p = sup(*[float(g(e)) for g in (s.w, s.f, s.b)], a, s.n if abs(a) < 90 else s.n-.3*min((abs(a)-90)/40, 1)); return s.fora(np.array([x, p, y]))
    def fora(s, q, folga=5.):
        """empurra o ponto para fora da jaqueta"""
        if s.corpo is None: return q
        A = s.corpo; r = np.hypot(q[0], q[1]-s.D['ym']); f = np.degrees(np.arctan2(q[0], -(q[1]-s.D['ym']))); d = abs((A[:, 1]-f+180) % 360-180); k = (d < 16) & (abs(A[:, 0]-q[2]) < 13)
        if not k.any(): return q
        m = A[k, 2].max()+folga; e = max(1, m/max(r, 1)); return np.array([q[0]*e, (q[1]-s.D['ym'])*e+s.D['ym'], q[2]])
    def baixo(s, a, u):
        q = np.sign(a); a = abs(a); y0, y1 = s.fim(a), float(s.hl(a)); y = y0+(y1-y0)*u; k = (a-s.a0)/(180-s.a0); e = float(s.ae(y)); d = 1.6*np.sin(k*np.pi*5.5+.6)*min(1, u*2.2)*4; x, p = sup(*[float(g(y)) for g in (s.w, s.f, s.b)], e+(180-e)*k, s.n, d if 0 < k < 1 else d*.0); e = 1-.27*float(suave(708, 816, y))*(1-k)**.6; r = np.array([x*q*e, p, y])
        if u >= .32: return r
        return r+(s.ponto(a*q, 1.)-s.baixo0(a*q))*float(suave(.32, 0, u))
    def baixo0(s, a): x, p = sup(*[float(g(s.fim(a, ))) for g in (s.w, s.f, s.b)], float(s.ae(s.fim(a)))+(180-float(s.ae(s.fim(a))))*(abs(a)-s.a0)/(180-s.a0), s.n); return np.array([x*np.sign(a), p, s.fim(a)])
class CorpoG(corpo.Corpo):
    def __init__(s, D): super().__init__(D); s.quepe(); s.capa(); s.liso(); s.virilha(); s.oculos_(); s.emblema()
    def P(s, q): q = np.asarray(q, float); return np.stack([q[..., 0], s.yy(q[..., 1]), s.zy(q[..., 2])], -1)
    def dragonas(s): pass
    def puxador(s): y = s.D['puxador'][2]; s.J['ZipperPull'] = ('Chest', s.P((0, s.D['gola']['alto'][0][1]-4, y)))
    def oculos(s): pass
    def liso(s):
        """profundidade da frente da capa (px do perfil) em cada (x, y): e nela que oculos e emblema se apoiam"""
        X, Y = np.meshgrid(np.linspace(0, 90, 46), np.linspace(s.D['capa']['gola'][0]+8, s.D['capa']['barra'][4][1]+10, 60)); P = np.array([s.cp.ponto(a, t) for a in np.linspace(0, 75, 40) for t in np.linspace(0, 1, 40)]); s.sf = lambda x, y: float((lambda d: (P[:, 1]*np.exp(-d/18)).sum()/np.exp(-d/18).sum())((P[:, 0]-abs(x))**2+(P[:, 2]-y)**2+1e-3))
    def bolsa(s):
        n = len(s.pecas); super().bolsa(); b = s.D['bolsa']; cx, cy = b['c']; y0 = s.D['cinto']['y'][1]; k = max(0, s.frente(cx, y0, 0)[1]-s.frente(cx, cy+b['h'], 0)[1]); z0 = s.zy(y0)
        for p in s.pecas[n:]: p.V[:, 1] -= k*np.clip((z0-p.V[:, 2])/(cy+b['h']-y0), 0, 1.05)
    def virilha(s):
        for p in s.pecas:
            if p.nome.startswith('perna'): p.semC = list(range(16))+[i for i in range(16, 32) if abs(p.V[i][0]) < s.D['perna'][0][1]*.45]
    def oculos_(s):
        o = dict(s.D['oculos']); o['p'] = min(s.sf(o['c'][0], o['c'][1]+dy) for dy in (-10, 0, 10))-5; W = lambda V: [{'Goggles': 1.} for _ in V]; c = s.P((-o['c'][0], o['p'], o['c'][1])); g = G(o['giro']); n = norma([-np.sin(g), -np.cos(g), o['sobe']]); t = norma(np.cross(n, [0, 0, 1.])); t = t if t[0] > 0 else -t; up = np.cross(t, n); up = up if up[2] > 0 else -up; r = G(7); t, up = t*np.cos(r)-up*np.sin(r), up*np.cos(r)+t*np.sin(r); an = np.arange(18)*20.
        el = lambda a, b, z, e=2.2: [c+t*a*np.sign(np.cos(G(x)))*abs(np.cos(G(x)))**(2/e)+up*b*np.sign(np.sin(G(x)))*abs(np.sin(G(x)))**(2/e)+n*z for x in an]
        (a, b), (l, h) = o['a'], o['l']; V, F, U = anel(np.array([el(a*.86, b*.84, -13), el(a*.98, b*.98, -7), el(a, b, 1), el(a*.94, b*.92, 6), el(l*1.06, h*1.08, 7.5), el(l*.99, h*.99, 4.5)]), fora=lambda K: K-(c-n*8)); s.par(Peca('aro', 'aro', 'uniforme', V, F, U, 2.2, W(V))); s.eixo_o = (c, t, up)
        V, F, U = anel(np.array([el(l*1.01, h*1.01, 4.3), el(l*.7, h*.7, 6.6), el(l*.25, h*.25, 7.6)]), tampa1=True, fora=n); s.par(Peca('lente', 'lente', 'uniforme', V, F, U, 3.4, W(V)))
        x = o['c'][0]-a*.90; y = o['c'][1]; p = o['p']-7; q = 5.5; V, F, U = anel(np.array([[s.P((xx, p+dp, y+dy)) for dp, dy in ((-4, -q), (-6, 0), (-4, q), (6, q), (6, -q))] for xx in (-x-3, -x*.4, x*.4, x+3)])); s.add(Peca('ponte', 'aro', 'uniforme', V, F, U, 1.8, W(V)))
        # tira: sai do aro e some debaixo da pele da gola e da capa
        C = np.array([s.P((-o['c'][0]-a*.72, o['p']+15, y-1)), s.P((-o['c'][0]-a*1.12, o['p']+31, y-5)), s.P((-o['c'][0]-a*1.25, o['p']+50, y-9))]); V, F, U = anel(tubo(C, 7, 2.4, [0, 0, 1], 6)); s.par(Peca('tira', 'tira', 'uniforme', V, F, U, 1.4, W(V)))
    def emblema(s):
        e = s.D['emblema']; W = lambda V: [{'Goggles': 1.} for _ in V]; k = e['asa']/47; dx, dy = e['d']; y0 = e['y']; ys = np.linspace(y0-dy, y0+dy, 5); pf = np.polyfit(ys, [s.sf(0, y) for y in ys], 1); pr = lambda y: np.polyval(pf, y)-4; bx = np.linspace(0, e['asa']+3, 8); bd = np.maximum.accumulate(np.array([min(s.sf(x, y0+q) for q in (-10*k, 0, 8*k))-s.sf(0, y0) for x in bx])); bd = np.minimum(bd-bd[0], bx**1.35*.055); cv = lambda x: np.interp(abs(x), bx, bd)-1.2*(abs(x) > 5)
        def placa(pts, z, esp, tipo, nome, bisel=.86, d=2.6):
            Q = np.array(pts, float); m = Q.mean(0); L = [[s.P((m[0]+(q[0]-m[0])*r, pr(m[1]+(q[1]-m[1])*r)-z-h+.0*q[0], m[1]+(q[1]-m[1])*r)) for q in Q] for r, h in ((.97, -3), (1, 0), (1, esp*.6), (bisel, esp))]; L = np.array(L); L[..., 1] += cv(L[..., 0]); V, F, U = anel(L, tampa1=True, fora=lambda K: K-s.P((m[0], pr(m[1])+4, m[1]))-[0, cv(m[0]), 0]); return Peca(nome, tipo, 'uniforme', V, F, U, d, W(V))
        asa = [(6, -4), (20, -10), (34, -15), (47, -19), (45.5, -11), (42, -7.5), (42.5, -2), (37, 1.5), (36, 6), (27, 7.5), (22, 11), (6, 8)]; s.par(placa([(-x*k, y0+y*k-2) for x, y in asa], 0, 3.2, 'asa', 'asa', .9)); s.add(placa([(0, y0-dy), (dx*.5, y0-dy*.42), (dx, y0), (dx*.5, y0+dy*.45), (0, y0+dy), (-dx*.5, y0+dy*.45), (-dx, y0), (-dx*.5, y0-dy*.42)], 3.4, 4, 'losango', 'losango', .82, 3.2))
    # ---------- quepe: aneis inclinados, aba, cordao, botoes e escudo
    def anelq(s, q, a, d=0., n=2.12):
        pf, yf, pb, yb, w = q; S, C = np.sin(G(a)), np.cos(G(a)); k = np.sign(C)*abs(C)**(2/n); h = (pb-pf)/2+d; m = (pf+pb)/2; t = .5-.5*k; return s.P(((w+d)*np.sign(S)*abs(S)**(2/n)+s.D['cxh']-s.D['cx'], m-h*k, yf+(yb-yf)*t+s.arco(a, q)))
    def arco(s, a, q): return s.sobe*max(np.cos(G(a)), 0)*(1-np.cos(G(a)))*4*q[-1]/60*(1 if len(q) == 5 else 0)*0
    def quepe(s):
        s.sobe = 0; Q = s.D['quepe']; A = [tuple(r) for r in Q['aneis']]; th = np.arange(32)*11.25; H = lambda V: [{'Head': 1.} for _ in V]; r0, r1, r2 = A[:3]
        # faixa de baixo: na frente ela sobe acompanhando a aba
        self = s; L = [[s.anelq(r, a) for a in th] for r in A]; L[1] = [q-[0, 0, 4*max(np.cos(G(a)), 0)] for q, a in zip(L[1], th)]; L[0] = [s.anelq((r1[0]+6, r1[1]+1, r1[2]-6, r1[3]-1, r1[4]-6), a) for a in th]; V, F, U = anel(np.array(L), tampa1=True); p = s.add(Peca('quepe', 'quepe', 'uniforme', V, F, U, 1.9, H(V)))
        # aba: chapa que sai da faixa, cai para a frente e fecha nas temporas
        tp, ty, amax = Q['ponta']; y0, y1 = Q['cordao']; yb = Q['botao'][1]; yl = lambda a: y1-1+(yb+3-y1)*(min(abs(a)/88, 1))**1.9; an = np.linspace(-amax*1.22, amax*1.22, 17); R = []
        for a in an:
            i = s.anelq(r1, a, -1.); i[2] = s.zy(yl(a)); k = max(np.cos(np.pi/2*abs(a)/(amax*1.22)), 0)**.72; x, y, z = i; ex = np.array([i[0]*(1+.10*k), s.yy(tp)+(1-k)*(i[1]-s.yy(tp)), s.zy(ty)+(1-k)*(z-s.zy(ty))+ .0]); ex[2] = z+(s.zy(ty)-z)*k+3.2*(1-np.cos(G(a*1.2)))*-k; m = (i+ex)/2+[0, 0, 4.2*k]; R.append([i, m, ex+[0, 0, 1.3*k], ex-[0, 0, 1.5*k], m-[0, 0, 4*k], i-[0, 0, 2.5*k]])
        V, F, U = anel(np.array(R).transpose(1, 0, 2), fecha=False, fora=lambda K: K-np.array([s.D['cxh']-s.D['cx'], s.yy((tp+r1[0])/2), s.zy((ty+r1[1])/2+2)])); s.add(Peca('viseira', 'viseira', 'uniforme', V, F, U, 2.2, H(V)))
        # cordao dourado: na frente e reto; dos lados desce ate o botao
        y0, y1 = Q['cordao']; pb, yb, xb, yfb = Q['botao']; cf = (r1[0]+r1[2])/2; hb = (r1[2]-r1[0])/2; ab = np.degrees(np.arccos(np.clip((cf-pb)/hb, -1, 1))); an = np.linspace(-ab, ab, 19); C = np.array([s.anelq(r1, a, 1.2) for a in an]); mid = (y0+y1)/2; w = (y1-y0)/2+.3; C[:, 2] = [s.zy(mid+(yb-mid)*(abs(a)/ab)**1.9) for a in an]
        B = tubo(C, w, 1.7, [0, 0, 1], 6); V, F, U = anel(B); s.add(Peca('cordao', 'cordao', 'uniforme', V, F, U, 2.4, H(V)))
        c = s.anelq(r1, -ab, 1.5); c[2] = s.zy(yb); n = norma((c-s.anelq(r1, -ab, -20))*[1, 1, 0]); t = norma(np.cross([0, 0, 1.], n)); L = [[c+t*r*np.cos(G(x))+np.array([0, 0, r*np.sin(G(x))])+n*z for x in np.arange(10)*36] for r, z in ((5.6, -1), (5.6, 1.6), (3.6, 3.4))]; V, F, U = anel(np.array(L), tampa1=True, fora=lambda K: K-(c-n*5)); b = Peca('botaoq', 'ouro', 'uniforme', V, F, U, 2.4, H(V)); s.add(b); X = s.D['cxh']-s.D['cx']; e = b.espelho('botaoq_e'); e.V[:, 0] += 2*X; s.add(e)
        # escudo na frente
        a, b_, w = Q['escudo']; h = b_-a; sh = [(0, 0), (.42, .13), (.93, .17), (.98, .45), (.80, .74), (.42, .93), (0, 1), (-.42, .93), (-.80, .74), (-.98, .45), (-.93, .17), (-.42, .13)]; Y = [r[1] for r in A[1:6]]; PF = [r[0] for r in A[1:6]]; f = lambda y: float(np.interp(-y, -np.array(Y), PF)); f = lambda y, f=f: min(f(y), f(b_)+(b_-y)*.20)
        L = []
        for r, z in ((1, 6), (1, -1.5), (.96, -3), (.76, -3.2), (.70, -2.2)): L.append([s.P((x*w*r+X, f(a+h*(.5+(y-.5)*r))+z-1.5+(x*r)**2*3.2, a+h*(.5+(y-.5)*r))) for x, y in sh])
        V, F, U = anel(np.array(L), tampa1=True, fora=lambda K: K-s.P((X, f((a+b_)/2)+12, (a+b_)/2))); s.add(Peca('escudo', 'escudo', 'uniforme', V, F, U, 3., H(V)))
    # ---------- capa: um tecido so, com forro e colunas de ossos
    def capa(s):
        V = np.vstack([p.V for p in s.pecas if p.nome.startswith(('casaco', 'manga'))]); X, Pp, Y = V[:, 0], V[:, 1]+s.D['sy']-s.D['ym'], s.D['sola']-V[:, 2]; c = s.cp = Capa(s.D, np.stack([Y, np.degrees(np.arctan2(X, -Pp)), np.hypot(X, Pp)], 1)); lg = c.L is not None; meia = [0, 9, 18, 28, 38, 48, 58, 68, 78, 88, 100, 112, 124, 136, 148, 160, 170, 180] if not lg else [0, 9, 18, 28, 38, 48, 58, 68, 78, 88, 94, 100, 104, 111, 118, 124, 130, 136, 143, 150, 158, 165, 173, 180]
        th = [-a for a in meia[:0:-1]]+meia; s.sens = th; TT = [0, .10, .21, .33, .46, .60, .74, .87, 1.]; UU = [0, .10, .21, .32, .43, .54, .65, .76, .87, .96, 1.] if lg else [0]
        # ossos: angulos das colunas e alturas das juntas
        s.col = [20, 56, 90, 125, 162] if not lg else [20, 56, 88, 110, 138, 168]; s.jt = [.34, .66]; s.ju = [0, .25, .5, .75] if lg else []; s.cadeias = []
        for l, k in (('e', 1), ('d', -1)):
            for i, a in enumerate(s.col):
                pai = 'Chest'; no = []; pts = [c.ponto(a*k, t) for t in s.jt]+([c.baixo(a*k, u) for u in s.ju] if lg and a >= c.a0 else []); fim = c.baixo(a*k, 1.) if lg and a >= c.a0 else c.ponto(a*k, 1.)
                for j, p in enumerate(pts): b = f'capa_{l}{i}_{j}'; s.J[b] = (pai, s.P(p)); pai = b; no.append(b)
                s.cadeias.append(dict(ossos=no, fim=s.P(fim), tipo='capa', ang=a*k))
        def peso(a, t, u=None):
            """mistura entre as duas colunas vizinhas e entre os ossos de cima e de baixo"""
            cs = [(-a_, 'd', i) for i, a_ in enumerate(s.col)][::-1]+[(a_, 'e', i) for i, a_ in enumerate(s.col)]
            if abs(a) >= s.col[-1]: x = (a-s.col[-1] if a > 0 else a+360-s.col[-1])/(360-2*s.col[-1]); par = [(1-x, 'e', len(s.col)-1), (x, 'd', len(s.col)-1)]
            else: i = max(i for i in range(len(cs)) if cs[i][0] <= a); i = min(i, len(cs)-2); x = float(suave(0, 1, (a-cs[i][0])/(cs[i+1][0]-cs[i][0]))); par = [(1-x, *cs[i][1:]), (x, *cs[i+1][1:])]
            if u is not None:                            # abaixo da manta a beira da cauda segue so a coluna comprida: a curta e uma alavanca longe demais
                c_ = [s.col[i] < c.a0 for _, _, i in par]
                if any(c_) and not all(c_): k = 1-float(suave(0, .28, u)); z = c_.index(True); w = par[z][0]*k; par = [(w if q == z else 1-w, *p[1:]) for q, p in enumerate(par)]
            r = {}
            for x, l, i in par:
                longo = lg and s.col[i] >= c.a0
                if u is None: k0 = float(suave(.10, .42, t)); k1 = float(suave(.52, .80, t)); f = [(f'capa_{l}{i}_0', k0*(1-k1)), (f'capa_{l}{i}_1', k0*k1)]; r['Chest'] = r.get('Chest', 0)+x*(1-k0)
                elif not longo: f = [(f'capa_{l}{i}_1', 1.)]
                else:
                    q = [1.]+[0.]*len(s.ju)
                    for j, v in enumerate(s.ju): k = float(suave(v-.11, v+.11, u)) if j else float(suave(-.02, .16, u)); q[j+1] = q[j]*k; q[j] *= 1-k
                    f = [(f'capa_{l}{i}_{j+1}', v) for j, v in enumerate(q)]
                for b, v in f: r[b] = r.get(b, 0)+x*v
            o = 'Left' if a > 0 else 'Right'; k = r.get('Chest', 0)*.35*float(suave(20, 80, abs(a))*suave(170, 110, abs(a)))
            if k: r['Chest'] -= k; r[o+'Shoulder'] = r.get(o+'Shoulder', 0)+k
            return quatro(r)
        s.capa_peso = peso; eixo = lambda K: np.stack([K[:, 0], K[:, 1]-s.yy((c.c['frente'][-1][1]+c.c['costas'][-1][1])/2), np.zeros(len(K))+20], 1); Z = []; pc = []
        A = np.array([[s.P(c.ponto(a, t)) for a in th[1:]] for t in TT]); V, F, U = anel(A, fora=eixo); pc.append(['manta', V, F, U, [peso(a, t) for t in TT for a in th[1:]], A, None])
        if lg:
            tl = [a for a in th if a >= c.a0]+[a+360 for a in th if a <= -c.a0 and a > -180]; ar = [a if a <= 180 else a-360 for a in tl]; B = np.array([[s.P(c.baixo(a, u)) for a in ar] for u in UU]); V, F, U = anel(B, fecha=False, fora=eixo); pc.append(['cauda', V, F, U, [peso(a, 1., u) if r else peso(a, 1.) for r, u in enumerate(UU) for a in ar], B, ar])
        # forro: a mesma superficie um pouco para dentro, junta nas bordas
        for nome, V, F, U, W, A_, _ in pc:
            p = s.add(Peca(nome, 'capa', 'uniforme', V, F, U, 1.05, W, grupo='capa'))
            if nome == 'cauda': p.semC = range(len(V))       # pano comprido torce: o contorno de tinta furava o forro; aqui a linha da borda e pintada
        N = {}; ch = lambda v: tuple(np.round(v, 2))
        for nome, V, F, U, W, A_, _ in pc:
            for f, q in zip(F, normais_faces(V, F)):
                for i in f: N[ch(V[i])] = N.get(ch(V[i]), 0)+q
        cont = {}
        for nome, V, F, U, W, A_, _ in pc:
            for f in F:
                for i in range(len(f)): e = tuple(sorted((ch(V[f[i]]), ch(V[f[(i+1) % len(f)]])))); cont[e] = cont.get(e, 0)+1
        borda = {v for e, n in cont.items() if n == 1 for v in e}
        for nome, V, F, U, W, A_, _ in pc:
            V2 = np.array([v-norma(N[ch(v)])*(.15 if ch(v) in borda else 2.2) for v in V]); p = s.add(Peca(nome+'_forro', 'forro_capa', 'uniforme', V2, [f[::-1] for f in F], [u[::-1] for u in U], .45, W, grupo='forro_capa')); p.semC = range(len(V2))
class CabecaG(cabeca.Cabeca):
    def __init__(s, C):
        super().__init__(C)
        if s.D['nome'] == 'iara':
            for k, l in ((1, 'e'), (-1, 'd')):
                c = s.C.P((s.X0+k*41.5, 632, 162)); an = np.arange(14)*360/14; L = np.array([c+[k*5.2*np.sin(G(a)), 5.8*np.sin(G(a)), 10*np.cos(G(a))-6.5] for a in an]); V, F, U = anel(np.array([[q+norma(q-c+[0, 0, 6.5])*2.1*np.cos(G(b))+np.array([1.55, -k*1.4, 0])*np.sin(G(b)) for b in (0, 60, 120, 180, 240, 300)] for q in np.vstack([L, L[:1]])])); s.C.J['brinco_'+l] = ('Head', c+[0, 0, 3.5]); s.pecas.append(Peca('brinco_'+l, 'ouro', 'uniforme', V, F, U, 2.4, [{'brinco_'+l: 1.} for _ in V])); s.C.cadeias.append(dict(ossos=['brinco_'+l], fim=c+[0, 0, -16.5], tipo='brinco', ang=0))
class CabeloG(cabelo.Cabelo):
    def nuca(s, E, meio, topo, y0, fim, th, forca=0., cor='cabelo', linhas=(.08, .22, .36, .5, .64, .78, .9, 1), solta=0., osso='HairBack', a0=84, mexe=lambda a, t: 0., dens=2.2):
        """massa lisa das costas e dos lados, encostada na pele na beirada da frente e na nuca"""
        lin = [r[0] for r in s.D['rosto']]
        def cola(a, y, t, P):
            q = min(a % 360, 360-a % 360); k = max(suave(a0+13, a0, q), suave(.88, 1., t)*.75); xs = s.K.sup(q, np.interp(y, lin, range(s.K.nl)), -1.4); x, p, y = P; d = mexe(a, t); r = np.array([x, p-meio]); r = r*(1+d/max(np.hypot(*r), 1)); x, p = r[0], r[1]+meio; return np.array([x*(1-k)+np.sign(x)*abs(xs[0]-s.K.X0)*k, p*(1-k)+(xs[1]+s.D['sy'])*k, y])
        return s.massa(E, meio, topo, y0, [(a, float(fim(min(a % 360, 360-a % 360))), 'v') for a in th], linhas, cor, osso, forca=forca, cola=cola, dens=dens, solta=solta)
    def gomo(s, c, r, h, tipo='cacho', achata=.86, osso='HairTop'):
        c = s.H(c); o = norma(c-s.c+[0, 0, -4]); t = norma(np.cross([0, 0, 1.], o)); u = np.cross(o, t); L = [[c+t*r*rr*np.cos(q)+u*r*achata*rr*np.sin(q)+o*z for q in np.arange(9)*2*np.pi/9] for rr, z in ((.95, -4), (1.04, h*.3), (.76, h*.85), (.3, h))]; V, F, U = anel(np.array(L), tampa1=True, fora=lambda K: K-(c-o*r)); s.n += 1; p = Peca(f'gomo{s.n}', tipo, 'cabeca', V, F, U, 2.4, [{'Head': 1.} for _ in V]); p.cols = 0; s.pecas.append(p)
    def dario(s):
        E = s.env([(46, 46, 600, 686), (60, 50, 600, 690), (75, 53, 600, 692), (90, 51.5, 602, 691), (104, 46, 606, 686), (116, 40, 612, 677), (126, 33, 618, 667)]); fim = curva([80, 86, 95, 104, 114, 124, 134, 146, 160, 180], [66, 72, 77, 76, 78, 84, 100, 113, 120, 123]); th = [80, 86, 95, 104, 114, 124, 134, 146, 160, 170, 180]; th += [360-a for a in th[-2::-1]]
        s.nuca(E, 634, (0, 640, 40), 46, fim, th, mexe=lambda a, t: 1.3*np.sin(G(a)*13+t*4))
        X = lambda a, y, d=0: s.volta(E, 634, a, y, d, 2.1)
        for a, y, r, h in ((90, 71, 8, 5), (103, 76, 9, 5.5), (118, 84, 9, 4), (140, 104, 10, 3.5), (155, 114, 10, 3.5), (168, 120, 9, 3), (158, 88, 15, 5), (171, 104, 13, 4.5)):
            for k in (1, -1): s.gomo(X(a*k, y, -2.2), r, h)
        s.gomo(X(180, 119, -2), 10, 4.5)
    def sargento_bento(s):
        E = s.env([(88, 50, 604, 694), (104, 54, 604, 700), (120, 58, 606, 703), (136, 60, 610, 704), (150, 58, 614, 702), (164, 54, 620, 696), (176, 48, 626, 688)]); fim = curva([74, 82, 92, 104, 114, 124, 134, 146, 160, 180], [140, 137, 126, 122, 124, 128, 158, 168, 172, 173]); th = [74, 82, 92, 104, 114, 124, 134, 146, 158, 170, 180]; th += [360-a for a in th[-2::-1]]
        s.nuca(E, 640, (0, 645, 82), 88, fim, th, a0=74, mexe=lambda a, t: 1.2*np.sin(G(a)*9+t*3)); X = lambda a, y, d=0: s.volta(E, 640, a, y, d, 2.1); g = [(0, .55), (.3, 1), (.6, .8), (.85, .35), (1, 0)]
        # mechas curtas que viram para cima, como no perfil e nas costas
        for a, y, l, r in ((94, 113, 9, 1.05), (112, 122, 12, 1.25), (128, 138, 13, 1.35), (146, 153, 13, 1.25), (163, 162, 12, 1.0)):
            for k in (1, -1):
                da = 16*r; P = [X((a-da*1.1)*k, y-13, -3), X((a-da*.5)*k, y-3, .5), X((a+da*.1)*k, y+4*r, 3), X((a+da*.75)*k, y+5*r, 7*r), X((a+da*1.15)*k, y-1*r, 12*r), X((a+da*1.25)*k, y-7*r, 14.5*r)]; s.mecha(P, l, 4.6, 'HairBack', 9, 'lisa', preso=.5, forca=.35, perfil=g)
        s.mecha([X(168, 138, -2), X(180, 143, 2), X(-168, 146, 5), X(-160, 141, 10)], 9, 4, 'HairBack', 7, 'lisa', forca=.3, perfil=g)
        # bigode: duas massas que saem de baixo do nariz, contornam a bochecha e viram para cima na ponta
        for k in (1, -1):
            P = np.array([(-2*k, 562, 151), (14*k, 560, 151), (32*k, 563, 158), (50*k, 570, 167), (66*k, 582, 169.5), (81*k, 594, 165), (90*k, 602, 155), (90*k, 604, 146), (84*k, 603, 143)], float); p = s.mecha(P, 14.5, 8.5, 'Head', 15, 'bigode', preso=9, perfil=[(0, .34), (.10, .78), (.32, 1), (.52, .88), (.7, .62), (.85, .34), (.95, .16), (1, 0)], fora=[k*.35, -1, .12], lados=8, dens=3.4); p.W = [{'Head': 1.} for _ in p.V]; d = np.clip((abs(p.V[:, 0]-s.K.X0)-8)/50, 0, 1); lado = 'Left' if k > 0 else 'Right'
            p.D = {'mouthSmile'+lado: np.stack([0*d, 0*d, 3.2*d], 1), 'mouthFrown'+lado: np.stack([0*d, 0*d, -2.4*d], 1), 'cheekPuff': np.stack([k*1.5*d, -1.5*d, 0*d], 1), 'noseSneer'+lado: np.stack([0*d, 0*d, 1.6*(1-d)], 1), 'jawOpen': np.stack([0*d, 0*d, 1.2*(1-d)], 1)}
        # tufo embaixo do bigode, no queixo, fica so na pintura
    def iara(s):
        E = s.env([(78, 42, 588, 684), (92, 46, 586, 688), (106, 49, 586, 690), (120, 50.5, 588, 690), (134, 50, 592, 688), (148, 46, 600, 682), (162, 38, 612, 670), (174, 30, 622, 658)]); fim = curva([62, 72, 84, 96, 108, 120, 134, 150, 180], [120, 134, 140, 141, 143, 148, 160, 168, 172]); th = [62, 72, 84, 96, 108, 120, 134, 150, 165, 180]; th += [360-a for a in th[-2::-1]]
        s.nuca(E, 634, (0, 636, 70), 78, fim, th, a0=62); w = [(0, .5), (.25, 1), (.55, .95), (.8, .55), (1, 0)]; w2 = [(0, .7), (.3, 1), (.6, .9), (.85, .45), (1, 0)]
        # franja: repartida a direita dela, varre a testa para a esquerda e passa por cima da tempora
        for P, l, e in (([(-15, 586, 90), (0, 577, 100), (20, 577, 110), (39, 587, 120), (54, 606, 132), (61, 618, 148), (54, 622, 167)], 11, 4.6), ([(-7, 594, 94), (14, 581, 98), (36, 586, 106), (54, 602, 116), (63, 620, 131), (64, 632, 147), (57, 634, 163)], 13, 4.4), ([(8, 598, 96), (28, 588, 98), (48, 597, 107), (60, 614, 115), (63, 634, 129), (58, 658, 137)], 14, 5), ([(32, 604, 98), (47, 612, 108), (54, 628, 117), (55, 650, 129), (48, 676, 130)], 13, 5)): s.mecha(P, l, e, 'HairFringe', 11, preso=.5, forca=.5, perfil=w2)
        for P, l, e in (([(-14, 586, 91), (-30, 579, 103), (-45, 588, 116), (-55, 602, 130), (-55, 610, 146), (-47, 614, 160)], 11, 4), ([(-20, 590, 90), (-42, 596, 102), (-56, 606, 118), (-60, 618, 134), (-56, 626, 150)], 13, 5), ([(-30, 596, 92), (-48, 612, 104), (-55, 632, 120), (-54, 654, 132), (-46, 676, 132)], 14, 5)): s.mecha(P, l, e, 'HairFringe', 10, preso=.5, forca=.5, perfil=w2)
        # fios soltos na nuca
        s.mecha([(-30, 650, 146), (-34, 652, 158), (-32, 652, 168), (-27, 650, 177)], 6, 3, 'HairBack', 7, preso=.4, forca=.4, perfil=w); s.mecha([(30, 652, 146), (34, 655, 158), (33, 657, 168), (30, 660, 178)], 6, 3, 'HairBack', 7, preso=.4, forca=.4, perfil=w)
        s.rabo()
    def rabo(s):
        """rabo de cavalo: um miolo cheio e ondulado mais mechas grandes por cima; tres cadeias de ossos lado a lado"""
        J = s.C.J; EX = [(-2, 674, 100), (-3, 700, 74), (-4, 734, 78), (-5, 754, 112), (-5, 756, 158), (-4, 752, 206), (-3, 752, 254), (-3, 746, 302), (-2, 738, 340)]; X = np.array(EX, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; T = L/L[-1]; ex = [curva(T, X[:, k]) for k in range(3)]; eixo = lambda t: np.array([float(f(t)) for f in ex]); s.eixo_rabo = eixo
        lw = curva([0, .10, .22, .36, .5, .64, .78, .9, 1], [14, 34, 47, 52, 50, 48, 40, 24, 6]); lp = curva([0, .10, .22, .36, .5, .64, .78, .9, 1], [13, 26, 40, 48, 47, 40, 30, 18, 5]); ts = np.linspace(0, 1, 17); jt = [.12, .28, .44, .60, .76, .90]; R = []
        def quadro(t): c = eixo(t); d = norma(eixo(min(t+.02, 1))-eixo(max(t-.02, 0))); fo = norma(np.array([0, 1., 0])-d*d[1]); fo = fo if t > .2 else norma(np.cross(d, [1., 0, 0])*-1); fo = fo if fo@(c-np.array([0, 690, 130])) > 0 else -fo; return c, d, fo
        for t in ts:
            c, d, fo = quadro(t); an = np.arange(18)*20.; r = 1+.055*np.cos(G(an)*6+t*7); R.append([c+np.array([1., 0, 0])*float(lw(t))*np.sin(G(a))*q+fo*float(lp(t))*np.cos(G(a))*q for a, q in zip(an, r)])
        V, F, U = anel(s.H(np.array(R)), tampa1=True)
        cols = [('m', 0.), ('e', 1.), ('d', -1.)]
        for l, k in cols:
            pai = 'Head'; no = []
            for j, t in enumerate(jt): c = eixo(t)+[k*float(lw(t))*.55, 0, 0]; b = f'rabo_{l}_{j}'; J[b] = (pai, s.H(c)); pai = b; no.append(b)
            s.C.cadeias.append(dict(ossos=no, fim=s.H(eixo(1.)+[k*10, 0, 4]), tipo='rabo', ang=k))
        def peso(t, x):
            q = [1.]+[0.]*len(jt)
            for j, v in enumerate(jt): k = float(suave(v-.075, v+.075, t)); q[j+1] = q[j]*k; q[j] *= 1-k
            u = np.clip(x/max(float(lw(np.clip(t, 0, 1)))*.55, 4), -1, 1); par = [('m', 1-abs(u)), ('e' if u > 0 else 'd', abs(u))]; r = {'Head': q[0]}
            for l, a in par:
                for j, v in enumerate(q[1:]):
                    if a*v > .004: r[f'rabo_{l}_{j}'] = r.get(f'rabo_{l}_{j}', 0)+a*v
            return quatro(r)
        W = [peso(t, p[0]) for t, l in zip(ts, R) for p in l]; p = Peca('rabo', 'rabo', 'cabeca', V, F, U, 2.0, W); p.cols = 0; s.pecas.append(p); s.eixot = (T, X)
        def acha(q): tt = np.linspace(0, 1, 60); e = np.array([eixo(t) for t in tt]); return float(tt[((e-q)**2).sum(1).argmin()])
        def mecha(P, l, e, perfil, n=13, fora=None):
            p = s.mecha(P, l, e, 'Head', n, 'cabelo', preso=9, perfil=perfil, fora=fora, dens=2.); C = linha(np.array(P, float), n); tq = [acha(c) for c in C]; tq = np.maximum.accumulate(tq); m = len(p.V)//n; p.W = [peso(tq[i//m], C[i//m][0]) for i in range(len(p.V))]; p.tipo = 'cabelo'
        g = [(0, .5), (.12, .85), (.35, 1), (.6, .95), (.8, .62), (.93, .28), (1, 0)]
        # contorno da prancha: (x da frente, perfil, y); as pontas viram em gancho
        # cada mecha e um S largo que termina em gancho; a de tras cobre o miolo inteiro
        for P, l, e in (
            ([(-20, 700, 74), (-50, 728, 98), (-62, 752, 138), (-70, 738, 178), (-92, 738, 198), (-118, 750, 194), (-136, 750, 174), (-138, 748, 154)], 25, 14),
            ([(-22, 700, 86), (-52, 726, 124), (-56, 734, 168), (-60, 718, 214), (-82, 726, 250), (-112, 740, 268), (-138, 744, 262), (-150, 744, 242)], 24, 14),
            ([(18, 700, 76), (50, 730, 102), (62, 758, 144), (54, 742, 192), (40, 732, 236), (46, 742, 276), (62, 748, 298), (78, 752, 293), (82, 752, 278)], 26, 14),
            ([(20, 698, 88), (46, 722, 128), (44, 730, 176), (28, 714, 226), (18, 716, 272), (20, 732, 310), (6, 740, 338), (-10, 744, 346)], 24, 14),
            ([(4, 712, 66), (26, 752, 84), (42, 784, 122), (40, 806, 160), (22, 792, 204), (12, 784, 244), (20, 800, 278), (40, 822, 286), (50, 832, 266)], 30, 15),
            ([(-6, 712, 66), (-28, 754, 84), (-40, 780, 122), (-32, 788, 160), (-20, 806, 196), (-32, 814, 232), (-54, 820, 242), (-72, 830, 224)], 29, 15),
            ([(-8, 734, 78), (-20, 764, 130), (-36, 784, 178), (-26, 772, 232), (-8, 762, 280), (-14, 776, 324), (-38, 792, 346), (-60, 794, 336), (-64, 794, 318)], 31, 15),
            ([(4, 740, 84), (14, 768, 140), (22, 774, 196), (8, 770, 246), (-2, 766, 292), (-10, 768, 332), (-28, 772, 356), (-46, 776, 352)], 30, 15)): mecha(P, l, e, g, 19)
class PintorG(pintar.Pintor):
    def p_casaco(s, T):
        D = s.D; s.verde(T); fr, co = T.frente, ~T.frente; vs = s.C['verde_s']; cy = D['cinto']['y']; cai = -D['cinto']['inc']*(1-np.sin(np.clip(-T.n[:, 1], -1, 1)*np.pi/2))/2; yy = T.y-cai; nm = D['nome']
        T.tinta(vs, np.where(yy < cy[0]+2, cy[0]-6-yy+2.*np.sin(T.x*.06), 9)); T.tinta(vs, np.where(yy > cy[1]-3, yy-cy[1]-5, 9)); lar = float(s.cab.C.fT[0](D['tronco'][6][0])); hb = D['capa']['barra']
        bar = np.interp(abs(np.degrees(np.arctan2(T.x/lar, -(T.p-D['ym'])/90))), [b[0] for b in hb], [b[1] for b in hb]); T.tinta(vs, T.y-bar-9-3*np.sin(T.x*.09)); T.tinta(vs, abs(np.interp(T.y, [D['tronco'][5][0], D['tronco'][9][0]], [lar*.90, lar*.98])-abs(T.x))*0+(np.interp(T.y, [D['tronco'][5][0], D['tronco'][7][0], D['tronco'][11][0]], [lar*.84, lar*.9, lar*1.1])-abs(T.x)), T.y < cy[0]); gy = D['gola']['alto'][0][2]; T.tinta(s.C['azul_s'], np.maximum(T.y-bar+16, 0-T.y*0-1)); ve = np.maximum(T.y-gy+3, abs(T.x)-(gy-T.y)*.9-3)
        bx, by = D['bolsa']['c']; bw, bh = D['bolsa']['w'], D['bolsa']['h']; T.poli(T.F, [(bx-bw+4, by), (bx+bw-1, by), (bx+bw-2, by+bh+4), (bx+bw-9, by+bh+8), (bx-bw+8, by+bh+6)], vs, fr)
        (x0, x1), (y0, y1, y2) = D['bolso']['x'], D['bolso']['y']; cx, by_ = D['bolso']['botao']; ce, cd = D['cinto']['y']; yb = D['barra'][0]; xm = (x0+x1)/2
        T.linha(T.A, [(xm+3, y2+4), (xm, (y2+ce)/2), (xm+2, ce)], .5, TINTA_, fr); T.linha(T.A, [(xm-4, cd+4), (xm+6, (cd+yb)/2), (xm+14, yb)], .55, TINTA_, fr); T.linha(T.A, [(0, 200), (0, yb)], .5, TINTA_, co); T.linha(T.A, [(xm+8, y1), (xm+2, ce)], .5, TINTA_, co); T.linha(T.A, [(xm, cd+4), (xm+16, yb)], .5, TINTA_, co)
        corpo_ = [(x0+1.5, y1), (x0+1, y2-3), (x0+3, y2), (x1-4, y2+.5), (x1-1.5, y2-3), (x1-1, y1)]; aba = [(x0, y0+2), (x0+2, y0), (cx, y0-.5), (x1-2, y0+2), (x1, y0+5), (x1, y1), (x1-2, y1+1), (cx, y1+3.5), (x0+2, y1), (x0, y1-1)]
        T.linha(T.A, corpo_, .85, TINTA_, fr, True); T.linha(T.A, [(cx, y1+3), (cx+.6, y2)], .5, TINTA_, fr); T.poli(T.A, [(x0+2, y1), (x1-2, y1), (x1-2, y1+4.5), (cx, y1+7), (x0+2, y1+4)], vs, fr); T.poli(T.A, aba, s.C['verde'], fr, .9); T.linha(T.A, [(x0+2.5, y0+2.4), (cx, y0+1.6), (x1-3, y0+4)], .5, s.C['verde_b'], fr); r = np.hypot(T.A[:, 0]-cx, T.A[:, 1]-by_); T.tinta(TINTA_, r-4.1, fr); T.tinta('F4F4F6', r-3.2, fr); T.tinta('A6A7B2', np.maximum(r-3.2, 1.2-(T.y-by_)), fr)
        y0, gd, ge = D['fenda']; k = np.clip((T.y-y0)/(yb-y0), 0, 1); w = 4.4; f0, f1 = D['fita']; dd = np.where(T.x >= 0, T.x-ge*k-(w+(f1[1]-f1[0]-w)*k), -T.x-gd*k-(w+(f0[0]-f0[1]-w)*k)); FI = 'F6EFDD'
        T.tinta(TINTA_, dd-1.3, fr); T.tinta(FI, dd, fr); T.tinta(TINTA_, abs(T.x)-.55, fr*(T.y < y0)); T.tinta('CFC6B2', np.maximum(dd, cy[0]-8-yy), fr*(yy < cy[0]+4)); T.tinta(TINTA_, (1-T.t)*400-1.3); T.tinta(s.C['pele_s'], ve, fr)
    def p_manga(s, T):
        D = s.D; s.verde(T); vs = s.C['verde_s']; out = -T.n[:, 0]; T.tinta(vs, (out+.52)*14+np.sin(T.y*.07)*1.5, T.t > .12); c = D['juntas']['cotovelo']; k = 1.6 if D['nome'] == 'sargento_bento' else 1
        T.poli(T.F, [(-c[0]+24*k, c[1]-6), (-c[0]+6*k, c[1]+7), (-c[0]-14*k, c[1]+9), (-c[0]+4*k, c[1]+15), (-c[0]+22*k, c[1]+10)], vs, T.n[:, 1] < .1); T.tinta(vs, -(T.t-.955)*60)
        hb = D['capa']['barra']; T.tinta(s.C['azul_s'], T.y-np.interp(90-np.degrees(np.arcsin(np.clip(-T.n[:, 1], -1, 1))), [b[0] for b in hb], [b[1] for b in hb])+22)
        q = D['chevron']; g = np.degrees(np.arctan2(-T.n[:, 1], out))-30; Z = np.stack([g/46, T.y-9*np.clip(out, 0, 1)*0], 1)*[24, 1]
        for y in q['y']: T.poli(Z, [(-24, y+q['desce']), (0, y), (24, y+q['desce']), (24, y+q['desce']+q['h']), (0, y+q['h']), (-24, y+q['desce']+q['h'])], s.C['ouro'], (abs(g) < 54)*(T.t > .12), .8)
        T.tinta(TINTA_, T.t*190-1.1); T.linha(T.F, [(-c[0]-14, c[1]-6), (-c[0]-4, c[1]+2), (-c[0]+4, c[1]+3)], .5, TINTA_, T.n[:, 1] < -.2)
    def p_punho(s, T): s.verde(T); T.tinta(s.C['verde_s'], (-T.n[:, 0]+.52)*14, T.t < .75); T.tinta(s.C['verde_s'], (.82-T.t)*50); T.tinta(s.C['verde_s'], (T.t-.13)*30); T.tinta(TINTA_, abs(T.t-.70)*50-.7)
    def p_bolsa(s, T): b = s.D['bolsa']; yb = b['c'][1]; T.tinta('86808A', T.t*0-9); T.tinta('5F5A66', (.62-T.n[:, 0])*14); T.tinta('5F5A66', T.y-yb-4); T.tinta('5F5A66', yb+b['h']-4-T.y)
    def p_aba(s, T): T.tinta('86808A', T.t*0-9); T.tinta('A29DA6', abs(T.t-.28)*60-1.0, T.n[:, 1] < -.3); T.tinta(TINTA_, (1-T.t)*62-6.)
    def p_bota(s, T):
        super().p_bota(T); a = s.D['bota'][2][0]; o, i = s.D['bota'][2][1:3]; w = o-i; f = s.D['bota'][2][3]
        a = s.D['bota'][3][0]; cu = lambda P: linha(np.array(P, float), 14)
        for A in ([(-o+3, a-9), (-o+w*.35, a+1), (-o+w*.72, a-1), (-i-5, a-9)],): T.poli(T.F, np.vstack([cu(A), cu([(x, y+4.5*(k in (1, 2))) for k, (x, y) in enumerate(A)])[::-1]]), '1B1A20', T.frente); T.linha(T.F, cu(A), .6, '131218', T.frente)
        T.linha(T.L, cu([(f+4, a-3), (f+22, a+5), (f+44, a-1)]), .7, '17161B', abs(T.n[:, 0]) > .55); T.linha(T.L, cu([(f+46, a-20), (f+36, a-13), (f+22, a-12)]), .6, '17161B', abs(T.n[:, 0]) > .55)
    def p_joelheira(s, T): T.tinta('3A383F', T.t*0-9); T.tinta('29272E', (.52-T.t)*40+(T.s-.5)*5); T.tinta('55525C', abs(T.t-.14-.25*abs(T.s-.5))*60-1., abs(T.s-.42) < .22)
    def p_pelo(s, T): T.tinta('FCEFD6', T.t*0-9); T.tinta('DDCBA8', (T.n[:, 2]+.42+.15*np.sin(T.x*.36+T.p*.30))*12); T.tinta('B9A382', abs(np.sin(T.t*np.pi*13))*18-.8, (T.n[:, 2] < -.08))
    def p_faixa(s, T): T.tinta(s.C['calca_s'], T.t*0-9)
    def p_aro(s, T): T.tinta('2B2B31', T.t*0-9); T.tinta('57565F', (.62-T.n[:, 2])*9, (T.t > .3)*(T.t < .7)); T.tinta(TINTA_, (.86-T.t)*20)
    def p_lente(s, T):
        c, t, u = s.cab.C.eixo_o; o = s.D['oculos']['l']; P = np.stack([T.x, T.p-s.D['sy'], s.D['sola']-T.y], 1)-c; x, y = P@t/o[0], -(P@u)/o[1]; T.tinta('48D2D6', T.t*0-9); T.tinta('2FB3BE', (.42-y-.25*x)*12); T.tinta('9AF1EE', (np.maximum(y+.42+.30*x, -(y+1.05+.3*x))+.0)*12); T.tinta(TINTA_, (np.hypot(x, y)-.96)*-12)
    def p_asa(s, T):
        C = s.C; D = s.D; k = D['emblema']['asa']/47; y = (T.y-D['emblema']['y']+2)/k; x = abs(T.x)/k; T.tinta(C['ouro'], T.t*0-9); T.tinta(C['ouro_s'], (T.n[:, 2]+.35)*12); fr = T.n[:, 1] < -.3; P = np.stack([x, y], 1)
        for l in ([(8, -1), (24, -5), (45, -10)], [(8, 3.5), (22, 1.5), (42, -2)], [(8, 7), (20, 6.5), (36, 5)]): T.linha(P, l, 1., C['ouro_s'], fr); T.linha(P, l, .42, TINTA_, fr)
    def p_losango(s, T):
        C = s.C; e = s.D['emblema']; x, y = T.x/e['d'][0], (T.y-e['y'])/e['d'][1]; q = abs(x)+abs(y)*.95; T.tinta(C['ouro'], T.t*0-9); T.tinta(C['ouro_s'], (.72-x-y*.5)*10, q > .6); fr = T.n[:, 1] < -.3; T.tinta(C['ouro_s'], (q-.66)*14, fr); T.tinta('3FC2BC', (q-.56)*14, fr); T.tinta('A6F0E0', np.maximum(q-.56, np.maximum(x+.02, y-.05))*14, fr); T.tinta('1F8F93', np.maximum(q-.56, np.maximum(-x+.05, -y+.1))*14, fr)
    def p_quepe(s, T):
        C = s.C; Q = s.D['quepe']; A = Q['aneis']; X = s.D['cxh']-s.D['cx']; T.tinta(C['azul'], T.t*0-9); r1, r2, r3 = A[1:4]; ln = lambda r: np.interp(T.p, [r[0], r[2]], [r[1], r[3]])
        T.tinta(C['azul_s'], (T.n[:, 2]+.30)*14); T.tinta('272A3C', (ln(r2)-1-T.y)); T.tinta(TINTA_, abs(ln(r2)-1-T.y)-.8); T.tinta(TINTA_, ln(r1)-1.2-T.y); T.tinta(C['azul_b'], abs(T.n[:, 2]-.55)*30-2.6, (T.n[:, 0] < -.2)*(T.n[:, 1] < .5)); T.linha(np.stack([T.p, T.y], 1), [(r3[0]+24, r3[1]+2), ((r3[0]+r3[2])/2, (r3[1]+r3[3])/2-3), (r3[2]-22, r3[3]-6)], .6, C['azul_s'], abs(T.n[:, 0]) > .5)
    def p_viseira(s, T): T.tinta('2C2E38', T.t*0-9); T.tinta('1B1C24', (T.n[:, 2]-.1)*10); T.tinta('484C5A', abs(T.n[:, 2]-.80)*30-1.6, (T.n[:, 2] > .3)*(T.x < -8)); T.tinta(TINTA_, abs(T.n[:, 2]+.05)*10-.7)
    def p_cordao(s, T): T.tinta(s.C['ouro'], T.t*0-9); T.tinta(s.C['ouro_s'], (T.n[:, 2]+.35)*10); T.tinta('FFE48C', (.80-T.n[:, 2])*14)
    def p_ouro(s, T): T.tinta(s.C['ouro'], T.t*0-9); T.tinta(s.C['ouro_s'], (T.n[:, 2]+.25)*8); T.tinta('FFE48C', (.86-T.n[:, 2])*14)
    def p_escudo(s, T): a, b, w = s.D['quepe']['escudo']; x, y = (T.x-(s.D['cxh']-s.D['cx']))/w, (T.y-(a+b)/2)/((b-a)/2); T.tinta(s.C['ouro'], T.t*0-9); r = np.maximum(abs(x)*1.08, abs(y)); fr = T.n[:, 1] < -.2; P = np.stack([x, y], 1); I = np.array([(0, -.74), (.32, -.56), (.70, -.50), (.72, -.05), (.56, .36), (.30, .62), (0, .76), (-.30, .62), (-.56, .36), (-.72, -.05), (-.70, -.50), (-.32, -.56)]); T.tinta(s.C['ouro_s'], dseg(P, I, True)*w-1.0, fr); T.tinta('FFDD70', np.maximum(sdf(P, I*.84)*w, (x+y*.55-.12)*w), fr)
    def ang(s, T):
        c = s.cab.C.cp; w, f, b = c.w(T.y), c.f(T.y), c.b(T.y); n = c.n; q = T.p-(f+b)/2; return np.degrees(np.arctan2(np.minimum(abs(T.x)/w, 1.2)**(n/2), -np.sign(q)*(abs(q)/((b-f)/2))**(n/2)))
    def p_capa(s, T, forro=False):
        C = s.C; c = s.cab.C.cp; base, so = (C['azul'], C['azul_s']) if not forro else (C['azul_s'], '1E2340'); T.tinta(base, T.t*0-9); a = s.ang(T); lg = c.L is not None; lar = 10.5 if s.D['nome'] != 'sargento_bento' else 12.5
        h = c.h(np.minimum(a, c.a0)); baixo = lg & (T.y > h-1) & (a > 96) if lg else np.zeros(len(a), bool); co = T.n[:, 1] > .2; B = np.stack([-T.x, T.y], 1)
        if not forro:
            T.tinta(so, (T.n[:, 2]+.25)*12, ~baixo); y0 = c.y0
            for a_, y1, w_ in ((44, .45, 6), (146, .30, 9)):       # vincos da manta: cunhas que abrem ate a barra
                f = np.clip((T.y-y0)/(h-y0), 0, 1.2); r = np.hypot(T.x, T.p-630); T.tinta(so, abs(a-a_+4*f)*np.pi/180*np.maximum(r, 20)-w_*np.clip((f-y1)/(1-y1), 0, 1), (f > y1) & ~baixo & (T.x*(1 if a_ > 90 else -1) > 0) if lg or a_ < 90 else (f > y1))
            if lg:
                for x0, x1, ya, yb, w_ in ((-28, -40, 330, 760, 8), (20, 34, 350, 700, 6), (72, 96, 300, 742, 9), (-86, -108, 310, 720, 8)): f = np.clip((T.y-ya)/(yb-ya), 0, 1); T.tinta(so, abs(B[:, 0]-x0-(x1-x0)*f)-w_*(.12+.88*f), co & (T.y > ya) & (T.y < yb+90))
                for x0, x1, ya, yb in ((-34, -50, 380, 768), (30, 44, 400, 750), (60, 78, 330, 760)): risco(T, B, [(x0, ya), ((x0+x1)/2-2, (ya+yb)/2), (x1, yb)], .7, TINTA_, co)
            else: risco(T, B, [(-46, y0+4), (-24, y0+22), (-2, y0+30)], 1.2, so, co); risco(T, B, [(46, y0+4), (26, y0+20), (8, y0+27)], 1.2, so, co)
        ou, os_ = (C['ouro'], C['ouro_s']) if not forro else (C['ouro_s'], '8E6418'); dc = h-T.y; dc = np.where(baixo | (lg & (a >= c.a0+1)), 99, dc)
        if lg:
            ys = np.arange(300, 840, 6.); ed = np.array([sup(float(c.w(y)), float(c.f(y)), float(c.b(y)), float(c.ae(y)), c.n) for y in ys]); xe, pe = np.interp(T.y, ys, ed[:, 0]), np.interp(T.y, ys, ed[:, 1]); e = c.ae(T.y); mi = (c.f(T.y)+c.b(T.y))/2; d1 = np.hypot(abs(T.x)-xe, T.p-pe); kk = np.clip((T.y-390)/50, 0, 1); d1 = d1*kk+(1-kk)*np.radians(np.maximum(a-e, 0))*np.hypot(T.x, T.p-mi)*.86; k = np.clip((a-e)/(180-e), 0, 1); hl = c.hl(c.a0+(180-c.a0)*k); d2 = hl-T.y; d2 = np.where(k > .80, 99, d2)*.72; d1 = d1*(3. if forro else 1.); dc = np.where(T.y > h-14, np.minimum(np.minimum(dc, np.where(a > 92, d1, 99)), np.where(baixo, d2, 99)), dc)
        T.tinta(TINTA_, dc-lar-1.1); T.tinta(ou, dc-lar); T.tinta(TINTA_, dc-.9, baixo & (dc > -1.5)); T.tinta(os_, 2.6-(lar-dc)*-1-lar+0*dc, (dc < lar)*0)
    def p_forro_capa(s, T): s.p_capa(T, True)
    def p_sobr(s, T):
        T.tinta(s.C['sobr'], T.t*0-9)
        if s.D['nome'] == 'sargento_bento': T.tinta('3A3238', np.minimum(T.t, 1-T.t)*14-1.5); T.tinta('8E8790', (.60-T.t)*12, (T.t > .1)*(T.t < .9))
    def p_bigode(s, T): C = s.C; T.tinta('D6D1D6', T.t*0-9); T.tinta(C['cab_s'], (T.n[:, 2]+.40)*10); q = abs(np.mod(T.s*2.0+.12*np.sin(T.t*5), .5)-.25); T.tinta(C['cab_s'], q*60-.55, (T.t > .12)*(T.t < .85)); T.tinta('EFECEF', (.86-T.n@norma([-.2, -.35, .9]))*20, (T.t < .7))
    def p_rabo(s, T):
        C = s.C; T.tinta(C['cab'], T.t*0-9); T.tinta(C['cab_s'], (.58+.05*np.sin(T.s*37)-T.t)*60); T.tinta(C['cab_s'], abs(np.sin(T.s*np.pi*7+T.t*4))*9-.9, T.t < .4)
    def p_cabelo(s, T):
        C = s.C; T.tinta(C['cab'], T.t*0-9); lz = T.n@norma([-.25, -.06, .92]); T.tinta(C['cab_s'], (lz+.34+.25*(T.t-.5))*12); q = np.minimum(abs(T.s), np.minimum(abs(T.s-.5), abs(T.s-1))); T.tinta(C['cab2_s'], q*46-.30, T.t < .97); T.tinta(C['cab_s'], abs(T.s-.24-.05*np.sin(T.t*4))*46-.55*np.sin(np.pi*np.clip((T.t-.2)/.7, 0, 1)), (T.t > .2)*(T.t < .9)); T.tinta(C['cab_b'], abs(T.s-.14-.03*np.sin(T.t*5))*46-1.6*np.sin(np.pi*np.clip((T.t-.12)/.4, 0, 1)), (T.t > .12)*(T.t < .52))
    def p_lisa(s, T): C = s.C; T.tinta(C['cab'], T.t*0-9); T.tinta(C['cab_s'], (T.n@norma([-.25, -.06, .92])+.22)*12); T.tinta(C['cab_s'], abs(T.s-.26)*40-.55, (T.t > .3)*(T.t < .85))
    def p_cacho(s, T): C = s.C; T.tinta(C['cab'], T.t*0-9); T.tinta(C['cab_s'], (T.n[:, 2]+.62)*12); T.tinta(C['cab_b'], (.86-T.n@norma([-.4, -.3, .8]))*14)
    def p_pele(s, T):
        D, C, nm = s.D, s.C, s.D['nome']; s.pele(T); X = T.x-(D['cxh']-D['cx']); P = np.stack([X, T.y], 1); A = np.stack([abs(X), T.y], 1); R = D['rosto']; qx = R[17][0]; oc, oy = D['olho']['c']; o = D['olho']; fr = T.n[:, 1] < .2; L = np.stack([T.p, T.y], 1); r17, r18 = R[17], R[18]
        jaw = np.interp(T.p, [R[16][1], r17[1], r18[1]+4, r17[5], r17[6]], [qx+3, qx+1.5, qx-1, r17[4]+2, r17[7]-3]); atras = r17[5]+13-(T.y-r17[4])*.75; T.tinta(C['pele_s'], np.maximum(jaw-T.y, T.p-atras))
        esc = C['cab_s'] if nm != 'dario' else C['cab']
        hl = dict(dario=[(616, 0), (720, 0), (720, 124), (662, 126), (650, 122), (641, 108), (635, 92), (622, 84), (619, 60)], iara=[(500, 0), (720, 0), (720, 172), (662, 172), (650, 164), (640, 140), (612, 128), (592, 110), (500, 98)], sargento_bento=[(612, 0), (720, 0), (720, 174), (672, 174), (660, 166), (650, 128), (636, 130), (629, 126), (624, 112)])[nm]; T.tinta(esc, sdf(L, hl)); 
        brim = D['quepe']['ponta'][1]+(3 if nm != 'sargento_bento' else 7); T.tinta(C['pele_s'], T.y-brim-4-abs(X)*.04, fr*(T.p < 615))      # sombra da aba
        if nm == 'dario':
            ax = abs(X); topo = np.interp(ax, [0, 10, 18, 21, 23, 25.5, 28, 31, 34, 36.5, 38.5, 39.5, 41], [112.5, 111.5, 112.5, 116, 121, 125, 124, 123, 122, 121, 121, 121, 121]); tp = np.interp(T.p, [590, 598, 607, 613, 617, 619, 620], [121, 121, 121, 113, 101, 84, 60]); topo = np.where(T.p > 597, tp, topo); fim = np.interp(T.p, [570, 588, 600, 614, 623, 629, 633], [160, 152.5, 149, 134, 121, 108, 84]); d = np.maximum(topo-T.y, T.y-fim); d = np.where(T.p > 636, 9, d); T.tinta(TINTA_, d-.7); T.tinta(C['cab'], d); T.tinta(esc, sdf(L, hl))
            baixo = np.interp(ax, [0, 2.5, 4.5, 8, 12, 15, 17.5], [126.5, 126.5, 130, 134, 134.5, 131.5, 124]); q = np.maximum(np.maximum(117.2-T.y, T.y-baixo), ax-17.3); T.tinta(TINTA_, q-.7, fr*(T.p < 604)); T.tinta(C['pele'], q, fr*(T.p < 604)); T.tinta(C['pele_s'], abs(T.y-126.6)-.9, fr*(ax < 8)*(ax > 2.5))
            T.tinta('4A2418', np.maximum(abs(T.y-106.8+.5*abs(ax-5.2))-.9, abs(ax-5.2)-2.2), fr)
        elif nm == 'iara':
            T.linha(P, [(3.4, 141), (4, 146), (3.2, 150.5)], .55, C['pele_l'], fr); T.linha(P, [(-2.6, 151.2), (0, 153.4), (2.6, 151.6)], .75, C['pele_l'], fr); T.tinta(C['pele_s'], np.maximum(abs(T.y-172.5)-.8, abs(X)-3.2), fr)
        else:
            T.linha(A, [(7, 128), (11, 134), (13.5, 140), (12.5, 145)], .8, C['pele_l'], fr); T.linha(P, [(-7, 142.8), (-3, 145.4), (3, 145.4), (7, 142.8)], .8, C['pele_l'], fr); T.linha(A, [(25, 133), (33, 135.5), (39, 133)], .55, C['pele_s'], fr); T.linha(A, [(43.5, 118), (45, 121)], .5, C['pele_l'], fr); T.poli(A, [(0, 146), (30, 150), (48, 164), (48, 182), (30, 179), (12, 169), (0, 166)], C['pele_s'], fr*(T.p < 603)); T.linha(A, [(34, 192), (45, 184)], .5, C['pele_s'], fr)
        m, my, ar = D['boca']; q = np.linspace(-1, 1, 15)*m; T.linha(P, list(zip(q, s.cab.linhaboca(q))), .75, '4A2016' if nm != 'iara' else '6A3324', fr); q = np.linspace(-.40, .55, 8); T.linha(A, [(oc+o['w']*u, oy-o['h']*(1.52-.30*u*u)) for u in q], .42, C['pele_l'], fr*(nm != 'sargento_bento')); q = np.linspace(-.5, .75, 7); T.linha(A, [(oc+o['w']*u, oy+o['h']*(1.12-.35*u*u)) for u in q], .45, C['pele_l'], fr)
TINTA_ = medidas.TINTA
def cascag(pt, T, tipo):
    """massa do cabelo: cor chapada, sombra por baixo e riscos no sentido do penteado"""
    C, nm = pt.C, pt.D['nome']; T.tinta(C['cab'], T.t*0-9); T.tinta(C['cab_s'], (T.n[:, 2]+(.18 if nm != 'dario' else .8))*12); L = np.stack([T.p, T.y], 1); es = abs(T.n[:, 0]) > .3
    if nm == 'iara':
        T.tinta(C['cab_s'], 130+.10*(T.p-600)-T.y)
        for l in ([(606, 112), (640, 118), (682, 112)], [(612, 126), (645, 129), (684, 122)], [(640, 142), (664, 140), (686, 130)]): risco(T, L, l, .8, C['cab2_s'], es)
    if nm == 'sargento_bento': T.tinta(C['cab_s'], 156-T.y); [risco(T, L, l, .8, C['cab2_s'], es) for l in ([(622, 112), (646, 120), (668, 122)], [(655, 132), (676, 138), (694, 134)])]
pintar.casca = cascag
def corpo_de(n):
    D = medidas.TODOS[n]; pintar.CALCA[n] = ([(D['perna'][1][1]*.55, D['perna'][0][0]), (D['perna'][3][1]*.62, D['perna'][3][0]), (D['perna'][4][1]*.62, D['perna'][4][0]-14)], [(D['perna'][7][1]*.80, D['perna'][7][0]-10), (D['perna'][8][1]*.72, D['perna'][8][0]), (D['perna'][-1][1]*.76, D['perna'][-1][0])]); return D
def gera(n):
    D = corpo_de(n); c = CorpoG(D); k = CabecaG(c); CabeloG(k); m = montagem.monta(c.pecas); pintar.Pintor = PintorG; I, ID = pintar.atlas(m, D, k); os.makedirs(f'{AQ}/saida/{n}', exist_ok=True); os.makedirs(f'{AQ}/_dados', exist_ok=True)
    for q in I: Image.fromarray(I[q]).save(f'{AQ}/saida/{n}/{n}_{q}.png', optimize=True)
    r = {q: m[q] for q in ('V', 'T', 'TU', 'TM', 'TP', 'N', 'C', 'W', 'morfs', 'dens')}; r.update(tipos=['lisa' if p.tipo == 'rabo' else p.tipo for p in c.pecas], nomes=[p.nome for p in c.pecas], J=c.J, tex=[I[q] for q in montagem.MATS], cad=c.cadeias, cadeias=[q['ossos'][0] for q in c.cadeias if len(q['ossos']) > 1], titulo=D['titulo']); pickle.dump(r, open(f'{AQ}/_dados/{n}.pkl', 'wb')); print(n, 'triangulos', len(m['T']), 'vertices', len(m['V']), 'juntas', len(c.J), {a: round(b, 2) for a, b in m['dens'].items()})
if __name__ == '__main__': gera(sys.argv[1])
