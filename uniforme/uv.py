"""quanto da textura e usada por mais de uma ilha (fora o espelhamento proposital). python uv.py nome"""
import sys, pickle, numpy as np
from PIL import Image, ImageDraw
n = sys.argv[1]; m = pickle.load(open(f'_dados/{n}.pkl', 'rb')); print(n)
for t, nome, T in ((0, 'cabeca', 1024), (1, 'uniforme', 1024)):
    C = np.zeros((T, T), np.int16); vis = {}
    for uv, tm, tp in zip(m['TU'], m['TM'], m['TP']):
        if tm != t or m['nomes'][tp].endswith('_e'): continue
        k = tuple(sorted(map(tuple, np.round(uv, 5))))
        if k in vis: continue
        vis[k] = 1; p = uv*[T, T]; a = np.floor(p.min(0)).astype(int); b = np.ceil(p.max(0)).astype(int)+1; w, h = b-a; I = Image.new('L', (w*4, h*4)); ImageDraw.Draw(I).polygon([tuple((q-a)*4) for q in p], fill=1); g = np.array(I).reshape(h, 4, w, 4).sum((1, 3)); C[a[1]:b[1], a[0]:b[0]][:T-a[1], :T-a[0]] += (g >= 15)[:T-a[1], :T-a[0]]
    print(n, nome, 'uso %.1f%%' % (100*(C > 0).mean()), 'sobreposto %.2f%%' % (100*(C > 1).sum()/max((C > 0).sum(), 1)), 'uv min/max', m['TU'][m['TM'] == t].min().round(4), m['TU'][m['TM'] == t].max().round(4))
