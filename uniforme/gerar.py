"""python gerar.py nome  -> _dados/nome.pkl (malha, pesos, morphs, ossos) e saida/nome/*.png (atlas). Depois: montar.py no Blender."""
import sys, os, pickle, numpy as np, medidas, corpo, cabeca, cabelo, montagem, pintar
from PIL import Image
def gera(n):
    D = medidas.TODOS[n]; c = corpo.Corpo(D); k = cabeca.Cabeca(c); cabelo.Cabelo(k); m = montagem.monta(c.pecas); I, ID = pintar.atlas(m, D, k); os.makedirs(f'saida/{n}', exist_ok=True); os.makedirs('_dados', exist_ok=True)
    for q in I: Image.fromarray(I[q]).save(f'saida/{n}/{n}_{q}.png', optimize=True)
    Image.fromarray(ID*85).save(f'saida/{n}/{n}_mascara_uniforme.png', optimize=True)          # 85 = tecido verde, 170 = calca e gola escura, 255 = o resto
    r = {q: m[q] for q in ('V', 'T', 'TU', 'TM', 'TP', 'N', 'C', 'W', 'morfs', 'dens')}; r['tipos'] = [p.tipo for p in c.pecas]; r['nomes'] = [p.nome for p in c.pecas]; r['J'] = c.J; r['tex'] = [I[q] for q in montagem.MATS]; pickle.dump(r, open(f'_dados/{n}.pkl', 'wb')); print(n, 'triangulos', len(m['T']), 'vertices', len(m['V']), 'juntas', len(c.J), {a: round(b, 2) for a, b in m['dens'].items()})
if __name__ == '__main__': gera(sys.argv[1])
