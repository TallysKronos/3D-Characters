"""Pintura, olho e movimento da familia da Ferruguelra (997 a 1000): ferro laranja com sombra vinho, latao, membrana de azinhavre e olho ciano sem pupila. Nenhum abre a boca na arte.
reparte: pano e nervuras de um leque seguem os raios pelo angulo, para o leque fechar sem rasgar. Passaro: bicho de duas pernas em puas, com os gestos de Quatro."""
from cera_vivo import *
from novelo_vivo import eixo_
from manta_vivo import bate
FE, FEE, FEF, FEL, FV, FVE, FVL, LA_C, LAE, LAL, AZ, AZE, NV, TI, VN = map(c1, ('ff7a22', 'a23a34', '6a2844', 'ffc850', 'ee6228', '8a2f38', 'ff9c58', 'ffc02e', 'c27c14', 'ffe888', '2e9ea2', '1f7480', '30304a', '241626', 'a8303e'))
LUZ = uni(V(-.30, .78, .55))
def metal_f(c, e, l, y=-.28, brilho=.955, reb=None, A=None):
    """Chapa de uma cor com a sombra embaixo e um brilho no alto."""
    def f(t): t.cor(c); t.cor(e, t.n[..., 1] < y); t.cor(l, (t.n @ LUZ > brilho) & (t.v > .10) & (t.v < .90)); reb and pontos(A, reb, t); return t.img
    return f
ferro_, ferrov_, latao_, vinho_, dente_ = metal_f(FE, FEE, FEL), metal_f(FV, FVE, FVL), metal_f(LA_C, LAE, LAL), metal_f(VN, FEF, FV, -.2, 2), metal_f(LA_C, LAE, LAL, -.35, 2)
def listrado_(c, e, l, k=.5, baixo=-.28): return lambda t: (t.cor(c), t.cor(e, (t.n[..., 1] < baixo) | (t.v > 1 - k * .5)), t.cor(l, (t.n @ LUZ > .955) & (t.v > .1) & (t.v < 1 - k * .5)), t.img)[-1]
def garra_f(t): t.cor(LA_C); t.cor(LAE, t.n[..., 1] < -.25); return t.img
CIANO = ((60, 232, 240), (40, 214, 226), (30, 196, 212))
def olho_f(m, A, tag, nome, a, Y, L, H, giro=0, fecha=None, volta='ff7a22', cor='28d6e2', iris=CIANO, solta=(.8, .6, 1.2), sobe=.005, longe=5.4, oval=False, z1=320):
    """Olho de uma cor, sem pupila, rente a peca `tag`; L, H = meias medidas no desenho."""
    K = A.U; pt = lambda a, Y: bate(A, tag, a, Y, z1)[0]; OC = V(*pt(a, Y)); q = [V(*pt(a + x * L, Y + y * H)) for x, y in ((.6, 0), (-.6, 0), (0, -.6), (0, .6))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(*solta)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q)); print('olho', OC.round(3), NO.round(2)); fecha = giro if fecha is None else fecha
    pinta, KO, _ = amendoa(m, 'cabeca', OC + NO * .001, NO, L * K, H * K, giro, cor, volta, '241626', (-.02, .0012, .0022, .0032, .0040), oval); MED = rv.medidas(nome, OC, NO, KO, iris=[list(x) for x in iris], longe=longe); MED['olho'] = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, oval); return pinta, MED
def reparte(m, A, c, u, v, raios):
    """Pesos de um leque: raios = [(graus, osso)] em ordem; graus medidos de u para v, em volta de c. Cada ponto segue os dois raios vizinhos."""
    nm = [o[0] for o in m.ossos]; g = np.array([r[0] for r in raios], float); k = np.array([nm.index(r[1] if r[1] in nm else r[1] + '_E') for r in raios]); base = {r[1] for r in raios}; c, u, v = A.p(*c), V(*u) * [1, -1, 1], V(*v) * [1, -1, 1]
    for q in m.pecas:
        if q.get('osso') not in base or 'carta' not in q: continue
        P = q['carta'] - c; w = np.degrees(np.arctan2(P @ v, P @ u)); x = np.interp(w, g, np.arange(len(g))); i = np.clip(x.astype(int), 0, len(g) - 2); f = x - i; q['J'] = np.stack([k[i], k[i + 1], k[i] * 0], -1); q['W'] = np.stack([1 - f, f, f * 0], -1).round(3)
def espelha(o, q): return {o + '_E': q, o + '_D': (q[0], -q[1], -q[2], q[3])}
def caras_f(brabo=.5, abre=1.8, dorme=.3): return caras_c(brabo, abre, -.5, .02, dorme)
class Passaro(Quatro):
    def __init__(s, m, mexe={}):
        s.m, s.mexe, s.pn, s.extra = m, {}, Pernas(m), {}; s.no = {'@E': (0, 0, 0, 0, 1), '@D': (0, 0, 0, 0, 1)}
        for o, v in mexe.items(): s.mexe.update({o: v} if o in [q[0] for q in m.ossos] else lados(o, v))
    def faz(s, dur, **c):
        nm = [o[0] for o in s.m.ossos]; s.esp, s.d = c['espera'], dur['espera']
        for n in ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda'): s.m.anim(n, dur[n], lambda t, f=c[n]: {o: v for o, v in s.pn.resolve(dict(f(t))).items() if o in nm or o in ('pos', 'salto')})
from anima import Pernas
