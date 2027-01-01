"""Acha receita quebrada sem parar nas outras: python confere.py natureza"""
import sys, importlib, traceback; from concurrent.futures import ProcessPoolExecutor
def f(a):
    try: r = importlib.import_module('receitas_'+a[0]).todas()[a[1]]; o = r('dober') if r.__code__.co_argcount > len(r.__defaults__ or ()) else r(); o.monta()                  # acessorio do parceiro pede a criatura; return None
    except Exception as e: return a[1], repr(e), [l for l in traceback.format_exc().splitlines() if 'File' in l][-1].strip()[-60:]
if __name__ == '__main__':
    g = sys.argv[1]; n = len(importlib.import_module('receitas_'+g).todas())
    with ProcessPoolExecutor(8) as ex: R = [r for r in ex.map(f, [(g, i) for i in range(n)]) if r]
    [print(*r) for r in R]; print(n, 'receitas,', len(R), 'quebradas')
