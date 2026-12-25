"""Cabeca viva da familia Gambalhote (098 e 101): cranio largo de queixo fino, focinho curto que segura o fosforo, orelha em concha, topete em mechas, mandibula e olho que mexem.
Regua da 098: olho em (.054, .694), queixo em y .611, z = 0 no meio do cranio. Medidas tiradas das vistas de frente e de perfil da ficha."""
import numpy as np
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import molde, poli
from armadura import mecha
from corpos import garras
c1 = lambda h: rampa(h); CR, CRE, GR, GRE, GRC, TINTA, OURO, OUROE, ROSA, ROSAE, BOCA, LING, DENTE, TEAL, TEALE = map(c1, ('fcefd8', 'e2c6a0', '453a42', '332a32', '5e545c', '150e14', 'f0a83c', 'c47c20', 'fa7c70', 'd05a56', '7c2430', 'f08c88', 'fffaf0', '148c90', '0c686e'))
cor = lambda c: lambda t: t.cor(c).img
G = {}

def orelha(m, c, e, R, fora, dentro, som, lados=16, fundo=.30):
    """Concha: disco de beirada grossa com o meio afundado, virado para e."""
    c, e = V(*c), uni(V(*e)); A = [(-.21, 0), (-.20, .30), (-.24, .74), (-.10, .97), (.04, 1.0), (.09, .90), (.02, .76), (-.06, .50), (-fundo * .35, 0)]
    def f(t): t.cor(fora); t.cor(dentro, t.v > .60); t.cor(som, (t.v > .60) & (t.y > c[1] + R * .22 + .35 * (abs(t.x) - c[0]))); return t.img
    m.tubo('orelha', [(*(c + e * R * h), R * r, R * r) for h, r in A], f, lados, (0, 1, 0), True, 1.3, tampa=False); m.pecas[-1]['solido'] = True

def cabeca(m, p, k=1., de=(0, .640, 0), para=(0, .640, 0), miolo=None, aba=None, topete=1.):
    """Entra no lugar de gamba.cabeca_gamba. A cabeca e uma peca separada, encaixada no pescoco da pele."""
    de, para = V(*de), V(*para); q3 = lambda x, y, z: (V(x, y, z) - de) * k + para; L = lambda *P: [(*q3(*q[:3]), *[r * k for r in q[3:]]) for q in P]; Y = lambda y: float(q3(0, y, 0)[1]); Z = lambda z: float(q3(0, 0, z)[2])
    M = lambda c, r, e=2.: rv.massa(tuple(q3(*c)), tuple(x * k for x in r), e); teal = miolo is not None
    K = rv.Cranio([M((0, .664, .062), (.037, .030, .040, .082, .07)), M((0, .694, .012), (.098, .082, .066, .082, .072), 2.3), M((.058, .674, .024), (.043, .044, .033, .046, .055)), M((0, .640, .052), (.029, .022, .040, .040, .05), 1.7)], Y(.664), Y(.643), Z(.054), ceu=.012 * k, solda=7, n=9)
    r = lambda t: (abs(t.x - para[0]) / k, (t.y - para[1]) / k + de[1], (t.z - para[2]) / k + de[2])
    def cara(t):
        a, y, z = r(t); t.cor(CR); capa = (y > np.interp(a, [0, .018, .050, .078, .100], [.716, .732, .747, .734, .690])) | (z < -.022 + .10 * np.clip(.66 - y, 0, .1)); t.cor(CRE, (y < .640) | ((z < .02) & (y < .672))); t.cor(GR, capa); t.cor(GRE, capa & (y < .690))
        f = z > .0; t.cor(GR, f & poli(a, y, [(.021, .686), (.036, .706), (.058, .737), (.074, .735), (.093, .713), (.074, .713), (.052, .707), (.034, .690)]))
        t.cor(BOCA, K.dentro(t) & (z > .061)); t.cor(TINTA, K.dentro(t) & (t.u < K.u + .09) & (z > .058)); t.cor(TINTA, ((t.u < K.u) | (t.z > K.zl - .003 * k)) & (y < .643 + .0042) & (z > .054)); return t.img
    zs = [Z(z) for z in (-.0585, -.052, -.040, -.024, -.006, .012, .028, .0480, .0535, .056, .066, .078, .088)]
    m.osso('queixo', 'cabeca', tuple(q3(0, .650, -.010))); K.molda(m, molde, cara, zs, 2.2); q = m.pecas[-1]; c = q['P'][0].mean(0) - V(0, 0, .002 * k); q['P'] = np.concatenate([np.broadcast_to(c, (1, *q['P'].shape[1:])), q['P']])      # fecha a nuca
    def queixo(t): a, y, z = r(t); t.cor(CR); t.cor(CRE, y < .628); t.cor(BOCA, (t.u < .20) & (t.z < K.zl - .006 * k) & (z > .061)); t.cor(TINTA, (t.u > .20) & (y > .643 - .0032) & (z > .054)); return t.img
    K.mandibula(m, molde, queixo, [Z(z) for z in (.010, .026, .040, .0535, .056, .066, .078, .088)], 1.6, fundo=.012 * k)
    for q in m.pecas[-2:]:                                                 # sorriso de canto: a linha da boca sobe para tras, na propria malha
        P = q['P']; q['P0'] = P; y, z = (P[..., 1] - para[1]) / k + de[1], (P[..., 2] - para[2]) / k; q['P'] = P + (np.exp(-((y - .643) / .017) ** 2) * np.clip((z - .034) / .016, 0, 1) * .020 * np.clip((.104 - z) / .056, 0, 1) ** 1.4 * k)[..., None] * V(0, 1, 0)
    m.tubo('queixo', L((0, .6370, .050, .018, .003), (0, .6400, .070, .018, .004), (0, .6390, .092, .011, .003), (0, .637, .100, 0, 0)), cor(LING), 8, (0, 1, 0))
    garras(m, 'cabeca', [tuple(L((.0300, .652, .076), (.0320, .626, .081)))], .0062 * k, cor(DENTE))
    # fosforo em tres lances, ponta coral
    for z0, z1, r0, r1 in ((.108, .172, .0180, .0150), (.168, .232, .0128, .0108)): m.tubo('cabeca', L((0, .666, z0, r0, r0), (0, .667, z1, r1, r1)), lambda t: (t.cor(OURO), t.cor(OUROE, t.n[..., 1] < -.3), t.img)[-1], 10, (0, 1, 0))
    for z, w in ((.137, .0225), (.177, .0185)): m.tubo('cabeca', L((0, .667, z - .007, w * .88, w * .88), (0, .667, z, w, w), (0, .667, z + .007, w * .88, w * .88)), cor(OURO), 10, (0, 1, 0))
    m.tubo('cabeca', L((0, .667, .224, .011, .011), (0, .667, .240, .0165, .0165), (0, .667, .258, .0125, .0125), (0, .667, .268, 0, 0)), lambda t: (t.cor(ROSA), t.cor(ROSAE, t.n[..., 1] < -.3), t.img)[-1], 10, (0, 1, 0))
    orelha(m, q3(.166, .770, -.022), (.36, .02, 1), .082 * k, GR, TEAL if teal else GRE, TEALE if teal else c1('2a2028'))
    # topete: nasce em V na testa e varre para tras
    mec = lambda t: (t.cor(CR), t.cor(CRE, t.u > .60), t.img)[-1]
    for A, B, C, w, par in (((0, .702, .050), (0, .806, .064), (0, .892, -.052), .036, False), ((0, .770, .040), (0, .832, -.010), (0, .862, -.118), .036, False), ((.020, .730, .044), (.044, .800, .036), (.062, .852, -.044), .027, True), ((.044, .752, .020), (.076, .792, -.020), (.100, .816, -.092), .025, True)):
        A, B, C = (V(*x) for x in L(A, B, C)); mecha(m, 'cabeca', A, A + (B - A) * topete, A + (C - A) * topete, w * k, mec, par, .55, 7, (0, 0, 1) if par else (1, 0, 0))
    G.update(cara=cara, k=k, q3=q3, r=r, K=K); 
    def garganta(t): t.cor(CR, t.eh('corpo') & (abs(t.x) < .046 * k) & (t.n[..., 2] > .30) & (t.y > para[1] - .085)); return t
    p.gomo('corpo', [(*q3(0, .600, -.010), .046 * k, .046 * k), (*q3(0, .650, -.004), .040 * k, .040 * k)], 'cabeca'); return garganta, L

def olhos(m, nome, giro=13, ko=.232, ponto=(.0555, .6945), **neutro):
    """Olho estreito e inclinado, iris dourada; giro em graus, canto de fora para cima."""
    q = G['q3'](*ponto, 0); OL, NO = rv.pousa(m, G['cara'], float(q[0]), float(q[1]), .020 * G['k']); MED = rv.medidas(nome, OL, NO, ko * G['k'], iris=[[255, 206, 84], [236, 154, 36], [150, 84, 18]], longe=4.4); _, _, LA, AL = map(np.array, MED['olho']); g = np.radians(giro)
    MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in ((LA * np.cos(g) + AL * np.sin(g)) / 1.2, AL * np.cos(g) - LA * np.sin(g))]
    N = dict(abre=.74, bravo=.6, pupila=.8, boca=0) | neutro
    return MED, rv.caras(N, feliz=dict(boca=.45), animado=dict(abre=1.35, bravo=.2, boca=.9), bravo=dict(abre=.95, bravo=1.2, boca=.55), triste=dict(abre=1.05, bravo=-.7), assustado=dict(abre=1.75, bravo=-.3, pupila=.55, boca=.7), desconfiado=dict(abre=.55, bravo=.6), piscadinha=dict(abre=1., bravo=.4))
