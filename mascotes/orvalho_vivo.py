"""Pintura, olho e movimento da familia da Orvalatriz (1021 a 1024): azul de seda com uma sombra, ouro, osso branco de sombra lilas, gotas de orvalho, lingua rosa e olho de iris azul.
Aranha: o Caranguejo de cofre_vivo.py com telhado, lingua em ossos e gotas que balancam."""
from truque_vivo import *
AZ, AZE, AZC, NV, NVE, OU, OUE, OUC, OS, OSE, GO, GOE, GOC, VE, VEE, LI, LIE, LIC, PL_, PLE, PLC, CA, CAE, BOE, NG = map(c1, ('335fe6', '2140ac', '7fbcf8', '22358c', '151f58', 'f6c62c', 'c48818', 'fff2a8', 'f8f8ff', 'b9b6e0', '3cc0fa', '1b82e2', 'e2fbff', 'e22a3c', '9a162a', 'ff979e', 'd9606e', 'ffd0d2', '50b6ff', '2678e8', 'dcf6ff', 'faf5ee', 'd9cfc6', '7c2032', '0c1026'))
OUR2 = c1('ffe078')
AZUL = ((84, 178, 255), (22, 82, 206), (8, 12, 34))
ouro_, osso_, verm_, ling_, navy_, creme_ = liso(OU, OUE, -.25, OUC, .95), liso(OS, OSE, -.12), liso(VE, VEE, -.30), liso(LI, LIE, -.32, LIC, .97), liso(NV, NVE, -.35), liso(CA, c1('d8c49a'), -.3)
def gota_(t):
    """Gota de vidro: miolo claro, meia-lua escura no lado de baixo e um ponto de luz."""
    t.cor(GO); t.cor(GOE, (t.n[..., 0] * .45 - t.n[..., 1] * .75 > .30)); t.cor(GOC, (t.n @ uni(V(-.55, .45, .70)) > .85) | (t.n @ uni(V(-.55, .45, -.70)) > .90)); return t.img
def agulha_(t): s = t.n @ uni(V(.75, -.35, .2)); t.cor(OU); t.cor(OUE, s > .42); t.cor(OUC, t.n @ uni(V(-.6, .2, .75)) > .94); return t.img
def seda_(vincos, forro=(NV, NVE), sombra=-.05, extra=None):
    """Pano da casca_: azul por fora com um vinco escuro em cada costura, azul-noite por dentro."""
    def f(t): fora = t.v < .497; q = abs((t.u * vincos) % 1 - .5); t.cor(AZ); t.cor(AZE, (t.n[..., 1] < sombra) | (q > .475)); extra and extra(t, fora); t.cor(forro[0], ~fora); t.cor(forro[1], ~fora & (q > .40)); return t.img
    return f
def pagode_(n=8, lado=(0, 2, 4, 6)):
    """Telhado: dois tons por agua, flor de lis de ouro nos cantos de `lado` e uma folha clara nos outros."""
    def f(t):
        fora = t.v < .497; v = np.minimum(t.v, 1 - t.v) * 2; c = np.round(t.u * n) % n; x = abs((t.u * n + .5) % 1 - .5); e = np.isin(c, lado); t.cor(AZ); t.cor(AZE, (abs(x - .36) < .012) | (abs(x - .18) < .008) | (v < .16))
        lis = ((x / .12) ** 1.3 + (abs(v - .62) / .20) ** 1.5 < 1) | ((np.hypot((x - .19) / .13, (v - .75) / .11) < 1) & ~(np.hypot((x - .235) / .125, (v - .70) / .11) < 1)); t.cor(OUR2, e & lis & fora)
        t.cor(OUC, ~e & fora & (np.hypot((x - .13) / .085, (v - .80) / .105) < 1) & ~(np.hypot((x - .165) / .085, (v - .77) / .115) < 1)); t.cor(NV, ~fora); t.cor(NVE, ~fora & (x > .40)); return t.img
    return f
def folha_o(chama=True):
    """Placa do corpo: azul de beira dourada com uma chama clara no meio."""
    def f(t):
        fora = t.v < .497; v = np.minimum(t.v, 1 - t.v) * 2; x = abs(t.u - .5) * 2; t.cor(AZ); t.cor(AZE, (x > .5) | (v < .15))
        if chama: t.cor(OUC, (((x / .30) ** 1.2 + (abs(v - .62) / .20) ** 1.4 < 1) & ~((x / .13) ** 1.2 + (abs(v - .66) / .12) ** 1.4 < 1)))
        t.cor(OU, (x > .80) | (v > .95)); t.cor(NV, ~fora); return t.img
    return f
def toldo_(t): x = t.u * 1.; fora = t.v < .497; t.cor(AZC); d = np.minimum(t.u, 1 - t.u); t.cor(AZ, fora & (abs(t.u - .5) < .30) & (abs((t.u * 5) % 1 - .5) < .30)); t.cor(OS, fora & (abs((t.u * 5) % 1 - .5) > .40) & (d > .12)); t.cor(NV, ~fora); return t.img
def pernas_(L, joelho=True): return {**{'osso' + k: (('coxa' + k, 'pe' + k), (.74,), osso_, .7) for k in L}, **{'agulha' + k: u1('pe' + k, agulha_, .8) for k in L}, **({'joelho' + k: u1('coxa' + k, ouro_, .8) for k in L} if joelho else {})}
def cheia(MED, x, y):
    """Iris que toma o olho quase todo: encolhe a medida do jogo no lado (x) e no alto (y)."""
    q = MED['olho']; q[2] = [round(v * x, 5) for v in q[2]]; q[3] = [round(v * y, 5) for v in q[3]]
def caras_o(brabo, abre=1., pup=1., baixo=.35):
    """Olho amendoado: a palpebra de baixo tambem sobe."""
    C = caras_g(brabo, abre, pup)
    for n in ('neutro', 'bravo', 'desconfiado'): C[n]['baixo'] = baixo
    return C
class Aranha(Caranguejo):
    """pe(k, x, y, z) leva uma pata, em metros; ln(a, b, c, y) curva a lingua; T(x, y, z) inclina o telhado."""
    li = ('li1', 'li2')
    def pe(s, k, x=0, y=0, z=0): return {'@' + k: (x, y, z, 0, 1)}
    def ln(s, *g, y=0.): return {o: (x, y, 0) for o, x in zip(s.li, g)}
T_ = lambda x=0, y=0, z=0: {'teto': (x, y, z)}; CB_ = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q_ = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
