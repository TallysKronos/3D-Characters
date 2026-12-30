"""Junta o tamer (rosto e cabelo dele, sem mudar) com a forma Mid e devolve a malha no formato de vrm.constroi. python monta.py nome [previa.png] [angulos] [zoom=y0,y1,escala] [malha]
_dados/<nome>_mid.pkl guarda a malha; saida/<nome>_mid.png a textura do corpo e saida/<nome>_rosto.png a do rosto (olho esquerdo do lobo e nariz escuro)."""
import pickle; from forma import *; from PIL import Image
OLHO = dict(fundo='1A1030', aro='2A1B4C', fenda='35E4FF', luz='E4FFFF')
hexa = lambda c: np.array([int(c[i:i+2], 16) for i in (0, 2, 4)], float)
def rosto_(d, M):
    """repinta so o olho esquerdo e a ponta do nariz"""
    t = d['tex'][0].astype(float).copy(); z = t.shape[0]; D = M.D; X0 = M.cab.X0; nm = np.array(d['nomes']); ssa = lambda e: np.clip(.5-e, 0, 1)[:, None]; ix, iy = D['iris']['c']; iw, ih = D['iris']['w'], D['iris']['h']; ye = D['olho']['c'][1]
    q = np.array([M.cab.sup(0, l)[1] for l in np.linspace(8, 14, 61)]); ln = np.linspace(8, 14, 61)[q.argmin()]; yn = D['sola']-M.cab.sup(0, ln)[2]
    alvo = {i: n for i, n in enumerate(nm) if n in ('brancoLeft', 'irisLeft') or d['tipos'][i] == 'pele'}
    for i, n in alvo.items():
        k = np.nonzero(d['TP'] == i)[0]; Q = np.stack([d['TU'][k][:, :, 0]*z, (1-d['TU'][k][:, :, 1])*z], 2)
        if n not in ('brancoLeft', 'irisLeft'): c = d['V'][d['T'][k]].mean(1); s = (abs(c[:, 0]-X0) < 16) & (abs(D['sola']-c[:, 2]-yn) < 20) & (c[:, 1] < M.cab.sup(0, ln)[1]+20); k, Q = k[s], Q[s]
        def em(j, y, x, B):
            p = B@d['V'][d['T'][k[j]]]; X, Y = p[:, 0]-X0, D['sola']-p[:, 2]; b = t[y, x]; f = lambda c, e: b.__setitem__(slice(None), b*(1-ssa(e))+hexa(c)*ssa(e))
            if n in ('brancoLeft', 'irisLeft'):
                f(OLHO['fundo'], X*0-9); u, v = (X-ix), (Y-iy); f(OLHO['aro'], (np.hypot(u/iw, v/ih)-1.02)*iw*2.); f('0B4F8C', (np.hypot(u/(iw*.86), v/(ih*.98))-1)*iw*2); f(OLHO['fenda'], (abs(u)/(iw*.60)+(abs(v)/(ih*.95))**2-1)*iw*1.2); f(OLHO['luz'], (np.hypot(u/(iw*.13), (v+ih*.1)/(ih*.48))-1)*iw*.6)
            else: f('2A1C30', np.maximum(abs(X)*1.0+(Y-yn)*1.05-4.6, -(Y-yn)-3.4)*2.)
            t[y, x] = b
        raster.pinta(Q, z, z, em)
    return t.astype(np.uint8)
MAO = dict(masculino=1.30, feminino=1.30, robusto=1.16)
def cresce(V, W, J, n):
    """maos de garra: a mao inteira cresce a partir do pulso, malha e juntas"""
    for l in ('Left', 'Right'):
        b = [q for q in J if q == l+'Hand' or any(q.startswith(l+f) for f in ('Thumb', 'Index', 'Middle', 'Ring', 'Little'))]; o = np.asarray(J[l+'Hand'][1], float); k = MAO[n]-1; w = np.array([sum(x for q, x in z.items() if q in b) for z in W]); V = V+(V-o)*(k*w)[:, None]
        for q in b: J[q] = (J[q][0], o+(np.asarray(J[q][1], float)-o)*(1+k))
    return V, J
def dados(n, tam=2048):
    M = Molde(n); P = Pinta(M); L, Jn = forma(M, P); falta = {p.tipo for p in L if p.tipo not in P.geo and not hasattr(P, 'p_'+p.tipo)}; assert not falta, falta
    a = forja(L, M.D, P, tam); d = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); a['V'], J = cresce(a['V'], a['W'], dict(d['J']), n); J.update({k: (p, np.asarray(v, float)) for k, (p, v) in Jn.items()}); fan = np.array([q.startswith('fan_') for q in a['nomes']]); f = fan[a['TP']]; a['C'] = np.ones(len(a['V'])); a['C'][np.unique(a['T'][f])] = 0
    k = d['TM'] == 0; us = np.unique(d['T'][k]); ix = np.full(len(d['V']), -1); ix[us] = np.arange(len(us)); b = len(us); nt = len(d['tipos']); tex = rosto_(d, M)
    r = dict(V=np.vstack([d['V'][us], a['V']]), N=np.vstack([d['N'][us], a['N']]), C=np.concatenate([d['C'][us], a['C']]), T=np.vstack([ix[d['T'][k]], a['T']+b]), TU=np.concatenate([d['TU'][k], a['TU']]), TM=np.concatenate([np.zeros(int(k.sum()), int), np.ones(len(a['T']), int)]), TP=np.concatenate([d['TP'][k], a['TP']+nt]), W=[d['W'][i] for i in us]+a['W'], morfs={m: {int(ix[v]): x for v, x in q.items() if ix[v] >= 0} for m, q in d['morfs'].items()}, tipos=list(d['tipos'])+a['tipos'], nomes=list(d['nomes'])+a['nomes'], J=J, titulo=f'{n.capitalize()} forma Mid', tex=[tex, a['tex']], CORM={0: (1., .93, .88), 1: (.9, .92, 1.)}, dens=a['dens'])
    os.makedirs(f'{AQL}/saida', exist_ok=True); Image.fromarray(a['tex']).save(f'{AQL}/saida/{n}_mid.png', optimize=True); Image.fromarray(tex).save(f'{AQL}/saida/{n}_rosto.png', optimize=True); r['png'] = dict(cabeca=f'{AQL}/saida/{n}_rosto.png', uniforme=f'{AQL}/saida/{n}_mid.png'); pickle.dump(r, open(f'{UN}/_dados/{n}_mid.pkl', 'wb')); print(n, 'triangulos', len(r['T']), 'da forma', len(a['T']), 'fantasma', int(f.sum()), 'densidade', round(a['dens']['uniforme'], 2), 'juntas', len(J)); return r, M
CARA = dict(browDownLeft=1., browDownRight=1., jawOpen=.45, mouthSmileLeft=.8, mouthSmileRight=.8)
def previa(r, M, sai, an, z=None, malha=False, cara=CARA):
    r = dict(r, V=r['V'].copy())
    for k, x in cara.items():
        for i, d in r['morfs'][k].items(): r['V'][i] = r['V'][i]+np.asarray(d)*x
    y0, y1, e = z or (0, 1010, 1.); W = int((y1-y0)*e) if z else 700; H = int((y1-y0)*e); Image.fromarray(np.concatenate([raster.render(r, r['tex'], a, 0, M.D['sola']-(y0+y1)/2, e, W, H, contorno=1.2, so_malha=malha, fundo=(214, 214, 220)) for a in an], 1)).save(sai)
if __name__ == '__main__':
    n = sys.argv[1]; r, M = dados(n)
    if len(sys.argv) > 2: z = [q for q in sys.argv if q.startswith('zoom=')]; previa(r, M, sys.argv[2], [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 and sys.argv[3][0].isdigit() else '0,45,90,180').split(',')], [float(q) for q in z[0][5:].split(',')] if z else None, 'malha' in sys.argv)
