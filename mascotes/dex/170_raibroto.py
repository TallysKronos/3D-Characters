"""170 Raibroto: filhote bolota de dentes-de-sabre, orelha dobrada, vela-botao nas costas, guizo enorme e rabiola de petalas."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote
from sakura import *
m = Mascote('Raibroto', (1024, 1024), 6000)
quadrupede(m, (0, .250, -.080), (0, .260, .050), (0, .330, .165), (.120, .160, .150), (.150, .110, .190), (.170, .062, .220), (.160, .160, -.090), (.210, .115, -.060), (.225, .058, -.100)); m.osso('vela', 'tronco', (0, .535, -.030)); m.osso('orelha', 'cabeca', (.080, .520, .215), True)
p = Pele(m, 1500, .0130, .024)
p.gomo('tronco', [(0, .285, -.205, .150, .150), (0, .290, -.140, .272, .206), (0, .300, -.040, .322, .240), (0, .290, .060, .290, .215), (0, .240, .170, .190, .160)], [('quadril', 0), ('tronco', 2)], frente=H)
p.gomo('mao', [(.150, .080, .165, .066, .060), (.170, .058, .235, .074, .062), (.174, .049, .290, .064, .050)], [('braco', 0), ('mao', 1)], .022, frente=H); p.gomo('pe', [(.205, .070, -.150, .070, .058), (.222, .060, -.090, .080, .060), (.230, .050, -.025, .068, .048)], [('coxa', 0), ('pe', 1)], .022, frente=H)
p.gomo('antebraco', [(.150, .112, .190, .052, .050), (.168, .078, .222, .056, .050)], 'antebraco', .02); p.gomo('canela', [(.208, .115, -.062, .058, .052), (.222, .078, -.090, .062, .052)], 'canela', .02)
p.gomo('cabeca', [(0, .385, .130, .176, .150), (0, .380, .235, .196, .172), (0, .345, .325, .158, .126), (0, .318, .392, .078, .066), (0, .320, .430, .026, .022)], 'cabeca', .022, frente=H); p.gomo('bochecha', [(.070, .270, .330, .062, .044), (.030, .262, .385, .036, .030)], 'cabeca', .022)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(PELO, luz=lz * .60 + .36); t.cor(CARVAO, t.eh('mao', 'pe') & (y < .092 + .014 * np.sin(np.arctan2(t.x, z) * 40)) & (t.eh('mao') & (z > .195) | t.eh('pe') & (z > -.150)), luz=lz * .6 + .24)
    tr = t.eh('tronco'); t.cor(ROSA, tr & (a > .16) & poli(z, y, [(-.150, .400), (-.115, .270), (-.060, .150), (.080, .040), (-.120, .040), (-.185, .200)]), luz=lz * .4 + .44); c = t.eh('cabeca', 'bochecha') & (z > .20)
    t.cor(ROSA, c & ((a / .046) ** 1.4 + (abs(y - .452) / .076) ** 1.4 < 1), luz=lz * .4 + .46); t.cor(ROSA, c & (((a - .140) / .032) ** 2 + ((y - .268) / .020) ** 2 < 1), luz=lz * .4 + .48)
    o = lambda x, y0, rx, ry: ((a - x) / rx) ** 2 + ((y - y0) / ry) ** 2 < 1; A = [(.050, .318), (.072, .344), (.108, .362), (.146, .366), (.180, .384), (.164, .346), (.156, .306), (.134, .276), (.100, .268), (.070, .282)]; t.cor(TINTA, c & poli(a, y, A) & (z > .272), luz=0.); W = c & poli(a, y, [(.060, .315), (.078, .333), (.108, .347), (.142, .350), (.147, .312), (.130, .286), (.100, .277), (.074, .289)]); t.cor(PELO, W, luz=1.); t.cor(RUBI, W & o(.106, .314, .031, .042), luz=.52 + 3.4 * (.314 - y)); t.cor(TINTA, W & o(.105, .316, .011, .027), luz=0.); t.cor(PELO, W & o(.117, .331, .010, .012), luz=1.); t.cor(TINTA, c & (abs(y - .392 - .22 * (a - .10)) < .0034) & (a > .076) & (a < .132), luz=.5)
    t.cor(TINTA, c & (y < .286 + .4 * a) & (y > .270 + .9 * a) & (a < .022), luz=0.); t.cor(TINTA, c & (((a) / .017) ** 2 + ((y - .228) / .017) ** 2 < 1), luz=0.); t.cor(ROSA, c & ((a / .011) ** 2 + ((y - .222) / .009) ** 2 < 1), luz=.6); t.cor(TINTA, c & (abs(y - .242 - .10 * (a - .03) ** 1) < .0032) & (a > .014) & (a < .070), luz=0.); return t.img
p.faz(couro, [((0, .330, .360), .16, 2.6)])
m.tubo('cabeca', [(.068, .246, .366, .016, .016), (.069, .212, .374, .014, .014), (.068, .178, .366, 0, 0)], liso(rampa('c8b090', 'f0e2c8', 'fffaf0'), .1), 6, par=True, tampa=False)
fora = lambda t: (t.cor(PELO, luz=t.luz * .6 + .32), t.img)[-1]; dentro = lambda t: (t.cor(ROSA, luz=t.luz * .5 + .38), t.cor(PELO, (t.c < .18) | (t.c > .82), luz=t.luz * .5 + .4), t.img)[-1]
lamina(m, 'orelha', [(.090, .480, .210, .062), (.128, .562, .205, .060), (.160, .600, .215, .050), (.205, .596, .250, .042), (.262, .540, .268, .024), (.292, .490, .270, .002)], .026, fora, (.2, .5, 1), .012); lamina(m, 'orelha', [(.092, .474, .236, .044), (.124, .545, .232, .040), (.150, .580, .234, .030)], .008, dentro, (.1, 0, 1), .0)
# vela-botao: lua de pano em quatro gomos, vareta de ouro e no
def pano(t):
    u = (t.u + .25) % 1; t.cor(PELO, luz=t.luz * .4 + .56); t.cor(RUBI, (u * 2 % 1 < .22) | (u * 2 % 1 > .78), luz=t.luz * .4 + .40); x, y = t.x, t.y - .800; d, a = np.hypot(x, y), np.arctan2(x, y); g = abs(((a / (2 * np.pi) * 5 + .5) % 1) - .5) * 2; t.cor(ROSA, (t.n[..., 2] > 0) & (d < .078 * (1.06 - .62 * g ** 2)), luz=.7); return t.img
q = [(.560, .018), (.620, .092), (.700, .172), (.780, .202), (.850, .182), (.920, .108), (.975, .026), (1.0, .0)]; m.tubo('vela', [(0, y, -.045 - .34 * (y - .56), r, r * .46) for y, r in q], pano, 12, (0, 0, 1), tampa=False, dens=1.6)
friso(m, 'vela', [(.012, .555, -.036), (.100, .640, -.068), (.196, .732, -.105)], .0165, ou, True, 6); bola(m, 'vela', (.200, .738, -.106), .030, ou, True, 9); no(m, 'vela', (0, .548, -.026), .040, ou, (0, .4, 1)); aro(m, 'tronco', (0, .196, .235), .120, .110, .020, ru, 12, (0, .92, .40)); guizo(m, 'cabeca', (0, .122, .356), .078)
R = rabo(m, [(0, .345, -.255), (0, .350, -.325), (0, .310, -.410), (0, .268, -.495), (0, .240, -.585)], (0, 1, 2, 4), .0120, ou, n=5)
for i in (1, 2, 3, 4): o = f'cauda{min(3, max(1, i))}'; bola(m, o, R[i], .0185, ru, n=6); botao(m, o, R[i] + V(0, -.012, 0), R[i] + V(0, -.120, -.024), .044, (1, 0, 0))
# guirlanda que cai para os dois lados, como nas costas da prancha
friso(m, 'cauda1', [(0, .352, -.310), (.055, .300, -.362), (.115, .278, -.346), (.175, .288, -.306)], .0105, ou, True, 5)
for b_ in ((.055, .300, -.362), (.115, .278, -.346), (.175, .288, -.306)):
    bola(m, 'cauda1', b_, .0165, ru, True, 6)
    for s_ in (1, -1): e_ = V(b_[0] * s_, b_[1], b_[2]); botao(m, 'cauda1', e_ + V(0, -.012, -.004), e_ + V(.012 * s_, -.108, -.018), .040, (.25 * s_, 0, -1))
ve = lambda a, z=0: {'vela': (a, 0, z)}; orl = lambda a: {'orelha_E': (a, 0, 0), 'orelha_D': (a, 0, 0)}; rab = lambda a: {'cauda1': (a, 0, 0), 'cauda2': (a * .7, 0, 0), 'cauda3': (a * .5, 0, 0)}
def barrigada(Z, pn, P):                                                   # encolhe, quica alto, cai de barriga e balanca o guizo
    enc = {**P((.02, 0, -.10, 0)), 'baixa': .34, 'quadril': (-8, 0, 0), 'cabeca': (10, 0, 0), **ve(-14), **orl(-20), **rab(-10)}; mola = {**enc, 'baixa': .46, 'quadril': (-14, 0, 0), **ve(-18)}
    voa = {'salto': .34, 'pos': (0, 0, .16), 'quadril': (-30, 0, 0), 'cabeca': (-14, 0, 0), **par('braco', -40, 0, 30), **par('coxa', 30, 0, 10), **ve(-20), **orl(-46), **rab(30)}; topo = {**voa, 'salto': .42, 'pos': (0, 0, .24), 'quadril': (6, 0, 0), 'cabeca': (-22, 0, 0)}
    cai = {**P((.18, 0, .30, 0), (.18, 0, .30, 0), (.12, 0, -.30, 0)), 'baixa': .62, 'pos': (0, 0, .30), 'quadril': (12, 0, 0), 'cabeca': (6, 0, 0), **ve(26), **orl(34), **rab(-26)}; quica = {**P((.04, 0, .06, 0)), 'salto': .06, 'pos': (0, 0, .24), 'quadril': (-4, 0, 0), **ve(-12), **orl(-18), **rab(14)}; ri = lambda s: {**P(), 'baixa': .12, 'pos': (0, 0, .14), 'cabeca': (4, 0, 15 * s), 'quadril': (0, 0, 4 * s), **ve(4, -8 * s)}
    return cena((0, Z), (.14, enc), (.24, mola), (.36, voa, 'bate'), (.43, topo), (.52, cai, 'cai'), (.57, {**cai, 'baixa': .70}), (.67, quica), (.76, ri(1)), (.86, ri(-1)), (1, Z))
gingado = marcha4(.72, (.50, .50), .58, 0, 10, 14, .0, (.0, .5, .5, .0), (.02, .07), (0, 0), (4, 6), (6, 4), (-2, 3), lambda u: {**ve(7 * np.cos(2 * u(-.12)), 7 * np.sin(u(-.12))), **orl(12 * np.cos(2 * u(-.15))), 'cauda1': (6 * np.cos(2 * u(-.1)), 14 * np.sin(u(-.1)), 0), 'cauda2': (5 * np.cos(2 * u(-.2)), 14 * np.sin(u(-.2)), 0), 'cauda3': (5 * np.cos(2 * u(-.3)), 14 * np.sin(u(-.3)), 0)})
anima_quadrupede(m, 14, nuca=.4, queda='lado', cenas=dict(ataque=barrigada, andar=gingado), tempos=dict(ataque=1.6, andar=.62), mexe={'vela': (3, 0, 4), 'orelha': (5, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
