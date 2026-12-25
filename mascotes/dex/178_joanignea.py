"""178 Joanignea: joaninha-piao que flutua, cupula de lanterna vermelha, armacao de ouro, ponta de broca e laco de fitas."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote
from medidas import *
RUBI, CREM, OURO, NOITE, PONTA, SOL = rampa('740c20', 'b41c34', 'e03448', 'f87880'), rampa('b8987c', 'e4d0b0', 'faf0dc', 'fffdf4'), rampa('8c5010', 'c88018', 'eca828', 'fcd878'), rampa('120c12', '221820', '382a34', '60505c'), rampa('241014', '40202a', '603844', '906470'), rampa('c88410', 'f8b818', 'fcd038', 'fff4b0'); ru, cr, ou, ne, pt = (liso(r, .08) for r in (RUBI, CREM, OURO, NOITE, PONTA))
m = Mascote('Joanignea', (1024, 1024), 6000)
m.osso('tronco', None, (0, .430, 0)); m.osso('laco', 'tronco', (.190, .795, -.170)); m.osso('fita1', 'laco', (.215, .800, -.190)); m.osso('fita2', 'laco', (.215, .785, -.190)); n = 20; R0 = .330
bor = lambda h: .374 + .126 * np.maximum(0, np.cos(h)) ** 1.5                                     # borda da cupula: sobe na frente e mostra o rosto
def casco(t):
    t.cor(RUBI, luz=t.luz * .56 + .28); q = np.stack([t.x, t.y - .42, t.z], -1); q = q / (np.linalg.norm(q, axis=-1, keepdims=True) + 1e-9)
    for h, e, r in ((34, 34, .23), (-34, 34, .23), (92, 24, .26), (-92, 24, .26), (142, 32, .26), (-142, 32, .26)): h, e = np.radians(h), np.radians(e); c = V(np.sin(h) * np.cos(e), np.sin(e), np.cos(h) * np.cos(e)); t.cor(NOITE, np.arccos(np.clip(q @ c, -1, 1)) < r, luz=.22 + .3 * t.luz)
    return t.img
hs = np.linspace(-np.pi, np.pi, n + 1); chapa(m, 'tronco', [[V(R0 * np.cos(k) * np.sin(h), mx(bor(h), .752, np.sin(k)), R0 * np.cos(k) * np.cos(h)) for h in hs] for k in np.radians((0, 20, 40, 60, 78, 89))], .014, casco, (0, 1, 0), False, 1.8)
def rosto(t):
    t.cor(NOITE, luz=t.luz * .5 + .16); a = abs(t.x); f = t.z > 0; e = lambda rx, ry, dy=0: ((a - .100) / rx) ** 2 + ((t.y - .392 - dy) / ry) ** 2 < 1; t.cor(OURO, f & e(.034, .056), luz=.30); t.cor(SOL, f & e(.028, .050), luz=.62 + 3 * (.40 - t.y)); t.cor(SOL, f & e(.010, .016, .020), luz=1.); return t.img
m.tubo('tronco', [(0, .300, 0, .270, .270), (0, .345, 0, .306, .306), (0, .400, 0, .316, .316), (0, .470, 0, .306, .306), (0, .530, 0, .250, .250)], rosto, 18, tampa=False, dens=1.6)
friso(m, 'tronco', [((R0 + .012) * np.sin(h), bor(h), (R0 + .012) * np.cos(h)) for h in hs], .0190, ou, False, 6)
def cone(t): t.cor(OURO, luz=t.luz * .6 + .26); return t.img
for (y0, r0), (y1, r1) in (((.318, .300), (.262, .232)), ((.268, .206), (.196, .160)), ((.202, .136), (.140, .098))): m.tubo('tronco', [(0, y1 - .006, 0, r1 * .5, r1 * .5), (0, y1, 0, r1, r1), (0, y0 - .012, 0, r0, r0), (0, y0, 0, r0 * .94, r0 * .94)], cone, 16)
m.tubo('tronco', [(0, .146, 0, .078, .078), (0, .088, 0, .050, .050)], cone, 12); m.tubo('tronco', [(0, .092, 0, .056, .056), (0, .040, 0, .028, .028), (0, 0, 0, 0, 0)], pt, 10)
# armacao: mastro que cruza por cima, ombros de vara e painel de pipa
T, Q = V(0, .860, .010), V(.190, .795, -.170); f_, b_ = V(0, .512, .344), V(0, .388, -.344)
friso(m, 'tronco', [f_, (0, .640, .300), (0, .760, .170), T], .0165, ou, False, 6); friso(m, 'tronco', [T, (0, .730, -.215), (0, .560, -.330), b_], .0165, ou, False, 6); friso(m, 'tronco', [T, Q], .0150, ou, False, 6); friso(m, 'tronco', [Q, (.232, .600, -.215)], .0150, ou, False, 6); friso(m, 'tronco', [T, (-.150, .775, .0), (-.216, .668, .0)], .0150, ou, False, 6); friso(m, 'tronco', [T, (.150, .775, .06), (.208, .668, .06)], .0150, ou, False, 6)
for a, r in ((T, .046), (f_, .050), (b_, .050), ((.232, .600, -.215), .032), ((-.220, .660, .0), .028), ((.212, .660, .06), .028)): bola(m, 'tronco', a, r, ou, n=10)
A_, B_ = V(.010, .790, -.030), V(.200, .620, -.205); nq = uni(np.cross(Q - T, A_ - T)); nq = nq if nq[2] < 0 else -nq
def painel(t):
    t.cor(CREM, luz=t.luz * .4 + .50); x, y = (t.c - .56) * .24, (t.r - .54) * .15; d, a = np.hypot(x, y), np.arctan2(x, y); g = abs(((a / (2 * np.pi) * 5 + .5) % 1) - .5) * 2; t.cor(RUBI, d < .052 * (1.06 - .62 * g ** 2), luz=.62); t.cor(CREM, d < .010, luz=.9); return t.img
chapa(m, 'tronco', [[mx(T, A_, v), mx(mx(T, Q, .5), mx(A_, B_, .5), v), mx(Q, B_, v)] for v in (0, .5, 1)], .010, painel, tuple(nq), False, 1.6)
bola(m, 'laco', Q, .043, ru, n=10)
def fit(c): return lambda t: (t.cor(c, luz=t.luz * .45 + .40 - .10 * (abs(t.c - .5) < .08)), t.img)[-1]
def fitas(o, pts, w, c): lamina(m, o, [(*p, w * k) for p, k in zip(pts, (.35, .75, 1., 1.05, .95))], .012, fit(c), (-.55, .1, 1), .010, False)
fitas('fita1', [(.205, .805, -.180), (.270, .860, -.215), (.325, .925, -.250), (.385, .965, -.290), (.440, .975, -.330)], .046, RUBI); fitas('laco', [(.210, .795, -.180), (.290, .780, -.225), (.360, .775, -.270), (.430, .790, -.315), (.490, .790, -.355)], .038, CREM); fitas('fita2', [(.205, .780, -.180), (.255, .710, -.215), (.305, .640, -.250), (.360, .585, -.290), (.415, .555, -.325)], .046, RUBI)
FT = lambda a, z=0.: {'laco': (a * .6, 0, z * .5), 'fita1': (a, 0, z), 'fita2': (a, 0, -z)}
def broca(Z):                                                              # sobe, inclina, gira cada vez mais rapido e fura o chao com a ponta; quica e recupera
    g = lambda x, y, z, h, k, F: {'tronco': (x, y, z), 'salto': h, 'pos': (0, 0, k), **F}
    return cena((0, Z), (.16, g(-16, -30, 0, .26, -.10, FT(-20, 10))), (.27, g(-20, -46, 0, .34, -.14, FT(-28, 16))), (.34, g(6, 70, 0, .36, -.04, FT(30, 30)), 'cai'), (.39, g(14, 190, 0, .28, .06, FT(44, 44)), 'reto'), (.44, g(18, 310, 0, .14, .16, FT(52, 50)), 'reto'), (.49, g(16, 430, 0, -.02, .22, FT(56, 52)), 'reto'), (.54, g(12, 550, 0, -.03, .22, FT(50, 48)), 'reto'), (.60, g(-10, 660, 0, .12, .16, FT(20, 26)), 'bate'), (.72, g(-6, 724, 0, .22, .08, FT(-10, 6))), (1, {**Z, 'tronco': (3 * onda(0, 1, .2), 720 + 5 * onda(0, 1, .3), 0)}))
def plana(f): c, s = np.cos(2 * np.pi * f), np.sin(2 * np.pi * f); return {'tronco': (15 + 5 * c, 7 * s, 9 * s), 'salto': .10 + .035 * np.cos(4 * np.pi * f), **FT(26 + 8 * np.cos(4 * np.pi * f - .8), 12 * np.sin(4 * np.pi * f - 1.2))}
anima_voa(m, .12, 20, 2, cenas=dict(ataque=broca, andar=lambda Z: plana), tempos=dict(ataque=1.5, andar=1.1), mexe={'laco': (3, 0, 4), 'fita1': (5, 0, 5), 'fita2': (5, 0, 5)})
if __name__ == '__main__': salva(m, __file__)
