"""046 Azuligero com rosto vivo: ave-dragao de olho agua, bico que abre e 10 caras. O corpo vem de 046_azuligero.py com cores chapadas; o original nao muda."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from azul_vivo import *
base, m = corpo('046_azuligero', [('.95); crista', '1.12); crista'), ('[((0, Y + .260, .130), False), ((.060, Y + .215, .140), True), ((.095, Y + .170, .190), True)], .060', '[((0, Y + .300, .130), False), ((.082, Y + .250, .130), True), ((.130, Y + .175, .180), True)], .046'), ('(t.img * .74).astype(np.uint8) // 8 * 8', 'AVESSO(t.img)')], AVESSO=avesso); MED = rosto_garca(m, 'azuligero')
CARAS = rv.caras(dict(abre=.85, bravo=.85, pupila=.8, boca=0), feliz=dict(boca=.5), animado=dict(boca=.9), triste=dict(boca=.1), dormindo=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, m.molde_garca, MED, CARAS))
