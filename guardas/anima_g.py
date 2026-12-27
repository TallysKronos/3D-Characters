"""Animacoes dos guardas de rota: os clipes dos tamers de uniforme (motor de leve/ e uniforme/, sem altera-los), os clipes proprios de foto.py e a capa, o rabo de cavalo e os brincos soltos.
uso: python anima_g.py nome [tudo|novos|pano] [clipe,clipe]   tudo = roda o motor inteiro (uns 3 min); novos = so os clipes de foto.py; pano = so refaz o tecido. Rode guarda.py antes.
-> animados/nome.glb e saida/nome/nome.vrm"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, pickle, medidas_g as mg, vrm, animar as A
vrm.AQ = A.AQ = mg.AQ; TIPO = dict(iara='feminino', sargento_bento='robusto', dario='masculino'); import solta
NOVOS = ('idle', 'walk', 'avistar', 'procurar', 'abordar', 'pedir_licenca', 'desafiar', 'batalha', 'atacar', 'continencia', 'vitoria', 'derrota'); A.VENTO['walk'] = .02
class Corpo(A.Corpo):
    def __init__(s, n): super().__init__(n); s.n = TIPO.get(n, n); s.sol = None
_vc = vrm.constroi
def constroi(*a, **k):
    """a franja repartida da Iara tem a ponta media dentro do colisor da cabeca: leva a ponta da mola para fora dele, na testa"""
    r = _vc(*a, **k); G = r[0].G; no = {x['name']: x for x in G['nodes']}
    if 'HairFringe_ponta' in no and 'extensions' in G:
        I = r[1]; c = G['extensions']['VRM']['secondaryAnimation']['colliderGroups'][0]['colliders'][0]; o = c['offset']; ce = I['T']['Head']+[o['x'], o['y'], -o['z']]; t = I['T']['HairFringe']; d = t+no['HairFringe_ponta']['translation']-ce; n = float((d@d)**.5); m = c['radius']+.012
        if n < m: no['HairFringe_ponta']['translation'] = [float(x) for x in ce+d/n*m-t]
    return r
vrm.constroi = constroi
_um = A.um; A.Corpo = Corpo
def um_g(a):
    nome, (T, Q, H, W, ex), t = _um(a); C = um_g.C; C.sol = C.sol or solta.Solta(C)
    for j, q in C.sol.clipe(nome, T, Q, H, ex).items(): Q[:, j] = q
    return nome, (T, Q, H, W, ex), t
A.um = um_g
if __name__ == '__main__':
    n = sys.argv[1]; modo = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; so = tuple(sys.argv[3].split(',')) if len(sys.argv) > 3 else (); cj = f'{mg.AQ}/_dados/{n}_camera.json'
    if modo in ('tudo', 'base'):
        if os.path.exists(cj): os.remove(cj)              # sem ele o motor roda so os clipes dos tamers
        A.poses(n)
    if modo in ('tudo', 'novos', 'poses'): open(cj, 'w').write('{}'); A.poses(n, True)
    if modo in ('base', 'poses'): pass
    elif modo == 'tudo': A.anima(n, True)
    elif modo == 'novos': A.anima(n, True, so or NOVOS)
    else: A.anima(n, True, so)
