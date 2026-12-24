"""Rebocare: capitao jacare de casaco e ancora, adulto do Cais. A ancora mora na mao direita, como na arte."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from cais import *

m = Mascote('Rebocare', (512, 512), 1900, dz=.38)
bipede(m, (0, 1.0, .38), (0, 1.12, .38), (0, 1.62, .36), (.33, 1.42, .34), (.47, 1.15, .34), (.60, .96, .35), (.15, .95, .38), (.25, .50, .38), (.28, .17, .34))
m.osso('casaco', 'quadril', (.17, 1.09, .38), True); m.osso('ancora', 'mao_D', (-.63, .88, .36))
def cabeca(t):
    t.cor(ANIL); l = 1.672 + .22 * np.clip(.62 - t.z, 0, .16); m_ = (t.y < l) & (t.z > .36); t.cor(CEU, m_); d = abs((t.z * 26 + t.x * 14) % 1 - .5) * 2; t.cor(BRANCO, (t.y < l + .002) & (t.y > l - .026 * d) & (t.z > .45)); t.cor(ANIL, (abs(t.y - l - .004) < .005) & (t.z > .44), luz=.05)
    a, h, f = t.plano((.038, 1.720, .665), (.35, .6, .7)); t.cor(PRETO, f & ((a / .012) ** 2 + (h / .008) ** 2 < 1)); olho(t, (.082, 1.785, .487), (.60, .12, .78), .038, .032, VERDE, bravo=.45, giro=.1); gorro(t, 1.825, .42, (1.735, .24)); return t.img
def corpo(t): t.cor(AREIA, luz=t.luz * .6 + .32); f = (abs(t.x) < .175) & (t.u < .5); t.cor(AZUL, f); ventre(t, .150, 1.52, .115, .96, .6); return t.img
def calca(t): return t.sombra(abs((t.u * 3 + t.v) % 1 - .5) < .05, .2).cor(MARINHO).img
def aba(quais, sinal=0):
    def f(t):
        t.cor(AREIA, luz=t.luz * .5 + .40)
        if sinal: onda(t, (.435, .62, .54), (.55, .1, .83), .125, MARINHO, sinal)
        borda(t, CORAL, .036, quais); return t.img
    return f
forro = lambda t: t.cor(LILAS, luz=t.luz * .5 + .15).img
m.tubo('cabeca', [(0, 1.688, .700, .048, .034), (0, 1.686, .640, .088, .060), (0, 1.700, .540, .102, .082), (0, 1.745, .455, .128, .112), (0, 1.760, .355, .134, .112), (0, 1.74, .265, .09, .09)], cabeca, 10, (0, 1, 0), dens=1.4)
chapeu(m, (1.805, .525), (2.020, .430), (.225, 1.895, .195), (1.735, .215), .030)
m.tubo('tronco', [(0, 1.70, .37, .105, .105), (0, 1.50, .38, .135, .130)], liso(CEU), 8, tampa=False)
boia(m, 'tronco', (0, 1.535, .315), .262, .088, GOMOS, 40, n=9, vao=36)
m.tubo('tronco', [(0, 1.58, .36, .17, .13), (0, 1.44, .375, .290, .195), (0, 1.27, .385, .245, .188), (0, 1.10, .385, .190, .165), (0, 1.02, .385, .17, .15)], corpo, 10, tampa=False, dens=1.1)
emblema(m, 'tronco', (0, 1.375, .577), .090)
m.tubo('braco', [(.26, 1.48, .34, .08, .09), (.355, 1.38, .34, .118, .125), (.44, 1.22, .34, .098, .102), (.49, 1.12, .34, .080, .084)], liso(AZUL), 8, par=True, tampa=False)
m.tubo('antebraco', [(.45, 1.19, .34, .085, .088), (.525, 1.07, .345, .096, .096), (.61, .945, .35, .066, .070)], liso(AZUL), 8, par=True, tampa=False)
m.tubo('mao', [(.59, .975, .35, .064, .068), (.645, .885, .36, .086, .064), (.655, .845, .36, .072, .050)], liso(AZUL), 6, par=True)
dedos(m, 'mao', [((.605, .870, .37), (.590, .735, .41)), ((.655, .860, .36), (.665, .715, .40)), ((.695, .880, .35), (.725, .755, .38)), ((.630, .935, .40), (.655, .880, .49))], .032, liso(AZUL), .55)
m.tubo('quadril', [(0, 1.10, .385, .182, .160), (0, .98, .385, .225, .190), (0, .84, .385, .19, .18), (0, .74, .385, .07, .10)], calca, 8)
m.tubo('coxa', [(.11, 1.0, .385, .130, .165), (.19, .74, .385, .158, .182), (.24, .50, .385, .155, .175), (.25, .385, .385, .13, .15), (.25, .36, .385, .07, .08)], calca, 8, par=True)
m.tubo('canela', [(.25, .46, .385, .088, .098), (.268, .30, .37, .086, .096), (.28, .14, .345, .084, .094)], lambda t: (t.cor(ANIL), t.cor(AZUL, t.y < .25), t.img)[2], 8, par=True, tampa=False)
pe(m, .285, .245, .59, .118, .165, liso(AZUL), garra=.044, comp=.12, abre=.075)
m.placa('casaco', [(.13, 1.12, .600), (.315, .265, .690), (.625, .475, .380), (.245, 1.14, .400)], aba((0, 1), 1), forro, olha=(.5, .1, .8), par=True)
m.placa('casaco', [(.015, 1.13, .195), (.245, 1.14, .400), (.625, .475, .380), (.335, .300, -.010)], aba((2, 3)), forro, olha=(.3, .1, -.9), par=True)
cauda(m, [(0, .80, .26, .155), (0, .66, .10, .160), (0, .580, -.08, .145), (0, .570, -.26, .125), (0, .620, -.44, .105), (0, .720, -.58, .080), (0, .880, -.68, .046), (0, 1.02, -.705, 0)], rabo(ANIL, .4), (0, 2, 4), 8)
espinhos(m, [('cauda1', (0, .75, .03), (0, .860, -.09)), ('cauda2', (0, .705, -.14), (0, .815, -.25)), ('cauda3', (0, .715, -.46), (0, .835, -.500)), ('cauda3', (0, .790, -.56), (0, .905, -.595)), ('cauda3', (0, .875, -.645), (0, .985, -.650))], .040, 1.5)
m.tubo('cauda2', [(0, .585, -.340, .128, .128), (0, .610, -.405, .124, .124)], liso(CORDA, .15), 8, (1, 0, 0), tampa=False); laco(m, 'cauda2', (.05, .375, -.385), .045, .017, liso(CORDA, .15), (.35, 0, .94), 1.9)
# ancora: eixo D saindo da mao, por cima do ombro
from lowpoly import uni
D = uni(V(.76, .36, -.54)); E_ = uni(V(0, 1, 0) - D * D[1]); K = V(-.63, .88, .36); q = lambda a, b=0.: tuple(K + D * a + E_ * b); ferro = liso(MARINHO, .14); F = tuple(np.cross(D, E_))
m.tubo('ancora', [(*q(-.17), .030, .030), (*q(.88), .042, .042)], ferro, 6, F, livre=True)
m.tubo('ancora', [(*q(-.25 + .078 * np.cos(a), .078 * np.sin(a)), .026, .026) for a in np.linspace(0, 2 * np.pi, 9)], ferro, 4, F, tampa=False, livre=True)
m.tubo('ancora', [(*q(.60, .43), 0, 0), (*q(.78, .30), .060, .032), (*q(.89, .12), .062, .036), (*q(.92, 0), .064, .038), (*q(.89, -.12), .062, .036), (*q(.78, -.30), .060, .032), (*q(.60, -.43), 0, 0)], ferro, 4, F, livre=True)
for s in (1, -1): m.cone('ancora', q(.80, .27 * s), q(.86, .43 * s), .045, ferro, 4, frente=F, tampa=False, livre=True); m.cone('ancora', q(.72, .33 * s), q(.60, .27 * s), .040, ferro, 4, frente=F, tampa=False, livre=True)
def segura(cima, frente, rumo):
    """Braco direito e ancora: rumo = para onde o cabo aponta, visto do tronco."""
    b = aponta(m, 'D', cima, frente); w = qmul(qmul(b['braco_D'], b['antebraco_D']), b['mao_D']); return {**b, 'ancora': qmul(inv(w), vira(D, uni(V(*rumo))))}
ombro = segura((.62, -.70, .30), (.05, .92, .20), tuple(D)); alto = segura((.55, .80, -.10), (.0, .85, -.40), (.25, .55, -.80)); bate = segura((-.10, .15, 1.), (-.15, .20, .97), (.10, .38, .92)); cai = segura((.7, -.6, .3), (.4, -.5, .75), (-.35, -.42, .84))
fixo = lambda t: ombro
anima_bipede(m, ((.42, -.88, .12), (.28, -.70, .60)), 'pesado', 'joelho', passo=22, pesado=.6, mexe={'casaco': (4, 0, 4)}, tempos={'ataque': 1.4},
    troca=dict(espera=fixo, andar=fixo, dano=fixo, vitoria=lambda t: segura((.60, .60, .10), (.1, .98, .1), (.55, .80, -.2)), ataque=chaves((0, ombro), (.34, alto), (.48, bate), (.64, bate), (1, ombro)), queda=chaves((0, ombro), (.6, cai), (1, cai))))

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
