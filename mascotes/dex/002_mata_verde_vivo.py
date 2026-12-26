"""002 Mata Verde refeito do zero pela ficha: morcego-pipa de folha facetada, cara creme de olho em bloco preto com sobrancelha, varetas de bambu com nos verdes, remendos costurados e rabo torcido de folha; boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00248). Do 002_mata_verde.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from medidas import *
from vivo import *
VC, VM, VE, CR, CRE, BA, BAE, TINTA = map(c1, ('a9d93a', '4f9e30', '1f6a2c', 'fdebc4', 'f4c888', 'f6b656', 'cc8230', '22120e'))
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); bam = lambda t: (t.cor(BA), t.cor(BAE, t.n[..., 2] < -.1), t.img)[-1]; no = duas(VC, VM, -.1)
m = Mascote('Mata Verde', (1024, 1024), 7000, min_tri=300); m.osso('cabeca', None, (0, .60, 0)); m.osso('asa', 'cabeca', (.190, .660, 0), True); m.osso('broto', 'cabeca', (0, .79, 0))
# ---- pipa
LADO, FRENTE, COSTA = ([.811, .652, .345], [0, .196, 0]), ([.811, .74, .67, .61, .56, .50, .43, .345], [.012, .062, .098, .110, .102, .078, .044, .012]), ([.811, .652, .345], [-.012, -.030, -.012])
def corte(y):
    w, f, b = (float(np.interp(-y, [-v for v in q[0]], q[1])) for q in (LADO, FRENTE, COSTA)); k = min(1, w / .06); q = f * (1 - k); u = np.linspace(0, 1, 9); a = u * np.pi / 2
    return [(w * (.5 * s + .5 * v), y, q + (f - q) * (.60 * c + .40 * (1 - v))) for s, c, v in zip(np.sin(a), np.cos(a), u)] + [(w * (1 - v), y, q + (b - q) * v ** .6) for v in (.34, .67, 1.)]
def cara(t):
    a, x, y = abs(t.x), t.x, t.y; f = t.n[..., 2] > .02; t.cor(VM); t.cor(VC, f & poli(a, y, [(-.01, .79), (0, .79), (.046, .700), (-.01, .668)])); t.cor(VC, f & poli(a, y, [(.140, .690), (.192, .652), (.128, .640)])); t.cor(VE, f & poli(a, y, [(.06, .762), (.05, .700), (.140, .690)])); t.cor(VE, f & (y < .652) & (a > .105))
    t.cor(CR, f & poli(a, y, [(-.01, .628), (0, .628), (.118, .688), (.128, .620), (.112, .530), (.050, .420), (0, .345), (-.01, .345)])); t.cor(CRE, f & poli(a, y, [(-.01, .508), (.0, .508), (.116, .540), (.050, .420), (0, .345), (-.01, .345)])); t.cor(VE, ~f & ((a * 1.0 + (y - .6) * .8) * 9 % 2 < 1))
    t.cor(TINTA, f & poli(a, y, [(.026, .626), (.030, .611), (.092, .632), (.092, .650)])); k = a / .021; t.cor(TINTA, f & (k < 1) & (abs(y - .5545 - .0085 * k * k) < .0034 - .0014 * k)); return t.img
molde(m, 'cabeca', [corte(y) for y in (.811, .785, .755, .72, .685, .652, .62, .59, .56, .525, .49, .45, .41, .37, .345)], cara, 3.4); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
# ---- asas de folha: grade com barra de pontas
Zb = lambda x: -.004 - max(0, x - .19) * .42
W = lambda *P: [V(x, y, Zb(x)) for x, y in P]
SOB = [(.120, .600), (.195, .652), (.270, .629), (.347, .605), (.400, .562), (.440, .513)]; SUB = [(.086, .446), (.158, .404), (.236, .420), (.292, .462), (.376, .474), (.446, .505)]; DENTE = [.0, .0, -.004, .012, .004, 0]
def folha_asa(t):
    a, y = abs(t.x), t.y; t.cor(VM); t.cor(VE, poli(a, y, [(.195, .652), (.150, .40), (.05, .42), (.05, .62)])); t.cor(VC, poli(a, y, [(.215, .640), (.262, .555), (.300, .505), (.226, .545)])); t.cor(VE, poli(a, y, [(.262, .555), (.300, .505), (.372, .480), (.300, .40), (.215, .40)])); t.cor(VC, poli(a, y, [(.347, .610), (.450, .505), (.372, .545), (.330, .555)])); t.cor(VE, poli(a, y, [(.450, .505), (.372, .545), (.372, .470)]))
    return t.img
G = [W(*[(s[0] + (b[0] - s[0]) * k, s[1] + (b[1] - s[1]) * k) for s, b in zip(SOB, SUB)]) for k in (0, .33, .67, 1)]; chapa(m, 'asa', [[V(*l[j]) for j in range(6)] for l in G], .010, folha_asa, (0, 0, 1), True, 2.4)
# ---- varetas e nos
L, P_, T, B = V(.196, .652, .004), V(.352, .604, -.066), V(0, .813, .006), V(0, .343, .006)
for a, b in ((T, L), (L, B)): friso(m, 'cabeca', [a, (a + b) / 2, b], .0110, bam, True, 5)
friso(m, 'asa', [L, (L + P_) / 2 + V(0, 0, .006), P_], .0110, bam, True, 5); friso(m, 'cabeca', [(0, .805, -.018), (0, .60, -.038), (0, .350, -.018)], .0115, bam, False, 5)
def cubo(o, c, r, par=False): c = V(*c); m.tubo(o, [(*(c + V(0, r * k, 0)), r * w, r * w) for k, w in ((-1., 0), (-.98, .55), (-.45, 1.), (.45, 1.), (.98, .55), (1., 0))], no, 6, (0, 0, 1), par, livre=not par)
cubo('cabeca', L, .025, True); cubo('cabeca', T, .028); cubo('cabeca', B, .030)
# ---- broto de tres folhas facetadas
def broto(a, b, w, fr, livre):
    a, b = V(*a), V(*b); d = b - a
    def f(t): s = t.p @ uni(np.cross(d, V(*fr))) - a @ uni(np.cross(d, V(*fr))); u = (t.p - a) @ d / (d @ d); t.cor(VM); t.cor(VC, (u > .40) & (abs(s) < w * .62 * (1.02 - u) * 1.6) & (abs(s) > .003)); t.cor(VE, (u < .52) & (abs(s) > w * (.95 - 1.1 * u))); t.cor(VE, (abs(s) < .0035) & (u < .92)); return t.img
    m.tubo('broto', [(*(a + d * k), w * r, max(w * r * .32, 0)) for k, r in ((0, .22), (.22, .66), (.52, 1.), (.76, .62), (1, 0))], f, 6, fr, not livre, livre=livre, tampa=False, dens=1.6)
broto((0, .775, -.012), (0, .998, -.024), .080, (0, 0, 1), True); broto((.040, .762, -.026), (.210, .880, -.090), .050, (.25, 0, 1), False)
# ---- remendos costurados: so de um lado, como na ficha
def remendo_(osso, c, n, w, g, cor=CR, alto=.008):
    n = uni(V(*n)); la = uni(np.cross(V(0, 1, 0), n)); al = np.cross(n, la); e, h = la * np.cos(g) + al * np.sin(g), al * np.cos(g) - la * np.sin(g); c = V(*c) + n * alto
    def f(t): d = t.p - c; x, y = d @ e / w, d @ h / w; t.cor(cor); b = np.maximum(abs(x), abs(y)); k = np.where(abs(x) > abs(y), y, x); t.cor(TINTA, (b > .62) & (abs((k * 2.0 + .5) % 1 - .5) < .13)); return t.img
    chapa(m, osso, [[c + e * w * i + h * w * j for i in (-1, 0, 1)] for j in (1, 0, -1)], .006, f, tuple(n), False, 3.)
for x, y, g in ((.088, .700, .72), (.058, .468, -.45)): p, n = rv.pousa(m, cara, x, y, .02); remendo_('cabeca', p, n, .027, g, alto=.011)
remendo_('asa_E', (.352, .566, Zb(.352) + .008), (.42, 0, 1), .027, -.6); remendo_('asa_D', (-.262, .500, Zb(.262) - .004), (.42, 0, -1), .025, .4)
# ---- rabo torcido e folha da ponta
torce = lambda t: (t.cor(VM), t.cor(VE, (t.u + t.v * 2.2) % 1 < .42), t.cor(VC, abs((t.u + t.v * 2.2) % 1 - .70) < .10), t.img)[-1]
u = rabiola(m, 'cauda', 'cabeca', [(0, .335, .0, .020), (.016, .300, .0, .023), (-.012, .262, .014, .025), (-.060, .236, .032, .024), (-.088, .205, .044, .020), (-.092, .176, .048, .016)], torce, (0, 2), 7, .8); cubo(u, (-.093, .168, .049), .026)
a, b = V(-.093, .160, .050), V(-.050, .003, .030)
m.tubo(u, [(*(a + (b - a) * k + V(-.010 * np.sin(k * np.pi), 0, 0)), .062 * r, .034 * r) for k, r in ((0, .26), (.20, .72), (.46, 1.), (.72, .62), (1, 0))], lambda t: (t.cor(VM), t.cor(VC, (t.y > .085) & (abs(t.x + .088) < .022)), t.cor(VE, (t.y < .100) & (t.x > -.074) | (t.x < -.120)), t.img)[-1], 6, livre=True, tampa=False, dens=1.6)
anima_voa(m, .08, 18, golpe='giro', mexe={'broto': (4, 0, 3)})
# ---- olho em bloco: folha rente a pele, toda preta; some para um arquinho quando fecha (mesmo jeito do Brotim)
rv.separa_forro(m); rv.margem(m); OL, NO = rv.pousa(m, cara, .056, .604, .022); NO = uni(NO * V(.8, .5, 1)); KO = .62; MED = rv.medidas('mataVerde', OL, NO, KO, iris=[[46, 26, 22], [34, 18, 14], [22, 12, 10]], longe=4.4); _, _, LA, AL = map(np.array, MED['olho']); CE = V(*OL) + V(*NO) * .0026; MED['olho'][0] = [round(float(x), 5) for x in CE - KO * AL * .010]
def olho_(t): d = t.p - CE; x, y = d @ LA, d @ AL; t.cor(rampa('ffffe2')); t.cor(TINTA, (abs(x) < .0155) & (abs(y - .002 + 34 * x * x) < .0034)); return t.img
m.placa('cabeca', [CE + LA * x + AL * y for x, y in ((-.0170, .018), (.0175, .028), (.0175, -.016), (.0095, -.029), (-.0090, -.029), (-.0170, -.016))], olho_, olha=tuple(NO), par=True, dens=5.)
CARAS = rv.caras(dict(abre=2.0, bravo=0, boca=0), feliz=dict(arco=0), triste=dict(bravo=-.5), desconfiado=dict(abre=.8, olharX=0, baixo=0), dormindo=dict(arco=0), piscadinha=dict(arco=0), ferido=dict(abre=.8, baixo=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, olho_, MED, CARAS))
