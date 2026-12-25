"""098 Gambalhote com rosto vivo: cara larga de queixo fino, focinho curto com fosforo, sorriso de canto com presa que abre e 10 caras. O corpo vem de 098_gambalhote.py; o original nao muda."""
import os, sys, types
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('098_gambalhote', sem=('olho',))
from lowpoly import Mascote
rv.avesso(Mascote)
import gamba, gamba_vivo as gv
gamba.cabeca_gamba = gv.cabeca
src = open(AQUI + '/098_gambalhote.py', encoding='utf8').read()
for velho, novo in (("(0, .590, 0), (0, .560, .050))", "(0, .590, 0), (0, .578, .050), topete=.92)"), ("(ROSA, (.020, .590, .070), (.095, .555, .110), (.200, .430, .125), .062)", "(ROSA, (.058, .588, .040), (.122, .560, .086), (.205, .425, .115), .050)")):      # cabeca mais alta e gola aberta no peito, como na ficha
    assert src.count(velho) == 1, velho; src = src.replace(velho, novo)
base = types.ModuleType('gambalhote_corpo'); base.__file__ = AQUI + '/098_gambalhote.py'; exec(compile(src, base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
rv.margem(m); MED, CARAS = gv.olhos(m, 'gambalhote')
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', gv.G['cara'], MED, CARAS, tudo=True) else 1)
