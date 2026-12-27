"""Pintura, rosto e golpes da familia do Pingo (969 a 972): uma cor e uma sombra por material; corda trancada, borla em gomos, canhao com rebites, remendo costurado e olho ciano aceso no capuz escuro. Nenhum deles tem boca na arte."""
import numpy as np
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from corpos import dois, par
from maka import risco
from voo import anima_voa, poli
from sino import cede
import rosto_vivo as rv
c1 = lambda h: rampa(h); I = np.interp
VM, VME, OU, OUE, OUL, ES, ESE, TI, FU, FUE = map(c1, ('f23c4a', 'ac1f30', 'fab83e', 'b86e2a', 'ffe08a', 'dca068', 'a8693a', '0c0814', '2c1a3c', '1a0e26'))
def duo(c, e, y=-.38, o=.56): return lambda t: (t.cor(c), t.cor(e, (t.n[..., 1] < y) | (getattr(t, 'oc', 0) > o)), t.img)[-1]
our, verm = duo(OU, OUE), duo(VM, VME)
def trama(k, larg=.05):
    """Corda: sombra embaixo e os riscos da torcao; k = voltas ao longo dela (inteiro quando fecha)."""
    def f(t): verm(t); q = (t.v * k + t.u) % 1; t.cor(VME, abs(q - .5) < larg); return t.img
    return f
def borla_(t): verm(t); t.cor(VME, (np.cos(2 * np.pi * 6 * t.u) < -.86) & (t.v > .16) & (t.v < .93)); return t.img
def cano_(reb, n=10, r=4.6, degrau=False):
    v0, H, per = reb
    def f(t):
        our(t); t.cor(OUE, abs(t.v - .33) * H < 1.) if degrau else None; d = np.hypot((((t.u * n) % 1) - .5) * per / n, (t.v - v0) * H); t.cor(OUE, d < r * 1.32); t.cor(OU, d < r); t.cor(OUL, d < r * .45); return t.img
    return f
def fundo_(t): t.cor(FU); t.cor(OUE, t.v < .10); t.cor(FUE, t.v > .52); return t.img
def remenda(t, onde, x, y, rx, ry, n=10, q=4):
    """Remendo pintado na pele com os pontos da costura cruzando a beira."""
    e = (abs(x / rx) ** q + abs(y / ry) ** q) ** (1 / q); g = np.arctan2(y / ry, x / rx) / (2 * np.pi) * n; w = abs((g % 1) - .5) * 2 * np.pi / n * min(rx, ry); t.cor(ES, onde & (e < 1)); t.cor(ESE, onde & (e < 1) & (t.n[..., 1] < -.38)); t.cor(ESE, onde & (e < 1) & (e > .93)); p = onde & (e > .80) & (e < 1.20); t.cor(ESE, p & (w < min(rx, ry) * .115)); t.cor(ES, p & (w < min(rx, ry) * .06))
def retalho_(t): x, y = abs(2 * t.u - 1), abs(2 * t.v - 1); m = np.maximum(x, y); o = np.where(x > y, t.v, t.u); t.cor(ES); t.cor(ESE, (m > .93) | (m > .72) & (abs((o * 4 % 1) - .5) < .09)); return t.img
def faixa_(t, onde, s, s0, s1, g, n=9, r=30.):
    """Faixa costurada em volta de um membro: s ao longo dele (medidas do desenho), g = angulo em voltas."""
    q = onde & (s > s0) & (s < s1); t.cor(ES, q); t.cor(ESE, q & ((s < s0 + 1.2) | (s > s1 - 1.2) | (t.n[..., 1] < -.45))); w = abs(((g * n) % 1) - .5) * 2 * np.pi * r / n
    for b in (s0, s1): t.cor(ESE, onde & (abs(s - b) < 5.5) & (w < 1.7)); t.cor(ES, onde & (abs(s - b) < 4.5) & (w < .8))
def ao_longo(a, Y, z, E0, E1):
    e = uni(V(*E1) - V(*E0)); u = uni(np.cross(e, (0, 0, 1.))); v = np.cross(e, u); d = np.stack([a, Y, z], -1) - V(*E0); return d @ e, np.arctan2(d @ v, d @ u) / (2 * np.pi)
def membrana(c, e): return lambda t: (t.cor(c), t.cor(e, (t.u < .30) | (t.v < .16)), t.img)[-1]
def garra_(t): t.cor(OU); t.cor(OUE, (t.n[..., 1] < -.35) | (t.n[..., 0] < -.72)); return t.img
def olhos(m, A, PL, parte, nome, a, Y, L, H, giro=26, fecha=12, sobe=.0040, ergue=.45, longe=5.4, cores=('12dcee', '0c0814', '0a7c98'), iris=((150, 255, 255), (18, 220, 238), (10, 176, 206)), oval=False, z1=170):
    """Olho ciano aceso rente ao rosto escuro. a, Y = centro no desenho; L, H = meia largura e meia altura."""
    K = A.U; p = lambda *q: tuple(A.p(*q))
    def frente(a, Y): Z = np.linspace(z1, -30, 700); q = np.array([p(a, Y, z) for z in Z]); d = PL[parte].campo(q); return q[np.argmax(d < 0)]
    OC = V(*frente(a, Y)); q = [V(*frente(a + x * L, Y + y * L)) for x, y in ((.7, -.3), (-.7, .3), (0, -.45), (0, .45))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(.8, ergue, 1.2)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q)); print('olho', OC, NO)
    pinta, KO, _ = amendoa(m, 'cabeca', OC + NO * .001, NO, L * K, H * K, giro, *cores, (-.02, .0012, .0022, .0032, .0040), oval); MED = rv.medidas(nome, OC, NO, KO, iris=[list(q) for q in iris], longe=longe); MED['olho'] = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, oval); return pinta, MED
def caras_():
    C = rv.caras(dict(abre=1.8, bravo=.5, pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1., abre=2.), assustado=dict(bravo=0, abre=2.), triste=dict(bravo=.0), animado=dict(bravo=.3), feliz=dict(abre=.95, arco=0, bravo=-.2, baixo=.55), dormindo=dict(abre=.24, arco=0, bravo=0), piscadinha=dict(pisca=.80, arco=0))      # rosto preto: olho fechado sumiria, entao vira fresta acesa
    for c in C.values(): c.update(boca=0, pupila=.10)
    return C
def com(f, **o):
    """Queda com ossos extras que vao ate o giro dado (pano que nao pode entrar no chao)."""
    def g(t): w = np.clip((t - .06) / .34, 0, 1); w = w * w * (3 - 2 * w); return {**f(t), **{k: tuple(w * x for x in v) for k, v in o.items()}}
    return g
def disparo(m, dir1, dir2, mais={}, forca=1.):
    """Golpe da familia: recolhe os canhoes, firma os pes, aponta os dois e leva o coice (o jorro de tinta e efeito do jogo)."""
    def f(Z, pn):
        arma = {**dois(m, (.62, -.45, -.62), (.40, -.55, .30)), **pes((.08, 0, .10, 0), (.10, 0, -.18, 8)), 'baixa': .16, 'leva': -.04, 'tronco': (-8 * forca, 0, 0), 'cabeca': (8, 0, 0), **{k: v[0] for k, v in mais.items()}}
        bate = {**dois(m, dir1, dir2), **pes((.10, 0, .26, 0), (.12, 0, -.28, 14)), 'baixa': .22, 'leva': .07, 'tronco': (15 * forca, 0, 0), 'cabeca': (-12, 0, 0), **{k: v[1] for k, v in mais.items()}}
        coice = {**bate, **dois(m, (dir1[0] + .12, dir1[1] + .10, dir1[2] * .8), (dir2[0], dir2[1] + .22, dir2[2])), 'leva': .0, 'tronco': (-6 * forca, 0, 0), 'cabeca': (4, 0, 0), 'baixa': .18}
        return cena((0, Z), (.24, arma), (.34, {**arma, 'baixa': .22}), (.43, bate, 'bate'), (.50, coice, 'bate'), (.62, {**bate, 'leva': .04}), (.86, {**Z, 'baixa': .10}), (1, Z))
    return f
