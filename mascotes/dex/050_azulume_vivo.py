"""050 Azulume com rosto vivo: corujinha de mascara dobrada, olho grande lavanda e severo, bico curto que abre e 10 caras. O corpo vem de 050_azulume.py com cores chapadas; o original nao muda."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from azul_vivo import *
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .0; t.cor(AZU); t.cor(AZE, ~f & (y < .56)); d = f & poli(a, y, [(-.01, .515), (.018, .535), (.060, .592), (.130, .640), (.262, .712), (.196, .575), (.240, .520), (.185, .455), (.130, .440), (.100, .400), (.050, .420), (-.01, .395)])
    t.cor(CR, d); t.cor(CS, d & (y < .462 - .22 * abs(a - .09))); return t.img
base, m = corpo('050_azulume', [('(.200, .640, .030), (.165, .610, -.060)', '(.252, .700, .012), (.165, .610, -.060)'), ('(.200, .505, .050), (.170, .500, -.060)', '(.226, .520, .034), (.170, .500, -.060)'), ('t.v > .52, luz=.80), t.img)[-1]\nP', 't.v > .70, luz=.80), t.img)[-1]\nP'), ('[folha(m, \'crista\', (0, .715, .015), b, w, azul, liso(AZ, -.12), (0, .1, 1), .55, False) for b, w in', '[PLUMA(m, \'crista\', (0, .715, .015), b, w * .8, False) for b, w in'), ("m.tubo('cabeca', [(0, .530, .160, .024, .016), (0, .512, .195, .018, .016), (0, .465, .208, 0, 0)], ou, 6, (0, 1, 0)); ", ''), ("[(0, .395, .080), (.040, .400, .070), (.080, .405, .020), (.080, .405, -.040), (.040, .405, -.070), (0, .405, -.075)]], cara, 1.7)", "[(0, .395, .080), (.040, .400, .070), (.080, .405, .020), (.080, .405, -.040), (.040, .405, -.070), (0, .405, -.075)]], CARA, 2.6)")], CARA=cara, PLUMA=pluma)
dois(base.JADE, '1f9c98', '34c8be'); dois(base.ROXO, '4a3450', '66486c')
bicos(m, (0, .520, .150), 1., [(.018, .000, .010, .010), (.006, .022, .025, .022), (-.012, .044, .019, .019), (-.034, .056, .009, .010), (-.052, .056, 0, 0)], [(-.024, .004, .019, .011), (-.030, .024, .015, .010), (-.040, .042, 0, 0)], (-.012, -.010)); rv.margem(m)
OL, NO = rv.pousa(m, cara, .088, .538, .030); MED = gira(rv.medidas('azulume', OL, uni(NO * V(.9, .4, 1)), .44, iris=[[176, 164, 204], [130, 116, 160], [70, 60, 92]], longe=4.4), 6)
CARAS = rv.caras(dict(abre=1.2, bravo=1., pupila=.9, boca=0), feliz=dict(boca=.5), animado=dict(boca=.8), triste=dict(boca=.1), dormindo=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
