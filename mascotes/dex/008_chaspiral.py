"""008 Chaspiral: crianca de sombra, boneca-pipa chapeleira de cachos e cartola de xicara."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

CR, ROSA, TEAL = rampa('d8a884', 'f4cfae', 'fde8cc'), rampa('ab324a', 'dc4460', 'f46c7c', 'fa9098'), rampa('0c4448', '107078', '16989a', '40c4b8')
OURO, TINTA, CAFE = rampa('985c08', 'dc9014', 'fcb830', 'ffdc78'), rampa('300c14'), rampa('5c2c14', '8c4c24')
m = Mascote('Chaspiral', (512, 512), 2400)
m.osso('tronco', None, (0, .46, .02)); m.osso('cabeca', 'tronco', (0, .575, .03)); m.osso('broto', 'cabeca', (.0, .865, .03)); m.osso('capa', 'tronco', (.030, .550, -.040), True); m.osso('asa', 'tronco', (.075, .510, .02), True); m.osso('cacho', 'cabeca', (.105, .680, .01), True)
def rosto(t):
    a = abs(t.x); fr = t.u < .5; t.cor(ROSA, luz=t.luz * .6 + .28); t.cor(CR, fr & (t.y < .690 + .9 * abs(a - .045 * (a < .045)) * (a < .06) + .05 * (a >= .06)) & (a < .100) & (t.z > .06), luz=t.luz * .3 + .66)
    olhar(t, (.052, .658, .13), (.35, 0, .94), .021, .031, (rampa('085058'), rampa('20a8a4')), bravo=.06, cilio=.8, branco=False, pupila=.42)
    t.cor(TINTA, fr & (a < .010) & (abs(t.y - .612) < .010), luz=0.); t.cor(ROSA, fr & (a < .006) & (abs(t.y - .610) < .006), luz=.7); return t.img
m.tubo('cabeca', [(0, .775, .020, .070, .075), (0, .735, .030, .118, .110), (0, .665, .035, .124, .115), (0, .610, .040, .090, .092), (0, .568, .050, .024, .035)], rosto, 8, dens=1.8)
mecha = lambda t: t.cor(ROSA, luz=.40 + .34 * (t.u < .42) - .16 * (t.v > .80)).img
for c, R, r, k, h in (((.180, .745, .020), .052, .030, -70, (.085, .745, .0)), ((.205, .630, .035), .050, .028, 100, (.095, .665, .0)), ((.265, .690, -.030), .044, .026, 100, (.10, .70, -.04)), ((.140, .555, .010), .040, .024, 110, (.08, .62, -.01))): espiral(m, 'cacho', c, R, r, mecha, 1 if k < 0 else -1, k, 1.2, 8, haste=h)
def xicara(t): t.cor(CR, luz=t.luz * .5 + .40); a = abs(t.x); t.cor(OURO, (t.u < .5) & (abs(t.y - .835) < .026) & (a < .006 + .55 * abs(t.y - .835)), luz=.5); return t.img
m.tubo('cabeca', [(0, .772, .030, .088, .088), (0, .788, .030, .092, .092), (0, .790, .030, .062, .062), (0, .880, .030, .094, .094)], xicara, 8, tampa=False); m.tubo('cabeca', [(0, .866, .030, .084, .084), (0, .868, .030, .001, .001)], liso(CAFE), 8, tampa=False)
laco(m, 'cabeca', (-.100, .835, .030), .030, .011, liso(CR), (1, 0, 0), 1.1, 7)
for a, b, w in (((0, .860, .03), (-.030, .995, .015), .10), ((.02, .860, .02), (.125, .955, -.010), .085)): a, b = V(*a), V(*b); d = b - a; l = uni(np.cross(d, V(0, 0, 1))) * w / 2; m.placa('broto', [a, a + d * .55 + l, b + l * .55, b - l * .45, a + d * .60 - l], lambda t: t.cor(TEAL, luz=.42 + .34 * (t.x * .8 + t.y > .92)).img, liso(TEAL, -.15), livre=True)
def corpo(t): a = abs(t.x); t.cor(TEAL, luz=t.luz * .6 + .26); t.cor(ROSA, (t.u < .5) & (t.y < .440 - .2 * a), luz=.55 + .25 * (a > .03)); t.cor(CR, (t.u < .5) & (a < .012) , luz=.8); t.cor(OURO, (t.u < .5) & (abs(t.y - .447 + .2 * a) < .006), luz=.7); return t.img
pipa(m, 'tronco', [(.580, .045, .085, -.01), (.525, .090, .100, -.040), (.430, .085, .095, -.035), (.330, 0, .04, .04)], corpo, 8, 1.4)
verm = lambda t: t.cor(ROSA, luz=.30 + .30 * (t.y > .535 + .1 * (t.x - .05))).img
pano(m, 'tronco', [(0, .545, .118), (.075, .590, .110), (.092, .535, .112), (.060, .490, .115)], verm); m.placa('tronco', [(0, .570, .130), (.020, .545, .136), (0, .515, .134), (-.020, .545, .136)], liso(OURO, .1), None, livre=True)
# capa de borboleta, com pontas enroladas
manto = lambda t: t.cor(TEAL, luz=.34 + .24 * (t.y > .40 + 1.0 * t.x)).img; avesso = lambda t: t.cor(CR if False else TEAL, luz=.52).img
pano(m, 'capa', [(.015, .560, -.045), (.255, .745, -.110), (.270, .540, -.080), (.120, .500, -.050)], manto, avesso); rosa = lambda t: t.cor(ROSA, luz=.40 + .22 * (t.x > .17)).img
pano(m, 'capa', [(.015, .545, -.045), (.270, .535, -.085), (.255, .380, -.095), (.130, .345, -.070)], rosa, rosa); bola(m, 'capa', (.250, .735, -.100), .018, liso(OURO), True, 5)
espiral(m, 'capa', (.320, .735, -.115), .052, .026, mecha, 1, 190, 1.2, 8, haste=(.240, .690, -.10)); espiral(m, 'capa', (.285, .395, -.100), .044, .024, mecha, 1, 170, 1.15, 8, haste=(.215, .440, -.09))
# bracos: um aberto, o outro com o pirulito
manga = lambda t: t.cor(TEAL, luz=t.luz * .6 + .30).img; pele = liso(CR, .15); punho = liso(OURO, .05)
m.tubo('asa_D', [(-.060, .525, .020, .030, .032), (-.150, .480, .035, .056, .050), (-.225, .455, .050, .060, .050)], manga, 6, (0, 0, 1), livre=True); m.tubo('asa_D', [(-.215, .457, .048, .044, .040), (-.250, .447, .052, .046, .042)], punho, 6, livre=True); m.tubo('asa_D', [(-.240, .450, .050, .026, .024), (-.300, .440, .058, .036, .022), (-.315, .440, .060, .020, .014)], pele, 6, livre=True)
for b in ((-.300, .500, .075), (-.345, .485, .065), (-.360, .445, .062), (-.335, .400, .060)): a = V(-.300, .443, .058); b = V(*b); m.tubo('asa_D', [(*a, .014, .014), (*(a + (b - a) * .85), .015, .015), (*b, .007, .007)], pele, 5, livre=True)
m.tubo('asa_E', [(.060, .525, .025, .030, .032), (.130, .465, .070, .054, .050), (.170, .440, .115, .056, .050)], manga, 6, (0, 1, 0), livre=True); m.tubo('asa_E', [(.165, .443, .108, .042, .040), (.185, .434, .130, .044, .040)], punho, 6, (0, 1, 0), livre=True); bola(m, 'asa_E', (.205, .425, .155), .036, pele, n=6)
vareta(m, 'asa_E', (.165, .320, .150), (.262, .530, .172), .010, liso(OURO)); bola(m, 'asa_E', (.165, .318, .150), .016, liso(OURO), n=5)
def pirulito(t): x, y = t.x - .272, t.y - .560; d, g = np.hypot(x, y), np.arctan2(y, x) / (2 * np.pi); t.cor(TEAL, luz=.75); t.cor(OURO, ((d / .024 + g) % 1 < .45) | (d > .044), luz=.65); return t.img
th = np.radians(np.arange(0, 360, 45) + 22.5); m.placa('asa_E', [(.272 + .054 * np.cos(a), .560 + .054 * np.sin(a), .178) for a in th], pirulito, pirulito, livre=True, dens=1.4)
# rabiola com guizo e pingentes
u = rabiola(m, 'cauda', 'tronco', [(0, .400, -.045, .020), (.010, .345, -.040, .020), (-.045, .290, .0, .020), (-.070, .245, .030, .020), (-.020, .200, .020, .018), (.055, .180, -.010, .016)], liso(TEAL, .12), (0, 2, 4), 5, 1.)
def guizo(t): t.cor(OURO, luz=t.luz * .7 + .25); t.cor(TINTA, (t.u < .25) & (abs(t.v - .55) < .05), luz=0.); return t.img
bola(m, u, (.066, .172, -.012), .020, liso(OURO), n=5); bola(m, u, (.100, .115, -.010), .050, guizo, n=7)
for c, w, r in (((-.095, .120, .025), .030, ROSA), ((-.050, .085, .035), .034, CR), ((.012, .075, .030), .036, TEAL)): x, y, z = c; vareta(m, 'cauda2', (-.030, .205, .020), (x, y + .045, z), .006, liso(OURO)); g = lambda t, r=r, c=c, w=w: (t.cor(r, luz=.70), t.cor(OURO, quadro(t, c, (0, 0, 1), w * .4, w * .5), luz=.6), t.img)[-1]; m.placa('cauda2', [(x, y + .055, z), (x + w, y + .022, z), (x + w * .8, y - .030, z), (x, y - .060, z), (x - w * .8, y - .030, z), (x - w, y + .022, z)], g, g, livre=True)
anima_voa(m, .08, 9, ritmo=2, golpe='giro', mexe={'capa': (0, 6, 3), 'cacho': (2, 0, 4), 'broto': (4, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
