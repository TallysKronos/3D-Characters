"""Gerador dos NPCs de Kronasta e Aurelia. Cada personagem e um script em npcs/ que mede a propria prancha (refs/<nome>.png: frente, perfil virado para a esquerda e costas).

    n = Npc('aquarintore', 1.69, frente=244, lado=555, costas=890, topo=25, chao=996)
Medidas em pixels da prancha: x = para a direita da imagem de frente (esquerda da personagem), a partir do centro; y = linha da prancha (cresce para baixo); z = para a frente, a partir do eixo do perfil.
O corpo e feito de aneis; a pintura vem do proprio desenho, projetada de frente, de costas ou de perfil. Rosto, maos, mechas e acessorios sao desenhados aqui. O modelo sai em T, com o mesmo esqueleto dos tamers.
"""
import json, math, os, struct, sys, zlib, io
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI+'/../mascotes')
V = lambda *a: np.array(a, float); un = lambda v: v/max(1e-9, np.linalg.norm(v)); sm = lambda t: (lambda u: u*u*(3-2*u))(np.clip(t, 0, 1)); pot = lambda v, e: math.copysign(abs(v)**e, v)
AT = 2048; FACE = (0, 1604, 444); PALETA = (460, 1604)          # atlas: vistas em cima, rosto e paleta embaixo
hexa = lambda h: np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float)

def curva(P, n=10, fecha=True):          # Catmull-Rom pelos pontos; ponto (x, y, 1) = quina
    q = [(p[0], p[1]) for p in P]; qu = [len(p) > 2 for p in P]; m = len(q); o = []
    for i in range(m if fecha else m-1):
        a, b = V(*q[i]), V(*q[(i+1) % m]); z = q[(i-1) % m] if fecha or i else q[0]; w = q[(i+2) % m] if fecha or i+2 < m else q[-1]
        ta = (b-a) if qu[i] else (b-V(*z))/2; tb = (b-a) if qu[(i+1) % m] else (V(*w)-a)/2
        for k in range(n): t = k/n; o.append(tuple((2*t**3-3*t*t+1)*a+(t**3-2*t*t+t)*ta+(3*t*t-2*t**3)*b+(t**3-t*t)*tb))
    return o if fecha else o+[q[-1]]
def dentro(poli, X, Y):                  # pontos dentro do poligono
    m = np.zeros(np.broadcast(X, Y).shape, bool)
    for (x1, y1), (x2, y2) in zip(poli, poli[1:]+poli[:1]):
        if y1 != y2: m ^= ((y1 > Y) != (y2 > Y)) & (X < (x2-x1)*(Y-y1)/(y2-y1)+x1)
    return m
def dist_poli(poli, X, Y):               # distancia com sinal (positiva dentro)
    d = np.full(X.shape, 1e9)
    for (x1, y1), (x2, y2) in zip(poli, poli[1:]+poli[:1]): L = (x2-x1)**2+(y2-y1)**2+1e-9; u = np.clip(((X-x1)*(x2-x1)+(Y-y1)*(y2-y1))/L, 0, 1); d = np.minimum(d, np.hypot(X-x1-u*(x2-x1), Y-y1-u*(y2-y1)))
    return np.where(dentro(poli, X, Y), d, -d)

class Npc:
    def __init__(s, nome, alt, frente, lado, costas, topo, chao, cortes=(452, 692, 1100)):
        s.nome, s.alt, s.cf, s.cs, s.cb, s.topo, s.chao = nome, alt, frente, lado, costas, topo, chao; s.k = alt/(chao-topo)
        im = np.array(Image.open(f'{AQUI}/refs/{nome}.png').convert('RGB')).astype(float); s.im = im; d = np.abs(im-253).max(2); sat = im.max(2)-im.min(2); yy = np.arange(im.shape[0])[:, None]
        s.mask = (d > 26) & ~((sat < 16) & (im.min(2) > 150) & (yy > chao-45)) & (yy <= chao+1); s.cor_ = {}; s.V, s.I, s.W, s.F, s.N0 = [], [], [], [], {}; s.obj = 'Corpo'; s.ossos = {}; s.cad = []; s.gr = 0; s.bra = set(); s.lz = {}; s.so_cabelo = None; s.fio, s.fios = {}, []; s.remendos = []; s.braco_p = s.lat = None; s.exp = {}
        a, b, c = cortes; s.jan = dict(f=(0, a), s=(a, b), b=(b, c)); s.tons = []
    # ---------- pontos e faces
    def p(s, x, y, z, w=None, i=None): s.V.append((float(x), float(y), float(z))); s.I.append(tuple(map(float, i)) if i is not None else s.V[-1]); s.W.append(w); return len(s.V)-1
    def f(s, idx, modo, dir_=None):       # modo: 'auto', 'f', 'b', 's', 'lado' (auto com perfil), ('cor', nome), 'rosto'
        idx = [a for k, a in enumerate(idx) if np.linalg.norm(V(*s.V[a])-V(*s.V[idx[k-1]])) > 1e-6]
        if len(idx) < 3: return
        if dir_ is not None:
            P = [V(*s.V[a]) for a in idx]; n = sum(np.cross(P[k]-P[0], P[k+1]-P[0]) for k in range(1, len(P)-1))*[1, 1, 1]; n = -n       # y cresce para baixo: a mao troca
            if n@(np.mean(P, 0)-dir_[1] if dir_[0] == 'c' else dir_[1]) < 0: idx = idx[::-1]
        s.gr += 1; [s.F.append(((idx[0], idx[k], idx[k+1]), modo, s.obj, s.gr)) for k in range(1, len(idx)-1)]
    def malha(s, A, modo, volta=True, centro=None, fora=None):
        for i, (a, b) in enumerate(zip(A, A[1:])):
            n = max(len(a), len(b)); ref = ('c', centro) if centro is not None else fora or ('c', np.mean([s.V[q] for q in a+b], 0))
            for k in range(n if volta else n-1):
                l = (k+1) % n; q = [a[0], b[k], b[l]] if len(a) == 1 else [a[k], b[0], a[l]] if len(b) == 1 else [a[k], b[k], b[l], a[l]]; m = modo(i, k) if callable(modo) else modo
                if m is not None: s.f(q, m, ref)
    def tampa(s, a, modo, dir_): s.f(list(a), modo, ('d', V(*dir_)))
    def anel(s, y, x0, x1, z0, z1, n=12, e=2.3, w=None, ins=.95, ang=None, dy=0, tor=0.):    # anel horizontal; z0 = costas, z1 = frente; dy: a frente desce dy; tor: a frente vai para o lado (pe aberto)
        xc, zc, a, b = (x0+x1)/2, (z0+z1)/2, (x1-x0)/2, (z1-z0)/2; o = []
        T_ = ang or [2*math.pi*k/n for k in range(n)]; mx = max(abs(pot(math.sin(t), 2/e)) for t in T_)
        for t in T_:
            S, C = pot(math.sin(t), 2/e)/mx, pot(math.cos(t), 2/e); z = zc+b*C; q = (xc+a*S+tor*z, y+dy*C, z); o.append(s.p(*q, w(V(*q)) if callable(w) else w, (xc+a*S*ins+tor*z, y+dy*C, zc+b*C*ins)))
        return o
    def tubo(s, L, modo, w=None, n=12, e=2.3, g=1, **k):      # aneis (y, x0, x1, z0, z1[, dict]); g = -1 espelha; guarda a forma para encostar pecas nela
        A = []
        for q in L:
            y, x0, x1, z0, z1 = q[:5]; o = {**k, **(q[5] if len(q) > 5 else {})}; o['tor'] = o.get('tor', 0)*g; x0, x1 = (x0, x1) if g > 0 else (-x1, -x0); A.append(s.anel(y, x0, x1, z0, z1, o.pop('n', n), o.pop('e', e), w, **o))
        s.malha(A, modo); s.ult = [q[:5] for q in L]; return A
    def zt(s, x, y, L=None, e=2.3, tras=False):                # z da superficie do ultimo tubo (ou de L) no ponto (x, y)
        L = np.array([q[:5] for q in (L or s.ult)], float); a, b, c, d = [np.interp(y, L[:, 0], L[:, k]) for k in (1, 2, 3, 4)]; h = (d-c)/2*max(0, 1-min(1, abs((x-(a+b)/2)/((b-a)/2)))**e)**(1/e); return (c+d)/2+(-h if tras else h)
    # ---------- medidas da prancha
    def mf(s, y, x0=-400, x1=400, vista='f'):     # extensao da mancha de frente na linha y, entre x0 e x1
        l = s.mask[int(round(y))]; c = s.cf if vista == 'f' else s.cb; g = 1 if vista == 'f' else -1; xs = [x for x in range(int(x0), int(x1)+1) if 0 <= int(c+g*x) < s.jan['b'][1] and l[int(c+g*x)]]; return (min(xs), max(xs)) if xs else (0, 0)
    def ms(s, y, z0=-200, z1=200): l = s.mask[int(round(y))]; zs = [z for z in range(int(z0), int(z1)+1) if s.jan['s'][0] <= int(s.cs-z) < s.jan['s'][1] and l[int(s.cs-z)]]; return (min(zs), max(zs)) if zs else (0, 0)
    def corrida(s, l, c):                          # trecho continuo da mancha que contem a coluna c
        c = int(round(c)); a = b = c
        if not l[c]: return None
        while a > 0 and l[a-1]: a -= 1
        while b < len(l)-1 and l[b+1]: b += 1
        return a, b
    def tronco_auto(s, ys, lim=200, folga=0, z=None):          # aneis do tronco lidos da prancha; lim: meia largura maxima (numero ou [(y, x)]), para nao pegar os bracos
        L = []
        for y in ys:
            r = s.corrida(s.mask[int(y)], s.cf); m = lim if not isinstance(lim, list) else np.interp(y, [q[0] for q in lim], [q[1] for q in lim]); x = (min(m, s.cf-r[0])+min(m, r[1]-s.cf))/2+folga; q = s.corrida(s.mask[int(y)], s.cs); z0, z1 = s.cs-min(q[1], s.jan['s'][1]), s.cs-max(q[0], s.jan['s'][0]); z0, z1 = z(y, z0, z1) if z else (z0, z1); L.append((y, -x, x, z0-folga, z1+folga))
        return L
    def perna_auto(s, ys, meio, z=None, folga=0):               # aneis da perna do lado x > 0 (media dos dois lados); meio: [(y, x)] por onde passa a perna
        L = []
        for y in ys:
            c = np.interp(y, [q[0] for q in meio], [q[1] for q in meio]); a, b = [], []
            for g in (1, -1):
                r = s.corrida(s.mask[int(y)], s.cf+g*c)
                if r: r = [g*(r[0]-s.cf), g*(r[1]-s.cf)]; a.append(max(0, min(r))); b.append(max(r))
            q = s.corrida(s.mask[int(y)], s.cs) or s.corrida(s.mask[int(y)], s.cs+12) or s.corrida(s.mask[int(y)], s.cs-12); z0, z1 = s.cs-min(q[1], s.jan['s'][1]), s.cs-max(q[0], s.jan['s'][0]); z0, z1 = z(y, z0, z1) if z else (z0, z1); L.append((y, (np.mean(a) if min(a) > 0 else -1)-folga, np.mean(b)+folga, z0-folga, z1+folga))
        return L
    def lat_auto(s, T, dentro_=11):                    # cor da lateral do tronco: a que a frente e as costas tem perto da borda, linha a linha
        Q = np.array([q[:3] for q in T], float); y0, y1 = int(T[0][0]), int(T[-1][0]); L = []
        for y in range(y0, y1+1, 2):
            h = np.interp(y, Q[:, 0], Q[:, 2])-dentro_; C = [s.im[max(0, y-1):y+2, int(c+g*h)-3:int(c+g*h)+4].reshape(-1, 3) for c in (s.cf, s.cb) for g in (1, -1)]; C = [np.median(q, 0) for q in C]; C = [q for q in C if q.min() < 246] or C; L.append((y, np.median(C, 0)))
        s.lat = [(y, ''.join('%02X' % int(v) for v in np.mean([q[1] for q in L[max(0, i-2):i+3]], 0))) for i, (y, _) in enumerate(L)]
    # ---------- esqueleto (posicoes na prancha) e pesos
    def esqueleto(s, quadril, espinha, peito, pescoco, cabeca, ombro, cotovelo, pulso, coxa, joelho, tornozelo, dedo, clav=None):
        """cada um: (x, y, z). Do lado x > 0; o outro e espelhado."""
        J = s.J = {}; pai = s.pai = {}
        def b(n, p, q): J[n] = V(*p); pai[n] = q
        b('hips', quadril, None); b('spine', espinha, 'hips'); b('chest', peito, 'spine'); b('neck', pescoco, 'chest'); b('head', cabeca, 'neck'); s.S, s.E, s.P = V(*ombro), V(*cotovelo), V(*pulso)
        for l, g in (('left', 1), ('right', -1)):
            e = V(g, 1, 1); b(l+'Shoulder', V(*(clav or (ombro[0]*.32, ombro[1]+4, ombro[2])))*e, 'chest'); b(l+'UpperArm', s.S*e, l+'Shoulder'); b(l+'LowerArm', s.E*e, l+'UpperArm'); b(l+'Hand', s.P*e, l+'LowerArm')
            b(l+'UpperLeg', V(*coxa)*e, 'hips'); b(l+'LowerLeg', V(*joelho)*e, l+'UpperLeg'); b(l+'Foot', V(*tornozelo)*e, l+'LowerLeg'); b(l+'Toes', V(*dedo)*e, l+'Foot')
    def w_tronco(s, q):
        y = q[1]; J = s.J; L = [('hips', J['hips'][1]), ('spine', (J['spine'][1]+J['chest'][1])/2), ('chest', (J['chest'][1]*.6+J['neck'][1]*.4)), ('neck', J['neck'][1]-(J['neck'][1]-J['head'][1])*.5), ('head', J['head'][1]-12)]
        if y >= L[0][1]: return {'hips': 1}
        for (a, ya), (b, yb) in zip(L, L[1:]):
            if y >= yb: t = float(sm((ya-y)/(ya-yb))); return {a: 1-t, b: t}
        return {'head': 1}
    def w_perna(s, g, q):
        l = 'left' if g > 0 else 'right'; J = s.J; y = q[1]; k, t = J[l+'LowerLeg'][1], J[l+'Foot'][1]; h = 22
        if y < k+h: u = float(sm((y-k+h)/(2*h))); return {l+'UpperLeg': 1-u, l+'LowerLeg': u}
        u = float(sm((y-t+14)/24)); d = float(sm((q[2]-J[l+'Toes'][2]+8)/16))*u; return {l+'LowerLeg': 1-u, l+'Foot': u-d, l+'Toes': d}
    def w_saia(s, q, forte=.75):           # saia e aba: entre o quadril e as duas coxas
        y0 = s.J['leftUpperLeg'][1]; u = float(sm((q[1]-y0+25)/110))*forte; e = float(sm((q[0]/max(20, abs(s.J['leftUpperLeg'][0]))+1)/2)); return {'hips': 1-u, 'leftUpperLeg': u*e, 'rightUpperLeg': u*(1-e)}
    # ---------- membros
    def raio(s, c, d, g, maxr, vista='f'):                      # meia largura do braco: anda para os dois lados ate sair da mancha
        o = []
        for sg in (1, -1):
            r = 0
            while r < maxr:
                x, y = c[0]+d[0]*sg*r, c[1]+d[1]*sg*r; px = int(round((s.cf+x*g) if vista == 'f' else (s.cb-x*g)))
                if not s.mask[int(round(y)), px]: break
                r += .5
            o.append(r)
        return o
    def raio2(s, c, d):                        # dos dois bracos, o que mediu melhor: nem encostou no corpo, nem caiu fora da manga
        q = [s.raio(c, d, g, 45) for g in (1, -1)]; k = [min(1, min(r)/4)-(max(r) >= 45)*2 for r in q]; return q[0] if k[0] > k[1] else q[1] if k[1] > k[0] else [(a+b)/2 for a, b in zip(*q)]
    def braco(s, est, n=8, modo='auto', fund=.95, e=2.1):
        """est: [(t, raio ou None, [fundura])]: t = 0 no ombro, 1 no cotovelo, 2 no pulso. None = medido na prancha."""
        for g in (1, -1):
            l = 'left' if g > 0 else 'right'; A = []; r0 = est[0][1]; md = (lambda i, k: modo(max(0, i-1), k)) if callable(modo) else modo      # o ombro fecha dentro do corpo: com o braco abaixado nao abre buraco
            for q in [(est[0][0]-.11, r0*.55)]+est:
                t, r = q[0], q[1]; a, b = (s.S, s.E) if t <= 1 else (s.E, s.P); u = t if t <= 1 else t-1; c = a+(b-a)*u; d0 = un(s.E-s.S)[:2]; d1 = un(s.P-s.E)[:2]; d = un(d0*(1-sm((t-.7)/.6))+d1*sm((t-.7)/.6)); pe = V(-d[1], d[0])*(1 if d[0] > 0 else -1)
                if pe[0] < 0: pe = -pe
                r1, r2 = (r if isinstance(r, tuple) else (r, r)) if r is not None else s.raio2(c, pe); m = c[:2]+pe*(r1-r2)/2; r_ = (r1+r2)/2; f = q[2] if len(q) > 2 else r_*fund
                j = float(sm((t-.80)/.40)); w = {l+'UpperArm': 1-j, l+'LowerArm': j} if t < 1.85 else {l+'LowerArm': 1-float(sm((t-1.85)/.3))*.5, l+'Hand': float(sm((t-1.85)/.3))*.5}
                an = []
                for k in range(n):
                    h = 2*math.pi*k/n; S, C = pot(math.sin(h), 2/e), pot(math.cos(h), 2/e); x, y = m+pe*S*r_; xi, yi = m+pe*S*r_*.90; an.append(s.p(x*g, y, c[2]+C*f, w, (xi*g, yi, 0)))
                A.append(an)
            g0 = s.gr; s.malha(A, md); s.tampa(A[0][::-1], md(0, 0) if callable(md) else md, (-d0[0]*g, -d0[1], 0)); s.bra |= set(range(g0+1, s.gr+1)); s.tampa(A[-1], ('cor', s.escuro), (d[0]*g, d[1], 0)) if s.escuro else None
    escuro = None
    def mao(s, L, cor, cor_dedo=None, larg=1., corte=.0, punho=None):          # L: tamanho da mao (px); feita ja em T, a partir do pulso; depois volta para a pose A so nas contas
        cd = cor_dedo or cor; obj = s.obj
        for g in (1, -1):
            l = 'left' if g > 0 else 'right'; o = s.pulso_T(g); h = V(0, 0, 0); s.maoT = getattr(s, 'maoT', set()); ini = len(s.V)
            def q(a, b, c, w): return s.p(o[0]+g*a*L, o[1]-b*L, o[2]+c*L, w)
            def cam(a, zc, yc, rz, ry, w, n=6): return [q(a, yc+ry*pot(math.cos(t), .8), zc+rz*pot(math.sin(t), .8), w) for t in [2*math.pi*(k+.5)/n for k in range(n)]]
            H = {l+'Hand': 1.}; W2 = {l+'Hand': .5, l+'LowerArm': .5}; pr = punho or .13
            A = [cam(-.10, 0, 0, pr*larg, pr*.82, W2), cam(.06, 0, 0, .135*larg, .105, H), cam(.26, .012, .0, .20*larg, .10, H), cam(.47, 0, .0, .205*larg, .078, H), cam(.53, 0, -.0, .17*larg, .05, H)]; s.malha(A, ('cor', cor)); s.tampa(A[-1], ('cor', cor), (g, 0, 0))
            for nome, zc, a0, comp, r, ab in (('Index', .150, .44, .47, .060, .06), ('Middle', .050, .46, .52, .061, .01), ('Ring', -.052, .45, .48, .058, -.04), ('Little', -.148, .42, .38, .052, -.10)):
                j = [a0+comp*u for u in (.06, .44, .74, 1.)]; zz = lambda a: (zc+ab*(a-a0))*larg; bo = [l+nome+k for k in ('Proximal', 'Intermediate', 'Distal')]
                for k in range(3): s.J[bo[k]] = V(o[0]+g*j[k]*L, o[1], o[2]+zz(j[k])*L); s.pai[bo[k]] = l+'Hand' if k == 0 else bo[k-1]; s.maoT.add(bo[k])
                R = []
                for a, k_, w in ((j[0]-.05, 1., {bo[0]: .5, l+'Hand': .5}), (j[1], 1., {bo[0]: .5, bo[1]: .5}), (j[2], .92, {bo[1]: .5, bo[2]: .5}), (j[3]-.03, .72, {bo[2]: 1.})): R.append([q(a, r*k_*math.cos(t), zz(a)+r*k_*math.sin(t)*larg, w) for t in [math.pi*(b_+.5)/2 for b_ in range(4)]])
                R.append([q(j[3]+.02, -.01, zz(j[3]), {bo[2]: 1.})]); s.malha(R, lambda i, k: ('cor', cd if i >= corte*4 else cor))
            pt = [V(.13, -.015, .10*larg), V(.27, -.04, .245*larg), V(.40, -.055, .315*larg), V(.52, -.06, .345*larg)]; bo = [l+'Thumb'+k for k in ('Proximal', 'Intermediate', 'Distal')]
            for k in range(3): s.J[bo[k]] = V(o[0]+g*pt[k][0]*L, o[1]-pt[k][1]*L, o[2]+pt[k][2]*L); s.pai[bo[k]] = l+'Hand' if k == 0 else bo[k-1]; s.maoT.add(bo[k])
            R = []
            for k, (r, w) in enumerate(((.085, {l+'Hand': .7, bo[0]: .3}), (.075, {bo[0]: .5, bo[1]: .5}), (.066, {bo[1]: .5, bo[2]: .5}), (.05, {bo[2]: 1.}))):
                d = un(pt[min(3, k+1)]-pt[max(0, k-1)]); e1 = un(np.cross(d, V(0, 1, 0))); e2 = np.cross(d, e1); R.append([q(*(pt[k]+(e1*math.cos(t)+e2*math.sin(t))*r), w) for t in [math.pi*(b_+.5)/2 for b_ in range(4)]])
            R.append([q(*(pt[3]+un(pt[3]-pt[2])*.05), {bo[2]: 1.})]); s.malha(R, lambda i, k: ('cor', cd if i >= corte*4 else cor)); s.emT = getattr(s, 'emT', set()) | set(range(ini, len(s.V)))
    def pulso_T(s, g): o = s.S+V(np.linalg.norm(s.E-s.S)+np.linalg.norm(s.P-s.E), 0, 0); return V(o[0]*g, s.S[1], s.S[2])
    # ---------- pecas simples
    def fuso(s, pts, raios, cor, n=6, w=None, achata=1., frente=(0, 0, 1), modo=None, ossos=None, gira=0.):     # tubo por pontos; raio 0 fecha em ponta
        P = [V(*q) for q in pts]; A = []; ref = None if callable(frente) else V(*frente)
        for i, (q, r) in enumerate(zip(P, raios)):
            if callable(frente): ref = un(frente(q))
            d = un(P[min(i+1, len(P)-1)]-P[max(i-1, 0)]); fr = ref-d*(ref@d); fr = un(fr) if np.linalg.norm(fr) > .05 else un(np.cross(d, V(1, 0, 0))); la = np.cross(d, fr); w_ = ossos(i/(len(P)-1)) if ossos else w(q) if callable(w) else w
            if not r: A.append([s.p(*q, w_)]); continue
            ra, rf = r if isinstance(r, tuple) else (r, r*achata); A.append([s.p(*(q+la*math.sin(t)*ra+fr*math.cos(t)*rf), w_) for t in [2*math.pi*(k+gira)/n for k in range(n)]])
        if modo is None and cor.startswith(('cabelo', 'bigode')): modo = s.tom(cor)
        if modo and modo[0] == 'fio':
            for i, a in enumerate(A):
                for k, q in enumerate(a): s.fio[q] = (.5+.5*math.sin(2*math.pi*(k+gira)/n) if len(a) > 1 else .5, i/(len(A)-1))
        m = modo or ('cor', cor); s.malha(A, m)
        for a, d in ((A[0], P[0]-P[1]), (A[-1], P[-1]-P[-2])):
            if len(a) > 1: s.tampa(a, m if not callable(m) else ('cor', cor), d)
        return A
    def tom(s, cor, cacho=False):            # ladrilho pintado de mecha ou de cacho; tres tons que se revezam, para separar as vizinhas
        s.nt = getattr(s, 'nt', 0)+1; k = ('fio', cor, 'g%d' % (s.nt*2 % 3) if cacho == 'gomo' else 'c' if cacho else s.nt*2 % 3); k in s.fios or s.fios.append(k); return k
    def mecha(s, pts, larg, cor, w=None, grosso=.45, frente=(0, 0, 1), ossos=None, raiz=.55, ponta=0.):     # mecha de cabelo: cunha com crista; larg = maior meia largura; pts passa pelo meio
        pts = [V(*q) for q in pts]
        if w is None and larg >= 13: pts[0] = pts[0]-un(V(*frente))*min(11, larg*.75)          # a raiz entra na massa: sem bico no perfil
        P = curva3(pts, max(6, 2*len(pts))); m = len(P)-1; pf = lambda u: larg*(raiz+(1-raiz)*sm(u/.35))*(1 if u < .4 else 1-(1-ponta)*((u-.4)/.6)**1.7)
        r = [(max(0, pf(i/m)), max(0, pf(i/m))*grosso) for i in range(m+1)]; r[-1] = 0 if not ponta else r[-1]; A = s.fuso(P, r, cor, 4, w or {'head': 1}, frente=frente, ossos=ossos, modo=s.tom(cor)); [s.lz.__setitem__(i, -.16+.30*sm(k/m/.45)-.12*sm((k/m-.55)/.45)-(.07 if j == 2 else 0)) for k, a in enumerate(A) for j, i in enumerate(a)]; return A
    def bola(s, c, r, cor, w, n=8, m=5, modo=None, escala=(1, 1, 1), fora=None):      # fora: para onde o cacho aponta (pinta o gomo com volume e espiral)
        c = V(*c); A = []
        for i in range(m+1):
            f_ = math.pi*i/m; R_, y = math.sin(f_)*r, -math.cos(f_)*r; A.append([s.p(*(c+V(0, y, 0)*escala), w)] if i in (0, m) else [s.p(*(c+V(R_*math.sin(t), y, R_*math.cos(t))*escala), w) for t in [2*math.pi*k/n for k in range(n)]])
        if fora is not None:
            f_ = un(V(*fora)); f_ = un(f_+V(0, 0, 1e-4)); e2 = V(0, 1, 0)-f_*f_[1]; e2 = un(e2) if np.linalg.norm(e2) > .1 else V(0, 0, 1); e1 = np.cross(f_, e2); modo = s.tom(cor, True)
            for q in (i for a in A for i in a): d = un((V(*s.V[q])-c)/V(*escala)); x, y, z = d@e1, d@e2, d@f_; k = 1 if z >= 0 else 1/max(1e-6, math.hypot(x, y)); s.fio[q] = (.5+.48*x*k, .5+.48*y*k)
        s.malha(A, modo or ('cor', cor), centro=c)
    def caixa(s, c, meia, cor, w, eixos=None, modo=None, chanfro=.0):         # caixa; eixos: (lado, baixo, frente)
        c = V(*c); E = [un(V(*q)) for q in (eixos or ((1, 0, 0), (0, 1, 0), (0, 0, 1)))]; a, b, d = meia; Q = lambda f_, k: [s.p(*(c+E[0]*x*a*k+E[1]*y*b*k+E[2]*f_*d), w) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; A = [Q(-1, 1), Q(1, 1-chanfro)]; m = modo or ('cor', cor); s.malha(A, m); s.tampa(A[1], m, E[2])
    def botao(s, c, r, cor, w, dir_=(0, 0, 1), alto=.5, n=6):
        c, d = V(*c), un(V(*dir_)); e1 = un(np.cross(d, V(0, 1, 0)) if abs(d[1]) < .9 else V(1, 0, 0)); e2 = np.cross(d, e1); s.malha([[s.p(*(c+(e1*math.cos(t)+e2*math.sin(t))*r), w) for t in [2*math.pi*k/n for k in range(n)]], [s.p(*(c+d*r*alto), w)]], ('cor', cor), centro=c-d*r)
    def aro(s, c, R, r, cor, w, normal=(1, 0, 0), n=10, m=4, de=0., ate=1.):
        c, d = V(*c), un(V(*normal)); e1 = un(np.cross(d, V(0, 1, 0)) if abs(d[1]) < .9 else V(1, 0, 0)); e2 = np.cross(d, e1); A = []; vol = ate-de > .999
        for k in range(n if vol else n+1): t = 2*math.pi*(de+(ate-de)*k/n); q = e1*math.cos(t)+e2*math.sin(t); A.append([s.p(*(c+q*(R+r*math.cos(h))+d*r*math.sin(h)), w(c+q*R) if callable(w) else w) for h in [2*math.pi*j/m for j in range(m)]])
        s.malha(A+[A[0]] if vol else A, ('cor', cor))
    def bolso(s, x, y, mx, my, alto, w, L=None, modo='auto', lados=(1, -1)):      # bolso ou placa sobre o tubo, pintado pela prancha
        for g in lados:
            z = lambda a, b: s.zt(g*a, b, L); q = [(x-mx, y-my), (x+mx, y-my), (x+mx, y+my), (x-mx, y+my)]; A = [[s.p(g*a, b, z(a, b)-2, w) for a, b in q], [s.p(g*(x+(a-x)*.9), y+(b-y)*.94, z(a, b)+alto, w) for a, b in q]]; s.malha(A, modo); s.tampa(A[1], modo, (0, 0, 1))
    def bolso_lado(s, z0, z1, y0, y1, alto, w, L, n=3, e=2.3, modo='s', lados=(1, -1), folga=.9):     # bolso na lateral de fora; w(g) devolve os pesos
        L = np.array([q[:5] for q in L], float)
        def xt(z, y): a, b, c, d = [np.interp(y, L[:, 0], L[:, k]) for k in (1, 2, 3, 4)]; return (a+b)/2+(b-a)/2*max(0, 1-min(.97, abs((z-(c+d)/2)/((d-c)/2)))**e)**(1/e)
        for g in lados:
            w_ = w(g) if callable(w) else w; m = modo if isinstance(modo, tuple) else 's' if g > 0 else 'd'; zm, ym = (z0+z1)/2, (y0+y1)/2; zs = np.linspace(z1, z0, n); pt = lambda z, y, h, k: s.p(g*(xt(z, y)+h), ym+(y-ym)*k, zm+(z-zm)*k, w_(V(g*xt(z, y), y, z)) if callable(w_) else w_)
            for y_ in (0,): B = [[pt(z, y, -3, 1) for z in zs] for y in (y0, y1)]; T = [[pt(z, y, alto, folga) for z in zs] for y in (y0, y1)]
            s.malha([T[0], T[1]], m, False, fora=('d', V(g, 0, 0))); s.malha([B[0], T[0]], m, False, fora=('d', V(g*.3, -1, 0))); s.malha([T[1], B[1]], m, False, fora=('d', V(g*.3, 1, 0)))
            for k, d in ((0, 1), (-1, -1)): s.f([B[0][k], T[0][k], T[1][k], B[1][k]], m, ('d', V(g*.3, 0, d)))
    def caixa_f(s, x0, x1, y0, y1, z0, z1, cor, w, modo='f', k=.94):       # caixa com a frente pintada pela prancha
        c, m = V((x0+x1)/2, (y0+y1)/2, 0), V((x1-x0)/2, (y1-y0)/2, 0); Q = lambda z, k: [s.p(c[0]+a*m[0]*k, c[1]+b*m[1]*k, z, w, (c[0]+a*m[0]*k, c[1]+b*m[1]*k, z)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; A = [Q(z0, k), Q(z1-4, 1), Q(z1, k)]; s.malha(A, ('cor', cor)); s.tampa(A[2], modo, (0, 0, 1)); s.tampa(A[0], ('cor', cor), (0, 0, -1))
    def cacho(s, az, el, r, cor, elip, giro=0., volta=3.7, gordo=.62, fora=.25, w=None):       # caracol pousado num elipsoide: elip = (centro, raios)
        a, e = math.radians(az), math.radians(el); d = V(math.sin(a)*math.cos(e), -math.sin(e), math.cos(a)*math.cos(e)); c = V(*elip[0])+d*V(*elip[1]); nn = un(d/V(*elip[1])); u = un(np.cross(nn, V(0, 1, 0)) if abs(nn[1]) < .95 else V(1, 0, 0)); v = np.cross(nn, u); P = []
        for i in range(5): t = i/4; h = giro+volta*t; q = r*(1-.35*t); P.append(c+(u*math.cos(h)+v*math.sin(h))*q+nn*r*fora*(1+math.sin(math.pi*t)))
        return s.mecha(P, r*gordo, cor, w, .7, frente=nn, raiz=.7)
    def gomo(s, pts, larg, cor='cabelo', w=None, frente=(0, 0, 1), n=5, aneis=None, fundo=.85, raiz=.6, cheio=.55, redondo=False):      # mecha rolica: cheia no meio e ponta em gancho (redondo: ponta cheia)
        P = curva3([V(*q) for q in pts], aneis or max(7, len(pts)+2)); m = len(P)-1
        pf = lambda u: (raiz+(1-raiz)*sm(u/.3))*(1 if u < cheio else max(0, 1-((u-cheio)/(1-cheio))**(3. if redondo else 1.5)))
        A = s.fuso(P, [(larg*pf(i/m), larg*pf(i/m)*fundo) if i < m else 0 for i in range(m+1)], cor, n, w or {'head': 1}, frente=frente, modo=s.tom(cor, 'gomo'))
        for k, a in enumerate(A):
            for j, i in enumerate(a): s.lz[i] = -.20+.32*sm(k/m/.4)-.10*sm((k/m-.6)/.4)
        return A
    def onda(s, az, el, comp, larg, elip, cor='cabelo', rumo=0., lado=1, amp=.5, solta=1., w=None, redondo=False, **k):      # gomo em S pousado no elipsoide: sai de (az, el), corre no rumo (0 = para baixo) e solta a ponta em gancho
        a, e, r_ = (math.radians(q) for q in (az, el, rumo)); C, R = V(*elip[0]), V(*elip[1]); d = V(math.sin(a)*math.cos(e), -math.sin(e), math.cos(a)*math.cos(e)); b = V(0, 1, 0)-d*d[1]; b = un(b) if np.linalg.norm(b) > .05 else un(V(math.sin(a), 0, math.cos(a))); l = np.cross(b, d); t = b*math.cos(r_)+l*math.sin(r_); la = np.cross(d, t); Rm = float(R.mean()); P = []
        for u, av, lt, h in ((0, 0, 0, -.35), (.2, .22, .5, .30), (.42, .46, .25, .55), (.62, .68, -.45, .50), (.8, .88, -.35, .70), (.92, .97, .30, .80+.75*solta), (1, .86, .95, .90+1.35*solta)):
            g = av*comp/Rm; q = d*math.cos(g)+t*math.sin(g)+la*(lt*amp*2*larg*lado/Rm); q = un(q); nn = un(q/R); P.append(C+q*R+nn*larg*h)
        return s.gomo(P, larg, cor, w, lambda q: (q-C)/R**2, redondo=redondo, **{'aneis': 9, **k})
    def lobo(s, ang, c, raios, larg, plano='f', prof=0., cor='cabelo', gancho=True, k=1., **o):      # cacho da borda: sai do miolo e vira a ponta para fora da silhueta; ang: 0 = topo, 90 = lado (plano 'f') ou nuca (plano 's')
        g = 1 if ang >= 0 else -1; P = []
        for r, da in (((.40, -16), (.78, -10), (.98, 4), (1.03, 17), (1.13, 22), (1.24, 14)) if gancho else ((.40, -14), (.80, -10), (1., 2), (1.02, 16), (.88, 26))):
            t = math.radians(ang+g*da); a, b = math.sin(t)*raios[0]*r*k, -math.cos(t)*raios[1]*r*k; P.append((c[0]+a, c[1]+b, c[2]+prof) if plano == 'f' else (c[0]+prof, c[1]+b, c[2]-a))
        t = math.radians(ang); fr = (math.sin(t)*.5, -math.cos(t)*.5, .85) if plano == 'f' else ((1 if prof >= 0 else -1), -math.cos(t)*.5, -math.sin(t)*.5); return s.gomo(P, larg, cor, o.pop('w', None), fr, redondo=not gancho, **{'aneis': 8, 'raiz': .8, **o})
    def disco(s, c, r, z1, cor, w, modo='f', n=10, eixo=1.):        # medalha ou mostrador virado para a frente, pintado pela prancha
        A = [[s.p(c[0]+r*k*math.sin(t), c[1]+r*k*math.cos(t)*eixo, z, w) for t in [2*math.pi*(i+.5)/n for i in range(n)]] for z, k in ((c[2], .92), ((c[2]+z1)/2, 1.), (z1, .86))]; s.malha(A, ('cor', cor)); s.tampa(A[2], modo, (0, 0, 1)); s.tampa(A[0], ('cor', cor), (0, 0, -1))
    def gola(s, topo, base, modo, dentro_, w, esp=3, centro=(0, 0, 0)):      # gola em pe: metade x >= 0 de cada linha, da frente para as costas
        e = lambda L: L+[(-x, y, z) for x, y, z in L[-2::-1]]; return s.pano([e(topo), e(base)], modo, dentro_, w=w, centro=centro, esp=esp)
    def aba(s, L, modo, dentro_, w, n=7, e=2.2, esp=2.):        # saia de casaco aberta: um pano por lado. L: (y, meia largura, z de tras, z da frente, x da borda da frente, x da borda de tras, quanto a frente desce, quanto as costas descem)
        for g in (1, -1):
            R_ = []
            for y, a, z0, z1, xf, xb, df, db in L:
                zc, h = (z0+z1)/2, (z1-z0)/2; t0 = math.asin(min(.98, (xf/a))**(e/2)); t1 = math.pi-math.asin(min(.98, (xb/a))**(e/2)); l_ = []
                for t in np.linspace(t0, t1, n): S, C = pot(math.sin(t), 2/e), pot(math.cos(t), 2/e); l_.append((g*a*S, y+(df if C > 0 else db)*abs(C), zc+h*C))
                R_.append(l_)
            s.pano(R_, modo, dentro_, w=w, esp=esp, centro=(0, 0, (L[0][2]+L[0][3])/2))
    def bolas(s, dirs, r, cor, elip, w=None, n=6, m=4):          # cachos em gomos sobre um elipsoide: dirs = [(azimute, elevacao[, raio])]
        for q in dirs:
            a, e = math.radians(q[0]), math.radians(q[1]); d = V(math.sin(a)*math.cos(e), -math.sin(e), math.cos(a)*math.cos(e)); s.bola(V(*elip[0])+d*elip[1], q[2] if len(q) > 2 else r, cor, w or {'head': 1}, n, m, fora=d)
    def corrente(s, nome, pts, pai='head'):                       # ossos que balancam: nome_0, nome_1, ...; devolve os pesos por altura ao longo dela
        for i, q in enumerate(pts): s.J[f'{nome}_{i}'] = V(*q); s.pai[f'{nome}_{i}'] = pai if not i else f'{nome}_{i-1}'
        P = [V(*q) for q in pts]
        def w(q):
            d = [np.linalg.norm(V(*q)-p) for p in P]; i = int(np.argmin(d)); j = min(range(len(P)), key=lambda k: d[k] if k != i else 1e9); u = d[j]/(d[i]+d[j]+1e-9); return {f'{nome}_{i}': u, f'{nome}_{j}': 1-u}
        return w
    def placa(s, P, faces, c, eixos, esp, cor, w):              # recorte plano com espessura: P em (lado, baixo); faces: triangulos ou quadras convexas
        c = V(*c); la, ba = (un(V(*q)) for q in eixos); fr = un(np.cross(la, ba)); A = [[s.p(*(c+la*x+ba*y+fr*k), w) for x, y in P] for k in (esp/2, -esp/2)]; m = ('cor', cor)
        for l, g in zip(A, (1, -1)): [s.tampa([l[i] for i in f_], m, fr*g) for f_ in faces]
        o = V(*np.mean(P, 0), 0)
        for i in range(len(P)): j = (i+1) % len(P); d = V(P[j][1]-P[i][1], P[i][0]-P[j][0], 0); ar = sum(P[k][0]*P[(k+1) % len(P)][1]-P[(k+1) % len(P)][0]*P[k][1] for k in range(len(P))); d = d*(1 if ar > 0 else -1); s.tampa([A[0][i], A[0][j], A[1][j], A[1][i]], m, la*d[0]+ba*d[1])
    def raio_(s, alt, c, eixos, esp, cor, w): k = alt/77; s.placa([(x*k, y*k) for x, y in ((7, -35), (23, -39), (2, -8), (24, -5), (-13, 38), (-4, 9), (-23, 6))], [(0, 1, 2, 6), (6, 2, 5), (2, 3, 4), (2, 4, 5)], c, eixos, esp, cor, w)     # raio
    def folha(s, a, m, b, larg, cor, avesso, w, vinco=4, n=5, fora=None):          # folha de pano: do pe a ponta b passando por m, com a nervura alta
        P = curva3([V(*q) for q in (a, m, b)], n); L = []
        for i, q in enumerate(P):
            u = i/(n-1); r = larg*(.55+.45*sm(u/.4))*(1-max(0, (u-.45)/.55)**1.8); d = un(P[min(i+1, n-1)]-P[max(i-1, 0)]); fo = V(*fora) if fora else V(q[0], 0, q[2]-2); fo = un(fo-d*(fo@d)); la = np.cross(d, fo)
            L.append([q-la*max(r, .4), q+fo*vinco*(1-u*.5), q+la*max(r, .4)])
        g = s.gr; A = s.pano(L, ('cor', cor), avesso, w=w, centro=(0, 0, 0) if not fora else tuple(P[n//2]-V(*fora)*60), esp=1.5); [s.lz.__setitem__(i, .16*(j == 1)-.10+.2*k/(n-1)) for k, l in enumerate(A) for j, i in enumerate(l)]; return A
    def anelao(s, c, rx, rz, r, cor, w, dy=0, n=12, m=6, modo=None, achata=1.):         # rolo fechado em volta do corpo (cachecol, pele de gola e de barra); dy: a frente desce dy
        P = [(c[0]+rx*math.sin(t), c[1]+dy*math.cos(t), c[2]+rz*math.cos(t)) for t in [2*math.pi*(k+.5)/n for k in range(n)]]; A = []
        for k, q in enumerate(P): t = 2*math.pi*(k+.5)/n; o = un(V(math.sin(t)*rz, 0, math.cos(t)*rx)); A.append([s.p(*(V(*q)+o*math.cos(h)*r+V(0, -math.sin(h)*r*achata, 0)), w(V(*q)) if callable(w) else w) for h in [2*math.pi*(j+.5)/m for j in range(m)]])
        for a, b, q, q2 in zip(A, A[1:]+A[:1], P, P[1:]+P[:1]): s.malha([a, b], modo or ('cor', cor), centro=(V(*q)+V(*q2))/2)
    def pano(s, linhas, modo, dentro_, volta=False, esp=1.5, w=None, borda=None, centro=None):      # superficie aberta de dois lados; linhas: [[(x, y, z), ...], ...]; dentro_: cor do avesso
        c = V(*centro) if centro is not None else None; A = [[s.p(*q, w(V(*q)) if callable(w) else w) for q in l] for l in linhas]; ce = c if c is not None else np.mean([s.V[i] for l in A for i in l], 0)
        def ref(l): return V(ce[0], np.mean([s.V[i][1] for i in l]), ce[2])
        for a, b in zip(A, A[1:]): s.malha([a, b], modo, volta, centro=ref(a+b))
        B = [[s.p(*(V(*s.V[i])+un((ref(l)-V(*s.V[i]))*[1, 0, 1])*esp), s.W[i]) for i in l] for l in A]
        for a, b in zip(B, B[1:]):
            n = len(a); r_ = ref(a+b)
            for k in range(n if volta else n-1): q = [a[k], b[k], b[(k+1) % n], a[(k+1) % n]]; m = np.mean([s.V[i] for i in q], 0); s.f(q, ('cor', dentro_), ('d', r_-m))
        return A
    # ---------- cabeca
    def cabeca(s, orelha=None):              # aneis em cada linha do perfil tracado; colunas mais juntas no nariz e na boca
        s.obj = 'Cabeca'; w = {'head': 1}; A = []; ys, U = s.cab['ys'], s.cab['U']; tr = (.92, .55)
        for y in ys:
            a, zb, zc, zt = s._cab(y); m = [(a*u, float(s.sup(a*u, y))) for u in U]+[(a*u, zb-(zb-zt)*math.sqrt(1-u*u)) for u in tr]
            A.append([s.p(x, y, z, w) for x, z in m]+[s.p(0, y, zt, w)]+[s.p(-x, y, z, w) for x, z in m[:0:-1]])
        s.malha(A, 'rosto'); y = ys[0]; a, zb, zc, zt = s._cab(y); s.malha([[s.p(0, y-a*.30, (zc+zt)/2, w)], A[0]], 'rosto', centro=V(0, y+20, (zc+zt)/2)); s.tampa(A[-1], 'rosto', (0, 1, 0))
        if orelha:                         # contorno (z, y) tracado no perfil; abre = quanto se afasta da cabeca
            C, ab = orelha[:2]; m = np.mean(C, 0)
            for g in (1, -1):
                bx = s.x_rosto; zf = max(q[0] for q in C); fu = lambda z: (zf-z)/(zf-min(q[0] for q in C)+1e-6); q0 = [s.p(g*((bx(z, y)-1.5)*(1-fu(z))+(max(bx(z, y), bx(m[0], y)*.9)+1)*fu(z)+ab*fu(z)), y, z, w) for z, y in C]; ce = s.p(g*(bx(m[0], m[1])+ab*.35), m[1], m[0], w)
                for k in range(len(C)): s.f([q0[k], q0[(k+1) % len(C)], ce], 's' if g > 0 else 'd', ('d', V(g, 0, 0))); s.f([q0[k], q0[(k+1) % len(C)], ce], ('cor', 'pele2'), ('d', V(-g, 0, 0)))
    def _cab(s, y):                          # meia largura, z do lado (onde o rosto vira para a nuca), z da frente sem o nariz, z de tras
        c = s.cab; L = c['L']; y = min(max(y, L[0][0]), L[-1][0]); a = float(np.interp(y, *zip(*L))); zc = float(np.interp(y, c['py'], c['pz0'])); ya, yq, za, zq = c['jaw']
        if y > ya: zb = za+(zq-za)*((y-ya)/(yq-ya))**1.55; return a, zb, zc, zb
        t = float(sm((y-c['yo'])/max(1, ya-c['yo']))); return a, za, zc, c['nuca']*(1-t)+max(c['nuca'], -.66*c['meia'])*t
    def sup(s, x, y):                        # superficie da frente do rosto: arco + nariz + sobrancelha, orbita, macas e cantos da boca
        c = s.cab; a, zb, zc, zt = s._cab(y); X = abs(x); u = min(1, X/a); C = (1-u**2.5)**(1/2.5); yt, yp, yn, yb_, yq = c['y'][1:]; m = c['meia']; g = lambda x0, y0, rx, ry: math.exp(-((X-x0*m)/(rx*m))**2-((y-y0)/ry)**2); h = yq-yt; r = c['relevo']
        nz = float(np.interp(y, c['py'], c['pz']))-zc; v = np.clip((y-yp)/max(1, yn-yp), 0, 1); hw = c['nariz']*(.62+.5*float(sm(v))); na = nz*max(0, 1-(X/hw)**1.7) if X < hw else 0
        return zb+(zc-zb)*C+na+m*r*C**.5*(.035*g(.42, yt, .30, .07*h)-.085*g(.43, c['yolho'], .22, .10*h)+.055*g(.60, yn-.10*h, .24, .15*h)-.028*g(.40, yb_+.01*h, .12, .06*h)-.03*g(.27, yn+.02*h, .09, .07*h)+c['fofo']*g(.62, yb_-.03*h, .28, .17*h))
    def z_rosto(s, x, y, *_): return float(s.sup(x, y))
    def x_rosto(s, z, y, *_): a, zb, zc, zt = s._cab(y); return a*max(0, 1-min(1, (z-zb)/max(1, zc-zb))**2.5)**(1/2.5) if z > zb else a*math.sqrt(max(0, 1-min(1, (zb-z)/max(1, zb-zt))**2))
    def rosto(s, area, pele, itens, sombras=(), kx=.93):       # area: (x0, x1, y0, y1) em px; itens: ('poli', pontos, cor[, espelha]) ('elipse', x, y, rx, ry, cor) ('linha', pontos, espessura, cor)
        s.area = area; x0, x1, y0, y1 = area[0]/kx, area[1]/kx, *area[2:]; N = FACE[2]*3; q = lambda P: [((x-x0)/(x1-x0)*N, (y-y0)/(y1-y0)*N) for x, y in P]; base = s.sombra_rosto(N, x0, x1, y0, y1, kx, pele)
        if sombras:
            for P, cor, borra in sombras:
                m = Image.new('L', (N, N), 0); d = ImageDraw.Draw(m)
                for g in (1, -1): d.polygon(q([(g*x, y) for x, y in curva(P)]), fill=255)
                base.paste(Image.new('RGB', (N, N), tuple(int(c) for c in hexa(cor))), (0, 0), m.filter(ImageFilter.GaussianBlur(borra*N/(x1-x0))))
        for it in itens:
            t, *a = it; lados = (1, -1)
            if isinstance(a[-1], str) and a[-1] in ('so', 'dir', 'esq'): lados = dict(so=(1,), dir=(-1,), esq=(1,))[a.pop()]
            for g in lados:
                cor = tuple(int(c) for c in hexa(a[-1])); d = ImageDraw.Draw(base); k = N/(x1-x0)
                if t == 'poli': d.polygon(q([(g*x, y) for x, y in curva(a[0])]), fill=cor)
                elif t == 'elipse':
                    x, y, rx, ry = a[:4]; d.polygon(q([(g*(x+rx*math.cos(h)), y+ry*math.sin(h)) for h in np.linspace(0, 2*math.pi, 48)]), fill=cor)
                elif t == 'brilho':       # nao espelha: a luz vem do mesmo lado nos dois olhos
                    x, y, rx, ry = a[:4]; d.polygon(q([(g*x+rx*math.cos(h)-1.5, y+ry*math.sin(h)) for h in np.linspace(0, 2*math.pi, 32)]), fill=cor)
                elif t == 'linha':
                    P = curva([p[:2] for p in a[0]], 14, False); e = a[1]; m = len(P)
                    for i, p_ in enumerate(P): r = e/2*(.25+.75*math.sin(math.pi*min(1, max(0, i/(m-1))))**.6); c_ = q([(g*p_[0], p_[1])])[0]; d.ellipse([c_[0]-r*k, c_[1]-r*k, c_[0]+r*k, c_[1]+r*k], fill=cor)
        s.face_img = base.resize((FACE[2], FACE[2]), Image.LANCZOS)
    def tampa_expr(s, nome, P, cor, cor_linha, recuo=6., so=False):       # pecinha escondida atras da pele que a expressao traz para a frente (palpebra, boca aberta). P: [linha de cima, linha de baixo] em (x, y)
        s.obj = 'Cabeca'
        for g in ((1,) if so else (1, -1)):
            nm = nome if so else nome+('Left' if g > 0 else 'Right'); L = []
            for l in P: L.append([s.p(g*x, y, s.z_rosto(x, y)-recuo, {'head': 1}) for x, y in l])
            for i, (a, b) in enumerate(zip(L, L[1:])):
                for k in range(len(a)-1): s.f([a[k], b[k], b[k+1], a[k+1]], ('cor', cor if i < len(L)-2 or cor_linha is None else cor_linha), ('d', V(0, 0, 1)))
            for l in L:
                for i in l: s.exp.setdefault(nm, {})[i] = V(0, 0, recuo+1.6)
    def expressoes(s, cima, baixo, boca, pele='pele', cilio='cilio', dentro_='boca'):      # palpebras e boca aberta; cima e baixo: contorno do olho em (x, y); boca: (meia largura, y do centro, y do fundo)
        m = [(x, y0_+(y1_-y0_)*.86) for (x, y0_), (_, y1_) in zip(cima, baixo)]; s.tampa_expr('pisca', [cima, m, baixo], pele, cilio)
        if not boca: return
        a, y, b = boca; X = [-1, -.6, 0, .6, 1]; s.tampa_expr('fala', [[(a*x, y-1.2*(1-abs(x))) for x in X], [(a*x*.92, y+(b-y)*(1-x*x)**.6+.6) for x in X]], dentro_, None, so=True)
    # ---------- atalhos: cabeca, olhos e pernas por medidas
    def cabeca_por(s, y, meia, z, nuca, mand=1., orelha=None, larg_nariz=5.5, ang=None, perfil=None, relevo=1., fofo=0., yolho=None, queixo=None):
        """y = (alto do cranio, sobrancelha, ponte, ponta do nariz, boca, queixo); perfil = [(y, z)] tracado na prancha, da testa ao queixo; nuca = z de tras; mand > 1: mandibula larga; orelha = (z, y, meia altura, abertura);
        relevo: forca das orbitas e macas do rosto; fofo > 0: bochecha cheia; queixo = (y, z) do angulo da mandibula, embaixo da orelha."""
        YB, Yn = (48, 100, 136, 152.5, 168, 193), y; W_ = [(48, 28), (62, 40), (80, 44), (100, 45.2), (116, 45.5), (132, 45.2), (146, 43.2), (158, 39.4), (168, 34.6), (178, 27.6), (187, 18.6), (193, 10)]; L = []
        for y_, a in W_: j = 1+(mand-1)*float(sm((y_-140)/30)); j = 1+(j-1)*1.9 if y_ > 180 else j; L.append((float(np.interp(y_, YB, Yn)), a*meia/45.5*j))
        P = sorted(perfil); y0, z0 = P[0]; k = meia/45; topo = [(yy, min(z0-d*k, z0)) for yy, d in ((L[0][0], 33), (L[1][0], 17), (L[2][0], 7)) if yy < y0-3]; P = topo+P
        py, pz = map(np.array, zip(*P)); yf = y[3]+.45*(y[4]-y[3]); za, zf = np.interp([y[2], yf], py, pz); q = (py > y[2]) & (py < yf); pz0 = np.where(q, za+(zf-za)*(py-y[2])/(yf-y[2]), pz); pz0 = np.minimum(pz0, pz)
        zo = orelha[0] if orelha else -6; ya, zq = queixo or (y[5]-(.52 if mand < 1.12 else .36)*(y[5]-y[3]), zo+15); yo = orelha[1] if orelha else y[2]
        s.cab = dict(L=L, py=py, pz=pz, pz0=pz0, y=y, meia=meia, nuca=nuca+4*k, nariz=larg_nariz, relevo=relevo, fofo=fofo, yolho=yolho or y[2]-.12*(y[2]-y[1]), yo=yo, jaw=(ya, P[-1][0], zq, P[-1][1]-9*k), U=(0, .065, .15, .28, .44, .62, .78, .90, .97, 1.)); s.cab['L'][-1] = (P[-1][0], L[-1][1]); ys = [p[0] for p in P]
        ys = sorted(set(ys+[ya])); s.cab['ys'] = [v for i, v in enumerate(ys) if i == 0 or v-ys[i-1] > 1.6 or v == ys[-1]]; o = None
        if orelha: zc, yc, h, ab = orelha; o = ([(zc+a*h/17, yc+b*h/17) for a, b in ((11, -14), (-1, -16), (-12, -10), (-15, 0), (-11, 9), (-1, 17), (6, 16), (11, 8))], ab)
        s.cabeca(o)
        pe = [q for q, w in zip(s.V, s.W) if w and w.get('neck', 0) >= .3 and abs(q[0]) < meia*1.1]          # o pescoco sobe ate dentro do cranio, para nao abrir fresta na nuca
        if pe:
            yt = min(q[1] for q in pe); r = [q for q in pe if q[1] < yt+4]; X = max(abs(q[0]) for q in r)*.97; z0, z1 = min(q[2] for q in r), min(max(q[2] for q in r), zq+6); yy = ya-14*k
            if yt > yy: s.obj = 'Corpo'; s.tubo([(yy, -X, X, z0, z1), (yt+3, -X, X, z0, z1)], ('cor', 'pele2'), {'neck': .5, 'head': .5}, 10); s.obj = 'Cabeca'
    def sombra_rosto(s, N, x0, x1, y0, y1, kx, pele):      # cor da pele pela forma: o que olha para baixo escurece, o que olha para cima clareia
        n = 110; X = np.linspace(x0, x1, n)*kx; Y = np.linspace(y0, y1, n); c = s.cab; g = np.arange(c['py'][0], c['py'][-1]+.1, .5); sg = 4*c['meia']/40/.5; k = np.exp(-(np.arange(-40, 41)/sg)**2/2); k /= k.sum(); lis = lambda v: np.convolve(np.pad(np.interp(g, c['py'], v), 40, 'edge'), k, 'valid'); velho = s.cab; b = lis(c['pz0']); s.cab = dict(c, py=g, pz0=b, pz=b+np.interp(g, c['py'], c['pz']-c['pz0']))
        Z = np.array([[s.sup(x, y) for x in X] for y in Y]); s.cab = velho; gy, gx = np.gradient(Z, Y, X); q = np.sqrt(1+np.clip(gx, -3, 3)**2+gy**2); ny = -gy/q; h = np.clip(-gx, -3, 3)/q
        A = np.array([s._cab(y)[0] for y in Y])[:, None]; ny = ny*(1-.75*sm((np.abs(X)[None]/A-.55)/.4)); e = np.clip(np.where(ny > 0, ny*.62, ny*.45)+.05*np.abs(h), -.4, .62); 
        for _ in range(2): p = np.pad(e, 1, 'edge'); e = (p[:-2, 1:-1]+p[2:, 1:-1]+p[1:-1, :-2]+p[1:-1, 2:]+2*e)/6
        c = hexa(pele); a, l = (hexa(s.cor_['pele'][i]) for i in (1, 2)); e = e[..., None]; I = np.where(e > 0, c+(a-c)*e, c+(l-c)*-e*1.6)
        return Image.fromarray(np.clip(I, 0, 255).astype('u1')).resize((N, N), Image.BICUBIC)
    def olho(s, x0, x1, yt, yb, yo, iris, cor, claro, cilio='1C1620', esp=3.6, asa=5, branco='F6EFEA', dobra=None, baixo=None, luz=(0, -7), pupila='1A0D0C'):
        """x0, x1: cantos de dentro e de fora; yt, yb: alto e baixo; yo: altura do canto de fora; iris = (x, y, meia largura, meia altura)."""
        w, h = x1-x0, yb-yt; X = lambda u: x0+w*u; Y = lambda v: yt+h*v; ix, iy, a, b = iris; dk = lambda c, f: ''.join('%02X' % int(v*f) for v in hexa(c))
        I = [('poli', [(X(.02), Y(.30)), (X(.32), Y(.02)), (X(.70), Y(.03)), (x1, yo), (X(.88), Y(.62)), (X(.62), Y(.90)), (X(.32), Y(1.)), (X(.06), Y(.82)), (X(-.02), Y(.55))], branco), ('elipse', ix, iy, a, b, dk(cor, .45)), ('elipse', ix, iy+.6, a*.84, b*.87, cor), ('elipse', ix, iy+b*.42, a*.64, b*.46, claro), ('elipse', ix, iy, a*.42, b*.5, pupila), ('brilho', ix, iy+luz[1]*b/12, a*.34, b*.27, 'FFFFFF'),
             ('poli', [(X(-.10), Y(.50)), (X(.0), Y(.16)), (X(.30), Y(0)-esp*.8), (X(.68), Y(0)-esp), (x1+esp*.4, yo-esp-1.2), (x1+asa, yo-esp-asa*.35, 1), (x1+asa*.35, yo+.5), (X(.97), yo+h*.12), (X(.72), Y(.07)), (X(.32), Y(.05)), (X(.06), Y(.28))], cilio)]
        if dobra: I.append(('linha', [(X(.05), Y(0)-esp-2.2), (X(.45), Y(0)-esp-4.6), (X(.95), yo-esp-5)], 1., dobra))
        if baixo: I.append(('linha', [(X(.12), Y(.96)), (X(.4), Y(1.06)), (X(.75), Y(.90))], .9, baixo))
        s.pisca_ = ([(X(-.08), Y(.25)), (X(.2), Y(-.02)), (X(.5), Y(0)-esp*.5), (X(.8), Y(-.02)), (x1+1.5, yo-2)], [(X(-.05), Y(.80)), (X(.22), Y(1.02)), (X(.5), Y(1.04)), (X(.78), Y(.86)), (x1+1, yo+h*.25)]); return I
    def pernas(s, partes, meio, n=10, e=2.4):
        """partes: [([linhas y], modo[, folga[, funcao z]])], cada uma um tubo medido na prancha; meio: [(y, x)] por onde a perna passa."""
        for g in (1, -1):
            wp = lambda q: s.w_perna(g, q)
            for p_ in partes:
                L = []
                for q in p_[0]: L.append(q if isinstance(q, tuple) else (-q, *L[-1][1:]) if q < 0 else s.perna_auto([q], meio, p_[3] if len(p_) > 3 else None, p_[2] if len(p_) > 2 else 0)[0])        # y negativo repete o anel anterior
                A = s.tubo(L, p_[1], wp, n, e, g); c = ('cor', s.escuro); s.tampa(A[-1], c, (0, 1, 0)); s.tampa(A[0], c, (0, -1, 0))
                if g > 0: p_[0][:] = L
    # ---------- massa do cabelo: volume que cabe nas silhuetas de frente e de perfil, menos o vao do rosto
    def massa(s, sf, sl, rf=None, rl=None, R=45, tri=700, passo=4., escuro='cabelo2', w=None, cor=None, vistas='fbsd', sr=None, rr=None, alisa=2, ex=2.2):
        """sf: contorno de frente (x, y); sl: contorno de perfil (z, y); rf, rl: vao do rosto nas duas vistas; sr: contorno de perfil so do lado x < 0."""
        from pele import simplifica
        s.obj = 'Cabelo'; sf, sl = curva(sf, 6), curva(sl, 6); rf, rl = (curva(q, 6) if q else None for q in (rf, rl)); sr = curva(sr, 6) if sr else None; rr = curva(rr, 6) if rr else None
        alto = min(p[1] for q in (sf, sl) for p in q); cume = lambda q: (lambda t: [(x, y if y > t+34 else alto+(y-t)*(t+34-alto)/34) for x, y in q])(min(p[1] for p in q)); sf, sl = cume(sf), cume(sl); sr = cume(sr) if sr else sr
        lo = V(min(p[0] for p in sf), min(p[1] for p in sf), min(p[0] for p in sl+(sr or [])))-3*passo; hi = V(max(p[0] for p in sf), max(p[1] for p in sf), max(p[0] for p in sl+(sr or [])))+3*passo; ax = [np.arange(lo[i], hi[i], passo) for i in range(3)]
        Xf, Yf = np.meshgrid(ax[0], ax[1], indexing='ij'); Zs, Ys = np.meshgrid(ax[2], ax[1], indexing='ij')
        def faixa(po):                     # extremos do contorno em cada linha; fora dele, fecha
            a, b = [], []
            for y in ax[1]:
                xs = [x1+(y-y1)/(y2-y1)*(x2-x1) for (x1, y1), (x2, y2) in zip(po, po[1:]+po[:1]) if (y1 > y) != (y2 > y)]; a.append(min(xs) if xs else np.nan); b.append(max(xs) if xs else np.nan)
            return np.array(a), np.array(b)
        (xa, xb), (za, zb) = faixa(sf), faixa(sl); X = ax[0][:, None, None]; Z = ax[2][None, None]
        if sr: zc_, zd_ = faixa(sr); u = sm((ax[0]+14)/28)[:, None]; za, zb = za*u+np.where(np.isnan(zc_), za, zc_)*(1-u), zb*u+np.where(np.isnan(zd_), zb, zd_)*(1-u)
        else: za, zb = za[None], zb[None]
        hx, hz = np.maximum(1, (xb-xa)/2)[None, :, None], np.maximum(1, (zb-za)/2)[:, :, None]; r = (np.abs((X-((xa+xb)/2)[None, :, None])/hx)**ex+np.abs((Z-((za+zb)/2)[:, :, None])/hz)**ex)**(1/ex); F = np.nan_to_num((1-r)*np.minimum(hx, hz), nan=-passo)
        y0_, y1_ = max(min(p[1] for p in sf), min(p[1] for p in sl)), min(max(p[1] for p in sf), max(p[1] for p in sl)); F = np.minimum(F, np.minimum(ax[1]-y0_, y1_-ax[1])[None, :, None])
        if rf:
            v = dist_poli(rl, Zs, Ys).T[None]
            if rr: v = np.where((ax[0] < 0)[:, None, None], dist_poli(rr, Zs, Ys).T[None], v)
            F = np.minimum(F, -np.minimum(dist_poli(rf, Xf, Yf)[:, :, None], v))
        P, T = redes(F, lo, passo)
        for _ in range(alisa): P = alisado(P, T)
        P, T = simplifica(P+[1000, 0, 0], T, tri, np.ones(len(P))); P = P-[1000, 0, 0]; a, b, c_ = (P[T[:, i]] for i in range(3)); n = np.cross(b-a, c_-a)*[1, 1, 1]; m = (a+b+c_)/3
        ids = [s.p(*q, (w(q) if callable(w) else w) or {'head': 1}) for q in P]
        for t, nn, mm in zip(T, n, m):
            nn = un(nn); mod = 'f' if nn[2] > .62 else 'b' if nn[2] < -.62 else ('s' if mm[0] > 0 else 'd'); mod = mod if mod in vistas else 'f' if nn[2] > 0 else 'b'; mod = mod.upper() if s.so_cabelo else mod
            if rf and nn[0]*mm[0] < 0 and abs(nn[0]) > .35 and nn[2] < .8 and abs(mm[0]) > 8 or nn[1] > .75: mod = ('cor', escuro)       # paredes do vao e o lado de baixo
            if cor: mod = ('cor', cor)
            i = [ids[k] for k in t]; s.gr += 1; s.F.append((tuple(i[::-1]), mod, s.obj, s.gr))        # y para baixo: troca a volta
    # ---------- pintura
    def cores(s, **k): s.cor_.update(k)
    def remenda(s, vista, poli): s.remendos.append((vista, poli))         # apaga uma parte do desenho, espalhando a cor em volta; poli em px da prancha
    def pinta(s, vista, poli, cor): s.remendos.append((vista, poli, cor))         # cobre uma parte do desenho com uma cor lisa
    def entorta(s, D, vista='f'):                       # endireita a pose da prancha: desloca cada linha da vista dx px; D: [(y, dx)]
        a, b = s.jan[vista]; ys, dx = zip(*D)
        for y in range(s.im.shape[0]):
            d = int(round(np.interp(y, ys, dx)))
            if d: j = np.arange(a, b)-d; ok = (j >= a) & (j < b); l = s.im[y, np.clip(j, a, b-1)].copy(); l[~ok] = 255; m = s.mask[y, np.clip(j, a, b-1)] & ok; s.im[y, a:b], s.mask[y, a:b] = l, m
    def espelha(s, vista, poli): s.remendos.append((vista, poli, 1))         # troca uma parte do desenho pela do outro lado
    def atlas(s):
        s.dois = {str(q[1]) for q in s.remendos if q[0] == 's'} == {str(q[1]) for q in s.remendos if q[0] == 'd'}      # remendos iguais nos dois perfis: 's' vira o corpo e 'd', intacto, os bracos
        im = s.im.copy(); ma = s.mask.copy(); L = {}; out = Image.new('RGB', (AT, AT), (40, 36, 44)); larg = 0; crops = {}; brutos = {}
        for v in 'fsbd':
            a, b = s.jan['s' if v == 'd' else v]; c, m = im[:, a:b].copy(), ma[:, a:b].copy(); m = np.array(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.MinFilter(3))) > 128; xs = np.where(m.any(0))[0]; x0, x1 = max(0, xs.min()-6), min(b-a, xs.max()+7); c, m = c[:, x0:x1], m[:, x0:x1]
            for vi, po, *esp in s.remendos:
                if vi == v and not (v == 'd' and s.dois): Y, X = np.mgrid[0:c.shape[0], 0:c.shape[1]]; d_ = dentro([(x-a-x0, y) for x, y in po], X.astype(float), Y.astype(float)); 
                else: continue
                if esp and isinstance(esp[0], str): c, m = c.copy(), m | d_; c[d_] = hexa(esp[0])
                elif esp: yy, xx = np.where(d_); xe = np.clip((2*(s.cf if v == 'f' else s.cb)-(xx+a+x0)-a-x0).round().astype(int), 0, c.shape[1]-1); c[yy, xx], m[yy, xx] = c[yy, xe], m[yy, xe]
                else: c, m = por_linha(c, m, d_)
            brutos[v] = m; c = espalha(c, m); crops[v] = (c, a+x0); larg += c.shape[1]+4
        k = min((AT-8)/larg, (FACE[1]-12)/(s.chao-s.topo+16)); x = 2; y0 = max(0, s.topo-8)
        for v, (c, ox) in crops.items():
            q = Image.fromarray(np.clip(c[y0:s.chao+6], 0, 255).astype('u1')); q = q.resize((int(q.width*k), int(q.height*k)), Image.LANCZOS); out.paste(q, (x, 4)); L[v] = (x, ox, y0, k); x += q.width+int(3*k)
        if s.lat:                           # lateral do tronco em cores lisas: [(y, cor), ...]
            ys = [q[0] for q in s.lat]; ya, yb = min(ys), max(ys); cs_ = np.array([hexa(q[1]) for q in s.lat]); Y = np.linspace(ya, yb, 280); g = np.stack([np.interp(Y, ys, cs_[:, i]) for i in range(3)], 1); out.paste(Image.fromarray(np.repeat(g[:, None], 24, 1).astype('u1')), (PALETA[0], FACE[1]+146)); px = PALETA[0]+30; L['t'] = L['u'] = (PALETA[0]+12, None, ya, 280/(yb-ya), FACE[1]+146, yb)
        elif s.braco_p:                     # perfil sem o braco, para as laterais do tronco
            ys = [q[1] for q in s.braco_p]; ya, yb = int(max(0, min(ys)-25)), int(max(ys)+15); px = PALETA[0]
            for v, o in (('t', 's'), ('u', 'd')):
                c, ox = crops[o]; Y, X = np.mgrid[0:c.shape[0], 0:c.shape[1]]; q = espalha(c, brutos[o] & ~dentro([(x-ox, y) for x, y in curva(s.braco_p, 6)], X.astype(float), Y.astype(float)))[ya:yb]; kk = min(1.4, (AT-FACE[1]-150)/(yb-ya)); q = Image.fromarray(np.clip(q, 0, 255).astype('u1')); q = q.resize((int(q.width*kk), int(q.height*kk)), Image.LANCZOS); out.paste(q, (px, FACE[1]+146)); L[v] = (px, ox, ya, kk, FACE[1]+146, yb); px += q.width+6
        else: px = PALETA[0]
        if s.so_cabelo:                     # as quatro vistas de novo, so com as cores do cabelo
            sim, nao = (np.array([hexa(h) for h in q]) for q in s.so_cabelo[:2]); ya, yb = s.so_cabelo[2]; C = {}
            for v in 'fbsd':
                c, ox = crops[v]; q = c[ya:yb]; d_ = lambda r: np.sqrt(((q[:, :, None]-r)**2).sum(3)).min(2); m = (d_(sim) < d_(nao)) & brutos[v][ya:yb]; m = np.array(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.MinFilter(5))) > 128; xs = np.where(m.sum(0) > 2)[0]; e, g = max(0, xs.min()-3), xs.max()+4; C[v] = (espalha(q[:, e:g], m[:, e:g]), ox+e, m[:, e:g])
            lum = lambda c: c@V(.3, .59, .11); alvo = np.median(np.concatenate([lum(c[m]) for c, _, m in C.values()]))      # as vistas com o mesmo brilho medio e sombras abertas: sem manchas nas emendas
            for v, (c, o_, m) in C.items(): y_ = np.maximum(lum(c), 1.); me = np.median(y_[m]); d = y_-me; C[v] = (c*((alvo+np.where(d < 0, d*.5, d*.8))/y_)[:, :, None], o_)
            kk = min(1.6, (AT-FACE[1]-150)/(yb-ya), (AT-px-30)/sum(c.shape[1] for c, _ in C.values()))
            for v, (c, ox) in C.items(): q = Image.fromarray(np.clip(c, 0, 255).astype('u1')); q = q.resize((int(q.width*kk), int(q.height*kk)), Image.LANCZOS); out.paste(q, (px, FACE[1]+146)); L[v.upper()] = (px, ox, ya, kk, FACE[1]+146, yb, ox+c.shape[1]); px += q.width+6
        if hasattr(s, 'face_img'): out.paste(s.face_img, FACE[:2])
        s.pal = {}; d = np.linspace(0, 1, 128)[:, None]
        for i, (n, h) in enumerate(s.cor_.items()):
            h = h if isinstance(h, tuple) else (h,); c1 = hexa(h[0]); c0 = hexa(h[1]) if len(h) > 1 else c1*[.50, .46, .52]; c2 = hexa(h[2]) if len(h) > 2 else c1+(255-c1)*.22
            r = np.where(d < .5, c0+(c1-c0)*sm(d/.5), c1+(c2-c1)*sm((d-.5)/.5)); px, py = PALETA[0]+(i % 48)*32, PALETA[1]+(i//48)*140; out.paste(Image.fromarray(np.repeat(r[:, None], 28, 1).clip(0, 255).astype('u1')), (px, py)); s.pal[n] = (px+14, py)
        px = PALETA[0]+min(48, len(s.cor_))*32+2; py = PALETA[1]; s.lad = {}
        for k in s.fios:                    # ladrilhos: mecha (fios, brilho na curva, borda e ponta escuras) e cacho (gomo redondo com espiral)
            h = s.cor_[k[1]]; h = h if isinstance(h, tuple) else (h,); c1 = hexa(h[0]); c0 = hexa(h[1]) if len(h) > 1 else c1*[.50, .46, .52]; c2 = hexa(h[2]) if len(h) > 2 else c1+(255-c1)*.22
            w_, h_ = (66, 66) if k[2] == 'c' else (36, 136); Y, X = np.mgrid[0:h_*3, 0:w_*3]; u = (X+.5)/(w_*1.5)-1; v = (Y+.5)/(h_*3)
            if k[2] == 'c':
                y = 2*v-1; r = np.hypot(u, y); z = np.sqrt(np.maximum(0, 1-r*r)); te = np.arctan2(y, u); g = np.abs(((r-.16-.36*(te+math.pi)/(2*math.pi))+.18) % .36-.18); d = .60*z-.34*y-.14*u+.16-.55*sm((r-.70)/.30)-.17*np.exp(-(g/.035)**2)*sm((.86-r)/.2)
            elif str(k[2])[0] == 'g':     # gomo: brilho largo no dorso, bordas e raiz escuras, para um se separar do outro
                j = int(k[2][1]); d = .56+(0, -.05, .05)[j]+.40*np.exp(-((v-.42-.05*u)/.17)**2-((u+.10)/.55)**2)-.50*np.abs(u)**2.6-.44*(1-sm(v/.30))-.10*sm((v-.7)/.3)
                for a in ((-.42, .36), (-.28, .50), (-.50, .20))[j]: d = d-.07*np.exp(-((u-a*(1-.3*v)-.05*np.sin(4.5*v))/.07)**2)*sm((v-.12)/.2)
            else:
                j = k[2]; d = .47+(0, -.085, .06)[j]+.34*np.exp(-((v-.30-.05*u)/.15)**2-((u+.12)/.62)**2)-.27*np.abs(u)**3-.20*sm((v-.55)/.45)-.16*(1-sm(v/.14))
                for a, b in (((-.45, .6), (.40, .9)), ((-.30, .5), (.52, .2)), ((-.55, 1.), (.22, .8)))[j]: x0 = a*(1-.30*v)+.07*np.sin(4.5*v+b*3); d = d-.10*np.exp(-((u-x0)/.09)**2)*sm(v/.1)+.05*np.exp(-((u-x0-.2)/.12)**2)
            d = np.clip(d, 0, 1)[..., None]; q = np.where(d < .5, c0+(c1-c0)*sm(d/.5), c1+(c2-c1)*sm((d-.5)/.5)); q = Image.fromarray(q.clip(0, 255).astype('u1')).resize((w_, h_), Image.LANCZOS)
            if px+w_ > AT: raise SystemExit('atlas cheio: cores de mecha demais')
            out.paste(q, (px, py)); s.lad[k] = (px+1.5, py+1.5, w_-3, h_-3); px += w_+2
        s.loc = L; return out
    def uv(s, modo, i, luz):
        x, y, z = s.I[i]
        if modo[0] == 'fio': a, b = s.fio.get(i, (.5, .1)); px, py, w, h = s.lad[modo]; return ((px+w*a)/AT, (py+h*b)/AT)
        if modo[0] == 'cor': px, py = s.pal[modo[1]]; return (px/AT, (py+4+120*min(1, max(0, luz)))/AT)
        if modo == 'rosto': x, y, z = s.V[i]; a, b, c, d = s.area; return ((FACE[0]+3+(FACE[2]-6)*min(1, max(0, (x-a)/(b-a))))/AT, (FACE[1]+3+(FACE[2]-6)*min(1, max(0, (y-c)/(d-c))))/AT)
        if modo in 'FBSD': o, ox, y0, k, py, yb, xf = s.loc[modo]; px = {'F': s.cf+x, 'B': s.cb-x, 'S': s.cs-z, 'D': s.cs-z}[modo]; return ((o+(min(max(px, ox+2), xf-2)-ox)*k)/AT, (py+(min(max(y, y0+2), yb-3)-y0)*k)/AT)
        if modo in 'tu': o, ox, y0, k, py, yb = s.loc[modo]; return ((o+(s.cs-z-ox)*k if ox is not None else o)/AT, (py+(min(max(y, y0+2), yb-3)-y0)*k)/AT)
        o, ox, y0, k = s.loc['b' if modo == 'c' else modo]; px = {'c': s.cb+x, 'f': s.cf+x, 'b': s.cb-x, 's': s.cs-z, 'd': s.cs-z}[modo]; return ((o+(px-ox)*k)/AT, (4+(min(max(y, s.topo), s.chao-3)-y0)*k)/AT)
    # ---------- fechamento: modos, pose T, pesos
    def monta(s):
        P = np.array(s.V); T_ = np.array([f[0] for f in s.F]); a, b, c = (P[T_[:, i]] for i in range(3)); n = -np.cross(b-a, c-a); N = np.zeros_like(P); [np.add.at(N, T_[:, i], n) for i in range(3)]; N = N/np.maximum(1e-9, np.linalg.norm(N, axis=1, keepdims=True)); nf = n/np.maximum(1e-9, np.linalg.norm(n, axis=1, keepdims=True))
        gn = {}
        for f_, q in zip(s.F, n): gn[f_[3]] = gn.get(f_[3], 0)+q
        nf = np.array([un(gn[f_[3]]) for f_ in s.F]); img = s.atlas(); vert, ix, G = [], {}, {}; gx = {}
        for f_ in s.F: gx.setdefault(f_[3], []).extend(s.V[i][0] for i in f_[0])
        gx = {k: float(np.mean(v)) for k, v in gx.items()}
        cx_y = lambda t: float(np.mean([s.V[i][1] for i in t]))
        for (t, m, o, gr), q in zip(s.F, nf):
            cx = gx[gr]; lado = ('d' if gr in s.bra else 's') if s.dois else 's' if cx > 0 else 'd'
            if m == 'rosto' and q[2] < -.12 and (abs(q[0]) < .8 or cx_y(t) < s.cab['yo']-12): m = ('cor', 'cabelo' if cx_y(t) < s.cab['jaw'][0]-16 and 'cabelo2' in s.cor_ else 'pele2')
            if m == 'ambos': m = lado if abs(q[0]) > .6 else 'f' if q[2] >= 0 else 'b'
            if m in ('auto', 'lado', 'tronco'): cx = gx[gr]; m = (lado if m == 'lado' else ('t' if cx > 0 else 'u')) if m != 'auto' and q[0]*(1 if cx > 0 else -1) > (.86 if m == 'tronco' else .72) else 'f' if q[2] >= -.02 else 'b'
            if m == 'b' and gr in s.bra and gx[gr] < 0: m = 'c'          # o braco direito, de costas, sai da prancha: usa o esquerdo espelhado
            r = []
            for i in t:
                k = (i, m)
                if k not in ix: luz = .46-.30*N[i][1]+.16*N[i][2]+s.lz.get(i, 0); ix[k] = len(vert); vert.append((i, s.uv(m, i, luz)))
                r.append(ix[k])
            G.setdefault(o, []).append(r)
        s.vi = np.array([v[0] for v in vert]); s.UV = np.array([v[1] for v in vert]); s.G = G; s.img = img; s.NN = N[s.vi]
        # pose T: junta por junta, ao contrario da deformacao
        nomes = list(s.J); s.nomes = nomes; JT = {k: v.copy() for k, v in s.J.items()}; M = {k: (np.eye(3), V(0, 0, 0)) for k in nomes}        # M: T -> A
        for l, g in (('left', 1), ('right', -1)):
            e = V(g, 1, 1); S, E, W = s.S*e, s.E*e, s.P*e; a1, a2 = np.linalg.norm(E-S), np.linalg.norm(W-E); Et = S+V(g*a1, 0, 0); Wt = Et+V(g*a2, 0, 0); JT[l+'LowerArm'], JT[l+'Hand'] = Et, Wt
            for no, de, para, d in ((l+'UpperArm', S, S, E-S), (l+'LowerArm', Et, E, W-E), (l+'Hand', Wt, W, W-E)): R = leva(V(g, 0, 0), un(d)); M[no] = (R, para-R@de)
            for k in getattr(s, 'maoT', ()):
                if k.startswith(l): M[k] = M[l+'Hand']
        s.JT = JT; PT = P.copy(); NT = N.copy(); PA = P.copy(); em = getattr(s, 'emT', set())
        for i, w in enumerate(s.W):
            w = {k: v for k, v in (w or {'hips': 1}).items() if v > .004}; t = sum(w.values()); w = {k: v/t for k, v in sorted(w.items(), key=lambda q: -q[1])[:4]}; t = sum(w.values()); s.W[i] = w = {k: v/t for k, v in w.items()}; R = sum(M[k][0]*v for k, v in w.items()); d = sum(M[k][1]*v for k, v in w.items())
            if i in em: PA[i] = R@P[i]+d
            else: PT[i] = np.linalg.solve(R, P[i]-d); NT[i] = un(np.linalg.solve(R, N[i]))
        s.PT, s.PA, s.NT = PT, PA, NT; s.tri = {k: len(v) for k, v in G.items()}; return s
    def metros(s, P): P = np.asarray(P, float); return np.stack([-P[..., 0], s.chao-P[..., 1], -P[..., 2]], -1)*s.k       # frente em -z, como os tamers
    def grava(s, sai=None):
        s.monta(); sai = sai or f'{AQUI}/{s.nome}.glb'; nos = [dict(name=s.nome.capitalize(), children=[1])]; ids = {}; JT = s.JT; B = bytearray(); bv, ac = [], []
        for n in s.nomes: ids[n] = len(nos); pt = s.metros(JT[n])-(s.metros(JT[s.pai[n]]) if s.pai[n] else 0); nos.append(dict(name=n, translation=[round(float(v), 6) for v in pt]))
        for n in s.nomes:
            if s.pai[n]: nos[ids[s.pai[n]]].setdefault('children', []).append(ids[n])
        def acc(a, tipo, comp, alvo=None, lim=False):
            while len(B) % 4: B.append(0)
            bv.append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes, **({'target': alvo} if alvo else {}))); B.extend(a.tobytes()); d = dict(bufferView=len(bv)-1, componentType=comp, count=len(a), type=tipo)
            if lim: d.update(min=[float(v) for v in a.min(0)], max=[float(v) for v in a.max(0)])
            ac.append(d); return len(ac)-1
        malhas = []; ordem = {n: k for k, n in enumerate(s.nomes)}; Vm = s.metros(s.PT); Nm = s.NT*[-1, -1, -1]*[1, 1, 1]; exps = sorted(s.exp)
        for o, fs in s.G.items():
            fs = np.array(fs); us = np.unique(fs); re = np.full(len(s.vi), -1); re[us] = np.arange(len(us)); vi = s.vi[us]; J4 = np.zeros((len(us), 4), 'u2'); W4 = np.zeros((len(us), 4), 'f4')
            for r, i in enumerate(vi):
                for c, (k, v) in enumerate(s.W[i].items()): J4[r, c] = ordem[k]; W4[r, c] = v
            at = dict(POSITION=acc(Vm[vi].astype('f4'), 'VEC3', 5126, 34962, True), NORMAL=acc(np.nan_to_num(Nm[vi]).astype('f4'), 'VEC3', 5126, 34962), TEXCOORD_0=acc(s.UV[us].astype('f4'), 'VEC2', 5126, 34962), JOINTS_0=acc(J4, 'VEC4', 5123, 34962), WEIGHTS_0=acc(W4, 'VEC4', 5126, 34962)); pr = dict(attributes=at, indices=acc(re[fs].astype('u4').ravel(), 'SCALAR', 5125, 34963), material=0)
            if o == 'Cabeca' and exps:
                pr['targets'] = []
                for e in exps:
                    D = np.zeros((len(us), 3))
                    for r, i in enumerate(vi):
                        if i in s.exp[e]: q = s.exp[e][i]; D[r] = V(-q[0], -q[1], -q[2])*s.k
                    pr['targets'].append(dict(POSITION=acc(D.astype('f4'), 'VEC3', 5126, None, True)))
            malhas.append(dict(name=o, primitives=[pr], **({'extras': {'targetNames': exps}, 'weights': [0]*len(exps)} if 'targets' in pr else {}))); nos.append(dict(name=o, mesh=len(malhas)-1, skin=0))
        ib = np.tile(np.eye(4, dtype='f4'), (len(s.nomes), 1, 1))
        for k, n in enumerate(s.nomes): ib[k, 3, :3] = -s.metros(JT[n])
        ibm = acc(ib.reshape(-1, 16), 'MAT4', 5126); b_ = io.BytesIO(); s.img.save(b_, 'PNG', optimize=True)
        while len(B) % 4: B.append(0)
        bv.append(dict(buffer=0, byteOffset=len(B), byteLength=b_.tell())); B.extend(b_.getvalue())
        while len(B) % 4: B.append(0)
        mesh_no = next((k for k, m in enumerate(malhas) if m['name'] == 'Cabeca'), None); liga = lambda e: [dict(mesh=mesh_no, index=exps.index(x), weight=100) for x in e if x in exps]; GR = {g: liga([g]) for g in EXPR}; GR['jawOpen'] = liga(['fala']); [GR.__setitem__('eyeBlink'+l, liga(['pisca'+l])) for l in ('Left', 'Right')]
        J = dict(asset=dict(version='2.0', generator='npcs/npc.py'), extensionsUsed=['VRM', 'KHR_materials_unlit'], scene=0, scenes=[dict(nodes=[0]+[k for k, n in enumerate(nos) if 'mesh' in n])], nodes=nos, meshes=malhas, skins=[dict(joints=[ids[n] for n in s.nomes], inverseBindMatrices=ibm, skeleton=1)],
                 materials=[dict(name=s.nome, pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=1), extensions={'KHR_materials_unlit': {}})], textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], images=[dict(bufferView=len(bv)-1, mimeType='image/png')], accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(B))],
                 extensions={'VRM': dict(specVersion='0.0', exporterVersion='npcs', meta=dict(title=s.nome.capitalize(), version='1', author='TallysKronos', allowedUserName='Everyone', violentUssageName='Disallow', sexualUssageName='Disallow', commercialUssageName='Allow', licenseName='Other'), humanoid=dict(humanBones=[dict(bone=n, node=ids[n], useDefaultValues=True) for n in s.nomes if n in HUMANO]), firstPerson=dict(firstPersonBone=ids['head']), blendShapeMaster=dict(blendShapeGroups=[dict(name=g, presetName='unknown', binds=b, materialValues=[]) for g, b in GR.items()]), secondaryAnimation=dict(boneGroups=[], colliderGroups=[]), materialProperties=[dict(name=s.nome, shader='VRM_USE_GLTFSHADER', renderQueue=2000, floatProperties={}, vectorProperties={}, textureProperties={}, keywordMap={}, tagMap={})])})
        j = json.dumps(J, separators=(',', ':'), ensure_ascii=False).encode(); j += b' '*(-len(j) % 4); open(sai, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x004E4942)+bytes(B)); print(s.nome, 'triangulos', sum(s.tri.values()), s.tri, 'KB', (len(j)+len(B))//1024); return s
    # ---------- foto (pose da prancha), sem Blender
    def foto(s, giro, S=1., y0=None, y1=None, larg=440, incl=0., X=None):
        P = (s.PA if X is None else X)[s.vi]; a = math.radians(giro); y0 = s.topo-15 if y0 is None else y0; y1 = s.chao+10 if y1 is None else y1; H, L = int((y1-y0)*S), int(larg*S); x = P[:, 0]*math.cos(a)-P[:, 2]*math.sin(a); z = P[:, 0]*math.sin(a)+P[:, 2]*math.cos(a); y = P[:, 1]+z*incl; Q = np.c_[L/2+x*S, (y-y0)*S]
        T = np.asarray(s.img); im = np.full((H, L, 3), (232, 232, 236), np.uint8); Z = np.full((H, L), -1e9); ph = s.UV*AT
        for f in (t for g in s.G.values() for t in g):
            p = Q[f]; e1, e2 = p[1]-p[0], p[2]-p[0]; ar = e1[0]*e2[1]-e1[1]*e2[0]
            if ar >= -1e-9: continue
            xa, ya = np.maximum(0, np.floor(p.min(0))).astype(int); xb, yb = np.minimum([L, H], np.ceil(p.max(0))+1).astype(int)
            if xa >= xb or ya >= yb: continue
            gx, gy = np.meshgrid(np.arange(xa, xb)+.5-p[0, 0], np.arange(ya, yb)+.5-p[0, 1]); b = (gx*e2[1]-gy*e2[0])/ar; c = (e1[0]*gy-e1[1]*gx)/ar; d = (b >= -1e-6) & (c >= -1e-6) & (b+c <= 1+1e-6); zz = z[f[0]]*(1-b-c)+z[f[1]]*b+z[f[2]]*c; d &= zz > Z[ya:yb, xa:xb]
            if d.any(): t = ph[f[0]]*(1-b-c)[..., None]+ph[f[1]]*b[..., None]+ph[f[2]]*c[..., None]; i = np.clip(t.astype(int), 0, AT-1); im[ya:yb, xa:xb][d] = T[i[..., 1], i[..., 0]][d]; Z[ya:yb, xa:xb][d] = zz[d]
        return Image.fromarray(im)
    def prova(s, sai, rosto=None):            # prancha em cima, 3D embaixo; ao lado, rosto de perto em 5 angulos
        y0, y1 = s.topo-15, s.chao+10; P = Image.fromarray(s.im.astype('u1')); T = [P.crop((c-w//2, y0, c+w//2, y1)) for c, w in ((s.cf, 430), (s.cs, 250), (s.cb, 430))]; D = [s.foto(0, larg=430), s.foto(90, larg=250), s.foto(180, larg=430)]; E = [s.foto(40, larg=380), s.foto(-135, larg=380)]
        o = Image.new('RGB', (sum(t.width for t in T+D+E), y1-y0), (255, 255, 255)); x = 0
        for q in [T[0], D[0], T[1], D[1], T[2], D[2]]+E: o.paste(q, (x, 0)); x += q.width
        o.save(sai+'_corpo.png')
        if rosto:
            a, b = rosto; k = 560/(b-a); R = [P.crop((s.cf-(b-a)//2, a, s.cf+(b-a)//2, b)).resize((560, 560), 3), P.crop((s.cs-(b-a)//2, a, s.cs+(b-a)//2, b)).resize((560, 560), 3)]+[s.foto(g, k, a, b, b-a).resize((560, 560)) for g in (0, 90, 180, 40, -40, 135)]; o = Image.new('RGB', (2240, 1120))
            for i, q in enumerate(R): o.paste(q, (i % 4*560, i//4*560))
            o.save(sai+'_rosto.png')

HUMANO = ['hips', 'spine', 'chest', 'neck', 'head']+[l+b for l in ('left', 'right') for b in ['Shoulder', 'UpperArm', 'LowerArm', 'Hand', 'UpperLeg', 'LowerLeg', 'Foot', 'Toes']+[d+j for d in ('Thumb', 'Index', 'Middle', 'Ring', 'Little') for j in ('Proximal', 'Intermediate', 'Distal')]]
EXPR = json.load(open(AQUI+'/expressoes.json')) if os.path.exists(AQUI+'/expressoes.json') else []
def leva(a, b): c = a@b; v = np.cross(a, b); K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3)+K+K@K/(1+c)
def curva3(P, n):                                   # n pontos igualmente espacados numa curva suave
    q = []; m = len(P)
    for i in range(m-1):
        a, b = P[i], P[i+1]; ta = (b-P[max(0, i-1)])/2; tb = (P[min(m-1, i+2)]-a)/2
        for k in range(12): t = k/12; q.append((2*t**3-3*t*t+1)*a+(t**3-2*t*t+t)*ta+(3*t*t-2*t**3)*b+(t**3-t*t)*tb)
    q = np.array(q+[P[-1]]); c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; u = np.linspace(0, c[-1], n); return [V(*[np.interp(v, c, q[:, k]) for k in range(3)]) for v in u]
def espalha(c, m):                                   # fora da mancha (e nos remendos) a cor vem do vizinho: piramide de medias
    c = np.asarray(c, float); w = m.astype(float); N = [(c*w[..., None], w)]
    while max(N[-1][1].shape) > 2:
        a, q = N[-1]; h, l = q.shape; a = np.pad(a, ((0, h % 2), (0, l % 2), (0, 0))); q = np.pad(q, ((0, h % 2), (0, l % 2))); s2 = lambda v: v[::2, ::2]+v[1::2, ::2]+v[::2, 1::2]+v[1::2, 1::2]; a, q = s2(a), s2(q); f = np.minimum(1, q)/np.maximum(q, 1e-9); N.append((a*f[..., None], q*f))
    r = N[-1][0]/np.maximum(N[-1][1], 1e-9)[..., None]
    for a, q in N[-2::-1]:
        h, l = q.shape; u = np.repeat(np.repeat(r, 2, 0), 2, 1)[:h, :l]; g = np.pad(u, ((1, 1), (1, 1), (0, 0)), 'edge'); u = (g[:-2, 1:-1]+g[2:, 1:-1]+g[1:-1, :-2]+g[1:-1, 2:]+2*u)/6; r = a+u*(1-q)[..., None]
    return r
def por_linha(c, m, d):                              # apaga d: cada linha e refeita com as cores vizinhas da mesma linha, para as faixas (cinto, barra) continuarem
    c, m = c.copy(), m.copy(); ok = m & ~d; q = c.copy(); feito = np.zeros_like(m)
    for y in np.where(d.any(1))[0]:
        v = np.where(ok[y])[0]; a = np.where(d[y])[0]
        if len(v) < 6: continue
        l, r = v[(v < a[0]) & (v > a[0]-14)][-8:], v[(v > a[-1]) & (v < a[-1]+14)][:8]; cl = c[y, l].mean(0) if len(l) > 3 else None; cr = c[y, r].mean(0) if len(r) > 3 else None
        if cl is None and cr is None: continue
        cl = cr if cl is None else cl; cr = cl if cr is None else cr; u = np.linspace(0, 1, len(a))[:, None]; q[y, a] = cl*(1-u)+cr*u; feito[y, a] = True
    s_ = sum(np.roll(q*feito[..., None], k, 0) for k in range(-2, 3)); n = sum(np.roll(feito*1., k, 0) for k in range(-2, 3)); c[feito] = (s_/np.maximum(n, 1)[..., None])[feito]; return c, ok | feito
def redes(F, lo, h):                                 # superficie F = 0 (surface nets); F > 0 dentro
    f = -F; n = np.array(f.shape); nc = n-1; so, ct = np.zeros((*nc, 3)), np.zeros(nc); at = lambda a, o: a[tuple(slice(x, (x-1) or None) for x in o)]; W = f < 0
    for e in range(3):
        for u in (0, 1):
            for v in (0, 1): o = [u, v]; o.insert(e, 0); q = o.copy(); q[e] = 1; A, B = at(f, o), at(f, q); c = (A < 0) != (B < 0); w = np.where(c, A/np.where(c, A-B, 1), 0); P = np.array(o, float)*np.ones((*nc, 3)); P[..., e] += w; so += P*c[..., None]; ct += c
    a_ = ct > 0; idx = np.full(nc, -1); idx[a_] = np.arange(a_.sum()); P = (np.argwhere(a_)+so[a_]/ct[a_][:, None])*h+lo; T = []
    for e in range(3):
        u, v = [(1, 2), (2, 0), (0, 1)][e]; a = np.take(W, range(n[e]-1), e); b = np.take(W, range(1, n[e]), e); c = np.argwhere(a != b); c = c[(c[:, u] > 0) & (c[:, v] > 0) & (c[:, u] < nc[u]) & (c[:, v] < nc[v])]; q = []
        for du, dv in ((1, 1), (0, 1), (0, 0), (1, 0)): k = c.copy(); k[:, u] -= du; k[:, v] -= dv; q.append(idx[tuple(k.T)])
        q = np.stack(q, 1); fo = a[tuple(c.T)]; q[~fo] = q[~fo][:, ::-1]; T += [q[:, [0, 1, 2]], q[:, [0, 2, 3]]]
    T = np.concatenate(T); a, b, c = (P[T[:, i]] for i in range(3)); vol = np.einsum('ij,ij->i', a, np.cross(b, c)).sum(); return P, T if vol > 0 else T[:, ::-1]
def alisado(P, T, l=.5):
    s_, n = np.zeros_like(P), np.zeros(len(P))
    for i, j in ((0, 1), (1, 2), (2, 0), (1, 0), (2, 1), (0, 2)): np.add.at(s_, T[:, i], P[T[:, j]]); np.add.at(n, T[:, i], 1)
    return P*(1-l)+s_/np.maximum(1, n)[:, None]*l
