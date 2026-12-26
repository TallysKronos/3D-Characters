"""128 Lunim com rosto vivo: bebe-pipa de cara de lobo, olho verde amendoado de cilio, focinho em losango que abre pela metade de baixo e 10 caras. O corpo vem de 128_lunim.py com cores chapadas; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from vivo import *
import lupunhal
from voo import *
from vivo import *
for r, a, b in ((lupunhal.GRAF, '34323f', '4a4856'), (lupunhal.CREM, 'dcb894', 'fae2c2'), (lupunhal.AZUL, '16307e', '2349b6'), (lupunhal.TEAL, '1f6656', '2f8a76'), (lupunhal.BAMB, 'd0a060', 'f4d094'), (lupunhal.VERDE, '58ac42', '88da66')): dois(r, a, b)
GR, GRE, CR, CRE, AZ, AZE, TINTA, BOCA = map(c1, ('4a4856', '34323f', 'fae2c2', 'dcb894', '2349b6', '16307e', '14101c', '9a3448'))
OV = []
def cara(t):
    a, y = abs(t.x), t.y; f = t.n[..., 2] > -.12; pl = lambda q: f & poli(a, y, q); t.cor(AZ); t.cor(AZE, ~f | (y < .775) & (a > .16)); t.cor(GR, pl([(-.01, .735), (.10, .770), (.225, .705), (.300, .700), (.020, .440), (-.01, .440)])); t.cor(GRE, pl([(.300, .700), (.230, .640), (.150, .560), (.030, .440), (.020, .440), (.120, .575)]))
    t.cor(CR, pl([(.150, .742), (.235, .752), (.325, .708), (.205, .690), (.165, .665), (.172, .700)])); t.cor(CR, pl([(-.01, .600), (.030, .640), (.022, .690), (.062, .735), (.085, .800), (.150, .768), (.118, .840), (.080, .838), (.046, .800), (.020, .775), (.0, .765), (-.01, .765)]))
    t.cor(CR, pl([(-.01, .625), (.030, .612), (.055, .600), (.150, .622), (.100, .575), (.072, .545), (.010, .440), (-.01, .440)])); t.cor(CRE, pl([(.072, .545), (.050, .555), (.026, .520), (.004, .440), (.010, .440)])); t.cor(TINTA, pl([(-.01, .666), (.002, .666), (.039, .6285), (.033, .6285), (.0, .661), (-.01, .661)])); t.cor(BOCA, pl([(-.01, .632), (.024, .630), (.002, .603), (-.01, .603)]))
    if OV: d = np.stack([a, y, t.z], -1) - OV[0]; u, v = d @ OV[1], d @ OV[2]; t.cor(TINTA, f & poli(u, v, [(-.066, -.016), (-.046, .012), (-.020, .030), (.010, .037), (.036, .028), (.056, .026), (.076, .040), (.066, .012), (.050, -.006), (.030, -.024), (0, -.0335), (-.030, -.023), (-.050, -.008)]))
    return t.img
src = open(DEX + '/128_lunim.py', encoding='utf8').read(); i, j = src.index('def cara_(t):'), src.index('R = [[(0, .930')
base, m = corpo('128_lunim', [(src[i:j], ''), ("pano2(m, 'asa', [[", "pano2(m, 'asa', FINA([["), ("(.392, .632, -.008)]], .012", "(.392, .632, -.008)]]), .012"), ("t.cor(CREM, (t.u < .34) & (t.v > .05) & (t.v < .86), luz=.80 - .22 * (t.u > .2))", "t.cor(CREM, (t.u < .25 * (1 - .30 * t.v)) & (t.v > .05) & (t.v < .74), luz=.8)")], ("m.tubo('corpo', [(0, .652",), tri=9000, cara_=cara, FINA=fina)
# flamula em ponta de seta: frente com a pegada e verso liso, em duas folhas
q = m.pecas.pop(); j = [o[0] for o in m.ossos].index(q['osso']); LIN = [((0, .190), (.026, .186)), ((0, .110), (.062, .104)), ((0, .046), (.090, .034)), ((0, -.036), (.040, .038))]
def pano(t):
    a, y = abs(t.x), t.y; t.cor(GR); t.cor(CR, y < np.interp(a, [0, .040, .090], [-.018, .054, .050])); e = lambda x, h, p, q: ((a - x) / p) ** 2 + ((y - h) / q) ** 2 < 1
    t.cor(CR, e(0, .086, .021, .0135) | e(.010, .092, .012, .011) | e(.010, .113, .0072, .0105) | e(.0275, .104, .0068, .0095)); return t.img
for z, pinta in ((.007, pano), (-.007, lambda t: t.cor(GR).img)):
    A = np.array([[(x, y, z * (x < .001) + .004) for x, y in l] for l in LIN]); r = np.array([k for i in range(3) for k in ([(i, 0), (i, 1), (i + 1, 1)], [(i, 0), (i + 1, 1), (i + 1, 0)])]); r = r[:, ::-1] if z > 0 else r; X = A[r[..., 0], r[..., 1]]
    m.pecas.append(dict(osso=q['osso'], carta=X, q=X[..., :2].copy(), J=np.full(r.shape[:2] + (3,), j), W=np.broadcast_to(V(1, 0, 0), r.shape[:2] + (3,)).copy(), pinta=pinta, par=True, dens=q['dens'], livre=False, pele=Plano()))
rv.margem(m); m.osso('queixo', 'corpo', (0, .629, .112))
rv.casca(m, 'corpo', [[(0, .663, .129)] * 2, [(0, .629, .160), (.034, .629, .121)], [(0, .627, .128), (.033, .627, .117)]], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < 0), t.cor(TINTA, t.u > .92), t.img)[-1], 6.)
rv.casca(m, 'queixo', [[(0, .6275, .159), (.0335, .6275, .1205)], [(0, .591, .124)] * 2], lambda t: (t.cor(CRE), t.cor(TINTA, t.u > .92), t.img)[-1], 6.)
OL, NO = rv.pousa(m, cara, .092, .676, .020); NO = uni(NO * V(.8, .3, 1)); OV[:] = [OL, *eixos(NO, 12)]; pinta, KO, OLHO = amendoa(m, 'corpo', OL, NO, .049, .030, 12, '3fc08c', '595666', '14101c', (-.014, .003, .0045, .006, .0065))
MED = rv.medidas('lunim', OL, NO, KO, iris=[[132, 232, 172], [63, 192, 140], [24, 120, 88]], longe=4.4); MED['olho'] = OLHO
CARAS = rv.caras(dict(abre=1.7, bravo=.3, pupila=.42, boca=0), feliz=dict(boca=.5), animado=dict(abre=2.4, boca=.9, pupila=.62), bravo=dict(abre=1.4, bravo=.8, boca=.5, pupila=.35), assustado=dict(abre=2.8, boca=.8, pupila=.3), ferido=dict(boca=.5), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
