"""164 Rabbitknight refeito do zero pela ficha: coelho boxeador de peito em barril, coxas em bola, patas largas e luvas redondas; mascara de ouro cobre a boca, que nao existe no modelo.
Medidas lidas na ficha com regua (1 ponto = .0029). Do 164_rabbitknight.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from vivo import *
CR, CRE, AG, AGE, OU, OUE, TINTA, NARIZ, GEMA, GOLA = map(c1, ('fdebcb', 'e2c39a', '16b0b0', '0b8288', 'f9bb2c', 'b8791c', '0e1626', '7a4a22', 'fff6e2', '0a4a58')); H = (0, 1, 0)
def duas(cor, som, k=.55): return lambda t: (t.cor(cor), t.cor(som, (t.u > k) | (t.n[..., 1] < -.45)), t.img)[-1]
ouro, creme = duas(OU, OUE), duas(CR, CRE); baixo = lambda cor, som, n=-.35: (lambda t: (t.cor(cor), t.cor(som, t.n[..., 1] < n), t.img)[-1])
m = Mascote('Rabbitknight', (1024, 1024), 15000)
bipede(m, (0, .270, 0), (0, .345, 0), (0, .545, .015), (.150, .500, -.008), (.213, .432, -.004), (.232, .358, .024), (.080, .255, -.005), (.128, .155, -.012), (.134, .088, -.045))
m.osso('orelha', 'cabeca', (.070, .690, -.005), True)
# ---- corpo
p = Pele(m, 2300, .0112, .022)
p.gomo('tronco', [(0, .222, -.016, .080, .092), (0, .285, -.012, .096, .098), (0, .345, 0, .094, .090), (0, .410, 0, .102, .110), (0, .455, 0, .100, .112), (0, .500, 0, .068, .074), (0, .555, .010, .052, .054)], [('quadril', 0), ('tronco', 2), ('cabeca', 5)])
p.gomo('braco', [(.140, .500, -.008, .058, .066), (.185, .470, -.008, .068, .074), (.212, .430, -.004, .064, .070)], 'braco', .02); p.gomo('punho', [(.212, .430, -.004, .062, .068), (.228, .372, .018, .064, .068)], 'antebraco', .01)
p.gomo('coxa', [(.082, .258, -.020, .078, .094), (.134, .208, -.012, .102, .114), (.132, .150, -.016, .072, .082)], 'coxa', .03); p.gomo('canela', [(.130, .150, -.014, .072, .080), (.134, .088, -.045, .055, .062)], 'canela', .016)
p.gomo('pe', [(.146, .044, -.095, .066, .050), (.160, .052, -.015, .092, .054), (.170, .042, .040, .106, .044)], 'pe', .02, frente=H)
for x0, x1, z, r in ((.104, .100, .098, .046), (.176, .182, .100, .043), (.238, .250, .070, .038)): p.gomo('dedop', [(x0, .040, .030, r, .046), (x1, .032, z, r * .82, .036)], 'pe', .006, frente=H)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; s = (t.oc > .55) & (y > .36) | (t.n[..., 1] < -.42); t.cor(CR); t.cor(CRE, s); t.cor(GOLA, t.eh('tronco') & (y > .495)); g = np.arctan2(t.n[..., 0] * np.sign(t.x), t.n[..., 2]); k = (y - .185) / .090
    f = t.eh('coxa', 'canela') & (abs(k) < 1) & (abs(g - .95 + .75 * k * k) < .46 * np.clip(1 - k * k, 0, 1) ** .8); t.cor(AG, f); t.cor(AGE, f & s)
    d = t.eh('dedop', 'pe') & (z > .055) & (y < .066) & ((abs(a - .142 - .10 * (z - .07)) < .0026) | (abs(a - .214 - .10 * (z - .07)) < .0026)); t.cor(TINTA, d); return t.img
# ---- couraca: aneis inteiros em volta do tronco, com fitas de ouro por cima
TH = np.radians(np.linspace(-180, 180, 21)); XS, RX, RZ = (.340, .355, .385, .430, .475, .505), (.106, .108, .116, .121, .119, .108), (.104, .112, .130, .140, .136, .118)
def volta(osso, ys, sag, folga, esp, pinta, dens=1., topo=.085):
    """Anel de chapa: cada linha e uma altura no lado do corpo; sag = quanto a frente (e as costas) desce."""
    R = lambda y: (np.interp(y, XS, RX) + folga, np.interp(y, XS, RZ) + folga); return chapa(m, 'tronco', [[(R(y)[0] * np.sin(h), y - sag * abs(np.cos(h)) ** 1.3 + (topo * max(0, -np.cos(h)) if y > .508 else 0), R(y)[1] * np.cos(h)) for h in TH] for y in ys], esp, pinta, (0, 0, 1), False, dens)
chapa_ = lambda t: (t.cor(AG), t.cor(AGE, (t.n[..., 1] < -.12) | (abs(t.n[..., 0]) > .80)), t.img)[-1]
volta('tronco', (.512, .475, .430, .385, .345), .030, .004, .010, chapa_)
fita_ = lambda t: (t.cor(OU), t.cor(OUE, t.r > .72), t.img)[-1]
for y in (.505, .448, .378): volta('tronco', (y + .010, y - .010), .032, .011, .009, fita_, topo=0)
def esfera(o, c, r, espelha=False, n=12):
    c = V(*c); a = np.radians([-90, -62, -32, 0, 32, 62, 90]); m.tubo(o, [(*(c + V(0, r * np.sin(q), 0)), r * abs(np.cos(q)) * (abs(q) < 1.5), r * abs(np.cos(q)) * (abs(q) < 1.5)) for q in a], lambda t: (t.cor(OU), t.cor(OUE, t.n[..., 1] < -.40), t.img)[-1], n, (0, 0, 1), espelha, livre=not espelha)
def cinta(t): t.cor(AG); t.cor(AGE, t.r < .22); t.cor(OU, t.r > .60); t.cor(OUE, t.r > .90); return t.img
bico = lambda h: .070 * max(0, 1 - abs(np.degrees(h)) / 78) + .050 * max(0, (abs(np.degrees(h)) - 100) / 80)
chapa(m, 'quadril', [[(rx * np.sin(h), y - k * bico(h), -.002 + rz * np.cos(h)) for h in TH] for y, rx, rz, k in ((.356, .108, .108, .25), (.336, .113, .112, .60), (.308, .127, .122, 1.))], .012, cinta, (0, 0, 1), False)
for k, z, f in ((1., .0, ouro), (.66, .012, lambda t: (t.cor(GEMA), t.cor(CRE, (t.c > .5) & (t.r > .5)), t.img)[-1])): lamina(m, 'tronco', [(0, .430 + .066 * k, .146 + z, .002), (0, .430, .160 + z, .050 * k), (0, .430 - .066 * k, .142 + z, .002)], .012, f, (0, 0, 1), .010, False)
friso(m, 'tronco', [(.098, .498, .088), (.122, .466, .086), (.130, .430, .080), (.122, .394, .070)], .0085, ouro, True, 5)
# ---- gola alta atras e baixa na frente
def gola(t): t.cor(OU); t.cor(OUE, ((t.r > .30) & (t.r < .66)) | (t.r > .93)); return t.img
up = lambda h: (1 - np.cos(h)) / 2
chapa(m, 'tronco', [[(rx * np.sin(h), y + b * up(h), .006 + rz * np.cos(h)) for h in TH] for y, b, rx, rz in ((.519, .073, .086, .098), (.502, .066, .095, .113), (.482, .056, .111, .130))], .012, gola, (0, 0, 1), False)
# ---- ombreiras: tira larga que passa por cima do ombro, com a frente em ponta
def ombro(t):
    b = np.minimum(t.beira / .017, 1); t.cor(OU); t.cor(OUE, (t.r > .92) | (t.r < .06)); w = (t.r > .24) & (t.r < .70) & (abs(t.c - .5) < .37); t.cor(AG, w); t.cor(AGE, w & (t.r > .56)); return t.img
OM = [(.098, .488, .066, .090, 66), (.120, .478, .086, .102, 84), (.152, .470, .092, .106, 98), (.186, .470, .086, .104, 76), (.216, .468, .070, .096, 58), (.238, .464, .042, .086, 48)]
chapa(m, 'braco', [[(x, y + ry * np.cos(h), -.008 + rz * np.sin(h)) for h in np.radians(np.linspace(-T, T, 11))] for x, y, ry, rz, T in OM], .014, ombro, (.3, 1, 0), True)
# ---- luvas: punho com duas argolas de ouro e bola listrada
C0, C1, CM = V(.213, .432, -.004), V(.232, .358, .024), V(.246, .290, .050); EI = uni(CM - C0); FR = uni(V(0, 0, 1) - EI * EI[2]); LA = np.cross(EI, FR); an = lambda c, r, n=17: [c + (LA * np.sin(h) + FR * np.cos(h)) * r for h in np.linspace(0, 2 * np.pi, n)]
def punho(t): t.cor(AG); t.cor(AGE, t.u > .62); return t.img
tubo_ = lambda osso, L, pinta, n=16, dens=1.: m.tubo(osso, [(*c, r, r) for c, r in L], pinta, n, tuple(FR), par=True, tang=[EI] * len(L), corte=[LA] * len(L), dens=dens)
s_ = lambda s: CM + EI * s; tubo_('antebraco', [(s_(-.128), .070), (s_(-.120), .082), (s_(-.090), .087), (s_(-.062), .090), (s_(-.050), .070)], punho)
for s, r, w in ((-.118, .084, .0160), (-.066, .090, .0180)): tubo_('antebraco', [(s_(s + a * w), r + b * w) for a, b in ((-1, -.5), (-.92, .45), (-.5, .85), (.5, .85), (.92, .45), (1, -.5))], lambda t: (t.cor(OU), t.cor(OUE, (t.v > .70) | (t.n[..., 1] < -.55)), t.img)[-1], 20)
RB = .113
def luva(t):
    q = (t.p * np.where(t.x[..., None] < 0, V(-1, 1, 1), V(1, 1, 1)) - CM) @ uni(EI + FR * .22) / RB; t.cor(AG); t.cor(CR, (q > -.14) & (q < .40)); s = t.n[..., 1] < -.50; t.cor(AGE, s); t.cor(CRE, s & (q > -.14) & (q < .40)); return t.img
tubo_('mao', [(s_(RB * np.sin(g)), max(RB * np.cos(g), .0)) for g in np.radians([-68, -48, -26, -4, 18, 38, 56, 74, 90])], luva, 18, 1.3)
# ---- cabeca: secoes medidas, pele fechada e sem boca
TOPO = ([-.085, -.060, -.020, .020, .055, .090, .118, .132, .141, .150], [.662, .698, .722, .727, .718, .692, .656, .628, .606, .588]); FIM = ([-.085, -.060, 0, .080, .110, .135, .150], [.605, .585, .558, .538, .538, .562, .588])
LARGO = ([-.085, -.060, -.020, .020, .050, .080, .105, .125, .139, .150], [.034, .064, .092, .099, .096, .084, .064, .041, .021, .0]); MEIO = ([-.085, 0, .080, .120, .150], [.640, .640, .628, .606, .588])
def secao(z, n=13):
    t, b, w, c = (float(np.interp(z, *q)) for q in (TOPO, FIM, LARGO, MEIO)); a = np.linspace(0, np.pi / 2, 120); y = np.linspace(0, 1, 121)[1:]; return [(*q, z) for q in rv.Cranio.passo(np.r_[np.c_[w * np.sin(a) ** .92, c + (t - c) * np.cos(a)], np.c_[w * (1 - y ** 2.4), c - (c - b) * y]], n)]
def cabeca(t): t.cor(CR); t.cor(CRE, (t.z < -.045) & (t.y < .655) | (t.y < .570)); t.cor(GOLA, (t.y < .552) & (t.z > -.02)); return t.img
molde(m, 'cabeca', [[(0, .640, -.092)] * 13] + [secao(z) for z in (-.082, -.066, -.044, -.018, .010, .036, .060, .080, .097, .111, .122, .131, .139, .146)] + [[(0, .588, .150)] * 13], cabeca, 3.2); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(.040, .612, .020, .040, .044), (.084, .609, -.008, .036, .034), (.122, .616, -.052, .023, .022), (.164, .633, -.112, 0, 0)], baixo(CR, CRE, -.30), 9, H, True)
lamina(m, 'cabeca', [(0, .642, .1290, .002), (0, .668, .1150, .0150), (0, .698, .0920, .0280), (0, .724, .0560, .0340), (0, .737, .010, .0320), (0, .726, -.040, .0200), (0, .700, -.078, .001)], .010, lambda t: (t.cor(AG), t.cor(AGE, t.r > .66), t.img)[-1], (0, .8, .6), .008, False)
m.tubo('cabeca', [(0, .571, .150, .003, .003), (0, .580, .156, .0085, .005), (0, .589, .153, .0130, .006), (0, .592, .146, 0, 0)], lambda t: t.cor(NARIZ).img, 8, livre=True)
def mascara(t):
    t.cor(OU); t.cor(OUE, t.r > .93)
    for a, b in ((.17, .50), (.60, .90)): t.cor(OUE, (t.c > a) & (t.c < b) & (t.r > .26) & (t.r < .90))
    return t.img
MA = [[(-.004, .573, .158), (.026, .575, .154), (.062, .586, .117), (.100, .602, .060), (.126, .616, -.012)], [(-.004, .549, .154), (.028, .552, .150), (.064, .562, .112), (.099, .579, .057), (.119, .594, -.004)], [(-.004, .524, .124), (.027, .527, .121), (.060, .537, .092), (.089, .555, .048), (.107, .573, .004)]]
chapa(m, 'cabeca', [[tuple(x) for x in suave(l, 2)] for l in MA], .010, mascara, (.3, 0, 1), True, 1.6)
# ---- orelhas de pipa
ri, i_, tp, o_, ro = V(.042, .712, -.002), V(.052, .835, -.036), V(.156, .972, -.160), V(.206, .797, -.152), V(.106, .650, -.012); J = lambda f, a, b: mx(a, b, f) + V(0, 0, -.016) * np.sin(np.pi * f); FS = (0, .25, .5, .75, 1)
def pano(t): r = t.r * 2; e = (r < 1) & (t.c + r > 1); t.cor(AG); t.cor(AGE, (t.c + r < 1) & (t.c > .5) | (r > 1) & (t.c < .16)); t.cor(CR, e & (r < 1 - .10 * np.sin(np.pi * t.c))); t.cor(CRE, e & (t.c > .90)); return t.img
chapa(m, 'orelha', [[J(f, a, b) for f in FS] for a, b in ((ri, ro), (mx(ri, i_, .5), mx(ro, o_, .5)), (i_, o_), (mx(i_, tp, .5), mx(o_, tp, .5)), (mx(i_, tp, .92), mx(o_, tp, .92)))], .008, pano, (.2, 0, 1), True, 1.5)
friso(m, 'orelha', [ri, i_, tp, o_, ro], .0125, ouro, True, 6); [esfera('orelha', q, r, True) for q, r in ((i_, .0245), (o_, .0245), (tp, .0275))]
# ---- rabiola com tres lacos
P_ = [(0, .228, -.055), (-.018, .206, -.140), (-.100, .188, -.195), (-.190, .188, -.222), (-.275, .208, -.240), (-.328, .262, -.250), (-.346, .350, -.258), (-.340, .458, -.256)]; R = rabo(m, suave(P_, 2), (0, 6, 10, 14), .0135, ouro, n=6)
def laco(o, c, k, g):
    c = V(*c); l0, a0 = V(.80, 0, .60), V(0, 1, 0); l, a = l0 * np.cos(g) + a0 * np.sin(g), a0 * np.cos(g) - l0 * np.sin(g); nn = np.cross(l, a)
    f = lambda t: (t.cor(OU), t.cor(OUE, (t.r < .30) | ((t.p - c) @ a < -.40 * k)), t.img)[-1]
    for s in (1, -1): chapa(m, o, [[c + l * s * k * (u - .20 * u * q * q) + a * k * (w * q - .10 * u) + nn * .20 * k * np.sin(np.pi * u * .9) * (1 - q * q) for q in (-1, -.5, 0, .5, 1)] for u, w in ((.06, .12), (.42, .38), (.84, .72), (1.12, .80))], k * .14, f, tuple(nn), False); m.pecas[-1]['livre'] = True
    esfera(o, c + nn * .006, k * .29)
laco('cauda2', R[10], .062, -.25); laco('cauda3', R[12], .062, .10); laco('cauda3', R[14], .062, -.08)
p.faz(couro, [((.17, .04, .08), .10, 1.5)], 1.3)
# ---- animacoes do original
src = open(AQUI + '/164_rabbitknight.py', encoding='utf8').read(); exec(compile(src[src.index('ar = lambda corpo'):src.index("if __name__")], 'anim', 'exec'), globals())
GIRO, KO, LAR = 17, .200, 1.75; print('forros separados:', rv.separa_forro(m)); rv.margem(m); OC, NF = rv.pousa(m, cabeca, .0500, .6200, .018); NF = uni(NF * V(.75, .5, 1))
MED = olho(rv.medidas('rabbitknight', OC, NF, KO, iris=[[70, 104, 150], [30, 56, 92], [12, 22, 42]], longe=4.6), *(lambda e: (e[0] / LAR, e[1]))(eixos(NF, GIRO)))
CARAS = rv.caras(dict(abre=.66, bravo=.70, olharY=-.35, olharX=.1, pupila=.6, boca=0), animado=dict(abre=1.1, pupila=.95), bravo=dict(abre=.64, bravo=1., olharY=-.45, pupila=.6), triste=dict(abre=.9, bravo=-.5), assustado=dict(abre=1.2, bravo=-.2, pupila=.45), desconfiado=dict(abre=.46, olharY=-.5), piscadinha=dict(abre=.9, bravo=.3))
for c in CARAS.values(): c['boca'] = 0      # a mascara cobre a boca: a expressao fica nos olhos
if __name__ == '__main__': sys.exit(grava(m, __file__, cabeca, MED, CARAS, tudo=True))
