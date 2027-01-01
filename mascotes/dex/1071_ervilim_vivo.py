"""1071 Ervilim, bebe: ervilha espantada que mora numa cumbuca de porcelana e espia por baixo da tampa. Nome da ficha e numero provisorio.
O volume mora em ervilim_corpo.py; cores em louca_vivo.py; movimento em carga.py (dois pes curtos em bamboleio; a tampa bate na dobradica com atraso)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from louca_vivo import *
from ave import pisa
import ervilim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Ervilim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 430, 0), 0), ('cabeca', 'quadril', (0, 300, 30), 0), ('tampa', 'quadril', mc.PD, 0), ('coxaf', 'quadril', (82, 420, 18), 1), ('pef', 'coxaf', (110, 456, 14), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def ervilha_t(t): b = t.n @ SD; t.cor(VD); t.cor(VDE, b > .34); t.cor(VDC, (np.hypot(t.x / K / 24, (t.y / K - 356) / 8) < 1) & (t.z > 0)); return t.img
def pote_t(t):
    a, Y, z = P_(A, t); r = np.hypot(a, z); g = np.arctan2(a, z); d = (t.n[..., 0] * a + t.n[..., 2] * z) < -.12 * r; b = (t.n @ SD > .52); t.cor(BL); t.cor(BLE, b); m = (Y > 243) & (Y < 249); u = np.pi / 2
    x = (((g - np.pi / 4) / u + .5) % 1 - .5) * u * r / 100; m |= flor(x, (400 - Y) / 112); x2 = ((g / u + .5) % 1 - .5) * u * r; m |= abs(Y - 412 - 5 * np.sin(x2 / 8)) < 3; azul_(t, m, b); t.cor(NV, d); t.cor(NVE, d & (Y > 262)); return t.img
_n = uni(V(*mc.NT) * [1, -1, 1]); _e = uni(V(-.7071, 0, .7071)); _f = np.cross(_n, _e); _c = V(*A.p(*mc.TC))
def tampa_t(t):
    d = (np.stack([t.x, t.y, t.z], -1) - _c) / K; x, y, h = d @ _e, d @ _f, t.n @ _n; q, g = np.hypot(x, y), np.arctan2(y, x); b = t.n @ SD > .45; t.cor(BL); t.cor(BLE, b); u = np.pi / 2; w = ((g / u + .5) % 1 - .5) * u; m = flor(w * np.maximum(q, 40) / 84, (182 - q) / 96, False) | (np.hypot(x, y) < 26) & (np.hypot(x, y) > 14)
    azul_(t, m & (q < 186), b); zig = lambda s: 7 * abs(((s / 34) % 1) * 2 - 1) - 3; t.cor(TT, (abs(x - 62 - zig(y)) < 1.7) & (y > 92) | (abs(x + 88 - zig(y + 9)) < 1.7) & (y < -70) & (h > 0)); t.cor(CR, (q > 187) & (h < .55)); t.cor(CRE, (q > 187) & (h < -.2)); t.cor(NV, (h < -.05) & (q < 186)); return t.img
def pe_t(t): a, Y, z = P_(A, t); b = t.n @ SD > .30; t.cor(NV); t.cor(NVE, b); u = (z > 56 - .004 * (abs(a) - 114) ** 2) & (Y > 444); t.cor(CR, u); t.cor(CRE, u & b); t.cor(TT, u & (abs(abs(a) - 114) < 1.6)); return t.img
FO = {'pote': u1('quadril', pote_t, 2.2), 'tampa': u1('tampa', tampa_t, 2.2), 'lasca': u1('quadril', cr_, 1.), 'perna': u1('coxaf', liso(NV, NVE, -.2), .7), 'pe': u1('pef', pe_t, 1.6)}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(ervilha_t, 1.7)), FO)
M = Carga(m, pernas={'f_E': ('coxaf_E', [], 'pef_E', []), 'f_D': ('coxaf_D', [], 'pef_D', [])}); no = M.no
TP = lambda g: {'tampa': eixo_q((-.7071, 0, .7071), g)}; ER = lambda y=0, x=0, z=0: DS('cabeca', x, y, z); PF = lambda k, x=0, y=0, z=0, g=0: {'@f_' + k: (x, y, z, g, 1)}; PP = lambda x=0, y=0, z=0, g=0: {**PF('E', x, y, z, g), **PF('D', -x, y, z, g)}
def olha_(t): f = lambda a, b: float(suave_((t - a) / b)); u = f(.16, .05) - f(.50, .05); v = f(.50, .05) - f(.84, .05); return CB(0, 24 * u - 24 * v, 0)
esp = lambda t: M.soma({**no, **PO(.003 * S(t, 1, .1), .002 * S(t, 2), 0), **Q(.6 * S(t, 2, -.1), 0, 1.4 * S(t, 1, .1)), **TP(2.2 * S(t, 2, -.16)), **ER(.006 * S(t, 2, -.06))}, olha_(t)); Z = esp(0)
def andar(t):
    f = lambda q: (*pisa(q, .110, .046, .60, 2, 3, 14), 1); return M.soma({**no, '@f_E': f(t), '@f_D': f(t + .5)}, M.corpo(t, .010, .018, 6.5, 7., .60), PO(0, .016), TP(5 + 5 * S(t, 2, -.30)), ER(.008 * S(t, 2, -.18)), CB(0, -5 * np.sin(2 * np.pi * (t - .34)), 0))
arma = {**no, **PO(0, -.010, -.070), **Q(-16), **TP(-24), **ER(-.075)}; vai = {**no, **PO(0, .012, .150), **Q(26), **TP(20), **ER(.055, 0, .02), **PF('E', 0, 0, .12), **PF('D', 0, .012, .03, 10)}
ataque = cena((0, Z), (.26, arma), (.38, {**arma, **Q(-19), **TP(-27), **ER(-.085)}), (.50, vai, 'bate'), (.60, {**vai, **Q(22), **TP(-14), **ER(.01)}), (.72, {**no, **PO(0, .004, .09), **Q(-6), **TP(9), **PF('E', 0, 0, .12), **PF('D', 0, .035, .10)}), (.86, {**no, **PO(0, 0, .03), **Q(3), **TP(-4), **PF('E', 0, .026, .05), **PF('D', 0, 0, .04)}), (1, Z))
bate = {**no, **PO(-.01, .01, -.08), **Q(-21, 8, 8), **TP(24), **ER(.03), **PF('E', 0, .042, .02, -12), **PF('D', 0, 0, -.03)}
dano = cena((0, Z), (.17, bate, 'bate'), (.32, {**no, **PO(.01, 0, -.075), **Q(8, -5, -9), **TP(-29), **ER(-.10), **PF('E', 0, 0, -.06), **PF('D', 0, .02, -.05, 8)}, 'cai'), (.56, {**no, **PO(0, 0, -.04), **Q(-3, 0, 4), **TP(-27), **ER(-.095), **PF('E', 0, 0, -.05), **PF('D', 0, 0, -.04)}), (.80, {**no, **PO(0, 0, -.015), **TP(4), **ER(.012), **PF('E', 0, .016, -.02), **PF('D', 0, 0, -.02)}), (1, Z))
def vitoria(t): h = abs(np.sin(2 * np.pi * t)); g = 1 - h; return M.soma({**no, 'salto': .13 * h ** 1.1, **PO(0, -.012 * g ** 2, 0), **PP(.01 * h, 0, -.01 * h, 20 * h)}, Q(-4 * h + 4 * g ** 2, 0, 8 * S(t, 1)), TP(-10 + 30 * np.clip(h + .5 * np.sin(4 * np.pi * t - 1.9), 0, 1.2)), ER(.045 * h - .02 * g ** 2), CB(-6 * h, 14 * S(t, 1, -.1), 0))
fim = {**no, **PO(.02, 0, 0), **Q(4, 0, 78), **TP(-20), **ER(-.035), '@f_E': (0, 0, 0, 0, 0), '@f_D': (0, 0, 0, 0, 0), **CB(10, 0, -14)}
queda = cena((0, Z), (.13, bate, 'bate'), (.28, {**no, **PO(.012, 0, -.06), **Q(9, 0, -12), **TP(-18), **PF('E', 0, 0, -.05), **PF('D', 0, .03, -.02, 6)}), (.40, {**no, **PO(-.01, 0, -.04), **Q(-4, 0, 14), **TP(10), **PF('E', 0, 0, -.04), **PF('D', 0, .02, -.03)}), (.57, {**fim, **Q(4, 0, 86), **TP(6)}, 'cai'), (.67, {**fim, **Q(4, 0, 69), **TP(-24)}, 'bate'), (.77, {**fim, **Q(4, 0, 81), **TP(-14)}, 'cai'), (.88, fim), (1, fim))
M.faz(dict(espera=2.8, andar=.60, ataque=1.1, dano=1., vitoria=1.25, queda=1.8), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: levanta a tampa com a testa, espia e segura a louca antes de fechar. reacao (tilintar): deixa so uma fresta e olha de um lado para o outro
sobe = lambda y=0: {**ER(.062), **TP(19), **CB(-7, y), **PO(0, .004)}
M.gesto('natural', 72, (7, {**ER(-.055), **TP(-20), **PO(0, -.008)}), (14, {**ER(-.075), **TP(-25), **PO(0, -.010)}), (22, {**ER(.050), **TP(16), **CB(-9), **PO(0, .004)}, 'bate'), (28, sobe(0)), (32, sobe(30)), (37, sobe(30)), (40, sobe(-28)), (46, sobe(-28)), (51, {**ER(.02), **TP(-6), **Q(0, 0, 3)}), (55, {**ER(-.03), **TP(-23), **Q(2)}, 'cai'), (59, {**ER(-.03), **TP(-17)}, 'bate'), (63, {**ER(-.01), **TP(-9)}))
fresta = lambda y=0: {**ER(-.068), **TP(-17), **CB(0, y), **PO(0, -.012)}
M.gesto('reacao', 36, (4, {**ER(.03), **TP(9), **CB(-5, 10), **PO(0, .006)}, 'bate'), (9, {**fresta(), **TP(-23)}, 'cai'), (13, fresta(34)), (18, fresta(34)), (22, fresta(-34)), (27, fresta(-34)), (32, {**ER(-.02), **TP(-6)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'ervilim', (47, 190, 124), (.26, .16, .95), 31, 34, 0, iris=AZUL, volta='78c422', w=.42, olhar=(-.24, .04), fecha=0)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(-.25, 1.85, 1.1, 0.), folga=2))
