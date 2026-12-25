"""186 Riscaz: roedor de papel dobrado, placas facetadas em risca preta e creme, orelhas de folha, barbatana verde e duas rabiolas."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote
from medidas import *
NEGRO, CREM, VERDE, OURO = rampa('18141a', '2c262e', '443c44', '665c66'), rampa('ac8668', 'dab898', 'f6dcc0', 'fff4e4'), rampa('183e28', '2c6440', '4c9060', '80bc8c'), rampa('a85c10', 'e08c20', 'fcb43c', 'fcdc90'); TINTA = rampa('0c080e'); ng, cr, vd, ou = (liso(r, .08) for r in (NEGRO, CREM, VERDE, OURO))
m = Mascote('Riscaz', (1024, 1024), 7000)
quadrupede(m, (0, .440, -.180), (0, .460, .040), (0, .500, .200), (.150, .370, .200), (.200, .235, .225), (.212, .090, .225), (.150, .350, -.260), (.215, .240, -.215), (.215, .090, -.290)); m.osso('orelha', 'cabeca', (.120, .610, .250), True); m.osso('vela', 'quadril', (0, .620, -.120))
dob = lambda c, k=.72, b=.18: (lambda t: (t.cor(c, luz=t.luz * k + b), t.img)[-1])
def corpo(t):
    z, y = t.z, t.y; lz = t.luz; t.cor(NEGRO, luz=lz * .70 + .18); t.cor(CREM, poli(z, y, [(.240, .620), (.100, .700), (-.200, .700), (-.420, .600), (-.200, .560), (.080, .440), (.170, .520)]), luz=lz * .66 + .26); t.cor(NEGRO, abs(y - .600 - .10 * (z + .10)) < .004, luz=.30); t.cor(CREM, poli(z, y, [(-.080, .200), (-.080, .300), (-.300, .420), (-.440, .460), (-.300, .340), (-.200, .200)]), luz=lz * .66 + .26); t.cor(CREM, (y < .300) & (z > .180), luz=lz * .6 + .28); return t.img
m.tubo('tronco', [(0, .470, .300, .100, .120), (0, .460, .180, .215, .205), (0, .455, .030, .245, .210), (0, .440, -.140, .232, .205), (0, .420, -.300, .195, .180), (0, .440, -.420, .070, .070), (0, .450, -.450, 0, 0)], corpo, 6, (0, 1, 0), dens=1.5)
# quilhas do flanco e peito: laminas de papel dobrado
def risca(a, b): return lambda t: (t.cor(a, luz=t.luz * .62 + .28), t.cor(b, t.c > .5, luz=t.luz * .62 + .24), t.img)[-1]
for o, a, b, c, w, n, k in (('tronco', (.120, .640, .240), (.215, .570, .020), (.160, .612, -.400), .090, (.8, .6, 0), risca(CREM, CREM)), ('tronco', (.190, .470, .240), (.262, .440, .130), (.302, .422, .020), .060, (.8, 0, .6), risca(CREM, CREM)), ('tronco', (.140, .380, .290), (.220, .360, .200), (.296, .330, .110), .060, (.7, -.2, .8), risca(CREM, NEGRO)), ('quadril', (.180, .460, -.180), (.236, .430, -.300), (.190, .452, -.470), .062, (1, .2, -.2), risca(CREM, NEGRO))): tufo(m, o, a, b, c, w, k, n, .014, .022)
chapa(m, 'tronco', [[(-.170, .400, .275), (0, .420, .345), (.170, .400, .275)], [(-.110, .290, .290), (0, .280, .345), (.110, .290, .290)], [(0, .172, .280)] * 3], .014, dob(CREM, .62, .30), (0, 0, 1), False); m.tubo('tronco', [(0, .190, .284, .034, .020), (0, .168, .288, .024, .018), (0, .126, .280, 0, 0)], ou, 4, tampa=False)
# cabeca facetada, focinho, dentes e mascara
def cab(t):
    a, y, z = abs(t.x), t.y, np.where(t.z > .44, .44 + (t.z - .44) / .74, t.z); lz = t.luz; t.cor(NEGRO, luz=lz * .70 + .18); t.cor(CREM, y < .470 + .05 * (z - .40) - .34 * np.maximum(.36 - z, 0) + .10 * a, luz=lz * .62 + .30); t.cor(CREM, (a > .030) & poli(z, y, [(.560, .470), (.500, .505), (.400, .600), (.300, .640), (.330, .560), (.430, .500)]), luz=lz * .62 + .30)
    q = lambda P: (a > .040) & poli(z, y, P); t.cor(TINTA, q([(.520, .468), (.500, .508), (.430, .548), (.370, .566), (.366, .500), (.410, .462), (.470, .452)]), luz=0.); w = q([(.508, .472), (.490, .500), (.430, .532), (.382, .546), (.380, .505), (.416, .474), (.470, .463)]); t.cor(CREM, w, luz=1.); t.cor(VERDE, w & (((z - .442) / .040) ** 2 + ((y - .499) / .044) ** 2 < 1), luz=.46 + 5 * (.505 - y)); t.cor(TINTA, w & (((z - .446) / .016) ** 2 + ((y - .500) / .028) ** 2 < 1), luz=0.); t.cor(CREM, w & (((z - .458) / .010) ** 2 + ((y - .516) / .010) ** 2 < 1), luz=1.)
    t.cor(TINTA, (z > .640) & (y > .450), luz=.1); t.cor(TINTA, (z > .42) & (abs(y - .418 - .08 * (z - .5)) < .004), luz=0.); return t.img
m.tubo('cabeca', [(0, .520, .130, .110, .100), (0, .530, .210, .190, .140), (0, .525, .320, .196, .138), (0, .498, .440, .140, .108), (0, .470, .529, .086, .074), (0, .460, .595, .048, .042), (0, .460, .612, .018, .016)], cab, 8, (0, 1, 0), dens=2.6)
m.tubo('cabeca', [(.022, .424, .562, .021, .016), (.022, .350, .572, .020, .010)], dob(CREM, .4, .60), 4, (0, 0, 1), True, giro=np.pi / 4); [tufo(m, 'cabeca', a, b, c, w, dob(k, .62, .28), n, .014, .016) for a, b, c, w, n, k in (((.120, .450, .340), (.200, .420, .280), (.256, .380, .200), .050, (.8, -.2, .6), CREM), ((.150, .530, .280), (.224, .500, .220), (.292, .470, .150), .050, (.8, .1, .6), CREM), ((.100, .400, .420), (.120, .360, .340), (.110, .310, .230), .044, (.8, -.5, .3), CREM))]
# orelhas: a direita em pe, a esquerda tombada para tras
def ore(t): t.cor(CREM, luz=t.luz * .55 + .34); t.cor(VERDE, (t.r > .36) & (t.c > .46), luz=t.luz * .6 + .26); t.cor(NEGRO, (t.c < .30), luz=t.luz * .6 + .20); return t.img
lamina(m, 'orelha', [(.096, .590, .250, .060), (.186, .730, .225, .122), (.232, .830, .200, .096), (.222, .985, .160, .001)], .020, ore, (.75, 0, .85), .026, True, 1.3)
def barb(t): t.cor(VERDE, luz=t.luz * .6 + .28); t.cor(NEGRO, t.r < .30 + .3 * (t.c - .5), luz=t.luz * .6 + .20); return t.img
chapa(m, 'vela', [[(0, .620, -.020), (0, .640, -.180), (0, .600, -.350)], [(0, .800, -.040), (0, .770, -.130), (0, .740, -.235)], [(0, .975, -.065)] * 3], .022, barb, (1, .0, .0), False, 1.3)
# pernas facetadas, punho creme, pata e garras
def perna(os_, P, r):
    P = [V(*q) for q in P]; m.tubo(os_[0], [(*(P[0] + V(-.020, .050, 0)), r[0] * .62, r[0] * .80), (*P[0], r[0], r[0] * 1.25), (*mx(P[0], P[1], .55), r[1] * 1.05, r[1] * 1.25), (*P[1], r[1], r[1] * 1.08)], dob(NEGRO), 6, (0, 0, 1), True); m.tubo(os_[1], [(*(P[1] + V(0, .012, 0)), r[1] * .96, r[1] * 1.04), (*mx(P[1], P[2], .55), r[2], r[2] * 1.05), (*(P[2] + V(0, .020, 0)), r[2] * .94, r[2])], dob(NEGRO), 6, (0, 0, 1), True); m.tubo(os_[1], [(*(P[2] + V(0, .052, 0)), r[2] * 1.05, r[2] * 1.10), (*(P[2] + V(0, .018, 0)), r[2] * 1.22, r[2] * 1.26), (*(P[2] + V(0, -.006, 0)), r[2] * .96, r[2])], dob(CREM, .6, .30), 6, (0, 0, 1), True)
    x, _, z = P[2]; m.tubo(os_[2], [(x, .050, z - .060, .062, .046), (x, .058, z + .010, .088, .056), (x + .002, .044, z + .084, .086, .042), (x + .002, .038, z + .100, .060, .030)], dob(NEGRO), 8, (0, 1, 0), True)
    for d in (-1, 0, 1): a = V(x + d * .052, .040, z + .076 - abs(d) * .016); m.tubo(os_[2], [(*a, .026, .034), (*(a + V(d * .005, -.004, .036)), .023, .028), (*(a + V(d * .010, -.036, .074)), 0, 0)], dob(CREM, .6, .32), 5, (0, 1, 0), True, tampa=False)
perna(('braco', 'antebraco', 'mao'), ((.150, .370, .200), (.200, .235, .225), (.212, .090, .225)), (.108, .094, .072)); perna(('coxa', 'canela', 'pe'), ((.150, .350, -.260), (.215, .240, -.215), (.215, .090, -.290)), (.118, .098, .070))
# duas rabiolas pretas de avesso creme com folha facetada
def fai(t): t.cor(NEGRO, luz=t.luz * .6 + .22); t.cor(CREM, t.u > .58, luz=t.luz * .5 + .38); return t.img
def rab_(nome, P, ks, r):
    P = [V(*q) for q in P]; T_ = uni(np.gradient(np.array(P), axis=0))
    for i, (a, b) in enumerate(zip(ks, ks[1:])): m.osso(f'{nome}{i + 1}', 'quadril' if i == 0 else f'{nome}{i}', P[a]); m.tubo(f'{nome}{i + 1}', [(*q, k, k) for q, k in zip(P[a:b + 1], r[a:b + 1])], fai, 6, (0, 1, 0), tampa=False, livre=True, tang=list(T_[a:b + 1]))
    return P
def gema(o, a, d, k=.200, r=.050): a, d = V(*a), uni(V(*d)); bola(m, o, a, .035, cr, n=8); m.tubo(o, [(*(a + d * .020), .012, .010), (*(a + d * k * .45), r, r * .60), (*(a + d * k), 0, 0)], dob(VERDE, .75, .24), 4, tuple(uni(np.cross(d, V(1, .3, .2)))), tampa=False, livre=True)
bola(m, 'quadril', (0, .425, -.440), .036, cr, n=8)
c1 = rab_('cauda', [(.010, .425, -.450), (.040, .372, -.600), (.050, .380, -.760), (.040, .470, -.860), (.020, .580, -.820), (.010, .640, -.680), (.020, .680, -.540), (.060, .760, -.480), (.080, .840, -.560), (.090, .860, -.620)], (0, 2, 5, 7, 9), (.026, .032, .036, .038, .036, .032, .028, .028, .026, .022)); bola(m, 'cauda2', c1[5], .034, cr, n=8); gema('cauda4', c1[9], (.50, .40, -.80), .230); gema('cauda2', c1[5] + V(0, -.02, .0), (-.10, -1, -.55), .170, .046)
c2 = rab_('fita', [(-.010, .400, -.440), (-.040, .320, -.540), (-.060, .285, -.640)], (0, 2), (.022, .026, .020)); gema('fita1', c2[2], (-.20, -.62, -.72), .200)
rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .6, y * .8, 0), 'cauda3': (a * .5, y * .7, 0), 'cauda4': (a * .4, y * .6, 0), 'fita1': (a * .9, y, 0)}; orl = lambda a, z=0: par('orelha', a, 0, z)
def rasante(Z, pn, P):                                                     # agacha tremendo o rabo, arranca rente ao chao, morde de baixo para cima e derrapa de lado
    arma = {**P((.02, 0, .14, 0), (.02, 0, .14, 0), (.04, 0, .14, 0)), 'baixa': .34, 'leva': -.06, 'quadril': (-6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (6, 0, 0), **orl(-26), **rab(-10, 8), 'vela': (0, 0, 0)}; trava = {**arma, 'baixa': .42, 'leva': -.085, **orl(-36), **rab(-14, -10)}
    corre = {**P((0, .10, .56, 6), (0, .04, .40, 4), (0, 0, -.50, 34)), 'baixa': .34, 'leva': .16, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (12, 0, 0), **orl(-44), **rab(20)}; morde = {**P((.06, 0, .40, 0), (.06, 0, .40, 0), (.04, 0, -.24, 12)), 'baixa': .14, 'leva': .22, 'quadril': (-7, 0, 0), 'tronco': (-9, 0, 0), 'cabeca': (-30, 0, 10), **orl(16), **rab(-24)}; saco = lambda s: {**morde, 'cabeca': (-24, 16 * s, 14 * s), **rab(-16, 12 * s)}
    freia = {**P((.10, 0, .16, 0), (.02, 0, .10, 0), (.10, 0, .06, 0)), 'baixa': .26, 'leva': .10, 'quadril': (0, 16, 0), 'tronco': (0, -8, 0), 'cabeca': (2, -10, 0), **orl(-10), **rab(4, -26)}; return cena((0, Z), (.16, arma), (.30, trava), (.40, corre, 'cai'), (.48, morde, 'bate'), (.56, saco(1)), (.63, saco(-1)), (.80, freia), (1, Z))
trote = marcha4(.74, (.26, .24), .56, 4, 24, 26, .0, (.0, .5, .5, .0), (.12, .05), (0, 0), (3, 5), (4, 3), (0, 4), lambda u: {**orl(8 * np.cos(2 * u(-.12))), 'cauda1': (5 * np.cos(2 * u(-.1)), 9 * np.sin(u(-.1)), 0), 'cauda2': (4 * np.cos(2 * u(-.2)), 10 * np.sin(u(-.2)), 0), 'cauda3': (4 * np.cos(2 * u(-.3)), 9 * np.sin(u(-.3)), 0), 'cauda4': (4 * np.cos(2 * u(-.4)), 8 * np.sin(u(-.4)), 0), 'fita1': (6 * np.cos(2 * u(-.15)), 12 * np.sin(u(-.15)), 0)})
anima_quadrupede(m, 24, nuca=.7, cenas=dict(ataque=rasante, andar=trote), tempos=dict(ataque=1.5, andar=.76), mexe={'orelha': (5, 0, 2)})
if __name__ == '__main__': salva(m, __file__)
