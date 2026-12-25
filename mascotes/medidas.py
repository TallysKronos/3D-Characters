"""Pecas do metodo de medir pela prancha (lote 8 em diante): manopla e greva por medida, laco de duas cores, rabo em varios ossos, vela por contorno."""
from armadura import *
import armadura
from feras import pano2, orla, olho_pele, no
from couraca import veste, cupula, sino
from corpos import *
from cenas import *
from pele import Pele, regua
from pipa import tom, petala, cerejeira
from voo import salva, anima_voa, anima_rasteja
mx = lambda a, b, f: a + (b - a) * f
H = (0, 1, 0)
def membro(m, osso, a, b, rs, esp, pinta, bico=0., n=11, par=True, gira=45, fundo=1.):
    """Manopla ou greva entre dois pontos; rs = [(fracao, raio)]; bico levanta a frente da primeira linha, de fora para dentro."""
    a, b = V(*a), V(*b); w = uni(b - a); u = uni(V(0, 0, 1) - w * w[2]); v = np.cross(w, u); v = v if v[0] > 0 else -v; g = np.radians(gira); th = np.radians(np.linspace(-178, 178, n)) + g
    return chapa(m, osso, [[mx(a, b, k) + (v * np.sin(h) + u * np.cos(h) * fundo) * r - w * bico * (i == 0) * max(0, np.cos(h - g)) for h in th] for i, (k, r) in enumerate(rs)], esp, pinta, (1, 0, .4), par)
def laco2(m, osso, c, k, giro, cima, baixo, miolo, vira=0., cheio=.24):
    """Laco virado para a frente: metade de cima numa cor, de baixo noutra, com bola no meio. giro no plano x-y; vira em volta do eixo vertical."""
    c = V(*c); R = matriz((0, vira, 0)); l, a, z = R @ V(np.cos(giro), np.sin(giro), 0), R @ V(-np.sin(giro), np.cos(giro), 0), R @ V(0, 0, 1)
    def f(t): t.cor(cima, luz=t.luz * .5 + .34); t.cor(baixo, ((t.p - c) @ a) < 0, luz=t.luz * .5 + .36); return t.img
    for s in (1, -1): chapa(m, osso, [[c + l * s * k * u + a * w * k * h + z * cheio * k * np.sin(np.pi * u) * (1 - abs(h)) for h in (-1, 0, 1)] for u, w in ((.06, .12), (.55, .52), (1.0, .66))], k * cheio, f, tuple(z), False)
    bola(m, osso, c + z * .004, k * .25, miolo, n=7)
def rabo(m, pts, ks, r, pinta, pai='quadril', nome='cauda', n=6, afina=1.):
    """Vareta ou cordao solto em ossos cauda1, cauda2...; ks = indices onde cada osso comeca e o ultimo ponto."""
    P = [V(*p) for p in pts]
    for i, (a, b) in enumerate(zip(ks, ks[1:])): m.osso(f'{nome}{i + 1}', pai if i == 0 else f'{nome}{i}', P[a]); friso(m, f'{nome}{i + 1}', P[a:b + 1], r * afina ** i, pinta, False, n)
    return P
def vela(m, osso, dentro, fora, esp, pinta, olha=(0, 0, 1), par=True, meio=1, cheio=.0, dens=1.2):
    """Pano entre duas curvas com a mesma quantidade de pontos; cheio estufa o meio. Na pintura, t.c = 0 na curva de dentro."""
    o = uni(V(*olha)); fs = np.linspace(0, 1, meio + 2); return chapa(m, osso, [[mx(V(*a), V(*b), f) + o * cheio * np.sin(np.pi * f) for f in fs] for a, b in zip(dentro, fora)], esp, pinta, olha, par, dens)
def tufo(m, osso, a, b, c, w, pinta, olha, esp=.010, dobra=.010, par=True, raiz=.7): return lamina(m, osso, [(*a, w * raiz), (*b, w), (*c, .001)], esp, pinta, olha, dobra, par)
def lamina(m, osso, eixo, esp, pinta, olha=(0, 0, 1), dobra=.0, par=True, dens=1.):
    """Como a de armadura.py, mas a espessura afina junto com a ponta."""
    w = np.array([p[3] for p in eixo]); return armadura.lamina(m, osso, eixo, esp * np.where(w < .003, .12, 1.)[:, None, None], pinta, olha, dobra, par, dens)
