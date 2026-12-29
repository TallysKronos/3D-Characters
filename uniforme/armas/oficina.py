"""Oficina das armas: placas lapidadas, cabos, cordas, joias, guizos, penas e a exportacao.
As medidas sao lidas direto nas pranchas de cor (refs/01 a 03): X, Y = pontos do recorte ampliado 2x de cada linha (painel da espada, do arco e do escudo; ver px()).
Na arma pronta: origem na pega, z = para a ponta (ou para o alto do escudo), -y = frente do desenho, 1 unidade = 1,85 mm, como no resto do uniforme."""
import sys, os, json, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, os.path.join(AQ, '..', 'armaduras'), os.path.join(AQ, '..')]
from placas import *; from materia import *; import raster, montagem, vrm
from pintar import Tela
AQ = os.path.dirname(os.path.abspath(__file__)); PRETO = '14131A'; W0 = {'arma': 1.}
PAINEL = ((275, 0), (675, 860), (1070, 1620)); LINHA = (0, 328, 640)
CORES = dict(ouro=('FBC02D', 'C97F12', 'FFE680'), creme=('FDF1DC', 'DDC2A0', 'FFFAF0'), prata=('C9C9D2', '8D8EA0', 'F4F4FA'), couro_=('6B4A3A', '4A3028', '8C6652'), noite=('2A2230', '1A151F', '4B3F55'))
def triang(P, borda, C):
    """Delaunay dos pontos P, so o que cai dentro do contorno C"""
    n = len(P); m = P.mean(0); R = np.ptp(P, axis=0).max()*30; Q = np.vstack([P+np.random.default_rng(3).normal(0, 1e-4, P.shape), m+[-R, -R], m+[R, -R], m+[0, R]]); T = [(n, n+1, n+2)]
    def circ(T): a, b, c = [Q[[t[i] for t in T]] for i in range(3)]; d = 2*((a[:, 0]-c[:, 0])*(b[:, 1]-c[:, 1])-(b[:, 0]-c[:, 0])*(a[:, 1]-c[:, 1])); d = np.where(abs(d) < 1e-12, 1e-12, d); A = ((a-c)**2).sum(1); B = ((b-c)**2).sum(1); o = np.stack([(A*(b[:, 1]-c[:, 1])-B*(a[:, 1]-c[:, 1]))/d, (B*(a[:, 0]-c[:, 0])-A*(b[:, 0]-c[:, 0]))/d], 1)+c; return o, ((o-a)**2).sum(1)
    O, r = circ(T)
    for i in range(n):
        k = ((O-Q[i])**2).sum(1) < r; e = {}
        for t in [T[j] for j in np.nonzero(k)[0]]:
            for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): q = (min(a, b), max(a, b)); e[q] = e.get(q, 0)+1
        nv = [(a, b, i) for (a, b), c in e.items() if c == 1]; T = [t for t, x in zip(T, k) if not x]; o, s = circ(nv); O, r = np.vstack([O[~k], o]), np.r_[r[~k], s]; T += nv
    T = np.array([t for t in T if max(t) < n]); return T[sdf(P[T].mean(1), C) < -1e-3]
def reparte(C, passo):
    o = []
    for a, b in zip(C, np.roll(C, -1, 0)): k = max(1, int(np.ceil(np.linalg.norm(b-a)/passo))); o += [a+(b-a)*i/k for i in range(k)]
    return np.array(o)
def arco_(c, r, a0, a1, n=9, ry=None): t = np.radians(np.linspace(a0, a1, n)); return [(c[0]+r*np.cos(x), c[1]-(ry or r)*np.sin(x)) for x in t]       # graus, 90 = para cima no desenho
def lua(c, r, gira, k=.80, desl=.42):
    """meia-lua: circulo menos circulo; gira = para onde as pontas olham (graus)"""
    f = np.degrees(np.arccos(np.clip((desl**2+1-k**2)/(2*desl), -1, 1))); g = np.degrees(np.arctan2(np.sin(np.radians(f)), np.cos(np.radians(f))-desl)); q = c[0]+r*desl*np.cos(np.radians(gira)), c[1]-r*desl*np.sin(np.radians(gira)); return arco_(c, r, gira+f, gira+360-f, 22)+arco_(q, r*k, gira+360-g, gira+g, 16)
def suaviza(P, n=40, fecha=False): P = np.asarray(P, float); return linha(np.vstack([P, P[:1]]) if fecha else P, n)
class Tinta3(Materia, Tinta2):
    ONDA = .06
    def __init__(s, C): Tinteiro.__init__(s, {**CORES, **C}); s.geo = {}
    def __call__(s, t, T): t, _, m = t.partition('@'); s.geo[t][0](T, None) if t in s.geo else s.mat(T, t); m != 'nada' and getattr(s, 'm_'+(m or 'tecido'))(T, None, t)
    def m_face(s, T, g, t):
        """lamina e placa lapidada: cada faceta com o seu tom, chapado, e um fio de luz nas que olham para o alto"""
        v = T.n@LZ; s.escurece(T, (v-.10)*13); s.escurece_so(T, (v-.40)*60, (.93, .89, .90), (v > .10)*1.); s.clareia(T, (.80-v)*30, .45, 1., s.luz(T))
    def m_metal(s, T, g, t): l = s.escurece(T, (T.n@LZ+.02)*13, (.66, .66, .80), claro=(.68, .69, .80)); s.clareia(T, (.80-T.n@BR)*13, .85, l, (255, 255, 255)); s.clareia(T, (T.n[:, 2]+.75)*13, .3, 1-l, (190, 180, 225))
    def m_joia(s, T, g, t):
        """pedra lapidada: quatro tons pela direcao da faceta"""
        v = T.n@norma([-.55, -.25, .80]); s.escurece_so(T, (v-.05)*60, (.52, .58, .74), 1.); s.escurece_so(T, (v-.40)*60, (.82, .86, .92), 1.); s.clareia(T, (.62-v)*60, .55, 1., (235, 255, 255))
class Arma:
    def __init__(s, nome, tipo, linha_, eixo, origem, tam, cores, tex=None, gordo=None, curvo=True):
        """eixo = (de, ate) em pontos do recorte: vira o z da arma, com 'tam' metros entre os dois"""
        s.nome, s.tipo, s.k = nome, tipo, dict(espada=0, arco=1, escudo=2)[tipo]; a, b = [np.asarray(x, float) for x in eixo]; d = b-a; s.esc = tam/.00185/np.linalg.norm(d); d = d/np.linalg.norm(d); s.R = np.array([[-d[1], d[0]], [d[0], d[1]]]); s.o = np.asarray(origem, float); s.P = Tinta3(cores); s.L = []; s.tex = tex or dict(espada=512, arco=1024, escudo=1024)[tipo]; s.i = 0; s.pv = None; s.lado = np.zeros(2); s.curvo = curvo; s.go = gordo or dict(espada=1.3, arco=1.6, escudo=1.)[tipo]
    def pende(s, p=None, em=None, r=0.):
        """dali em diante a peca pende de p: o para baixo do desenho vira o para baixo da arma. em, r = guarda (ponto do recorte e raio) em cuja beira ela fica presa, para nao cair em cima da mao"""
        s.pv = None if p is None else np.asarray(p, float); s.lado = np.zeros(2)
        if em is not None: s.lado = ((np.asarray(em, float)-s.pv)@s.R.T+[r*.9, 0])*[1, -1]
    def l2(s, p):                                          # recorte -> (x, z)
        p = np.asarray(p, float)
        return (p-s.o)@s.R.T*s.esc if s.pv is None else (s.pv-s.o)@s.R.T*s.esc+(p-s.pv+s.lado)*[1, -1]*s.esc
    def px(s, T, pv=None, lado=0.):                                 # e a volta, para pintar
        q = np.stack([T.P[:, 0], T.P[:, 2]], 1); return q/s.esc@s.R+s.o if pv is None else (q-(pv-s.o)@s.R.T*s.esc)/s.esc*[1, -1]+pv-lado
    def p3(s, p, y=0.): p = np.atleast_2d(np.asarray(p, float)); q = s.l2(p[:, :2]); return np.stack([q[:, 0], np.broadcast_to(y, len(q))+(p[:, 2]*s.esc if p.shape[1] > 2 else 0), q[:, 1]], 1)
    def pinta(s, cor, partes=(), tracos=(), ink=1.):
        pv, la = s.pv, s.lado; partes = [(c, s.macia(q)) for c, q in partes]
        def f(T, g):
            X = s.px(T, pv, la); s.P.mat(T, cor)
            for c, q in partes: d = sdf(X, q)*s.esc; ink and T.tinta(PRETO, abs(d)-ink*.35); T.tinta(s.P.C[c][0], d)
            for q, w in tracos: T.tinta(PRETO, dseg(X, q)*s.esc-w)
        return f
    def macia(s, C, lim=46):
        """contorno curvo: nos cantos pouco dobrados a linha vira curva, nos cantos vivos ela continua viva"""
        C = np.asarray(C, float); n = len(C)
        if not s.curvo or n < 5: return C
        d = np.roll(C, -1, 0)-C; h = np.linalg.norm(d, axis=1); u = d/np.maximum(h, 1e-6)[:, None]; e = np.roll(u, 1, 0); vivo = (u*e).sum(1) < np.cos(np.radians(lim)); t = norma(u/np.maximum(h, 1e-6)[:, None]+e/np.maximum(np.roll(h, 1), 1e-6)[:, None]); o = []
        for i in range(n):
            j = (i+1) % n; k = max(1, min(4, int(h[i]//12))); a, b = (u[i] if vivo[i] else t[i])*h[i], (u[i] if vivo[j] else t[j])*h[i]
            if vivo[i] and not vivo[j]: a = 2*d[i]-b
            if vivo[j] and not vivo[i]: b = 2*d[i]-a
            for x in np.arange(k)/k: o.append((2*x**3-3*x*x+1)*C[i]+(x**3-2*x*x+x)*a+(3*x*x-2*x**3)*C[j]+(x**3-x*x)*b)
        return np.array(o)
    def _(s, V, F, U, tipo, dens, plano=True): s.i += 1; p = cola(Peca(f'p{s.i}', tipo, 'uniforme', V, F, U, dens), W0); p.plano = plano; s.L.append(p); return p
    def placa(s, C, cor, partes=(), esp=9., bis=10., crista=(), y=0., borda=1.5, mat='face', tracos=(), dens=2., passo=34, tras=True, ink=1., verso=None, reto=False):
        """placa de contorno livre: afina em bisel ate a beira; crista = [(x, y, altura)] pontos que levantam facetas. y > 0 = mais para tras. Alturas em pontos do recorte"""
        C = np.asarray(C, float) if reto else s.macia(C); esp, borda = esp*s.go, borda*s.go; crista = [(a, b, h*s.go) for a, b, h in crista]; C = C if ((C[:, 0]*np.roll(C[:, 1], -1)-np.roll(C[:, 0], -1)*C[:, 1]).sum() > 0) else C[::-1]; B = reparte(C, passo); I = []
        d = norma(np.roll(C, -1, 0)-C); e = np.roll(d, 1, 0); nn = np.stack([-d[:, 1], d[:, 0]], 1); ne = np.stack([-e[:, 1], e[:, 0]], 1); b = norma(nn+ne); q = C+b*(bis/np.maximum((b*nn).sum(1), .45))[:, None]; q = q[sdf(q, C) < -bis*.72]
        if len(q) > 2: q = reparte(q, passo*1.4); q = q[sdf(q, C) < -bis*.72]
        K = np.array([k for k in crista], float).reshape(-1, 3)
        if len(K) and len(q): q = q[np.min(np.linalg.norm(q[:, None]-K[None, :, :2], axis=2), 1) > bis*.5]
        X = np.vstack([B, q.reshape(-1, 2), K[:, :2]]); h = np.r_[np.full(len(B), borda), np.full(len(q), esp), K[:, 2]]; T = triang(X, B, C); n = len(X); x, z = s.l2(X).T; h = h*s.esc; F, U = [], []; uv = np.stack([x, -z], 1); f = np.stack([x, y*s.esc-h, z], 1); t = np.stack([x, y*s.esc+h, z], 1)
        t_ = f'p{s.i+1}x'; s.P.geo[t_] = (s.pinta(cor, partes, tracos, ink),); T3 = [list(a) for a in T]; T3 = [a if np.cross(f[a[1]]-f[a[0]], f[a[2]]-f[a[0]])[1] < 0 else a[::-1] for a in T3]; lado = [[i, (i+1) % len(B)] for i in range(len(B))]; V = np.vstack([f, t[:len(B)]]); F = list(T3); U = [uv[a] for a in T3]
        if borda > 0:                                      # a parede usa a cor logo para dentro da beira
            db = norma(np.roll(B, -1, 0)-B); nb = np.stack([-db[:, 1], db[:, 0]], 1); nb = norma(nb+np.roll(nb, 1, 0)); q = s.l2(B+nb*1.8/s.esc); dentro = np.stack([q[:, 0], -q[:, 1]], 1)
            for i, j in lado:
                a = [i, j, n+j, n+i]; c = (V[i]+V[j])/2; o = V[a].mean(0); nr = np.cross(V[j]-V[i], V[n+i]-V[i]); m = C.mean(0); w = B[(i+j)//2] if j else B[i]; meio = (B[i]+B[j])/2; tn = norma(B[j]-B[i]); fora = np.array([tn[1], -tn[0]]); fora = fora if sdf(np.array([meio+fora*2]), C)[0] > 0 else -fora; f3 = np.array([*(s.R@fora), 0])[[0, 2, 1]]; a = a if nr@f3 > 0 else a[::-1]; F.append(a); U.append(np.array([dentro[k % n if k < n else k-n] for k in a]))
        p = s._(V, F, U, f'{t_}@{mat}', dens)
        if verso:                                          # costas lisas, com uma costura rente a beira
            q = f'p{s.i+1}v'; c_ = C; pv, la = s.pv, s.lado
            def liso(T, g): s.P.mat(T, verso); T.tinta(s.P.C[verso][1], (abs(sdf(s.px(T, pv, la), c_)+bis*1.6)-1.6)*s.esc)
            s.P.geo[q] = (liso,); t = t*1.; t[:, 1] = y*s.esc+np.minimum(h, borda*s.esc+(h-borda*s.esc)*.3); s._(t, [a[::-1] for a in T3], [uv[a[::-1]] for a in T3], f'{q}@nada', dens*.6)
        elif tras: r = s._(t, [a[::-1] for a in T3], [uv[a[::-1]] for a in T3], f'{t_}@{mat}', dens); r.uvde = p; r.grupo = p.grupo
        return p
    def leque(s, base, pontas, larg, cor, y=0., esp=6., forma=(.30, .95, 1., .62, .04), cores=None, mat='face', nerv=True):
        """penas e folhas: cada uma da base ate a ponta, com nervura em relevo"""
        for i, q in enumerate(pontas):
            b, t = (np.asarray(base, float), np.asarray(q, float)) if np.ndim(q[0]) == 0 else [np.asarray(x, float) for x in q]; d = t-b; h = np.linalg.norm(d); d = d/h; l = np.array([-d[1], d[0]]); w = (larg[i] if np.ndim(larg) else larg)/2; ts = np.linspace(0, 1, 7); k = np.interp(ts, np.linspace(0, 1, len(forma)), forma)*w; C = [b+d*h*a+l*c for a, c in zip(ts, k)]+[b+d*h*a-l*c for a, c in zip(ts[::-1], k[::-1])]; s.placa(C, (cores or [cor])[i % len(cores or [cor])], (), esp*.55, w*.42, [(*(b+d*h*a), esp) for a in (.2, .45, .68)], y+i*.9, 1.2, mat, [(np.array(C+C[:1]), .55)]+([([b+d*h*.12, b+d*h*.72], .35)] if nerv else []), 2., 40)
    def tubo(s, P, r, cor, y=0., mat='ouro', n=8, chato=1., volta=False, m=None, plano=False, dens=2., giro=None):
        """tubo pelos pontos (x, y[, fundo]); r = raio ou lista"""
        P = np.asarray(P, float); P = P if P.shape[1] == 3 else np.c_[P, np.zeros(len(P))]; r = np.broadcast_to(np.asarray(r, float), len(P)) if np.ndim(r) == 0 or len(r) == len(P) else np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(r)), r)
        if m: Q = linha(np.c_[P, r], m); P, r = Q[:, :3], Q[:, 3]
        C = s.p3(P, y*s.esc); p = cano('t', f'{cor}@{mat}', C, r*s.esc, r*s.esc*chato, np.array([0, 1., 0]) if chato == 1. else norma(np.cross(np.gradient(C, axis=0), [0, 1., 0])), n, W0, dens, volta); s.i += 1; p.nome = p.grupo = f'p{s.i}'; p.plano = plano; s.L.append(p); return p
    def corda(s, P, r, cor, y=0., gomo=1.6, m=None, mat='tecido'):
        P = np.asarray(P, float); P = P if P.shape[1] == 3 else np.c_[P, np.zeros(len(P))]; L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); m = m or max(8, int(L/r/1.1)); C = s.p3(linha(P, m), y*s.esc); p = tranca('t', f'{cor}@{mat}', C, r*s.esc, W0, L/r/gomo/4, 2., 7); s.i += 1; p.nome = p.grupo = f'p{s.i}'; p.plano = False; s.L.append(p); return p
    def giro(s, p, perf, cor, eixo=None, y=0., n=10, mat='ouro', plano=True, chato=1., dens=2.):
        """peca torneada em volta do eixo (dois pontos do recorte, ou 'f' = virada para a frente): perf = [(altura, raio)]"""
        c = s.p3([p], y*s.esc)[0]; ex = np.array([0, -1., 0]) if isinstance(eixo, str) else UP if eixo is None else norma(np.diff(s.p3(np.array(eixo, float)), axis=0)[0]); up = UP if isinstance(eixo, str) else np.array([0, -1., 0]); q = torno('t', f'{cor}@{mat}', c, ex, up, [(a*s.esc, b*s.esc) for a, b in perf], W0, n, chato, dens); s.i += 1; q.nome = q.grupo = f'p{s.i}'; q.plano = plano; s.L.append(q); return q
    def gema(s, p, r, cor='ouro', y=0., eixo=None, mat='ouro', n=6, alto=1.): return s.giro(p, [(-r*1.02*alto, r*.38), (-r*.42*alto, r), (r*.42*alto, r), (r*1.02*alto, r*.38)], cor, eixo, y, n, mat)
    def bola(s, p, r, cor='ouro', y=0., mat='ouro', n=14): a = np.radians([6, 32, 58, 84, 110, 136, 160, 175]); return s.giro(p, [(-np.cos(x)*r, np.sin(x)*r) for x in a], cor, None, y, n, mat, False)
    def guizo(s, p, r, y=0.):
        t = f'g{s.i}'; e = s.esc; c = np.asarray(p, float); cima = np.array([0, -1.])@s.R.T if False else None; q = s.bola(p, r, t, y, 'ouro', 16); q.tipo = f'{t}@ouro'
        def f(T, g): s.P.mat(T, 'ouro'); X = (T.P-s.p3([p], y*e)[0])/e/r; d = np.minimum(np.hypot(X[:, 0], X[:, 2]+.10)-.17, np.maximum(abs(X[:, 0])-.055, abs(X[:, 2]+.42)-.32)); T.tinta(PRETO, d*r*e); T.tinta('C97F12', abs(X[:, 2]-.12)*r*e-.8, (abs(X[:, 0]) > .3)*1.)
        s.P.geo[t] = (f,)
    def joia(s, p, hu, w, cor, y=0., moldura='ouro', eixo=None, alto=.5, k=.58):
        """losango: moldura em bisel e pedra em piramide, dos dois lados"""
        c = np.asarray(p, float); d = norma(np.diff(np.asarray(eixo, float), axis=0)[0]) if eixo is not None else -(s.R.T@[0, -1.]); l = np.array([-d[1], d[0]]); Q = lambda z: [c+d*hu*z, c+l*w*z, c-d*hu*z, c-l*w*z]
        if moldura: s.placa(Q(1), moldura, (), w*.30/s.go, w*.2, (), y, w*.12/s.go, 'ouro', passo=99)
        s.placa(Q(k), cor, (), w*.12/s.go, w*.02, [(*c, w*(alto+.05)/s.go)], y+(w*.24 if y > 0 else -w*.24)*bool(moldura), w*.1/s.go, 'joia', passo=99, dens=2.4)
    def cabo(s, a, b, r, cor, voltas=5, y=0., mat='couro'):
        """cabo enfaixado"""
        a, b = np.asarray(a, float), np.asarray(b, float); u = (b-a)/np.linalg.norm(b-a); a, b = a-u*12, b+u*18; p = s.tubo([a+(b-a)*t for t in np.linspace(0, 1, voltas*2+1)], [r*(1.05 if i % 2 else .97) for i in range(voltas*2+1)], cor, y, mat, 10, .86); t = f'c{s.i}'; p.tipo = f'{t}@{mat}'
        def f(T, g): s.P.mat(T, cor); z = T.t*voltas+T.s*.9; T.tinta(s.P.C[cor][1], (abs(np.mod(z, 1)-.5)-.06)*T.ext[1]/voltas)
        s.P.geo[t] = (f,); return p
    def anel_(s, p, eixo, r, h, cor='ouro', y=0., mat='ouro', n=10, plano=True): return s.giro(p, [(-h/2, r*.86), (-h*.32, r), (h*.32, r), (h/2, r*.86)], cor, eixo, y, n, mat, plano, 1.)
    def alca(s, p, larg, cor='noite', y=10., fundo=50., deitada=False):
        """alca de couro atras do escudo, com as duas chapinhas. Sempre de pe e com 10 cm de vao: o antebraco passa por dentro"""
        fundo = .092/.00185/s.esc; larg = .078/.00185/s.esc
        p = np.asarray(p, float); d = np.array([1., 0]) if deitada else np.array([0, 1.]); s.tubo([(*(p+d*larg*np.sin(t)), fundo*max(np.cos(t), 0)) for t in np.radians(np.linspace(-90, 90, 11))], 14, cor, y, 'couro', 8, .55)
        for q in (1, -1): c = p+d*larg*q*1.04; s.placa([c+[-17, -14], c+[17, -14], c+[17, 14], c+[-17, 14]], 'ouro', (), 7, 5, (), y, 4., 'ouro', passo=99)
    # ---- montagem
    def monta(s):
        T = montagem.TAM['uniforme']; montagem.TAM['uniforme'] = s.tex
        try: m = montagem.monta(s.L)
        finally: montagem.TAM['uniforme'] = T
        s.P.mapa = Mapa(s.L); m['tex'] = atlas_plano(m, s.P, s.tex); m['tipos'] = [p.tipo for p in s.L]; m['nomes'] = [p.nome for p in s.L]; m['CORM'] = {i: (.9, .92, 1.) for i in range(9)}; return m
def atlas_plano(m, pinta, tam):
    """como forja.atlas, mas as pecas lapidadas usam a normal da propria faceta"""
    I = np.zeros((tam, tam, 3), np.float32); OK = np.zeros((tam, tam), bool); T, V, N, TU, TP = (m[k] for k in ('T', 'V', 'N', 'TU', 'TP')); FN = norma(np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])); D = dict(sola=0, sy=0)
    for ip, p in enumerate(m['pecas']):
        if p.uvde is not None: continue
        k = np.nonzero(TP == ip)[0]; Q = np.stack([TU[k][:, :, 0]*tam, (1-TU[k][:, :, 1])*tam], 2); a = Q.reshape(-1, 2); loc = (Q-a.min(0))/np.maximum(a.max(0)-a.min(0), 1e-6); loc = loc[:, :, ::-1] if p.gir else loc; ys, xs, P, NN, L = [], [], [], [], []
        def em(i, y, x, B): j = k[i]; ys.append(y); xs.append(x); P.append(B@V[T[j]]); NN.append(np.broadcast_to(FN[j], (len(y), 3)) if p.plano else B@N[T[j]]); L.append(B@loc[i])
        raster.pinta(Q, tam, tam, em)
        if not ys: continue
        y, x = np.concatenate(ys), np.concatenate(xs); d = p.dens*m['dens']['uniforme']; t = Tela(D, np.vstack(P), norma(np.vstack(NN)), np.vstack(L), 1/d); e = (a.max(0)-a.min(0))/d; t.ext = e[::-1] if p.gir else e; t.dobra = (0, 0); t.P = np.vstack(P); pinta(p.tipo, t); I[y, x] = t.c; OK[y, x] = True
    for _ in range(6):
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): o2 = np.roll(OK, d, ax) & ~OK; I[o2] = np.roll(I, d, ax)[o2]; OK = OK | o2
    I[~OK] = I[OK].mean(0); return np.clip(I, 0, 255).astype(np.uint8)
