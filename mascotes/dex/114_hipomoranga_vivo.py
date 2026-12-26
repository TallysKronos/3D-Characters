"""114 Hipomoranga refeita do zero pela ficha: cavalo-marinho de abobora com nove gomos e janelas amarelas, pescoco em S, focinho em tubo, mascara roxa de pontas, asas e golinha de morcego, cauda em caracol e folhas de bordo; olho amarelo de fenda, sem boca.
Medidas lidas na ficha com regua (1 ponto = .00208). Do 114_hipomoranga.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from medidas import *
from vivo import *
LA, LAE, RX, RXE, CR, CRE, OU, OUE, OL, OLE, AM, TINTA = map(c1, ('f3701c', 'c54a10', '5e2652', '3f1838', 'fdecc4', 'e4c492', 'f3b768', 'cc8a40', '69702a', '484c1a', 'fcd11a', '1a0a10')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); cana_, oliva = duas(OU, OUE), duas(OL, OLE)
m = Mascote('Hipomoranga', (1024, 1024), 14000, min_tri=300)
m.osso('corpo', None, (0, .540, 0)); m.osso('cabeca', 'corpo', (0, .800, -.045)); m.osso('broto', 'cabeca', (0, 1.040, 0)); m.osso('asa', 'corpo', (.060, .780, -.090), True); m.osso('ponta', 'asa', (.262, .858, -.262), True); m.osso('gola', 'corpo', (.074, .738, .045), True)
# ---- abobora: nove gomos de verdade
AB = suave([(.752, .062), (.735, .088), (.700, .122), (.655, .147), (.605, .159), (.555, .154), (.510, .134), (.468, .106), (.436, .080), (.420, .066)], 2); G = np.radians(np.r_[np.arange(0, 181, 20 / 3)]); fenda = lambda g: abs((np.degrees(g) - 20 + 20) % 40 - 20) / 20
def abob(t):
    g = np.arctan2(abs(t.x), t.z); d = fenda(g); r = np.hypot(t.x, t.z) + 1e-6; t.cor(LA); t.cor(LAE, (t.y < .500) & (d < .85) | (t.y < .455)); t.cor(RX, d * np.radians(20) * r < .0042); q = np.minimum(abs(g), abs(g - np.radians(40))); t.cor(TINTA, (q < 1) & (q * r / .0285 + abs(t.y - .613) / .067 < 1)); t.cor(AM, q * r / .0235 + abs(t.y - .613) / .058 < 1); return t.img
molde(m, 'corpo', [[(R * k * np.sin(g) if 0 < g < 3.14 else 0, y, R * k * np.cos(g)) for g in G for k in (.915 + .085 * min(1, fenda(g) * 1.6) ** .6,)] for y, R in AB], abob, 2.2); m.pecas[-1]['espelho'] = True
# ---- pescoco em S, pele inteirica
PE = suave([(.736, -.004, .080, .078), (.785, -.034, .070, .064), (.840, -.050, .062, .056), (.895, -.046, .060, .056), (.950, -.020, .050, .050)], 2); GP = np.array([[(w * np.sin(g) if 0 < g < 3.14 else 0, y - .35 * d * np.cos(g) * .5, z + d * np.cos(g)) for g in np.linspace(0, np.pi, 10)] for y, z, w, d in PE]); q_ = degrau(np.repeat(PE[:, :1], 10, 1), .77, .89)
def pesc(t): g = np.arctan2(abs(t.x), t.z + .040); t.cor(LA); t.cor(LAE, (t.z > -.02) & (t.y > .84)); t.cor(LAE, abs((np.degrees(g) - 20) % 40 - 0) < 2.2); return t.img
couro(m, ['corpo', 'cabeca'], GP, np.stack([1 - q_, q_], -1), pesc, 1.4, (0, .84, -.04))
# ---- cabeca: secoes ao longo do focinho
TOPO = ([-.104, -.085, -.04, 0, .04, .08, .108, .124, .142, .165, .190, .214, .232], [.975, 1.012, 1.043, 1.052, 1.046, 1.022, .986, .946, .912, .892, .887, .892, .892]); FIM = ([-.104, -.08, -.04, 0, .04, .08, .115, .15, .19, .214, .232], [.940, .905, .888, .886, .890, .888, .876, .860, .846, .838, .838])
LARGO = ([-.104, -.085, -.04, 0, .04, .08, .108, .135, .160, .190, .214, .232], [.030, .062, .088, .096, .094, .078, .056, .036, .027, .024, .028, .028]); MEIO = ([-.104, 0, .08, .13, .232], [.960, .965, .945, .895, .866])
def secao(z, k=1., dz=0., n=16):
    t, b, w, c = (float(np.interp(z, *q)) for q in (TOPO, FIM, LARGO, MEIO)); g = np.linspace(0, np.pi, 120); P = np.c_[w * np.sin(g), np.where(g < np.pi / 2, c + (t - c) * np.cos(g), c + (c - b) * np.cos(g))]; return [(x * k, c + (y - c) * k, z + dz) for x, y in rv.Cranio.passo(P, n)]
MASC = [(.196, .902), (.196, .868), (.170, .872), (.150, .858), (.132, .884), (.112, .874), (.094, .902), (.074, .890), (.054, .914), (.034, .902), (.018, .924), (-.022, .914), (-.004, .942), (-.040, .960), (-.006, .972), (-.018, 1.022), (.024, .986), (.044, 1.012), (.064, .988), (.110, 1.02), (.15, .93)]
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(LA); t.cor(LAE, y < .900 - .30 * np.clip(z - .04, 0, 1) * 1.2); g = np.arctan2(a, y - .94); t.cor(LAE, (z < .02) & (abs((np.degrees(g) % 36) - 18) < 1.6)); t.cor(RX, poli(z, y, MASC)); t.cor(LA, (z > .05) & (z < .15) & poli(a, y, [(-.01, .936), (0, .936), (.016, .975), (.026, .962), (.050, 1.03), (-.01, 1.05)])); t.cor(OL, (y > 1.034) & (((g * 4) % 1) > .3) | (y > 1.045))
    t.cor(TINTA, (z > .221) & (np.hypot(t.x, y - .866) < .0185)); return t.img
molde(m, 'cabeca', [[(0, .958, -.108)] * 16] + [secao(z) for z in (-.104, -.092, -.070, -.040, -.005, .030, .060, .085, .104, .118, .132, .148, .168, .190, .208, .220, .232)] + [secao(.232, .62, .001), secao(.232, .52, -.016), [(0, .866, .214)] * 16], cabeca, 3.); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
# talos: dois caracois
for s, k, z in ((-1, 1.08, .020), (1, .86, -.026)):
    Q = suave([(.004, 1.030, 0, .030), (.010, 1.080, 0, .023), (.026, 1.120, 0, .020), (.062, 1.142, 0, .0185), (.100, 1.130, 0, .0165), (.116, 1.098, 0, .0145), (.102, 1.068, 0, .012), (.078, 1.066, 0, .010), (.070, 1.084, 0, .007), (.080, 1.092, 0, 0)], 2); P = np.c_[Q[:, 0] * s * k, 1.03 + (Q[:, 1] - 1.03) * k, np.interp(Q[:, 1], [1.03, 1.09], [0, z]), np.maximum(Q[:, 3], 0) * k]; T = uni(np.gradient(P[:, :3], axis=0)); m.tubo('broto', [(*p[:3], p[3], p[3]) for p in P], oliva, 7, livre=True, tang=T, corte=[uni(np.cross(t, V(0, 0, 1))) for t in T], tampa=False)
# ---- argolas de cana
def anilha(o, P, d, r, n=6):
    """Argola fechada: o corte segue o eixo do aro, sem torcer nem abrir falha."""
    P = np.array(P); T = uni(np.roll(P, -1, 0) - np.roll(P, 1, 0)); P, T = np.vstack([P, P[:1]]), np.vstack([T, T[:1]]); m.tubo(o, [(*p, r, r) for p in P], cana_, n, tuple(d), livre=True, tampa=False, tang=T, corte=uni(np.cross(T, V(*d))), dens=.8)
def argola(o, y, z, rx, rz, r=.0105, cai=0.): anilha(o, [(rx * np.sin(g), y - cai * np.cos(g), z + rz * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 17)[:-1]], (0, 1, cai / rz), r)
argola('corpo', .790, -.036, .076, .071, cai=.014); argola('cabeca', .845, -.050, .068, .063, cai=.012); argola('corpo', .428, 0, .078, .078, .0120)
argola('corpo', .738, 0, .086, .086, .0095)
for g in (0, 38, 78, 125): x = V(.090 * np.sin(np.radians(g)), .738, .090 * np.cos(np.radians(g))); elip(m, 'corpo', x, (.018, .020, .018), oliva, g > 0, 8)
# ---- asas de morcego: raizes na espinha, pano concavo com barra creme
def morcego(o, R, T, alto, esp, r, bola_, n=5, k=4, dens=1.3, cava=.24, frente=0.):
    R, T = [V(*x) for x in R], [V(*x) for x in T]; rib = lambda i, f: R[i] + (T[i] - R[i]) * f + V(0, alto, frente) * np.sin(np.pi * f)
    def pano(t): t.cor(RX); t.cor(RXE, (t.c > .55) & (t.r < .75)); e = t.r > (.70 if o == 'asa' else .80) + (.30 if o == 'asa' else .20) * abs(2 * t.c - 1) ** 1.6; t.cor(CR, e); return t.img
    for i in range(len(R) - 1): chapa(m, o, [[(1 - c) * rib(i, f * s) + c * rib(i + 1, f * s) for c in np.linspace(0, 1, k + 1) for s in (1 - cava * np.sin(np.pi * c),)] for f in np.linspace(0, 1, n + 1)], esp, pano, (.2, 0, 1), True, dens)
    for i in range(len(R)): friso(m, o, [rib(i, f) for f in (0, .33, .66, 1)], r, cana_, True, 6); elip(m, o, T[i], (bola_,) * 3, oliva, n=7)
morcego('asa', [(.052, .890, -.092), (.056, .825, -.100), (.064, .765, -.092), (.105, .690, -.110), (.128, .620, -.095)], [(.200, .972, -.225), (.262, .858, -.262), (.262, .736, -.255), (.220, .632, -.225), (.168, .560, -.160)], .022, .009, .0100, .0165)
m.tubo('ponta', [(.260, .858, -.262, .006, .006), (.264, .858, -.262, .006, .006)], oliva, 5, H, True)      # escondida na bola: o osso existe nas animacoes
morcego('gola', [(.074, .742, .060)] * 4, [(.206, .752, .088), (.216, .700, .110), (.190, .656, .132), (.146, .630, .160)], .014, .008, .0068, .0098, 3, 3, 1.6, .20, .012)
# ---- cauda anelada em caracol
q = [(.000, .440, .070), (.022, .392, .057), (.048, .342, .049), (.058, .290, .046), (.044, .238, .044), (.008, .202, .041), (-.042, .188, .038), (-.092, .198, .034), (-.128, .232, .030), (-.140, .280, .0265), (-.128, .322, .022), (-.096, .338, .0175), (-.064, .322, .0135), (-.062, .290, .010), (-.086, .276, .005)]
C1 = [(x * .92, y, -.05 * min(1, i / 2) - 1.12 * x, r * 1.08) for i, (x, y, r) in enumerate(q)]
def cd(t): t.cor(OL); w = (t.v * 4 + .5) % 1; u = np.minimum(t.u, 1 - t.u); t.cor(RX, u < .30); t.cor(LA, abs(w - .5) / .30 + u / .20 < 1); t.cor(OLE, t.n[..., 1] < -.75); return t.img
rabiola(m, 'cauda', 'corpo', C1, cd, (0, 4, 8), 11, 1., (.77, 0, .63))
m.tubo('corpo', [(0, .445, 0, .078, .078), (.004, .418, -.010, .070, .070), (.014, .392, -.032, .058, .058)], duas(LA, LAE, -.2), 11, tampa=False, livre=True)
P = [V(*w[:3]) for w in C1]; NC = uni(V(.77, 0, .63))
for i in range(1, 14):
    o = 'cauda1' if i < 4 else 'cauda2' if i < 8 else 'cauda3'; d = uni(P[i + 1] - P[i - 1]); u = uni(NC - d * (NC @ d)); v = np.cross(d, u); r = C1[i][3] * 1.06 + .001; anilha(o, [P[i] + (u * np.cos(g) + v * np.sin(g)) * r for g in np.linspace(0, 2 * np.pi, 12)[:-1]], d, .0034 + .038 * C1[i][3], 5)
# ---- folhas de bordo penduradas
u = P[6]; m.osso('fita1', 'cauda2', u - V(0, .040, 0)); elip(m, 'fita1', u - V(0, .046, 0), (.018, .016, .018), oliva, False)
for s, c, e in ((-1, CR, CRE), (1, LA, LAE)):
    b0 = u + V(.026 * s, -.082, .004 * s); friso(m, 'fita1', [u - V(0, .046, 0), b0], .0080, oliva, False, 6); elip(m, 'fita1', b0, (.013, .013, .013), oliva, False, 7); d = uni(V(.22 * s, -1, 0)); la = V(-d[1], d[0], 0)
    for f, l, w in ((0, .108, .030), (.85, .080, .022), (-.85, .080, .022), (1.75, .046, .014), (-1.75, .046, .014)): e_ = d * np.cos(f) + la * np.sin(f); lamina(m, 'fita1', [(*b0, .010), (*(b0 + e_ * l * .52), w), (*(b0 + e_ * l), .002)], .011, (lambda c, e: lambda t: (t.cor(c), t.cor(e, t.c > .62), t.img)[-1])(c, e), (0, 0, 1), .006, False)
src = open(AQUI + '/114_hipomoranga.py', encoding='utf8').read(); exec(compile(src[src.index('gol = lambda z'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO = 18; OC, NO = rv.pousa(m, cabeca, .062, .950, .016); NO = uni(NO * V(1, .4, 1)); pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, .032, .021, GIRO, 'fcc416', '5e2652', '1a0a10', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('hipomoranga', OC, NO, KO, iris=[[255, 226, 70], [252, 196, 22], [214, 134, 8]], longe=4.4); MED['olho'] = rente(m, OC, NO, .032, .021, GIRO, KO, 4, .0030)
CARAS = rv.caras(dict(abre=1.6, bravo=.8, pupila=.42, boca=0, sorriso=0), animado=dict(abre=2.1, pupila=.6), bravo=dict(abre=1.35, bravo=1.05, pupila=.36), assustado=dict(abre=2.6, pupila=.3), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
