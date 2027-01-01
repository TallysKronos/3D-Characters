"""Mede uma criatura pronta para vestir: le o .glb, acha pescoco, torax, dorso, orelha e cauda e devolve o contorno da pele em cada lugar. Quem usa: parceiro.py.
Medidas em metros, como no kit: x = esquerda da criatura, -y = frente, z = alto. Angulo 0 = frente (ou barriga, em quatro patas), 180 = costas."""
import json, struct, io, os, numpy as np
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); MASCOTES = os.path.join(AQ, '..', '..', 'mascotes'); NA = 32
un = lambda v: np.asarray(v, float)/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
MIOLO = ('quadril', 'cintura', 'lombo', 'peito', 'tronco', 'pescoco', 'cabeca', 'corpo', 'esp1', 'esp2', 'esp3', 'esp4')
def acha(nome):
    """caminho do modelo pelo nome: 'dober', '305_gravurso_crianca'. Prefere o _vivo"""
    L = [os.path.join(MASCOTES, p, nome+s) for s in ('_vivo.glb', '.glb') for p in ('dex', '')]
    for a in (nome, *L):
        if os.path.isfile(a): return a
    raise FileNotFoundError(f'{nome}: modelo nao encontrado em mascotes/ nem em mascotes/dex/')
TRONCO = tuple(o for o in MIOLO if o not in ('cabeca', 'pescoco'))
class Anel:
    """contorno fechado em volta de um eixo: c = centro, n = eixo, f = frente (angulo 0), l = esquerda (angulo 90), r = raio em NA angulos"""
    def __init__(s, c, n, f, l, r): s.c, s.n, s.f, s.l, s.r = c, n, f, l, r
    def raio(s, g): return np.interp(np.asarray(g, float) % 360, np.arange(NA+1)*360/NA, np.r_[s.r, s.r[:1]])
    def ponto(s, g, fora=0., sobe=0.): a = np.radians(g); return s.c+s.n*sobe+(s.f*np.cos(a)+s.l*np.sin(a))*(s.raio(g)+fora)
    def normal(s, g): a = np.radians(g); return s.f*np.cos(a)+s.l*np.sin(a)
    volta = property(lambda s: float(np.linalg.norm(np.diff(np.array([s.ponto(g) for g in np.arange(NA+1)*360/NA]), axis=0), axis=1).sum())); medio = property(lambda s: float(s.r.mean()))
def casca(P):                                             # contorno convexo: o que um tecido esticado faz por cima dos vaos
    P = np.unique(np.round(P, 6), axis=0); P = P[np.lexsort((P[:, 1], P[:, 0]))]
    def meia(Q):
        o = []
        for p in Q:
            while len(o) > 1 and (o[-1][0]-o[-2][0])*(p[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(p[0]-o[-2][0]) <= 0: o.pop()
            o.append(p)
        return o[:-1]
    return np.array(meia(P)+meia(P[::-1]))
class Criatura:
    def __init__(s, nome):
        arq = acha(nome); s.nome = os.path.basename(arq)[:-4].replace('_vivo', ''); b = open(arq, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20+n]); D = b[28+n:]
        def ac(i):
            q = g['accessors'][i]; v = g['bufferViews'][q['bufferView']]; c = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)[q['type']]; t = np.dtype({5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}[q['componentType']]); o = v.get('byteOffset', 0)+q.get('byteOffset', 0); st = v.get('byteStride') or t.itemsize*c
            r = np.ndarray((q['count'], c), t, D, o, (st, t.itemsize)).astype(float); return r/np.iinfo(t).max if q.get('normalized') else r
        N = g['nodes']; pai = {c: i for i, x in enumerate(N) for c in x.get('children', [])}
        def lugar(i): p = np.array(N[i].get('translation', (0, 0, 0)), float); return p+lugar(pai[i]) if i in pai else p
        sk = g['skins'][0]['joints']; s.ossos = [N[i]['name'] for i in sk]; s.J = {N[i]['name']: np.array([1, -1, 1])*lugar(i)[[0, 2, 1]] for i in sk}; s.pai = {N[i]['name']: N[pai[i]]['name'] if pai.get(i) in sk else None for i in sk}
        s._g = (g, ac); s._t0 = {N[i]['name']: np.array(N[i].get('translation', (0, 0, 0)), float) for i in sk}; V, T, U, M, O, W = [], [], [], [], [], []; k = 0
        for m in g['meshes']:
            for p in m['primitives']:
                a = p['attributes']; v = ac(a['POSITION']); u = ac(a['TEXCOORD_0']); t = ac(p['indices']).astype(int).reshape(-1, 3); w = ac(a['WEIGHTS_0']); j = ac(a['JOINTS_0']).astype(int); V.append(v[:, [0, 2, 1]]*[1, -1, 1]); T.append(t+k); U.append(np.stack([u[:, 0], 1-u[:, 1]], 1)[t]); M.append(np.full(len(t), p.get('material', 0))); O.append(j[np.arange(len(v)), w.argmax(1)]); pe = np.zeros((len(v), len(sk))); [np.add.at(pe, (np.arange(len(v)), j[:, q]), w[:, q]) for q in range(4)]; W.append(pe/np.maximum(pe.sum(1, keepdims=True), 1e-9)); k += len(v)
        s.PE = np.vstack(W); s.V, s.T, s.O = np.vstack(V), np.vstack(T), np.concatenate(O); N_ = np.zeros_like(s.V); f = np.cross(s.V[s.T[:, 1]]-s.V[s.T[:, 0]], s.V[s.T[:, 2]]-s.V[s.T[:, 0]]); [np.add.at(N_, s.T[:, q], f) for q in range(3)]; s.tex = []
        for m in g.get('materials', []):
            t = m.get('pbrMetallicRoughness', {}).get('baseColorTexture'); v = g['bufferViews'][g['images'][g['textures'][t['index']]['source']]['bufferView']] if t else None; s.tex.append(np.asarray(Image.open(io.BytesIO(D[v.get('byteOffset', 0):v.get('byteOffset', 0)+v['byteLength']])).convert('RGB')) if t else np.full((4, 4, 3), 200, np.uint8))
        s.m = dict(V=s.V, N=un(N_), T=s.T, TU=np.concatenate(U), TM=np.concatenate(M), C=np.ones(len(s.V))); s.alto = float(np.ptp(s.V[:, 2])); s._tri = {}; s._mede()
    def pose(s, clipe, t):
        """matriz de cada osso no clipe, t de 0 a 1: {osso: (giro, lugar)} ja nos eixos daqui"""
        g, ac = s._g; a = next(x for x in g['animations'] if x['name'] == clipe); L = {}; E = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])
        for c in a['channels']:
            q = a['samplers'][c['sampler']]; k = ac(q['input'])[:, 0]; v = ac(q['output']); x = t*k[-1]; i = int(np.clip(np.searchsorted(k, x)-1, 0, max(len(k)-2, 0))); j = min(i+1, len(k)-1); w = np.clip((x-k[i])/max(k[j]-k[i], 1e-9), 0, 1); w = 0 if q.get('interpolation') == 'STEP' else w; A, B = v[i], v[j]; B = -B if c['target']['path'] == 'rotation' and A@B < 0 else B; L[g['nodes'][c['target']['node']].get('name'), c['target']['path']] = A*(1-w)+B*w
        o = {}
        for n in s.ossos:
            p = s.pai[n]; d = s.J[n]-(s.J[p] if p else 0); tr = L.get((n, 'translation')); d = E@tr if tr is not None and p else d+(E@(tr-s._t0[n]) if tr is not None else 0); x, y, z, w = un(L.get((n, 'rotation'), np.array([0, 0, 0, 1.]))); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); R = E@R@E.T; R = R@np.diag((L.get((n, 'scale'), np.ones(3)))[[0, 2, 1]]); o[n] = (o[p][0]@R, o[p][0]@d+o[p][1]) if p else (R, d)
        return o
    def dobra(s, P): V = np.zeros_like(s.V); [np.add(V, s.PE[:, i:i+1]*((s.V-s.J[n])@P[n][0].T+P[n][1]), out=V) for i, n in enumerate(s.ossos)]; return V
    def osso_de(s, Q, ossos=MIOLO):
        """o osso que manda na pele mais perto desses pontos"""
        ix = [i for i, o in enumerate(s.ossos) if o in ossos]; k = np.isin(s.O, ix); V, O = s.V[k], s.O[k]; Q = np.asarray(Q)[::max(1, len(Q)//60)]; q = O[((Q[:, None]-V[None])**2).sum(2).argmin(1)]; return s.ossos[np.bincount(q).argmax()]
    def tem(s, *nomes): return next((n for n in nomes if n in s.J), None)
    def tri(s, ossos):                                    # triangulos que pertencem a esses ossos
        k = tuple(ossos)
        if k not in s._tri: i = np.isin(s.O, [s.ossos.index(o) for o in ossos if o in s.J]); s._tri[k] = s.V[s.T[i[s.T].sum(1) >= 2]]
        return s._tri[k]
    def corte(s, o, n, f=(0, -1, -.35), ossos=MIOLO, perto=None):
        """contorno da pele no plano que passa em o com eixo n; None se nao cortar nada"""
        o, n = np.asarray(o, float), un(n); A = s.tri(ossos)
        if not len(A): return None
        d = (A-o)@n; P = []
        for i, j in ((0, 1), (1, 2), (2, 0)): k = d[:, i]*d[:, j] < 0; t = (d[k, i]/(d[k, i]-d[k, j]))[:, None]; P.append(A[k, i]*(1-t)+A[k, j]*t)
        P = np.vstack(P)
        if perto: P = P[np.linalg.norm(P-o, axis=1) < perto]
        if len(P) < 6: return None
        f = np.asarray(f, float); f = un(f-n*(f@n)); l = np.cross(f, n); l = l if l@[1, .01, 0] > 0 else -l; q = np.stack([(P-o)@f, (P-o)@l], 1); H = casca(q)
        if len(H) < 3: return None
        x, y = H.T; x1, y1 = np.roll(H, -1, 0).T; w = x*y1-x1*y; ar = w.sum()/2
        if ar < 1e-7: return None
        m = np.array([((x+x1)*w).sum(), ((y+y1)*w).sum()])/(6*ar); H = H-m; E = np.roll(H, -1, 0)-H; a = np.arange(NA)*2*np.pi/NA; R = []
        for c, t in zip(np.cos(a), np.sin(a)): de = c*E[:, 1]-t*E[:, 0]; ok = abs(de) > 1e-12; de = np.where(ok, de, 1); r = (H[:, 0]*E[:, 1]-H[:, 1]*E[:, 0])/de; u = (H[:, 0]*t-H[:, 1]*c)/de; z = r[ok & (r > 0) & (u > -1e-6) & (u < 1+1e-6)]; R.append(z.max() if len(z) else 0)
        return Anel(o+f*m[0]+l*m[1], n, f, l, np.array(R))
    def _mede(s):
        J = s.J; c = s.tem('cabeca', 'corpo'); p = s.tem('pescoco', 'pescoco1', 'esp4'); t = s.tem('peito', 'tronco', 'corpo', 'quadril', 'cabeca'); q = s.tem('quadril', 'corpo', 'tronco', 'cabeca'); s.osso_tronco, s.osso_cabeca, s.osso_pescoco = t, c, p or t
        fr = s.tem('braco_E', 'coxaf_E'); tr = s.tem('coxa_E', 'coxat_E'); s.quatro = bool(fr and tr and J[tr][1]-J[fr][1] > .16*s.alto)                       # patas da frente bem adiante das de tras
        s.cabeca_solta = c != t                                                    # sem pescoco, cabeca e corpo sao a mesma bola
        # ---- pescoco: a volta mais fina entre o tronco e a cabeca
        s.pescoco = None
        if s.cabeca_solta:
            a = J[p] if p else J[c]-un(J[c]-J[t])*.07*s.alto; b = J[c]; e = un(b-a if p else J[c]-J[t]); e = un(e*[0, 1, 1]); L = max(np.linalg.norm(b-a), .05*s.alto); melhor = None
            for k in np.linspace(.10, .72 if p else 1.05, 10):
                for g in (-24, -12, 0, 12, 24):
                    w = np.radians(g); n = np.array([0, e[1]*np.cos(w)-e[2]*np.sin(w), e[1]*np.sin(w)+e[2]*np.cos(w)]); r = s.corte(a+e*L*k, n)
                    if r is not None and r.r.min() > .012*s.alto and (melhor is None or r.volta < melhor.volta): melhor = r
            s.pescoco = melhor
        # ---- dorso e torax
        if s.quatro: y0, y1 = J[fr][1], J[tr][1]; s.y0, s.y1 = y0, y1; z = (J[fr][2]+J[tr][2])/2; s.meio = lambda u: np.array([0, y0+(y1-y0)*u, z]); s.fatia = lambda u: s.corte(s.meio(u), (0, -1, 0), (0, 0, -1), TRONCO); s.torax = s.fatia(.30)
        else: z1 = s.pescoco.c[2] if s.pescoco else s.alto*.8; z0 = J[q][2] if q != t else s.alto*.3; s.z0, s.z1 = z0, z1; s.fatia_z = lambda z: s.corte((0, J[t][1], z), (0, 0, 1), (0, -1, 0), (*(TRONCO if s.cabeca_solta else MIOLO), *(o for o in s.ossos if o.startswith(('capa', 'saia'))))); s.torax = s.fatia_z(z0+(z1-z0)*.5)
        # ---- cauda e orelha
        s.cauda = s.orelha = None; cs = [o for o in s.ossos if o.startswith(('cauda', 'rabo'))]; cs = [o for o in cs if not o.endswith('_D')]
        if cs:
            a = cs[0]; fi = [o for o in cs if s.pai[o] == a]; P = s.V[s.O == s.ossos.index(a)]
            if len(P) > 5: e = un(J[fi[0]]-J[a]) if fi else un(P[np.linalg.norm(P-J[a], axis=1).argmax()]-J[a]); L = np.linalg.norm(J[fi[0]]-J[a]) if fi else np.linalg.norm(P-J[a], axis=1).max(); s.cauda = next((r for r in (s.corte(J[a]+e*L*k, e, (0, -.3, 1), (a, *fi), L*1.1+.05*s.alto) for k in (.6, .75, .45, .3)) if r is not None and r.r.min() > .002*s.alto), None); s.osso_cauda = a
        a = s.tem('orelha_E', 'orelha1_E')
        if a: P = s.V[s.O == s.ossos.index(a)]; d = np.linalg.norm(P-J[a], axis=1); e = un(P[d.argmax()]-J[a]); s.orelha = s.corte(J[a]+e*d.max()*.42, e, (0, -1, 0), (a,)); s.osso_orelha = a
        # ---- alto da cabeca
        k = s.V[np.isin(s.O, [s.ossos.index(c)])]; k = k[abs(k[:, 0]) < .03*s.alto]; s.topo = k[k[:, 2].argmax()] if len(k) else J[c]
    def resumo(s): R = lambda a: 'nao' if a is None else f'{a.medio*100:.1f} cm'; return f'{s.nome}: {"quatro patas" if s.quatro else "em pe ou sem pernas"}, {s.alto:.2f} m | pescoco {R(s.pescoco)} torax {R(s.torax)} orelha {R(s.orelha)} cauda {R(s.cauda)}'
if __name__ == '__main__':
    import sys
    for n in sys.argv[1:]:
        try: print(Criatura(n).resumo())
        except Exception as e: print(n, 'ERRO', repr(e)[:140])
