"""Kit das bases: uma forma neutra, uma folha de pintura com lugares fixos e enfeites prontos. Quem usa: armas.py, objetos.py e armadura.py.
Medidas em metros. x = direita de quem olha, -y = frente, z = alto. Cada parte tem o seu retangulo na folha (AREAS), e esse lugar nao muda com a forma:
uma pintura serve em qualquer variacao. Cor lisa de enfeite sai da paleta, no rodape da folha."""
import sys, os, io, numpy as np
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); UN = os.path.join(AQ, '..'); sys.path[:0] = [AQ, os.path.join(UN, 'armas'), os.path.join(UN, 'armaduras'), UN]
from oficina import triang, reparte, sdf; import raster, vrm
AQ = os.path.dirname(os.path.abspath(__file__)); TAM, SS, TINTA = 1024, 2, '#14131a'
FIXAS = dict(ouro='#fbb22c', prata='#c3c6d4', creme='#fdedd2', noite='#3a3244', couro='#7a4f38', madeira='#b57a45', vidro='#bfe9ee', osso='#f0dfc0', folhagem='#5fae4a')
LUZ = np.array([-.48, -.56, .68]); LUZ = LUZ/np.linalg.norm(LUZ); PAL = 912; VAGAS = 20
un = lambda v: np.asarray(v, float)/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
rgb = lambda c: np.array([int((c := c.lstrip('#') if len(c) > 5 else ''.join(x*2 for x in c.lstrip('#')))[i:i+2], 16) for i in (0, 2, 4)], float)
hexa = lambda c: '#%02x%02x%02x' % tuple(int(x) for x in np.clip(c, 0, 255))
def tom(c, k):                                            # 0 = sombra, 1 = cor, 2 = luz
    c = rgb(c); return hexa([c*[.66, .61, .74], c, c+(255-c)*.34][k])
def roda(v, g): v = un(np.asarray(v, float)); a = np.radians(g); K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def curva(P, n):                                          # Catmull-Rom pelos pontos
    P = np.asarray(P, float)
    if len(P) < 3: t = np.linspace(0, 1, n)[:, None]; return P[0]*(1-t)+P[-1]*t
    Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for s in np.linspace(0, len(P)-1, n): i = min(int(s), len(P)-2); t = s-i; a, b, c, d = Q[i:i+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
def regular(n, r=1., ry=None, g0=90): a = np.radians(g0+np.arange(n)*360/n); return np.stack([np.cos(a)*r, np.sin(a)*(ry or r)], 1)
# ---- simbolos: contornos de -1 a 1, y para cima
def _estrela(n, k): a = np.radians(90+np.arange(2*n)*180/n); r = np.where(np.arange(2*n) % 2, k, 1.); return np.stack([np.cos(a)*r, np.sin(a)*r], 1)
def _lua(): a = np.radians(np.linspace(50, 310, 24)); b = np.radians(np.linspace(295, 65, 20)); return np.vstack([np.stack([np.cos(a), np.sin(a)], 1), np.stack([.36+.76*np.cos(b), .80*np.sin(b)], 1)])
def _esp(P, n=40): P = np.asarray(P, float); return curva(np.vstack([P, P[:1]]), n)[:-1]
SIMB = dict(estrela=_estrela(5, .46), sol=_estrela(8, .58), brilho=_estrela(4, .28), lua=_lua(), losango=np.array([[0, 1], [.62, 0], [0, -1], [-.62, 0]]), disco=regular(28),
 raio=np.array([[.15, 1], [-.55, -.10], [-.06, -.06], [-.30, -1], [.58, .22], [.08, .18], [.50, 1]]), gota=np.vstack([[0, 1], _esp([[.35, .25], [.62, -.35], [0, -.95], [-.62, -.35], [-.35, .25]])[:-7]]),
 folha=np.vstack([curva([[0, 1], [.55, .35], [.45, -.45], [0, -.8]], 12), [[.07, -1], [-.07, -1]], curva([[0, -.8], [-.45, -.45], [-.55, .35], [0, 1]], 12)[:-1]]),
 chama=_esp([[.05, 1], [.20, .45], [.52, .55], [.66, -.20], [.34, -.86], [-.34, -.86], [-.66, -.15], [-.40, .25], [-.20, .10]], 46),
 olho=np.vstack([curva([[-1, 0], [0, .55], [1, 0]], 14), curva([[1, 0], [0, -.55], [-1, 0]], 14)[1:-1]]), coracao=_esp([[0, .45], [.5, .85], [.95, .35], [.5, -.35], [0, -.9], [-.5, -.35], [-.95, .35], [-.5, .85]], 44),
 cruz=np.array([[-.3, 1], [.3, 1], [.3, .3], [1, .3], [1, -.3], [.3, -.3], [.3, -1], [-.3, -1], [-.3, -.3], [-1, -.3], [-1, .3], [-.3, .3]]), coroa=np.array([[-1, .7], [-.5, .1], [0, .9], [.5, .1], [1, .7], [.75, -.7], [-.75, -.7]]),
 pata=None, seta=np.array([[0, 1], [.8, .1], [.3, .1], [.3, -1], [-.3, -1], [-.3, .1], [-.8, .1]]))
class Pincel:
    """pinta dentro de uma area da folha. x, y de 0 a 1 (0, 0 = canto de cima); s = tamanho em relacao a largura da area"""
    def __init__(s, o, area): s.o, s.a, s.e = o, o.AREAS[area][:4], o.ESTICA.get(area, 1.); x, y, w, h = s.a; s.im = o.folha.crop((x, y, x+w, y+h)).resize((w*SS, h*SS)); s.d = ImageDraw.Draw(s.im); s.W, s.H = w*SS, h*SS
    def fim(s): s.o.folha.paste(s.im.resize(s.a[2:], Image.LANCZOS), s.a[:2])
    def px(s, P): return [(x*s.W, y*s.H) for x, y in P]
    def fundo(s, c): s.d.rectangle((0, 0, s.W, s.H), fill=s.o.cor(c)); return s
    def forma(s, P, c, tinta=5):
        q = s.px(P); s.d.polygon(q, fill=s.o.cor(c)); tinta and s.d.line(q+q[:2], fill=TINTA, width=int(tinta*SS), joint='curve'); return s
    def traco(s, P, c='tinta', w=5): s.d.line(s.px(P), fill=s.o.cor(c), width=int(w*SS), joint='curve'); return s
    def beira(s, y, c, forma='reto', n=5, alt=.06, sobe=False, tinta=5, fase=0.):
        """cobre de y ate a ponta de baixo (ou de cima, com sobe) com uma beira recortada que emenda nas costas"""
        x = np.linspace(0, 1, n*24+1); k = abs((x*n+fase) % 1-.5)*2; f = dict(reto=k*0, dente=k, onda=.5-.5*np.cos(np.pi*k), chama=k**2.2, arco=1-np.sqrt(np.maximum(0, 1-k*k)))[forma]; q = y+(f-.5)*alt*(1 if not sobe else -1); e = [(1.1, -1.), (-.1, -1.)] if sobe else [(1.1, 2.), (-.1, 2.)]
        P = [(-.1, q[0]), *zip(x, q), (1.1, q[-1])]; s.d.polygon(s.px(P+e), fill=s.o.cor(c)); tinta and s.traco(P, 'tinta', tinta); return s
    def faixa(s, y0, y1, c, tinta=5): s.d.rectangle((-9, y0*s.H, s.W+9, y1*s.H), fill=s.o.cor(c)); [s.traco([(-.1, y), (1.1, y)], 'tinta', tinta) for y in (y0, y1) if tinta]; return s
    def repete(s, nome, y, sz, c, n=5, tinta=4, gira=0, fase=.5): [s.simb(nome, (i+fase)/n+d, y, sz, c, tinta, gira) for i in range(n) for d in ((0,) if fase == .5 else (0, 1))]; return s
    def simb(s, nome, x, y, sz, c, tinta=5, gira=0, alto=1.):
        """desenha um simbolo pronto (ver SIMB) ou uma lista de pontos de -1 a 1"""
        if isinstance(nome, str) and nome == 'pata': s.simb('disco', x, y+sz*.38*s.W/s.H, sz*.55, c, tinta); [s.simb('disco', x+sz*a, y-sz*b*s.W/s.H, sz*.25, c, tinta) for a, b in ((-.72, .12), (-.27, .62), (.27, .62), (.72, .12))]; return s
        P = (SIMB[nome] if isinstance(nome, str) else np.asarray(nome, float))*[1, alto]; a = np.radians(gira); P = P@np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])*[1, 1/s.e]; return s.forma([(x+p[0]*sz, y-p[1]*sz*s.W/s.H) for p in P], c, tinta)
class Base:
    """AREAS = nome: (x, y, largura, altura, rotulo, dica)"""
    LUZ, CORTE = LUZ, -.02; AREAS = {}; ESTICA = {}                                # ESTICA: quanto o desenho estica na vertical ao ir para o 3D; os simbolos ja descontam
    def __init__(s, nome, tipo, cores):
        c = cores.split(); s.nome, s.tipo = nome, tipo; s.ESTICA = dict(s.ESTICA); s.C = dict(FIXAS, tinta=TINTA, **{k: c[i] if i < len(c) else c[-1] for i, k in enumerate('abcd')}); s.ordem = [*'abcd', *FIXAS]; s.P = []; s.folha = Image.new('RGB', (TAM, TAM), '#808080'); s.extra = {}
        d = ImageDraw.Draw(s.folha); l = TAM//VAGAS
        for i, k in enumerate(s.ordem): s._vaga(i, s.C[k])
    def _vaga(s, i, c): l = TAM//VAGAS; d = ImageDraw.Draw(s.folha); [d.rectangle((i*l, PAL+j*37, i*l+l, PAL+j*37+37), fill=tom(c, j)) for j in range(3)]
    def lugar(s, c):
        """lugar da cor na paleta; cor avulsa (#rrggbb) ganha uma das vagas livres"""
        if c not in s.ordem:
            if len(s.ordem) >= VAGAS: raise ValueError(f'{s.nome}: cores avulsas demais, use as da paleta')
            s.ordem.append(c); s._vaga(len(s.ordem)-1, s.cor(c))
        return s.ordem.index(c)
    def cor(s, c): return s.C.get(c, c)
    def pinta(s, area, f): p = Pincel(s, area); f(p); p.fim(); return s
    def _(s, V, F, U=None, area=None, cor=None, liso=False, volta=False, W=None):
        """junta uma parte. U = lugar na area (0 a 1) por canto; sem area, usa a cor lisa. volta = vira tudo para fora pelo volume"""
        V = np.asarray(V, float); T, K = [], []
        for i, f in enumerate(F):
            for j in range(1, len(f)-1): T.append((f[0], f[j], f[j+1])); K.append((U[i][0], U[i][j], U[i][j+1]) if U is not None else ((0, 0),)*3)
        T, K = np.array(T), np.array(K, float); n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); ok = np.linalg.norm(n, axis=1) > 1e-10; T, K = T[ok], K[ok]
        if volta and np.einsum('ij,ij->i', V[T[:, 0]]-V.mean(0), np.cross(V[T[:, 1]]-V.mean(0), V[T[:, 2]]-V.mean(0))).sum() < 0: T, K = T[:, ::-1], K[:, ::-1]
        p = dict(V=V, T=T, U=K, area=area, cor=cor, liso=liso, W=W); s.P.append(p); return p
    def grade(s, A, area=None, cor=None, u=None, v=None, fecha=False, tampas=False, liso=False, W=None, volta=True):
        """superficie por fileiras A[linha, coluna]; fecha = a ultima coluna emenda na primeira"""
        A = np.asarray(A, float); m, n = A.shape[:2]; q = n if fecha else n-1; u = np.linspace(0, 1, q+1) if u is None else u; v = np.linspace(0, 1, m) if v is None else v; F, U = [], []
        for i in range(m-1):
            for j in range(q): k = (j+1) % n; F.append((i*n+j, (i+1)*n+j, (i+1)*n+k, i*n+k)); U.append(((u[j], v[i]), (u[j], v[i+1]), (u[j+1], v[i+1]), (u[j+1], v[i])))
        V = A.reshape(-1, 3)
        if tampas:
            V = np.vstack([V, A[0].mean(0), A[-1].mean(0)]); a, b = len(V)-2, len(V)-1
            for j in range(q): k = (j+1) % n; F += [(a, j, k), (b, (m-1)*n+k, (m-1)*n+j)]; U += [((u[j], v[0]), (u[j], v[0]), (u[j+1], v[0])), ((u[j], v[-1]), (u[j+1], v[-1]), (u[j], v[-1]))]
        return s._(V, F, U, area, cor, liso, volta, W)
    def torno(s, perf, n=12, onde=(0, 0, 0), eixo=(0, 0, 1), area=None, cor=None, liso=False, chato=1., g0=0., v=None):
        """peca redonda: perf = [(altura, raio)], da ponta de baixo para a de cima. Na folha, a frente fica no meio"""
        perf = np.array(perf, float)[::-1]; e = un(eixo); f = np.array([0, -1., 0]); f = un(f-e*(f@e)) if abs(f@e) < .9 else np.array([0, 0, 1.]); f = un(f-e*(f@e)); l = np.cross(f, e); a = np.radians(np.arange(n)*360/n+180+g0)
        A = np.array([[np.asarray(onde, float)+e*z+(f*np.cos(x)*chato-l*np.sin(x))*max(r, 1e-4) for x in a] for z, r in perf]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(perf, axis=0), axis=1))]; return s.grade(A, area, cor, v=d/d[-1] if v is None else v, fecha=True, tampas=True, liso=liso)
    def tubo(s, P, r, n=6, area=None, cor=None, m=None, chato=1., volta=False, liso=False, lado=None):
        """tubo pelos pontos; r = numero ou lista ao longo do caminho; volta = anel fechado"""
        P = np.asarray(P, float); r = np.atleast_1d(np.asarray(r, float)); P = curva(np.vstack([P, P[:1]]) if volta and m else P, m+(1 if volta else 0))[:-1 if volta else None] if m else P; k = len(P); R = np.interp(np.linspace(0, 1, k), np.linspace(0, 1, len(r)), r) if len(r) > 1 else np.full(k, r[0])
        D = un(np.roll(P, -1, 0)-np.roll(P, 1, 0)) if volta else un(np.gradient(P, axis=0)); L = np.array(lado, float) if lado is not None else np.array([0, -1., 0]); L = L if abs(D@L).max() < .93 else np.array([1., 0, 0]) if abs(D[:, 0]).max() < .93 else np.array([.3, .4, .87]); X = un(L-D*(D@L)[:, None]); Y = np.cross(D, X); a = np.arange(n)*2*np.pi/n
        A = np.array([[P[i]+(X[i]*np.cos(x)*chato+Y[i]*np.sin(x))*R[i] for x in a] for i in range(k)]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; A = np.concatenate([A, A[:1]]) if volta else A; w = np.linspace(0, 1, len(A)) if volta else d/d[-1]
        return s.grade(A, area, cor, v=w, fecha=True, tampas=not volta, liso=liso)
    def placa(s, C, esp=.01, bis=.008, borda=.002, crista=(), area=None, cor=None, onde=(0, 0, 0), R=None, passo=.05, quad=None, bojo=None, costas=None, gordo=1.):
        """chapa de contorno livre C (x, z), afinada na beira. crista = [(x, z, altura)] levanta facetas. quad = (cx, cz, meia largura) que a area mostra. costas = cor lisa atras"""
        C = np.asarray(C, float); K = 1000.; C = C*K; C = C if (C[:, 0]*np.roll(C[:, 1], -1)-np.roll(C[:, 0], -1)*C[:, 1]).sum() > 0 else C[::-1]; B = reparte(C, passo*K); d = un(np.roll(C, -1, 0)-C); e = np.roll(d, 1, 0); nn, ne = np.stack([-d[:, 1], d[:, 0]], 1), np.stack([-e[:, 1], e[:, 0]], 1); b = un(nn+ne); w = bis*K
        q = C+b*(w/np.maximum((b*nn).sum(1), .45))[:, None]; q = q[sdf(q, C) < -w*.72]; q = reparte(q, passo*K*1.3) if len(q) > 2 else q; q = q[sdf(q, C) < -w*.72] if len(q) else np.zeros((0, 2)); cr = np.array(crista, float).reshape(-1, 3)
        if len(cr) and len(q): q = q[np.min(np.linalg.norm(q[:, None]-cr[None, :, :2]*K, axis=2), 1) > w*.5]
        X = np.vstack([B, q, cr[:, :2]*K]); h = np.r_[np.full(len(B), borda), np.full(len(q), esp), cr[:, 2]]; T = triang(X, B, C); X = X/K; n = len(X); k = np.array([bojo(*p) for p in X]) if bojo else 0.
        f = np.stack([X[:, 0], -h-k, X[:, 1]], 1); t = np.stack([X[:, 0], (h if costas is None else np.full(n, borda))*gordo-k, X[:, 1]], 1); a = [t_ if np.cross(f[t_[1]]-f[t_[0]], f[t_[2]]-f[t_[0]])[1] < 0 else t_[::-1] for t_ in T]; m = len(B); lad = [(i, (i+1) % m) for i in range(m)]; c = X.mean(0)
        cx, cz, me = quad or (*(X.max(0)+X.min(0))/2, np.ptp(X, axis=0).max()/2); ar = s.AREAS[area] if area else (0, 0, 1, 1); pr = ar[3]/ar[2]; uv = np.stack([.5+(X[:, 0]-cx)/me/2, .5-(X[:, 1]-cz)/me/2/pr], 1); g = (lambda V: np.asarray(onde)+(V if R is None else V@np.asarray(R).T))
        s._(g(f), a, [uv[list(x)] for x in a], area, cor); F = []
        for i, j in lad: F.append((i, m+i, m+j, j))
        Vl = np.vstack([f[:m], t[:m]]); um = [(B[j]-B[i]) for i, j in lad]; F = [x if np.cross(Vl[x[1]]-Vl[x[0]], Vl[x[2]]-Vl[x[0]])@np.array([um[i][1], 0, -um[i][0]]) > 0 else x[::-1] for i, x in enumerate(F)]; ub = np.vstack([uv[:m], uv[:m]]); s._(g(Vl), F, [ub[list(x)] for x in F], area, cor)
        s._(g(t), [x[::-1] for x in a], [uv[list(x[::-1])] for x in a], None if costas else area, costas or cor); return s
    def caixa(s, tam, onde=(0, 0, 0), areas=None, cor=None, canto=None, ch=.012, R=None, afina=1.):
        """caixa com a quina cortada; onde = meio da base. areas = dict(frente, lado, costas, topo, base); o que faltar usa a cor. afina = largura de cima em relacao a de baixo"""
        x, y, z = np.asarray(tam, float)/2; c = min(ch, x*.45, y*.45, z*.45); areas = areas or {}; ix = {}; V = []
        def p(sx, sy, sz, e):
            k = (sx, sy, sz, e)
            if k not in ix: q = np.array([sx*(x-c*(e != 0)), sy*(y-c*(e != 1)), sz*(z-c*(e != 2))]); q[:2] *= 1+(afina-1)*(q[2]/z+1)/2; ix[k] = len(V); V.append(q+[0, 0, z])
            return ix[k]
        faces = []; S = (-1, 1)
        for nome, e, sg in (('frente', 1, -1), ('costas', 1, 1), ('lado', 0, 1), ('lado', 0, -1), ('topo', 2, 1), ('base', 2, -1)):
            o = [k for k in range(3) if k != e]; f = []; u = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): t = [0, 0, 0]; t[e] = sg; t[o[0]] = a; t[o[1]] = b; f.append(p(*t, e)); u.append(((a*(-sg if e == 0 else 1 if e == 2 or sg < 0 else -1)+1)/2, 1-(b+1)/2))
            faces.append((nome, [f], [u]))
        q = []
        for e, g in ((0, 1), (0, 2), (1, 2)):
            o = 3-e-g
            for a in S:
                for b in S: t = lambda w, k: p(*[a if i == e else b if i == g else w for i in range(3)], k); q.append((t(-1, e), t(1, e), t(1, g), t(-1, g)))
        q += [(p(a, b, c_, 0), p(a, b, c_, 1), p(a, b, c_, 2)) for a in S for b in S for c_ in S]; V = np.array(V); m = V.mean(0); g = (lambda A: np.asarray(onde)+(A if R is None else A@np.asarray(R).T))
        def vira(f, u=None): k = np.cross(V[f[1]]-V[f[0]], V[f[2]]-V[f[0]])@(V[list(f)].mean(0)-m) < 0; return (f[::-1] if k else f, u if u is None else u[::-1] if k else u)
        for nome, f, u in faces: f, u = vira(f[0], u[0]); s._(g(V), [f], [u], areas.get(nome), cor)
        s._(g(V), [vira(f)[0] for f in q], None, None, canto or cor or 'a'); return s
    # ---- enfeites prontos, em cor lisa. p = onde prende, d = para onde aponta
    def bola(s, p, r, cor='ouro', n=8): a = np.radians([0, 30, 65, 115, 150, 180]); return s.torno([(-np.cos(x)*r, np.sin(x)*r) for x in a], n, p, cor=cor)
    def gema(s, p, r, cor='b', d=(0, 0, 1), alto=1.3, n=6): return s.torno([(-r*alto, 0), (-r*.35*alto, r), (r*.35*alto, r), (r*alto, 0)], n, p, d, cor=cor)
    def anel(s, p, r, e, cor='ouro', d=(0, 0, 1), n=12, chato=1.): return s.torno([(-e, r*.9), (-e*.6, r), (e*.6, r), (e, r*.9)], n, p, d, cor=cor, chato=chato)
    def chifre(s, p, d, comp, r, cor='creme', curvo=(0, 0, .5), n=6, m=7): p = np.asarray(p, float); d = un(d); c = np.asarray(curvo, float); return s.tubo([p+d*comp*t+c*comp*t*t for t in np.linspace(0, 1, m)], [r, r*.92, r*.7, r*.4, .0006], n, cor=cor)
    def lamina_(s, p, d, comp, larg, cor='a', lado=(0, -1, 0), esp=.006, forma='folha'):
        """chapinha em ponta (pena, folha, espinho, petala): sai de p na direcao d, com a face para 'lado'"""
        k = dict(folha=[(0, .25), (.3, .5), (.6, .42), (1, 0)], pena=[(0, .2), (.45, .42), (.8, .5), (1, 0)], espinho=[(0, .5), (.4, .3), (1, 0)], petala=[(0, .2), (.5, .45), (.85, .42), (1, 0)])[forma]; P = [(-w*larg, t*comp) for t, w in k]+[(w*larg, t*comp) for t, w in k[-2::-1]]; z = un(d); f = np.asarray(lado, float); f = un(f-z*(f@z)); x = np.cross(-f, z); return s.placa(P, esp, larg*.16, .0015, [(0, comp*.45, esp*2)], cor=cor, onde=p, R=np.stack([x, -f, z], 1), passo=.2)
    def leque(s, p, angulos, comp, larg, cores='a', lado=(0, -1, 0), forma='pena', vira=1):
        """asa, juba ou folhagem: uma chapinha por angulo (graus, 0 = para cima, 90 = para a direita)"""
        cs = cores.split(); f = un(lado); z = np.array([0, 0, 1.]); z = un(z-f*(z@f)) if abs(z@f) < .9 else np.array([0, 1., 0]); x = np.cross(-f, z)*vira; n = len(angulos)
        for i, a in enumerate(angulos): a = np.radians(a); cp = comp[i] if np.ndim(comp) else comp; s.lamina_(np.asarray(p, float)+f*.003*(i % 2), z*np.cos(a)+x*np.sin(a), cp, larg, cs[i % len(cs)], lado, forma=forma)
        return s
    def fita(s, P, larg, cor='b', esp=.004): return s.tubo(P, [larg*.5, larg*.5, larg*.45, larg*.5], 4, cor=cor, m=9, chato=esp/larg*2)
    def laco(s, p, r, cor='b'):
        p = np.asarray(p, float)
        for k in (-1, 1): s.lamina_(p, (k, 0, .35), r, r*.9, cor, forma='petala'); s.lamina_(p, (k*.5, 0, -1), r*1.1, r*.45, cor, forma='pena')
        return s.gema(p-[0, .006, 0], r*.2, cor)
    # ---- montar, pintar a sombra e gravar
    def manual(s): return f'{AQ}/pintadas/{s.tipo}_{s.nome}.png'
    def salva_folha(s):
        """folha lisa, sem sombra, para retocar a mao; se o arquivo existir em pintadas/, ele vale no lugar da receita"""
        os.makedirs(f'{AQ}/pintadas', exist_ok=True); s.folha.save(s.manual(), optimize=True); return s.manual()
    def monta(s):
        """uma malha so, com a folha ja sombreada: o tom sai da direcao de cada faceta"""
        V, T, TU, N, W, TP = [], [], [], [], [], []; b = 0; [s.lugar(p['cor'] or 'a') for p in s.P if p['area'] is None]; I = np.asarray(s.folha, float).copy(); f = s.manual(); I[:PAL] = np.asarray(Image.open(f).convert('RGB').resize((TAM, TAM)), float)[:PAL] if os.path.exists(f) else I[:PAL]; feito = np.zeros((TAM, TAM), bool); l = TAM//VAGAS
        for ip, p in enumerate(s.P):
            TP.append(np.full(len(p['T']), ip)); v, t, u = p['V'], p['T'], p['U']; f = np.cross(v[t[:, 1]]-v[t[:, 0]], v[t[:, 2]]-v[t[:, 0]]); nv = np.zeros_like(v); [np.add.at(nv, t[:, k], f) for k in range(3)]; nv, f = un(nv), un(f)
            if p['area'] is None:
                i = s.lugar(p['cor'] or 'a'); q = f@s.LUZ; k = np.where(q > .62, 2, np.where(q > s.CORTE-.06, 1, 0)); c = np.stack([np.full(len(t), i*l+l/2), PAL+k*37+18.5], 1); u = np.repeat(c[:, None], 3, 1)
            else:
                x, y, w, h = s.AREAS[p['area']][:4]; u = np.clip(u, 0, 1)*[w-5, h-5]+[x+2.5, y+2.5]; novo = np.zeros_like(feito)
                def em(j, ys, xs, B):
                    k = ~(feito[ys, xs] | novo[ys, xs]); ys, xs = ys[k], xs[k]; q = (un(B[k]@nv[t[j]]) if p['liso'] else f[j][None])@s.LUZ; q = np.broadcast_to(q, len(ys)); c = I[ys, xs]; I[ys, xs] = np.where((q > .66)[:, None], c+(255-c)*.20, np.where((q > s.CORTE)[:, None], c, c*[.72, .67, .80])); novo[ys, xs] = True
                raster.pinta(u, TAM, TAM, em); feito |= novo
            V.append(v); N.append(nv); T.append(t+b); TU.append(u/TAM); b += len(v); W += p['W'] if p['W'] is not None else [None]*len(v)
        OK = feito.copy(); OK[PAL:] = True
        for _ in range(5):
            for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): o = np.roll(OK, d, ax) & ~OK; o[PAL-1:] = False; I[o] = np.roll(I, d, ax)[o]; OK = OK | o
        TU = np.concatenate(TU); TU[:, :, 1] = 1-TU[:, :, 1]; V = np.concatenate(V); s.m = dict(V=V, N=np.concatenate(N), T=np.concatenate(T), TU=TU, W=W, tex=np.clip(I, 0, 255).astype(np.uint8), C=np.ones(len(V))); s.m['TM'] = np.zeros(len(s.m['T']), int); s.m['TP'] = np.concatenate(TP); return s.m
    def png(s): b = io.BytesIO(); Image.fromarray(s.m['tex']).quantize(255, dither=0).save(b, 'PNG', optimize=True); return b.getvalue()
    def grava(s, arq=None):
        """um .glb parado, no mesmo formato das armas atuais: y = alto, frente em -z"""
        m = s.m if hasattr(s, 'm') else s.monta(); V = m['V']@vrm.EIX.T; N = m['N']@vrm.EIX.T; n = f'{s.nome}_{s.tipo}'; g = vrm.Glb(); G = g.G; u, inv = np.unique(np.c_[m['T'].reshape(-1), np.round(m['TU'].reshape(-1, 2), 6)], axis=0, return_inverse=True); i = u[:, 0].astype(int); ex = dict(base=s.tipo, **s.extra)
        G.update(images=[dict(name=n, mimeType='image/png', bufferView=g.vista(s.png()))], textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], extensionsUsed=['KHR_materials_unlit'], extras=ex, materials=[dict(name=n, pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0., roughnessFactor=.9), extensions=dict(KHR_materials_unlit={}))])
        G['meshes'] = [dict(name=n, primitives=[dict(attributes=dict(POSITION=g.dado(V[i].astype('<f4'), 'VEC3', True, 34962), NORMAL=g.dado(N[i].astype('<f4'), 'VEC3', False, 34962), TEXCOORD_0=g.dado(np.stack([u[:, 1], 1-u[:, 2]], 1).astype('<f4'), 'VEC2', False, 34962)), indices=g.dado(inv.reshape(-1).astype('<u2'), 'SCALAR', False, 34963), material=0)])]
        G['nodes'] = [dict(name=n, mesh=0)]; G['scenes'] = [dict(nodes=[0], extras=ex)]; arq = arq or f'{AQ}/saida/{s.tipo}/{s.nome}.glb'; os.makedirs(os.path.dirname(arq), exist_ok=True); g.grava(arq); return arq
    def foto(s, ang=(20,), L=300, H=420, fundo=(232, 236, 242), alto=0.):
        m = s.m if hasattr(s, 'm') else s.monta()
        if alto: return np.concatenate([s._de_cima(m, a, L, H, fundo, alto) for a in ang], 1)
        V = m['V']; c = (V.max(0)+V.min(0))/2; d = np.ptp(V, axis=0); e = min(H*.92/d[2], L*.92/max(np.hypot(d[0], d[1])*.94, 1e-6)); return np.concatenate([raster.render(m, [m['tex']], a, 0, c[2], e, L, H, contorno=1.5/e, fundo=fundo, V=V-[c[0], c[1], 0]) for a in ang], 1)
def icone(s, lado=256, gira=None, alto=None, arq=None):
    """desenho da bolsa: fundo transparente, contorno escuro e margem igual em todos"""
    m = s.m if hasattr(s, 'm') else s.monta(); R = roda((1, 0, 0), s.alto if alto is None else alto)@roda((0, 0, 1), -(s.gira if gira is None else gira)); V = m['V']@R.T; c = (V.max(0)+V.min(0))/2; d = np.ptp(V, axis=0); L = lado*2; e = L*.86/max(d[0], d[2])
    A, B = [raster.render(dict(m, N=m['N']@R.T), [m['tex']], 0, 0, c[2], e, L, L, contorno=L*.011/e, fundo=f, V=V-[c[0], c[1], 0]).astype(float) for f in ((0, 0, 0), (255, 255, 255))]; al = np.clip(255-(B-A).mean(2), 0, 255); im = np.dstack([np.where(al[..., None] > 0, A*255/np.maximum(al, 1)[..., None], 0), al]).clip(0, 255).astype(np.uint8); im = Image.fromarray(im).resize((lado, lado), Image.LANCZOS)
    if arq: os.makedirs(os.path.dirname(arq), exist_ok=True); im.save(arq, optimize=True)
    return im
Base.icone, Base.gira, Base.alto = icone, 20, 12
def _de_cima(s, m, a, L, H, fundo, alto):
    R = roda((1, 0, 0), alto)@roda((0, 0, 1), -a); V = m['V']@R.T; c = (V.max(0)+V.min(0))/2; d = np.ptp(V, axis=0); e = min(H*.86/d[2], L*.94/d[0]); return raster.render(dict(m, N=m['N']@R.T), [m['tex']], 0, 0, c[2]-.03*H/e, e, L, H, contorno=1.5/e, fundo=fundo, V=V-[c[0], c[1], 0])
Base._de_cima = _de_cima
def fonte(t):
    for f in ('arialbd.ttf', 'DejaVuSans-Bold.ttf'):
        try: return ImageFont.truetype(f, t)
        except OSError: pass
    return ImageFont.load_default()
CLAROS = ['#fdf4e3', '#dde3f1', '#e2f0dc', '#f6dfe9', '#fbe9c9', '#dcf0f0', '#eae0f5', '#f3d6d0']
def guia(cls, arq, titulo):
    """o mapa: cada lugar da folha com nome e dica"""
    im = Image.new('RGB', (TAM, TAM), '#ffffff'); d = ImageDraw.Draw(im)
    for i, (k, (x, y, w, h, rot, dica)) in enumerate(cls.AREAS.items()):
        d.rectangle((x, y, x+w, y+h), fill=CLAROS[i % 8], outline='#3b2140', width=3); [d.line((x+w*q/4, y, x+w*q/4, y+h), fill='#c9c2d6') for q in (1, 3)]; d.line((x+w/2, y, x+w/2, y+h), fill='#8d84a6', width=2); d.line((x, y+h/2, x+w, y+h/2), fill='#c9c2d6'); d.rectangle((x, y, x+w, y+h), outline='#3b2140', width=3); t = [(a, 1) for a in rot.split('|')]+[(a, 0) for a in dica.split('|') if a]; z = 0; al = []
        for a, b in t:
            q = 27 if b else 18
            while q > 9 and d.textlength(a, font=fonte(q)) > w-14: q -= 1
            al.append((a, q)); z += q+7
        yy = y+max(8, (h-z)/2)
        for a, q in al: d.text((x+w/2, yy), a, font=fonte(q), fill='#3b2140', anchor='mt', stroke_width=4, stroke_fill=CLAROS[i % 8]); yy += q+7
    d.rectangle((0, PAL, TAM, TAM), fill='#efeaf5'); d.text((TAM/2, PAL+56), 'paleta dos enfeites: não pinte aqui, as cores saem da receita', font=fonte(20), fill='#3b2140', anchor='mm'); os.makedirs(os.path.dirname(arq), exist_ok=True); im.save(arq, optimize=True)
def folha_de_fotos(L, arq, ang=(20,), col=6, l=230, h=330, escala=1.):
    fs = []
    for o in L: im = Image.fromarray(o.foto(ang, l, h)); d = ImageDraw.Draw(im); d.text((im.width/2, h-4), o.nome, font=fonte(17), fill='#3b2140', anchor='mb', stroke_width=3, stroke_fill='#e8ecf2'); fs.append(im)
    w = fs[0].width; n = -(-len(fs)//col); o = Image.new('RGB', (w*min(col, len(fs)), h*n), '#e8ecf2'); [o.paste(f, (i % col*w, i//col*h)) for i, f in enumerate(fs)]; os.makedirs(os.path.dirname(arq) or '.', exist_ok=True); o.save(arq, quality=92); return arq
