"""Bicavela: jacare jovem, lutador de vela na cauda, linha do Cais."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from cais import *

m = Mascote('Bicavela', (256, 512), 1700, dz=.33)
bipede(m, (0, .70, .33), (0, .80, .33), (0, 1.24, .33), (.175, 1.05, .32), (.31, .86, .33), (.425, .765, .34), (.12, .64, .33), (.205, .40, .33), (.225, .11, .30))
m.osso('fita1', 'tronco', (.08, 1.25, .16)); m.osso('fita2', 'fita1', (.30, 1.30, -.04))
def cabeca(t):
    t.cor(ANIL); l = 1.300 + .10 * np.clip(.66 - t.z, 0, .12) / .12 * (t.z < .60); m_ = (t.y < l - .01) & (t.z > .34); t.cor(CEU, m_); t.cor(ANIL, (abs(t.y - l + .012) < .005) & (t.z > .42), luz=.05)
    a, h, f = t.plano((.038, 1.355, .67), (.35, .6, .7)); t.cor(PRETO, f & ((a / .012) ** 2 + (h / .008) ** 2 < 1)); olho(t, (.092, 1.415, .468), (.62, .12, .76), .044, .036, (rampa('17606a'), rampa('58c4bc')), bravo=.45, giro=.12); return t.img
def corpo(t): t.cor(AZUL); ventre(t, .122, 1.08, .085, .68, .5); return t.img
def bermuda(t): return t.sombra(abs((t.u * 3 + t.v) % 1 - .5) < .05, .2).cor(MARINHO).img
m.tubo('cabeca', [(0, 1.322, .705, .048, .034), (0, 1.320, .645, .088, .060), (0, 1.335, .530, .105, .084), (0, 1.385, .440, .138, .122), (0, 1.395, .330, .146, .122), (0, 1.37, .235, .10, .10)], cabeca, 10, (0, 1, 0), dens=1.4)
m.cone('cabeca', (.070, 1.292, .610), (.072, 1.242, .615), .014, creme, 4, True, tampa=False)
espinhos(m, [('cabeca', (0, 1.475, .355), (0, 1.690, .215)), ('cabeca', (0, 1.455, .270), (0, 1.535, .100)), ('cabeca', (0, 1.365, .235), (0, 1.390, .090))], .042, 1.7); espinhos(m, [('cabeca', (.075, 1.46, .43), (.115, 1.575, .45)), ('cabeca', (.120, 1.41, .32), (.185, 1.465, .24))], .032, 1.2, True)
m.tubo('tronco', [(0, 1.32, .33, .092, .095), (0, 1.15, .33, .105, .100)], liso(ANIL), 8, tampa=False)
boia(m, 'tronco', (0, 1.185, .325), .182, .076, GOMOS, 22)
m.tubo('tronco', [(0, 1.17, .33, .12, .11), (0, 1.05, .335, .188, .145), (0, .93, .335, .162, .138), (0, .81, .335, .135, .125), (0, .74, .335, .12, .11)], corpo, 10, tampa=False)
branca = lambda t: (t.cor(AREIA, luz=.62), t.cor(CORAL, abs(t.p - V(*fim)).sum(-1) < .24, luz=.6), t.img)[2]
for b, c in (((.33, 1.375, -.04), (.545, 1.335, -.270)), ((.35, 1.215, -.05), (.570, 1.095, -.300))):
    fim = c; pinta = (lambda c: lambda t: (t.cor(AREIA, luz=.62), t.cor(CORAL, (np.linalg.norm(t.p - V(*c), axis=-1) < .17 + .35 * abs(t.y - np.interp(t.x, [.33, c[0]], [b[1], c[1]]))), luz=.6), t.img)[2])(c); fita(m, 'fita1', 'fita2', (.09, 1.25, .15), b, c, .046, pinta)
m.tubo('braco', [(.13, 1.09, .32, .048, .055), (.195, 1.03, .32, .068, .070), (.31, .865, .33, .053, .055)], liso(AZUL), 8, par=True, tampa=False)
m.tubo('antebraco', [(.285, .90, .33, .053, .055), (.36, .81, .335, .064, .064), (.44, .755, .34, .048, .050)], liso(AZUL), 8, par=True, tampa=False)
m.tubo('mao', [(.415, .775, .34, .045, .048), (.480, .715, .35, .072, .045), (.500, .690, .35, .055, .036)], liso(AZUL), 6, par=True)
dedos(m, 'mao', [((.470, .765, .37), (.535, .850, .40)), ((.505, .720, .36), (.590, .690, .37)), ((.495, .700, .35), (.530, .600, .37)), ((.465, .700, .34), (.445, .600, .36))], .024, liso(AZUL), .52)
m.tubo('quadril', [(0, .815, .335, .150, .140), (0, .77, .335, .180, .165), (0, .66, .335, .185, .172), (0, .57, .335, .08, .10)], bermuda, 8)
m.tubo('coxa', [(.10, .73, .335, .110, .150), (.16, .60, .335, .128, .165), (.175, .545, .335, .122, .160)], bermuda, 8, par=True, tampa=False)
m.tubo('coxa', [(.178, .565, .335, .132, .172), (.190, .50, .335, .140, .180), (.198, .435, .335, .122, .155), (.198, .42, .335, .06, .08)], liso(MARINHO, .12), 8, par=True)
m.tubo('canela', [(.198, .48, .335, .070, .080), (.210, .34, .325, .073, .080), (.220, .20, .300, .050, .056), (.226, .08, .300, .056, .064)], liso(AZUL), 8, par=True, tampa=False)
pe(m, .232, .235, .465, .074, .105, liso(AZUL), garra=.034, comp=.10, abre=.060)
G = lambda *p: tuple(gira_y([p], -42, .24)[0]); N = (float(np.cos(np.radians(42))), 0, float(np.sin(np.radians(42))))
cauda(m, [G(*p) for p in [(0, .54, .24, .110), (0, .42, .10, .118), (0, .350, -.06, .110), (0, .335, -.22, .096), (0, .370, -.38, .076), (0, .420, -.52, .056), (0, .465, -.645, .026)]], rabo(ANIL, .2), (0, 2, 4), 8, livre=True)
espinhos(m, [('cauda1', G(0, .50, .13), G(0, .600, .04)), ('cauda2', G(0, .435, -.05), G(0, .555, -.13)), ('cauda2', G(0, .415, -.20), G(0, .520, -.30))], .045, 1.3)
vela(m, 'cauda3', [G(0, .475, -.660), G(0, .455, -.350), G(0, .610, -.455), G(0, .760, -.485), G(0, .660, -.610)], None, G(0, .575, -.555), .085, N, -1, .022)
m.tubo('cauda3', [G(0, .435, -.590, .046, .046), G(0, .460, -.640, .044, .044)], liso(CORDA, -.1), 6, (1, 0, 0), livre=True); laco(m, 'cauda3', G(0, .355, -.62), .040, .014, liso(CORDA, -.05), (N[2], 0, -N[0]), 1.5)
anima_bipede(m, ((.62, -.70, .35), (.30, -.10, .95)), 'garra', 'frente', passo=30, mexe={'fita1': (5, 10, 6), 'fita2': (8, 14, 8)})

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
