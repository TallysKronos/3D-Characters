"""Gera a colecao para os quatro tamers. uso: python leve/acessorios/gerar.py [tamer] [filtro de nome]"""
import sys, os, json; RA = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RA); from oficina import *; from pecas import *
def mexe(p, R, d): p.F = [([R@q+d for q in P], *r) for P, *r in p.F]
def folga(p, c, dirv, T, margem=.04, lim=None):     # quanto afastar no rumo dirv para o cabelo e a pele ficarem atras da peca
    M = np.array([[P[0], P[i], P[i+1]] for P, _, pn, _ in p.F if pn for i in range(1, len(P)-1)]); d = un(dirv); T = T.reshape(-1, 3, 3); V = np.unique(np.round(np.concatenate([T.reshape(-1, 3), T.mean(1), *[(T[:, i]+T[:, i-1])/2 for i in range(3)]]), 2), axis=0); V = V[(V@d) > -.2]; ex = []
    for q in V:
        t = c.raio(q-d*6, d, M)
        if t: ex.append((q@d)-((q-d*6)@d+t))
    return max(0, float(np.percentile(ex, 99.8))+margem) if ex else 0.
def elastico(p, c, d):      # fita que da a volta na cabeca, por cima do cabelo
    z = .18; e = [min((q for q in p.cont if g*q[0] > 0), key=lambda q: abs(q[2]-z)-.3*abs(q[0])) for g in (1, -1)]; M = lambda a: v3(sen(a), -cos(a), 0)*(c.raio((0, 0, z), (sen(a), -cos(a), 0), c.cab)+.05)+[0, 0, z]
    p.fita([e[0]+[0, .03-d, 0]]+[M(a) for a in range(95, 266, 17)]+[e[1]+[0, .03-d, 0]], .16, (0, 0, 1), 'traco', 'traco')
def alarga(p, c):           # o chapeu cresce so o que o cabelo daquele tamer pede; so a copa conta, a aba nao
    T = c.cab; V = np.concatenate([T.reshape(-1, 3), T.mean(1), *[(T[:, i]+T[:, i-1])/2 for i in range(3)]]); V = np.unique(np.round(V[(V[:, 2] > .74) & (V[:, 2] < 2.2)], 2), axis=0); r = []
    for reto in (True, False):
        M = np.array([f[0] for f in p.F[:p.casco]]); k = []
        for q in (V if reto else V[V[:, 2] > 1.15]):
            h = v3(0, .06, q[2] if reto else .66); t = c.raio(h, q-h, M); k.append((np.linalg.norm(q-h)+.05)/t if t > .5 and (not reto or q[2] < 1.5) else 1)
        k = min(1.22, max(1., np.percentile(k, 99.7))); D = [k, k, 1+(k-1)*.3] if reto else [1, 1, k*1.02 if k > 1 else 1]; mexe(p, np.diag(D), v3(0, .06*(1-D[0]), .72*(1-D[2]))); r.append(round(float(k), 2))
    return r
def gera(q, filtro=''):
    c0, c1 = Corpo(f'{RA}/../{q}_leve.vrm'), Corpo(f'{RA}/../{q}_leve_chapeu.vrm'); os.makedirs(f'{RA}/{q}', exist_ok=True); r = {}
    for n, (tipo, mon, f) in LISTA.items():
        if filtro not in n: continue
        c = c1 if tipo == 'chapeu' and n != 'orelhas_rabbito' else c0; z0 = v3(0, 0, c.z0); ex = dict(soulmonster=mon, tipo=tipo, cabelo='chapeu' if c is c1 else 'solto')
        if tipo == 'mascara':
            p = f(c); d = folga(p, c, (0, -1, 0), c.cab); print(q, n, round(d, 2), end='; '); mexe(p, np.eye(3), v3(0, -d, 0)); elastico(p, c, d); mexe(p, np.eye(3), z0); t = p.grava(f'{RA}/{q}/{n}.glb', c.osso['head'], ex)
            p = f(c); k = .80; a = 82; Rz = np.array([[cos(a), -sen(a), 0], [sen(a), cos(a), 0], [0, 0, 1]]); g = -16; Rx = np.array([[1, 0, 0], [0, cos(g), -sen(g)], [0, sen(g), cos(g)]]); mexe(p, Rz@Rx*k, v3(0, .10, .78)); d = un(Rz@[0, -1, 0]); mexe(p, np.eye(3), d*min(1.2, folga(p, c, d, c.cab, .02))); 
            mexe(p, np.eye(3), z0); F = p.F; p.grava(f'{RA}/{q}/{n}_lado.glb', c.osso['head'], dict(ex, posicao='lado da cabeca'))
        else:
            p = f(c)
            if tipo == 'chapeu' and c is c1: print(q, n, alarga(p, c), end='; ')
            if tipo == 'chapeu': mexe(p, np.eye(3), z0)
            t = p.grava(f'{RA}/{q}/{n}.glb', c.osso[p.osso], ex)
            if hasattr(p, 'malhas'): from balanco import balanca; balanca(q, p.malhas, p.base, f'{RA}/{q}/{n}.glb')
        r[n] = t
    return r
if __name__ == '__main__':
    a = sys.argv[1:]; [print(q, r := gera(q, a[1] if len(a) > 1 else ''), 'max', max(r.values())) for q in ((a[0],) if a and a[0] != 'todos' else ('kaela', 'rubi', 'kael', 'bento'))]
