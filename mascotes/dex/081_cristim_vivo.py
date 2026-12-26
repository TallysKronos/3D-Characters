"""081 Cristim refeito do zero pela ficha: galo gordo e bravo de corpo inteirico, peito creme costurado, crista de cinco laminas em leque, asas de tres gomos com manga roxa, amarracao dourada, estilingue e rabo de foice; bico fechado (sem boca).
Medidas lidas na ficha com regua (1 ponto = .0030). Do 081_cristim.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from vivo import *
LA, LAE, VM, VME, RX, RXE, CR, CRE, OU, OUE, TE, TEE, TINTA = map(c1, ('ee7a24', 'c65a16', 'dc2430', 'a01424', '62304a', '452034', 'fdebcb', 'e8c79c', 'f2ae2c', 'c07e1c', '229a92', '16706e', '1c0c14')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro, verm = duas(OU, OUE), duas(VM, VME)
m = Mascote('Cristim', (1024, 1024), 12000, min_tri=300)
bipede(m, (0, .28, 0), (0, .42, 0), (0, .50, 0), (.280, .555, .030), (.325, .490, .120), (.275, .440, .255), (.150, .185, .02), (.152, .130, .02), (.154, .062, .02))
m.osso('crista', 'cabeca', (0, .790, .02)); m.osso('rabo', 'quadril', (0, .430, -.275)); m.osso('fita', 'quadril', (.012, .400, -.300), True); m.osso('funda', 'mao_E', (.185, .425, .365))
# ---- corpo inteirico
OV = suave([(.806, 0, 0), (.794, .085, 0), (.752, .165, 0), (.690, .222, 0), (.605, .264, 0), (.530, .302, 0), (.450, .334, 0), (.360, .356, 0), (.275, .354, 0), (.200, .315, 0), (.145, .235, 0), (.115, .120, 0), (.108, 0, 0)], 2)[:, :2]; raio = lambda y: np.interp(y, OV[::-1, 0], OV[::-1, 1])
def sup(g, y, e=0.): r = raio(y); return V((r + e) * np.sin(np.radians(g)), y, (r * .84 + e) * np.cos(np.radians(g)))
G = np.array([[sup(g, y) if 0 < g < 180 else sup(g, y) * V(0, 1, 1) for g in np.linspace(0, 180, 13)] for y in OV[:, 0]]); cb, qd = degrau(G[..., 1], .42, .58), 1 - degrau(G[..., 1], .20, .36)
def pele(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(LA); t.cor(LAE, (y < .640) & (z < .10) | (y < .628)); r = y < .603; t.cor(RX, r); t.cor(RXE, r & (y < .235 + .1 * np.clip(-z / .3, 0, 1)))
    c = r & (z > 0) & (a < np.interp(y, [.165, .20, .32, .46, .56, .60], [.175, .205, .240, .215, .165, .135])) & (y > .165); t.cor(CR, c); t.cor(CRE, c & (y < .300 + .5 * a * a)); return t.img
couro(m, ['cabeca', 'tronco', 'quadril'], G, np.stack([cb, (1 - cb) * (1 - qd), qd * (1 - cb)], -1), pele, 2.2, (0, .42, 0))
CS = np.array([sup(np.interp(k, [0, 1], [34, -36]), .575 - .385 * k, .0065) for k in np.linspace(0, 1, 19)]); LC = V(.0032, .0034, 0)      # costura do peito: tira sem espessura, para nao ganhar contorno
for a, b in zip(CS, CS[1:]): m.placa('tronco', [a - LC, a + LC, b + LC, b - LC], lambda t: t.cor(c1('b88a5a')).img, lambda t: t.cor(c1('b88a5a')).img, livre=True)
# ---- bico, barbela
m.tubo('cabeca', [(0, .706, .178, .006, .006), (0, .688, .210, .030, .024), (0, .664, .232, .044, .036), (0, .644, .240, .030, .034), (0, .618, .236, .002, .002)], lambda t: (t.cor(OU), t.cor(OUE, t.y < .656 - .22 * abs(t.x)), t.cor(TINTA, abs(t.y - .656 + .22 * abs(t.x)) < .0018), t.img)[-1], 9, tampa=False, dens=2.4)
m.tubo('cabeca', [(.010, .632, .226, .006, .006), (.017, .612, .240, .017, .014), (.021, .592, .246, .021, .017), (.021, .572, .246, .013, .011), (.021, .564, .245, 0, 0)], verm, 9, par=True, tampa=False)
# ---- crista em leque: laminas que abrem para cima e acabam em corte
def cri(b, p, w0, w1, prof, larg, par):
    """Lamina da raiz b ate o topo p; w = meia largura no plano do leque, prof = meia espessura."""
    b, p, l = V(*b), V(*p), uni(V(*larg)); d = p - b; l = uni(l - uni(d) * (l @ uni(d))); fr = np.cross(uni(d), l)
    m.tubo('crista', [(*(b + d * k), w0 + (w1 - w0) * k * q, prof * e * (.62 + .38 * k)) for k, q, e in ((0, 1, .8), (.35, 1, 1), (.70, 1, 1), (.93, 1, .9), (1.0, .80, .45))], lambda t: (t.cor(VM), t.cor(VME, (t.p - b) @ l < -(w0 + (w1 - w0) * ((t.p - b) @ d / (d @ d))) * .30), t.img)[-1], 8, tuple(fr), par, livre=not par, dens=1.2, corte=[l] * 5)
cri((0, .765, .050), (0, .992, -.040), .034, .098, .070, (.35, 0, 1), False); cri((.030, .770, -.020), (.140, .905, -.160), .028, .066, .044, (.45, .35, .8), True); cri((.070, .740, -.070), (.205, .775, -.190), .024, .054, .038, (.2, .9, .3), True)
# ---- amarracao dourada
nos = dict(a=(80, .600), b=(140, .600), c=(120, .345), d=(50, .172)); L_ = lambda g0, y0, g1, y1, n=6: [sup(g0 + (g1 - g0) * k, y0 + (y1 - y0) * k, .012) for k in np.linspace(0, 1, n)]
cinto(m, 'cabeca', [sup(g, .603, .012) for g in (-8, 0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180, 188)], .0085, ouro)
for o, a, b in (('tronco', 'a', 'c'), ('tronco', 'b', 'c'), ('quadril', 'c', 'd')): friso(m, o, L_(*nos[a], *nos[b]), .0085, ouro, True, 6)
friso(m, 'quadril', L_(*nos['d'], 0, .160, 5), .0085, ouro, True, 6); friso(m, 'quadril', L_(*nos['c'], 180, .430), .0085, ouro, True, 6)
def nozinho_(o, c, r, pinta, par=False):
    c = V(*c); g = (c - V(0, c[1], 0)); n = uni(g); l = uni(np.cross(V(0, 1, 0), n))
    for i, j in ((1, 1), (-1, 1), (1, -1), (-1, -1), (0, 0)): bola(m, o, c + l * r * .75 * i + V(0, r * .75 * j, 0) + n * r * .5 * (i == 0), r * .85, pinta, par, 7)
for k, (g, y) in nos.items(): nozinho_('cabeca' if k in 'ab' else 'quadril', sup(g, y, .008), .017, ouro, True)
nozinho_('quadril', (0, .432, -.292), .022, verm)
# ---- asas: manga roxa e tres gomos creme que apontam para a frente
def gomo_(o, pts, h, e):
    P = suave(pts, 2); n = len(P); r = np.interp(np.linspace(0, 1, n), [0, .15, .45, .75, .92, 1], [.45, .80, 1, .94, .66, 0]); m.tubo(o, [(*p, e * k, h * k) for p, k in zip(P, r)], lambda t: (t.cor(CR), t.cor(CRE, (t.n[..., 1] < -.25)), t.img)[-1], 10, H, True, 1.2, tampa=False)
m.tubo('braco', [(.235, .580, -.020, 0, 0), (.262, .572, .000, .040, .040), (.306, .540, .050, .046, .070), (.330, .495, .105, .040, .088), (.330, .478, .130, .030, .080)], duas(RX, RXE), 10, H, True)
m.tubo('antebraco', [(.316, .570, .066, 0, 0), (.318, .555, .068, .034, .036), (.322, .515, .074, .054, .056), (.324, .450, .078, .058, .058), (.322, .400, .078, .050, .050), (.320, .372, .078, .028, .028), (.320, .362, .078, 0, 0)], duas(RX, RXE), 10, (0, 0, 1), True, tampa=False)      # punho roxo que esconde a raiz dos gomos
gomo_('antebraco', [(.318, .415, .075), (.336, .392, .165), (.300, .372, .255), (.238, .372, .305)], .048, .034); gomo_('antebraco', [(.322, .470, .070), (.345, .452, .175), (.300, .436, .290), (.205, .440, .360)], .054, .038); gomo_('mao', [(.315, .535, .070), (.335, .522, .180), (.285, .512, .300), (.180, .520, .372)], .056, .040)
# ---- estilingue na asa esquerda
B = V(.185, .425, .365); f1, f2 = (B + V(s * .062, .115, .02) for s in (1, -1)); vt = lambda a, b, r, p, n=8: friso(m, 'funda', [a, (V(*a) + V(*b)) / 2, b], r, p, False, n); vt(B - V(0, .075, 0), B + V(0, .030, .004), .0150, ouro)
for f in (f1, f2): vt(B + V(0, .018, .004), f, .0140, ouro); vt(f - V(0, .028, .005), f - V(0, .010, .002), .0180, verm); vt(f - V(0, .018, .004), B + V(0, .100, -.012), .0050, verm, 5)
m.tubo('funda', [(*(B + V(0, .102 + .026 * k, -.012)), .026 * w, .020 * w) for k, w in ((-1, 0), (-.1, 1), (.1, 1), (1, 0))], duas(CR, CRE, -.1), 6, livre=True); vt(B + V(0, .006, .004), B + V(0, .032, .004), .0200, verm)
# ---- rabo de foice e etiquetas
def foice(C, w):
    C = suave(C, 3); n = len(C); s = np.linspace(0, 1, n); r = np.interp(s, [0, .25, .55, .80, 1], [.25, .85, 1, .66, 0]) * w; T = uni(np.gradient(C, axis=0)); l = [uni(np.cross(t, V(1, 0, 0))) for t in T]; m.tubo('rabo', [(*c, k, k * .30) for c, k in zip(C, r)], lambda t: (t.cor(TE), t.cor(TEE, t.n[..., 1] < -.45), t.cor(OU, ((t.u < .07) | (t.u > .93)) & (t.v < .9)), t.img)[-1], 8, (1, 0, 0), livre=True, tampa=False, dens=1.4, tang=T, corte=l)
foice([(0, .440, -.285), (-.010, .540, -.330), (-.020, .610, -.410), (-.030, .590, -.500), (-.035, .500, -.560)], .056); foice([(.010, .435, -.290), (.050, .505, -.345), (.080, .540, -.425), (.095, .500, -.500), (.100, .420, -.535)], .050); foice([(-.010, .430, -.290), (-.060, .470, -.350), (-.095, .480, -.425), (-.115, .425, -.485), (-.118, .350, -.505)], .046)
friso(m, 'fita', [(.012, .415, -.300), (.034, .345, -.342), (.046, .262, -.366)], .0060, verm, True, 5); chapa(m, 'fita', [[(.026, .270, -.352), (.048, .274, -.368), (.070, .270, -.384)], [(.024, .215, -.362), (.050, .218, -.380), (.076, .215, -.396)], [(.024, .150, -.372), (.052, .180, -.390), (.080, .150, -.406)]], .009, lambda t: (t.cor(CR), t.cor(VM, t.r > .52 + .22 * abs(t.c - .5)), t.img)[-1], (.6, 0, -1))
# ---- pernas e garras
m.tubo('coxa', [(.150, .215, .02, .054, .056), (.152, .125, .02, .036, .038)], ouro, 9, par=True); m.tubo('canela', [(.152, .150, .02, .032, .034), (.154, .045, .02, .030, .034)], lambda t: (t.cor(OU), t.cor(OUE, (t.v * 4) % 1 < .16), t.img)[-1], 9, par=True, tampa=False)
for a, b in (((.156, .036, .010), (.158, .026, .112)), ((.166, .036, .010), (.222, .026, .078)), ((.144, .036, .010), (.092, .026, .078)), ((.154, .036, .010), (.154, .026, -.056))):
    a, b = V(*a), V(*b); d = uni(b - a); m.tubo('pe', [(*(a - d * .02), .024, .024), (*(a + (b - a) * .5), .024, .026), (*b, .023, .024)], ouro, 8, H, True, tampa=False); m.tubo('pe', [(*(b - d * .012), .018, .019), (*b, .023, .024), (*(b + d * .024 + V(0, -.004, 0)), .016, .018), (*(b + d * .046 + V(0, -.024, 0)), 0, 0)], duas(CR, CRE, -.1), 8, H, True, tampa=False)
src = open(AQUI + '/081_cristim.py', encoding='utf8').read(); exec(compile(src[src.index('ASA = ((.045'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); KO, LAR, GIRO = .490, 1.14, 10; OC = sup(24.5, .690); NO = uni(V(.38, .24, .90))
MED = olho(rv.medidas('cristim', OC, NO, KO, iris=[[160, 92, 40], [110, 54, 20], [58, 24, 12]], longe=4.4), *(lambda e: (e[0] / LAR, e[1]))(eixos(NO, GIRO)))
CARAS = rv.caras(dict(abre=1.30, bravo=.95, pupila=.95, boca=0, sorriso=0), animado=dict(bravo=.35), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico fechado, como na ficha
if __name__ == '__main__': sys.exit(grava(m, __file__, pele, MED, CARAS, tudo=True))
