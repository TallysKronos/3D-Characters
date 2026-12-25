"""118 Jubarco: fera de fogo de costas arqueadas, chifre no focinho, juba vermelha e vela de meia-lua que nasce no ombro."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import *
from cenas import *

LAR, MAR, VERM, OSSO, BOCA, TINTA = rampa('8c4408', 'd07c18', 'f8a834', 'ffcf74'), rampa('1c1214', '32211f', '4c3632', '6e524a'), rampa('541018', '8c1c24', 'c43438', 'e4605a'), rampa('a88058', 'd8b48c', 'fae4c0', 'fff6e4'), rampa('5c1420', 'a43440', 'e87c78'), rampa('0c0808'); IRIS = (rampa('0c6c68'), rampa('48d0c0')); ve, ma, os_ = liso(VERM, .10), liso(MAR, .10), liso(OSSO, .10)
m = Mascote('Jubarco', (1024, 1024), 6500)
quadrupede(m, (0, .430, -.270), (0, .450, .020), (0, .490, .240), (.120, .420, .170), (.168, .250, .220), (.190, .080, .310), (.110, .380, -.300), (.150, .235, -.385), (.160, .075, -.405))
m.osso('orelha', 'cabeca', (.135, .570, .270), True); m.osso('lua', 'tronco', (0, .470, .130)); m.osso('queixo', 'cabeca', (0, .420, .330)); m.osso('cauda1', 'quadril', (0, .430, -.370)); m.osso('cauda2', 'cauda1', (0, .480, -.520)); p = Pele(m, 2900, .0112, .035); H = (0, 1, 0)
p.gomo('corpo', [(0, .400, -.340, .100, .115), (0, .440, -.250, .122, .130), (0, .485, -.120, .102, .100), (0, .468, .010, .112, .110), (0, .425, .120, .138, .132), (0, .430, .210, .112, .116), (0, .475, .280, .100, .104)], [('quadril', 0), ('tronco', 2), ('cabeca', 6)], frente=H)
p.gomo('rabo', [(0, .430, -.370, .046), (0, .420, -.440, .034), (0, .435, -.500, .028), (0, .485, -.530, .024)], [('quadril', 0), ('cauda1', 1), ('cauda2', 3)], .035)
p.gomo('ombro', [(.095, .440, .160, .078, .104), (.140, .340, .190, .076, .086), (.168, .250, .220, .064, .070)], 'braco', .04); p.gomo('punho', [(.168, .250, .220, .064, .070), (.180, .165, .262, .064, .066), (.190, .095, .300, .062, .064)], 'antebraco', .02); pata(m, p, 'mao', .195, .325, 1.62, os_)
p.gomo('coxa', [(.078, .410, -.295, .080, .116), (.120, .320, -.310, .076, .104), (.146, .250, -.372, .052, .060), (.150, .235, -.388, .048, .054)], 'coxa', .04); p.gomo('canela', [(.150, .235, -.388, .048, .054), (.156, .160, -.425, .050, .052), (.160, .090, -.412, .050, .052)], 'canela', .02); pata(m, p, 'pe', .164, -.395, 1.34, os_)
p.gomo('cabeca', [(0, .540, .260, .118, .112), (0, .545, .340, .126, .112), (0, .510, .420, .094, .072), (0, .478, .490, .070, .044), (0, .474, .530, .050, .030)], 'cabeca', .035, frente=H, quad=2.3); p.gomo('maca', [(.080, .470, .350, .054), (.110, .470, .310, .050)], 'cabeca', .03); p.gomo('cenho', [(.016, .560, .432, .018), (.066, .574, .408, .022), (.110, .588, .356, .016)], 'cabeca', .02); p.gomo('orbita', [(.044, .520, .466, .018), (.096, .530, .412, .020)], 'cabeca', .02, cava=True)
p.gomo('queixo', [(0, .420, .310, .084, .048), (0, .378, .390, .074, .030), (0, .356, .455, .056, .024), (0, .358, .490, .034, .018)], 'queixo', .02, frente=H)
onda = lambda t, k=1.: .022 * np.sin(t.z * 38 * k + t.y * 21) + .016 * np.sin(t.y * 47 * k - t.x * 33)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; w = onda(t); L_ = t.luz + .05; t.cor(LAR, luz=t.luz * .8 + .16); c = t.eh('corpo'); t.cor(MAR, c & (y > .515 + w * 1.4 - .12 * abs(z + .1)) & (z < .14), luz=L_); t.cor(MAR, t.eh('punho', 'pata', 'dedo') & (y < .225 + w * 1.8), luz=L_); t.cor(MAR, t.eh('ombro') & (y < .265 + w * 1.6), luz=L_); t.cor(MAR, t.eh('canela') & (y < .205 + w * 1.5), luz=L_); t.cor(MAR, t.eh('rabo') & (z < -.40 + w), luz=L_); t.cor(MAR, t.eh('pata', 'dedo'), luz=L_)
    f = t.eh('corpo', 'coxa', 'rabo') & (abs(t.n[..., 0]) > .25)
    for z0, y0, r, g in ((-.150, .462, .060, .25), (-.300, .372, .046, .45)): u, v = (z - z0) * np.cos(g) + (y - y0) * np.sin(g), -(z - z0) * np.sin(g) + (y - y0) * np.cos(g); q = (abs(u) ** 3 + abs(v * 1.15) ** 3) ** (1 / 3) / r; t.cor(LAR, f & (q < 1.32), luz=t.luz * .8 + .16); t.cor(MAR, f & (q < 1) & (q > .44), luz=L_)
    r = t.eh('cabeca', 'cenho', 'orbita', 'maca'); t.cor(MAR, r & (z > .30) & poli(a, y, [(-.01, .580), (.026, .560), (.040, .520), (.110, .500), (.138, .535), (.150, .490), (.105, .455), (.090, .40), (-.01, .40)]), luz=L_); t.cor(MAR, r & (a < .050) & (y > .615 + .5 * a), luz=L_); t.cor(MAR, r & (z > .36) & poli(a, y, [(.030, .590), (.060, .612), (.064, .598), (.040, .580)]), luz=L_)
    olho_pele(t, a, y, z, (.068, .528, .444), (.46, .10, .88), .037, .034, IRIS, r, bravo=.42, palpebra=.74, cilio=.4, tam=.68, pupila=.30, alta=1.6, fino=.005); t.cor(TINTA, r & (((a - .024) / .009) ** 2 + ((y - .492) / .007) ** 2 < 1) & (z > .50), luz=.0)
    q = t.eh('queixo'); t.cor(MAR, q, luz=L_); dentro = (q & (t.n[..., 1] > .35) & (z > .30)) | (r & (t.n[..., 1] < -.35) & (z > .34) & (y < .47)); t.cor(BOCA, dentro, luz=.35 + .3 * (z > .40)); t.cor(BOCA, (q | r) & (t.oc > .5) & (z > .28) & (y < .455), luz=.10); return t.img
p.faz(couro, [((0, .50, .43), .16, 2.8)])
m.tubo('queixo', [(0, .400, .330, .040, .012), (0, .398, .390, .042, .014), (0, .386, .450, .030, .012), (0, .388, .475, .010, .006)], lambda t: t.cor(BOCA, luz=.62 + .25 * (t.y > .400)).img, 8, livre=True)
for o, a, b, w in (('cabeca', (.044, .462, .494), (.047, .400, .504), .014), ('cabeca', (.066, .458, .440), (.068, .424, .446), .010), ('queixo', (.040, .368, .466), (.043, .428, .474), .013), ('queixo', (.058, .384, .420), (.060, .412, .422), .009)): m.tubo(o, [(*a, w, w), (*b, 0, 0)], os_, 5, par=True, tampa=False)
m.tubo('cabeca', [(0, .490, .520, .040, .034), (0, .520, .552, .028, .024), (0, .555, .568, .014, .013), (0, .590, .562, 0, 0)], ve, 7, livre=True)
m.tubo('orelha', [(.140, .590, .248, .050, .050), (.156, .600, .258, .088, .084), (.160, .602, .286, .088, .084), (.160, .602, .292, .066, .062), (.159, .601, .284, .046, .042)], lambda t: (t.cor(MAR, luz=t.luz + .06), t.cor(LAR, t.v > .62, luz=t.luz * .7 + .24), t.img)[-1], 12, (0, 1, 0), True, 1.2, tang=[(0, 0, 1)] * 5)
# juba em pontas, em duas fiadas
for i, (a, b, w) in enumerate((((.095, .560, .230), (.200, .545, .150), .044), ((.110, .500, .250), (.235, .455, .200), .050), ((.110, .440, .270), (.220, .370, .250), .050), ((.080, .390, .300), (.150, .285, .310), .048), ((.060, .600, .220), (.120, .620, .120), .040), ((.075, .420, .250), (.170, .300, .230), .052))): a, b = V(*a), V(*b); c = a * .5 + b * .5 + V(.016, .010, .014); lamina(m, 'cabeca', [(*a, w * .8), (*c, w), (*b, .002)], .016, ve, (.6, .1, .8), .016, True)
lamina(m, 'cabeca', [(0, .385, .320, .050), (0, .310, .325, .048), (0, .215, .290, .002)], .018, ve, (0, 0, 1), .016, False)
# vela de meia-lua: tres linhas (fora, vareta, dentro), grossa no meio
VR = [(.140, .420), (.128, .500), (.104, .580), (.066, .655), (.012, .722), (-.060, .785), (-.165, .848), (-.310, .884), (-.480, .812)]; FO = [(.170, .440), (.272, .610), (.262, .735), (.185, .850), (.078, .800), (.112, .918), (-.040, .988), (-.265, .985), (-.482, .816)]; DE = [(.110, .470), (.056, .500), (-.030, .560), (-.130, .665), (-.126, .720), (-.155, .780), (-.222, .832), (-.335, .862), (-.478, .809)]
chapa(m, 'lua', [[(.004, f[1], f[0]), (.034, (f[1] + v[1]) / 2, (f[0] + v[0]) / 2), (.044, v[1], v[0]), (.026, (d[1] + v[1]) / 2, (d[0] + v[0]) / 2), (.004, d[1], d[0])] for f, v, d in zip(FO, VR, DE)], .012, lambda t: (t.cor(VERM, luz=t.luz * .5 + .24 + .12 * (t.c < .5)), t.cor(VERM, t.beira < .008, luz=.80), t.img)[-1], (1, 0, 0), True, 1.2)
friso(m, 'lua', [(.050 - .034 * i / 8, y, z) for i, (z, y) in enumerate(VR)], .0175, os_, True, 6)
bola(m, 'lua', (0, .418, .142), .034, os_)
# folhas da cauda
for pts in (([(0, .470, -.525, .020), (0, .560, -.500, .070), (0, .660, -.520, .056), (0, .735, -.590, .002)]), ([(0, .470, -.525, .018), (0, .530, -.590, .056), (0, .590, -.660, .048), (0, .620, -.740, .002)])): lamina(m, 'cauda2', pts, .016, ve, (1, 0, 0), .014, False)
orel = lambda x, z=0: par('orelha', x, 0, z); rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a, y, 0)}; vela = lambda x, y=0, z=0: {'lua': (x, y, z)}
def guarda_lua(Z, pn, P):                                                  # cobre o flanco com a meia-lua, agacha, salta e desce com a vela como lamina
    cobre = {**P((.05, 0, .10, 0), (.05, 0, .02, 0), (.05, 0, .06, 0), (.05, 0, -.02, 0)), 'baixa': .16, 'quadril': (0, 12, 0), 'tronco': (4, 20, 0), 'cabeca': (-4, -34, 0), **vela(6, 26, -26), **orel(-12), **rab(-6, 16), 'queixo': (-14, 0, 0)}
    fundo = {**P((.05, 0, .22, 0), (.05, 0, .16, 0), (.06, 0, .16, 0), (.06, 0, .08, 0)), 'pos': (0, 0, -.14 * pn.L), 'baixa': .42, 'quadril': (4, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-12, 0, 0), **vela(-20), **orel(-28), **rab(16), 'queixo': (-10, 0, 0)}
    voa = {'pos': (0, 0, .16), 'salto': .16, 'quadril': (-22, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (10, 0, 0), **par('braco', -44), **par('antebraco', 20), **par('coxa', 44), **par('canela', -16), **vela(-14), **orel(-30), **rab(-14), 'queixo': (14, 0, 0)}
    talha = {**P((.03, 0, .70, 0), (.03, 0, .56, 0), (.05, 0, -.44, 30)), 'baixa': .30, 'leva': .32, 'quadril': (10, 0, 0), 'tronco': (14, 0, 0), 'cabeca': (-14, 0, 0), **vela(54), **orel(-14), **rab(-28), 'queixo': (16, 0, 0)}
    assenta = {**talha, 'baixa': .36, **vela(42), **rab(-14), 'queixo': (4, 0, 0)}
    return cena((0, Z), (.17, cobre), (.25, {**cobre, 'baixa': .20}), (.36, fundo), (.47, voa, 'cai'), (.54, talha, 'bate'), (.63, assenta), (.82, {**P((.02, .08, .24, 10), (.02, 0, .18, 0), (.02, 0, -.06, 0)), 'baixa': .14, 'leva': .10, **vela(-6)}), (1, Z))
ronda = marcha4(.98, (.32, .26), .60, 2, 28, 38, .0, (.25, .75, .5, 0), (.10, .03), (2, 3), (5, 8), (3, 5), (4, 4), lambda u: {**vela(3 * np.cos(2 * u(-.15)), 0, 5 * np.sin(u(-.1))), **orel(-4 + 5 * np.cos(2 * u(-.2))), 'cauda1': (5 * np.cos(2 * u(-.1)), 12 * np.sin(u()), 0), 'cauda2': (6 * np.cos(2 * u(-.2)), 16 * np.sin(u(-.12)), 0), 'queixo': (-6 + 4 * np.cos(2 * u()), 0, 0)})
anima_quadrupede(m, 25, nuca=.8, cenas=dict(ataque=guarda_lua, andar=ronda), tempos=dict(ataque=1.7, andar=1.0), mexe={'lua': (2, 0, 2), 'queixo': (3, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
