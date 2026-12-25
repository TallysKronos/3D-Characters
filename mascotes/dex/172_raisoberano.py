"""172 Raisoberano: tigre-dentes-de-sabre em pe nas quatro patas, leque de cinco velas de ouro nas costas, peitoral em ponta, guizo e rabiola de petalas."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote
from sakura import *
m = Mascote('Raisoberano', (1024, 1024), 12000)
quadrupede(m, (0, .400, -.200), (0, .410, .020), (0, .520, .170), (.120, .360, .170), (.165, .210, .165), (.180, .078, .175), (.120, .360, -.220), (.172, .220, -.200), (.186, .082, -.270))
B = V(0, .500, -.050); PT = [(0, .965, -.050, .100), (.255, .885, -.170, .088), (.430, .735, -.290, .082)]
m.osso('leque', 'tronco', tuple(B)); m.osso('petala', 'leque', tuple(B + V(.02, 0, -.01)), True); m.osso('petalb', 'petala', tuple(B + V(.03, 0, -.02)), True)
p = Pele(m, 3000, .0110, .026)
p.gomo('tronco', [(0, .390, -.355, .070, .070), (0, .385, -.270, .140, .118), (0, .378, -.140, .126, .108), (0, .372, -.010, .128, .114), (0, .388, .120, .148, .134), (0, .410, .215, .104, .112), (0, .430, .270, .050, .060)], [('quadril', 0), ('tronco', 3)], frente=H); p.gomo('pescoco', [(0, .455, .140, .105, .100), (0, .540, .200, .086, .084), (0, .600, .255, .070, .072)], [('tronco', 0), ('cabeca', 1)], .04, frente=H)
p.gomo('braco', [(.118, .384, .160, .084, .108), (.152, .280, .158, .080, .092), (.165, .210, .165, .066, .074)], 'braco', .03); p.gomo('antebraco', [(.165, .210, .165, .066, .074), (.174, .140, .160, .062, .066), (.180, .080, .168, .066, .068)], 'antebraco', .016)
p.gomo('coxa', [(.108, .390, -.240, .092, .118), (.150, .300, -.220, .090, .108), (.172, .220, -.200, .066, .076)], 'coxa', .03); p.gomo('canela', [(.172, .220, -.200, .066, .076), (.180, .150, -.252, .055, .060), (.186, .085, -.270, .062, .064)], 'canela', .016)
for n, d, x, z in (('mao', 'dedo', .182, .175), ('pe', 'dedop', .188, -.270)):
    p.gomo(n, [(x, .044, z - .040, .066, .048), (x + .002, .054, z + .020, .080, .056), (x + .004, .046, z + .070, .078, .046)], n, .016, frente=H); [p.gomo(d, [(x + .004 + q * .050, .044, z + .080 - abs(q) * .012, .035, .043), (x + .005 + q * .056, .033, z + .124 - abs(q) * .016, .030, .032)], n, .004, frente=H) for q in (-1, 0, 1)]
K = 1.36; L, volta = felino(m, p, K, (0, .626, .300), 1.15, RUBI)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(PELO, luz=lz * .64 + .30); t.cor(CARVAO, t.eh('tronco') & (y < .286 + .014 * np.sin(z * 60)) & (z > -.24) & (z < .15), luz=lz * .6 + .22)
    for c in (.150, -.225): t.cor(RUBI, t.eh('braco', 'coxa', 'tronco') & (t.n[..., 0] * np.sign(t.x) > .35) & (abs(z - c) / .040 + abs(y - .340) / .066 < 1), luz=lz * .4 + .42)
    t.cor(CARVAO, t.eh('mao', 'dedo', 'pe', 'dedop') & (y < .078 + .008 * np.sin(z * 90)), luz=lz * .66 + .22); pinta_felino(t, volta, K, RUBI); return t.img
p.faz(couro, [((0, .626, .400), .12, 3.4)])
orelhas(m, L, K); juba(m, L, K, [((.050, .012, .010), (.096, .030, -.010), (.142, .044, -.058), .026, (.5, .4, .7)), ((.054, -.022, .014), (.104, -.030, -.004), (.156, -.040, -.048), .029, (.6, .1, .8)), ((.046, -.056, .014), (.096, -.088, .004), (.146, -.134, -.030), .031, (.6, 0, .8)), ((.030, -.074, .020), (.050, -.116, .014), (.068, -.166, -.010), .023, (.3, -.1, 1)), ((.030, .036, -.030), (.062, .040, -.104), (.078, .022, -.190), .031, (.4, .8, -.2)), ((.050, .006, -.040), (.098, -.014, -.106), (.132, -.062, -.196), .036, (.8, .5, -.2)), ((.056, -.046, -.030), (.114, -.086, -.076), (.152, -.156, -.148), .038, (.9, .2, .0)), ((0, .046, -.050), (0, .034, -.120), (0, -.006, -.205), .036, (0, 1, -.3))])
fio = lambda t: (t.cor(PELO, luz=.32 + .48 * t.r ** .6 + .5 * (t.luz - .5)), t.img)[-1]
for a, b, c, w, o in (((.075, .500, .110), (.158, .456, .050), (.206, .376, -.040), .046, (1, .4, 0)), ((.060, .505, .030), (.140, .486, -.050), (.186, .424, -.150), .044, (.8, .7, 0)), ((.070, .498, -.170), (.156, .462, -.240), (.206, .388, -.320), .046, (1, .5, 0)), ((.040, .505, -.230), (.104, .478, -.330), (.134, .404, -.415), .042, (.6, .7, -.4)), ((0, .505, -.270), (0, .470, -.360), (0, .400, -.420), .036, (0, .7, -.7))): tufo(m, 'tronco' if a[2] > 0 else 'quadril', a, b, c, w, fio, o, .013, .012, a[0] > 0)
# leque: cinco velas em ponta com contorno de ouro
def vela5(osso, T, par_, flor):
    T = V(*T); w = T[3]; T = T[:3]; d = T - B; k = np.linalg.norm(d); d = d / k; o = uni(V(.45 * par_, .0, 1) - d * (V(.45 * par_, 0, 1) @ d)); l = uni(np.cross(d, o)); fr = (0, .14, .34, .56, .76, .90, 1); wd = (.18, .46, .80, 1.0, .82, .46, .0); E, D = ([B + d * k * f + l * s * w * q + o * .02 * np.sin(np.pi * f) for f, q in zip(fr, wd)] for s in (1, -1))
    def f(t):
        l = t.luz * .3; t.cor(PELO, luz=l + .60); t.cor(RUBI, t.r < .56 - .26 * flor - .20 * np.sin(np.pi * t.c) * flor + (.16 * (t.c - .5) + .05 * np.sin(2 * np.pi * t.c)) * (not flor), luz=l + .40)
        if flor: x, y = (t.c - .5) * 2 * w, (t.r - .64) * k; e, a = np.hypot(x, y), np.arctan2(x, y); g = abs(((a / (2 * np.pi) * 5 + .5) % 1) - .5) * 2; t.cor(RUBI, e < .066 * (1.06 - .62 * g ** 2), luz=.62); t.cor(OURO, e < .010, luz=.8)
        return t.img
    vela(m, osso, E, D, .010, f, tuple(o), par_, 1, .014, 1.7); [friso(m, osso, X, .0105, ou, par_, 5) for X in (E, D)]; bola(m, osso, T + d * .004, .0235, ou, par_, 9)
vela5('leque', PT[0], False, True); vela5('petala', PT[1], True, False); vela5('petalb', PT[2], True, False); no(m, 'leque', tuple(B + V(0, .006, .012)), .030, ou, (0, .3, 1))
# coleira, peitoral em ponta e guizo
aro(m, 'tronco', (0, .478, .212), .112, .100, .0150, ru, 14, (0, .72, .70))
def peito(t): t.cor(PELO, luz=t.luz * .4 + .50); x = abs(t.c * 2 - 1); v = t.r + .30 * x; t.cor(RUBI, (v > .46) & (v < .64), luz=t.luz * .4 + .40); t.cor(RUBI, (t.r < .10), luz=t.luz * .4 + .36); return t.img
q = [[(.182, .440, .190), (.108, .440, .306), (0, .436, .338), (-.108, .440, .306), (-.182, .440, .190)], [(.138, .360, .254), (.078, .350, .324), (0, .344, .350), (-.078, .350, .324), (-.138, .360, .254)], [(.068, .262, .306), (.034, .254, .316), (0, .250, .326), (-.034, .254, .316), (-.068, .262, .306)], [(0, .176, .304)] * 5]; chapa(m, 'tronco', q, .012, peito, (0, 0, 1), False, 1.4); friso(m, 'tronco', [q[0][0], q[1][0], q[2][0], q[3][0], q[2][4], q[1][4], q[0][4]], .0110, ou, False, 5); guizo(m, 'tronco', (0, .398, .386), .042)
def rab_petalas(pts, ks, cai, r=.0100, c=.0150, k=.040, comp=.110):
    R = rabo(m, pts, ks, r, ou, n=5)
    for i in cai: o = f'cauda{sum(i > j for j in ks)}'; bola(m, o, R[i], c, ru, n=7); botao(m, o, R[i] + V(0, -c * .7, 0), R[i] + V(0, -c - comp, -.012), k, (1, 0, 0))
    return R
rab_petalas([(0, .440, -.335), (0, .372, -.420), (0, .336, -.520), (0, .352, -.620), (0, .410, -.705), (0, .500, -.765)], (0, 2, 3, 5), (2, 3, 4, 5))
abre = lambda a, i=0.: {'leque': (i, 0, 0), **par('petala', 0, 0, -a), **par('petalb', 0, 0, -a)}; rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .5, y, 0), 'cauda3': (a * .4, y, 0)}
def salto_real(Z, pn, P):                                                  # fecha o leque e senta, empina abrindo as cinco velas, desaba com as patas e crava os sabres
    fecha = {**P((.02, 0, .10, 0), (.02, 0, .10, 0), (.03, 0, .10, 0)), 'baixa': .20, 'leva': -.05, 'quadril': (-6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (12, 0, 0), **abre(-16, -10), **rab(-14)}; fundo = {**fecha, 'baixa': .30, 'leva': -.07, 'quadril': (-12, 0, 0), 'cabeca': (16, 0, 0), **abre(-22, -14)}
    ergue = {**P((.08, .90, .62, -10), (.08, .78, .50, -10), (.04, 0, .16, 0)), 'baixa': .14, 'quadril': (-34, 0, 0), 'tronco': (-14, 0, 0), 'cabeca': (24, 0, 0), **abre(9, 6), **rab(30)}; topo = {**ergue, 'quadril': (-37, 0, 0), 'cabeca': (18, 0, 0)}
    desaba = {**P((.08, 0, .52, 0), (.08, 0, .52, 0), (.04, 0, -.30, 22)), 'baixa': .20, 'leva': .16, 'quadril': (8, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (6, 0, 0), **abre(4, 12), **rab(-18)}; crava = {**desaba, 'baixa': .27, 'cabeca': (24, 0, 0), **abre(-6, 18)}; saco = lambda s: {**crava, 'cabeca': (20, 14 * s, 8 * s)}
    return cena((0, Z), (.15, fecha), (.26, fundo), (.42, ergue, 'bate'), (.50, topo), (.60, desaba, 'cai'), (.65, crava, 'bate'), (.71, saco(1)), (.77, saco(-1)), (.90, {**P((0, .05, .06, 4), (0, 0, .02, 0)), 'baixa': .08, 'leva': .05, **abre(3)}), (1, Z))
anda = marcha4(.72, (.20, .16), .66, 6, 26, 30, .0, (.25, .75, .5, 0), (.10, .02), (0, 0), (2, 3), (2, 3), (2, 4), lambda u: {**abre(2.5 * np.cos(2 * u(-.12)), 3 * np.cos(2 * u(-.1))), 'cauda1': (4 * np.cos(2 * u(-.1)), 9 * np.sin(u(-.1)), 0), 'cauda2': (3 * np.cos(2 * u(-.2)), 11 * np.sin(u(-.2)), 0), 'cauda3': (3 * np.cos(2 * u(-.3)), 12 * np.sin(u(-.3)), 0)})
anima_quadrupede(m, 24, nuca=.8, rabo=16, cenas=dict(ataque=salto_real, andar=anda), tempos=dict(ataque=1.75, andar=1.2), mexe={'petala': (0, 0, 2), 'petalb': (0, 0, 2), 'leque': (2, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
