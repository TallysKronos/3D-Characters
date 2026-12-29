"""Exporta os cajados: python cajados_exporta.py [so=noctiluna ...]   -> saida/<traje>/cajado.glb
 python cajados_exporta.py encaixe                     -> acrescenta 'cajado' em saida/encaixe.json (mao direita), sem mexer nas outras armas
 python cajados_exporta.py prova tamer noctiluna ...   -> _prova/<tamer>_<traje>_cajado.glb: o tamer de pe com o cajado"""
import sys, json; import exporta as E; from exporta import *
MC = ('cajados', 'cajados2'); GIRO = 90.                  # a frente do cajado olha para onde o tamer olha
POSES['cajado'] = ('Right', (-.62, -.42, -.66), (-.42, -.90, .02), (-.05, -.10, 1.))
def faz1(a): return fabrica(*a)
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['prova']:
        abre0 = X.abre
        for q in A[2:]:
            v = f'{AR}/_prova/{q}_{A[1]}_completo.glb'; X.abre = lambda f: abre0(v if '/base/' in f and os.path.exists(v) else f); prova(A[1], q+'_cajado')      # com o traje do mesmo nome, se a prova dele existir
        sys.exit()
    if A[:1] == ['encaixe']:
        f = f'{AQ}/saida/encaixe.json'; J = json.load(open(f)); 
        for n in PEGA: J[n]['cajado'] = dict(encaixes(n)['espada'], rotacao=[round(x, 5) for x in quat180(noseixos(ROT@rot([0, 0, 1], GIRO)))])
        json.dump(J, open(f, 'w'), indent=1); sys.exit()
    from concurrent.futures import ProcessPoolExecutor
    so = [a[3:]+'_cajado' for a in A if a.startswith('so=')]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(faz1, [(m, f.__name__) for m in MC for f in importlib.import_module(m).ARMAS if not so or f.__name__ in so]): print(r[0], r[1], 'triangulos', r[2], 'vertices', r[3], 'KB', r[4], 'cm')
