"""096 Folhante refeito do zero pela ficha: louva-a-deus de folhas e varetas, cabeca triangular de mascara creme, broto grosso, quatro asas de pipa, bracos de folha dupla, coxas dobradas de pe em gancho, abdomen em gomos e cauda de folha; olho verde sem branco, sem boca.
Medidas lidas na ficha com regua (1 ponto = .00236). Do 096_folhante.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from medidas import *
from vivo import *
MA, MAE, LI, LIE, CR, CRE, OU, OUE, VM, TINTA = map(c1, ('1e8c2e', '0c5a30', 'b2dc22', '86bb18', 'fdf0cc', 'e6c596', 'f7b43a', 'd08a1c', 'e8443a', '06180e')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro, lima, creme_, mato = duas(OU, OUE), duas(LI, LIE), duas(CR, CRE), duas(MA, MAE)
m = Mascote('Folhante', (1024, 1024), 9000, min_tri=300)
m.osso('tronco', None, (0, .56, .0)); m.osso('cabeca', 'tronco', (0, .660, .045)); m.osso('broto', 'cabeca', (0, .830, .03)); m.osso('antena', 'cabeca', (.045, .815, .06), True); m.osso('asa', 'tronco', (.035, .630, -.030), True); m.osso('ponta', 'asa', (.160, .735, -.110), True); m.osso('asb', 'tronco', (.050, .595, -.030), True)
m.osso('braco', 'tronco', (.070, .595, .030), True); m.osso('folha', 'braco', (.120, .486, .106), True); m.osso('perna', 'tronco', (.050, .455, -.010), True); m.osso('cauda1', 'tronco', (0, .500, -.085)); m.osso('cauda2', 'cauda1', (0, .365, -.135)); m.osso('cauda3', 'cauda2', (0, .185, .020))
# ---- cabeca triangular de quina viva
YY = [.846, .832, .816, .800, .786, .770, .750, .728, .706, .688, .674, .664]
TB = np.array([(.848, .004, -.010, -.030), (.832, .044, .030, -.052), (.816, .084, .066, -.064), (.800, .116, .092, -.070), (.786, .126, .106, -.068), (.770, .118, .114, -.060), (.750, .106, .122, -.044), (.728, .090, .130, -.022), (.706, .068, .137, .000), (.688, .046, .138, .014), (.674, .028, .128, .030), (.662, .008, .100, .050)])
def anel(y):
    w, f, b = (float(np.interp(-y, -TB[:, 0], TB[:, i])) for i in (1, 2, 3)); c = b + (f - b) * .30; return [(w * np.sin(g) ** 1.0 if 0 < g < 3.14 else 0, y, c + (f - c if g <= np.pi / 2 else c - b) * np.cos(g)) for g in np.linspace(0, np.pi, 17)]
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .0; t.cor(MA); t.cor(MAE, (z < -.005) & (y < .775)); t.cor(LI, (y > .812) & (z < .055)); k = f & poli(a, y, [(-.01, .720), (0, .720), (.012, .742), (.050, .776), (.104, .796), (.135, .800), (.135, .640), (-.01, .640)]); t.cor(CR, k); t.cor(CRE, k & (y < .682)); t.cor(MA, k & (z < .032)); return t.img
molde(m, 'cabeca', [anel(y) for y in YY], cara, 2.8); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(.012, .684, .132, .0075, .0075), (.0205, .673, .140, .0088, .0088), (.0195, .659, .145, .0075, .0075), (.010, .650, .145, 0, 0)], creme_, 7, par=True)
meia = lambda a, b, k=.5: (lambda t: (t.cor(a), t.cor(b, t.c > k), t.img)[-1])
lamina(m, 'broto', [(0, .772, .118, .004), (-.004, .840, .094, .040), (-.004, .890, .068, .056), (.010, .950, .024, .036), (.034, 1.018, -.035, .002)], .036, meia(LI, LIE), (0, .35, 1), .030, False, 1.4)
friso(m, 'antena', [(.040, .800, .070), (.056, .835, .072), (.080, .866, .072)], .0085, ouro, True, 6); lamina(m, 'antena', [(.076, .862, .072, .004), (.104, .884, .076, .028), (.138, .900, .078, .027), (.180, .908, .074, .002)], .010, meia(LI, MA), (-.1, .5, .9), .008, True, 1.6)
# ---- torso em V com peito creme
TO = np.array([(.668, .026, .060, .010), (.645, .056, .064, -.034), (.612, .082, .072, -.050), (.580, .080, .074, -.052), (.545, .064, .070, -.050), (.505, .046, .066, -.044), (.470, .028, .062, -.030), (.445, .004, .056, .030)])
def torso(t):
    a, y, f = abs(t.x), t.y, t.z > .012; t.cor(LI); t.cor(MA, (t.z < .012) | (y < .555) & (a > .03)); k = f & poli(a, y, [(-.01, .67), (.026, .67), (.052, .600), (.036, .53), (0, .452), (-.01, .452)]); t.cor(CR, k); t.cor(CRE, k & (y > .640)); t.cor(OU, k & poli(a, y, [(-.01, .575), (.011, .575), (0, .468), (-.01, .468)])); return t.img
molde(m, 'tronco', [[(w * np.sin(g) if 0 < g < 3.14 else 0, y, (f + b) / 2 + (f - b) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, 11)] for y, w, f, b in TO], torso, 2.); m.pecas[-1]['espelho'] = True
S1, S2, PG = V(.052, .640, .062), V(.086, .600, .044), V(0, .590, .090)
friso(m, 'tronco', [S1, (S1 + PG) / 2 + V(.004, -.002, .008), PG], .0095, ouro, True, 6); friso(m, 'tronco', [S1, S2], .0095, ouro, True, 6)
for p in (S1, S2): elip(m, 'tronco', p, (.019, .019, .019), lima)
chapa(m, 'tronco', [[PG + V(.7071 * (i + j) * .017, .7071 * (j - i) * .017, .012) for i in (-1, 0, 1)] for j in (1, 0, -1)], .016, lambda t: (t.cor(VM), t.cor(c1('b8282c'), (abs(t.c - .5) < .05) | (abs(t.r - .5) < .05)), t.img)[-1], (0, 0, 1), False, 2.)
friso(m, 'tronco', [S2 + V(-.004, -.012, .006), (.092, .555, .066), (.078, .528, .082)], .0085, ouro, True, 6); elip(m, 'tronco', (.074, .508, .086), (.021, .024, .021), creme_)
for x in (-.010, .010): elip(m, 'tronco', (.072 + x, .490, .098), (.0095, .016, .011), creme_, n=6)
elip(m, 'tronco', (0, .632, -.050), (.028, .026, .022), lima, False)
# ---- asas de pipa
mix = lambda a, b, f: a + (b - a) * f
grade = lambda a, b, c, d, n=3, k=3: [[mix(mix(a, b, j / k), mix(d, c, j / k), i / n) for j in range(k + 1)] for i in range(n + 1)]
def pano_(c, s, rem=None):
    def f(t):
        a, y = abs(t.x), t.y; t.cor(c); t.cor(s, poli(a, y, LADO[c is MA]))
        if rem:
            x, w = (a - rem[0]) / .027, (y - rem[1]) / .027; b = np.maximum(abs(x), abs(w)); q = np.where(abs(x) > abs(w), w, x); t.cor(CR, b < .82); t.cor(TINTA, (b > .74) & (b < .84)); t.cor(TINTA, (b > .58) & (b < 1.02) & (abs((q * 1.6 + .5) % 1 - .5) < .09) & (abs(q) < .75))
        return t.img
    return f
LADO = {False: [(.05, .632), (.250, .655), (.36, .60), (.05, .60)], True: [(.05, .60), (.20, .545), (.262, .575), (.27, .47), (.05, .47)]}
A0, A1, A2, A3 = V(.034, .634, -.042), V(.156, .742, -.120), V(.300, .815, -.235), V(.256, .660, -.200); B0, B1, B2, B3 = V(.070, .600, -.036), V(.194, .622, -.125), V(.338, .616, -.230), V(.268, .490, -.180); AM = V(.150, .648, -.115); BM = V(.170, .545, -.110)
chapa(m, 'asa', grade(A0, A1, AM, A0 + V(.03, 0, -.02)), .008, pano_(LI, LIE), (0, 0, 1), True, 1.4); chapa(m, 'ponta', grade(A1, A2, A3, AM), .008, pano_(LI, LIE), (0, 0, 1), True, 1.4)
chapa(m, 'asb', grade(B0, B1, BM, B0 + V(.02, -.008, -.01)), .008, pano_(MA, MAE), (0, 0, 1), True, 1.6); chapa(m, 'asb', grade(B1, B2, B3, BM, 4, 4), .008, pano_(MA, MAE, (.266, .578)), (0, 0, 1), True, 2.6)
for o, a, b in (('asa', A0, A1), ('ponta', A1, A2), ('asb', B0, B1), ('asb', B1, B2)): friso(m, o, [a, mix(a, b, .5), b], .0105, ouro, True, 6); elip(m, o, b, (.019, .019, .019), lima)
elip(m, 'asb', B0, (.019, .019, .019), lima)
# ---- bracos de vareta com folha dupla
E1 = V(.120, .486, .106); friso(m, 'braco', [S2 + V(0, -.004, 0), (.112, .545, .070), E1], .0100, ouro, True, 6); elip(m, 'braco', (.112, .545, .070), (.0145, .0145, .0145), lima); elip(m, 'folha', E1, (.020, .020, .020), lima)
lamina(m, 'folha', [(.122, .482, .108, .006), (.166, .452, .132, .044), (.206, .392, .164, .046), (.238, .306, .205, .002)], .024, meia(MA, LI), (.35, .25, .9), .022, True, 1.6); lamina(m, 'folha', [(.120, .478, .112, .006), (.140, .430, .140, .034), (.158, .385, .168, .030), (.180, .328, .200, .002)], .018, meia(MA, MAE), (.1, .2, 1), .014, True, 1.4)
# ---- coxas dobradas e pe em gancho
def perna(t): t.cor(CR); b = (t.n[..., 1] < .10) & (t.n[..., 2] < .55) & (t.y > .30) | (t.y > .40) & (t.n[..., 1] < .05); t.cor(MA, b); t.cor(MAE, b & (t.n[..., 1] < -.55)); return t.img
m.tubo('perna', suave([(.040, .440, -.085, .034, .046), (.052, .458, -.030, .052, .056), (.060, .450, .035, .054, .056), (.062, .405, .086, .044, .044), (.058, .335, .108, .031, .032), (.052, .275, .122, .022, .024), (.048, .232, .134, .006, .006)], 2), perna, 10, (0, 1, .4), True, 1.6)
m.tubo('perna', [(.048, .238, .130, .010, .012), (.047, .268, .104, .021, .021), (.046, .300, .076, .024, .023), (.045, .324, .056, .015, .015), (.045, .332, .048, 0, 0)], creme_, 8, (1, 0, 0), True)
# ---- abdomen em gomos e cauda em folha
def gom(t): t.cor(LI); t.cor(LIE, t.n[..., 1] < -.25); w = (t.v * 4.2 + .10 * np.cos(np.pi * t.u)) % 1; t.cor(MA, w < .10); t.cor(MA, t.v < .16); return t.img
m.tubo('cauda1', suave([(0, .560, -.026, .050, .046), (0, .530, -.082, .074, .064), (0, .472, -.128, .084, .074), (0, .412, -.142, .066, .058), (0, .364, -.136, .036, .034)], 2), gom, 12, (0, .3, 1), dens=1.6); elip(m, 'cauda2', (0, .358, -.136), (.034, .028, .034), lima, False)
m.tubo('cauda2', suave([(0, .360, -.136, .022, .022), (0, .300, -.128, .019, .019), (0, .240, -.088, .016, .016), (0, .200, -.030, .014, .014), (0, .186, .016, .014, .014)], 2), lambda t: (t.cor(LI), t.cor(LIE, t.u > .55), t.img)[-1], 7, tampa=False); elip(m, 'cauda3', (0, .184, .022), (.024, .024, .024), lima, False)
lamina(m, 'cauda3', [(0, .180, .026, .010), (-.004, .138, .040, .048), (0, .084, .058, .056), (.012, .036, .078, .036), (.024, -.004, .100, .002)], .026, meia(LI, MA), (.45, .3, 1), .026, False, 1.6)
import corpos
src = open(AQUI + '/096_folhante.py', encoding='utf8').read(); exec(compile(src[src.index('def tesoura'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO = 34; OC, NO = rv.pousa(m, cara, .056, .737, .024); NO = uni(NO * V(.9, .4, 1)); pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, .041, .025, GIRO, '14692f', 'fdf0cc', '06180e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('folhante', OC, NO, KO, iris=[[34, 140, 62], [18, 98, 44], [8, 56, 30]], longe=4.4); MED['olho'] = rente(m, OC, NO, .041, .025, GIRO, KO, 10, .0032)
CARAS = rv.caras(dict(abre=1.8, bravo=.35, pupila=.8, boca=0, sorriso=0), bravo=dict(bravo=.9), assustado=dict(pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
