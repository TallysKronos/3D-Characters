"""101 Gambalhote jovem com rosto vivo: cara larga de queixo fino, focinho curto com fosforo, sorriso de canto com presa que abre e 10 caras. O corpo vem de 101_gambalhote_jovem.py; o original nao muda."""
import os, sys, types
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('101_gambalhote_jovem', sem=('olho',))
from lowpoly import Mascote
rv.avesso(Mascote)
import gamba, gamba_vivo as gv
gamba.cabeca_gamba = gv.cabeca
base = types.ModuleType('jovem_corpo'); base.__file__ = AQUI + '/101_gambalhote_jovem.py'; exec(compile(open(base.__file__, encoding='utf8').read(), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
rv.margem(m); MED, CARAS = gv.olhos(m, 'gambalhoteJovem', giro=16, abre=.68, bravo=.75)
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', gv.G['cara'], MED, CARAS, tudo=True) else 1)
