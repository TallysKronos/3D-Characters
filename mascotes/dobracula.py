"""Dobracula: adulto, cavaleiro vampiro de papel. A espada mora na mao esquerda, plantada no chao como na arte."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa, uni
from dobra import *

m = Mascote('Dobracula', (512, 512), 2400, dz=.20)
bipede(m, (0, 1.26, .22), (0, 1.40, .24), (0, 1.88, .19), (.235, 1.68, .17), (.395, 1.425, .17), (.530, 1.255, .18), (.110, 1.18, .21), (.190, .75, .24), (.245, .16, .20))
m.osso('orelha', 'cabeca', (.06, 2.05, .16), True); m.osso('saia', 'quadril', (.11, 1.30, .27), True); m.osso('capa1', 'tronco', (0, 1.72, .02)); m.osso('capa2', 'capa1', (0, 1.0, -.08)); m.osso('espada', 'mao_E', (.590, 1.175, .19))
def cabeca(t):
    t.cor(NEGRO); f = t.z > .19; t.cor(PAPEL, f & (t.y < 1.988 - .3 * np.clip(.27 - t.z, 0, 1)), luz=t.luz * .5 + .42); t.cor(NEGRO, (abs(t.y - 1.940) < .003) & (t.z > .28), luz=.1)
    x, y, g = t.plano((.050, 2.018, .272), (.55, .2, .8)); t.cor(PRATA, g & (abs(y - .024 - .35 * x) < .006) & (abs(x) < .034), luz=.6); olho(t, (.050, 2.014, .272), (.55, .2, .8), .027, .015, (rampa('b8480c'), rampa('ff9a1e')), bravo=.5, giro=.25, branco=False); return t.img
ouro = lambda t, onde: t.cor(OURO, onde, luz=t.luz * .5 + .40)
def corpo(t):
    a = abs(t.x); t.cor(NEGRO); w = np.interp(t.y, [1.37, 1.58, 1.74], [0, .150, .205]); c = (t.u < .5) & (a < w); t.cor(NEGRO, (t.u < .5) & (t.y < 1.52) & (abs((t.y * 16) % 1 - .5) < .10), luz=.75); t.cor(PAPEL, c, luz=t.luz * .55 + .40); t.cor(PAPEL, c & (abs(a - .055 - .5 * (t.y - 1.45)) < .003), luz=.3)
    risco(t, [((0, 1.375, 0), (.150, 1.58, 0)), ((.150, 1.58, 0), (.205, 1.74, 0))], .0085, OURO, t.u < .5, plano=True); return t.img
def placa_o(ini=0, fim=.90):
    """Placa de armadura: papel com filete de ouro nas pontas da peca."""
    def f(t): papel(t); t.sombra(abs(t.u - .5) < .02, .2); ouro(t, (t.v < ini) | (t.v > fim)); return t.img
    return f
def lamina(t): papel(t); t.cor(PAPEL, t.u < .04, luz=.35); ouro(t, abs(t.u - .5) < .13); return t.img
def perna(t): t.cor(NEGRO); t.cor(PAPEL, t.u < .50 * (1 - abs(t.y - .97) / .17), luz=t.luz * .55 + .38); return t.img   # u: 0 fora, 1 dentro
def greva(t): t.cor(NEGRO); q = np.max([1 - abs(t.y - c) / h for c, h in ((.61, .19), (.36, .12), (.17, .08))], 0); t.cor(PAPEL, t.u < .54 * np.clip(q, 0, 1) ** .6, luz=t.luz * .55 + .38); t.sombra((t.u < .025) & (q > 0), .15); q = np.max([1 - abs(t.y - c) / h for c, h in ((.61, .17), (.36, .11))], 0); t.cor(PAPEL, 1 - t.u < .40 * np.clip(q, 0, 1) ** .7, luz=t.luz * .5 + .30); ouro(t, abs(t.y - .235) < .012); return t.img
def bota(t): t.cor(NEGRO); t.cor(PAPEL, t.z < .185, luz=t.luz * .55 + .36); ouro(t, abs(t.z - .265 + .2 * abs(abs(t.x) - .25)) < .014); return t.img
m.tubo('cabeca', [(0, 1.956, .415, .024, .021), (0, 1.956, .355, .042, .036), (0, 1.972, .295, .052, .047), (0, 2.000, .262, .068, .062), (0, 2.010, .195, .083, .078), (0, 1.995, .115, .070, .070), (0, 1.975, .060, .030, .040)], cabeca, 10, (0, 1, 0), dens=2.1)
m.tubo('cabeca', [(0, 1.970, .395, .020, .011), (0, 1.967, .420, .019, .015), (0, 1.960, .434, .009, .008)], liso(NEGRO, -.15), 6, (0, 1, 0))
bochecha(m, [(.074, 2.000, .235, .014), (.086, 1.905, .240, .030), (.068, 1.775, .265, 0)])
orelha(m, 'orelha_D', [(-.098, 2.020, .185), (-.146, 2.100, .175), (-.066, 2.300, .185), (-.052, 2.085, .200)], (-.012, 2.070, .170), (-.072, 2.100, .080), ((-.095, 2.03, .185), (-.066, 2.300, .185)), .009, quais=(0, 1))
orelha(m, 'orelha_E', [(.098, 2.020, .185), (.128, 2.100, .175), (.100, 2.170, .180), (.066, 2.290, .185), (.052, 2.085, .200)], (.012, 2.070, .170), (.072, 2.100, .080), ((.095, 2.03, .185), (.066, 2.290, .185)), .009, [(.066, 2.290, .192), (.100, 2.160, .200), (.164, 2.150, .170)], (0,))
m.tubo('tronco', [(0, 1.985, .155, .062, .066), (0, 1.830, .175, .070, .076), (0, 1.730, .190, .115, .095)], liso(NEGRO), 8, tampa=False)
m.tubo('tronco', [(0, 1.775, .195, .080, .080), (0, 1.700, .210, .205, .148), (0, 1.570, .235, .178, .158), (0, 1.420, .250, .108, .112), (0, 1.320, .240, .112, .108)], corpo, 10, tampa=False, dens=1.4)
rede(m, 'tronco', [((.140, 1.700), (.004, 1.640)), ((.004, 1.640), (.088, 1.565)), ((.088, 1.565), (.004, 1.420))], .0075); flor(m, 'tronco', (.150, 1.715, .335), .040, (.35, .1, .9), True, 5); flor(m, 'tronco', (0, 1.640, .385), .022); flor(m, 'tronco', (.088, 1.565, .385), .020, (.3, 0, .95), True)
def prega(t):
    """Vincos largos do pano, abrindo em leque dos ombros para a barra."""
    s = abs(t.x) / (.27 + .36 * np.clip((1.75 - t.y) / 1.4, -.1, 1)); return np.where((s * 2.5 + .3) % 1 < .30, -1., .45) * np.where((s * 2.5 + .3) % 1 > .75, .1, 1)
fora = lambda q: lambda t: (t.cor(NOITE, luz=t.luz * .7 + .28 + .16 * prega(t)), borda(t, OURO, .020, q) if q else 0, t.img)[2]
dentro = lambda q: lambda t: (t.cor(SANGUE, luz=t.luz * .5 + .24 + .16 * prega(t)), borda(t, OURO, .020, q) if q else 0, t.img)[2]
# gola alta
b0, b1, b2, g0, g1, g2 = (0, 1.735, .015), (.115, 1.750, .050), (.150, 1.760, .170), (0, 1.985, -.150), (.225, 1.965, -.090), (.325, 1.895, .070)
m.placa('tronco', [b0, b1, g1, g0], fora((2,)), dentro((2,)), olha=(0, 0, -1), par=True); m.placa('tronco', [b1, b2, g2, g1], fora((2,)), dentro((2,)), olha=(.7, -.3, -.5), par=True)
# capa: colunas do meio para a borda, tres fileiras
T_, M_, B_ = [(0, 1.750, -.010), (.150, 1.735, .010), (.285, 1.660, .075)], [(0, 1.0, -.130), (.240, 1.0, -.100), (.460, 1.0, -.020), (.385, 1.0, .065)], [(0, .220, -.280), (.310, .370, -.235), (.645, .370, -.100), (.435, .580, .060)]
N_ = [tuple(V(*a) * .93 + V(*b) * .07 + V(0, 0, .010)) for a, b in zip(M_, [*T_, T_[2]])]   # a barra comeca por dentro da parte de cima: sem fresta ao dobrar
tr = (0, 0, -1); m.placa('capa1', [T_[0], T_[1], M_[1], M_[0]], fora(()), dentro(()), olha=tr, par=True); m.placa('capa1', [T_[1], T_[2], M_[2], M_[1]], fora(()), dentro(()), olha=tr, par=True); m.placa('capa1', [T_[2], M_[3], M_[2]], fora((0,)), dentro((0,)), olha=(1, 0, -.4), par=True)
m.placa('capa2', [N_[0], N_[1], B_[1], B_[0]], fora((2,)), dentro((2,)), olha=tr, par=True); m.placa('capa2', [N_[1], N_[2], B_[2], B_[1]], fora((2,)), dentro((2,)), olha=tr, par=True); m.placa('capa2', [N_[2], N_[3], B_[3], B_[2]], fora((1, 2)), dentro((1, 2)), olha=(1, 0, -.4), par=True)
m.placa('capa2', [(.400, .372, -.200), (.645, .370, -.100), (.560, .190, -.060)], dentro(()), dentro(()), olha=(0, 0, 1), par=True)
# bracos
m.tubo('braco', [(.200, 1.710, .170, .060, .070), (.300, 1.580, .170, .058, .062), (.410, 1.405, .170, .046, .048)], liso(NEGRO), 6, par=True, tampa=False)
m.tubo('braco', [(.255, 1.725, .170, .080, .110), (.330, 1.640, .170, .115, .140), (.385, 1.560, .170, .112, .135)], placa_o(0, .87), 8, par=True, tampa=False); m.tubo('braco', [(.130, 1.790, .175, .040, .070), (.215, 1.785, .172, .085, .135), (.330, 1.695, .170, .120, .160)], placa_o(0, .91), 8, par=True); m.cone('braco', (.270, 1.775, .170), (.385, 1.775, .165), .055, papel, 4, True, achata=1.4, tampa=False)
m.tubo('antebraco', [(.350, 1.485, .170, .056, .058), (.400, 1.425, .170, .078, .076), (.505, 1.290, .176, .046, .048)], placa_o(.20, 1.1), 6, par=True); m.tubo('antebraco', [(.490, 1.312, .176, .060, .058), (.522, 1.270, .178, .058, .056)], liso(OURO, .15), 6, par=True)
m.tubo('mao', [(.515, 1.280, .180, .036, .036), (.575, 1.205, .185, .050, .036), (.600, 1.165, .188, .042, .030)], liso(NEGRO), 6, par=True)
dedos(m, 'mao', [((.595, 1.185, .212), (.640, 1.050, .235)), ((.608, 1.185, .186), (.668, 1.050, .190)), ((.595, 1.185, .160), (.645, 1.055, .150)), ((.560, 1.210, .215), (.545, 1.115, .255))], .019, papel, .5)
# cintura e saiote de placas
m.tubo('quadril', [(0, 1.395, .245, .112, .108), (0, 1.335, .240, .128, .120), (0, 1.280, .230, .138, .125)], placa_o(.16, .80), 8, tampa=False); m.tubo('quadril', [(0, 1.310, .230, .130, .118), (0, 1.200, .215, .150, .125), (0, 1.110, .210, .06, .07)], liso(NEGRO), 8); flor(m, 'quadril', (0, 1.340, .370), .054, petalas=5)
folha(m, 'quadril', [(0, 1.310, .355, .030), (0, 1.185, .385, .062), (0, .975, .370, 0)], .18, (0, .1, 1), lamina)
for p, n in (([(.055, 1.310, .335, .030), (.135, 1.160, .375, .068), (.225, .935, .350, 0)], (.3, .1, 1)), ([(.105, 1.310, .270, .030), (.205, 1.165, .285, .070), (.300, 1.010, .260, 0)], (.8, .3, .5)), ([(.090, 1.310, .140, .035), (.150, 1.150, .080, .082), (.200, .970, .060, 0)], (.5, .2, -1))): folha(m, 'saia', p, .18, n, lamina, True)
# pernas
m.tubo('coxa', [(.075, 1.240, .210, .072, .105), (.125, 1.060, .218, .084, .100), (.170, .860, .232, .062, .072), (.188, .740, .238, .052, .058)], perna, 8, (1, .01, 0), par=True, tampa=False)
m.tubo('canela', [(.185, .885, .262, .030, .030), (.188, .795, .285, .092, .070), (.196, .665, .300, 0, 0)], lambda t: (papel(t), ouro(t, (t.v > .52) & (abs(t.u - .5) < .30)), t.img)[2], 6, par=True)
m.tubo('canela', [(.190, .770, .238, .054, .060), (.206, .630, .222, .082, .086), (.224, .450, .202, .052, .056), (.232, .370, .202, .070, .074), (.244, .160, .200, .050, .058)], greva, 8, par=True, tampa=False)
m.cone('canela', (.214, .540, .270), (.214, .415, .300), .040, papel, 4, True, tampa=False)
pe(m, .250, .125, .375, .092, .135, bota, garra=.036, comp=.105, abre=.030)
# laco de fitas nas costas, para o lado direito
for i, p in enumerate(((-.14, 1.68, -.02), (-.40, 1.70, -.12), (-.55, 1.70, -.20))): m.osso(f'cauda{i + 1}', 'tronco' if i == 0 else f'cauda{i}', p)
cordao(m, 'cauda1', [(-.140, 1.690, -.010), (-.270, 1.640, -.080), (-.395, 1.705, -.120)], .010); cordao(m, 'cauda1', [(-.140, 1.670, -.010), (-.290, 1.580, -.090), (-.395, 1.690, -.120)], .010); flor(m, 'cauda1', (-.140, 1.680, -.025), .028, (0, 0, -1)); flor(m, 'cauda2', (-.400, 1.700, -.120), .032, (0, 0, 1))
tira(m, 'cauda2', 'cauda3', (-.405, 1.705, -.12), (-.555, 1.795, -.180), (-.740, 1.750, -.270), .050); tira(m, 'cauda2', 'cauda3', (-.405, 1.695, -.12), (-.545, 1.620, -.190), (-.735, 1.500, -.290), .054)
# espada: em repouso aponta para a frente (z)
K = V(.590, 1.175, .19); q = lambda x, y, z: tuple(K + V(x, y, z)); X = lambda pts: [(*q(0, 0, z), w, e) for z, w, e in pts]; EIXO = (0, 0, 1); LE = 1.385
m.tubo('espada', X([(.150, .044, .016), (.340, .036, .014), (1.180, .022, .010), (LE, 0, 0)]), lambda t: (papel(t), t.cor(LARANJA, t.u < .10, luz=.6), t.cor(PAPEL, abs(t.u - .5) < .06, luz=.95), t.img)[3], 6, (0, 1, 0), livre=True, dens=.8)
m.tubo('espada', X([(-.045, .020, .020), (.120, .017, .017)]), listras(rampa('5a2a1a', '7c3c22', '9c5530'), rampa('3a1810', '4e2214'), 5), 6, (0, 1, 0), livre=True); m.tubo('espada', X([(-.085, .012, .012), (-.060, .030, .030), (-.035, .016, .016)]), liso(OURO, .1), 6, (0, 1, 0), livre=True)
for s in (1, -1): m.cone('espada', q(.01 * s, 0, .130), q(.150 * s, 0, .175), .032, liso(OURO, .1), 4, frente=(0, 1, 0), achata=.7, tampa=False, livre=True); m.cone('espada', q(.030 * s, 0, .160), q(.085 * s, 0, .225), .026, liso(SANGUE, .2), 4, frente=(0, 1, 0), achata=.6, tampa=False, livre=True)
flor(m, 'espada', q(0, .016, .135), .034, (0, 1, 0)); flor(m, 'espada', q(0, -.016, .135), .034, (0, -1, 0))
E_ = lambda c, f, r: segura(m, 'E', 'espada', EIXO, c, f, r); D_ = lambda c, f: aponta(m, 'D', c, f)
planta = {**E_((.72, -.66, .20), (.10, -.30, .95), (.06, -1, .02)), **D_((.72, -.68, -.10), (.62, -.70, .35))}; leva = {**E_((.60, -.78, .05), (.35, -.55, .75), (.20, -.42, .88)), **D_((.62, -.78, .05), (.45, -.80, .40))}
alto = {**E_((.60, .70, .10), (.10, .95, -.25), (.15, .55, -.82)), **D_((.75, -.55, .35), (.40, -.20, .90)), 'tronco': (-10, 32, 0), 'cabeca': (4, -26, 0)}; corta = {**E_((.10, .05, 1.), (-.30, -.05, .95), (-.45, -.05, .90)), **D_((.75, -.40, -.60), (.60, -.60, -.50)), 'tronco': (18, -34, 0), 'cabeca': (-14, 28, 0)}
fim = {**E_((.45, -.75, .55), (.05, -.55, .85), (.30, .01, .85)), **D_((.35, -.90, .30), (.05, -.98, .25))}
anima_bipede(m, ((.60, -.78, .05), (.45, -.80, .40)), 'garra', 'joelho', passo=24, mexe={'capa1': (3, 0, 0), 'capa2': (6, 0, 2), 'saia': (3, 0, 3), 'orelha': (2, 0, 0)}, tempos={'ataque': 1.3, 'andar': 1.0},
    extra={'andar': lambda f: {'capa1': (9, 0, 0), 'capa2': (9, 0, 0)}, 'queda': lambda f: {'capa1': (5 * min(1, f / .5), 0, 0), 'capa2': (16 * min(1, f / .5), 0, 0)}}, troca=dict(espera=lambda f: planta, andar=lambda f: leva, dano=lambda f: leva, vitoria=lambda f: {**E_((.55, .75, .10), (.05, .99, .05), (.12, .98, .10)), **D_((.75, -.62, .10), (-.30, -.35, .85))}, ataque=chaves((0, planta), (.34, alto), (.48, corta), (.64, corta), (1, planta)), queda=chaves((0, planta), (.55, fim), (1, fim))))

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
