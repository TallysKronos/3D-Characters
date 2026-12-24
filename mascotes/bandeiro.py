"""Bandeiro: tamandua-bandeira que carrega a propria bandeira na cauda. Personagem original."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa

AZUL = rampa('16324a', '1f4a66', '2b6786', '3a86a3', '58a8bd', '86cbd2')
CREME = rampa('8c6a4e', 'b8906a', 'd9b88c', 'efd8ae', 'fbeecb')
NOITE = rampa('0d1226', '161d38', '222c4e', '324068')
CORAL = rampa('6e1f33', '9c2d3a', 'c94742', 'e86b4a', 'f7935a')
OURO = rampa('9a5a1c', 'c9832a', 'eab03c', 'fbd566', 'fff0a6')
OSSO = rampa('7d7466', 'aba08a', 'd6cdb4', 'f3eddb', 'ffffff')
R1 = lambda h: rampa(h)

m = Mascote('Bandeiro')
# ---------------------------------------------------------------- ossos
m.osso('quadril', None, (0, .46, 0)); m.osso('tronco', 'quadril', (0, .52, 0)); m.osso('cabeca', 'tronco', (0, .86, .03))
m.osso('focinho', 'cabeca', (0, 1.00, .22)); m.osso('orelha', 'cabeca', (.20, 1.27, -.02), True)
m.osso('braco', 'tronco', (.19, .79, .01), True); m.osso('antebraco', 'braco', (.31, .62, .02), True); m.osso('mao', 'antebraco', (.37, .40, .08), True)
m.osso('coxa', 'quadril', (.12, .42, 0), True); m.osso('canela', 'coxa', (.15, .25, .03), True); m.osso('pe', 'canela', (.155, .10, .0), True)
m.osso('cauda1', 'quadril', (0, .46, -.16)); m.osso('cauda2', 'cauda1', (0, .62, -.42)); m.osso('cauda3', 'cauda2', (0, 1.02, -.52))

# ---------------------------------------------------------------- pintura
def corpo(t):
    t.sombra(np.clip((t.y - .76) / .1, 0, 1), .30).sombra(np.clip((.50 - t.y) / .1, 0, 1), .22).pelo().cor(AZUL)
    barriga = (t.u < .30 + .05 * np.sin(t.y * 60)) & (t.y < .74); t.cor(CREME, barriga)
    d = t.y - (.60 + .30 * t.u)                                     # a faixa diagonal do tamandua
    t.cor(CREME, (abs(d) < .068) & ~barriga); t.cor(NOITE, (abs(d) < .044) & ~barriga); return t.img

def cabeca(t):
    t.sombra(np.clip((.98 - t.y) / .14, 0, 1), .25).pelo().cor(AZUL)
    t.cor(NOITE, (t.u < .10 - .10 * np.clip((1.16 - t.y) / .12, 0, 1)) & (t.y > 1.10) & (t.z > -.1))      # risca da testa
    a, b, f = t.plano((.185, 1.105, .205), (.72, .05, .69)); e = lambda ca, cb, ra, rb: ((a - ca) / ra) ** 2 + ((b - cb) / rb) ** 2 < 1
    t.cor(CREME, f & e(0, -.02, .118, .135))                                                             # mascara clara
    t.cor(R1('0d1226'), f & e(0, 0, .082, .108)); t.cor(R1('ffffff'), f & e(0, -.008, .066, .088))
    t.cor(R1('8a3a12'), f & e(-.008, -.006, .053, .080)); t.cor(R1('e88a1e'), f & e(-.008, -.022, .044, .058)); t.cor(R1('ffd04a'), f & e(-.008, -.045, .030, .026))
    t.cor(R1('0d1226'), f & e(-.008, -.002, .026, .044)); t.cor(R1('ffffff'), f & (e(-.030, .036, .019, .022) | e(.018, -.040, .010, .012)))
    t.cor(R1('0d1226'), f & e(0, 0, .088, .108) & (b > .066 + .25 * a)); t.cor(NOITE, f & (abs(b - .150 - .2 * a) < .014) & (abs(a) < .055)); return t.img

def focinho(t):
    t.sombra(np.clip((.33 - t.z) / .08, 0, 1), .15).cor(CREME); t.cor(AZUL, t.u < .42 - .55 * t.v)
    t.cor(R1('5a3b34'), (abs(t.u - .66) < .035) & (t.v > .42)); t.cor(NOITE, t.v > .86)
    t.cor(R1('0d1226'), (abs(t.u - .30) < .07) & (abs(t.v - .93) < .03)); return t.img

def orelha(t): t.pelo().cor(AZUL); t.cor(CORAL, (t.u < .42) & (t.v < .72) & (t.v > .05)); return t.img
def braco(t): return t.sombra(t.v < .2, .1).sombra(t.v > .85, .15).pelo().cor(AZUL).img
def antebraco(t):
    t.sombra(t.v < .14, .2).pelo().cor(CREME); t.cor(NOITE, abs(t.v - .74 - .05 * np.sin(t.u * 14)) < .11); return t.img
def perna(t): return t.sombra(t.v > .8, .18).pelo().cor(AZUL).img
def canela(t): return t.sombra(t.v < .2, .2).pelo().cor(NOITE).img
def mao(t): return t.sombra(t.v < .15, .15).cor(NOITE).img
def pe(t): t.cor(NOITE); return t.img
def garra(t): return t.sombra(1 - t.v, .35).cor(OSSO, luz=t.luz + .25).img
def pluma(y0, y1):
    """Bandeira: noite na base, coral, ouro na ponta, com recortes em zigue-zague."""
    def f(t):
        h = (t.y - y0) / (y1 - y0) + .05 * abs(((t.u * 5) % 1) - .5) * 2; t.pelo((13, 10), .20).sombra(t.u > .55, .10)
        t.cor(NOITE); t.cor(CREME, h > .20); t.cor(CORAL, h > .25); t.cor(CREME, h > .60); t.cor(OURO, h > .65); return t.img
    return f
P = pluma(.45, 1.72)

# ---------------------------------------------------------------- pecas
m.tubo('quadril', [(0, .60, 0, .10, .09), (0, .53, 0, .185, .165), (0, .43, -.01, .18, .165), (0, .35, 0, .08, .08)], corpo, 8)
m.tubo('tronco', [(0, .91, .02, .08, .08), (0, .83, .01, .155, .13), (0, .72, .01, .195, .165), (0, .60, .02, .205, .185), (0, .49, .01, .15, .14)], corpo, 10)
m.tubo('cabeca', [(0, 1.42, -.03, 0, 0), (0, 1.37, -.02, .15, .15), (0, 1.25, 0, .255, .245), (0, 1.10, .02, .275, .265), (0, .96, .03, .225, .225), (0, .87, .03, .10, .11)], cabeca, 10, dens=1.45)
m.tubo('focinho', [(0, 1.03, .16, .15, .125), (0, 1.01, .32, .115, .095), (0, .965, .48, .078, .066), (0, .90, .62, .058, .050), (0, .865, .675, .045, .036)], focinho, 8, (0, 1, 0), dens=1.2)
m.tubo('orelha', [(.17, 1.22, -.02, .045, .03), (.235, 1.36, -.03, .085, .038), (.295, 1.46, -.05, .055, .025), (.335, 1.53, -.06, 0, 0)], orelha, 6, par=True)
m.tubo('braco', [(.13, .82, .0, .05, .05), (.19, .79, .01, .078, .075), (.27, .68, .02, .066, .064), (.33, .60, .02, .045, .045)], braco, 6, par=True)
m.tubo('antebraco', [(.29, .65, .02, .05, .05), (.32, .59, .03, .085, .082), (.36, .46, .06, .108, .100), (.375, .39, .08, .070, .066)], antebraco, 8, par=True)
m.tubo('mao', [(.365, .43, .07, .055, .055), (.378, .37, .09, .078, .070), (.382, .30, .11, .062, .050)], mao, 6, par=True)
for dx, dz, c in ((-.045, .03, .15), (.0, .045, .20), (.045, .03, .15)): m.cone('mao', (.382 + dx, .325, .10 + dz * .6), (.382 + dx * 1.3, .325 - c, .18 + dz), .027, garra, 4, True)
m.tubo('coxa', [(.09, .49, .0, .06, .07), (.125, .42, .01, .100, .115), (.15, .31, .03, .088, .092), (.155, .23, .03, .05, .05)], perna, 6, par=True)
m.tubo('canela', [(.15, .28, .02, .058, .058), (.155, .17, .01, .062, .064), (.158, .08, .0, .058, .060)], canela, 6, par=True)
m.tubo('pe', [(.158, .065, -.085, .060, .055), (.160, .075, .02, .085, .074), (.165, .055, .15, .092, .054), (.166, .036, .205, .065, .034)], pe, 6, (0, 1, 0), par=True)
for dx in (-.055, 0, .055): m.cone('pe', (.166 + dx, .035, .18), (.166 + dx * 1.35, .012, .285 - abs(dx) * .4), .027, garra, 4, True, frente=(0, 1, 0))
m.tubo('cauda1', [(0, .47, -.08, .05, .05), (0, .48, -.20, .085, .08), (0, .55, -.35, .11, .09), (0, .66, -.45, .10, .07)], P, 6, (0, 1, .3))
m.tubo('cauda2', [(0, .57, -.41, .07, .05), (0, .70, -.47, .20, .085), (0, .88, -.52, .29, .095), (0, 1.06, -.54, .27, .075)], P, 8)
m.tubo('cauda3', [(0, .98, -.53, .22, .06), (0, 1.12, -.55, .33, .095), (0, 1.32, -.55, .33, .085), (0, 1.52, -.51, .21, .06), (0, 1.74, -.43, 0, 0)], P, 8)
for y, x, c, a in ((.78, .20, .20, .13), (.95, .22, .22, .16)): m.cone('cauda2', (x, y, -.52), (x + c, y + a, -.50), .085, P, 4, True, achata=.5)
for y, x, c, a in ((1.16, .26, .22, .17), (1.33, .25, .20, .22), (1.50, .14, .16, .24)): m.cone('cauda3', (x, y, -.54), (x + c, y + a, -.49), .095, P, 4, True, achata=.5)

# ---------------------------------------------------------------- animacoes
S = lambda f, k=1, d=0: np.sin(2 * np.pi * (f * k + d))
def chaves(*q):
    """Quadros-chave (tempo 0..1, pose) com chegada suave."""
    def f(t):
        i = max(0, min(len(q) - 2, sum(t >= k[0] for k in q) - 1)); (a, A), (b, B) = q[i], q[i + 1]; w = min(1, max(0, (t - a) / (b - a))); w = w * w * (3 - 2 * w)
        return {o: tuple(np.array(A.get(o, (0, 0, 0))) * (1 - w) + np.array(B.get(o, (0, 0, 0))) * w) for o in A.keys() | B.keys()}
    return f
BASE = {'braco_E': (-14, 0, 6), 'braco_D': (-14, 0, -6), 'antebraco_E': (-28, 0, 0), 'antebraco_D': (-28, 0, 0)}
def mais(*ds):
    r = {}
    for d in ds:
        for k, v in d.items(): r[k] = tuple(np.array(r.get(k, (0, 0, 0))) + v)
    return r
def espera(f):
    a = S(f); b = S(f, 1, -.15); c = S(f, 1, -.3)
    return mais(BASE, {'tronco': (2 + 2 * a, 0, 0), 'cabeca': (-2 - 2 * b, 0, 3 * S(f, 1, .1)), 'focinho': (4 * c, 0, 0), 'braco_E': (0, 0, 3 * a), 'braco_D': (0, 0, -3 * a), 'orelha_E': (0, 0, 5 * c), 'orelha_D': (0, 0, -5 * c),
                       'cauda1': (0, 0, 4 * a), 'cauda2': (3 * b, 0, 6 * b), 'cauda3': (4 * c, 0, 8 * c)})
def andar(f):
    a = S(f); e, d = S(f, 1, .25), S(f, 1, .75); j = lambda x: 38 * max(0, x)
    return {'quadril': (0, 6 * a, 0), 'tronco': (7, -12 * a, 0), 'cabeca': (-5, 6 * a, 0), 'focinho': (5 * S(f, 2), 0, 0), 'coxa_E': (-30 * a, 0, 0), 'coxa_D': (30 * a, 0, 0), 'canela_E': (j(e), 0, 0), 'canela_D': (j(d), 0, 0),
            'pe_E': (8 * a, 0, 0), 'pe_D': (-8 * a, 0, 0), 'braco_E': (30 * a - 10, 0, 5), 'braco_D': (-30 * a - 10, 0, -5), 'antebraco_E': (-35, 0, 0), 'antebraco_D': (-35, 0, 0), 'cauda1': (0, 6 * a, 0), 'cauda2': (0, 0, 7 * S(f, 1, -.12)), 'cauda3': (0, 0, 10 * S(f, 1, -.25)),
            'orelha_E': (-10 * S(f, 2), 0, 0), 'orelha_D': (-10 * S(f, 2), 0, 0)}
ataque = chaves((0, BASE), (.28, {'pos': (0, 0, -.06), 'tronco': (-14, -38, 0), 'cabeca': (6, 28, 0), 'braco_D': (-150, 0, -25), 'antebraco_D': (-60, 0, 0), 'braco_E': (-40, 0, 10), 'antebraco_E': (-60, 0, 0), 'cauda2': (0, 0, 14), 'cauda3': (0, 0, 18), 'coxa_D': (12, 0, 0), 'coxa_E': (-12, 0, 0)}),
                (.44, {'pos': (0, 0, .16), 'tronco': (24, 42, 0), 'cabeca': (-22, -30, 0), 'focinho': (-14, 0, 0), 'braco_D': (-50, 0, 28), 'antebraco_D': (-12, 0, 0), 'braco_E': (35, 0, 22), 'antebraco_E': (-30, 0, 0), 'cauda2': (0, 0, -18), 'cauda3': (0, 0, -26), 'coxa_D': (18, 0, 0), 'coxa_E': (-26, 0, 0), 'canela_E': (20, 0, 0)}),
                (.62, {'pos': (0, 0, .16), 'tronco': (26, 46, 0), 'cabeca': (-24, -34, 0), 'braco_D': (-44, 0, 32), 'antebraco_D': (-10, 0, 0), 'braco_E': (38, 0, 24), 'antebraco_E': (-30, 0, 0), 'cauda2': (0, 0, -10), 'cauda3': (0, 0, -12), 'coxa_D': (18, 0, 0), 'coxa_E': (-26, 0, 0), 'canela_E': (20, 0, 0)}), (1, BASE))
dano = chaves((0, BASE), (.18, {'pos': (0, 0, -.12), 'tronco': (-22, 10, 0), 'cabeca': (-24, -8, 8), 'focinho': (-16, 0, 0), 'braco_E': (-50, 0, 45), 'braco_D': (-50, 0, -45), 'antebraco_E': (-20, 0, 0), 'antebraco_D': (-20, 0, 0), 'orelha_E': (-35, 0, 0), 'orelha_D': (-35, 0, 0), 'cauda2': (18, 0, 0), 'cauda3': (20, 0, 0)}),
              (.45, {'pos': (0, 0, -.08), 'tronco': (14, 0, 0), 'cabeca': (12, 0, -5), 'braco_E': (-30, 0, 8), 'braco_D': (-30, 0, -8), 'antebraco_E': (-50, 0, 0), 'antebraco_D': (-50, 0, 0), 'cauda3': (-10, 0, 0)}), (1, BASE))
def vitoria(f):
    h = max(0, S(f, 2)); a = S(f, 2, -.1)
    return {'salto': .16 * h, 'tronco': (-6, 0, 0), 'cabeca': (-14, 0, 8 * S(f)), 'focinho': (-14 - 8 * a, 0, 0), 'braco_E': (10, 0, 88 + 12 * a), 'braco_D': (10, 0, -88 - 12 * a), 'antebraco_E': (0, 0, 22), 'antebraco_D': (0, 0, -22), 'coxa_E': (-24 * h, 0, 8 * h), 'coxa_D': (-24 * h, 0, -8 * h), 'canela_E': (44 * h, 0, 0), 'canela_D': (44 * h, 0, 0),
            'cauda2': (0, 0, 14 * S(f, 1, -.1)), 'cauda3': (0, 0, 20 * S(f, 1, -.2)), 'orelha_E': (0, 0, -10 * a), 'orelha_D': (0, 0, 10 * a)}
CAIDO = {'pos': (0, 0, .05), 'quadril': (78, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (-22, 24, 0), 'focinho': (-14, 0, 0), 'braco_E': (-130, 0, 30), 'braco_D': (-130, 0, -30), 'antebraco_E': (-10, 0, 0), 'antebraco_D': (-10, 0, 0), 'coxa_E': (6, 0, 8), 'coxa_D': (6, 0, -8), 'pe_E': (60, 0, 0), 'pe_D': (60, 0, 0), 'cauda1': (-88, 0, 0), 'cauda2': (-72, 0, 0), 'cauda3': (-8, 0, 0)}
queda = chaves((0, BASE), (.25, {'pos': (0, 0, -.05), 'tronco': (-16, 0, 0), 'cabeca': (-16, 0, 0), 'braco_E': (-20, 0, 40), 'braco_D': (-20, 0, -40)}), (.6, CAIDO), (1, CAIDO))
for n, d, f in (('espera', 2.4, espera), ('andar', .9, andar), ('ataque', 1.2, ataque), ('dano', .9, dano), ('vitoria', 1.6, vitoria), ('queda', 1.8, queda)): m.anim(n, d, f)

if __name__ == '__main__':
    sys.exit(0 if m.salva(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bandeiro.glb')) else 1)
