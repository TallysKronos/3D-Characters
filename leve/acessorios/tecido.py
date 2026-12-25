"""Pano para as pecas: a forma e uma funcao lisa f(s, t); a malha pega poucos pontos dela e a textura guarda as dobras, a sombra e as costuras."""
from oficina import *
def suave(P, t):                # curva macia (Catmull-Rom) pelos pontos P, com t de 0 a 1
    P = np.array(P, float); n = len(P)-1; x = np.clip(np.asarray(t, float), 0, 1)*n; i = np.minimum(x.astype(int), n-1); u = (x-i)[..., None]; g = lambda k: P[np.clip(k, 0, n)]; a, b, c, d = np.where((i == 0)[..., None], 2*P[0]-P[1], g(i-1)), g(i), g(i+1), np.where((i == n-1)[..., None], 2*P[n]-P[n-1], g(i+2)); return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
sn = lambda g: np.sin(np.radians(g)); cs = lambda g: np.cos(np.radians(g)); pilha = lambda *q: np.stack(np.broadcast_arrays(*[np.asarray(x, float) for x in q]), -1)
norm = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
LUZ = un([-.40, -.62, .68]); LUZ_COSTAS = un([-.55, .55, .62])      # pecas que so se veem de tras recebem luz de tras
class Pano(Peca):
    def __init__(s, *a): super().__init__(*a); s.folha = np.zeros((1024, 1024, 3), float); s.cur = [0, 102, 0]; s.casco = 0; s._fr = None; s.luz = LUZ
    def rgb(s, n): return np.array([int(s.cor[n][i:i+2], 16) for i in (0, 2, 4)], float)
    def desenho(s):             # o rosto desenhado de frente, com transparencia
        if s._fr is None:
            a, b, c, d = s.area; K = 1536; im = Image.new('RGBA', (K, K)); dr = ImageDraw.Draw(im); q = lambda p: ((p[0]-a)/(b-a)*K, (d-p[1])/(d-c)*K); s.cor.setdefault('luz', 'FFFFFF')
            for t in s.des: k = tuple(int(x) for x in s.rgb(t[2]))+(255,); dr.polygon([q(p) for p in t[1]], fill=k) if t[0] == 'p' else dr.line([q(p) for p in t[1]], fill=k, width=max(1, int(t[3]/(b-a)*K)), joint='curve')
            s._fr = np.asarray(im, float)
        return s._fr
    def pano(s, f, ns, nt, cor, tam, frente=False, verso=None, fecha=True, vira=False, vinco=2.6, esp=.03, ts=None):
        w, h = tam
        if s.cur[0]+w > 1024: s.cur = [0, s.cur[1]+s.cur[2]+2, 0]
        u0, v0 = s.cur[:2]; assert v0+h <= 1024, (s.nome, 'folha cheia'); s.cur[0] += w+2; s.cur[2] = max(s.cur[2], h)
        S, T = np.meshgrid(np.clip((np.arange(2*w)/2+.25-1.5)/(w-3), 0, 1), np.clip(1-(np.arange(2*h)/2+.25-1.5)/(h-3), 0, 1)); e = 1.5e-3; Sg, Tg = np.meshgrid(np.linspace(0, 1, max(12, w*2//3)), np.linspace(0, 1, max(12, h*2//3))); X = f(Sg, Tg)       # a forma sai numa malha menor; so a pintura usa todos os pixels
        def amplia(A):
            for eixo, x in ((0, T[:, 0]), (1, S[0])): n = A.shape[eixo]-1; i = np.minimum((x*n).astype(int), n-1); u = (x*n-i).reshape([-1 if q == eixo else 1 for q in range(A.ndim)]); A = np.take(A, i, eixo)*(1-u)+np.take(A, i+1, eixo)*u
            return A
        def nor(S, T): du = f(S+e, T)-f(S-e, T); dv = f(S, np.minimum(T+e, 1))-f(S, np.maximum(T-e, 0)); return norm(np.cross(du, dv))*(-1 if vira else 1), du, dv
        N, du, dv = nor(Sg, Tg); g = 6e-3; k = ((nor(Sg+g, Tg)[0]-nor(Sg-g, Tg)[0])*norm(du)).sum(-1)/np.maximum(np.linalg.norm(du, axis=-1)*g/e, .02)+((nor(Sg, np.minimum(Tg+g, .995))[0]-nor(Sg, np.maximum(Tg-g, .005))[0])*norm(dv)).sum(-1)/np.maximum(np.linalg.norm(dv, axis=-1)*g/e, .02)
        X, N, k = amplia(X), norm(amplia(N)), amplia(k)
        C = np.array(cor(S, T, X), float) if callable(cor) else np.broadcast_to(s.rgb(cor), X.shape).copy()
        if frente:
            a, b, c, d = s.area; D = s.desenho(); K = len(D); px = np.clip(((X[..., 0]-a)/(b-a)*K).astype(int), 0, K-1); pz = np.clip(((d-X[..., 2])/(d-c)*K).astype(int), 0, K-1); q = D[pz, px]; m = ((q[..., 3] > 128) & (X[..., 1] < -.25))[..., None]; C = np.where(m, q[..., :3], C)
        l = N@s.luz; tom = np.where(l > .12, 1., np.where(l > -.42, .85, .73)); tom = np.where((k < -vinco) & (T < .97), np.minimum(tom, .74), tom); tom = np.where((k > vinco*1.3) & (l > .55), 1.07, tom)
        C = np.clip(C*tom[..., None], 0, 255); C = C.reshape(h, 2, w, 2, 3).mean((1, 3)); s.folha[v0:v0+h, u0:u0+w] = C
        A, B = np.meshgrid(np.linspace(0, 1, ns+1), np.linspace(0, 1, nt+1) if ts is None else np.array(ts, float)); P = f(A, B); n = nor(A, np.clip(B, .004, .996))[0]; m = A.shape[0]-1
        if fecha: P[:, -1] = P[:, 0]; n[:, -1] = n[:, 0]
        U = np.stack([(u0+1.5+A*(w-3))/1024, (v0+1.5+(1-B)*(h-3))/1024], -1)
        for j in range(m):
            for i in range(ns):
                for tri in (((j, i), (j, i+1), (j+1, i+1)), ((j, i), (j+1, i+1), (j+1, i))):
                    p = [P[q] for q in tri]; c = np.cross(p[1]-p[0], p[2]-p[0])
                    if np.linalg.norm(c) < 1e-5: continue
                    o = tri if c@sum(n[q] for q in tri) > 0 else tri[::-1]; s.F.append(([P[q] for q in o], 'traco', ('uv', [tuple(U[q]) for q in o]), [n[q] for q in o]))
                    if verso: s.F.append(([P[q]-n[q]*esp for q in o[::-1]], verso, None, ('n', [-n[q] for q in o[::-1]], 1)))
        return P
    # formas
    def copa(s, perfil, onda=lambda a, t: 0, cy=.06, frente=.10, tras=.12):     # perfil: (raio, z, desvio x, desvio y) de baixo para cima; a borda sobe na testa e desce na nuca
        Q = [tuple(q)+(0,)*(4-len(q)) for q in perfil]
        def f(S, T): a = 360*S-180; q = suave(Q, T); r = q[..., 0]*(1+onda(a, T)); return pilha(q[..., 2]+r*sn(a), cy+q[..., 3]-r*1.03*cs(a), q[..., 1]+(1-T)**3*np.where(cs(a) > 0, frente, tras)*cs(a))
        return f
    def aba(s, r0, r1, z0, z1, onda=lambda a: 0, cy=.06, frente=.10, tras=.12, raio=lambda a: 1.):      # t: 0 na copa, 1 na ponta
        def f(S, T): a = 360*S-180; r = r0+(r1*raio(a)-r0)*T; z = z0+(z1-z0)*(.35*T+.65*T*T)+onda(a)*T**1.5+np.where(cs(a) > 0, frente, tras)*cs(a); return pilha(r*sn(a), cy-r*1.03*cs(a), z)
        return f
    def rolo(s, cam, raio, fechado=False, gordo=lambda S, T: 1., achata=1.):    # tubo macio: s em volta, t ao longo
        C = [np.array(q, float) for q in cam]; K = 160; tt = np.linspace(0, 1, K+1)
        if fechado: m = len(C); D = suave(C[-3:]+C+C[:4], (3+tt*m)/(m+6))
        else: D = suave(C, tt)
        t = norm(np.gradient(D, axis=0)); t = np.r_[[norm(D[1]-D[-2])], t[1:-1], [norm(D[1]-D[-2])]] if fechado else t; h = un(np.cross(t[0], [0, 1, 0] if abs(t[0][1]) < .8 else [1, 0, 0])); H = []
        for q in t: h = un(h-q*(h@q)); H.append(h)
        H = np.array(H); Z = np.cross(t, H); R = suave([[x] for x in raio], tt)[:, 0] if hasattr(raio, '__len__') else np.full(K+1, float(raio)); I = lambda A, T: np.stack([np.interp(T, tt, A[:, i]) for i in range(3)], -1)
        if fechado: an = math.atan2(H[0]@Z[-1], H[0]@H[-1]); w = -tt*an*0
        def f(S, T): a = 360*S; r = (np.interp(T, tt, np.maximum(R, 0))*gordo(S, T))[..., None]; return I(D, T)+r*(I(H, T)*cs(a)[..., None]+I(Z, T)*sn(a)[..., None]*achata)
        return f
    def petala(s, cam, larg, lado, concha=.25, onda=0.):      # folha, orelha ou pena de pano: s atravessa, t vai da base a ponta
        L = np.array(lado, float); L = L if L.ndim == 2 else np.array([L]*len(cam))
        def f(S, T):
            x = 2*S-1; c = suave(cam, T); w = np.maximum(suave([[q] for q in larg], T)[..., 0], 0); l = norm(suave(L, T)); d = norm(suave(cam, np.minimum(T+.02, 1))-suave(cam, np.maximum(T-.02, 0))); n = np.cross(l, d); return c+l*(w*x)[..., None]+n*(concha*w*(x*x-.35)+onda*w*np.sin(T*11+x*1.7)*np.abs(x))[..., None]
        return f
def costura(a, t, t0, n=60, e=.012): return (np.abs(t-t0) < e) & ((a/360*n) % 1 < .62)
