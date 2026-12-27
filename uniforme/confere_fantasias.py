"""Confere as 18 fantasias animadas: 24 clipes com o tempo e os extras do tamer, rosto e mascara mexendo, limites e tamanho. uso: python confere_fantasias.py"""
import glob, os, numpy as np, mede_fantasias as M
ruim = 0
for f in sorted(glob.glob('animados/fantasias/*.glb')):
    n = os.path.basename(f).split('_')[0]; G, B = M.abre(f); g0, b0 = M.abre(f'animados/{n}_animado.glb') if os.path.exists(f'animados/{n}_animado.glb') else M.abre(sorted(glob.glob(f'animados/{n}*.glb'))[0]); e = []
    du = lambda G, B: {a['name']: (round(max(float(M.le(G, B, s['input']).max()) for s in a['samplers']), 3), a.get('extras')) for a in G['animations']}
    a, b = du(G, B), du(g0, b0)
    if set(a) != set(b): e.append(('clipes', set(a) ^ set(b)))
    e += [('tempo/extras', c) for c in a if c in b and a[c] != b[c]]
    nm = [x.get('name') for x in G['nodes']]; r = [x for x in G['nodes'] if x.get('name') == 'Rosto'][0]; ps = G['meshes'][r['mesh']]['primitives']
    if '_mascara' in f and not any(np.abs(M.le(G, B, t['POSITION'])).max() > 1e-3 for t in ps[-1].get('targets', []) if 'POSITION' in t): e.append('mascara parada')
    for x in G['accessors']:
        if x['componentType'] == 5126 and not np.isfinite(M.le(G, B, G['accessors'].index(x))).all(): e.append('nao finito'); break
    if any(q in (x or '') for x in nm for q in ('Coat', 'Bag', 'ZipperPull', 'Goggles')): e.append('osso do uniforme sobrando')
    tri = sum(G['accessors'][p['indices']]['count']//3 for m in G['meshes'] for p in m['primitives']); print(os.path.basename(f), len(a), 'clipes', tri, 'tri', os.path.getsize(f)//1024, 'KB', 'OK' if not e else e); ruim += bool(e)
print('com problema:', ruim)
