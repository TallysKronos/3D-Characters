"""Oficina dos acessorios: pecas soltas (.glb) que o jogo prende num osso do tamer, sem ajuste. So precisa de numpy e Pillow.
Medidas em unidades do desenho (1 = 10 cm): x = esquerda da personagem, y = costas, z = cima. Na cabeca, z = 0 e a linha dos olhos."""
import json, struct, math, io, numpy as np
from PIL import Image, ImageDraw
v3 = lambda *a: np.array(a, float); un = lambda v: np.array(v, float)/max(1e-9, np.linalg.norm(v)); rd = math.radians; sen = lambda g: math.sin(rd(g)); cos = lambda g: math.cos(rd(g))
class Corpo:                    # le o .vrm: malhas, ossos e raios contra a superficie
    def __init__(s, arq):
        s.nome = arq.replace('\\', '/').split('/')[-1].split('_')[0]; b = open(arq, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20+n]); B = b[28+n:]; N = g['nodes']; pai = {c: i for i, x in enumerate(N) for c in x.get('children', [])}
        def acc(i): a = g['accessors'][i]; bv = g['bufferViews'][a['bufferView']]; t = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]; k = {'SCALAR': 1, 'VEC3': 3}[a['type']]; o = bv.get('byteOffset', 0)+a.get('byteOffset', 0); st = bv.get('byteStride') or np.dtype(t).itemsize*k; return np.ndarray((a['count'], k), t, B, o, (st, np.dtype(t).itemsize)).copy()
        s.T = {}
        for x in N:
            if 'mesh' in x: s.T[x['name']] = np.concatenate([s.de(acc(p['attributes']['POSITION']))[acc(p['indices']).astype(int).ravel()].reshape(-1, 3, 3) for p in g['meshes'][x['mesh']]['primitives'] if 'Traco' not in g['materials'][p['material']]['name']])
        def pos(i):
            p = v3(0, 0, 0)
            while i is not None: p = p+N[i].get('translation', [0, 0, 0]); i = pai.get(i)
            return s.de(p[None])[0]
        s.osso = {x['bone']: pos(x['node']) for x in g['extensions']['VRM']['humanoid']['humanBones']}; s.z0 = s.T['Face'][:, :, 2].min()+g['asset']['extras']['queixo']; s.corpo = np.concatenate([s.T['Corpo'], s.T['Roupa']]); s.cab = np.concatenate([s.T['Face'], s.T['Cabelo']])-[0, 0, s.z0]
    de = staticmethod(lambda p: np.c_[-p[:, 0], p[:, 2], p[:, 1]]*10.)
    def raio(s, o, d, tris=None):       # distancia ate a superficie mais afastada no rumo d
        T = s.corpo if tris is None else tris; o, d = np.array(o, float), un(d); e1, e2 = T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]; h = np.cross(d, e2); a = (e1*h).sum(1); a = np.where(abs(a) < 1e-9, 1e-9, a); q = o-T[:, 0]; u = (q*h).sum(1)/a; w = np.cross(q, e1); v = (w@d)/a; t = (e2*w).sum(1)/a; m = (u >= -1e-6) & (v >= -1e-6) & (u+v <= 1+1e-6) & (t > 0); return t[m].max() if m.any() else 0.
    def sobe(s, q, d, xm=.55):          # no ombro, a peca passa por cima da roupa
        q = np.array(q, float); h = max(s.raio((q[0]+x, q[1]+y, q[2]-1.5), (0, 0, 1)) for x in (-.12, .12) for y in (-.12, .12))+q[2]-1.5+d; q[2] = max(q[2], h) if abs(q[0]) > xm and h < q[2]+1.2 else q[2]; return q
    def volta(s, z, az, d, lim=2.1, yc=0.):     # ponto em volta do tronco na altura z (az 0 = frente, + = esquerda dela), d para fora
        T = s.corpo[np.abs(s.corpo[:, :, 0]).max(1) < lim]; r = v3(sen(az), -cos(az), 0); return v3(0, yc, z)+r*(s.raio((0, yc, z), r, T)+d)
class Peca:
    def __init__(s, nome, osso, cores, area=None): s.nome, s.osso, s.cor, s.area, s.des, s.F = nome, osso, {**cores}, area, [], []; s.cor.setdefault('ouro', 'F2B33D'); s.cor.setdefault('traco', '2A1F33')
    def face(s, pts, cor, fora, pn=None, tom=None):     # fora: ponto de dentro da peca, ou ('v', direcao)
        P = [np.array(p, float) for p in pts]; P = [p for i, p in enumerate(P) if np.linalg.norm(p-P[i-1]) > 1e-4]
        if len(P) < 3: return
        n = sum(np.cross(P[i]-P[0], P[i+1]-P[0]) for i in range(1, len(P)-1)); r = np.array(fora[1], float) if isinstance(fora, tuple) and isinstance(fora[0], str) else np.mean(P, 0)-np.array(fora, float)
        if np.linalg.norm(n) < 1e-8: return
        if n@r < 0: P = P[::-1]
        s.F.append((P, cor, [(q[0], q[2]) for q in P] if pn else None, tom))        # o desenho e preso no ponto de origem: a peca pode mudar de lugar depois
    def malha(s, aneis, cor, volta=True, dentro=None, pn=None, vira=False):
        for b, (A, B) in enumerate(zip(aneis, aneis[1:])):
            n = max(len(A), len(B)); c0 = np.mean(list(A)+list(B), 0) if dentro is None else np.array(dentro, float)
            for k in range(n if volta else n-1):
                l = (k+1) % n; f = [A[0], B[l], B[k]] if len(A) == 1 else [A[k], A[l], B[0]] if len(B) == 1 else [A[k], A[l], B[l], B[k]]; c = cor(b, k) if callable(cor) else cor[b] if isinstance(cor, (list, tuple)) else cor
                if c is not None: s.face(f, c, ('v', c0-np.mean(f, 0)) if vira else c0, pn(b, k) if callable(pn) else pn)
    def corda(s, cam, r, cor, n=5, achata=1., fim=True):        # tubo por um caminho; r numero ou lista
        C = [np.array(p, float) for p in cam]; r = [r]*len(C) if not hasattr(r, '__len__') else r; an = []; h = None
        for i, p in enumerate(C):
            t = un(C[min(i+1, len(C)-1)]-C[max(i-1, 0)]); h = un(np.cross(t, [0, 0, 1.] if abs(t[2]) < .85 else [0, 1., 0])) if h is None else un(h-t*(h@t)); q = np.cross(t, h); an.append([p+(h*math.cos(2*math.pi*(k+.5)/n)+q*math.sin(2*math.pi*(k+.5)/n)*achata)*r[i] for k in range(n)] if r[i] > 1e-3 else [p])
        for i in range(len(an)-1): s.malha(an[i:i+2], (lambda b, k, i=i: cor[i % len(cor)]) if isinstance(cor, (list, tuple)) else cor)
        if fim: [s.face(an[i], cor[0] if isinstance(cor, (list, tuple)) else cor, ('v', C[i]-C[j])) for i, j in ((0, 1), (-1, -2)) if len(an[i]) > 2]
    def anel(s, cam, r, cor, n=5, achata=1.):   # tubo fechado; achata = altura/largura da secao
        C = np.array(cam, float); m = len(C); ct = C.mean(0); an = []
        for i in range(m): t = un(C[(i+1) % m]-C[i-1]); e = C[i]-ct; e = un(e-t*(e@t)); q = np.cross(t, e); an.append([C[i]+(e*math.cos(2*math.pi*(k+.5)/n)+q*math.sin(2*math.pi*(k+.5)/n)*achata)*(r[i] if hasattr(r, '__len__') else r) for k in range(n)])
        for i in range(m): s.malha([an[i], an[(i+1) % m]], cor(i) if callable(cor) else cor)
    def bola(s, c, r, cor, n=6, m=3, esc=(1, 1, 1)):
        c, e = np.array(c, float), np.array(esc, float)*r; an = [[c+e*[0, 0, 1]]]+[[c+e*[sen(180*j/m)*cos(360*k/n+30*j), sen(180*j/m)*sen(360*k/n+30*j), cos(180*j/m)] for k in range(n)] for j in range(1, m)]+[[c-e*[0, 0, 1]]]; s.malha(an, cor, dentro=c)
    def guizo(s, c, r): c = np.array(c, float); s.bola(c, r, 'ouro', 8, 4); s.face([c+[x*r, -r*1.02, z*r] for x, z in ((-.12, -.75), (.12, -.75), (.12, -.2), (-.12, -.2))], 'traco', ('v', (0, -1, -.3)))
    def pano(s, cont, nerv, cor, verso, nv, esp=.05, cores=None):    # folha, vela ou orelha: contorno dobrado sobre uma nervura; frente e verso
        nv = un(nv)*esp/2; m = len(cont); P = [np.array(p, float) for p in cont]; c = np.array(nerv, float)
        for i in range(m): k = cores[i] if cores else cor; s.face([P[i]+nv, P[(i+1) % m]+nv, c+nv], k, ('v', nv), tom=i % 2 if not cores else None); s.face([P[i]-nv, P[(i+1) % m]-nv, c-nv], verso, ('v', -nv), tom=1)
    def fita(s, cam, larg, lado, cor, verso, ponta=None):       # rabiola: faixa dobrada
        L = np.array(lado, float); w = larg if hasattr(larg, '__len__') else [larg]*len(cam); A = [(np.array(p, float)-L*q/2, np.array(p, float)+L*q/2) for p, q in zip(cam, w)]
        for i in range(len(A)-1):
            f = [A[i][0], A[i][1], A[i+1][1], A[i+1][0]]; n = un(np.cross(f[1]-f[0], f[2]-f[0])); n = -n if n[1] > 0 else n; c = cor[i % len(cor)] if isinstance(cor, (list, tuple)) else cor; s.face([p+n*.015 for p in f], c, ('v', n), tom=i % 2); s.face([p-n*.015 for p in f], verso, ('v', -n), tom=1)
    def laco(s, c, tam, cor, nv=(0, -1, 0), pontas=True, lado=(1, 0, 0)):
        c, u, n = np.array(c, float), un(lado), un(nv); w = np.cross(u, n)
        for g in (1, -1): s.pano([c, c+(u*g+w*.42)*tam, c+(u*g*1.05-w*.42)*tam], c+u*g*tam*.7+n*tam*.18, cor, cor, n, .06*tam)
        s.bola(c+n*tam*.1, tam*.24, cor, 5, 2)
        if pontas: q = w if w[2] < 0 else -w; [s.fita([c, c+(u*g*.35+q*.8)*tam, c+(u*g*.5+q*1.5)*tam], [tam*.2, tam*.4, tam*.5], u, cor, cor) for g in (1, -1)]
    # desenho da frente (projetado em x, z): 'p' poligono, 'e' elipse, 'l' linha; espelha sozinho
    def poli(s, pts, cor, esp=True): s.des += [('p', pts, cor)]+([('p', [(-x, z) for x, z in pts], cor)] if esp else [])
    def elip(s, x, z, a, b, cor, esp=True): s.poli([(x+a*cos(t), z+b*sen(t)) for t in range(0, 360, 20)], cor, esp)
    def linha(s, pts, e, cor='traco', esp=True): s.des += [('l', pts, cor, e)]+([('l', [(-x, z) for x, z in pts], cor, e)] if esp else [])
    def olho(s, x, z, a, b, iris, bravo=0., esp=True, branco=None):
        for g in ((1, -1) if esp else (1,)):
            f = lambda k, dx=0, dz=0: [(g*(x+dx+a*k*cos(t)), z+dz+b*k*max(-1, min(sen(t), .75-bravo*(1-.9*cos(t)) if bravo else 1))) for t in range(0, 360, 15)]; s.poli(f(1.22), 'traco', False)
            if branco: s.poli(f(1.), branco, False)
            s.poli(f(.92 if not branco else .8), iris, False); s.poli([(g*x+a*.42*cos(t), z-.05*b+b*.55*sen(t)) for t in range(0, 360, 30)], 'traco', False); s.poli([(g*x+a*.32+a*.2*cos(t), z+b*.3+b*.2*sen(t)) for t in range(0, 360, 45)], 'luz', False)
    def grava(s, arq, origem, C=None):
        s.cor.setdefault('luz', 'FFFFFF'); nm = list(s.cor); assert len(nm) <= 16, (s.nome, len(nm)); hexa = lambda h, t=1.: tuple(int(int(h[i:i+2], 16)*t) for i in (0, 2, 4)); TX = 512; im = Image.new('RGB', (TX*2, TX*2)); dr = ImageDraw.Draw(im); TOM = (1., .86, .72)
        if s.area:              # o desenho ocupa o resto da folha
            a, b, c, d = s.area; H = TX*2-100; q = lambda p: ((p[0]-a)/(b-a)*(TX*2-1), 100+(d-p[1])/(d-c)*(H-1)); dr.rectangle([0, 100, TX*2, TX*2], fill=hexa(s.cor[nm[0]]))
            for t in s.des: dr.polygon([q(p) for p in t[1]], fill=hexa(s.cor[t[2]])) if t[0] == 'p' else (dr.line([q(p) for p in t[1]], fill=hexa(s.cor[t[2]]), width=max(1, int(t[3]/(b-a)*TX*2)), joint='curve'))
        for i, n in enumerate(nm): [dr.rectangle([i*64, t*32, i*64+63, t*32+31], fill=hexa(s.cor[n], TOM[t])) for t in range(3)]
        if hasattr(s, 'folha'): im = np.asarray(im).copy(); im[100:] = s.folha[100:]; im = Image.fromarray(im)        # chapeu de pano: folha inteira, com as dobras
        else: im = im.resize((TX, TX), Image.LANCZOS)
        bio = io.BytesIO(); im.quantize(128 if not hasattr(s, 'folha') else 96, dither=0).save(bio, 'PNG', optimize=True); V, U, NR = [], [], []
        for P, cor, pn, tom in s.F:
            n = un(sum(np.cross(P[i]-P[0], P[i+1]-P[0]) for i in range(1, len(P)-1)))
            if pn and pn[0] == 'uv': uv = pn[1]
            elif pn and s.area: a, b, c, d = s.area; uv = [(min(1, max(0, (x-a)/(b-a))), (50+min(1, max(0, (d-z)/(d-c)))*(TX-51))/TX) for x, z in pn]
            else: t = tom[2] if isinstance(tom, tuple) else tom if tom is not None else 2 if n[2] < -.55 else 1 if n[2] < -.12 or n[1] > .35 and n[2] < .5 or abs(n[0]) > .72 and n[2] < .4 else 0; uv = [((nm.index(cor)*32+16)/TX, (t*16+8)/TX)]*len(P)
            for i in range(1, len(P)-1): V += [P[0], P[i], P[i+1]]; U += [uv[0], uv[i], uv[i+1]]; nn = tom if isinstance(tom, list) else tom[1] if isinstance(tom, tuple) else None; NR += [nn[0], nn[i], nn[i+1]] if nn is not None else [n]*3
        ch = {}; ix = []                 # junta os vertices iguais
        for a in zip(map(tuple, np.round(V, 5)), map(tuple, np.round(U, 5)), map(tuple, np.round(NR, 4))): ix.append(ch.setdefault(a, len(ch)))
        V, U, NR = (np.array([k[i] for k in ch], '<f4') for i in range(3)); L = lambda q: np.c_[-q[:, 0], q[:, 2], q[:, 1]].astype('<f4'); V = L((V-np.array(origem))*.1); NR = L(NR); I = np.array(ix, '<u2'); bl = [I.tobytes(), V.tobytes(), NR.tobytes(), U.astype('<f4').tobytes(), bio.getvalue()]; bl = [b+b'\0'*(-len(b) % 4) for b in bl]; of = np.cumsum([0]+[len(b) for b in bl])
        g = dict(asset=dict(version='2.0', generator='soulmonsters-acessorios'), extensionsUsed=['KHR_materials_unlit'], scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name=s.nome, mesh=0, extras=dict(osso=s.osso, **(C or {})))], meshes=[dict(name='Acessorio_'+s.nome, primitives=[dict(attributes=dict(POSITION=1, NORMAL=2, TEXCOORD_0=3), indices=0, material=0)])], materials=[dict(name='Acessorio', pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=1), extensions=dict(KHR_materials_unlit={}))], textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], images=[dict(bufferView=4, mimeType='image/png')], accessors=[dict(bufferView=0, componentType=5123, count=len(I), type='SCALAR'), dict(bufferView=1, componentType=5126, count=len(V), type='VEC3', min=V.min(0).tolist(), max=V.max(0).tolist()), dict(bufferView=2, componentType=5126, count=len(V), type='VEC3'), dict(bufferView=3, componentType=5126, count=len(V), type='VEC2')], bufferViews=[dict(buffer=0, byteOffset=int(of[i]), byteLength=len(bl[i])) for i in range(5)], buffers=[dict(byteLength=int(of[-1]))])
        j = json.dumps(g, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); B = b''.join(bl); open(arq, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x004E4942)+B); return len(I)//3
def delaunay(P):
    P = np.array(P, float); n = len(P); c = P.mean(0); Q = np.r_[P, [c+[-99, -99], c+[99, -99], c+[0, 99]]]; T = {(n, n+1, n+2)}
    def den(t, p): a, b, d = Q[list(t)]-p; m = np.linalg.det([[*a, a@a], [*b, b@b], [*d, d@d]]); o = np.cross([*(Q[t[1]]-Q[t[0]]), 0], [*(Q[t[2]]-Q[t[0]]), 0])[2]; return m*np.sign(o) > 1e-9
    for i in range(n):
        ruim = [t for t in T if den(t, Q[i])]; ar = [frozenset(e) for t in ruim for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))]; T -= set(ruim); T |= {(*tuple(e), i) for e in ar if ar.count(e) == 1}
    return [t for t in T if max(t) < n]
def dentro(p, po):
    r = False
    for (a, b), (c, d) in zip(po, po[1:]+po[:1]):
        if (b > p[1]) != (d > p[1]) and p[0] < (c-a)*(p[1]-b)/(d-b)+a: r = not r
    return r
