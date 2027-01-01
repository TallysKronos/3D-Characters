"""Curva de base.py com atalho para um numero so: as mesmas contas, sem o custo do numpy. Importar antes de forja. Sozinho, confere se bate."""
import os, sys, bisect, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import base
_curva = base.curva
def curva(xs, ys):
    f = _curva(xs, ys); c = dict(zip(f.__code__.co_freevars, (k.cell_contents for k in f.__closure__))); x, y, h, m = [[float(v) for v in c[k]] for k in 'xyhm']; n = len(x)-2; x0, x1 = x[0], x[-1]; F = np.float64
    def g(q):
        if not isinstance(q, (float, int)) and getattr(q, 'ndim', 1): return f(q)
        q = float(q); q = x0 if q < x0 else x1 if q > x1 else q; i = bisect.bisect_right(x, q)-1; i = n if i > n else 0 if i < 0 else i; t = (q-x[i])/h[i]; a, b = t**3, t**2
        return F((2*a-3*b+1)*y[i]+(a-2*b+t)*h[i]*m[i]+(-2*a+3*b)*y[i+1]+(a-b)*h[i]*m[i+1])
    return g
base.curva = curva
if __name__ == '__main__':
    r = np.random.default_rng(1); p = 0
    for _ in range(300): x = np.cumsum(r.uniform(.1, 9, 9)); y = r.normal(0, 50, 9); f, g = _curva(x, y), curva(x, y); p = max(p, *(abs(float(f(q))-float(g(q))) for q in np.r_[x, r.uniform(x[0]-5, x[-1]+5, 60)]))
    print('maior diferenca', p)
