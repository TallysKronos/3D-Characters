"""049 Azultor com rosto vivo: aguia de mascara escura e olho todo dourado, bico em gancho que abre e 10 caras. O corpo vem de 049_azultor.py com cores chapadas; o original nao muda."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from azul_vivo import *
lente = lambda u: np.clip(1 - abs(u) ** 1.9, 0, 1); A_, B_ = .031, .019; OC, NO = V(.054, .742, .2255), uni(V(.56, .06, .82)); g_ = np.radians(17)
LA = uni(V(NO[2], 0, -NO[0])); AL = np.cross(NO, LA); LA, AL = LA * np.cos(g_) + AL * np.sin(g_), AL * np.cos(g_) - LA * np.sin(g_)
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); t.cor(CS, y < .690 - .25 * (z - .13)); t.cor(AZU, y > .772 + .32 * (a - .03) - .25 * (z - .20)); d = np.stack([a, y, z], -1) - OC; u, v = d @ LA, d @ AL
    t.cor(AZE, (z > .05) & poli(u, v, [(-.075, -.010), (-.035, -.032), (.010, -.030), (.050, -.012), (.125, .045), (.100, .090), (-.075, .080)])); return t.img
def olho(t):
    d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A_, d @ AL / B_; r = np.maximum(abs(v) / np.maximum(lente(u), 1e-3), abs(u)); t.cor(AZE)
    if not rv.LIMPA: t.cor(TINTA); t.cor(OU, r < .88); t.cor(TINTA, np.hypot(u / .2, v / .6) < 1)
    return t.img
def cabeca(m):
    molde(m, 'cabeca', [[(0, .730, .010)] * 11, anel(.030, .785, .665, .062, .728), anel(.060, .806, .650, .083, .724), anel(.095, .826, .645, .094, .722), anel(.130, .838, .645, .097, .722), anel(.165, .834, .648, .090, .724), anel(.195, .820, .655, .077, .726), anel(.225, .800, .664, .060, .726), anel(.250, .776, .676, .042, .726), anel(.262, .755, .695, .022, .726), [(0, .726, .266)] * 11], cara, 3.)
    g = np.linspace(0, 2 * np.pi, 25); g[-1] = 0; P = [[OC + (LA * np.cos(x) * A_ + AL * np.sign(np.sin(x)) * lente(np.cos(x)) * B_) * r + NO * h for x in g] for r, h in ((1., -.020), (1., .003), (.85, .0045), (.45, .006), (0, .0065))]
    m.pecas.append(dict(osso='cabeca', P=np.array(P), n=24, pinta=olho, par=True, dens=4., tampa=False, livre=False, solido=True)); m.placa_olho = m.pecas[-1]; m.osso('queixo', 'cabeca', (0, .695 * 1.12 - .680 * .12, .200 * 1.12 - .10 * .12))
    m.tubo('cabeca', [(0, .732, .235, .033, .042), (0, .742, .270, .032, .040), (0, .734, .302, .028, .035), (0, .710, .325, .021, .026), (0, .676, .337, .012, .016), (0, .630, .337, 0, 0)], lambda t: (t.cor(OU), t.cor(OUE, t.u > .62), t.cor(BOCA, (t.u > .76) & (t.z < .300)), t.img)[-1], 14, (0, 1, 0)); m.tubo('queixo', [(0, .690, .225, .029, .015), (0, .682, .262, .024, .013), (0, .672, .290, .012, .008), (0, .668, .302, 0, 0)], lambda t: (t.cor(OUE), t.cor(LING, t.u < .28), t.img)[-1], 12, (0, 1, 0))
ini = open(DEX + '/049_azultor.py', encoding='utf8').read(); i, j = ini.index('def cara(t):'), ini.index("N0, K, Q ="); velho = ini[i:j]
base, m = corpo('049_azultor', [(velho, 'CABECA(m)\n'), ("aumenta(m, 'cabeca', 1.12, (0, .680, .10));", "aumenta(m, 'cabeca', 1.12, (0, .680, .10)); aumenta(m, 'queixo', 1.12, (0, .680, .10));"), ('dict(cabeca=(1.10, 1., 1.02),', 'dict(cabeca=(1.10, 1., 1.02), queixo=(1.10, 1., 1.02),')], CABECA=cabeca); rv.margem(m)
P_ = m.placa_olho['P']; C_ = P_[-1, 0]; lx, ly = (P_[1, 0] - P_[1, 12]) / 2, (P_[1, 6] - P_[1, 18]) / 2; NF = uni(np.cross(lx, ly)); KO = np.linalg.norm(ly) / .092; s_ = .070 * KO / np.linalg.norm(lx)
MED = rv.medidas('azultor', C_, NF, KO, iris=[[255, 226, 84], [246, 184, 36], [196, 122, 20]], longe=4.4); f5 = lambda v: [round(float(x), 5) for x in v]; MED['olho'][0] = f5(C_ + uni(lx) * .026 * KO / s_ + uni(ly) * .002 * KO); MED['olho'][2:] = [f5(uni(lx) * s_), f5(uni(ly))]
CARAS = rv.caras(dict(abre=1.15, bravo=.6, pupila=.6), animado=dict(abre=1.8, boca=.8, pupila=.75), bravo=dict(abre=1.35, bravo=.9, boca=.6, pupila=.6), assustado=dict(abre=2.4, pupila=.4), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, olho, MED, CARAS))
