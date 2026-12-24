"""Anubitie: chacal juiz que carrega a balanca nos ombros. Medidas tiradas de refs/anubitie_volta.png (300 px = 1 unidade)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa, vira, qmul, chaves, quat

INDIGO = rampa('14122a', '1e1b3a', '2b284d', '3b3763', '524d80')
OURO = rampa('83460f', 'b87420', 'dd982b', 'f6bd42', 'ffdf86')
RUBI = rampa('520a24', '7d1131', 'a5163a', 'c92446', 'e8506a')
VINHO = rampa('43081f', '6b0f2f', '8c173c', 'a8264c')
CREME = rampa('86685a', 'b3927a', 'd6b996', 'efdcba', 'fbf0d8')
um = lambda h: rampa(h)
PRETO, BRANCO = um('0c0a18'), um('ffffff')

m = Mascote('Anubitie', (256, 512), 1500)
# ---------------------------------------------------------------- ossos
m.osso('quadril', None, (0, 1.12, 0)); m.osso('tronco', 'quadril', (0, 1.24, 0)); m.osso('cabeca', 'tronco', (0, 1.58, 0)); m.osso('veu', 'cabeca', (0, 1.82, -.05))
m.osso('orelha', 'cabeca', (.08, 1.86, -.02), True); m.osso('braco', 'tronco', (.15, 1.49, 0), True); m.osso('antebraco', 'braco', (.245, 1.285, .0), True); m.osso('mao', 'antebraco', (.43, 1.10, .02), True)
m.osso('vara', 'tronco', (0, 1.573, -.03)); m.osso('prato', 'vara', (.417, 1.573, -.03), True)
m.osso('coxa', 'quadril', (.08, 1.08, 0), True); m.osso('canela', 'coxa', (.135, .60, .02), True); m.osso('pe', 'canela', (.185, .14, 0), True)
m.osso('saia_f', 'quadril', (.07, 1.18, .10), True); m.osso('saia_l', 'quadril', (.12, 1.18, 0), True); m.osso('saia_t', 'quadril', (.07, 1.16, -.09), True); m.osso('faixa', 'quadril', (.12, 1.18, .12))
m.osso('cauda1', 'quadril', (0, 1.08, -.09)); m.osso('cauda2', 'cauda1', (0, .90, -.40))
m.pendura = ['prato_E', 'prato_D']

# ---------------------------------------------------------------- pintura
liso = lambda r, claro=0: (lambda t: t.cor(r, luz=t.luz + claro).img)
def tronco(t):
    t.sombra(t.y < 1.27, .2).cor(INDIGO); v = t.y - 1.52 + .45 * abs(t.x)
    t.cor(OURO, (t.y > 1.525) | ((abs(t.y - (1.535 - .5 * (.12 - abs(t.x)))) < .012) & (t.u < .5)))           # gola
    b = t.y - (1.285 + .55 * abs(t.x)); t.cor(RUBI, (b > 0) & (b < .075) & (t.y < 1.40)); t.cor(OURO, abs(b) < .017); return t.img
def pescoco(t): t.sombra(t.v < .3, .3).cor(INDIGO); t.cor(OURO, t.y < 1.565, luz=.65); return t.img
def rosto(t):
    t.cor(INDIGO); t.cor(CREME, (t.y < 1.745 - .10 * (t.z < .06)) & (t.u < .55) & (t.y > 1.67))
    a, b, f = t.plano((.066, 1.787, .100), (.62, .08, .78)); c, s = np.cos(.38), np.sin(.38); a, b = a * c + b * s, -a * s + b * c
    e = lambda x, y, rx, ry: f & (((a - x) / rx) ** 2 + ((b - y) / ry) ** 2 < 1)
    t.cor(OURO, f & (abs(b - .036) < .010) & (a > -.055) & (a < .085)); t.cor(OURO, f & (abs(b + .027 + .1 * a) < .006) & (a > .0) & (a < .075))
    t.cor(PRETO, e(0, 0, .046, .025)); t.cor(BRANCO, e(.002, -.002, .037, .017)); t.cor(um('7a0f2c'), e(-.004, 0, .020, .019)); t.cor(um('e8304f'), e(-.004, -.005, .015, .012)); t.cor(PRETO, e(-.004, 0, .006, .015)); t.cor(BRANCO, e(-.012, .007, .006, .005))
    t.cor(PRETO, e(0, .010, .047, .016) & (b > .011)); return t.img
def focinho(t):
    t.cor(CREME); t.cor(INDIGO, t.u < .50 - .12 * t.v); t.cor(PRETO, (t.v > .84) & (t.u < .5)); t.cor(um('5b2a35'), (abs(t.u - .64) < .028) & (t.v > .40) & (t.v < .97)); return t.img
def veu(t):
    t.luz = .60 + .12 * (t.n @ np.array([0, .8, .5])); t.sombra(abs((t.u * 5) % 1 - .5) < .07, .22).cor(CREME); t.cor(RUBI, t.v > .95, luz=.4); return t.img
def orelha(t):
    y = t.y - .35 * (t.x - .1); t.luz = np.full(t.u.shape, .72); t.sombra(abs(y - 2.08) < .006, .25).sombra(abs(y - 1.93) < .005, .25)
    t.cor(CREME); t.cor(RUBI, y > 2.00); d = np.minimum(np.minimum(t.borda[1], t.borda[2]), t.borda[3]); t.cor(OURO, d < .016); t.cor(OURO, t.y > 2.19, luz=.55 + .3 * (t.borda[3] < .02)); return t.img
def orelha_osso(t): t.cor(INDIGO); t.cor(OURO, t.y > 2.22); return t.img
def gema(t): return t.cor(RUBI, luz=t.luz * .55 + .36 * (1 - t.u) + .05 * t.v).img
def atadura(t): return t.sombra(((t.v * 5 + t.u * .8) % 1) < .2, .32).cor(CREME, luz=t.luz - .02).img
def pano(barra=(), forro=(), larg=.022, ponta=0):
    """Creme com pregas; barra = bordas com fio de ouro; forro = bordas com faixa rubi larga."""
    def f(t):
        t.luz = np.full(t.u.shape, .70); t.sombra(abs(((t.u + .12 * t.v) * 3) % 1 - .5) < .07, .24).sombra(t.v < .10, .2).cor(CREME)
        for i in forro: t.cor(RUBI, t.borda[i] < .075, luz=.62)
        if ponta: t.cor(RUBI, t.y < ponta, luz=.62); t.cor(OURO, abs(t.y - ponta) < .014, luz=.66)
        for i in barra: t.cor(OURO, t.borda[i] < larg, luz=.66)
        return t.img
    return f
def forro(t): return t.cor(RUBI, luz=.40 - .15 * (abs(((t.u) * 3) % 1 - .5) < .08)).img
def tanga(t): t.cor(RUBI, luz=.62); t.cor(OURO, np.minimum(np.minimum(t.borda[1], t.borda[2]), 9) < .030, luz=.68); return t.img
def faixa(t): return t.cor(VINHO, luz=.60 - .28 * (abs(((t.u + .3 * t.v) * 2.5) % 1 - .5) < .08) + .15 * (t.v > .5)).img
def cinto(t): return t.sombra(np.sin(t.v * 9 + t.u * 7) > .7, .25).cor(VINHO).img
def cauda(t):
    t.cor(INDIGO); d = t.v - .80 + .22 * abs(t.u - .5); t.cor(OURO, d > 0); return t.img
def barbatana(t): t.cor(CREME, luz=.72 - .2 * (abs(((t.u + t.v * .5) * 3) % 1 - .5) < .07)); t.cor(RUBI, (t.y < .56) | ((t.z < -.53) & (t.y < .77)), luz=.6); return t.img
def leque(t): t.cor(CREME, luz=.72 - .2 * (abs(t.x) < .006)); t.cor(RUBI, t.y < .62 + .6 * abs(t.x), luz=.6); return t.img
def prato(t):
    t.cor(RUBI, luz=t.luz * .8 + .18); t.cor(OURO, (t.u < .16 * np.clip((t.y - 1.23) / .08, 0, 1)) | (t.y > 1.303)); return t.img
def perna(t): return t.cor(INDIGO).img
P2 = lambda *a: [tuple(p) for p in a]

# ---------------------------------------------------------------- corpo
m.tubo('tronco', [(0, 1.565, -.02, .075, .06), (0, 1.52, -.005, .150, .085), (0, 1.43, .02, .135, .105), (0, 1.30, .015, .088, .075), (0, 1.20, .0, .085, .075)], tronco, 8, tampa=False, dens=1.2)
m.tubo('quadril', [(0, 1.23, 0, .085, .075), (0, 1.14, 0, .125, .105), (0, 1.03, 0, .10, .09), (0, .98, 0, 0, 0)], perna, 6, tampa=False, dens=.7)
m.tubo('tronco', [(0, 1.445, .085, .120, .130), (0, 1.445, .155, .072, .080)], gema, 6, (0, 1, 0), dens=1.3)
m.placa('tronco', P2((0, 1.495, .159), (.026, 1.45, .159), (0, 1.405, .159), (-.026, 1.45, .159)), liso(BRANCO))
m.tubo('cabeca', [(0, 1.72, .01, .055, .055), (0, 1.62, .0, .050, .052), (0, 1.53, .0, .080, .070)], pescoco, 6, tampa=False)
m.tubo('cabeca', [(0, 1.900, .02, 0, 0), (0, 1.875, .025, .062, .062), (0, 1.80, .03, .110, .100), (0, 1.73, .04, .096, .088), (0, 1.665, .03, .045, .045)], rosto, 8, dens=2.3)
m.tubo('cabeca', [(0, 1.765, .09, .070, .050), (0, 1.735, .185, .042, .036), (0, 1.715, .245, .026, .024)], focinho, 6, (0, 1, 0), dens=1.9)
m.placa('cabeca', P2((0, 1.930, .070), (.030, 1.878, .104), (0, 1.805, .146), (-.030, 1.878, .104)), liso(OURO, -.12), liso(OURO, -.2))
# orelhas, nos e cordas
m.placa('orelha', P2((.045, 1.855, .010), (.140, 1.855, -.055), (.235, 1.935, -.125), (.190, 2.130, -.165), (.103, 2.300, -.205)), orelha, orelha, (.4, 0, 1), True, 1.3)
m.tubo('orelha', [(.058, 1.84, -.005, .036, .034), (.075, 2.02, -.085, .028, .030), (.103, 2.302, -.207, 0, 0)], orelha_osso, 4, par=True, tampa=False)
no = lambda o, x, y, z, r, par=True: m.tubo(o, [(x, y + r, z, 0, 0), (x, y, z, r * 1.15, r), (x, y - r, z, 0, 0)], liso(VINHO, .1), 6, par=par, dens=.7)
corda = lambda o, a, b, r=.011: m.tubo(o, [(*a, r, r), (*b, r, r)], liso(RUBI), 4, par=True, tampa=False, dens=.8)
no('cabeca', .115, 1.835, .020, .038); corda('cabeca', (.118, 1.82, .03), (.180, 1.60, .03)); no('vara', .182, 1.573, -.02, .036)
# veu
m.tubo('veu', [(0, 1.912, -.02, .03, .02), (0, 1.84, -.060, .108, .075), (0, 1.68, -.130, .130, .060), (0, 1.505, -.195, .150, .035)], veu, 6, dens=.9)
m.placa('veu', P2((.080, 1.850, -.030), (.125, 1.820, -.020), (.255, 1.645, -.110), (.235, 1.590, -.170), (.110, 1.605, -.130)), pano(), pano(ponta=1.635), (.3, 0, 1), True)
# bracos
m.tubo('braco', [(.115, 1.525, 0, .045, .045), (.165, 1.475, 0, .056, .055), (.245, 1.285, 0, .040, .040)], perna, 6, par=True, tampa=False)
m.tubo('braco', [(.176, 1.445, 0, .064, .064), (.200, 1.385, 0, .062, .062)], liso(OURO, -.06), 6, par=True, dens=.8)
m.tubo('antebraco', [(.225, 1.310, 0, .040, .040), (.310, 1.220, .008, .050, .048), (.435, 1.095, .02, .034, .034)], atadura, 6, par=True)
m.tubo('mao', [(.420, 1.11, .02, .034, .028), (.472, 1.055, .028, .062, .032), (.520, 1.005, .035, .046, .024)], atadura, 6, par=True, dens=.9, tampa=False)
for dx, dy, dz in ((.085, -.050, .030), (.065, -.095, .012), (.028, -.125, -.004)): m.cone('mao', (.498 + dx * .22, 1.025 + dy * .22, .030 + dz), (.500 + dx * 1.35, 1.030 + dy * 1.15, .035 + dz * 1.5), .021, liso(CREME, .1), 4, True, tampa=False)
m.cone('mao', (.462, 1.085, .045), (.560, 1.088, .085), .021, liso(CREME, .1), 4, True, tampa=False)
# balanca
m.tubo('vara', [(-.545, 1.573, -.03, 0, 0), (-.460, 1.573, -.03, .036, .036), (-.445, 1.573, -.03, .020, .020), (0, 1.573, -.03, .024, .024), (.445, 1.573, -.03, .020, .020), (.460, 1.573, -.03, .036, .036), (.545, 1.573, -.03, 0, 0)], liso(OURO, -.08), 4, (0, 1, 0), dens=.8)
no('prato', .417, 1.545, -.03, .036)
for a, z in ((-.112, 0), (.112, 0), (0, .108)): corda('prato', (.417, 1.53, -.03), (.417 + a, 1.318, -.03 + z), .008)
m.tubo('prato', [(.417, 1.322, -.03, .135, .135), (.417, 1.300, -.03, .138, .138), (.417, 1.240, -.03, .085, .085), (.417, 1.205, -.03, 0, 0)], prato, 8, par=True)
# pernas
m.tubo('coxa', [(.070, 1.120, 0, .060, .075), (.095, .980, .015, .086, .100), (.120, .750, .025, .082, .092), (.137, .580, .015, .048, .055)], perna, 6, par=True, tampa=False)
m.tubo('canela', [(.130, .640, .025, .052, .055), (.148, .500, .0, .052, .058), (.180, .230, .0, .038, .042), (.187, .120, .0, .045, .048)], perna, 6, par=True, tampa=False)
m.tubo('canela', [(.160, .395, .0, .064, .066), (.168, .325, .0, .058, .060)], liso(OURO, -.06), 6, par=True, dens=.8)
m.placa('canela', P2((.108, .375, .052), (.166, .400, .070), (.224, .375, .052), (.172, .230, .056)), liso(OURO, -.08), None, (0, 0, 1), True)
m.tubo('pe', [(.188, .150, .015, .064, .066), (.192, .095, .020, .078, .080)], liso(OURO, -.06), 6, par=True, dens=.8)
m.tubo('pe', [(.188, .060, -.060, .050, .050), (.195, .070, .030, .080, .066), (.215, .052, .130, .100, .052), (.220, .045, .175, .085, .040)], perna, 6, (0, 1, 0), par=True)
for dx in (-.064, 0, .064): m.tubo('pe', [(.220 + dx, .055, .125, .030, .040), (.224 + dx * 1.1, .052, .205, .035, .040), (.226 + dx * 1.15, .010, .300 - abs(dx) * .5, 0, 0)], liso(CREME, .12), 4, (0, 1, 0), par=True, tampa=False)
# saia
m.placa('saia_f', P2((.105, 1.180, .085), (.265, .880, .150), (.150, .745, .185), (.075, .900, .165), (.020, 1.180, .115)), pano((1, 2)), forro, (0, 0, 1), True)
m.placa('saia_l', P2((.120, 1.180, .060), (.135, 1.170, .000), (.440, .655, .010), (.400, .355, .060), (.215, .720, .125)), pano((2, 3), (1,)), forro, (.5, 0, 1), True)
m.placa('saia_l', P2((.130, 1.170, .000), (.105, 1.165, -.080), (.300, .560, -.200), (.330, .335, -.120), (.380, .650, -.010)), pano((2, 3), ponta=.52), forro, (1, 0, -.2), True)
m.placa('saia_t', P2((.095, 1.165, -.080), (.020, 1.150, -.110), (.090, .800, -.190), (.170, .500, -.220), (.285, .620, -.185)), pano((2, 3)), forro, (0, 0, -1), True)
m.placa('quadril', P2((-.065, 1.120, .108), (.065, 1.120, .108), (0, .740, .135)), tanga, forro)
# faixa com no do lado esquerdo
m.tubo('quadril', [(0, 1.255, .0, .108, .095), (0, 1.200, .0, .142, .122), (0, 1.150, .0, .138, .118)], cinto, 8, tampa=False)
m.tubo('faixa', [(.115, 1.265, .115, 0, 0), (.115, 1.215, .125, .048, .036), (.120, 1.165, .120, 0, 0)], cinto, 6, livre=True)
m.placa('faixa', P2((.125, 1.215, .130), (.190, 1.265, .110), (.215, 1.195, .105), (.175, 1.160, .115)), faixa, faixa, livre=True)
m.placa('faixa', P2((.095, 1.190, .135), (.180, 1.160, .130), (.300, .970, .140), (.210, .945, .165)), faixa, faixa, livre=True)
m.placa('faixa', P2((.090, 1.185, .142), (.150, 1.170, .142), (.250, .915, .175), (.125, .600, .200), (.105, .860, .185)), faixa, faixa, livre=True)
# cauda
m.tubo('cauda1', [(0, 1.09, -.05, .045, .055), (0, 1.03, -.20, .062, .080), (0, .92, -.38, .095, .125), (0, .88, -.45, .080, .120)], cauda, 6, (0, 1, 0))
m.placa('cauda2', P2((.012, .985, -.480), (.045, .800, -.560), (.030, .600, -.600), (.055, .760, -.460), (.040, .355, -.480), (.055, .600, -.350), (.012, .780, -.375)), barbatana, barbatana, (1, 0, 0), True)

m.placa('cauda2', P2((0, .900, -.455), (.115, .800, -.480), (.075, .600, -.500), (0, .400, -.510), (-.075, .600, -.500), (-.115, .800, -.480)), leque, leque, (0, 0, -1))

# ---------------------------------------------------------------- animacoes
from anima import Pernas, cena, passada, pes
pn = Pernas(m); NO = pes()
S = lambda f, k=1, d=0: float(np.sin(2 * np.pi * (f * k + d)))
def braco(lado, cima, frente, mao=None):
    """Aponta braco, antebraco e mao em direcoes do mundo (relativas ao tronco); x positivo = para fora."""
    e = 1 if lado == 'E' else -1; esp = lambda v: (v[0] * e, v[1], v[2]); inv = lambda q: (-q[0], -q[1], -q[2], q[3])
    a = vira(esp((.095, -.205, 0)), esp(cima)); b = vira(esp((.185, -.185, .02)), esp(frente)); c = vira(esp((.185, -.185, .02)), esp(mao or frente))
    return {'braco_' + lado: a, 'antebraco_' + lado: qmul(inv(a), b), 'mao_' + lado: qmul(inv(b), c)}
CRUZA = {**braco('E', (.42, -.80, .42), (-.90, .06, .42), (-.95, .30, .10)), **braco('D', (.42, -.80, .36), (-.92, .22, .30), (-.95, .10, -.1))}
SOLTO = {**braco('E', (.30, -.95, .05), (.22, -.90, .35)), **braco('D', (.30, -.95, .05), (.22, -.90, .35))}
par = lambda o, x, y=0, z=0: {o + '_E': (x, y, z), o + '_D': (x, -y, -z)}
def pano_mexe(a, k=1.): return {**par('saia_f', -4 * k * a, 0, 2 * k * a), **par('saia_l', 0, 0, 5 * k * a), **par('saia_t', 5 * k * a), 'faixa': (-6 * k * a, 0, 4 * k * a), 'veu': (5 * k * a, 0, 0)}
def espera(f):
    a, b, c = S(f), S(f, 1, -.12), S(f, 1, -.25)
    return {**CRUZA, **NO, 'baixa': .035 - .025 * a, **pano_mexe(b, .7), 'tronco': (1.2 * a, 0, 0), 'cabeca': (-1.5 * b, 4 * S(f, 1, .3), 0), **par('orelha', 0, 0, -2.5 * max(0, S(f, 2, .1))), **par('prato', 3 * b, 0, 0), 'cauda1': (0, 9 * b, 0), 'cauda2': (0, 13 * c, 0)}
def andar(f):
    a = S(f, 1, .25)                                                        # a > 0: perna E na frente
    return {**CRUZA, **pes(passada(f, .74, .15), passada(f + .5, .74, .15)), 'baixa': .09 + .035 * S(f, 2, .15), 'quadril': (0, -7 * a, 2.5 * S(f)), 'tronco': (4, 10 * a, -2.5 * S(f)), 'cabeca': (-3 + 1.5 * S(f, 2, .1), -4 * a, 0),
            'saia_f_E': (-16 * max(0, a) - 8, 0, 4), 'saia_f_D': (-16 * max(0, -a) - 8, 0, -4), 'saia_t_E': (18 * max(0, -a) + 6, 0, 0), 'saia_t_D': (18 * max(0, a) + 6, 0, 0), **par('saia_l', 0, 0, 5 + 3 * S(f, 2)), 'faixa': (-12 - 6 * S(f, 2), 0, 0), 'veu': (7 + 4 * S(f, 2, -.1), 0, 0),
            **par('prato', 9 * S(f, 2, -.2), 0, 0), 'cauda1': (6, -10 * a, 0), 'cauda2': (4, -14 * S(f, 1, .10), 0)}
ZERO = espera(0)
ataque = cena((0, ZERO), (.30, {**braco('E', (.6, .35, -.3), (.35, .9, .1)), **braco('D', (.6, .35, .3), (.35, .9, .1)), 'quadril': (0, -22, 0), 'tronco': (-6, -48, 0), 'cabeca': (4, 52, 0), **pes((.05, 0, .10, 0), (.05, 0, -.22, 12)), 'baixa': .14, 'prato_E': (0, 0, 14), 'prato_D': (0, 0, -14), 'cauda1': (0, 24, 0), 'cauda2': (0, 20, 0)}),
                (.44, {'pos': (0, 0, .14), **braco('E', (.7, .25, .3), (.4, .9, .1)), **braco('D', (.7, .25, -.3), (.4, .9, .1)), 'quadril': (0, 28, 0), 'tronco': (10, 62, 0), 'cabeca': (-6, -74, 0), **pes((.08, 0, -.22, 26), (.08, 0, .46, 0)), 'baixa': .17, 'prato_E': (0, 0, 74), 'prato_D': (0, 0, -74), **par('saia_l', 0, 0, 26), 'saia_f_D': (-24, 0, 0), 'faixa': (-20, 0, 20), 'cauda1': (0, -34, 0), 'cauda2': (0, -34, 0), 'veu': (16, 0, 0)}),
                (.64, {'pos': (0, 0, .14), **braco('E', (.7, .2, .3), (.4, .9, .1)), **braco('D', (.7, .2, -.3), (.4, .9, .1)), 'quadril': (0, 30, 0), 'tronco': (12, 66, 0), 'cabeca': (-8, -80, 0), **pes((.08, 0, -.22, 26), (.08, 0, .46, 0)), 'baixa': .17, 'prato_E': (0, 0, 30), 'prato_D': (0, 0, -30), **par('saia_l', 0, 0, 12), 'saia_f_D': (-24, 0, 0), 'cauda1': (0, -20, 0)}), (1, ZERO))
dano = cena((0, ZERO), (.20, {'pos': (0, 0, -.13), **braco('E', (.8, -.2, .5), (.5, .1, .8)), **braco('D', (.8, -.2, .5), (.5, .1, .8)), 'tronco': (-20, 12, 5), 'cabeca': (-22, -10, 8), **pes((0, 0, 0, 0), (0, .06, -.24, 14)), 'baixa': .08, **par('orelha', -22), **par('prato', -34), **par('saia_f', -26), **par('saia_l', 0, 0, 14), 'faixa': (-26, 0, 0), 'cauda1': (24, 0, 0)}),
              (.48, {'pos': (0, 0, -.10), **SOLTO, 'tronco': (18, 0, 0), 'cabeca': (14, 0, -4), **pes((0, 0, 0, 0), (0, 0, -.32, 16)), 'baixa': .22, **par('orelha', -10), **par('prato', 20), **par('saia_f', -16)}), (1, ZERO))
def vitoria(f):
    a, b = S(f), S(f, 1, -.2); p = 9 * S(f, 1)                              # pesa: a vara oscila e os pratos continuam a prumo
    return {**braco('E', (.80, .10, .35), (.45, .88 + .05 * a, .25)), **braco('D', (.80, .10, .35), (.45, .88 - .05 * a, .25)), 'tronco': (-5, 0, 0), 'cabeca': (-7, 0, -p * .4), 'vara': (0, 0, p), **par('prato', 0, 0, 0), 'prato_E': (0, 0, 7 * b), 'prato_D': (0, 0, 7 * b), **pano_mexe(b), **pes((.05, 0, 0, 0)), 'baixa': .06 + .05 * S(f, 2), 'quadril': (0, 0, -p * .25), 'cauda1': (0, 16 * a, 0), 'cauda2': (0, 20 * b, 0), **par('orelha', 0, 0, -4)}
JOELHO = {**braco('E', (.35, -.75, .55), (-.55, -.45, .7)), **braco('D', (.30, -.95, .20), (.05, -.98, .25)), 'tronco': (24, 0, 0), 'cabeca': (30, 0, 0), 'coxa_E': (-100, 0, 4), 'canela_E': (126, 0, 0), 'pe_E': (-26, 0, -4), 'coxa_D': (0, 0, -3), 'canela_D': (86, 0, 0), 'pe_D': (40, 0, 0),
          'saia_f_E': (-62, 0, 10), 'saia_f_D': (-18, 0, -14), 'saia_l_E': (0, 0, 42), 'saia_l_D': (0, 0, -42), **par('saia_t', 48, 0, 8), 'faixa': (-58, 0, 20), **par('orelha', 14), 'cauda1': (34, 0, 0), 'cauda2': (36, 0, 0), 'veu': (-6, 0, 0)}
REC = {**braco('E', (.7, -.3, .5), (.5, .1, .8)), **braco('D', (.7, -.3, .5), (.5, .1, .8)), **pes((0, 0, 0, 0), (0, .05, -.20, 12)), 'baixa': .08, 'pos': (0, 0, -.08), 'tronco': (-18, 8, 4), 'cabeca': (-20, -8, 6), **par('prato', -24)}
queda = cena((0, ZERO), (.09, REC, 'bate'), (.24, {**SOLTO, **pes((0, 0, .05, 0), (0, 0, -.28, 10)), 'baixa': .24, 'tronco': (12, -4, -6), 'cabeca': (20, 0, -9), **par('prato', 14)}), (.40, {**JOELHO, 'tronco': (28, 0, 0), 'cabeca': (8, 0, 0), **par('prato', 20)}, 'cai'), (.48, {**JOELHO, 'tronco': (33, 0, -2), 'cabeca': (40, 0, -3), **par('prato', -14)}, 'bate'), (.62, {**JOELHO, **par('prato', 8)}), (.78, {**JOELHO, 'tronco': (27, 0, 0), 'cabeca': (34, 0, 0), **par('prato', -3)}), (1, JOELHO))
for n, d, f in (('espera', 2.8, espera), ('andar', 1.0, andar), ('ataque', 1.3, ataque), ('dano', 1.0, dano), ('vitoria', 2.0, vitoria), ('queda', 2.2, queda)): m.anim(n, d, lambda t, f=f: pn.resolve(f(t)))
m.molas = {'cauda1': (2.6, .35, 24), 'cauda2': (2.4, .3, 30), 'veu': (3., .35, 20), 'orelha_E': (4.5, .3, 16), 'orelha_D': (4.5, .3, 16), 'faixa': (3., .4, 16)}

if __name__ == '__main__':
    sys.exit(0 if m.salva(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anubitie.glb')) else 1)
