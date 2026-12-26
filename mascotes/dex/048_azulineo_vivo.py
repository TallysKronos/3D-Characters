"""048 Azulineo com rosto vivo: garca-pipa de olho agua, bico que abre e 10 caras. O corpo vem de 048_azulineo.py com cores chapadas; o original nao muda."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from azul_vivo import *
base, m = corpo('048_azulineo', [('1.12, .035)', '1.30, .035)'), ('[((0, .990, -.080), False), ((.075, .930, -.050), True), ((.110, .865, -.040), True)], .062', '[((0, 1.075, -.070), False), ((.090, 1.010, -.080), True), ((.150, .905, -.060), True)], .052'), ('(t.img * .76).astype(np.uint8) // 8 * 8', 'AVESSO(t.img)'), ('(0, .715, .020, .046, .050), (0, .680, .010, .038, .040)', '(0, .715, .012, .044, .048), (0, .680, -.008, .038, .040)'), ('(0, .705, .015, .036, .038), (0, .665, .010, .050, .055)', '(0, .705, .002, .037, .039), (0, .665, -.012, .046, .050)')], AVESSO=avesso); MED = rosto_garca(m, 'azulineo')
CARAS = rv.caras(dict(abre=.95, bravo=.8, pupila=.85, boca=.55), feliz=dict(boca=.7), triste=dict(boca=.1), desconfiado=dict(boca=.05), dormindo=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, m.molde_garca, MED, CARAS))
