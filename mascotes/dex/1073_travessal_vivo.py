"""1073 Travessal, jovem: malabarista de pescoco longo, com um prato girando na ponta de cada asa de porcelana. Orgulhoso: peito aberto e queixo alto. Nome da ficha e numero provisorio.
O volume mora em travessal_corpo.py; cores em louca_vivo.py; movimento em carga.py (o prato gira e fica nivelado; a asa corrige por baixo dele)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from louca_vivo import *
import travessal_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Travessal', (1024, 1024), 26000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 326, -10), 0), ('pesc1', 'quadril', (0, 300, 54), 0), ('pesc2', 'pesc1', (0, 228, 74), 0), ('cabeca', 'pesc2', (0, 162, 68), 0), ('queixo', 'cabeca', (0, 150, 92), 0), ('tufo', 'cabeca', (32, 118, 56), 1), ('asa', 'quadril', (44, 304, 29), 1), ('asa2', 'asa', (140, 244, 3), 1), ('prato', 'asa2', (147, 78, 5), 1), ('folha', 'quadril', (22, 300, -36), 1), ('folha2', 'quadril', (42, 314, -48), 1), ('borla', 'quadril', (41, 312, 112), 1), ('braco', 'quadril', (52, 322, 74), 1), ('antebraco', 'braco', (82, 398, 90), 1), ('mao', 'antebraco', (110, 466, 116), 1), ('coxa', 'quadril', (46, 336, -86), 1), ('canela', 'coxa', (78, 404, -100), 1), ('pe', 'canela', (110, 466, -142), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(CR); t.cor(CRE, s | (Y > 180) & (Y < 196) & (z > 60)); nuca = (Y > 150) & (Y < 300) & (z < 62 + .02 * (Y - 180) - .10 * b); az = nuca | (Y > 306 - 1.0 * b + .55 * (102 - z)) & (Y > 236) | (z < 24) & (Y > 236) | (z < 40) & (Y < 160); t.cor(CO, az); t.cor(COE, az & (s | (Y > 346))); boca_p(t, b, Y, z > 92, mc.BO, 5., z < 126, (2.4, .6)); return t.img
def asa_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n[..., 2] < -.2; t.cor(CR); t.cor(CRE, t.n @ SD > .5); m = petala_((b - 160) / 60, (232 - Y) / 60, 0, 1.0, .12) & (Y < 230)
    for bx, by, g, l in ((164, 212, -30, 42), (170, 184, 28, 36), (166, 184, -34, 36), (162, 156, 22, 32), (160, 156, -30, 32), (152, 132, 4, 30)): m |= petala_((b - bx) / l, (by - Y) / l, g, 1., .22)
    r = np.hypot(b - 160, Y - 228); m |= (r < 15) & (r > 7) & ((b > 158) | (Y < 226)); m |= (b < 132) & (abs(Y - np.interp(b, (40, 78, 112, 138), (300, 291, 271, 243))) < 5.5 + 2.5 * np.sin(b / 7)); i = np.interp(Y, (86, 128, 166, 206, 246), (140, 135, 129, 124, 116)); m |= (Y < 246) & (b < i + 5); azul_(t, m, t.n @ SD > .5); return t.img
folha_t = lambda c: pena_v(CR, CRE, raiz=(CO, COE), ate=c, losango=(.52, .55, .22), cheio=True, cl=CO, sombra=.55)
pe_ = lambda z: pata_v(A, 440, 40, 2, (110, z), redondo=2.); vm_ = u1('borla', ver_, .9)
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'nariz': u1('cabeca', co_, 1.), 'gorro': u1('cabeca', co_, 1.), 'tufoa': u1('tufo', pena_v(CO, COE), 1.), 'tufob': u1('tufo', pena_v(CO, COE), 1.), 'tufoc': u1('tufo', pena_v(COE, COE), 1.), 'asa': (('asa', 'asa2'), (.40,), asa_t, 2.2), 'esporao': u1('asa2', pena_v(CR, CRE), 1.), 'prato': u1('prato', disco_louca(A, (0, 40, 4), (0, 1, 0), 100), 2.4), 'haste': u1('asa2', agulha_, .8), 'folhaa': u1('folha', folha_t(.10), 1.3), 'folhab': u1('folha2', folha_t(.10), 1.3), 'borla': vm_, **{f'{q}{l}': v for l, z, o in (('b', 116, ('braco', 'antebraco', 'mao')), ('t', -142, ('coxa', 'canela', 'pe'))) for q, v in (('pata', (o, (.52, .94), pe_(z), 1.)), ('casco', u1(o[2], pe_(z), 1.)))}, **lacos('quadril', 'lb')}
_dl = disco_louca(A, (150, 40, 4), (0, 1, 0), 100)
def prato_t(t): x = t.x; t.x = abs(x); r = _dl(t); t.x = x; return r
FO['prato'] = u1('prato', prato_t, 2.4)
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.7)), FO); s_ = suave_; lb_ = labio(147, 178, 24, 96, 14.)
def pele(a, Y, z): x, y, c = s_((312 - Y) / 50) * s_((z - 10) / 30), s_((252 - Y) / 44), s_((182 - Y) / 30); q = lb_(a, Y, z) * c; return [x - np.minimum(x, y), np.minimum(x, y) - np.minimum(x, c), np.minimum(x, c) * (1 - q), np.minimum(x, c) * q]
pesap(m, A, PL, 'corpo', ('quadril', 'pesc1', 'pesc2', 'cabeca', 'queixo'), pele)
M = Carga(m, est=.70, nivela={'prato': 1.}, gira={'prato': (1.6, 2.5)}, molas={'tufo': (3.2, .28, 14), 'folha': (2.6, .32, 12), 'folha2': (2.4, .32, 13), 'borla': (1.9, .16, 28)}); no = M.no; L = M.L
AS = lambda x=0, y=0, z=0, c=None: {**lados('asa', (x, y, z)), **lados('asa2', (0, 0, -.7 * z if c is None else c))}
def corrige(t, k=1.): return {'asa_E': (1.5 * k * S(t, 2, .1), 0, 2.2 * k * S(t, 3)), 'asa2_E': (0, 0, -3. * k * S(t, 3, -.07)), 'asa_D': (1.5 * k * S(t, 2, .35), 0, 2.2 * k * S(t, 3, .30)), 'asa2_D': (0, 0, -3. * k * S(t, 3, .23))}      # pequenas correcoes, cada asa no seu tempo
def olha_(t): f = lambda a, b: float(suave_((t - a) / b)); u = f(.12, .06) - f(.48, .06); v = f(.48, .06) - f(.84, .06); return CB(-5 * u - 5 * v, 26 * u - 26 * v, 5 * u - 5 * v)
esp = lambda t: M.soma({**no, **PO(.004 * S(t, 1, .1), -.010 + .005 * S(t, 2), 0), **Q(-1 + .7 * S(t, 2, -.1), 0, .8 * S(t, 1, .1)), **HD(0, .004 * S(t, 2, -.1), 0)}, corrige(t), olha_(t)); Z = esp(0)
def andar(t): return M.soma({**no, **M.marcha(t, .88, .24, .66, 3, 22, 24)}, M.peso(t, .020, .016, 2.4, 1.6, .66), PO(0, -.020), HD(0, .008 * S(t, 2, .2), .014 * S(t, 2, .05)), CB(1.5 * S(t, 2, .2)), corrige(t, 1.3))
arma = {**no, **PO(0, -.055, -.10), **Q(-7), **HD(0, -.02, -.05), **CB(-6), **AS(-10, 0, 9, -6)}; vai = {**no, **PO(0, -.050, .16), **Q(9), **HD(0, -.05, .06), **CB(8), **AS(20, 0, -5, 4), **PE('bE', .03, 0, .46), **PE('bD', .03, 0, .34), **PE('E', 0, 0, -.05, 14)}
ataque = cena((0, Z), (.30, arma), (.41, {**arma, **PO(0, -.062, -.112), **AS(-13, 0, 11, -8), **PE('bE', .03, .16, .14)}), (.52, vai, 'bate'), (.62, {**vai, **PO(0, -.054, .166), **AS(24, 0, -6, 5)}), (.76, {**no, **PO(0, -.03, .07), **Q(-2), **CB(-4), **AS(4, 0, 2), **PE('bE', .03, .14, .26), **PE('bD', .02, 0, .28)}), (.88, {**no, **PO(0, -.018, .02), **PE('bD', .02, .12, .12)}), (1, Z))
bate = {**no, **PO(-.02, -.03, -.11), **Q(-9, 5, 6), **HD(0, -.01, -.05), **CB(-14, 10, 8), **AS(-8, 0, 13, 3), **PE('bE', .05, .20, -.05, -8)}
dano = cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **PO(.02, -.075, -.08), **Q(6, -4, -5), **HD(0, -.03, .02), **CB(11, -8, -6), **AS(8, 0, -9, 10), **PE('bE', .10, 0, -.24), **PE('D', .10, 0, -.10)}), (.62, {**no, **PO(-.006, -.03, -.03), **Q(-1, 0, 2), **AS(-3, 0, 5), **PE('bE', .04, .12, -.10), **PE('D', .05, 0, -.05)}), (.82, {**no, **PO(0, -.018, 0), **PE('D', .02, .10, -.02)}), (1, Z))
def vitoria(t):                                                            # empina o peito e joga os pratos para o alto, uma asa de cada vez
    e = S(t, 1); h = abs(np.sin(2 * np.pi * t)); g = (1 - h) ** 2; a, b = max(0., e), max(0., -e); return M.soma({**no, 'salto': .10 * h, **PO(0, -.06 * g, 0), **P4(.02 * h, 0, 0, 18 * h)}, Q(-7 * h, 0, 4 * e), HD(.02 * e, .02 * h, 0), CB(-12 * h, 14 * e, 6 * e), {'asa_E': (0, 0, 14 * a - 4 * g), 'asa2_E': (0, 0, -8 * a), 'asa_D': (0, 0, -14 * b + 4 * g), 'asa2_D': (0, 0, 8 * b)}, DS('prato_E', 0, .16 * a ** 2, 0), DS('prato_D', 0, .16 * b ** 2, 0))
deita = {**no, '@est': (-.45, 0, 0, 0, 1), **PO(0, -.66 * L, -.02), **Q(4, 0, 3), '@E': (.22, 0, -.10, 0, 1), '@D': (.22, 0, -.10, 0, 1), '@bE': (.26, 0, .34, 0, 1), '@bD': (.26, 0, .34, 0, 1), **HD(.05, -.17, .13), **CB(26, 14, 10), **AS(6, 0, -13, 12)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(.015, -.09, -.07), **Q(6, 0, -6), **HD(0, -.03, 0), **CB(9, 0, -6), **AS(4, 0, 6, -2), **PE('bE', .10, 0, -.12), **PE('D', .10, 0, -.05)}), (.47, {**deita, **PO(0, -.42 * L, -.02), **Q(9, 0, 5), **HD(.02, -.05, .04), **CB(8, 6, 4), **AS(0, 0, 4)}), (.61, {**deita, **PO(0, -.70 * L, -.02), **HD(.04, -.12, .10)}, 'cai'), (.70, {**deita, **PO(0, -.61 * L, -.02), **CB(18, 12, 8), **AS(4, 0, -8, 9)}, 'bate'), (.82, deita, 'cai'), (1, deita))
M.faz(dict(espera=3.2, andar=.88, ataque=1.15, dano=1., vitoria=1.4, queda=2.), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: da impulso aos pratos com os pulsos, olha de um para o outro e corrige a inclinacao. reacao (prato oscilando): crava o olhar num prato e acelera um pulso so
def pulso(c, l, g=9.): e = 1 if l == 'E' else -1; return lambda t: (lambda q: {'asa2_' + l: (g * np.cos(q * 2 * np.pi) * c(t), 0, e * g * np.sin(q * 2 * np.pi) * c(t)), 'asa_' + l: (-.45 * g * np.cos(q * 2 * np.pi) * c(t), 0, -.45 * e * g * np.sin(q * 2 * np.pi) * c(t))})
jan = lambda a, b, r=.08: lambda t: float(suave_((t - a) / r) * suave_((b - t) / r))
def impulso(t): q = 9 * t; return M.soma({}, pulso(jan(.14, .52), 'E')(t)(q), pulso(jan(.30, .68), 'D')(t)(q))
v_ = lambda s: {**CB(-11, 38 * s, 7 * s), **HD(.03 * s, .005, -.01), **Q(-2, 3 * s, -2 * s)}
M.gesto('natural', 96, (10, {**PO(0, -.03), **AS(0, 0, -5, 5)}), (19, {**CB(-9), **AS(0, 0, 4, -4), **PO(0, .004)}), (27, v_(1)), (36, v_(1)), (43, v_(-1)), (52, v_(-1)), (57, {**CB(-12, 0, 0), **Q(-3), **AS(0, 0, 6, -5)}), (62, {**CB(-12), **Q(-3), **AS(0, 0, 6, -5)}), (72, {**Q(0, 0, 3), **CB(-6, 14, 5), **AS(0, 0, 2)}), (82, {**Q(-3), **CB(-13), **HD(0, .012, -.02)}), mais=impulso)
fixa = {**PO(.012, -.035, 0), **Q(-2, 7, -2), **CB(-13, 40, 8), **HD(.025, 0, 0)}; ac = pulso(jan(.24, .78), 'E', 12.)
bamba = lambda t: {'prato_E': (13 * np.sin(2 * np.pi * 5 * t) * np.exp(-((t - .16) / .13) ** 2), 0, 11 * np.cos(2 * np.pi * 5 * t) * np.exp(-((t - .16) / .13) ** 2))}
M.gesto('reacao', 48, (4, {**CB(-9, 30, 4), **Q(-1, 3, 0)}, 'bate'), (12, fixa), (22, fixa), (32, {**fixa, **CB(-13, 38, 5)}), (41, {**CB(-8, 8, 0), **PO(0, .004), **Q(-3)}), mais=lambda t: M.soma(bamba(t), ac(t)(11 * t)))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'travessal', (27, 115, 132), (.40, .16, .90), 15.5, 17, 6, iris=AZUL, volta='f8ead0', w=.54, fecha=6)
print('pescoco: falta', round(M.estica, 4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.15, 1.7, 1.05, 1.), folga=2))
