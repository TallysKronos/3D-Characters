"""Pomareira (flora 01, Vale das Sementes): python mascotes/flora/01_pomareira.py [previa.png]. Estudo da receita de copa: andares separados, topo claro, barriga escura, beira recortada."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI)]
from lowpoly import Mascote, V, rampa, uni
CASCA, VERDE, LIMA, FLOR, FRUTO, VINHO, PEDRA = (rampa(c) for c in ('9a7048', '57882e', 'b7da55', 'fff2cd', 'ed6370', '913f46', 'a9a194'))
CASCA2, FLOR2, PEDRA2, VERDE2 = rampa('6a4231'), rampa('ecd2a0'), rampa('7d7672'), rampa('3c6526')
g = np.random.default_rng(4); m = Mascote('Pomareira', atlas=(1024, 1024), max_tri=4000); m.osso('raiz', None, (0, 0, 0)); COPAS = [(.02, .885, .0, .300, .105, 1.), (-.235, .640, .07, .225, .080, .45), (.285, .735, -.03, .215, .080, 1.), (.275, .510, .08, .185, .068, .30), (-.08, .770, -.17, .230, .080, .8)]
for i in range(5): m.osso(f'copa{i}', 'raiz', COPAS[i][:3])
def chapado(c, s, corte=.0):
    def f(t): t.cor(c); t.cor(s, t.n[..., 1] * .75 + t.n[..., 0] * .35 + t.n[..., 2] * .30 < corte); return t.img
    return f
def tronco(t):
    a = t.u * 7 + t.v * 6; t.cor(CASCA); t.cor(CASCA2, (t.n[..., 0] * .6 + t.n[..., 2] * .5 < -.05) | (abs((a % 2.4) - 1.2) < .10)); return t.img
def gomo(osso, c, R, H, flor, topo, n):
    """Um gomo da copa: cupula baixa com a barriga chata. topo: altura do andar em que ele esta, para a luz ser do andar inteiro e nao de cada gomo."""
    (x, y, z), (x0, y0, z0, R0, H0) = c, topo; fase = g.uniform(0, 6)
    def pinta(t):
        an = np.arctan2(t.x - x, t.z - z); r = .10 * abs(np.sin(an * 4.5 + fase)) + .05 * abs(np.sin(an * 11)); h = .55 * (t.y - y) / H + .45 * (t.y - y0) / H0 + .16 * t.n[..., 0] + .10 * t.n[..., 2]
        t.cor(VERDE2); t.cor(VERDE, h > -.10 + r); t.cor(LIMA, h > .22 + r)
        if flor > .4: t.cor(FLOR2, h > .36 + r); t.cor(FLOR, h > .50 + r)
        else: t.cor(rampa('d6ee86'), h > .80 + r)
        return t.img
    m.tubo(osso, [(x, y + H, z, 0, 0), (x, y + H * .82, z, R * .52, R * .52), (x, y + H * .30, z, R * .95, R * .95), (x, y - H * .15, z, R, R), (x, y - H * .42, z, R * .66, R * .66), (x, y - H * .42, z, 0, 0)], pinta, n, livre=True, giro=g.uniform(0, 1), tang=[(0, -1, 0)] * 6)
for i, (x, y, z, R, H, flor) in enumerate(COPAS):
    topo = (x, y, z, R, H); gomo(f'copa{i}', (x, y + H * .12, z), R * .62, H * 1.05, flor, topo, 10); q = 8 if i == 0 else 6; f0 = g.uniform(0, 6)
    for k in range(q): a = f0 + 2 * np.pi * k / q + g.uniform(-.12, .12); w = R * g.uniform(.40, .50) * (.86 if i == 0 else 1); gomo(f'copa{i}', (x + (R - w * .75) * np.sin(a), y - H * g.uniform(.10, .30), z + (R - w * .75) * np.cos(a)), w, H * g.uniform(.72, .90), flor, topo, 8)
    for k in range(3 if i != 4 else 2):                                              # frutos em pontos independentes, sob a beira da frente
        a = (-.75, .1, .85)[k] + g.uniform(-.15, .15); fx, fz = x + R * .72 * np.sin(a), z + R * .72 * np.cos(a); fy = y - H * .22 - g.uniform(.035, .06)
        def fruto(t, fy=fy): t.cor(FRUTO); t.cor(VINHO, (t.n[..., 0] * .7 + t.n[..., 1] * .4 < -.35)); t.cor(rampa('f7a0a0'), (t.u < .3) & (abs(t.v - .35) < .10) & (t.x > fx)); t.cor(VERDE, t.v < .10); return t.img
        m.tubo(f'copa{i}', [(fx, fy + .008, fz, 0, 0), (fx, fy - .004, fz, .021, .021), (fx, fy - .026, fz, .027, .027), (fx, fy - .050, fz, .016, .016), (fx, fy - .062, fz, 0, 0)], fruto, 8, livre=True)
        m.tubo(f'copa{i}', [(fx, fy + .05, fz, .004, .004), (fx, fy, fz, .004, .004)], chapado(VERDE2, VERDE2), 4, livre=True)
TR = [(.01, 0, .02, .150, .135), (-.045, .06, .02, .112, .105), (-.085, .14, .02, .094, .090), (-.060, .23, .01, .084, .082), (.020, .31, .0, .078, .076), (.075, .39, .0, .068, .066), (.060, .47, -.01, .056, .054), (.015, .56, -.01, .044, .044), (-.005, .66, -.01, .036, .036), (.01, .84, 0, .024, .024)]
m.tubo('raiz', TR, tronco, 10, livre=True)
for a, b, r in (((.055, .40, 0), (-.235, .615, .07), .034), ((.062, .36, .0), (.275, .485, .08), .034), ((.02, .53, 0), (.285, .71, -.03), .030), ((.01, .58, -.01), (-.08, .74, -.17), .026)):
    a, b = V(*a), V(*b); c = (a + b) / 2 + V(0, -.035, 0); m.tubo('raiz', [(*a, r, r), (*c, r * .8, r * .8), (*b, r * .5, r * .5)], tronco, 7, livre=True)
for an in (-2.4, -1.3, -.5, .45, 1.35, 2.5):                                         # raizes que abracam a base
    d = V(np.sin(an), 0, np.cos(an)); m.tubo('raiz', [(*(d * .05 + V(-.03, .11, .02)), .034, .034), (*(d * .12 + V(-.03, .045, .02)), .030, .028), (*(d * .20 + V(-.03, .006, .02)), .012, .010)], tronco, 6, livre=True)
for x, z, r in ((-.17, .16, .055), (.12, .19, .042), (.21, .10, .030)):
    m.tubo('raiz', [(x, 0, z, r, r * .8), (x, r * .55, z, r * .92, r * .75), (x + .006, r * .95, z, r * .5, r * .4), (x, r, z, 0, 0)], chapado(PEDRA, PEDRA2, .12), 7, livre=True)
for k in range(26):
    a = g.uniform(-2.9, 2.9); d = V(np.sin(a), 0, np.cos(a)); p = d * g.uniform(.15, .25); h = g.uniform(.05, .085); la = np.cross(d, V(0, 1, 0)) * .010; q = p + d * h * .45 + V(0, h, 0)
    for o in (V(0, 0, 1), V(0, 0, -1)): m.placa('raiz', [p - la, p + la, q], lambda t: t.cor(LIMA if t.v.mean() else VERDE).cor(VERDE, t.v > .55).img, olha=tuple(o), livre=True)
def vento(t): return {f'copa{i}': (1.6 * np.sin(2 * np.pi * t + i * 1.3), 0, 2.2 * np.sin(2 * np.pi * t + i * .9)) for i in range(5)}
m.anim('vento', 3., vento)
if __name__ == '__main__':
    import foto
    from PIL import Image
    m.prepara(); X = m.pose_pontos({}); L = 420; Image.fromarray(np.concatenate([foto.desenha(m, X, a, L, L / 1.08, .49) for a in (0, -40, -90, 180)], 1)).save(sys.argv[1] if len(sys.argv) > 1 else AQUI + '/01_pomareira_prova.png'); print('triangulos', len(m.dados['F']), 'cores', len(np.unique(m.tex.reshape(-1, 3), axis=0)))
