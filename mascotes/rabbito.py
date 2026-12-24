"""Rabbito: crianca, coelho de pano com orelhas de pipa e rabiola de lacos."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa, uni
from pipa import *

m = Mascote('Rabbito', (512, 512), 1700, dz=.20)
bipede(m, (0, .16, .20), (0, .24, .20), (0, .43, .21), (.115, .365, .20), (.170, .280, .20), (.120, .264, .275), (.10, .17, .20), (.125, .095, .19), (.130, .055, .18))
m.osso('orelha', 'cabeca', (.09, .68, .15), True); m.osso('vela', 'orelha', (.105, .99, .0), True); m.osso('capa', 'tronco', (0, .39, .12))
for i, p in enumerate(((0, .24, .05), (-.15, .052, -.10), (-.29, .155, -.235))): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', p)
pele, ouro = tom(PELE, .75, .24), tom(MEL, .55, .38)
def cabeca(t):
    a = abs(t.x); t.cor(PELE, luz=t.luz * .75 + .24); t.cor(AGUA, (t.z < .165 - .9 * abs(t.y - .555)) | (t.u > .66) | ((t.u > .5) & (t.y > .60)))
    t.cor(AGUA, (a / .030 + abs(t.y - .690) / .042 < 1) & (t.u < .5), luz=.62)
    x, y, f = t.plano((.090, .530, .385), (.25, .05, .96)); t.cor(PRETO, f & (abs(x) < .021) & (abs(y) + .55 * abs(x) < .040), luz=0.); t.cor(PRETO, f & (x > -.004) & (x < .036) & (abs(y - .034 - .10 * x) < .30 * (.036 - x)), luz=0.)
    t.cor(TERRA, f & (abs(x) < .021) & (abs(y - .064 + 9 * x * x) < .0065), luz=.8)
    fr = (t.u < .3); t.cor(TERRA, fr & (a < .003) & (t.y < .482) & (t.y > .466), luz=.1); t.cor(TERRA, fr & (a < .024) & (abs(t.y - .460 - .004 * np.cos(a * 260)) < .0035), luz=.1); return t.img
m.tubo('cabeca', [(0, .722, .185, .020, .030), (0, .672, .195, .130, .130), (0, .605, .213, .176, .166), (0, .525, .215, .232, .196), (0, .470, .238, .172, .176), (0, .420, .225, .100, .110), (0, .388, .240, .030, .040)], cabeca, 8, dens=1.5)
m.tubo('cabeca', [(0, .502, .404, .020, .010), (0, .497, .424, .020, .010), (0, .482, .420, .006, .006)], liso(TERRA, -.05), 4, (0, 1, 0), tampa=True)
# orelhas: pano de baixo, vela de cima, varetas
BI, BO, ME, CA, JU, PT = (.072, .695, .175), (.146, .668, .195), (.238, .830, .190), (.265, .902, .100), (.105, .990, .000), (.235, 1.175, .090)
def pano(t):
    t.cor(PELE, luz=.70); k = np.clip((t.y - .69) / .30, 0, 1); eixo = .072 + .033 * k; t.cor(AGUA, abs(t.x) - eixo < .078 * (1 - .75 * k), luz=.50); t.cor(PELE, (abs(t.x) - eixo > .078 * (1 - .75 * k)) & (t.y < .845 - .35 * (.25 - abs(t.x))), luz=.55); return t.img
def vela(t, ret): t.cor(AGUA, luz=.52); t.cor(AGUA, abs(t.x) - .105 < .85 * (t.y - .99) + .03, luz=.80); (remendo(t, abs(t.x) - .226, t.y - .995, .024) if ret else None); borda(t, MEL, .006, (0,)); return t.img
verso = lambda t: t.cor(AGUA, luz=t.luz * .5 + .10).img
for l, s in (('E', 1), ('D', -1)):
    e = lambda p: (p[0] * s, p[1], p[2])
    m.placa('orelha_' + l, [e(p) for p in (JU, BI, BO, ME, CA)], pano, verso, livre=True, dens=1.2); m.placa('vela_' + l, [e(p) for p in (CA, JU, PT)], lambda t, r=s < 0: vela(t, r), verso, livre=True, dens=1.6)
m.tubo('orelha', [(.066, .655, .140, .046, .050), (.052, .830, .062, .038, .044), (.098, .985, -.006, .012, .012)], lambda t: (t.cor(PELE, luz=t.luz * .75 + .24), t.cor(AGUA, t.u > .6), t.img)[2], 6, par=True, tampa=False)
vareta(m, 'vela', JU, PT, .0125, ouro, True, 5); vareta(m, 'orelha', JU, BI, .0090, ouro, True); vareta(m, 'orelha', (.060, .700, .175), (.152, .666, .200), .0085, ouro, True)
bola(m, 'vela', PT, .022, ouro, True); bola(m, 'orelha', (.098, .985, .008), .022, ouro, True); bola(m, 'vela', (.118, 1.003, .012), .019, ouro, True, 5)
# corpo
def corpo(t): t.cor(PELE, luz=t.luz * .75 + .24 - .42 * ((t.y < .345) & (t.y > .185) & (t.u < .45))); t.cor(AGUA, t.u > .66); return t.img
def coxa(t): t.cor(PELE, luz=t.luz * .75 + .24); t.cor(AGUA, (t.u > .62) & (t.y < .06 + .22 * t.u)); return t.img
m.tubo('tronco', [(0, .430, .215, .060, .070), (0, .355, .218, .100, .095), (0, .250, .213, .115, .125), (0, .200, .208, .118, .130)], corpo, 8, tampa=False); m.tubo('quadril', [(0, .255, .213, .112, .122), (0, .160, .203, .126, .138), (0, .070, .210, .062, .085)], corpo, 8)
m.tubo('coxa', [(.080, .215, .200, .055, .085), (.122, .145, .200, .062, .108), (.128, .070, .185, .044, .060)], coxa, 6, par=True, tampa=False); m.tubo('canela', [(.127, .110, .190, .048, .066), (.130, .040, .185, .046, .058)], coxa, 6, par=True, tampa=False)
patinha(m, 'pe', .125, .120, .335, .080, .074, PELE)
m.tubo('braco', [(.085, .385, .200, .040, .050), (.150, .320, .200, .056, .064), (.192, .262, .205, .058, .064)], lambda t: t.cor(AGUA).img, 6, par=True)
m.tubo('antebraco', [(.182, .284, .200, .044, .044), (.120, .264, .275, .046, .046)], tom(PELE, .5, .20), 6, (0, 1, 0), True)
m.tubo('mao', [(.140, .266, .250, .046, .048), (.108, .266, .305, .062, .064), (.088, .260, .352, .038, .040)], lambda t: (t.cor(PELE, luz=t.luz * .6 + .40), t.cor(TERRA, (abs(abs(t.x) - .100) < .0035) & (t.z > .335) & (t.y < .275), luz=.1), t.img)[2], 7, (0, 1, 0), True)
# gola e capa
pano_c = lambda t: t.cor(AGUA, luz=t.luz * .9 + .10).img; forro = lambda t: t.cor(AGUA, luz=.22).img
G0, G1, G2, G3, G4 = (0, .408, .318), (.125, .428, .275), (.198, .366, .250), (.105, .342, .325), (0, .300, .345)
m.placa('tronco', [G0, G1, G2, G3], pano_c, forro, olha=(.2, .4, 1), par=True); m.placa('tronco', [G0, G3, G4], lambda t: t.cor(AGUA, luz=.74).img, forro, olha=(0, .1, 1), par=True)
m.placa('tronco', [G1, (.120, .432, .130), (.192, .366, .095), G2], pano_c, forro, olha=(1, .8, 0), par=True); m.placa('tronco', [(.120, .432, .130), (0, .438, .105), (0, .385, .050), (.192, .366, .040)], pano_c, forro, olha=(0, .7, -1), par=True)
def lateral(t): t.cor(AGUA, luz=t.luz * .8 + .16); remendo(t, t.z - .118, t.y - .245, .030); return t.img
m.placa('capa', [(.118, .425, .110), (.150, .385, .230), (.212, .165, .145), (.205, .172, -.020)], lateral, forro, olha=(1, 0, 0), par=True, dens=1.3); m.placa('capa', [(0, .428, .085), (.118, .425, .110), (.205, .172, -.020), (.115, .195, -.025), (0, .300, .030)], pano_c, forro, olha=(0, .1, -1), par=True)
# rabiola
R0, K1, B1, B2 = (0, .245, .050), (-.150, .052, -.100), (-.290, .155, -.235), (-.355, .290, -.310); fio = lambda o, *p: cordao_mel(o, p)
def cordao_mel(o, p):
    for d in (.011, -.011): m.tubo(o, [(x, y + d, z + d * .6, .0085, .0085) for x, y, z in p], ouro, 4, (1, .01, .02), tampa=False, livre=True, dens=.6)
fio('cauda1', R0, (-.030, .150, .025), (-.080, .085, -.025), K1); fio('cauda2', K1, (-.200, .050, -.145), (-.252, .085, -.198), B1); fio('cauda3', B1, (-.335, .220, -.285), B2)
bola(m, 'cauda1', (.022, .250, .052), .020, ouro, n=5); bola(m, 'cauda1', (-.022, .250, .052), .020, ouro, n=5); bola(m, 'cauda2', K1, .020, ouro)
laco_fita(m, 'cauda2', B1, (.75, .15, -.55), (-.1, 1, .1), .098, ouro); laco_fita(m, 'cauda3', B2, (.75, -.10, -.55), (.1, 1, .1), .090, ouro)
toque = lambda f, c: float(np.exp(-((f - c) / .075) ** 2))                      # em alerta, inclina uma orelha antes da outra
QX, QY = 62, 0                                     # rabiola estendida: por baixo do corpo ela o levantaria
anima_bipede(m, ((.52, -.80, 0), (-.50, -.16, .75)), 'chute', 'costas', passo=26, chute=80, mexe={'orelha': (3, 0, 2), 'vela': (4, 0, 0), 'capa': (4, 0, 0)},
    troca=dict(andar=lambda f: {'salto': .035 * abs(S(f))}, ataque=lambda f: {'salto': .10 * max(0, np.sin(np.pi * np.clip((f - .25) / .45, 0, 1)))}),
    extra=dict(ataque=lambda f: {'cauda1': (55 * np.sin(np.pi * f), 0, 0)}, espera=lambda f: {'orelha_D': (-6 * toque(f, .45), 0, 30 * toque(f, .45)), 'orelha_E': (-6 * toque(f, .62), 0, -34 * toque(f, .62))}, andar=lambda f: par('orelha', -10 + 8 * S(f, 2, -.1)), dano=lambda f: par('orelha', -28 * np.sin(np.pi * f)), queda=lambda f: {'cauda1': (QX * min(1, f / .6), QY * min(1, f / .6), 0)}))

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
