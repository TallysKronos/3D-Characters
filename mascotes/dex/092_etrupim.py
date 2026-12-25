"""092 Etrupim: lobinho verde e creme de mantilha roxa, vela nas costas e cauda trancada em folhas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from etrusco import *

from cenas import *
m = Mascote('Etrupim', (1024, 512), 4600)
quadrupede(m, (0, .42, -.14), (0, .44, .06), (0, .600, .130), (.092, .420, .180), (.100, .240, .180), (.102, .070, .205), (.100, .410, -.190), (.122, .210, -.250), (.125, .068, -.245)); m.osso('orelha', 'cabeca', (.080, .840, .150), True); m.osso('vela1', 'tronco', (.030, .580, -.010))
def corpo(t): t.cor(VERDE, luz=t.luz * .5 + .30); t.cor(CREM, (t.y < .335) & (t.z > -.16), luz=t.luz * .4 + .36); return t.img
m.tubo('quadril', [(0, .420, -.330, .050, .055), (0, .430, -.290, .100, .098), (0, .430, -.190, .124, .122), (0, .425, -.060, .112, .110)], corpo, 10, (0, 1, 0)); m.tubo('tronco', [(0, .425, -.090, .110, .108), (0, .430, .040, .122, .124), (0, .440, .150, .120, .136), (0, .470, .235, .090, .110), (0, .490, .275, .050, .070)], corpo, 10, (0, 1, 0))
m.tubo('tronco', [(0, .680, .130, .075, .085), (0, .600, .140, .088, .100), (0, .510, .160, .104, .118), (0, .440, .165, .100, .110)], lambda t: (t.cor(VERDE, luz=t.luz * .5 + .30), t.cor(CREM, t.u < .56, luz=t.luz * .4 + .46), t.img)[-1], 11, tampa=False)
cabeca(m, .16, foc=1.22); orelha(m); juba(m)
for a, b, r, p in (((0, .480, .260), (0, .265, .275), .064, False), ((.050, .480, .250), (.050, .345, .275), .042, True)): a, b = V(*a), V(*b); mecha(m, 'tronco', a, a + (b - a) * .4 + V(0, 0, .035), b, r, cr, p, .55, 5)
# ---- mantilha roxa com debrum pessego, em duas partes, e forro verde claro
def pan(base, luz=.50):
    def f(t): t.cor(base, luz=t.luz * .4 + luz * .6); t.cor(PESS, (t.beira < .013) & (t.r > .30), luz=.62); return t.img
    return f
M1 = [[(0, .590, .010), (.075, .578, .040), (.105, .560, .120), (.095, .535, .210), (.012, .470, .312)], [(0, .575, -.040), (.105, .540, .010), (.150, .505, .110), (.142, .480, .220), (.030, .450, .325)], [(0, .560, -.085), (.140, .455, -.015), (.188, .425, .085), (.178, .440, .195), (.060, .440, .318)], [(0, .555, -.105), (.150, .375, -.020), (.196, .400, .080), (.212, .345, .200), (.075, .440, .312)]]
chapa(m, 'tronco', M1, .012, pan(ROXO), (.5, 1, .2), True, 1.1); friso(m, 'tronco', M1[0][1:], .0115, ps, True, 5); bola(m, 'tronco', (0, .462, .326), .024, ps, n=7)
M0 = [[(0, .570, -.050), (.070, .560, -.055), (.115, .500, -.060)], [(0, .572, -.150), (.092, .550, -.150), (.146, .470, -.140)], [(0, .545, -.250), (.095, .515, -.250), (.152, .405, -.225)], [(0, .480, -.335), (.060, .450, -.330), (.105, .400, -.320)]]
def forro(t): t.cor(CREM, luz=.62); t.cor(VERDE, (abs(t.r - .5) < .16 + .3 * (t.c - .5)) , luz=.5); t.cor(PESS, (t.beira < .010) & (t.c > .4), luz=.6); return t.img
chapa(m, 'quadril', [[l[1], tuple(V(*l[2]) + V(.006, 0, 0)), tuple(V(*l[2]) + V(.012, -.130 + .050 * (i in (0, 3)), .0))] for i, l in enumerate(M0)], .009, forro, (1, .3, 0)); chapa(m, 'quadril', [[tuple(V(*p) + V(0, .012, 0)) for p in l] for l in M0], .012, pan(ROXO), (.3, 1, 0), True, 1.1)
# laco no alto das costas
no = V(0, .600, -.045); laco(m, 'tronco', no + V(.050, .012, 0), .030, .0095, ps, (1, 0, .3), .85, 7); laco(m, 'tronco', no + V(-.050, .012, 0), .030, .0095, ps, (1, 0, -.3), .85, 7); bola(m, 'tronco', no, .024, ps, n=6); [friso(m, 'tronco', [no, no + V(.045, -.050, -.030), no + V(.060, -.110, -.025)], .0085, ps, True, 4)]
# ---- vela presa por hastes
A, B, C, D = V(.030, .590, -.030), V(.050, .705, -.110), V(.085, .775, -.330), V(.075, .575, -.240)
def ve(t): t.cor(VERDE, luz=.50); t.cor(CREM, abs(t.c - .45 + .25 * t.r) < .11, luz=.72); return t.img
chapa(m, 'vela1', [[A, A + (D - A) * .5 + V(0, .02, 0), D], [B, (B + D) / 2 + V(.01, .02, .02), D + (C - D) * .35 + V(0, 0, .035)], [B + (C - B) * .55, (B + C + D) / 3 + V(0, .035, -.02), D + (C - D) * .7 + V(0, 0, .030)], [C - V(0, .006, -.02), C - V(0, .010, -.014), C - V(0, .02, -.010)]], .010, ve, (1, 0, 0), False, 1.1)
for q in ([A, B, C], [D, D + (C - D) * .5 + V(0, 0, .040), C]): friso(m, 'vela1', q, .0125 if q[0] is A else .0085, ps, False, 5)
for p, r in ((B, .021), (C, .024), (D, .017)): bola(m, 'vela1', p, r, ps, n=6)
# ---- patas com pulseira
def perna(t): t.cor(VERDE, luz=t.luz * .55 + .28); t.cor(CREM, (t.y < .200) | (abs(t.y - .26) < .05) & (t.u < .30), luz=t.luz * .4 + .46); return t.img
m.tubo('braco', [(.085, .480, .175, .050, .074), (.096, .370, .180, .054, .066), (.101, .235, .180, .038, .044)], perna, 8, par=True, tampa=False); m.tubo('antebraco', [(.100, .275, .180, .040, .048), (.102, .160, .188, .034, .038), (.102, .070, .205, .040, .044)], perna, 8, par=True, tampa=False)
m.tubo('coxa', [(.088, .480, -.180, .054, .090), (.112, .370, -.185, .062, .096), (.122, .275, -.220, .046, .062), (.123, .200, -.250, .036, .042)], perna, 8, par=True, tampa=False); m.tubo('canela', [(.123, .240, -.242, .038, .046), (.125, .150, -.256, .033, .037), (.125, .070, -.246, .040, .044)], perna, 8, par=True, tampa=False)
for o, x, z, zz in (('antebraco', .102, .200, 'mao'), ('canela', .125, -.250, 'pe')):
    braceleta(m, o, (x, .108, z), (x, .138, z), .045, .045, .010, ps); zz = .222 if o == 'antebraco' else -.232; q = 'mao' if o == 'antebraco' else 'pe'
    m.tubo(q, [(x, .040, zz - .062, .036, .032), (x, .055, zz - .010, .052, .050), (x, .040, zz + .045, .054, .036)], cr, 8, (0, 1, 0), True)
    for d in (-1, 0, 1): m.tubo(q, [(x + d * .031, .034, zz + .020, .021, .028), (x + d * .034, .034, zz + .060 - abs(d) * .010, .021, .030), (x + d * .034, .024, zz + .078 - abs(d) * .012, .012, .018)], cr, 6, (0, 1, 0), True); m.tubo(q, [(x + d * .034, .030, zz + .066 - abs(d) * .010, .012, .013), (x + d * .036, .010, zz + .104 - abs(d) * .012, 0, 0)], rx, 4, (0, 1, 0), True, tampa=False)
# ---- cauda trancada e folhas
Q = [(0, .420, -.300, .030), (0, .375, -.355, .026), (0, .335, -.415, .026), (0, .330, -.475, .026), (0, .365, -.520, .022)]; m.osso('cauda1', 'quadril', Q[0][:3]); m.osso('cauda2', 'cauda1', Q[2][:3]); m.osso('fita1', 'cauda2', Q[4][:3])
tranca(m, 'cauda1', [q[:3] for q in Q[:3]], .032, rx, .034); tranca(m, 'cauda2', [q[:3] for q in Q[2:]], .030, rx, .034); bola(m, 'cauda1', Q[1][:3], .036, ps, n=7); bola(m, 'fita1', Q[4][:3], .032, ps, n=7)
def fo(t): t.cor(VERDE, luz=.42 + .24 * (t.c < .5)); t.cor(CREM, abs(t.c - .5) < .05, luz=.7); return t.img
for s, dy in ((1, .150), (-1, .055)): lamina(m, 'fita1', [(0, .372, -.525, .010), (.030 * s, .372 + dy * .55, -.600, .042), (.050 * s, .372 + dy, -.690, .040), (.060 * s, .372 + dy * 1.15, -.790, .003)], .010, fo, (.8 * s, .6, 0), .012, False)
def salto(Z, pn, P):                                                       # as seis poses de dex/pranchas/092_ataque.png
    rabo = lambda a, b=0: {'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0)}; orel = lambda a: par('orelha', a)
    arma = {**P((.05, 0, .55, 0), (.05, 0, .68, 0), (.06, 0, .04, 0)), 'pos': (0, 0, -.20 * pn.L), 'baixa': .16, 'quadril': (18, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-18, 0, 0), **rabo(34, 16), **orel(-14)}
    fundo = {**arma, 'pos': (0, 0, -.28 * pn.L), 'baixa': .22, 'quadril': (20, 0, 0), 'cabeca': (-22, 0, 0)}
    voa = {'leva': .20, 'salto': .30 * pn.H, 'quadril': (-6, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (6, 0, 0), 'braco_D': (-68, 0, -4), 'braco_E': (-58, 0, 4), **par('antebraco', -4), **par('mao', -12), **par('coxa', 50), **par('canela', 6), **par('pe', 30), **rabo(16, 8), **orel(-30), 'vela1': (-10, 0, 0)}
    pousa = {**P((.06, 0, .48, 0), (.05, 0, .66, 0), (.05, .46, .06, 30), (.05, .56, .16, 30)), 'baixa': .06, 'leva': .16, 'quadril': (30, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-24, 0, 0), **rabo(36, 20), **orel(12), 'vela1': (12, 0, 0)}
    freia = {**P((.10, 0, .58, 0), (.10, 0, .70, 0), (.10, 0, .10, 0)), 'baixa': .46, 'leva': .13, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-10, 0, 0), **rabo(52, 26), **orel(-8)}
    return cena((0, Z), (.18, arma), (.29, fundo), (.44, voa, 'bate'), (.55, pousa, 'cai'), (.65, freia, 'bate'), (.74, freia), (.90, {**P((0, 0, .08, 0), (0, .10, .2, 6)), 'baixa': .10, 'leva': .04}), (1, Z))
trota = marcha4(.88, (.42, .30), .56, 4, 28, 40, 0, (0, .5, .5, 0), (.08, .04), (-2, -3), (3, 5), (3, 3), (-2, 4), lambda u: {'cauda1': (10, 12 * np.sin(u()), 0), 'cauda2': (4, 12 * np.sin(u(-.15)), 0), 'vela1': (0, 0, 5 * np.sin(u(-.1))), **par('orelha', 4 * np.cos(2 * u(-.2)))})      # sem prancha
anima_quadrupede(m, 26, nuca=.7, cenas=dict(ataque=salto, andar=trota), tempos=dict(ataque=1.5, andar=.8), mexe={'vela1': (0, 4, 3), 'fita1': (5, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
