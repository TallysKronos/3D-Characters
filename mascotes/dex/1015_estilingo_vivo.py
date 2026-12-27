"""1015 Estilingo, jovem: espirito de goma que se ergue em S de uma poca, com bracos de membrana e duas varas de laco nas maos. Boca aberta de desafio. Numero provisorio.
O volume mora em estilingo_corpo.py; cores, olho e pesos da familia em goma_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from goma_vivo import *
import estilingo_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Estilingo', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 536, 0), 0), ('esp1', 'quadril', (46, 484, -46), 0), ('esp2', 'esp1', (-56, 412, 56), 0), ('tronco', 'esp2', (0, 346, 0), 0), ('cabeca', 'tronco', (0, 300, 0), 0), ('queixo', 'cabeca', (0, 288, 30), 0), ('pinha', 'cabeca', (0, 156, 34), 0), ('braco', 'tronco', (34, 300, -12), 1), ('mao', 'braco', (174, 268, -12), 1), ('laco', 'mao', (190, 80, -10), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def cara_(t):
    a, Y, z = P_(A, t); a = abs(a); t.cor(VL); t.cor(VLE, t.n[..., 1] < -.62 + .5 * suave_(-z / 90)); t.cor(VLC, (z > 40) & (Y > 236 + .10 * a) & (Y < 300) & (a < 74) & (t.n[..., 1] > -.62)); brilho(t, (.24, .80), (.20, .08), 1); brilho(t, (.10, .74), (.20, .09), -1); t.cor(CO, (z > 0) & (np.hypot((a - 66) / 10, (Y - 256) / 7) < 1)); t.cor(BC, t.eh('boca')); t.cor(BCE, t.eh('boca') & (z < 74)); return t.img
def pele_(t): t.cor(VL); t.cor(VLE, t.n[..., 1] < -.12); t.cor(BR, (t.n @ LUZ > .975) & (t.v > .2)); return t.img
def asa_(t):
    """Membrana: raios de sombra que saem da mao para o corpo."""
    a, Y, z = P_(A, t); a = abs(a); g = np.degrees(np.arctan2(Y - 92, 196 - a)); r = np.hypot(Y - 92, 196 - a); t.cor(VL); t.cor(VLE, (r > 46) & (((abs(g - 52) < 9 * np.clip((r - 40) / 90, 0, 1)) | (abs(g - 78) < 5.5 * np.clip((r - 40) / 90, 0, 1)) | (abs(g - 118) < 11 * np.clip((r - 50) / 70, 0, 1))))); t.cor(VLE, a < 74); t.cor(VLC, abs(((t.u + .125) % .5) - .125) < .018); return t.img
def asab_(t): a, Y, z = P_(A, t); a = abs(a); t.cor(VL); t.cor(VLE, Y < 330 - .10 * a + 16 * np.sin(a / 22.)); return t.img
FO = dict(lingua=u1('queixo', lingua_, 1.), corpo=u1('esp1', pele_, 1.), base=u1('quadril', goma_(-.2), .8), basel=u1('quadril', goma_(-.2), .7), asa=(('tronco', 'braco', 'mao'), (.22, .72), asa_, 1.), asab=(('tronco', 'braco', 'mao'), (.40, .92), asab_, .9), braco=(('tronco', 'braco', 'mao'), (.12, .90), goma_(-.3), .7), mao=u1('mao', goma_(-.35), .9), haste=u1('mao', vara_, .7), laco=u1('laco', laco_, .8), lacon=u1('laco', laco_, .5))
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'queixo' if nome == 'queixo' else 'pinha' if nome == 'pinha' and q[1] < 152 else 'cabeca', dict(cabeca=(cara_, 1.8)), FO)
q_ = corte(A, 'corpo', (0, 330, 0), (-56, 408, 60), (0, 440, 0), (58, 464, -58), (10, 505, -10)); print('corpo', q_); cadeia(m, 'esp1', [(q_[0], 'tronco'), ((q_[1] + q_[2]) / 2, 'esp2'), (q_[3], 'esp1'), (q_[4], 'quadril')])
M = Maquina(m, {}); no = M.no; BR_ = lambda x=0, y=0, z=0: par_('braco', x, y, z); MA_ = lambda x=0, y=0, z=0, s=(0, 0, 0): {**par_('mao', x, y, z), **dpar('mao', *s)}; LC = lambda z=0, x=0: par_('laco', x, 0, z)
EX = lambda y=0., z=0., x=0, r=0: {**D_('esp1', 0, y * .3, z * .3), **D_('esp2', 0, y * .35, z * .35), **D_('tronco', 0, y * .35, z * .35), 'esp1': (x * .3, 0, r * .3), 'esp2': (x * .35, 0, r * .35), 'tronco': (x * .35, 0, r * .35)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}
esp = lambda t: {**no, **EX(.022 * S(t), .012 * S(t, 1, .2), 3 * S(t, 1, .1), 4 * S(t, 1, .25)), **CB(-2 * S(t, 1, -.1), 5 * S(t, 1, .3), -2 * S(t, 1, .2)), 'pinha': (6 * S(t, 1, -.2), 0, 6 * S(t, 1, .05)), **BR_(0, 0, 3 * S(t, 1, -.1)), **MA_(2 * S(t, 1, .1), 0, -2 * S(t, 1, -.2)), **LC(5 * S(t, 1, -.3))}; Z = esp(0)
def andar(t):                                                              # desliza a poca como lesma: o S comprime e estica
    s, h = S(t), max(0., S(t)); return {'salto': .02 * h, 'pos': (0, 0, .05 * S(t, 1, .25)), **EX(.07 * s, .10 * S(t, 1, -.12), 8 * S(t, 1, .2), 5 * S(t, 1, .4)), **CB(-6 * S(t, 1, .1), 0, -4 * S(t, 1, .3)), 'pinha': (14 * S(t, 1, -.2), 0, 0), **BR_(7 * S(t, 1, -.1), 0, 6 * s), **MA_(-6 * S(t, 1, -.1), 0, -4 * s), **LC(8 * S(t, 1, -.25))}
puxa = {**EX(-.08, -.14, -16), **CB(12, 0, 0), 'pinha': (-12, 0, 0), **BR_(-6, 26, 4), **MA_(-8, 0, -6, (.10, 0, -.08)), **LC(-12)}; solta = {'pos': (0, 0, .06), **EX(.10, .50, 20), **CB(-13, 0, 0), 'pinha': (18, 0, 0), **BR_(0, 24, 10), **MA_(-14, 0, 6, (.08, .03, -.05)), **LC(20)}      # estilingue: os bracos ficam para tras e a cabeca dispara
ataque = cena((0, Z), (.30, puxa), (.40, {**puxa, **EX(-.10, -.17, -19)}), (.58, solta), (.67, {**solta, **EX(.08, .40, 17), **BR_(0, 8, 4)}), (.82, {**EX(.02, -.05, -7), **CB(4), **BR_(0, 8, -4), **LC(-8)}), (1, Z))
susto = {'pos': (0, 0, -.05), **EX(-.05, -.16, -20, 7), **CB(-12, 9, 6), 'pinha': (-20, 0, 0), **BR_(12, -10, 12), **MA_(-10, 0, 8), **LC(18)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {**EX(-.03, .05, 11, -5), **CB(8, -5, -4), 'pinha': (14, 0, 0), **BR_(-6, 6, -8), **LC(-10)}), (.66, {**EX(.01, -.02, -4, 2), **CB(-3), 'pinha': (-6, 0, 0), **BR_(2, 0, 3)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .16 * h, **EX(.12 * h - .10 * g, 0, -6 * h, 10 * S(t)), **CB(-8 * h, 0, -6 * S(t, 1, .1)), 'pinha': (0, 0, 16 * S(t, 2, -.1)), **BR_(0, 0, 14 * h - 10 * g), **MA_(0, 0, 10 * S(t, 2, -.1)), **LC(16 * S(t, 2, -.2))}
fim = {**EX(-.36, .06, 16, 22), **CB(16, 10, 14), 'pinha': (18, 0, 10), 'braco_E': (0, 0, -30), 'braco_D': (0, 0, 14), 'mao_E': (0, 0, -20), 'mao_D': (0, 0, 24), **LC(-14)}
queda = cena((0, Z), (.12, susto, 'bate'), (.34, {**EX(.07, 0, -5, -8), **CB(-8, 0, -6), 'pinha': (-10, 0, 0), **BR_(0, 0, 14), **LC(14)}), (.54, {**fim, **EX(-.40, .07, 18, 25)}, 'cai'), (.66, {**fim, **EX(-.32, .05, 13, 19)}, 'bate'), (.77, fim), (1, fim))
M.faz(dict(espera=2.8, andar=1., ataque=1.3, dano=.8, vitoria=1.3, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: puxa os dois lados como estilingue, testa a tensao e volta em tres oscilacoes menores. reacao (rival a vista): estica os bracos para parecer maior sem soltar a base
tenso = lambda k: {**EX(-.05 * k, .09 * k, 9 * k), **CB(-6 * k), 'pinha': (10 * k, 0, 0), **BR_(4 * k, 20 * k, -4 * k), **MA_(-12 * k, 0, -4 * k, (.13 * k, 0, -.12 * k)), **LC(-12 * k)}
M.gesto('natural', 96, (10, tenso(-.25)), (19, tenso(.35)), (38, tenso(.8)), (54, tenso(1.)), (57, {**tenso(1.05), **CB(-7, 6, 0)}), (60, {**tenso(1.05), **CB(-7, -6, 0)}), (67, tenso(-.55)), (74, tenso(.36)), (81, tenso(-.22)), (88, tenso(.10)))
alto = {**EX(.13, .03, -4), **CB(-4), 'pinha': (-8, 0, 0), **BR_(0, 0, 13), **MA_(0, 0, -9, (.12, .09, 0)), **LC(10)}
M.gesto('reacao', 48, (4, {**EX(-.05, 0, 4), **CB(3, 10)}, 'bate'), (13, {**alto, **EX(.09, .03, -3)}), (22, alto), (29, {**alto, **EX(.14, .06, 2, 5), **CB(4, 0, -4)}), (36, {**alto, **EX(.12, .03, -2, -5), **CB(0, 0, 4)}), (43, {**EX(-.02, 0, 2), **BR_(0, 0, -4), **LC(-6)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'estilingo', 41, 231, 31, 20, 18, dx=.012, fecha=9, z1=300)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(.65, 1.1, 1., boca=dict(feliz=-.2, animado=.2, bravo=.3, triste=-.6, assustado=.1, desconfiado=-.7, piscadinha=-.2, dormindo=-.8, ferido=-.3)), folga=2))
