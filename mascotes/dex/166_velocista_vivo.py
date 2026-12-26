"""166 Velocista Relampago refeito do zero pela ficha: corredor de juntas finas e coxa forte, maos e pes grandes, mascara em laminas sobre uma cara curta quase humana, orelhas de pipa em xadrez.
Medidas lidas na ficha com regua (1 ponto = .0024). Do 166_velocista.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from lynx import saia_segue
from vivo import *
CR, CRE, NO, NOE, AG, AGE, OU, OUE, TINTA, NARIZ = map(c1, ('fbebcd', 'dfc49e', '2c3a62', '1b2442', '17aca4', '0c7e82', 'fbbb2e', 'c8861a', '0e1226', 'b88a62')); H = (0, 1, 0)
def duas(cor, som, k=.55): return lambda t: (t.cor(cor), t.cor(som, (t.u > k) | (t.n[..., 1] < -.45)), t.img)[-1]
ouro, creme, noite = duas(OU, OUE), duas(CR, CRE), duas(NO, NOE)
m = Mascote('Velocista Relampago', (1024, 1024), 15000)
bipede(m, (0, .400, 0), (0, .450, 0), (0, .590, -.002), (.074, .548, -.004), (.103, .465, -.002), (.152, .385, .008), (.044, .392, 0), (.051, .240, .004), (.067, .078, -.022))
m.osso('orelha', 'cabeca', (.035, .742, -.012), True); m.osso('fralda', 'quadril', (.032, .424, .046), True); m.osso('rabada', 'quadril', (.032, .424, -.042), True)
# ---- corpo
p = Pele(m, 2500, .0085, .016)
p.gomo('tronco', [(0, .372, 0, .046, .042), (0, .410, 0, .054, .046), (0, .455, .002, .036, .036), (0, .500, .008, .051, .046), (0, .540, .004, .060, .044), (0, .566, -.002, .040, .032), (0, .606, -.002, .021, .023)], [('quadril', 0), ('tronco', 2), ('cabeca', 5)])
p.gomo('braco', [(.066, .550, -.004, .025, .029), (.090, .508, -.004, .0195, .022), (.103, .465, -.002, .0150, .017)], 'braco', .016); p.gomo('antebraco', [(.103, .465, -.002, .0150, .017), (.122, .434, .002, .0205, .023), (.152, .385, .008, .0135, .016)], 'antebraco', .008)
p.gomo('mao', [(.153, .380, .008, .014, .018), (.164, .348, .012, .0195, .030), (.173, .324, .014, .016, .031)], 'mao', .008)
for k in range(3): p.gomo('dedo', [(.176, .324, .038 - .023 * k, .0105), (.190, .298 - .003 * (k == 1), .044 - .025 * k, .0098), (.177, .266 - .006 * (k == 1), .046 - .025 * k, .0032)], 'mao', .003)
p.gomo('dedo', [(.152, .350, .032, .0110), (.137, .324, .045, .0098), (.142, .296, .050, .0032)], 'mao', .004)
p.gomo('coxa', [(.040, .392, -.002, .038, .044), (.046, .325, .006, .0410, .050), (.050, .275, .006, .0290, .037), (.051, .240, .004, .0215, .026)], 'coxa', .016); p.gomo('canela', [(.051, .240, .004, .0215, .026), (.055, .200, -.010, .0300, .034), (.062, .140, -.020, .0210, .025), (.067, .100, -.024, .0165, .020), (.067, .078, -.022, .018, .023)], 'canela', .010)
p.gomo('pe', [(.069, .027, -.040, .024, .027), (.074, .044, -.004, .029, .036), (.084, .034, .036, .036, .027)], 'pe', .012, frente=H)
for x0, x1, x2, z in ((.063, .062, .074, .116), (.086, .094, .110, .124), (.108, .124, .146, .100)): p.gomo('dedop', [(x0, .029, .040, .0165, .023), (x1, .026, z - .044, .0170, .022), (x2, .003, z, .0035, .0035)], 'pe', .003, frente=H)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; s = (t.oc > .50) | (t.n[..., 1] < -.45); d = np.where(z > 0, 0, -.018); t.cor(CR); t.cor(CRE, s); tr = t.eh('tronco')
    tu = tr & (y > .410) & (y < .530 + d + .84 * a); t.cor(AG, tu); t.cor(AGE, tu & (s | (y < .462))); b = y - (.484 + d) - .84 * a; f = tu & (b > 0) & (b < .024); t.cor(CR, f); t.cor(CRE, f & s)
    q = t.eh('tronco', 'coxa') & (y <= .425) & (y > .340 + 1.25 * a); t.cor(NO, q); t.cor(NOE, q & (s | (y < .385) & (z < 0)))
    return t.img
# ---- tunica: gola em V com espessura
def gola(t): t.cor(AG); t.cor(AGE, t.r > .60); return t.img
veste(m, p, 'tronco', [[(0, .531, .06), (.022, .550, .05), (.046, .571, .02)], [(0, .519, .06), (.024, .538, .05), (.054, .563, .02)]], .005, .006, gola)
# ---- ombreiras em ponta
def ombro(t): t.cor(NO); t.cor(NOE, t.r > .82); t.cor(AG, t.r < .56); t.cor(AGE, (t.r < .56) & (t.c < .26)); t.cor(CR, (t.r > .14) & (t.r < .56) & (abs(t.c - .50 - .20 * (t.r - .3)) < .17)); return t.img
SS = np.linspace(-1, 1, 7); chapa(m, 'braco', [[(x + tip * max(0, 1 - abs(s) * 1.5), y - dy * s * s, -.004 + s * zz) for s in SS] for x, y, zz, dy, tip in ((.050, .580, .024, .004, 0), (.070, .581, .036, .010, 0), (.086, .570, .042, .016, .004), (.093, .543, .041, .004, .030))], .009, ombro, (.6, 1, 0), True, 1.2)
# ---- manoplas e botas: boca em bico, uma peca so
def cano(osso, C, R, sobe, pinta, u=(0, 0, 1), n=13, esp=.008, gira=0.):
    """Cano com a boca recortada: C = centros, R = raios (lado, frente), sobe(angulo) = quanto a primeira linha avanca para tras no eixo. Angulo 0 = frente, 90 = fora."""
    C = [V(*c) for c in C]; w = uni(C[-1] - C[0]); u = uni(V(*u) - w * (V(*u) @ w)); v = np.cross(w, u); v = v if v[0] > 0 else -v; th = np.radians(np.linspace(-180, 180, n) + gira); return chapa(m, osso, [[c + v * np.sin(h) * r[0] + u * np.cos(h) * r[1] - w * (sobe(np.degrees(h)) if i == 0 else 0) for h in th] for i, (c, r) in enumerate(zip(C, R))], esp, pinta, (1, 0, .4), True, 1.1)
def manopla(t): t.cor(AG); t.cor(AGE, (t.c < .30) | (t.c > .92)); t.cor(NO, (t.r < .20) | (t.r > .80)); t.cor(NOE, ((t.r < .20) | (t.r > .80)) & ((t.c < .30) | (t.c > .92))); t.cor(CR, (t.r > .74) & (t.r < .80)); return t.img
A0, A1 = V(.103, .465, -.002), V(.152, .385, .008); cano('antebraco', [A0, mx(A0, A1, .24), mx(A0, A1, .56), mx(A0, A1, .92)], [(.0265, .0285), (.0275, .0295), (.0235, .026), (.0175, .020)], lambda g: .026 * max(0, np.cos(np.radians(g - 90))) ** 1.6 - .012 * max(0, -np.cos(np.radians(g - 90))), manopla)
cano('antebraco', [mx(A0, A1, .86), mx(A0, A1, .96), mx(A0, A1, 1.06)], [(.0195, .0225), (.0220, .0250), (.0190, .0220)], lambda g: 0, noite, esp=.007)
def bota(t):
    v = t.r; g = np.degrees(np.arctan2(abs(t.x) - .061, t.z + .018)); dent = (g < -62) | (g > 150); tras = abs(g) > 118 - 60 * np.clip(.34 - v, 0, .34); t.cor(AG); t.cor(AGE, dent); t.cor(NO, tras); b = v > .60 + .20 * abs(g) / 180; t.cor(CR, b); b = v > .67 + .20 * abs(g) / 180; t.cor(NO, b); t.cor(NO, v < .10); t.cor(NOE, (b | tras | (v < .10)) & dent); return t.img
BOCA_ = lambda g: np.interp(abs((g + 180) % 360 - 180), [0, 58, 90, 125, 180], [-.022, .026, .006, .004, .034])
cano('canela', [(.056, .182, -.013), (.060, .148, -.019), (.066, .110, -.024), (.067, .084, -.022), (.069, .060, -.014)], [(.0350, .0385), (.0290, .0330), (.0205, .0240), (.0220, .0260), (.0300, .0370)], BOCA_, bota)
# ---- faixa, no e saiote de quatro pontas
def faixa(t): t.cor(NO); t.cor(NOE, (abs(t.r - .5 - .10 * np.sin(t.c * 25)) < .06) | (t.r > .88)); return t.img
sino(m, 'quadril', [(0, .460, .002, .043, .043), (0, .438, .0, .053, .051), (0, .414, .0, .061, .056)], .009, faixa, (-178, 182), 14, False, (0, 0, 1)); bola(m, 'quadril', (0, .438, .058), .0175, noite, n=8)
for a, b, c, w in (((.010, .442, .060), (.036, .450, .056), (.056, .446, .040), .0095), ((.010, .432, .060), (.038, .426, .062), (.062, .416, .048), .0095)): lamina(m, 'quadril', [(*a, w * .6), (*b, w), (*c, w * 1.05)], .008, noite, (0, 0, 1), .006)
def saiote(t): t.cor(AG); t.cor(AGE, t.c > .62); t.cor(CR, (t.c < .26) & (t.r > .12)); return t.img
DF, FF = suave([(.012, .424, .052), (.030, .382, .064), (.054, .338, .074), (.088, .306, .078), (.124, .264, .074)], 2), suave([(.052, .424, .040), (.074, .384, .046), (.096, .346, .054), (.112, .308, .064), (.1245, .265, .074)], 2)
DT, FT = suave([(.004, .424, -.050), (.022, .378, -.068), (.050, .334, -.088), (.086, .300, -.106), (.124, .252, -.124)], 2), suave([(.054, .424, -.034), (.076, .384, -.046), (.098, .344, -.066), (.114, .302, -.092), (.1245, .253, -.124)], 2)
for o, D, F, z in (('fralda', DF, FF, 1), ('rabada', DT, FT, -1)): pano2(m, o, [[V(*a), mx(V(*a), V(*b), .5) + V(0, 0, z * .10 * np.linalg.norm(a - b)), V(*b)] for a, b in zip(D, F)], .008, saiote, duas(AGE, AGE), (.2, 0, z))
# ---- cabeca: cara curta de corredor, queixo fino
E, L = .6225, .6050; GIRO, KO, OV = 16, .178, []
class Face(rv.Cranio):
    """Cabeca por secoes medidas: altura do topo, da maca do rosto e do queixo e meia largura em cada z. Um contorno so, sem a dobra que a soma de formas deixa ao lado do nariz."""
    TOPO = ([-.052, -.030, 0, .020, .045, .060, .070, .077, .082, .087], [.690, .708, .716, .713, .700, .685, .668, .647, .633, .6225]); FIM = ([-.052, -.030, 0, .020, .045, .058, .067, .074, .081, .087], [.650, .628, .612, .601, .5925, .5920, .5955, .6020, .6120, .6225])
    LARGO = ([-.052, -.030, 0, .020, .035, .045, .055, .063, .070, .076, .081, .087], [.028, .045, .053, .053, .050, .0465, .0400, .0320, .0230, .0150, .0085, .0]); MEIO = ([-.052, 0, .045, .060, .070, .080, .087], [.670, .664, .650, .642, .635, .626, .6225])
    def ponta(s): return .087
    def fatia(s, z):
        t, b, w, c = (float(np.interp(z, *q)) for q in (s.TOPO, s.FIM, s.LARGO, s.MEIO)); a = np.linspace(0, np.pi / 2, 200); y = np.linspace(0, 1, 201)[1:]
        return np.r_[np.c_[w * np.sin(a), c + (t - c) * np.cos(a)], np.c_[w * (1 - y ** 2.5), c - (c - b) * y]]
    def cima(s, z): return [(*q, z) for q in s.passo(s.fatia(z), s.n + 3)]      # pele fechada: sem ceu da boca nem mandibula
K = Face([], E, L, .054, ceu=.010)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); t.cor(CRE, (y < .602) | (z < .030) & (y < .632)); e = (y > np.interp(a, [0, .005, .014, .030, .046, .060], [.6330, .6400, .6540, .6660, .6700, .665])) | (z < -.005); t.cor(NO, e); t.cor(NOE, e & ((z < -.03) | (y < .625)))
    k = (z < .054 - 1.0 * abs(y - .631)) & (z >= -.005) & (y > .616) & (y < .668) & (a > .022); t.cor(AG, k)
    t.cor(NARIZ, (z > .068) & (((a - .0036) / .0016) ** 2 + ((y - .6205) / .0011) ** 2 < 1)); k = np.clip(a / .0115, 0, 1); f = (z > .050) & (a < .0115); t.cor(TINTA, f & (abs(y - .6096 - .0024 * (1 - k * k)) < .0010 - .0006 * k)); t.cor(CRE, (z > .050) & (a < .0050) & (abs(y - .6062) < .0006)); return t.img       # boca so em traco, como na ficha
K.molda(m, molde, cabeca, [-.050, -.040, -.024, -.004, .014, .029, .040, .048, .054, .059], 4.6); m.pecas[-1]['P'][0] = (0, .668, -.056); m.pecas[-1]['espelho'] = True
# laminas da mascara
meia = lambda c, s: (lambda t: (t.cor(c), t.cor(s, (t.c > .5) | (t.u > .6)), t.img)[-1]); L_ = lambda q, f, o, d=.007, par=True, e=.007: lamina(m, 'cabeca', q, e, f, o, d, par)
L_([(0, .646, .0815, .0025), (0, .664, .0790, .0130), (0, .684, .0720, .0205), (0, .712, .0480, .0190), (0, .744, .006, .001)], lambda t: (t.cor(AG), t.cor(AGE, t.r > .72), t.img)[-1], (0, .4, 1), .006, False)
L_([(.004, .6380, .0810, .0040), (.019, .6620, .0720, .0085), (.034, .6850, .0480, .0130), (.054, .7000, .008, .0130), (.088, .7180, -.056, .001)], meia(NO, NOE), (.45, .45, .8))
L_([(.030, .6260, .0600, .0040), (.046, .6400, .0400, .0125), (.062, .6580, .006, .0170), (.080, .6730, -.036, .0120), (.108, .6870, -.088, .001)], meia(AG, AGE), (.8, .15, .5))
L_([(.036, .6230, .0460, .0050), (.052, .6290, .018, .0125), (.068, .6350, -.018, .0110), (.097, .6440, -.076, .001)], meia(AG, AGE), (.8, -.1, .5)); L_([(.034, .6150, .034, .0045), (.046, .6130, .010, .0080), (.066, .6170, -.040, .001)], meia(NO, NOE), (.7, -.4, .5))
for q, o in (([(.016, .706, .036, .010), (.022, .724, .006, .010), (.030, .734, -.040, .001)], (.3, 1, .3)), ([(.030, .690, -.020, .014), (.042, .694, -.050, .012), (.058, .700, -.088, .001)], (.6, .7, -.2)), ([(.030, .650, -.036, .014), (.040, .640, -.062, .012), (.050, .634, -.088, .001)], (.6, 0, -.8)), ([(.012, .622, -.040, .013), (.016, .604, -.050, .010), (.020, .588, -.060, .001)], (.2, 0, -1))): L_(q, meia(NO, NOE), o)
# ---- chifre creme, no de contas e orelha de pipa
a0, a1, a2 = V(.036, .744, -.016), V(.058, .842, -.165), V(.100, .966, -.385); m.tubo('cabeca', [(.021, .688, .054, .004, .004), (.026, .704, .040, .0110, .0095), (.031, .724, .016, .0130, .0120), (.036, .742, -.010, .0100, .0100)], creme, 7, (0, 0, 1), True)
for q, r in ((V(.036, .762, -.010), .0140), (V(.022, .745, -.006), .0130), (V(.050, .744, -.010), .0135), (V(.036, .743, .004), .0130), (V(.040, .738, -.032), .0140)): bola(m, 'orelha', q, r, ouro, True, 9)
vara = suave([a0, mx(a0, a1, .5) + V(-.003, .008, 0), a1, mx(a1, a2, .5) + V(-.004, .010, 0), a2], 1); friso(m, 'orelha', vara, .0082, ouro, True, 6); [bola(m, 'orelha', q, r, ouro, True, 8) for q, r in ((a1, .0130), (a2, .0160))]
def pipa_(t): c = (t.c > .5) ^ (t.r > .5); f = (t.r < .86) & (t.r > .10); s = t.c > .5 + .5 * (t.r > .5); t.cor(AG); t.cor(AGE, (t.r < .30) | (t.r > .5) & (t.c > .80)); t.cor(CR, c & f); t.cor(CRE, c & f & ((t.r < .5) & (t.c > .84) | (t.r > .5) & (t.c < .14))); t.cor(AGE, (t.u > .5) & ~(c & f)); t.cor(CRE, (t.u > .5) & c & f); return t.img
DO, FO = suave(vara, 2), suave([(.050, .724, -.040), (.098, .732, -.112), (.144, .732, -.196), (.164, .818, -.290), (.106, .960, -.380)], 2); vela(m, 'orelha', DO, FO, .006, pipa_, (.3, 0, 1), True, 3, .010, 1.5)
# ---- rabiola com tres lacos, do lado direito
P_ = [(0, .392, -.040), (-.028, .335, -.074), (-.085, .290, -.110), (-.150, .275, -.142), (-.216, .298, -.172), (-.262, .358, -.194), (-.274, .430, -.206), (-.254, .505, -.216), (-.226, .560, -.232), (-.202, .635, -.246)]; R = rabo(m, suave(P_, 2), (0, 7, 13, 18), .0108, ouro, n=6)
def laco(o, c, k, g):
    c = V(*c); l, a = V(np.cos(g), np.sin(g), 0), V(-np.sin(g), np.cos(g), 0)
    def f(t): y = (t.p - c) @ a; t.cor(AG); t.cor(AGE, t.r < .34); b = y < -.10 * k; t.cor(CR, b); t.cor(CRE, b & (t.r < .34)); return t.img
    for s in (1, -1): chapa(m, o, [[c + l * s * k * u + a * w * k * q + V(0, 0, .22 * k * np.sin(np.pi * u) * (1 - abs(q))) for q in (-1, 0, 1)] for u, w in ((.08, .14), (.55, .50), (1.0, .64))], k * .16, f, (0, 0, 1), False); lamina(m, o, [(*(c - a * k * .1), k * .10), (*(c + l * s * k * .28 - a * k * .55), k * .17), (*(c + l * s * k * .42 - a * k * .92), k * .20)], k * .10, lambda t: (t.cor(CR), t.cor(CRE, (t.r < .3) | (t.u > .6)), t.img)[-1], (0, 0, 1), 0, False)
    bola(m, o, c + V(0, 0, .006), k * .27, ouro, n=8)
laco('cauda2', R[11] + V(0, 0, .010), .054, -.15); laco('cauda3', R[14] + V(0, 0, .010), .054, .05); laco('cauda3', R[18], .054, -.12)
p.faz(couro, [((.170, .330, .02), .055, 1.6)], 1.5)
# ---- animacoes do original
src = open(AQUI + '/166_velocista.py', encoding='utf8').read(); exec(compile(src[src.index('ar = lambda corpo'):src.index("if __name__")], 'anim', 'exec'), globals()); saia_segue(m, lado=('fralda',), tras=('rabada_E', 'rabada_D'), folga=4.)
print('forros separados:', rv.separa_forro(m)); rv.margem(m); OV[:] = rv.pousa(m, cabeca, .0270, .6500, .012); OV[1] = uni(OV[1] * V(.7, .5, 1)); OV.extend(eixos(OV[1], GIRO))
MED = olho(rv.medidas('velocista', OV[0], OV[1], KO, iris=[[90, 220, 206], [20, 156, 152], [8, 74, 88]], longe=4.6), OV[2], OV[3])
CARAS = rv.caras(dict(abre=.76, bravo=.62, olharY=-.1, pupila=.7, sorriso=-.2, boca=0), animado=dict(abre=1.1, pupila=.95), bravo=dict(abre=.82, bravo=.85, pupila=.55), triste=dict(abre=.95, bravo=-.5), assustado=dict(abre=1.2, bravo=-.2, pupila=.45), desconfiado=dict(abre=.55), piscadinha=dict(abre=.95, bravo=.2))
for c in CARAS.values(): c['boca'] = 0      # ele nao tem boca que abre: a expressao fica nos olhos
if __name__ == '__main__': sys.exit(grava(m, __file__, cabeca, MED, CARAS, tudo=True))
