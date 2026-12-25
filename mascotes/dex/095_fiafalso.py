"""095 Fiafalso: raposa esguia de panos enrolados, pipa vermelha no lombo e bandeirolas na cauda."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
PR, CREM, VERM, OURO = rampa('241822', '392b38', '4f4350', '6c5e6c'), rampa('ac9080', 'dcc4a8', 'fdeace', 'fff8ea'), rampa('80121c', 'be1c24', 'ec2a30', 'fc6460'), rampa('9c5c14', 'd89020', 'f4b430', 'ffdc7c')
TINTA = rampa('120a10'); pr, cr, vm, ou = liso(PR, .10), liso(CREM, .08), liso(VERM, .12), liso(OURO, .10)
m = Mascote('Fiafalso', (1024, 512), 4600)
quadrupede(m, (0, .52, -.20), (0, .53, .06), (0, .600, .330), (.080, .500, .270), (.100, .300, .245), (.108, .075, .320), (.078, .500, -.230), (.105, .270, -.330), (.112, .070, -.350)); m.osso('orelha', 'cabeca', (.080, .790, .355), True)
def corpo(t): t.cor(PR, luz=t.luz * .55 + .26); t.cor(CREM, (t.z > .20) & (t.u > .55), luz=.6); return t.img
m.tubo('quadril', [(0, .545, -.360, .040, .045), (0, .545, -.310, .085, .088), (0, .540, -.210, .098, .105), (0, .535, -.060, .082, .085)], corpo, 10, (0, 1, 0)); m.tubo('tronco', [(0, .535, -.090, .080, .084), (0, .530, .060, .090, .098), (0, .520, .200, .098, .120), (0, .540, .300, .082, .105), (0, .560, .350, .050, .070)], corpo, 10, (0, 1, 0))
m.tubo('tronco', [(0, .520, .270, .080, .105), (0, .590, .320, .070, .088), (0, .665, .370, .060, .070)], lambda t: (t.cor(PR, luz=t.luz * .5 + .28), t.cor(CREM, t.u < .30, luz=t.luz * .4 + .46), t.img)[-1], 10, tampa=False)
for a, b, r, p in (((0, .530, .365), (0, .330, .345), .044, False), ((.045, .560, .355), (.040, .420, .385), .036, True), ((.030, .610, .385), (.050, .500, .405), .032, True)): a, b = V(*a), V(*b); mecha(m, 'tronco', a, a + (b - a) * .4 + V(0, 0, .025), b, r, cr, p, .5, 5)
# ---- cabeca fina, focinho comprido
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PR, luz=t.luz * .5 + .32); t.cor(CREM, (y < .615 + .16 * np.clip(z - .47, 0, .12)) & (z > .40), luz=t.luz * .4 + .46); t.cor(VERM, (z > .33) & poli(a, y, [(.070, .650), (.095, .676), (.100, .656), (.150, .680), (.140, .640), (.105, .632), (.092, .640)]), luz=.60)
    olhar(t, (.062, .682, .462), (.62, .12, .77), .031, .027, (rampa('8c4c08'), rampa('f4bc2c')), bravo=.42, cilio=.6, palpebra=.62, tam=.66, pupila=.26, alta=1.6, fino=.0035); t.cor(CREM, (z > .43) & poli(a, y, [(.020, .712), (.030, .738), (.044, .728), (.034, .708)]), luz=.8); t.cor(TINTA, (z > .612) & (y > .618), luz=.0); ym = .590 + .18 * np.clip(.52 - z, 0, .1); t.cor(TINTA, (z > .465) & (z < .615) & (abs(y - ym) < .0030), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .720, .290), (.050, .712, .290), (.078, .675, .290), (.072, .630, .295), (.040, .600, .300), (0, .594, .30)], [(0, .795, .360), (.066, .782, .358), (.112, .705, .352), (.106, .640, .358), (.052, .588, .365), (0, .580, .37)], [(0, .800, .420), (.060, .788, .418), (.108, .705, .405), (.100, .640, .410), (.050, .588, .420), (0, .580, .42)], [(0, .755, .475), (.042, .748, .472), (.078, .692, .455), (.075, .640, .458), (.042, .592, .470), (0, .586, .47)],
    [(0, .700, .520), (.024, .697, .518), (.044, .664, .510), (.044, .628, .510), (.026, .592, .516), (0, .586, .52)], [(0, .662, .580), (.017, .660, .579), (.028, .636, .574), (.028, .612, .572), (.016, .590, .574), (0, .586, .575)], [(0, .645, .628), (.012, .643, .627), (.017, .630, .624), (.016, .616, .620), (.009, .604, .616), (0, .602, .615)], [(0, .628, .640)] * 6], cara, 2.2)
for a, b, r, c in (((.090, .660, .390), (.165, .640, .330), .026, PR), ((.080, .620, .390), (.130, .585, .345), .024, CREM)): a, b = V(*a), V(*b); mecha(m, 'cabeca', a, (a + b) / 2 + V(.006, 0, 0), b, r, liso(c, .10), True, .4, 4)
def ore(t): t.cor(PR, luz=t.luz * .5 + .30); t.cor(VERM, (t.u < .34) & (t.v > .08) & (t.v < .88), luz=.62 - .3 * (t.u > .20)); return t.img
m.tubo('orelha', [(.072, .745, .370, .058, .034), (.090, .830, .355, .062, .030), (.108, .920, .338, .040, .020), (.122, 1.0, .322, 0, 0)], ore, 8, (.35, 0, 1), True, 1.3)
# capuz creme com dois caracois
def cap(t): t.cor(CREM, luz=t.luz * .4 + .46); t.cor(CREM, t.beira < .004, luz=.05); return t.img
chapa(m, 'cabeca', [[(0, .735, .505), (.030, .752, .490), (.080, .742, .462)], [(0, .800, .460), (.060, .800, .440), (.118, .735, .408)], [(0, .822, .400), (.050, .815, .385), (.128, .690, .355)], [(0, .790, .325), (.070, .765, .320), (.125, .640, .310)]], .012, cap, (0, 1, .4))
def car(t): t.cor(CREM, luz=.66 + .2 * (t.u < .5)); return t.img
bola(m, 'cabeca', (.066, .755, .478), .040, cr, True, 8)
def esp(t): x, y, f = t.plano((.066, .755, .478), (.45, .05, .89)); d, g = np.hypot(x, y), np.arctan2(y, x) / (2 * np.pi); t.cor(CREM, luz=.80); t.cor(PR, f & (d < .040) & (abs((d / .018 - g) % 1 - .5) < .12), luz=.60); return t.img
N = uni(V(.45, .05, .89)); u = uni(np.cross(V(0, 1, 0), N)); v = np.cross(N, u); c = V(.066, .755, .478); chapa(m, 'cabeca', [[c + (u * np.cos(g) + v * np.sin(g)) * r + N * (.036 + .010 * (r < .02)) for g in np.linspace(0, 2 * np.pi, 9)] for r in (.004, .026, .046)], .012, esp, tuple(N), True, 2.)
# ---- panos creme com losango e rolinho na barra
def pano_(L, o, lz, rem=None):
    def f(t):
        t.cor(CREM, luz=t.luz * .4 + .46); t.cor(CREM, t.beira < .005, luz=.12); q = lambda k: abs(t.z - lz[1]) / (.036 * k) + abs(t.y - lz[0] - .3 * (t.z - lz[1])) / (.066 * k) < 1; t.cor(VERM, q(1), luz=.62); t.cor(CREM, q(.52), luz=.8)
        if rem: remendo(t, t.z - rem[1], t.y - rem[0], .030, .3)
        return t.img
    chapa(m, o, L, .012, f, (1, .5, 0), True, 1.3)
def rolo(o, a, b, r):
    a, b = V(*a), V(*b); m.tubo(o, [(*a, r, r), (*b, r, r)], cr, 9, (0, 1, 0), True)
    for p, s in ((a, -1), (b, 1)):
        d = uni(b - a) * s; x = uni(np.cross(V(0, 1, 0), d)); y = np.cross(d, x)
        def sp(t, p=p, x=x, y=y): e = t.p - p; A, B = e @ x, e @ y; k, g = np.hypot(A, B), np.arctan2(B, A) / (2 * np.pi); t.cor(CREM, luz=.74); t.cor(PR, abs((k / .017 - g) % 1 - .5) < .13, luz=.5); return t.img
        m.placa(o, [p + d * .002 + (x * np.cos(g) + y * np.sin(g)) * r * 1.05 for g in np.arange(8) * np.pi / 4], sp, None, tuple(d), True, 1.6)
pano_([[(.010, .690, .275), (.060, .700, .330), (.105, .680, .370)], [(.090, .650, .215), (.125, .640, .290), (.140, .625, .360)], [(.150, .540, .150), (.180, .520, .240), (.172, .540, .345)], [(.185, .430, .110), (.212, .390, .200), (.195, .440, .310)]], 'tronco', (.560, .245), (.445, .200)); rolo('tronco', (.182, .415, .095), (.204, .375, .190), .036)
pano_([[(.0, .675, -.165), (.0, .680, -.270), (.0, .640, -.360)], [(.085, .650, -.150), (.092, .650, -.260), (.075, .605, -.370)], [(.150, .570, -.130), (.158, .550, -.240), (.135, .515, -.365)], [(.185, .470, -.150), (.195, .440, -.240), (.180, .420, -.340)]], 'quadril', (.560, -.265)); rolo('quadril', (.190, .425, -.235), (.176, .400, -.345), .038)
# ---- pipa vermelha armada no lombo
T, F, R, L = V(0, .775, .055), V(0, .715, .270), V(0, .705, -.185), V(.140, .570, .050); M = (T + L) / 2
def pi_(t): t.cor(VERM, luz=.52 + .16 * (t.z > .055)); w = abs(t.y - (.675)) / .085 + abs(t.z - .050) / .070 < 1; t.cor(CREM, w, luz=.78); t.cor(CREM, w & (t.z < .05), luz=.55); return t.img
for a, b in ((F, 0), (R, 1)): m.placa('tronco', [T, a, L], pi_, liso(VERM, -.1), (1, .8, .3 - .6 * b), True, 1.4)
for a, b in ((T, F), (T, R), (F, L), (R, L)): friso(m, 'tronco', [a, b], .0115, ou, bool(b[0]), 5)
for p in (T, F, R): no_flor(m, 'tronco', p, .017, .014, ou, (0, 1, 0), k=5)
no_flor(m, 'tronco', L, .017, .014, ou, (1, .3, 0), True)
# ---- pernas
def perna(t): t.cor(PR, luz=t.luz * .55 + .26); t.cor(VERM, (t.u < .40) & (t.u > .12) & (abs(t.y - .355) < .09 * (1 - t.u)), luz=.58); t.cor(CREM, t.y < .225 + .05 * np.cos(t.u * 6.28), luz=t.luz * .4 + .46); return t.img
m.tubo('braco', [(.070, .570, .265, .042, .078), (.088, .440, .262, .044, .064), (.100, .300, .245, .031, .037)], perna, 8, par=True, tampa=False); m.tubo('antebraco', [(.099, .340, .250, .033, .040), (.104, .200, .270, .026, .030), (.108, .070, .318, .033, .037)], perna, 8, par=True, tampa=False)
m.tubo('coxa', [(.066, .580, -.225, .044, .090), (.092, .470, -.215, .054, .092), (.104, .350, -.270, .038, .054), (.106, .255, -.335, .028, .033)], perna, 8, par=True, tampa=False); m.tubo('canela', [(.106, .300, -.322, .031, .040), (.109, .170, -.345, .026, .029), (.112, .065, -.352, .034, .037)], perna, 8, par=True, tampa=False)
for o, x, z in (('mao', .109, .335), ('pe', .113, -.338)):
    m.tubo(o, [(x, .036, z - .058, .034, .030), (x, .050, z - .010, .046, .046), (x, .036, z + .045, .048, .033)], pr, 8, (0, 1, 0), True)
    for d in (-1, 0, 1): m.tubo(o, [(x + d * .028, .030, z + .020, .019, .026), (x + d * .030, .031, z + .064 - abs(d) * .010, .019, .028), (x + d * .030, .020, z + .084 - abs(d) * .012, .010, .015)], pr, 6, (0, 1, 0), True)
# ---- cauda de bandeirolas
Q = [V(0, .600, -.350), V(0, .540, -.450), V(0, .440, -.585), V(0, .300, -.665)]
for i in range(3):
    o = f'cauda{i + 1}'; m.osso(o, 'quadril' if i == 0 else f'cauda{i}', Q[i]); friso(m, o, [Q[i], (Q[i] + Q[i + 1]) / 2 + V(0, .015, -.008), Q[i + 1]], .0105, ou, False, 5); no_flor(m, o, Q[i + 1], .017, .015, ou, (1, 0, 0), k=5); p = Q[i + 1]; h = (.165, .215, .270)[i]; w = h * .30
    def ban(t, p=p): t.cor(CREM, luz=.70); t.cor(VERM, (t.z > p[2] - .004) & (t.y > p[1] - h * .62 + 0 * t.y) | (t.y < p[1] - h * .72), luz=.60); return t.img
    chapa(m, o, [[p + V(0, -.012, .006), p + V(0, -.012, 0), p + V(0, -.012, -.006)], [p + V(0, -h * .58, w), p + V(.012, -h * .5, 0), p + V(0, -h * .58, -w)], [p + V(0, -h * .98, .010), p + V(0, -h, .004), p + V(0, -h * .98, -.004)]], .010, ban, (1, 0, 0), False, 1.2)
def bote_(Z, pn, P):                                                       # sem prancha: rasteja, dispara rente ao chao, morde e chicoteia a cauda
    rabo = lambda a, b, y=0: {'cauda1': (a, y, 0), 'cauda2': (b, y, 0), 'cauda3': (b, y, 0)}; orel = lambda a: par('orelha', a)
    ronda = {**P((.05, 0, .36, 0), (.05, 0, .14, 0), (.05, 0, .10, 0), (.05, 0, -.12, 0)), 'pos': (0, 0, -.10 * pn.L), 'baixa': .30, 'quadril': (3, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (4, 0, 0), **rabo(8, 4), **orel(-26)}
    fundo = {**ronda, 'pos': (0, 0, -.24 * pn.L), 'baixa': .42, 'quadril': (7, 0, 0), 'cabeca': (-6, 0, 0), **rabo(14, 8), **orel(-34)}
    corre = {'leva': .16, 'salto': .07 * pn.H, 'quadril': (-3, 0, 0), 'tronco': (-2, 0, 0), 'cabeca': (4, 0, 0), 'braco_D': (-62, 0, 0), 'braco_E': (-52, 0, 0), **par('antebraco', 0), **par('mao', -8), **par('coxa', 48), **par('canela', 6), **par('pe', 26), **rabo(24, 12), **orel(-40)}
    morde = {**P((.05, 0, .50, 0), (.05, 0, .34, 0), (.05, 0, -.30, 24), (.05, 0, -.46, 28)), 'baixa': .26, 'leva': .20, 'quadril': (5, 8, 0), 'tronco': (6, 12, 0), 'cabeca': (16, 14, 14), **rabo(10, 6, -14), **orel(-10)}
    sacode = {**morde, 'tronco': (4, -12, 0), 'cabeca': (4, -20, -16), **rabo(18, 10, 26)}
    return cena((0, Z), (.18, ronda), (.31, fundo), (.42, corre, 'bate'), (.52, morde, 'cai'), (.61, sacode, 'bate'), (.70, {**sacode, 'baixa': .22}), (.88, {**P((0, .08, .12, 6), (0, 0, .04, 0)), 'baixa': .10, 'leva': .05}), (1, Z))
espreita = marcha4(.98, (.34, .26), .64, 2, 26, 40, 0, (.25, .75, .5, 0), (.14, .02), (1, 2), (4, 7), (3, 4), (2, 3), lambda u: {'cauda1': (4, 10 * np.sin(u()), 0), 'cauda2': (2, 12 * np.sin(u(-.15)), 0), 'cauda3': (2, 14 * np.sin(u(-.3)), 0), **par('orelha', -4 + 3 * np.cos(2 * u(-.2)))})      # sem prancha: a passada da arte
anima_quadrupede(m, 26, bote='mordida', nuca=.6, rabo=30, cenas=dict(ataque=bote_, andar=espreita), tempos=dict(ataque=1.4, andar=1.1), extra=dict(queda=lambda f: {'cauda1': (28 * min(1, f / .1) * max(0, 1 - max(0, f - .4) / .15), 0, 0)}))
if __name__ == '__main__': salva(m, __file__)
