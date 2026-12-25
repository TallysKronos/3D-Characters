"""Andar com carater, afinado por mon a partir da prancha: `marcha` (dois pes) e `marcha4` (quatro patas). Devolvem a cena para `cenas=dict(andar=...)`."""
from corpos import *
from anima import *

def marcha(m, comp=.9, alto=.28, apoio=.6, calc=16, bico=34, pende=20, lado=.03, baixa=(.08, .05), inclina=5, torce=(8, 18), pende_corpo=(4, 5), cab=-6, acena=1.5, braco=None, mais=None):
    """braco(c): c = 1 com a perna D na frente; devolve {'E': (cima, frente), 'D': (cima, frente[, arma, repouso, rumo])} em direcoes do mundo. mais(c, s, t): pose somada."""
    def g(Z, pn):
        def f(t):
            c, s = np.cos(2 * np.pi * t), np.sin(2 * np.pi * t); R = pn.rola(pes(pisa(t + .5, comp, alto, apoio, calc, bico, pende, lado), pisa(t, comp, alto, apoio, calc, bico, pende, lado)))
            R |= {'baixa': baixa[0] + baixa[1] * np.cos(4 * np.pi * (t - .11)), 'quadril': (inclina * .3, torce[0] * c, -pende_corpo[0] * s), 'tronco': (inclina, -torce[1] * c, pende_corpo[1] * s), 'cabeca': (cab + acena * np.cos(4 * np.pi * (t - .16)), (torce[1] - torce[0]) * c, 0)}
            for l, v in (braco(c) if braco else {'E': ((.35, -.92, .45 * c), (.12, -.80, .30 + .5 * c)), 'D': ((.35, -.92, -.45 * c), (.12, -.80, .30 - .5 * c))}).items(): R = mira(m, R, l, *v)
            return {**R, **(mais(c, s, t) if mais else {})}
        return f
    return g

def marcha4(comp=.9, alto=(.22, .20), apoio=.64, calc=6, bico=30, pende=30, lado=0., fase=(.25, .75, .5, 0), baixa=(.10, .02), inclina=(0, 0), gira=(4, 7), rola=(3, 4), cab=(0, 3), mais=None):
    """fase: bE bD E D (padrao = passo, uma pata por vez). alto: frente, tras. cab: angulo da cabeca e quanto ela acena. mais(u): pose somada; u(d) = angulo do ciclo."""
    def g(Z, pn, P):
        def f(t):
            u = lambda d=0.: 2 * np.pi * (t + d); p = [pisa(t + d, comp, a, apoio, calc, bico, pende, lado) for d, a in zip(fase, (alto[0], alto[0], alto[1], alto[1]))]
            return {**pn.rola(P(*p)), 'baixa': baixa[0] + baixa[1] * np.cos(2 * u(.05)), 'quadril': (inclina[0], gira[0] * np.cos(u()), rola[0] * np.sin(u())), 'tronco': (inclina[1] + np.cos(2 * u(.2)), -gira[1] * np.cos(u(-.1)), -rola[1] * np.sin(u(-.12))),
                    'cabeca': (cab[0] + cab[1] * np.cos(2 * u(-.08)), (gira[1] - gira[0]) * np.cos(u(-.1)), rola[1] * .4 * np.sin(u(-.15))), **(mais(u) if mais else {})}
        return f
    return g

def empunha(m, pose, cD, fD, rumo, cE=None, fE=None, arma='espada', D=(0, 0, 1)):
    """Arma na mao direita (a esquerda ajuda, se vier cE, fE). Em cD, fD, cE, fE e rumo, x positivo = para fora do corpo; no `mira` puro o rumo tem x positivo para a ESQUERDA do mon."""
    return mira(m, mira(m, pose, 'E', cE, fE) if cE else pose, 'D', cD, fD, arma, D, (-rumo[0], rumo[1], rumo[2]))
