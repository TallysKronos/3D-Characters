"""039 Avelince com rosto vivo: felino adulto de cara curta e larga, focinho em bloco, olho violeta estreito e severo, mandibula que ruge e 10 caras. O corpo vem de 039_avelince.py sem a cabeca antiga e com cores chapadas; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('039_avelince', sem=('olho', 'cor'))
from lowpoly import V, rampa, uni
from voo import *
from armadura import *
from vivo import *
PL, PLE, NARIZ, NARIZC, CR, CRE, TINTA, BOCA, GOELA, LING, DENTE = map(c1, ('cfbdb5', 'a9948f', '5c4a4a', '86706c', 'fdf0ea', 'dcc6be', '1c1018', '962c48', '4a1226', 'ee8494', 'fffaf2'))
E, L = .551, .526; GIRO, KO, OV, ANTES = 9, .200, [], []
K = rv.Cranio([rv.massa((0, .604, .355), (.090, .072, .078, .092, .155), 2.2), rv.massa((0, E, .405), (.050, .046, .054, .096, .15), 2.5), rv.massa((.040, .575, .395), (.040, .036, .040, .058, .09))], E, L, .436, ceu=.018, solda=5)
def delineado(t):
    if not OV: return np.zeros(np.shape(t.x), bool)
    d = (np.stack([abs(t.x), t.y, t.z], -1) - OV[0]) / KO; u, v = d @ OV[2], d @ OV[3]
    return (abs(d @ OV[1]) < .5) & (poli(u, v, [(.085, .036), (.150, .052), (.245, .088), (.195, .036), (.140, -.008), (.118, -.012)]) | poli(u, v, [(-.112, -.040), (-.150, -.052), (-.215, -.100), (-.150, -.084), (-.112, -.074)]))
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PL); t.cor(PLE, (z < .31) | ((z < .415) & (y < .545 - .2 * (z - .36)))); t.cor(CR, (z > .428) & (y < .546 + .010 * np.cos(a * 40))); t.cor(CRE, (z > .428) & (y < .512))
    t.cor(TINTA, delineado(t)); t.cor(TINTA, (z > .475) & (a < .0016) & (y < .546)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .450)); return t.img
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .500) | (t.z < .435)); d = (t.u < .297) & (t.z < K.zl - .010); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .448)); return t.img
de = lambda t: t.cor(DENTE).img
def poe(m):
    K.molda(m, molde, cabeca, [.204, .215, .240, .275, .310, .345, .375, .398, .414, .426, .436, .444, .451, .456, .462, .470], 3.); m.pecas[-1]['P'][0] = (0, .585, .200); ANTES.append(m.pecas[-1]); ANTES.append(m.pecas[-1]['P'].copy()); OV[:] = rv.pousa(m, cabeca, .047, .592, .017); OV[1] = uni(OV[1] * V(.55, .35, 1)); OV.extend(eixos(OV[1], GIRO))
    m.osso('queixo', 'cabeca', (0, .526, .390)); K.mandibula(m, molde, queixo, [.410, .425, .438, .452, .465, .476], 1.8, fundo=.014)
    m.tubo('queixo', [(0, .512, .430, .026, .005), (0, .515, .446, .028, .007), (0, .515, .466, .021, .006), (0, .513, .478, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0)); m.tubo('queixo', [(0, .492, .462, .024, .016), (0, .478, .464, .017, .013), (0, .455, .452, 0, 0)], lambda t: t.cor(CRE).img, 9)
    m.tubo('cabeca', [(0, .541, .489, .005, .005), (0, .551, .497, .014, .008), (0, .563, .496, .024, .010), (0, .570, .489, .021, .008), (0, .574, .480, 0, 0)], lambda t: (t.cor(NARIZ), t.cor(NARIZC, t.y > .567), t.img)[-1], 9, livre=True)
    m.tubo('cabeca', [(.030, .534, .468, .0062, .0070), (.030, .510, .472, 0, 0)], de, 7, par=True, tampa=False); m.tubo('queixo', [(.024, .518, .470, .0050, .0055), (.024, .537, .473, 0, 0)], de, 7, par=True, tampa=False)
src = open(DEX + '/039_avelince.py', encoding='utf8').read(); i, j = src.index('def rosto(t):'), src.index('def tufo(t):')
base, m = corpo('039_avelince', [(src[i:j], 'POE(m)\n'), ("'765f63', 'a7918d', 'cbb8b0', 'e6d6cc'", "'a9948f', 'a9948f', 'cfbdb5', 'cfbdb5'"), ("'381f29', '5c4a4a', '7a6660'", "'5a4648', '7a6664', '7a6664'"), ("'bca6a1', 'e0ccc4', 'fdefe8', 'fffaf6'", "'dcc6be', 'dcc6be', 'fdf0ea', 'fdf0ea'"), ("'3a1a2c', '5e2a49', '782f5c', '964a78'", "'572442', '572442', '7c3260', '7c3260'"), ("'b49878', 'dcc4a4', 'fbecdd', 'fff8ec'", "'e2c8a8', 'e2c8a8', 'fcecda', 'fcecda'"),
    ("[t.cor(PELO, (abs(t.y - y0 - k * np.sin((t.z - z0) * 14)) < .0045) & (t.z > z0) & (t.z < z0 + .20), luz=.08) for y0, z0, k in ((.505, -.30, .030), (.455, -.24, .022), (.520, -.10, .026), (.470, -.04, .020))], ", ''), ("t.cor(PELO, (abs(d + .05) < .035) & (t.v > .15) & (t.v < .85), luz=.98); t.cor(PELO, (abs(d) < .022) & (t.v > .1) & (t.v < .9), luz=.10)", "t.cor(PELO, (d > 0) & (d < .10 * s), luz=.1)"),
    ("((0, .700, .375), (0, .708, .425), (0, .652, .446), .024, False), ((.030, .694, .370), (.040, .700, .412), (.030, .650, .430), .022, True), ((.056, .676, .355), (.072, .682, .392), (.066, .640, .408), .020, True), ((.020, .700, .365), (.028, .748, .372), (.034, .790, .345), .024, True), ((.052, .680, .345), (.074, .722, .345), (.092, .756, .310), .022, True)", "((0, .632, .440), (0, .704, .424), (0, .790, .372), .027, False), ((.022, .646, .426), (.040, .706, .404), (.052, .764, .356), .026, True), ((.046, .652, .402), (.074, .692, .380), (.098, .730, .334), .025, True)"),
    ("(np.hypot((t.z + .12) / 1.15, t.y - .60) > .315 - .05 * np.cos(np.radians(k * 8)))", "(t.y > .945 + .24 * (t.z + .07) - .10 * np.clip(-.12 - t.z, 0, .16))"),
    ("((.622, .30, .062), (.606, .72, .112), (.555, .98, .158), (.480, 1.06, .182), (.405, 1.10, .190))", "((.628, .34, .072), (.612, .84, .134), (.556, 1.16, .196), (.478, 1.28, .226), (.392, 1.34, .238))"),
    ("[[a, bj(a, b, k), b] for a, b, k in g1], .006", "FINA([[a, bj(a, b, k), b] for a, b, k in g1]), .009"), ("[[a, bj(a, b, k), b] for a, b, k in g2], .006", "FINA([[a, bj(a, b, k), b] for a, b, k in g2]), .009"), ("(.074, 1.058, .062)]], .006, hv", "(.074, 1.058, .062)]]), .008, hv"), ("chapa(m, 'cabeca', [[(.056, .655, .330)", "chapa(m, 'cabeca', FINA([[(.056, .655, .330)"),
    ("t.cor(CR, t.v > .7, luz=.6), t.img)[-1]\nfor i,", "t.img)[-1]\nfor i,"), ("luz=.42 + .16 * (t.c < .5)", "luz=.6"), ("luz=.40 + .18 * (t.c < .5)", "luz=.6"), ("(t.c > .93), luz=.45)", "(t.c > .93), luz=.6)"), ("dict(cabeca=(1.14, 1.02, 1.04),", "dict(cabeca=(1.14, 1.02, 1.04), queixo=(1.14, 1.02, 1.04),")],
    (), tri=14000, FINA=fina, POE=poe); rv.margem(m)
k_, d_ = afim(ANTES[1], ANTES[0]['P']); f = lambda p: V(*p) * k_ + d_; no = uni(OV[1] / k_); MED = rv.medidas('avelince', f(OV[0]), no, KO * k_[1], dict(y=float(f((0, L + .002, 0))[1]), z=float(f((0, 0, K.ponta()))[2]), l=.048, fim=float(f((0, 0, .444))[2]), k=.16, teto=float(f((0, .546, 0))[1]), pintada=0), iris=[[204, 150, 250], [146, 78, 208], [74, 30, 116]], longe=4.6); olho(MED, OV[2], OV[3])
CARAS = rv.caras(dict(abre=.66, bravo=.60, olharY=-.9, pupila=.55, sorriso=-.45), animado=dict(abre=.95, pupila=.85, olharY=-.3), bravo=dict(abre=.62, bravo=.9, olharY=-.9, pupila=.5, boca=.9), triste=dict(abre=.80, bravo=-.5), assustado=dict(abre=1.1, bravo=-.2, pupila=.45), desconfiado=dict(abre=.45, olharY=-.8), piscadinha=dict(abre=.75, bravo=.3, olharY=-.6), ferido=dict(olharY=-.8))
if __name__ == '__main__': sys.exit(grava(m, __file__, cabeca, MED, CARAS, tudo=True))
