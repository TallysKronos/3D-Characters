"""177 Galhombra com rosto vivo: mascara creme com bico em ponta e bochecha, como na arte; olho em bolha verde sem branco, mandibula e 10 caras. O corpo vem de 177_galhombra.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
# a cabeca sai antes de a pele do corpo ser costurada
FORA = ("p.gomo('cabeca'", "for s, a in ((1, .0),)"); src = open(AQUI + '/177_galhombra.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 2
base = types.ModuleType('galhombra_corpo'); base.__file__ = AQUI + '/177_galhombra.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
c1 = lambda h: rampa(h); CR, CRE, CRC, BICO, TINTA = map(c1, ('f8e4d0', 'd8b094', 'fff6ea', 'c08058', '140e14')); BOCA, GOELA, LING, V1, V2, V3 = map(c1, ('8a3038', '4a1420', 'f08890', 'a0d63c', '549c1c', '1e500e'))
# contorno da arte, de tras para a frente: (z, y) de cima, (z, y) de baixo, meia largura. O bico desce em ponta, a bochecha desce atras, e entre os dois ha um arco
PERFIL = [((.139, .622), (.133, .528), .040), ((.165, .650), (.158, .499), .061), ((.200, .665), (.195, .496), .074), ((.235, .667), (.228, .513), .077), ((.270, .662), (.256, .532), .073), ((.305, .650), (.283, .540), .064), ((.336, .628), (.304, .537), .053), ((.356, .598), (.321, .527), .042), ((.366, .560), (.332, .514), .031), ((.367, .524), (.341, .501), .018)]
arco = lambda z: np.interp(z, [b[0] for _, b, _ in PERFIL], [b[1] for _, b, _ in PERFIL])
def anel(c, b, w, n=13):
    c, b = V(0, c[1], c[0]), V(0, b[1], b[0]); q = np.linspace(0, np.pi, n); s = np.sin(q) ** .86; k = np.sign(np.cos(q)) * abs(np.cos(q)) ** .92; return [tuple((c + b) / 2 + (c - b) / 2 * v + V(w * u, 0, 0)) for u, v in zip(s, k)]
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = y - arco(z); t.cor(CR); t.cor(CRE, (f < .020 + .10 * np.clip(.21 - z, 0, .08)) | ((z > .335) & (y < .512))); t.cor(BICO, (f < .007) & (z > .235)); t.cor(CRC, (y > .650) & (a < .034)); t.cor(BOCA, (f < .006) & (a < .030) & (z > .245) & (z < .326)); return t.img
molde(m, 'cabeca', [[(0, .575, .126)] * 13] + [anel(*q) for q in PERFIL] + [[(0, .483, .354)] * 13], cabeca, 2.2); m.pecas[-1]['solido'] = True
# mandibula fina, escondida no arco
m.osso('queixo', 'cabeca', (0, .528, .238))
def queixo(t): t.cor(CRE); t.cor(BOCA, t.y > arco(t.z) - .0015); return t.img
JZ = [(.240, .010), (.256, .030), (.274, .034), (.292, .029), (.308, .020), (.320, .009)]
molde(m, 'queixo', [[(0, arco(.236), .236)] * 9] + [anel((z, arco(z) + .003), (z, arco(z) - .013 * (w / .034) ** .5), w, 9) for z, w in JZ] + [[(0, arco(.326) - .002, .326)] * 9], queixo, 1.8); m.pecas[-1]['solido'] = True
m.tubo('queixo', [(0, .5385, .262, .012, .002), (0, .5430, .284, .013, .0025), (0, .5410, .302, .008, .002), (0, .5370, .311, 0, 0)], lambda t: t.cor(LING).img, 8, (0, 1, 0))
print('forros separados:', rv.separa_forro(m))
# olho da arte: bolha verde de ponta a ponta. A peca tem o tamanho exato da iris que o jogo desenha, entao o branco do olho nunca aparece; a palpebra desce por cima dela
OC, ON, OA, OB, OK_ = V(.0690, .588, .258), uni(V(.865, .07, .50)), .0405, .0385, .430
LA = uni(V(ON[2], 0, -ON[0])); AL = np.cross(ON, LA); AL = AL if AL[1] > 0 else -AL
# encaixe: a pele em volta do olho achata num plano, senao a borda da frente afunda e fica serrilhada
Q = m.pecas[rv.peca(m, cabeca)]['P']
for e in (1, -1):
    d = Q * V(e, 1, 1) - OC; h = d @ ON; dentro = (np.hypot(d @ LA / OA, d @ AL / OB) < 1.6) & (h > -.003) & (Q[..., 0] * e > 0); Q[dentro] -= (ON * V(e, 1, 1)) * (h[dentro] + .003)[:, None]
def olho(t):
    d = np.stack([abs(t.x) - OC[0], t.y - OC[1], t.z - OC[2]], -1); u, v = d @ LA / OA, d @ AL / OB; r = np.hypot(u, v); t.cor(CR)
    if not rv.LIMPA:                                                           # fora do jogo, a textura ja traz o olho pintado
        t.cor(TINTA); t.cor(V3, r < .89); t.cor(V2, (r < .89) & (v < .15)); t.cor(V1, (r < .89) & (v < -.52)); t.cor(TINTA, np.hypot(u / .43, v / .54) < 1); t.cor(CRC, np.hypot((u - .32) / .26, (v - .39) / .24) < 1)
    return t.img
q = np.linspace(0, 2 * np.pi, 21); q[-1] = 0; P = [[OC + (LA * np.cos(x) * OA + AL * np.sin(x) * OB) * r + ON * h for x in q] for r, h in ((1., -.016), (1., .003), (.88, .0085), (.62, .0135), (.32, .016), (0, .017))]
m.pecas.append(dict(osso='cabeca', P=np.array(P), n=20, pinta=olho, par=True, dens=3.2, tampa=False, livre=False, solido=True))
MED = rv.medidas('galhombra', OC, ON, OK_, iris=[[160, 214, 60], [84, 156, 28], [30, 80, 14]], longe=4.4); s_ = .0685 * OK_ / OA          # a iris padrao e em pe; encolher o eixo do lado a deixa redonda
MED['olho'][0] = [round(float(x), 5) for x in OC + LA * .026 * OK_ / s_ + AL * .002 * OK_]; MED['olho'][2] = [round(float(x), 5) for x in LA * s_]
CARAS = rv.caras(dict(abre=3.2, bravo=.2, sorriso=.3, pupila=.9), bravo=dict(abre=2.7, bravo=.6, baixo=.2, boca=.35), dormindo=dict(arco=.35), triste=dict(olharY=0), desconfiado=dict(olharX=0, abre=.62))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', olho, MED, CARAS, folga=2) else 1)
