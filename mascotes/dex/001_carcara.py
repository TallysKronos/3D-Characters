"""001 Carcara: crianca de vento, pipa-gaviao de asas de pena."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

LAR, VINHO, CR = rampa('a83c0c', 'd8520f', 'f0701c', 'fa9038'), rampa('4e1a1e', '702a2c', '8c3a38', 'a84e44'), rampa('c88a54', 'eab878', 'fbd9a0', 'fff0cc')
OURO, MARROM = rampa('b06408', 'eca01c', 'fcc83c'), rampa('6e2408', '9a3a0e', 'c4581a')
m = Mascote('Carcará', (512, 512), 1700)
m.osso('cabeca', None, (0, .64, 0)); m.osso('asa', 'cabeca', (.195, .690, -.01), True)
def rosto(t):
    a = abs(t.x); fr = t.u < .5; t.cor(LAR, luz=t.luz * .5 + .38 - .20 * ((t.y > .76) & (a > .10)) - .12 * ~fr)
    t.cor(LAR, fr & (a < .085) & (t.y > .74) & (a < .5 * (t.y - .70)), luz=.95); t.cor(CR, fr & (a < .040) & (t.y > .60) & (a < .22 * (.93 - t.y) + .004), luz=.80)
    t.cor(CR, fr & (t.y < .635 - .55 * a) & (t.y < .66), luz=.64 + .25 * (t.x < .03)); t.cor(VINHO, fr & (a > .120 + .5 * abs(t.y - .735)) & (t.y > .60), luz=.55); t.cor(VINHO, fr & (t.y < .60) & (a > .72 * (t.y - .405)) , luz=.5)
    t.cor(MARROM, fr & poli(a, t.y, [(.062, .768), (.100, .792), (.160, .772), (.168, .752), (.110, .760)]), luz=.6); olhar(t, (.088, .690, .090), (.42, .05, .9), .044, .050, (rampa('7a2408'), rampa('d8601c')), bravo=.02, cilio=.4, tam=.74, palpebra=1.); return t.img
pipa(m, 'cabeca', [(.925, 0, 0, 0), (.80, .125, .070, -.030), (.70, .212, .100, -.035), (.60, .140, .095, -.035), (.50, .070, .055, -.030), (.40, 0, 0, 0)], rosto, 8, 1.6)
m.tubo('cabeca', [(0, .672, .085, .034, .026), (0, .660, .125, .030, .026), (0, .622, .152, .012, .012), (0, .598, .146, 0, 0)], liso(OURO, .1), 6, (0, 1, 0))
L, T, Bx, C = (.212, .700, .026), (0, .925, .005), (0, .400, .005), (0, .700, -.040); pau = liso(MARROM, .1)
varal(m, 'cabeca', [T, L], .011, pau); varal(m, 'cabeca', [L, Bx], .011, pau); vareta(m, 'cabeca', (0, .90, -.012), (0, .43, -.012 - .02), .010, pau); vareta(m, 'cabeca', (0, .70, -.042), (.200, .70, -.020), .010, pau, True)
bola(m, 'cabeca', L, .024, liso(LAR), True); bola(m, 'cabeca', (0, .70, -.045), .018, liso(LAR), n=5)
# argola de corda no topo e no de baixo
bola(m, 'cabeca', (0, .930, .0), .028, liso(LAR, -.1)); laco(m, 'cabeca', (0, .966, 0), .036, .014, liso(LAR, .1), (1, 0, 0), 1., 6); bola(m, 'cabeca', (0, .368, .0), .040, liso(LAR), n=7); bola(m, 'cabeca', (0, .405, .0), .026, liso(LAR, -.15))
folha(m, 'cabeca', (.02, .44, -.01), (.068, .43, -.01), .07, liso(LAR, -.1), meio=.6)
# asas: tres camadas de penas, da frente para tras
R = V(.200, .690, -.005); cor = lambda c, l=.7: (lambda t: t.cor(c, luz=l - .22 * (t.v > .80)).img)
for b, w, c, l, z in (((.410, .775), .105, LAR, .70, .006), ((.350, .665), .100, LAR, .52, .012), ((.345, .610), .060, CR, .80, .002), ((.310, .558), .060, CR, .66, .004), ((.262, .515), .055, CR, .80, .006), ((.212, .505), .050, CR, .62, .008),
                      ((.428, .700), .070, VINHO, .75, -.012), ((.385, .585), .068, VINHO, .50, -.014), ((.330, .515), .066, VINHO, .75, -.012), ((.255, .478), .060, VINHO, .50, -.014)):
    pena(m, 'asa', R + V(0, 0, z), (*b, -.055 + z * 2), w * 1.25, cor(c, l), cor(LAR if c is not VINHO else VINHO, l - .2))
# duas rabiolas com pingente
for nome, pts, p in (('fitaA', [(-.010, .350, 0, .020), (-.020, .285, .008, .022), (-.085, .225, .030, .022), (-.145, .165, .050, .017)], V(-.185, .010, .060)), ('fitaB', [(.010, .350, 0, .020), (.030, .285, .004, .022), (.020, .215, .030, .022), (-.020, .160, .050, .017)], V(-.055, .003, .062))):
    u = rabiola(m, nome, 'cabeca', pts, liso(LAR), (0, 2)); e = V(*pts[-1][:3]); bola(m, u, e + (p - e) * .06, .030, liso(LAR, .08)); m.tubo(u, [(*(e + (p - e) * .15), .022, .018), (*p, .056, .044)], lambda t: (t.cor(LAR), t.cor(MARROM, t.v > .90, luz=.5), t.img)[-1], 6, livre=True)
anima_voa(m, .10, 24)
if __name__ == '__main__': salva(m, __file__)
