"""Familia do lobo em pele de cordeiro (120 e 126): la creme, losango vermelho na testa, nos de ouro, pingentes de pipa e leques."""
from feras import *
LA, VERM, PELO, OURO, TINTA, REMENDO = rampa('b08a68', 'dcb894', 'f6e2c2', 'fff6e2'), rampa('6c0c10', 'a81418', 'e4242a', 'f85c50'), rampa('16131c', '2a2530', '443d4a', '665e6c'), rampa('8c4e08', 'd08a14', 'f8b82c', 'ffe084'), rampa('0c090e'), rampa('a87044', 'd09c68', 'ecc090')
IRIS = (rampa('b86408'), rampa('fcc028')); la, ve, pe_, ou = liso(LA, .12), liso(VERM, .10), liso(PELO, .10), liso(OURO, .10)
def marca(t, x, y, k=1., onde=True):
    """Losango vermelho vazado; x, y em volta do centro."""
    d = abs(x) / (.075 * k) + abs(y) / (.088 * k); t.cor(VERM, onde & (d < 1) & (d > .42), luz=t.luz * .4 + .46)
def remendo(t, x, y, k=1., onde=True):
    """Quadrado costurado."""
    q = np.maximum(abs(x + .15 * y), abs(y - .15 * x)) / k; t.cor(REMENDO, onde & (q < .036), luz=t.luz * .5 + .40); t.cor(TINTA, onde & (abs(q - .037) < .0035), luz=.1); t.cor(TINTA, onde & (abs(q - .037) < .011) & ((((x + y) / k * 62) % 1) < .22), luz=.1)
def pingente(m, osso, topo, larg, alt, olha=(0, 0, 1), par=False):
    """Pipa de losango pendurada, quatro faces dobradas em vermelho e creme."""
    a, o = V(*topo), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), o)); b, c = a - V(0, alt, 0), a - V(0, alt * .42, 0); q = c + o * larg * .18
    for s in (1, -1): e = c + u * larg * s; [m.placa(osso, [k, e, q] if s * d > 0 else [k, q, e], f, g, tuple(o), par, 1., not par) for k, d, f, g in ((a, 1, ve if s > 0 else la, la), (b, -1, la if s > 0 else ve, ve))]
def leque(m, osso, topo, larg, alt, olha=(1, 0, 0), par=True):
    """Pano pregueado em leque, listrado, pendurado de um no."""
    a, o = V(*topo), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), o)); n = 7; L = [[a + u * larg * s * k - V(0, alt * k * (1 - .10 * abs(s) + (.08 if k == 1 and i % 2 else 0)), 0) + o * (.022 * (i % 2) * k + .02 * k) for i, s in enumerate(np.linspace(-1, 1, n))] for k in (.08, .55, 1.)]
    chapa(m, osso, L, .010, lambda t: (t.cor(LA, luz=t.luz * .5 + .40), t.cor(VERM, ((t.c * 3 + .5) % 1) < .5, luz=t.luz * .5 + .34), t.img)[-1], tuple(o), par, 1.1)
def nozinho(m, osso, c, r, olha=(1, 0, 0), par=False): no_flor(m, osso, c, r * .72, r * .52, ou, olha, par, 4)
def tufo(m, osso, c, r, par=True, k=(1, 1, 1), g=0.):
    """Floco de la em pedra facetada: seis lados, dois aneis."""
    c = V(*c); a = [(-1.02, .30), (-.36, 1.04), (.30, .92), (1.08, .24)]; T = V(np.sin(g) * .5, 1, np.cos(g) * .3); T = uni(T)
    m.tubo(osso, [(*(c + T * r * k[1] * h), r * w * k[0], r * w * k[2]) for h, w in a], lambda t: t.cor(LA, luz=t.luz * .62 + .28).img, 6, (np.sin(g + .4), 0, np.cos(g + .4)), par, livre=not par, tang=[tuple(T)] * 4, dens=.8)
