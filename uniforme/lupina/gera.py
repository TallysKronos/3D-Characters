"""Grava os GLB da forma Mid: python gera.py [masculino feminino robusto]
animados/<tamer>_mid.glb = corpo da forma + os 28 clipes mid_*. A transformacao com o corpo crescendo aos poucos sai de cresce.py."""
from clipes import *
FANTASMA = dict(inicio=0, contorno=0, opaco=.78, brilho=1., pulso=1.6)
def quat(R):
    F, J = R.shape[:2]; Q = np.zeros((F, J, 4))
    for f in range(F):
        for j in range(J): Q[f, j] = m2q(R[f, j])
    for f in range(1, F): Q[f] *= np.where((Q[f]*Q[f-1]).sum(-1) < 0, -1, 1)[:, None]
    return Q/np.linalg.norm(Q, axis=-1, keepdims=True)
def poe(g, I, X, nomes):
    """escreve os clipes no GLB; ossos que nao existem neste corpo ficam de fora"""
    G = g.G; no = {x['name']: i for i, x in enumerate(G['nodes'])}; G['animations'] = []
    for nome, (Q, H, W, S, ex, od) in X.items():
        if nomes and nome not in nomes: continue
        sa, ca = [], []; tt = g.dado((np.arange(len(Q))/FPS).astype('<f4'), 'SCALAR', True)
        def tr(j, cam, v, tipo): sa.append(dict(input=tt, output=g.dado(np.asarray(v, '<f4').reshape(-1) if tipo == 'SCALAR' else np.asarray(v, '<f4'), tipo), interpolation='LINEAR')); ca.append(dict(sampler=len(sa)-1, target=dict(node=j, path=cam)))
        for j, b in enumerate(od):
            if b in I['ix']: tr(no[b], 'rotation', Q[:, j], 'VEC4')
        tr(no['Hips'], 'translation', H, 'VEC3'); tr(no['Rosto'], 'weights', W, 'SCALAR')
        # a escala vai em todos os clipes: sair de mid_entrar no meio nao deixa a cauda pela metade
        for bs in CRESCE.values():
            for b in bs:
                if b in I['ix']: tr(no[b], 'scale', np.repeat(S.get(b, np.ones(len(Q)))[:, None], 3, 1), 'VEC3')
        G['animations'].append(dict(name=nome, samplers=sa, channels=ca, extras=ex))
def gera(n):
    K_ = K(n); X, rel = assa(K_); [print(n, *r) for r in rel]; X = {k: (quat(R), H, W, S, ex, K_.ordem) for k, (R, H, W, S, ex) in X.items()}
    g = K_.g; poe(g, dict(ix=K_.ix), X, None)
    for me in g.G['meshes']:
        for p in me['primitives']:
            m = g.G['materials'][p['material']]
            if m['name'].endswith('uniforme_sem_contorno'): m['extras'] = dict(fantasma=dict(FANTASMA, conta=g.G['accessors'][p['indices']]['count']))
    os.makedirs(f'{AQL}/animados', exist_ok=True); a = f'{AQL}/animados/{n}_mid.glb'; g.grava(a); print(a.split('/')[-1], round(os.path.getsize(a)/1e6, 1), 'MB', len(g.G['animations']), 'clipes')
if __name__ == '__main__':
    for n in sys.argv[1:] or ('masculino', 'feminino', 'robusto'): gera(n)
