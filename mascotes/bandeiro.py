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
import corpos
from corpos import S
corpos.anima_bipede(m, ((.42, -.78, .42), (.12, -.42, .88)), 'garra', 'frente', passo=30, mexe={'orelha': (0, 0, 5), 'focinho': (4, 0, 0)},
    extra=dict(queda=lambda f: {'cauda1': (-36 * float(np.clip((f - .42) / .20, 0, 1)) ** 2, 0, 0), 'cauda2': (-56 * float(np.clip((f - .44) / .22, 0, 1)) ** 2, 0, 0)}, andar=lambda f: {'focinho': (5 * S(f, 2), 0, 0)}, vitoria=lambda f: {'focinho': (-16 - 8 * S(f, 2, -.1), 0, 0)}, ataque=lambda f: {'focinho': (-14 * float(np.exp(-((f - .5) / .12) ** 2)), 0, 0)}, dano=lambda f: {'focinho': (-16 * float(np.exp(-((f - .16) / .10) ** 2)), 0, 0)}))

if __name__ == '__main__':
    sys.exit(0 if m.salva(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bandeiro.glb')) else 1)
