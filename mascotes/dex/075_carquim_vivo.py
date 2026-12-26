"""075 Carquim refeito do zero pela ficha: filhote de gaviao redondo, corpo inteirico sem emenda, asas de bolso na cintura com cano dourado, topete em fita ondulada, remendo de um lado e duas rabiolas de seta; bico fechado (sem boca).
Medidas lidas na ficha com regua (1 ponto = .00305). Do 075_carquim.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from vivo import *
LA, LAE, MA, MAE, CR, CRE, OU, OUE, TINTA = map(c1, ('f47a28', 'cc5614', '7a3e30', '57271f', 'fdebcd', 'efcfa2', 'fcc342', 'd8902a', '1c0e18')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro = duas(OU, OUE)
m = Mascote('Carquim', (1024, 1024), 9000, min_tri=300)
bipede(m, (0, .24, 0), (0, .40, 0), (0, .47, 0), (.325, .545, .030), (.285, .470, .205), (.200, .410, .285), (.130, .150, .01), (.132, .105, .01), (.134, .058, .01))
m.osso('topete1', 'cabeca', (.045, .800, .100)); m.osso('topete2', 'topete1', (-.080, .905, -.060)); m.osso('fita', 'quadril', (.018, .225, -.285), True)
# ---- corpo inteirico
OV = suave([(.845, 0, 0), (.832, .090, 0), (.785, .185, 0), (.700, .270, 0), (.595, .328, 0), (.480, .352, 0), (.370, .343, 0), (.270, .303, 0), (.185, .235, 0), (.120, .140, 0), (.095, .055, 0), (.092, 0, 0)], 2)[:, :2]; raio = lambda y: np.interp(y, OV[::-1, 0], OV[::-1, 1])
def sup(g, y, e=0.): r = raio(y); return V((r + e) * np.sin(np.radians(g)), y, (r * .90 + e) * np.cos(np.radians(g)))
G = np.array([[sup(g, y) if 0 < g < 180 else sup(g, y) * V(0, 1, 1) for g in np.linspace(0, 180, 13)] for y in OV[:, 0]]); cb, qd = degrau(G[..., 1], .36, .52), 1 - degrau(G[..., 1], .16, .32)
def pele(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(LA); t.cor(LAE, y < .235 + .10 * np.clip(-z / .3, 0, 1)); lim = np.interp(y, [.10, .30, .55, .70, .80, .84], [.03, .0, .01, .045, .04, .0]); f = z > lim
    c = f & (a < .055 + 1.02 * (y - .110)); t.cor(CR, c); t.cor(CRE, c & ((y < .175 + .42 * a) | (a > .60 * (y + .02)) & (y < .40))); t.cor(LA, f & ~c); t.cor(LAE, f & ~c & (y < .20))
    b = (z > lim - .03) & (y > np.interp(a, [0, .03, .08, .13, .18, .24, .30], [.648, .682, .728, .750, .748, .722, .69])); t.cor(MA, b); t.cor(MAE, b & (y > .80)); t.cor(CRE, c & (a < .0022) & (y < .46)); t.cor(CRE, c & (a > .03) & (a < .19) & (abs(y - .455 + .20 * (a - .03)) < .0022)); return t.img
couro(m, ['cabeca', 'tronco', 'quadril'], G, np.stack([cb, (1 - cb) * (1 - qd), qd * (1 - cb)], -1), pele, 2.2, (0, .45, 0))
# ---- bico curto e fechado
m.tubo('cabeca', [(0, .600, .268, .010, .010), (0, .588, .292, .034, .026), (0, .568, .308, .045, .036), (0, .548, .306, .030, .030), (0, .518, .290, .004, .004)], lambda t: (t.cor(OU), t.cor(OUE, t.y < .561 - .16 * abs(t.x)), t.cor(TINTA, abs(t.y - .561 + .16 * abs(t.x)) < .0018), t.img)[-1], 10, tampa=False, dens=2.4)
# ---- remendo costurado, so de um lado
def rem(t): x, y = (t.c - .5) * 2, (t.r - .5) * 2; b = np.maximum(abs(x), abs(y)); k = np.where(abs(x) > abs(y), y, x); t.cor(CR); t.cor(TINTA, (b > .60) & (abs((k * 1.0 + .5) % 1 - .5) < .10) & (abs(k) < .8)); return t.img
cs, sn = np.cos(.45), np.sin(.45); chapa(m, 'tronco', [[sup(-118 - 9.5 * (i * cs - j * sn), .320 + .050 * (j * cs + i * sn), .010) for i in (-1, 0, 1)] for j in (1, 0, -1)], .010, rem, (-.9, 0, -.4), False, 2.4)
# ---- cinta e asas de bolso
cinta_ = [sup(g, y, .0145) for g, y in ((g, float(np.interp(g, [80, 100, 120, 140, 160, 180], [.556, .552, .540, .522, .508, .502]))) for g in (80, 90, 105, 120, 135, 150, 165, 180, 188))]; cinto(m, 'cabeca', cinta_, .0145, ouro)
ASA = np.array([[sup(80, .552, .012), sup(62, .528, .026), sup(44, .488, .036), sup(25, .425, .034)], [sup(84, .470, .012), sup(66, .440, .040), sup(47, .408, .052), sup(25, .388, .040)], [sup(82, .385, .012), sup(68, .352, .036), sup(52, .332, .046), sup(33, .335, .036)], [sup(72, .315, .016), sup(64, .282, .032), sup(55, .266, .038), sup(43, .280, .034)]])
A1 = np.array([suave(l, 2) for l in ASA]); A2 = np.stack([suave(A1[:, j], 2) for j in range(A1.shape[1])], 1); P = almofada(A2, .024); K = A2.shape[1]; cc = np.r_[np.linspace(0, 1, K), np.linspace(1, 0, K), 0]; w1, w2 = degrau(cc, .20, .46), degrau(cc, .54, .80)
def asa(t): c, r = np.clip(t.u * (2 * K) / (K - 1) * .97, 0, 1), t.v; fr = t.u < .47; t.cor(CR); t.cor(LA, (r < .30 + .16 * c) & (c > .12)); t.cor(CRE, (c < .10) & fr); z = abs(((c * 2.4) % 1) - .5); t.cor(MA, r > .44 + .40 * z - .10 * c); t.cor(MAE, r > .86); t.cor(LAE, ~fr); return t.img
couro(m, ['braco_E', 'antebraco_E', 'mao_E'], P, np.broadcast_to(np.stack([1 - w1, w1 * (1 - w2), w1 * w2], -1), P.shape[:2] + (3,)), asa, 2., tuple(A2.mean((0, 1)) * .96), (1, 1, 1))
can = [V(*p) + V(.006, .008, .008) for p in A2[0]]
for o, a, b in (('braco', 0, 2), ('antebraco', 2, 4), ('mao', 4, 6)): friso(m, o, can[a:b + 1], .0165, ouro, True, 7)
for o, i, r in (('braco', 0, .029), ('antebraco', 2, .0195), ('mao', 4, .0195), ('mao', 6, .022)): bola(m, o, can[i], r, ouro, True, 9)
# ---- topete: fita ondulada da testa para tras
T_ = suave([(.082, .790, .102, .012), (.060, .850, .080, .046), (-.010, .902, .014, .058), (-.100, .912, -.073, .052), (-.190, .905, -.160, .050), (-.270, .918, -.237, .046), (-.335, .955, -.300, .030), (-.388, 1.004, -.351, 0)], 2); T_[:, 3] = np.maximum(T_[:, 3], 0); F = (.69, .10, -.72)
def top(t): t.cor(LA); t.cor(LAE, t.y < np.interp(-t.x, [-.08, -.03, .03, .10, .19, .27, .33, .39], [.80, .845, .872, .885, .880, .892, .935, .99])); return t.img
for o, i, j in (('topete1', 0, 7), ('topete2', 6, len(T_))): m.tubo(o, [(*q[:3], q[3] * (.94 if o[-1] == '2' and k == 0 else 1), q[3] * .42) for k, q in enumerate(T_[i:j])], top, 9, F, livre=True, tampa=False, dens=1.3, tang=uni(np.gradient(T_[:, :3], axis=0))[i:j])
# ---- no e rabiolas de seta
for x, y in ((.020, .020), (-.020, .020), (.018, -.018), (-.018, -.018), (0, 0)): bola(m, 'quadril', (x, .212 + y, -.262 - .014 * (x == 0)), .024, duas(LA, LAE), n=8) if False else m.tubo('quadril', [(x, .212 + y + .024 * k, -.262 - .014 * (x == 0), .024 * w, .024 * w) for k, w in ((-1, 0), (-.8, .6), (-.3, .95), (.3, .95), (.8, .6), (1, 0))], duas(LA, LAE), 8, livre=True)
for o, C, e in (('fita_E', [(.010, .205, -.275), (.022, .176, -.320), (.036, .172, -.370), (.050, .196, -.415)], V(.072, .222, -.520)), ('fita_D', [(-.010, .198, -.275), (-.020, .152, -.312), (-.034, .124, -.356), (-.048, .112, -.396)], V(-.072, .052, -.470))):
    friso(m, o, suave(C, 2), .0145, duas(LA, LAE), False, 7); a = V(*C[-1]); d = e - a; m.tubo(o, [(*(a - d * .04), .016, .016), (*(a + d * .86), .060, .052), (*(a + d), .001, .001)], lambda t: (t.cor(LA), t.cor(MA, t.v > .60), t.cor(LAE, (t.v < .60) & (t.n[..., 1] < -.3)), t.img)[-1], 4, (0, 1, 0), livre=True, tampa=False)
# ---- perninhas
m.tubo('coxa', [(.146, .180, .01, .040, .042), (.148, .095, .01, .031, .033)], ouro, 9, par=True); m.tubo('canela', [(.148, .120, .01, .028, .030), (.150, .045, .01, .028, .032)], ouro, 9, par=True, tampa=False); m.tubo('pe', [(.150, .026, -.052, 0, 0), (.150, .030, -.040, .026, .022), (.152, .038, .005, .044, .036), (.153, .030, .050, .046, .028)], ouro, 9, H, True)
for d in (-1, 0, 1): m.tubo('pe', [(.153 + d * .024, .028, .020, .022, .026), (.155 + d * .040, .027, .070 - abs(d) * .010, .024, .026), (.156 + d * .046, .024, .096 - abs(d) * .012, .017, .019), (.156 + d * .048, .022, .108 - abs(d) * .012, 0, 0)], ouro, 8, H, True, tampa=False)
from corpos import dois      # o das asas, usado pelas animacoes
src = open(AQUI + '/075_carquim.py', encoding='utf8').read(); exec(compile(src[src.index('QUIETA = '):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); KO, LAR, GIRO = .600, .98, 2; OC = sup(20, .618); NO = uni(V(.33, .20, .92))
MED = olho(rv.medidas('carquim', OC, NO, KO, iris=[[250, 164, 48], [214, 108, 20], [112, 44, 10]], longe=4.4), *(lambda e: (e[0] / LAR, e[1]))(eixos(NO, GIRO)))
CARAS = rv.caras(dict(abre=1.75, bravo=.10, pupila=1.0, boca=0, sorriso=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico fechado, como na ficha
if __name__ == '__main__': sys.exit(grava(m, __file__, pele, MED, CARAS, tudo=True))
