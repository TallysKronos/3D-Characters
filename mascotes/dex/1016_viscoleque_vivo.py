"""1016 Viscoleque, adulto: dancarino teatral de goma, com dois leques, pano em pregas, lingua em fita que da a volta no corpo e uma esfera na ponta. Boca aberta em sorriso. Numero provisorio.
O volume mora em viscoleque_corpo.py; cores, olho e pesos da familia em goma_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from goma_vivo import *
from lowpoly import qmul
import viscoleque_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Viscoleque', (1024, 1024), 20000, min_tri=300); c1_, c2_ = mc.P1, mc.P2; HX = uni(V(1, 0, -.5)); NX = uni(V(.5, 0, 1)); MEIO = dict(e=117., d=50.5); AB = np.linspace(-72, 72, 5)
for n_, pai, c in (('quadril', None, (0, 276, 0)), ('cabeca', 'quadril', (0, 238, 0)), ('queixo', 'cabeca', (0, 222, 14)), ('maoe', 'quadril', (-24, 234, 12)), ('maod', 'quadril', (24, 238, -12)), *((f'l{k}{i}', 'mao' + k, c) for k, c in (('e', c1_), ('d', c2_)) for i in range(5)), ('fita1', 'quadril', (0, 244, 0)), ('fita2', 'quadril', (0, 236, 0)), ('saia', 'quadril', (0, 250, 0)), ('rabo1', 'quadril', (26, 300, 4)), ('rabo2', 'rabo1', (6, 362, 18)), ('rabo3', 'rabo2', (-8, 422, 8))): m.osso(n_, pai, p(*c))
def cara_(t):
    a, Y, z = P_(A, t); a = abs(a); t.cor(VL); t.cor(VLE, (t.n[..., 1] < -.45) | (t.eh('talo') & (t.n[..., 0] * np.sign(t.x + 1e-9) > .55)) | (t.eh('aba') & (t.n[..., 1] < -.1))); brilho(t, (0, .72), (.16, .07), 1); t.cor(CO, (z > 0) & (np.hypot((a - 33) / 5.5, (Y - 211) / 4) < 1)); t.cor(BC, t.eh('boca')); t.cor(BCE, t.eh('boca') & (z < 30)); return t.img
def pregas_(corte_=.62, luz_=.90):
    """Pano de goma: fundo das pregas escuro e barra clara, dos dois lados."""
    def f(t): v = 1 - abs(2 * t.v - 1); n = t.n @ uni(V(.46, .15, .89)); n = np.where(t.v > .5, -n, n); t.cor(VL); k = v + .55 * (n - .82); t.cor(VLE, (k < corte_) & (v < luz_)); t.cor(VLF, (k < corte_ * .52) & (v < luz_ * .92)); t.cor(VLC, v > luz_); t.cor(BR, (v > .80) & (v < .88) & (abs((t.u * 8 + .2) % 1 - .5) < .10)); return t.img
    return f
def capa_(t): v = 1 - abs(2 * t.v - 1); n = abs(t.n @ uni(V(.46, .15, .89))); t.cor(VL); t.cor(VLE, (n < .74) & (v < .86)); t.cor(VLC, v > .88); return t.img
def leque_t(n=8):
    """Folha do leque: cor clara, sombra em arcos entre as varas e risco em cada vara."""
    def f(t): v = 1 - abs(2 * t.v - 1); q = abs((t.u * n) % 1 - .5) * 2; t.cor(VL); t.cor(VLC, (v < .50 + .20 * (1 - q * q)) & (v > .06)); t.cor(VLE, (q > .955) & (v < .93)); t.cor(BR, (v > .84) & (v < .95) & (q < .45) & (np.floor(t.u * n) % 3 == 1)); t.cor(MA, v < .05); return t.img
    return f
def fita_(t): t.cor(LR); t.cor(LRE, abs((t.u + .25) % .5 - .25) > .19); return t.img
pele_ = lambda t: (t.cor(VL), t.cor(VLE, (t.n[..., 1] < -.35) | (t.v < .16)), t.cor(VLC, (abs((t.u + .25) % .5 - .25) > .20) & (t.v > .22)), t.img)[-1]
FO = dict(lingua=u1('queixo', lingua_, .8), corpo=u1('rabo1', pele_, 1.), esfera=u1('rabo3', goma_(-.35), 1.), saia=u1('saia', pregas_(), .8), capa=u1('quadril', capa_, .7), capab=u1('quadril', capa_, .6), fita=u1('fita1', fita_, .7), **{'no' + k: u1('mao' + k, goma_(-.3), .8) for k in 'ed'}, **{'pingo' + k: u1('mao' + k, laco_, .7) for k in 'ed'}, **{q + k: u1(f'l{k}2', f_, d) for k in 'ed' for q, f_, d in (('folha', leque_t(), .9), ('vara', vara_, .5), ('guia', vara_, .6), ('bola', bola_, .6))})
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'queixo' if nome == 'queixo' else 'cabeca', dict(cabeca=(cara_, 2.4)), FO)
for k, c in (('e', c1_), ('d', c2_)):
    g = np.radians(MEIO[k]); up = V(0, -1, 0); u = HX * np.cos(g) + up * np.sin(g); v = -HX * np.sin(g) + up * np.cos(g); reparte(m, A, c, u, v, [(x, f'l{k}{i}') for i, x in enumerate(AB)])
em_ = lambda a, z: a * .894 - z * .447                                       # lugar ao longo da diagonal dos bracos
pesa(m, A, 'quadril', ('quadril', 'maoe', 'maod'), lambda a, Y, z: [suave_((-em_(a, z) - 26) / 110) * (1 - .45 * suave_((Y - 200) / 110)), suave_((em_(a, z) - 26) / 110) * (1 - .45 * suave_((Y - 250) / 80))])
pesa(m, A, 'saia', ('saia', 'maoe', 'maod'), lambda a, Y, z: [suave_((-em_(a, z) - 30) / 130) * (1 - .8 * suave_((Y - 220) / 130)), suave_((em_(a, z) - 30) / 130) * (1 - .8 * suave_((Y - 262) / 100))])
q_ = corte(A, 'corpo', (4, 262, 0), (26, 300, 4), (6, 366, 18), (-8, 422, 8)); cadeia(m, 'rabo1', [(q_[0], 'quadril'), (q_[1] + .04, 'rabo1'), (q_[2] + .05, 'rabo2'), (q_[3] + .05, 'rabo3')]); cadeia(m, 'fita1', [(0, 'quadril'), (.09, 'fita1'), (.42, 'fita1'), (.58, 'fita2'), (.91, 'fita2'), (1, 'quadril')])
M = Maquina(m, {}); no = M.no
def LE(e=0., d=None, x=0., ge=0., gd=0.):
    """Leques: 0 = aberto como no desenho, 1 = fechado; x = graus de giro no proprio plano (abanar); ge e gd viram cada folha em pe, para ela encarar quem olha."""
    return {f'l{k}{i}': tuple(float(c) for c in qmul(eixo_((0, -1, 0), g), eixo_(NX, -AB[i] * f * .90 + x * s))) for k, f, s, g in (('e', e, 1, ge), ('d', e if d is None else d, -1, gd)) for i in range(5)}
ME = lambda x=0, y=0, z=0: {'maoe': (x, y, z)}; MD = lambda x=0, y=0, z=0: {'maod': (x, y, z)}; MM = lambda x=0, y=0, z=0: {**ME(x, y, z), **MD(x, -y, -z)}; RB = lambda x=0, z=0: {'rabo1': (x, 0, z), 'rabo2': (-1.4 * x, 0, -1.5 * z), 'rabo3': (x, 0, 1.2 * z)}; FT = lambda x=0, y=0, z=0: {'fita1': (x, y, z), 'fita2': (-.6 * x, y, .8 * z)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; SA_ = lambda x=0, y=0, z=0: {'saia': (x, y, z)}
esp = lambda t: {**no, 'pos': (.02 * S(t, 1, .1), 0, 0), 'salto': .03 + .03 * S(t), **Q(1.5 * S(t, 1, .2), 3 * S(t, 1, .1), 2.5 * S(t)), **CB(-2 * S(t, 1, -.1), 6 * S(t, 1, .3), -2.5 * S(t, 1, .05)), **ME(2 * S(t, 1, -.1), 3 * S(t), 4 * S(t, 1, -.1)), **MD(2 * S(t, 1, .1), 3 * S(t), 4 * S(t, 1, .15)), **LE(.04 + .04 * S(t, 1, .2), None, 4 * S(t, 2, .1)), **FT(3 * S(t, 1, -.2), 5 * S(t, 1, -.1), 3 * S(t, 1, .1)), **SA_(2 * S(t, 1, -.2), -3 * S(t, 1, -.1), 2 * S(t, 1, -.2)), **RB(4 * S(t, 1, -.15), 5 * S(t, 1, -.25))}; Z = esp(0)
def andar(t): s, h = S(t), max(0., S(t, 2)); return {'salto': .10 * h, 'pos': (.05 * s, 0, 0), **Q(7 + 2 * S(t, 2), 9 * s, -5 * s), **CB(-6, -8 * s, 4 * s), **ME(5 * s, 9 * s, 6 * S(t, 1, -.1)), **MD(-5 * s, 9 * s, 6 * S(t, 1, -.1)), **LE(.12 + .10 * s, .12 - .10 * s), **FT(6 * S(t, 2, -.15), 8 * S(t, 1, -.15), 4 * s), **SA_(6 + 4 * S(t, 2, -.15), -7 * S(t, 1, -.12), 3 * s), **RB(9 * S(t, 2, -.2), 8 * S(t, 1, -.2))}      # avanca em passos de danca na ponta da esfera
arma = {'salto': .04, 'pos': (0, 0, -.12), **Q(-9, 36, 0), **CB(4, -30, 0), **ME(0, -12, 12), **MD(0, 12, -14), **LE(1.), **FT(-6, 14, -4), **SA_(-4, -8, 0), **RB(8, 0)}; corta = {'salto': .10, 'pos': (0, 0, .24), **Q(13, -20, 0), **CB(-10, 16, 0), **ME(-6, 14, -10), **MD(-6, -24, 10), **LE(0., None, 0., 0., 20.), **FT(10, -14, 6), **SA_(8, 10, 0), **RB(-14, 0)}      # fecha os leques atras e abre os dois num corte
ataque = cena((0, Z), (.24, arma), (.33, {**arma, **Q(-11, 42, 0)}), (.53, corta), (.63, {**corta, **ME(-4, 20, 8), **MD(-4, -34, -4), **LE(-.03, None, 0., -6., 28.), **Q(12, -13, 0)}), (.82, {'salto': .03, **Q(-3, 4, 0), **CB(3, -4, 0), **LE(.15), **SA_(-3, 5, 0), **RB(5, 0)}), (1, Z))
susto = {'salto': .06, 'pos': (0, 0, -.18), **Q(-15, 9, 7), **CB(-9, -9, 6), **ME(0, 0, -16), **MD(0, 0, 16), **LE(.45), **FT(-12, 8, 0), **SA_(-12, 0, 0), **RB(-16, 6)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {'salto': .02, 'pos': (0, 0, -.12), **Q(8, -5, -5), **CB(8, 5, -4), **MM(0, 0, 10), **LE(.25), **FT(8, -6, 0), **SA_(9, 0, 0), **RB(12, -5)}), (.66, {'salto': .03, 'pos': (0, 0, -.04), **Q(-3, 0, 2), **LE(.1), **SA_(-3, 0, 0), **RB(-5, 0)}), (1, Z))
def vitoria(t): h = max(0., S(t, 2)); g = 360 * float(suave_(np.array(t))); return {'salto': .04 + .26 * h, **Q(0, g, 5 * S(t, 2, .1)), **CB(-7 * h, 0, 5 * S(t)), **ME(0, 0, -14 * S(t, 2, -.1)), **MD(0, 0, 14 * S(t, 2, -.1)), **LE(.10 - .10 * S(t, 2)), **FT(0, -26 * np.sin(np.pi * t), 6 * S(t, 2)), **SA_(0, -18 * np.sin(np.pi * t), 0), **RB(10 * S(t, 2, -.1), 9 * S(t, 2, -.2))}
fim = {**Q(-6, 14, 58), **CB(10, 10, 16), **ME(8, 18, 26), **MD(-4, 0, 18), **LE(.72, .60), **FT(6, 10, -14), **SA_(0, 0, -10), 'rabo1': (0, 0, -26), 'rabo2': (0, 0, -22), 'rabo3': (0, 0, -14)}
queda = cena((0, Z), (.10, susto, 'bate'), (.32, {'salto': .10, **Q(-8, 40, -10), **CB(-10, 0, -6), **MM(0, 0, -18), **LE(.0), **FT(-8, 0, 0), **RB(10, 0)}), (.54, {**fim, **Q(-6, 16, 64)}, 'cai'), (.66, {**fim, 'salto': .02, **Q(-5, 13, 53)}, 'bate'), (.78, fim), (1, fim))
M.faz(dict(espera=3.4, andar=1.2, ataque=1.4, dano=.9, vitoria=1.7, queda=2.2), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: abana o ar para trazer aromas, descreve um arco com a lingua e fecha os leques. reacao (aroma ruim): cruza os leques diante do rosto e afasta o cheiro num golpe curto
aban = lambda s, k=0.: {**CB(-5, 0, 0), **ME(4 * s, 15 + 12 * s, 4 * s), **MD(4 * s, -15 - 12 * s, -4 * s), **LE(k, None, 7 * s), **SA_(3 * s, 0, 0)}
fecha_l = lambda k, y=0: {**Q(2, y, 0), **CB(-7, y, 5), **ME(0, 12, -9), **MD(0, -12, 9), **LE(k), **SA_(2, 0, 0)}
M.gesto('natural', 120, (12, {**aban(-.6), **CB(3, 0, 0)}), (24, aban(1.)), (32, aban(-.5)), (40, aban(1.)), (47, {**aban(0.), **FT(14, -22, 8), **CB(-8, -10, 0)}), (57, {**aban(.2, .35), **FT(-12, 24, -8), **CB(-9, 10, 0)}), (67, {**fecha_l(1.), **FT(-4, 10, -4)}), (70, {**fecha_l(1., 3), **FT(0, 4, 0)}), (73, {**fecha_l(1., 3)}), (88, {**fecha_l(.6), **CB(-2, 0, 2)}), (104, {**CB(2, 0, 0), **ME(0, -5, 3), **MD(0, 5, -3), **LE(-.02), **SA_(-3, 0, 0)}))
cruza = {**Q(-5, 0, 0), **CB(-6, 6, -4), **ME(6, 52, 4), **MD(4, -100, -6), **LE(.12, None, 0., -66., 60.), **FT(-8, -8, 0), **SA_(-4, 0, 0)}; afasta = {**Q(7, 0, 0), **CB(-2, 10, -3), **ME(-8, 8, -4), **MD(-8, -40, 2), **LE(-.02, None, 0., -14., 24.), **FT(8, 6, 0), **SA_(6, 0, 0)}
M.gesto('reacao', 60, (5, {**Q(-4, 0, 0), **CB(-9, 12, -5), **LE(.1)}, 'bate'), (17, {**cruza, **ME(4, 40, 2), **MD(3, -76, -4), **LE(.12, None, 0., -50., 46.)}), (24, cruza), (27, cruza), (30, cruza), (37, afasta, 'bate'), (43, {**afasta, **Q(5, 0, 0), **ME(-5, 2, 0), **MD(-5, -26, 0), **LE(0., None, 0., -6., 14.)}), (53, {**Q(-1, 0, 0), **CB(1, 4, 0), **LE(.04), **SA_(-3, 0, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'viscoleque', 23.5, 195, 18.5, 9, 20, dx=.008, z1=200, sobe=.8, folga=(1.45, 1.4), fecha=10)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(.45, 1.12, 1., boca=dict(feliz=.1, animado=.3, bravo=.2, triste=-.6, assustado=.1, desconfiado=-.6, piscadinha=0, dormindo=-.8, ferido=-.3)), folga=2))
