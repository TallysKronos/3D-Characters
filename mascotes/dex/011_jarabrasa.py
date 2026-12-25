"""011 Jarabrasa: crianca de fogo, serpente de pano com capelo de pipa."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

RUB, CR, FOGO = rampa('6b0b1e', '9c1430', 'd01c34', 'f83448'), rampa('d8a47c', 'f0cca4', 'fee8d0'), rampa('c06410', 'f0901c', 'fcb440')
OURO, BAMBU, TINTA, VERDE = rampa('9c5c08', 'e0a010', 'fcc830', 'ffe884'), rampa('8c5010', 'd08c28', 'f4b84c'), rampa('240810'), rampa('0c4c30', '0c7c4c', '1ca060')
m = Mascote('Jarabrasa', (512, 512), 2000)
m.osso('tronco', None, (0, .56, 0)); m.osso('vela', 'tronco', (0, .56, -.05)); m.osso('pescoco', 'tronco', (0, .64, .02)); m.osso('cabeca', 'pescoco', (0, .765, .02)); m.osso('crista', 'cabeca', (0, .85, -.01))
seda = facetas(RUB, .02, 13.)
def rosto(t):
    a = abs(t.x); t.cor(RUB, luz=t.luz * .55 + .36); t.cor(CR, (t.y < .800 - .30 * (t.z - .05)) & (t.z > .01), luz=t.luz * .3 + .62); t.cor(FOGO, (abs(a - .5 * ((t.z * 22) % 1 - .5) * .05) < .012) & (t.y > .79) & (t.z > .06), luz=.7); t.cor(TINTA, (np.hypot(a - .016, t.z - .178) < .006) & (t.y > .78), luz=0.); t.cor(FOGO, (a > .050) & (t.y > .845) & (t.z > .02) & (t.z < .10), luz=.7)
    t.cor(CR, poli(t.z, t.y, [(.02, .800), (.050, .845), (.085, .853), (.14, .815), (.14, .78), (.02, .78)]) & (a > .03), luz=.85); olhar(t, (.070, .816, .110), (.72, .10, .68), .030, .029, (rampa('b05c08'), rampa('fcc020')), bravo=.42, cilio=.7, palpebra=.55); t.cor(TINTA, (abs(t.y - .757 - .10 * (t.z - .1)) < .0035) & (t.z > .07), luz=0.); return t.img
m.tubo('cabeca', [(0, .815, -.055, .050, .050), (0, .820, .0, .090, .075), (0, .815, .070, .092, .072), (0, .795, .130, .060, .050), (0, .778, .180, .034, .032), (0, .770, .198, .014, .014)], rosto, 8, (0, 1, 0), dens=1.7)
esp = lambda c=0.: (lambda t: t.cor(RUB, luz=t.luz * .55 + .34 + c).img)
for a, b, r, p in (((0, .860, .080), (0, 1.0, -.130), .060, False), ((.045, .865, .050), (.060, .965, -.165), .050, True), ((.070, .840, .010), (.115, .895, -.205), .048, True), ((.072, .800, -.010), (.110, .800, -.170), .044, True), ((0, .880, -.010), (0, .900, -.210), .060, False)): a, b = V(*a), V(*b); m.tubo('crista', [(*a, r * .7, r * .4), (*(a + (b - a) * .4), r, r * .5), (*b, 0, 0)], esp(.06 * (r < .05)), 4, (0, 1, 0), par=p, tampa=False)
def pesc(t): seda(t); t.cor(CR, (t.u < .36), luz=.70 + .12 * (np.floor(t.v * 5) % 2)); return t.img
m.tubo('pescoco', [(0, .800, -.010, .058, .055), (0, .730, .005, .064, .062), (0, .640, .035, .085, .080), (0, .570, .050, .080, .085)], pesc, 8, tampa=False)
for i in range(9): a = 2 * np.pi * i / 9; bola(m, 'pescoco', (.078 * np.sin(a), .712 - .012 * np.cos(a), .010 + .080 * np.cos(a)), .023, liso(CR, .05), n=5)
def guizo(t): t.cor(OURO, luz=t.luz * .7 + .25); t.cor(TINTA, (t.u < .10) & (t.v > .5) | (t.u < .22) & (abs(t.v - .5) < .06), luz=0.); return t.img
bola(m, 'pescoco', (0, .672, .125), .040, guizo, n=7); folha(m, 'pescoco', (.045, .690, .105), (.075, .605, .125), .055, liso(VERDE, .1), par=False)
def cobra(t): seda(t); z = abs(((t.v * 9) % 1) - .5) * .30; t.cor(FOGO, abs(t.u - .30 - z) < .075, luz=.62); return t.img
# anel do corpo
W = [(0, .640, .060, .070), (.095, .600, .070, .082), (.135, .565, -.030, .084), (.060, .575, -.125, .084), (-.060, .565, -.130, .084), (-.135, .540, -.040, .084), (-.100, .510, .060, .078), (-.010, .480, .070, .064), (.005, .435, .015, .034)]
Pt = np.array([w[:3] for w in W]); Tg = uni(np.gradient(Pt, axis=0)); la = [uni(np.cross(t, V(0, 1, 0)) + V(0, 1e-6, 0)) for t in Tg]
for i in range(1, len(la)): la[i] = -la[i] if la[i] @ la[i - 1] < 0 else la[i]
m.tubo('tronco', [(*w[:3], w[3], w[3]) for w in W], cobra, 7, (0, 1, 0), livre=True, tang=Tg, corte=la, dens=1.2)
# capelo
T, C, L, B = (0, .905, -.050), (.155, .885, -.045), (.222, .745, -.050), (0, .520, -.075); ou, pau = liso(OURO, .05), liso(BAMBU, .12)
def capelo(t): t.cor(RUB, luz=.42 + .18 * (t.y > .62 + .8 * t.x)); t.cor(FOGO, (t.y < .800 - .20 * t.x + .055 * (abs((t.x * 17) % 1 - .5) * 2)) & (t.y > .720 - .5 * t.x + .055 * (abs((t.x * 17) % 1 - .5) * 2)), luz=.6); return t.img
pano(m, 'vela', [T, C, L, B], capelo, lambda t: (capelo(t), t.cor(RUB, t.y < .70, luz=.3), t.img)[-1]); varal(m, 'vela', [T, C, L, B], .012, pau); vareta(m, 'vela', (0, .900, -.066), (0, .530, -.088), .012, pau); vareta(m, 'vela', (0, .800, -.068), L, .010, pau, True)
for p, r in ((C, .026), (L, .028)): bola(m, 'vela', p, r, ou, True)
bola(m, 'vela', T, .024, liso(CR)); bola(m, 'vela', B, .024, liso(CR))
bola(m, 'tronco', (.005, .432, .012), .046, liso(CR, .05), n=7)
for nome, pts in (('fitaA', [(-.010, .420, .010, .020), (-.035, .345, .030, .036), (-.010, .260, .000, .036), (-.065, .200, -.030, .040), (-.145, .165, .040, .036), (-.205, .085, .110, 0)]), ('fitaB', [(.015, .420, .005, .020), (.050, .345, -.010, .036), (.085, .235, -.060, .042), (.055, .150, -.070, .042), (-.030, .120, -.040, .036), (-.100, .050, .0, 0)])): rabiola(m, nome, 'tronco', pts, seda, (0, 2, 3), 5, .45)
anima_voa(m, .07, golpe='mergulho', queda='frente', mexe={'vela': (3, 0, 2), 'crista': (3, 0, 0), 'pescoco': (3, 4, 0)}, giro=1)
if __name__ == '__main__': salva(m, __file__)
