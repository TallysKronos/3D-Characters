"""Ve as formas lisas de um arquivo de bases: python neutras.py itens|cenario|natureza|coleta   -> _prova/<arquivo>_neutras.jpg"""
import sys, importlib, traceback; from kit import *; from concurrent.futures import ProcessPoolExecutor
def f(a):
    mod, k, x = a
    try: o = importlib.import_module(mod).BASES[k][0](x, '#f0ece4 #b9b0c9 #e58a5a #8d83a6', x); return k, x, o.icone(220), len(o.monta()['T'])
    except Exception: return k, x, None, traceback.format_exc()[-500:]
if __name__ == '__main__':
    mod = sys.argv[1]; L = [(mod, k, x) for k, (g, fs) in importlib.import_module(mod).BASES.items() for x in fs.split()]
    with ProcessPoolExecutor(8) as ex: R = list(ex.map(f, L))
    im = Image.new('RGB', (2200, -(-len(R)//10)*250), '#e8ecf2'); d = ImageDraw.Draw(im)
    for i, (k, x, q, n) in enumerate(R):
        if q is None: print(k, x, n); continue
        im.paste(q, (i % 10*220, i//10*250), q); d.text((i % 10*220+110, i//10*250+235), f'{k} {x} {n}', font=fonte(15), fill='#3b2140', anchor='mm')
    im.save(f'{AQ}/_prova/{mod}_neutras.jpg', quality=90); print(len(R), 'formas')
