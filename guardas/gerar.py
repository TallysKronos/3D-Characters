"""python gerar.py nome  -> _dados/nome.pkl e saida/nome/*.png (texturas). python gerar.py nome ver pasta corpo|cara -> previa ao lado da prancha, sem Blender"""
import sys, os, pickle, numpy as np, fichas, guarda, pintar, montagem
from PIL import Image
def gera(n):
    D = fichas.TODOS[n]; m, c, k = guarda.constroi(D); I, ID = pintar.atlas(m, D, k); os.makedirs(f'saida/{n}', exist_ok=True); os.makedirs('_dados', exist_ok=True)
    for q in I: Image.fromarray(I[q]).save(f'saida/{n}/{n}_{q}.png', optimize=True)
    r = {q: m[q] for q in ('V', 'T', 'TU', 'TM', 'TP', 'N', 'C', 'W', 'morfs', 'dens')}; r['tipos'] = [p.tipo for p in c.pecas]; r['nomes'] = [p.nome for p in c.pecas]; r['J'] = c.J; r['tex'] = [I[q] for q in montagem.MATS]; pickle.dump(r, open(f'_dados/{n}.pkl', 'wb')); print(n, 'triangulos', len(m['T']), 'vertices', len(m['V']), 'juntas', len(c.J), {a: round(b, 2) for a, b in m['dens'].items()}); return r
def ver(n, S, q_='corpo', e=.62):
    import raster, prancha; m = pickle.load(open(f'_dados/{n}.pkl', 'rb')); D = fichas.TODOS[n]; I = Image.fromarray(prancha.ler(n)); L = []
    def par(v, ang, x0, x1, y0, y1, e):
        b, k, cx = prancha.vista(n, v); d = 500 if v in ('perfil', 'direita') else 0; W, H = int((x1-x0)*e), int((y1-y0)*e); a = I.transform((W, H), Image.AFFINE, (1/k/e, 0, (x0-d)/k+cx, 0, 1/k/e, b[3]+1-(1000-y0)/k), Image.BICUBIC); c = (x0+x1)/2-(D['sy'] if ang == 90 else 0); r = raster.render(m, m['tex'], ang, c, 1000-(y0+y1)/2, e, W, H, contorno=1.2); return [a, Image.fromarray(r)]
    if q_ == 'cara': return cara(n, S, m, par, raster)
    q = 340 if n == 'bento' else 270
    for v, ang, x0, x1 in (('frente', 0, -q, q), ('perfil', 90, 320, 760), ('costas', 180, -q, q)): L += par(v, ang, x0, x1, -30, 1010, e)
    O = Image.new('RGB', (sum(i.width for i in L), L[0].height)); x = 0
    for i in L: O.paste(i, (x, 0)); x += i.width
    O.save(f'{S}/v_{n}.png')
def cara(n, S, m, par, raster):
    L = par('frente', 0, -115, 115, -25, 225, 2.4)+par('perfil', 90, 415, 645, -25, 225, 2.4)
    for g in (30, -45): L += [Image.fromarray(raster.render(m, m['tex'], g, 0, 900, 2.4, 552, 600, contorno=1.))]
    O = Image.new('RGB', (552*3, 1200)); [O.paste(i, (552*(j % 3), 600*(j//3))) for j, i in enumerate(L)]; O.save(f'{S}/c_{n}.png')
if __name__ == '__main__':
    a = sys.argv
    if a[2:3] == ['ver']: ver(a[1], a[3], a[4])
    else: gera(a[1])
