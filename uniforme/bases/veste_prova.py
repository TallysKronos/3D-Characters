"""junta tamer + armadura ou roupa num .glb so, para ver em movimento: python veste_prova.py nome corpo saida.glb"""
import sys, importlib.util as iu, os
AQ = os.path.dirname(os.path.abspath(__file__)); AR = os.path.join(AQ, '..', 'armaduras'); sys.path[:0] = [AR, os.path.join(AQ, '..')]
sp = iu.spec_from_file_location('exp_arm_v', f'{AR}/exporta.py'); X = iu.module_from_spec(sp); sp.loader.exec_module(X)
n, c, f = sys.argv[1:4]; d = next(p for t in ('roupa', 'armadura') for p in [f'{AQ}/saida/{t}/{n}/{c}'] if os.path.isdir(p)); X.veste(c, [f'{d}/{p}' for p in sorted(os.listdir(d)) if p.endswith('.glb')], f)
