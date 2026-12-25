"""Objetos de cena dos NPCs, um GLB por objeto em npcs/objetos/. uso: python npcs/objetos.py [nome ...]
Medidas em centimetros, vistas de frente: x para a direita da imagem, y para cima, z para quem olha. Saida em metros, com a frente em -z, como os personagens.
Partes que se mexem sao nos proprios, com a origem no eixo de giro (tampa, capa, capsula, manga da biruta...). Cores e desenhos vao num atlas pintado aqui; a luz ja vem na cor (material sem iluminacao).
"""
import io, json, math, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); V = lambda *a: np.array(a, float); un = lambda v: v/max(1e-9, np.linalg.norm(v)); LUZ = un(V(-.4, .75, .6)); AT = 1024
hexa = lambda h: np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float)
COR = dict(ouro='D9A036', ouro2='B07A22', escuro='3F3B45', preto='2B2830', aco='6E6B75', lamina='9B9AA6', vermelho='C63A34', folha='5F7D34', galho='5A3A28', couro='6B4438', couro2='4E3130', madeira='A05A32', cabo='8A4030', pedra='A8988E', laranja='D2603A', creme='F1E2CA', papel='EBD2A2', branco='F4EEE8', agua='6FA6A8', vidro='F6A81E', luz='FFE45A', rolha='C98A34', amarelo='EFAF2A', roxo='6A3A62', verde='3F6B5A', lata='9A8C80', bronze='B08D5C', cinza='7D6C66', kraft='C9995F', azul='3E4C86', cordao='B5282E')
METAL = {'ouro', 'ouro2', 'aco', 'lamina', 'bronze', 'lata'}; IC = {c: k for k, c in enumerate(COR)}
def rampa(c, u):                     # u de 0 (sombra) a 1 (luz)
    m = hexa(COR[c]) if c in COR else hexa(c); k = c in METAL; e = m*(.42 if k else .56)+V(14, 4, 18)*.6; l = m+(255-m)*(.62 if k else .3); u = np.asarray(u, float)[..., None]; return np.where(u < .55, e+(m-e)*u/.55, m+(l-m)*np.clip((u-.55)/.45, 0, 1)**(2 if k else 1))
def giro(x=0, y=0, z=0):
    x, y, z = map(math.radians, (x, y, z)); c, s = math.cos, math.sin
    return np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]])@np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]])@np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]])
def orelhas(P):                      # triangula um poligono simples
    P = [V(*p) for p in P]; ar = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); I = list(range(len(P))); T = []
    if sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in I) < 0: I.reverse()
    while len(I) > 3:
        for k in range(len(I)):
            a, b, c = I[k-1], I[k], I[(k+1) % len(I)]
            if ar(P[a], P[b], P[c]) > 1e-9 and not any(min(ar(P[a], P[b], P[q]), ar(P[b], P[c], P[q]), ar(P[c], P[a], P[q])) > -1e-9 for q in I if q not in (a, b, c)): break
        T.append((a, b, c)); I.pop(k)
    return T+[tuple(I)]
def curva(P, n):
    P = [V(*p) for p in P]; m = len(P); o = []
    for i in range(m-1):
        a, b = P[i], P[i+1]; ta = (b-P[max(0, i-1)])/2; tb = (P[min(m-1, i+2)]-a)/2
        for k in range(n): t = k/n; o.append((2*t**3-3*t*t+1)*a+(t**3-2*t*t+t)*ta+(3*t*t-2*t**3)*b+(t**3-t*t)*tb)
    return o+[P[-1]]
arco = lambda c, r, a, b, n: [V(c[0]+r*math.cos(math.radians(a+(b-a)*k/n)), c[1]+r*math.sin(math.radians(a+(b-a)*k/n)), c[2]) for k in range(n+1)]

class Obj:
    def __init__(s, nome):
        s.nome = nome; s.nos = {}; s.no('Corpo'); s.T = (np.eye(3), V(0, 0, 0)); s.im = Image.new('RGB', (AT, AT), (128, 128, 128)); s.px = [260, 4, 0]; s.des = {}
        a = np.asarray(s.im).copy(); [a.__setitem__((slice(k*16, k*16+16), slice(0, 256)), rampa(c, np.linspace(0, 1, 256))) for c, k in IC.items()]; s.im = Image.fromarray(a)
    def no(s, nome, eixo=(0, 0, 0), pai=None): s.nos.setdefault(nome, dict(eixo=V(*eixo), pai=pai, T=[])); s.at = nome
    def em(s, t=(0, 0, 0), g=(0, 0, 0)): s.T = (giro(*g), V(*t))
    def desenho(s, nome, w, h, f, volta=False):      # f(d, k): pinta num quadro de w x h unidades; volta = rotulo que da a volta no corpo (recebe a luz pelo angulo)
        k = 3; q = Image.new('RGB', (w*k, h*k)); f(ImageDraw.Draw(q), k); q = q.resize((w, h), 1)
        if volta: a = np.asarray(q).astype(float); t = 2*np.pi*(np.arange(w)+.5)/w; u = np.clip(.5+.5*(np.sin(t)*LUZ[0]+np.cos(t)*LUZ[2])/.75, 0, 1); q = Image.fromarray(np.clip(a*(.62+.5*u)[None, :, None], 0, 255).astype('u1'))
        x, y, l = s.px
        if x+w+4 > AT: x, y, l = 260, y+l+4, 0
        s.im.paste(q, (x, y)); s.des[nome] = (x+.5, y+.5, w-1, h-1); s.px = [x+w+4, y, max(l, h)]
    def poe(s, P, F):                                # F = (indices, cor ou None, uv ou None)
        R, t = s.T; P = np.array([R@V(*p)+t for p in P]); vol = sum(P[a]@np.cross(P[b], P[c]) for (a, b, c), *_ in F); T = [((a, b, c) if vol > 0 else (c, b, a), cor, uv if uv is None or vol > 0 else uv[::-1]) for (a, b, c), cor, uv in F]
        N = []; ch = [tuple(np.round(p, 5)) for p in P]; viz = {}
        for i, (f, *_) in enumerate(T):
            n = np.cross(P[f[1]]-P[f[0]], P[f[2]]-P[f[0]]); N.append(n); [viz.setdefault(ch[q], []).append(i) for q in f]
        for i, (f, cor, uv) in enumerate(T):
            if np.linalg.norm(N[i]) < 1e-9: continue
            u = un(N[i]); ns = [un(sum(N[j] for j in viz[ch[q]] if un(N[j])@u > .72)) for q in f]
            s.nos[s.at]['T'].append((P[list(f)], ns, uv if uv is not None else [(3+250*(.5+.5*float(n@LUZ)), IC[cor]*16+8) for n in ns]))
    def aneis(s, A, cores, fecha=False, des=None):   # liga aneis; des = {trecho: (nome, v0, v1)}
        P = [p for a in A for p in a]; n = max(map(len, A)); F = []; ini = np.cumsum([0]+[len(a) for a in A]); k = len(A)
        for i in range(k if fecha else k-1):
            j = (i+1) % k; a, b = len(A[i]), len(A[j]); c = cores if isinstance(cores, str) else cores[i]; d = (des or {}).get(i)
            for q in range(n):
                r = (q+1) % n; ia, ib, ja, jb = (ini[i]+(q if a > 1 else 0), ini[i]+(r if a > 1 else 0), ini[j]+(q if b > 1 else 0), ini[j]+(r if b > 1 else 0))
                if d: x, y, w, h = s.des[d[0]]; U = lambda t, v: (x+w*t, y+h*v); e = [U(q/n, d[1]), U((q+1)/n, d[1]), U(q/n, d[2]), U((q+1)/n, d[2])]
                for t3, m in (((ia, ib, jb), (0, 1, 3)), ((ia, jb, ja), (0, 3, 2))):
                    if len(set(t3)) == 3: F.append((t3, c, [e[z] for z in m] if d else None))
        s.poe(P, F)
    def torno(s, perfil, cores, n=14, des=None): s.aneis([[(0, y, 0)] if r < 1e-6 else [(r*math.sin(2*math.pi*(k/n)), y, r*math.cos(2*math.pi*(k/n))) for k in range(n)] for r, y in perfil], cores, des=des)      # de cima para baixo; comeca na frente
    def tubo(s, P, r, cor, n=6, fecha=False, ach=1., ref=None):
        P = [V(*p) for p in P]; m = len(P); r = [r]*m if np.isscalar(r) else list(np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(r)), r)); A = []; u = None
        for i, p in enumerate(P):
            t = un(P[(i+1) % m]-P[i-1]) if fecha or 0 < i < m-1 else un(P[1]-P[0]) if i == 0 else un(P[-1]-P[-2]); w = V(*ref) if ref is not None else u if u is not None else (V(0, 0, 1) if abs(t[2]) < .9 else V(0, 1, 0)); u = un(w-t*(w@t)); v = np.cross(t, u); A.append([p+(u*math.cos(a)+v*math.sin(a)*ach)*r[i] for a in [2*math.pi*(k+.5)/n for k in range(n)]])
        s.aneis(A if fecha else [[P[0]]]+A+[[P[-1]]], cor, fecha)
    def aro(s, c, R, r, cor, n=14, m=6, normal=(0, 0, 1)): z = un(V(*normal)); a = un(np.cross(z, V(0, 1, 0) if abs(z[1]) < .9 else V(1, 0, 0))); b = np.cross(z, a); s.tubo([V(*c)+(a*math.cos(t)+b*math.sin(t))*R for t in [2*math.pi*k/n for k in range(n)]], r, cor, m, True)
    def bola(s, c, r, cor, n=8, m=5): r = V(*r) if not np.isscalar(r) else V(r, r, r); c = V(*c); s.aneis([[c+V(0, r[1], 0)]]+[[c+r*V(math.sin(b)*math.sin(a), math.cos(b), math.sin(b)*math.cos(a)) for a in [2*math.pi*k/n for k in range(n)]] for b in [math.pi*j/m for j in range(1, m)]]+[[c-V(0, r[1], 0)]], cor)
    def placa(s, Q, z0, z1, cor, bis=0., des=None, atras=None, caixa=None, lado=None):      # chapa recortada; des/atras = desenho das faces
        Q = [V(*q) for q in Q]; m = len(Q); sg = 1 if sum(Q[i-1][0]*Q[i][1]-Q[i][0]*Q[i-1][1] for i in range(m)) > 0 else -1; T = orelhas(Q); x0, y0, x1, y1 = caixa or (*np.min(Q, 0), *np.max(Q, 0)); I = []
        for i in range(m): a, b = un(Q[i]-Q[i-1]), un(Q[(i+1) % m]-Q[i]); na, nb = V(-a[1], a[0])*sg, V(-b[1], b[0])*sg; I.append(Q[i]+(na+nb)/max(.4, 1+na@nb)*bis)
        cam = [(I, z1), (Q, z1-bis), (Q, z0+bis), (I, z0)] if bis else [(Q, z1), (Q, z0)]; P = [(*q, z) for C, z in cam for q in C]; F = []; k = len(cam)
        def uv(d, t, c, esp): X, Y, w, h = s.des[d]; return [(X+w*((x1-c[i][0]) if esp else (c[i][0]-x0))/(x1-x0), Y+h*(y1-c[i][1])/(y1-y0)) for i in t]
        for t in T: F.append((t, cor, uv(des, t, cam[0][0], 0) if des else None)); r = t[::-1]; F.append((tuple(i+(k-1)*m for i in r), cor, uv(atras, r, cam[-1][0], 1) if atras else None))
        for j in range(k-1):
            for i in range(m): l = (i+1) % m; a, b, c, d = j*m+i, j*m+l, (j+1)*m+l, (j+1)*m+i; F += [((a, d, c) if sg > 0 else (c, d, a), lado or cor, None), ((a, c, b) if sg > 0 else (b, c, a), lado or cor, None)]
        s.poe(P, F)
    def caixa(s, c, t, cor, bis=.15, des=None, atras=None): x, y, z = c; a, b, d = t[0]/2, t[1]/2, t[2]/2; s.placa([(x-a, y-b), (x+a, y-b), (x+a, y+b), (x-a, y+b)], z-d, z+d, cor, bis, des, atras)
    def disco(s, c, r, z0, z1, cor, bis=.1, n=16, des=None, atras=None, ry=None): s.placa([(c[0]+r*math.cos(2*math.pi*k/n), c[1]+(ry or r)*math.sin(2*math.pi*k/n)) for k in range(n)], z0, z1, cor, bis, des, atras)
    def grava(s):
        os.makedirs(AQUI+'/objetos', exist_ok=True); B = bytearray(); bv, ac, malhas = [], [], []; nm = [n for n in s.nos if s.nos[n]['T']]; nos = [dict(name=s.nome, children=[])]; tri = 0
        def acc(a, tipo, comp, alvo, lim=False):
            while len(B) % 4: B.append(0)
            bv.append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes, target=alvo)); B.extend(a.tobytes()); d = dict(bufferView=len(bv)-1, componentType=comp, count=len(a), type=tipo)
            if lim: d.update(min=[float(v) for v in a.min(0)], max=[float(v) for v in a.max(0)])
            ac.append(d); return len(ac)-1
        for k, n in enumerate(nm):
            q = s.nos[n]; pe = s.nos[q['pai']]['eixo'] if q['pai'] else V(0, 0, 0); T = q['T']; tri += len(T); vs, ix, vi = [], [], {}
            for P, N, U in T:
                for p, m, u in zip(P, N, U):
                    e = (*np.round((p-q['eixo'])*[-.01, .01, -.01], 6), *np.round(m*[-1, 1, -1], 3), round(u[0]/AT, 5), round(u[1]/AT, 5)); i = vi.setdefault(e, len(vs))
                    if i == len(vs): vs.append(e)
                    ix.append(i)
            a = np.array(vs, 'f4'); malhas.append(dict(name=n, primitives=[dict(attributes=dict(POSITION=acc(a[:, :3].copy(), 'VEC3', 5126, 34962, True), NORMAL=acc(a[:, 3:6].copy(), 'VEC3', 5126, 34962), TEXCOORD_0=acc(a[:, 6:].copy(), 'VEC2', 5126, 34962)), indices=acc(np.array(ix, 'u4'), 'SCALAR', 5125, 34963), material=0)]))
            nos.append(dict(name=n, mesh=k, translation=[round(float(v), 6) for v in (q['eixo']-pe)*[-.01, .01, -.01]]))
        for k, n in enumerate(nm): nos[nm.index(s.nos[n]['pai'])+1 if s.nos[n]['pai'] else 0].setdefault('children', []).append(k+1)
        b_ = io.BytesIO(); s.im.save(b_, 'PNG', optimize=True)
        while len(B) % 4: B.append(0)
        bv.append(dict(buffer=0, byteOffset=len(B), byteLength=b_.tell())); B.extend(b_.getvalue())
        while len(B) % 4: B.append(0)
        J = dict(asset=dict(version='2.0', generator='npcs/objetos.py'), extensionsUsed=['KHR_materials_unlit'], scene=0, scenes=[dict(nodes=[0])], nodes=nos, meshes=malhas, materials=[dict(name=s.nome, pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=1), extensions={'KHR_materials_unlit': {}})], textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9729, minFilter=9729, wrapS=33071, wrapT=33071)], images=[dict(bufferView=len(bv)-1, mimeType='image/png')], accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(B))])
        j = json.dumps(J, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); open(f'{AQUI}/objetos/{s.nome}.glb', 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x004E4942)+bytes(B))
        X = np.concatenate([P for q in s.nos.values() for P, *_ in q['T']]); print(f"{s.nome:20s} {tri:5d} triangulos  {'x'.join(f'{v:.1f}' for v in np.ptp(X, 0))} cm  {nm}"); return s
    def foto(s, gy=0, gx=12, L=300):
        R = giro(gx)@giro(0, gy); T = [t for q in s.nos.values() for t in q['T']]; P = np.array([t[0] for t in T])@R.T; U = np.array([t[2] for t in T]); a, b = P.reshape(-1, 3).min(0), P.reshape(-1, 3).max(0); k = L*.92/max(b[0]-a[0], b[1]-a[1]); c = (a+b)/2; tx = np.asarray(s.im); im = np.full((L, L, 3), 238, np.uint8); Z = np.full((L, L), -1e9)
        for p, u in zip(P, U):
            q = np.c_[L/2+(p[:, 0]-c[0])*k, L/2-(p[:, 1]-c[1])*k]; e1, e2 = q[1]-q[0], q[2]-q[0]; ar = e1[0]*e2[1]-e1[1]*e2[0]
            if ar >= -1e-9: continue
            xa, ya = np.maximum(0, np.floor(q.min(0))).astype(int); xb, yb = np.minimum(L, np.ceil(q.max(0))+1).astype(int); gx_, gy_ = np.meshgrid(np.arange(xa, xb)+.5-q[0, 0], np.arange(ya, yb)+.5-q[0, 1]); m = (gx_*e2[1]-gy_*e2[0])/ar; n = (e1[0]*gy_-e1[1]*gx_)/ar; z = p[0, 2]*(1-m-n)+p[1, 2]*m+p[2, 2]*n; d = (m >= -1e-6) & (n >= -1e-6) & (m+n <= 1+1e-6) & (z > Z[ya:yb, xa:xb]); w = np.clip((u[0]*(1-m-n)[..., None]+u[1]*m[..., None]+u[2]*n[..., None]).astype(int), 0, AT-1); im[ya:yb, xa:xb][d] = tx[w[..., 1], w[..., 0]][d]; Z[ya:yb, xa:xb][d] = z[d]
        return Image.fromarray(im)

RAIO = [(.12, 1), (-.62, -.12), (-.08, -.12), (-.3, -1), (.62, .22), (.08, .22), (.5, 1)]
rgb = lambda c, f=1.: tuple(int(min(255, v*f)) for v in hexa(COR.get(c, c)))
def pata(d, x, y, r, c): d.ellipse((x-r*.62, y-r*.1, x+r*.62, y+r*.85), c); [d.ellipse((x+a*r-r*.24, y+b*r-r*.32, x+a*r+r*.24, y+b*r+r*.32), c) for a, b in ((-.82, -.15), (-.32, -.65), (.32, -.65), (.82, -.15))]
def grade(d, k, w=240, h=70): d.rectangle((0, 0, w*k, h*k), rgb('ouro')); [d.ellipse(((x+(j % 2)*6-3.4)*k, (j*9+5-3)*k, (x+(j % 2)*6+3.4)*k, (j*9+5+3)*k), rgb('ouro', .36)) for j in range(8) for x in range(0, w+12, 12)]
def onda(o, y, z, k=1.): o.tubo(curva([(-1.9*k, y-.5*k, z-.35), (-.7*k, y-.55*k, z), (.2*k, y+.45*k, z), (.9*k, y+.2*k, z), (.7*k, y-.25*k, z)], 3), [.12*k, .34*k, .36*k, .26*k, .1*k], 'ouro', 5); o.tubo(curva([(.2*k, y-.55*k, z), (1.2*k, y-.4*k, z), (2*k, y+.35*k, z-.35)], 3), [.12*k, .3*k, .08*k], 'ouro', 5)

def microfone_pedestal(o):
    o.desenho('grade', 240, 70, grade, True); o.torno([(0, 2.6), (1.9, 2.6), (2.1, 2.1), (5.4, 1.9), (5.4, 1.4), (6.1, 1.3), (6.1, .2), (5.8, 0), (0, 0)], 'ouro', 18); o.torno([(0, 8.4), (1.15, 8.4), (1.15, 2.4), (0, 2.4)], 'escuro', 10)
    o.torno([(0, 10.6), (1.5, 10.6), (1.8, 10.2), (1.8, 8.4), (1.5, 8), (0, 8)], 'ouro', 12); o.tubo(curva([(-5.6, 17.8, 0), (-5.5, 14, 0), (-3.6, 11, 0), (0, 10, 0), (3.6, 11, 0), (5.5, 14, 0), (5.6, 17.8, 0)], 3), .5, 'ouro', 6)
    for g in (-1, 1): o.em((g*5.4, 17.8, 0), (0, 0, 90)); o.torno([(0, 1), (1.1, .9), (1.25, .3), (1.25, -.3), (1.1, -.9), (0, -1)], 'ouro', 10)
    o.em(); o.no('Capsula', (0, 17.8, 0)); o.torno([(0, 28), (1.6, 27.8), (3.1, 26.8), (3.9, 25), (4.1, 20.1), (4.5, 20), (4.5, 19.4), (4.3, 19.2), (4.3, 16.6), (4.5, 16.4), (4.5, 15.8), (4, 15.6), (3.4, 13.4), (2, 12), (0, 11.6)], ['ouro']*4+['ouro', 'ouro', 'ouro', 'escuro', 'ouro', 'ouro', 'ouro', 'escuro', 'escuro', 'escuro'], 16, {1: ('grade', 0, .15), 2: ('grade', .15, .36), 3: ('grade', .36, 1)}); onda(o, 17.9, 4.5, 1.1)
def microfone_mao(o):
    o.desenho('grade', 240, 70, grade, True); o.torno([(0, 20), (1.6, 19.8), (2.7, 18.8), (3.1, 17.2), (3.1, 14.6), (3.3, 14.5), (3.3, 14), (3.1, 13.8), (2.9, 11.6), (3, 11.4), (2.6, 10.6), (1.9, 10.2), (1.5, 3), (1.75, 2.9), (1.75, .3), (1.5, 0), (0, 0)], ['ouro']*4+['ouro', 'ouro', 'ouro', 'escuro', 'ouro', 'ouro', 'ouro', 'escuro', 'ouro', 'ouro', 'ouro', 'ouro'], 14, {1: ('grade', 0, .2), 2: ('grade', .2, .45), 3: ('grade', .45, 1)}); onda(o, 12.7, 3.15, .75)
def biruta(o):
    o.torno([(0, 9), (7, 9), (8.5, 8.4), (8.5, 4), (24, 4), (25, 3), (25, 0), (0, 0)], 'aco', 16); [(o.em((17*math.cos(a), 4, 17*math.sin(a))), o.torno([(0, 2), (2.2, 1.6), (2.4, -.5), (0, -.5)], 'ouro2', 6)) for a in [math.pi*(k+.5)/3 for k in range(6)]]; o.em()
    o.torno([(0, 232), (4, 232), (4, 40), (5.6, 39), (5.6, 8), (0, 8)], 'aco', 10); o.no('Giro', (0, 236, 0)); o.torno([(0, 244), (3.4, 243), (5.6, 241), (5.6, 231), (3.4, 229), (0, 229)], 'ouro2', 10); o.tubo([(0, 236, 0), (24, 236, 0)], 2.6, 'ouro2', 8)
    o.aro((26, 236, 0), 23, 1.7, 'ouro2', 18, 6, (1, 0, 0)); o.tubo([(24, 214, 0), (24, 258, 0)], 1.2, 'ouro2', 6)
    o.no('Manga', (26, 236, 0), 'Giro'); X = [0, 27, 54, 81, 108, 135]; q = lambda x, d=0: (26+x, 236-x*x*.0024, 22-x*.092-d); anel = lambda x, d: [(q(x)[0]+math.cos(a)*x*.03, q(x)[1]+q(x, d)[2]*math.cos(a), q(x, d)[2]*math.sin(a)) for a in [2*math.pi*k/16 for k in range(16)]]
    A = [anel(x, .4*(i % 2)) for i, x in enumerate(X)]+[anel(x, 1) for x in X[::-1]]; c = ['laranja', 'creme']*3; o.aneis(A, c[:5]+['laranja']+c[:5]+['laranja'], True)
def maca(o):
    o.torno([(0, 6.4), (.7, 6.6), (1.9, 7.3), (3, 7), (3.8, 5.5), (3.75, 4), (3.1, 1.9), (2.1, .4), (1.2, 0), (0, .5)], 'vermelho', 12); o.tubo(curva([(0, 6.3, 0), (.1, 7.6, 0), (.5, 8.8, 0)], 3), [.18, .16, .28], 'galho', 5)
    a = curva([(.3, 7.9, 0), (1.4, 9, .5), (3, 9.1, .8), (4.2, 8.3, .9)], 2); o.tubo(a, [.05, .75, 1.1, .85, .05], 'folha', 6, ach=.16, ref=(0, .8, -.6))
def tenaz(o):
    o.no('Lado_A', (0, 0, 0)); o.no('Lado_B', (0, 0, 0))
    for g, n, z in ((1, 'Lado_A', .32), (-1, 'Lado_B', -.32)):
        o.no(n); m = [(-1.0, 0), (-1.4, 1.6), (-3.6, 3.6), (-4.4, 6.4), (-3.2, 9.6), (-.5, 11.2), (-.3, 10), (-2, 8.4), (-2.6, 6.4), (-1.8, 4.6), (.5, 2.6), (1.3, .4), (1, -1.2), (3.1, -9), (2, -9.4), (-.5, -1.6)]; o.placa([(g*x, y) for x, y in m], z-.6, z+.6, 'aco', .2)
        o.tubo([(g*2.3, -8, z), (g*3.3, -12, z), (g*5, -21, z)], [.85, 1.05, .95], 'cabo', 8); [o.tubo([(g*(x-.1), y+.3, z), (g*(x+.1), y-.3, z)], 1.15, 'couro', 8) for x, y in ((3.2, -12), (3.85, -15), (4.4, -18))]; o.tubo([(g*4.9, -20.5, z), (g*5.3, -22.6, z)], .75, 'aco', 8)
    o.no('Pino'); o.em((0, 0, 0), (90, 0, 0)); o.torno([(0, 1.5), (1, 1.35), (1.2, .9), (1.2, -.9), (1, -1.35), (0, -1.5)], 'aco', 10); o.em()
def placa_pedra(o):
    def f(d, k):
        d.rectangle((0, 0, 999, 1200), rgb('pedra')); r = np.random.default_rng(4); e, c = rgb('pedra', .62), rgb('pedra', 1.18)
        for _ in range(60): x, y, q = r.uniform(0, 300), r.uniform(0, 380), r.uniform(4, 16); d.ellipse(((x-q)*k, (y-q*.5)*k, (x+q)*k, (y+q*.5)*k), rgb('pedra', r.uniform(.94, 1.06)))
        def l(P, w=5): d.line([((x+2)*k, (y+2.5)*k) for x, y in P], c, w*k, 'curve'); d.line([(x*k, y*k) for x, y in P], e, w*k, 'curve')
        A = lambda R, a=180, b=360: [(150+R*math.cos(math.radians(t)), 190+R*math.sin(math.radians(t))) for t in range(a, b+1, 6)]
        l(A(92)); l(A(62)); [l([(150+R*math.cos(math.radians(t)), 190+R*math.sin(math.radians(t))) for R in (62, 92)], 4) for t in range(200, 350, 23)]
        for x in (46, 92, 208, 254): l([(x, 190), (x, 312)])
        for y in (190, 230, 272, 312): l([(46, y), (92, y)]); l([(208, y), (254, y)])
        l([(92, 262), (208, 262)]); l([(92, 312), (208, 312)]); l([(150, 262), (150, 312)], 4); l([(92, 287), (208, 287)], 4); l([(20, 60), (52, 74), (60, 96)], 3); l([(262, 340), (240, 352), (214, 350)], 3); l([(280, 90), (262, 102), (268, 124)], 3)
    o.desenho('entalhe', 300, 380, f); Q = [(-14.5, .6), (-6, 0), (3, .5), (10, 0), (14.6, 1), (15.4, 9), (14.6, 18), (15.2, 27), (14, 36), (10.6, 38.4), (3, 37.8), (-4, 38.6), (-9, 37.4), (-12.6, 34.6), (-14, 27), (-13.4, 19), (-15, 10)]; o.placa(Q, -3.2, 3.2, 'pedra', 1., 'entalhe')
def cinzel(o):
    o.torno([(0, 24), (1.6, 23.8), (2, 23.2), (2, 22), (1.75, 21.8), (1.9, 17), (1.55, 13.4), (1.8, 13.2), (1.8, 11.6), (1.3, 11.2), (0, 11.2)], ['ouro2']*4+['madeira', 'madeira', 'ouro2', 'ouro2', 'ouro2', 'ouro2'], 10); L = [(11.6, .9, .8), (9, .85, .75), (7, 1.7, .6), (1.4, 2.3, .5), (0, 2.4, .06)]; o.aneis([[(0, 11.6, 0)]]+[[(x*a, y, z*b) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, a, b in L]+[[(0, 0, 0)]], 'lamina')
def cronometro(o):
    def f(d, k):
        d.rectangle((0, 0, 999, 999), rgb('creme')); c = 110
        for i in range(60): a = i*math.pi/30; r = 84 if i % 5 else 76; d.line([((c+math.sin(a)*q)*k, (c-math.cos(a)*q)*k) for q in (r, 94)], rgb('preto'), (2 if i % 5 else 5)*k)
        d.ellipse((94*k, 44*k, 126*k, 76*k), None, rgb('ouro2'), 3*k); d.line((110*k, 60*k, 110*k, 48*k), rgb('preto'), 2*k)
    o.desenho('mostrador', 220, 220, f); o.disco((0, 3.4), 3.4, -.75, .75, 'ouro', .3, 20); o.aro((0, 3.4, .75), 3.05, .28, 'ouro', 20); o.disco((0, 3.4), 2.85, .6, .86, 'escuro', 0, 20, 'mostrador')
    o.torno([(0, 8.3), (.75, 8.2), (.8, 7.6), (.45, 7.5), (.45, 6.5), (0, 6.5)], 'ouro', 10); o.em((2.5, 5.9, 0), (0, 0, -45)); o.torno([(0, 1.5), (.6, 1.4), (.6, .8), (.35, .7), (.35, 0), (0, 0)], 'ouro', 8); o.em(); o.aro((0, 9.5, 0), 1.35, .24, 'ouro', 14)
    o.no('Ponteiro', (0, 3.4, .95)); o.em((0, 3.4, .95), (0, 0, -48)); o.placa([(-.16, -.8), (.16, -.8), (.07, 2.3), (-.07, 2.3)], -.04, .04, 'vermelho'); o.disco((0, 0), .32, -.06, .1, 'vermelho', .04, 10); o.em()
    o.no('Tampa', (0, 0, .75)); o.em((0, 0, .8), (90, 0, 0)); o.disco((0, 3.4), 3.4, -.3, .15, 'ouro', .12, 20); o.disco((0, 3.4), 2.9, .1, .2, 'ouro2', 0, 20); o.em()
def contador(o):
    def f(d, k):
        d.rectangle((0, 0, 999, 999), rgb('preto'))
        for i in range(4): x = 6+i*34; d.rectangle((x*k, 6*k, (x+30)*k, 54*k), rgb('escuro', 1.25)); d.ellipse(((x+7)*k, 13*k, (x+23)*k, 47*k), None, rgb('branco'), 5*k)
    o.desenho('digitos', 142, 60, f); Q = lambda r: [(r*math.cos(a), 2.6+r*math.sin(a)) for a in [2*math.pi*(k+.5)/16 for k in range(16)]]
    o.em((0, 0, 0), (0, 90, 0)); o.placa(Q(2.45), -2.3, 2.3, 'couro2', .1); [o.placa(Q(2.7), z-.35, z+.35, 'bronze', .12) for z in (-2.2, 2.2)]; [o.placa(Q(1.9), z-.12, z+.12, 'cinza', .05) for z in (-2.6, 2.6)]; o.em()
    o.caixa((0, 2.9, 2.35), (3.9, 1.9, .7), 'bronze', .18); o.caixa((0, 2.9, 2.68), (3.3, 1.35, .14), 'preto', 0, 'digitos'); o.em((3.2, 2.6, 0), (0, 0, 90)); o.torno([(0, .6), (.95, .6), (1.1, .4), (1.1, -.4), (.95, -.6), (0, -.6)], 'bronze', 12); o.em()
    o.tubo(curva([(1.1, 5, -.4), (1.1, 6.6, -.4), (1.1, 8.6, -.4), (1.9, 9.4, -.4), (2.7, 8.6, -.4), (2.5, 6.8, -.4), (1.6, 5.9, -.4)], 2), .75, 'couro2', 6, ach=.2, ref=(0, 0, 1)); o.aro((1.7, 6.7, -.4), .95, .17, 'ouro', 12); o.no('Botao', (-.9, 5.2, 0)); o.torno([(0, 0)], 'bronze') if 0 else None; o.em((-.9, 5.2, 0)); o.torno([(0, 2.2), (.8, 2.05), (1, 1.7), (.8, 1.4), (.35, 1.2), (.35, -.2), (0, -.2)], 'bronze', 10); o.em()
def fone(o, arco_, clip, concha, almof, selo, forma, haste):
    o.tubo(arco((0, 9, 0), 8.6, 188, -8, 14), 1.35, arco_, 6, ach=.32, ref=(0, 0, 1))
    for g in (-1, 1):
        o.em((g*8.5, 8.6, 0)); o.caixa((0, 0, 0), (1.4, 2.6, 3), clip, .3); o.caixa((0, -2, 0), (.8, 2.4, 1.4), clip, .15); o.em((g*7.9, 3.6, 0), (0, g*90, 0))
        o.disco((0, 0), 3.7, .2, 1.5, concha, .4, 16, ry=4.1); o.disco((0, 0), 3.4, -1.5, .3, almof, .5, 14, ry=3.8); o.disco((0, 0), 2.5, 1.4, 1.75, almof if concha != 'creme' else 'creme', .12, 14, ry=2.8); o.placa([(x*1.7, y*1.9) for x, y in forma], 1.7, 1.95, selo, .05)
    o.em(); o.no('Haste', (8.6, 1.4, 0)); o.tubo(curva([(8.7, 1.2, .6), (8.6, -1.4, 3), (7, -2.8, 6.6), (4.4, -3.2, 9.2)], 3), .28, haste, 5); o.bola((3.6, -3.2, 9.8), (1.3, .95, .95), 'preto', 8, 5)
def fone_voltrix(o): fone(o, 'escuro', 'amarelo', 'amarelo', 'escuro', 'amarelo', RAIO, 'escuro')
def fone_locutor(o): fone(o, 'verde', 'creme', 'creme', 'escuro', 'amarelo', [(0, 1), (-.62, 0), (0, -1), (.62, 0)], 'creme')
def radio(o):
    def f(d, k): d.rectangle((0, 0, 999, 999), rgb('escuro')); [d.rounded_rectangle((14*k, y*k, 106*k, (y+7)*k), 3*k, rgb('preto', .7)) for y in range(20, 90, 14)]; d.rounded_rectangle((36*k, 112*k, 84*k, 136*k), 4*k, rgb('amarelo')); [d.rounded_rectangle((x*k, 156*k, (x+22)*k, 172*k), 3*k, rgb('preto', .7)) for x in (18, 49, 80)]
    o.desenho('frente', 120, 200, f); o.placa([(-3, .6), (-2.4, 0), (2.4, 0), (3, .6), (3, 10.6), (2.4, 11.4), (-2.4, 11.4), (-3, 10.6)], -1.7, 1.7, 'escuro', .3, 'frente'); o.tubo([(1.9, 11, -.4), (1.9, 13, -.4), (1.95, 19, -.4)], [.6, .45, .32], 'preto', 7); o.tubo([(1.95, 18.4, -.4), (1.95, 19.8, -.4)], .42, 'escuro', 7)
    o.em((-1.6, 11.2, -.2)); o.torno([(0, 1.6), (.8, 1.5), (.9, 0), (0, 0)], 'preto', 8); o.em(); o.caixa((3.1, 7.6, 0), (.6, 2, 1.6), 'amarelo', .15); o.caixa((0, 6, -1.9), (2, 6, .5), 'preto', .15)
    B = curva([(3, 6.2, 0), (4.6, 6.4, 0), (5, 3.6, 0), (4.4, .4, 0), (2.8, -.7, 0), (2.4, .1, 0)], 14); P = []
    for i, b in enumerate(B): t = un(B[min(i+1, len(B)-1)]-B[max(i-1, 0)]); n = V(-t[1], t[0], 0); a = i*math.pi*2/6; r = .55*min(1, i/6, (len(B)-1-i)/6); P.append(b+n*math.cos(a)*r+V(0, 0, 1)*math.sin(a)*r)
    o.tubo(P, .2, 'preto', 4)
def jarra(o):
    def f(d, k):
        W, H = 480, 210; d.rectangle((0, 0, W*k, H*k), rgb('creme')); a = rgb('azul')
        for y, h in ((14, 5), (24, 3), (158, 26)): d.rectangle((0, y*k, W*k, (y+h)*k), a)
        for i in range(4):
            c = i*120; gota = lambda x, y, l, w, g: d.polygon([((x+math.cos(g)*u*l-math.sin(g)*v)*k, (y+math.sin(g)*u*l+math.cos(g)*v)*k) for u, v in [(t/8, w*math.sin(math.pi*(t/8)**.8)) for t in range(9)]+[(t/8, -w*math.sin(math.pi*(t/8)**.8)) for t in range(8, -1, -1)]], a)
            for e in (0, W): [gota(c+e, 140, l, w, math.radians(g)) for l, w, g in ((90, 17, -90), (58, 13, -138), (58, 13, -42))]; [d.arc(((c+e+s_*34-24)*k, 104*k, (c+e+s_*34+24)*k, 152*k), 0, 360, a, 4*k) for s_ in (-1, 1)]
            [d.ellipse(((c+60-5)*k, (y-5)*k, (c+65)*k, (y+5)*k), a) for y in (60, 78)]
    o.desenho('flores', 480, 210, f, True); n = 18; pf = [(5.1, 27), (4.3, 25.4), (3.5, 22.4), (3.7, 19.6), (5.4, 15.6), (6.6, 11.4), (6.3, 7.8), (4.6, 4.4), (3, 2.8), (3.6, 2.4), (4.3, 1.2), (4.3, 0), (0, 0)]; de = [(4.7, 27), (3.8, 25.2), (3, 23), (0, 23)]
    def anel(r, y): return [(0, y, 0)] if r < 1e-6 else [((r+max(0, y-22)*.62*max(0, math.cos(a+math.pi/2))**6)*math.sin(a), y+max(0, y-24)*.5*max(0, math.cos(a+math.pi/2))**5, r*math.cos(a)) for a in [2*math.pi*k/n for k in range(n)]]
    A = [anel(*p) for p in de[::-1]]+[anel(*p) for p in pf]; c = ['agua', 'creme', 'creme', 'ouro2']+['creme']*7+['ouro2']*5; o.aneis(A, c, des={i+4: ('flores', a, b) for i, (a, b) in enumerate(zip([0, .02, .08, .17, .33, .55, .75], [.02, .08, .17, .33, .55, .75, 1]))})
    o.tubo(curva([(4.4, 25.6, 0), (7.4, 28, 0), (10.4, 25.6, 0), (10, 20.6, 0), (7.6, 17.4, 0), (5.4, 16, 0)], 4), [.75, .95, .85, .7], 'creme', 7); o.aro((8.3, 27.4, 0), .7, .35, 'ouro2', 8, 5, (1, .1, 0))
def livro(o):
    def f(d, k):
        W, H = 200, 270; d.rectangle((0, 0, W*k, H*k), rgb('couro')); g = rgb('ouro'); d.rounded_rectangle((14*k, 14*k, (W-14)*k, (H-14)*k), 8*k, None, g, 3*k)
        for x, sx in ((0, 1), (W, -1)):
            for y, sy in ((0, 1), (H, -1)): d.polygon([(x*k, y*k), ((x+sx*34)*k, y*k), (x*k, (y+sy*34)*k)], g); d.arc(((x+sx*30-16)*k, (y+sy*30-16)*k, (x+sx*30+16)*k, (y+sy*30+16)*k), 0, 360, g, 3*k)
        [d.ellipse(((100+a*26-20)*k, 62*k, (100+a*26+20)*k, 92*k), None, g, 7*k) for a in (-1, 1)]; d.line([(100*k, 78*k), (90*k, 118*k)], g, 7*k); d.line([(100*k, 78*k), (112*k, 118*k)], g, 7*k); d.ellipse((92*k, 70*k, 108*k, 86*k), g)
    def fo(d, k): d.rectangle((0, 0, 999, 999), rgb('papel', 1.05)); [d.line((14*k, y*k, 116*k, y*k), rgb('papel', .72), 2*k) for y in range(24, 160, 12)]; d.line((66*k, 14*k, 66*k, 160*k), rgb('papel', .72), 2*k)
    o.desenho('capa', 200, 270, f); o.desenho('folha', 130, 176, fo); o.caixa((0, 11.5, -2.35), (17, 23, .7), 'couro', .15); o.placa([(-8.9, .1), (-8.1, .1), (-8.1, 22.9), (-8.9, 22.9)], -2.4, 2.3, 'couro2', .2); [o.placa([(-9.1, y), (-8.2, y), (-8.2, y+.9), (-9.1, y+.9)], -2.5, 2.4, 'couro', .15) for y in (3, 11, 19)]
    o.caixa((-.1, 11.5, -.1), (15.8, 21.6, 3.9), 'papel', .05, 'folha'); o.tubo(curva([(-3, 1, .4), (-3.3, -2, .6), (-3, -5, .4)], 3), .8, 'roxo', 4, ach=.12, ref=(1, 0, 0)); o.placa([(-3, -4.4), (-2, -6), (-3, -7.6), (-4, -6)], .15, .65, 'ouro', .15)
    o.no('Capa', (-8.4, 11.5, 2.1)); o.caixa((0, 11.5, 2.3), (17, 23, .7), 'couro', .15, 'capa'); o.no('Fecho', (8.6, 11.5, -2.3)); o.placa([(8.2, 9.6), (9.1, 9.6), (9.1, 13.4), (8.2, 13.4)], -2.7, 2.9, 'couro2', .15); o.placa([(9, 9.6), (9, 13.4), (4.4, 13.2), (3.3, 11.5), (4.4, 9.8)], 2.6, 3.1, 'couro2', .15); o.disco((5.2, 11.5), 1.1, 3, 3.5, 'ouro', .25, 12)
def chave(o):
    o.torno([(0, 13), (.55, 13), (.55, 1), (.7, .8), (.7, 0), (0, 0)], 'ouro2', 8); [(o.em((0, y, 0)), o.torno([(0, .7), (.7, .7), (1, .45), (1, -.45), (.7, -.7), (0, -.7)], 'ouro2', 10)) for y in (11.6, 13.4, 5.6)]; o.em(); o.tubo([(0, 13.8, 0), (0, 16.4, 0), (0, 17.6, 0)], [.7, .6, .45], 'ouro2', 8)
    for x, y in ((-1.75, 16.2), (1.75, 16.2), (0, 18.6)): o.aro((x, y, 0), 1.35, .42, 'ouro2', 12)
    o.placa([(.3, .9), (3.4, .9), (3.4, 2), (2.3, 2), (2.3, 2.7), (3.4, 2.7), (3.4, 4), (.3, 4)], -.35, .35, 'ouro2', .1); o.no('Argola', (0, 20.2, 0)); o.aro((0, 21.7, 0), 1.6, .32, 'ouro2', 14, 6, (.5, 0, 1))
def lanterna(o):
    o.torno([(0, 14.6), (2.6, 14.6), (2.9, 14.2), (2.9, 13.4), (2.6, 13), (2, 12.9), (2, 11.6), (2.3, 11.4), (2.3, 10.6), (1.9, 10.5), (2, 9.8), (3.6, 8.9), (4.7, 7.2), (5, 5.4), (4.5, 3.4), (3.3, 1.9), (3.6, 1.8), (3.6, 1), (3.3, .8), (3.3, 0), (0, 0)], ['rolha']*6+['ouro']*3+['vidro']*6+['ouro']*3+['madeira']*2, 16)
    for g in (0, 180): o.em((0, 5.5, 0), (0, g, 0)); o.placa([(x*2.5, y*3) for x, y in RAIO], 4.6, 5.25, 'luz', .12)
    o.em(); [o.bola(p, r, 'luz', 5, 3) for p, r in (((-3.6, 8, 2.4), .35), ((3.5, 3.8, 3), .3), ((3.4, 7.8, 2.8), .4), ((-3.8, 4, 2.4), .28))]
def apito(o):
    o.disco((0, 2), 2, -1.15, 1.15, 'ouro', .25, 18); o.placa([(.4, 3.98), (-6, 3.6), (-6, 1.7), (-1.4, 1.4)], -1.05, 1.05, 'ouro', .2); o.caixa((-2.2, 3.75, 0), (1.3, .6, 1.5), 'ouro2', .05); o.bola((-.4, 3.5, 0), .75, 'ouro', 8, 5); o.caixa((-6, 2.65, 0), (.12, .9, 1.4), 'preto', 0); o.tubo([(1, 3.6, 0), (1.5, 4.5, 0)], .4, 'ouro', 6); o.no('Argola', (1.6, 4.7, 0)); o.aro((1.9, 5.3, 0), .8, .2, 'ouro', 10, 5); o.no('Cordao', (1.9, 6, 0)); o.tubo(curva([(-1.6, 12, 0), (0, 7.6, 0), (1.9, 5.9, 0), (3.6, 7.8, 0), (5.2, 12, 0)], 4), .32, 'cordao', 6)
def embrulhos(o):
    for n, (x, y, z), (a, b, c), cor, fi, g in (('Grande', (0, 0, 0), (24, 11, 17), 'kraft', 'cordao', 4), ('Medio', (-1.5, 11, .5), (16, 8, 13), 'papel', 'verde', -12), ('Pequeno', (1, 19, 0), (10, 6, 9), 'kraft', 'amarelo', 20)):
        o.no(n, (x, y, z)); o.em((x, y+b/2, z), (0, g, 0)); o.caixa((0, 0, 0), (a, b, c), cor, .6); o.caixa((-a*.12, 0, 0), (a*.09, b+.3, c+.3), fi, .1); o.caixa((0, 0, 0), (a+.3, b+.3, c*.12), fi, .1)
        for s_ in (-1, 1): o.tubo(curva([(-a*.12, b/2+.2, 0), (-a*.12+s_*b*.3, b/2+b*.3, 0), (-a*.12+s_*b*.48, b/2+b*.12, 0), (-a*.12, b/2+.2, 0)], 3), b*.1, fi, 5, ach=.35, ref=(0, 0, 1))
    o.em()
def fichas(o):
    def f(d, k): d.rectangle((0, 0, 999, 999), rgb('branco')); d.line((16*k, 28*k, 134*k, 28*k), rgb('vermelho'), 3*k); [d.line((16*k, y*k, 134*k, y*k), rgb('branco', .82), 2*k) for y in range(44, 95, 13)]
    o.desenho('ficha', 150, 105, f)
    for i, (x, y, g) in enumerate(((0, 0, 0), (.6, -.2, -5), (1.1, -.5, -10))): o.no(f'Ficha_{i+1}', (x, y+5, -i*.12)); o.em((x, y+5, -i*.12), (0, 0, g)); o.caixa((0, 0, 0), (14, 9.6, .08), 'branco', 0, 'ficha')
    o.em()
def borda_(w, h, n, m):               # contorno picotado, anti-horario a partir do canto de baixo a esquerda
    P = []; q = lambda a, b, k, nx, ny: [(a[0]+(b[0]-a[0])*(i+u)/k+nx*r, a[1]+(b[1]-a[1])*(i+u)/k+ny*r) for i in range(k) for u, r in ((.0, 0), (.3, 0), (.5, .35), (.7, 0))]; return q((0, 0), (w, 0), n, 0, 1)+q((w, 0), (w, h), m, -1, 0)+q((w, h), (0, h), n, 0, -1)+q((0, h), (0, 0), m, 1, 0)
def ingresso_marta(o):
    def f(d, k):
        W, H = 320, 180; r = rgb('9E3E36'); d.rectangle((0, 0, W*k, H*k), rgb('papel', .97)); d.rounded_rectangle((16*k, 16*k, (W-16)*k, (H-16)*k), 14*k, None, r, 8*k); d.polygon([(x*k, y*k) for x, y in ((92, 92), (228, 92), (218, 142), (102, 142))], r); d.ellipse((92*k, 76*k, 228*k, 108*k), r); d.ellipse((108*k, 82*k, 212*k, 101*k), rgb('papel'))
        [d.rounded_rectangle((x*k, 114*k, (x+11)*k, 143*k), 5*k, rgb('papel')) for x in (112, 134, 155, 176, 198)]; [(d.line((x*k, 84*k, x*k, 40*k), r, 3*k), d.polygon([(x*k, 40*k), ((x+24)*k, 49*k), (x*k, 58*k)], r)) for x in (122, 188)]
        for x, g in ((54, 1), (266, -1)): d.arc(((x-20)*k, 40*k, (x+20)*k, 142*k), 90 if g > 0 else -90, 270 if g > 0 else 90, rgb('C08A3E'), 4*k); [d.ellipse(((x-g*(18-abs(j-3)*3)-8)*k, (52+j*13-4)*k, (x-g*(18-abs(j-3)*3)+8)*k, (52+j*13+4)*k), rgb('C08A3E')) for j in range(7)]
    o.desenho('arena', 320, 180, f); W, H = 16, 9; B = borda_(W, H, 9, 5); R = [(8.6, 0), (8.2, 1.3), (8.9, 2.4), (8.1, 3.7), (8.8, 4.9), (7.9, 6.1), (8.5, 7.4), (7.7, 9)]; ba, di, ci = [p for p in B if p[1] <= .36], [p for p in B if p[0] > 15.5 and .36 < p[1] < 8.6], None
    n = len(B); inf = B[:36]; dr = B[36:56]; sup = B[56:92]; es = B[92:]
    A = [p for p in inf if p[0] < 8.3]+R+[p for p in sup if p[0] < 7.5]+es; C = [p for p in inf if p[0] > 8.9]+dr+[p for p in sup if p[0] > 8]+R[::-1]
    o.no('Metade_A', (4, 4.5, 0)); o.em((-.5, 0, 0), (0, 0, 0)); o.placa(A, -.05, .05, 'papel', 0, 'arena', caixa=(0, 0, W, H)); o.no('Metade_B', (13, 5, 0)); o.em((1.1, .9, 0), (0, 0, -5)); o.placa(C, -.05, .05, 'papel', 0, 'arena', caixa=(0, 0, W, H)); o.em()
def ingresso_filha(o):
    def f(d, k): r = rgb('A5522E'); d.rectangle((0, 0, 999, 999), rgb('papel')); d.rounded_rectangle((14*k, 14*k, 186*k, 96*k), 10*k, None, r, 4*k); pata(d, 100*k, 54*k, 26*k, r)
    o.desenho('pata', 200, 110, f); o.placa(borda_(11, 6, 7, 4), -.05, .05, 'papel', 0, 'pata', 'pata')
def caneca(o):
    o.torno([(0, 6.6), (3.5, 6.6), (3.6, 8), (3.9, 8.3), (4.2, 8.2), (4.2, 7.7), (3.95, 7.5), (3.7, .9), (3.4, .2), (3, 0), (0, 0)], ['agua']+['lata']*9, 18); o.tubo(curva([(-3.7, 6.8, 0), (-5.6, 6.9, 0), (-6.6, 5, 0), (-5.8, 2.7, 0), (-3.6, 2.1, 0)], 4), .55, 'lata', 7)
    for x, y, r in ((0, 3.3, 1.), (-1.15, 4.4, .42), (-.42, 5.1, .45), (.42, 5.1, .45), (1.15, 4.4, .42)): o.em((x, y, math.sqrt(3.82**2-x*x)-.05), (0, math.degrees(math.asin(x/3.82)), 0)); o.disco((0, 0), r, -.35, .12, 'ouro', .06, 8, ry=r*(.8 if r > .9 else 1.2))
    o.em()
LISTA = [microfone_pedestal, microfone_mao, biruta, maca, tenaz, placa_pedra, cinzel, cronometro, contador, fone_voltrix, radio, jarra, livro, chave, lanterna, apito, embrulhos, fichas, fone_locutor, ingresso_marta, caneca, ingresso_filha]
if __name__ == '__main__':
    q = [f for f in LISTA if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]; F = []
    for f in q: o = Obj(f.__name__); f(o); o.grava(); p = Image.new('RGB', (400, 200)); p.paste(o.foto(-20, 14, 200), (0, 0)); p.paste(o.foto(150, 14, 200), (200, 0)); ImageDraw.Draw(p).text((4, 2), f.__name__, (120, 60, 60)); F.append(p)
    c = min(5, len(F)); im = Image.new('RGB', (400*c, 200*math.ceil(len(F)/c)), (238, 238, 238)); [im.paste(p, (k % c*400, k//c*200)) for k, p in enumerate(F)]; im.save(AQUI+('/provas/objetos.png' if len(q) == len(LISTA) else '/provas/objetos_parte.png'))
