"""997 Fagulha, bebe: porca sextavada de ferro com um furo de rosca em cada lado, cara escura no meio e uma broca no lugar do bico; anda em quatro puas curtas. Obstinado. Sem boca. Numero provisorio.
O volume mora em fagulha_corpo.py; cores, olho e gestos da familia em ferro_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from ferro_vivo import *
import fagulha_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Fagulha', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 332, 0), 0), ('cabeca', 'quadril', (0, 330, 0), 0), ('bico', 'cabeca', (0, 214, 130), 0), ('coxaf', 'cabeca', (96, 338, 78), 1), ('pef', 'coxaf', (134, 410, 107), 1), ('coxat', 'cabeca', (96, 338, -64), 1), ('pet', 'coxat', (134, 410, -100), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def porca_(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; x = abs(a); zf, zt = np.interp(Y, [38, 190, 360], [92, 106, 114]), np.interp(Y, [38, 190, 360], [-90, -113, -97]); F, T = z > zf - 13, z < zt + 13; f = uni(V(83, 152)); s = (x - 88) * f[0] + (Y - 38) * f[1]; h = -((x - 88) * f[1] - (Y - 38) * f[0]); topo = Y < 40; lado = ~F & ~T
    t.cor(FE); t.cor(FEE, lado & (Y > 190)); t.cor(FEF, lado & (Y > 356)); t.cor(FEL, (F & (z < zf - 1.5) & (Y < 190)) | (lado & (z > zf - 20) & (Y < 188) & (Y > 40))); t.cor(FEE, F & (z < zf - 1.5) & (Y >= 190)); q = F & (z >= zf - 1.5); t.cor(FEL, q & (Y < 58) & (Y > 52)); t.cor(FEE, q & (x < 60) & (x < (344 - Y) * .55) & (Y > 268) & (Y < 344))
    t.cor(c1('c24c30'), T); t.cor(FEE, T & (Y > 190)); w = np.interp(Y, [38, 190, 360], [88, 171, 86]); t.cor(FE, T & (Y < 190) & ((x > w - 13) | (Y < 52))); t.cor(FEF, T & (Y > 190) & (x > w - 9)); t.cor(AZ, T & (a < -40) & (a > -40 - (Y - 38) * .55 - 26) & (Y < 150) & (a < -78 - (Y - 60) * .34))
    r = np.hypot(s - .49 * 173, z + 5); furo = lado & (r < 57) & (h > 1.2); t.cor(AZ, lado & ~furo & (Y < 186) & (s > 100) & (r < 78 + 5 * np.sin(z * .21)) & (abs(z + 5) < 60)); t.cor(FEL, lado & ~furo & (r < 61) & (s > 86)); t.cor(c1('4a2640'), furo); t.cor(c1('7a4460'), furo & ((h % 13) < 5.5) & (h < 43)); t.cor(c1('5c3050'), furo & (h > 42) & (z + s * .4 < 26)); t.cor(TI, furo & (h > 42) & (abs(((r + s * .3) % 17) - 8) < 1.6))
    e = np.hypot((Y - 254) * 1.13, z + 6); g = np.degrees(np.arctan2(Y - 254, z + 6)); t.cor(AZE, lado & (Y > 190) & (e < 54) & (e > 27) & (abs(((g - 38 + 90) % 180) - 90) > 9))
    for b, y, w, i in ((-72, 84, 5, .6), (70, 98, 5, -.5), (-126, 162, 3.4, .4), (128, 204, 4, -.5), (-78, 298, 4.4, .6), (92, 296, 3.4, .3), (-104, 258, 3, .5)): u = (a - b) + (Y - y) * i; t.cor(FEE, q & (abs(u) / w + abs(Y - y) / (w * 1.9) < 1))
    for b, y, w in ((-82, 212, 13), (68, 292, 14), (-14, 122, 9)): t.cor(FE if y > 190 else FEE, T & (abs((a - b) + (Y - y) * .7) / w + abs(Y - y) / (w * .9) < 1))
    return t.img
def broca_(t): t.cor(FE); t.cor(FEE, t.n[..., 1] < -.30); t.cor(FEL, (abs((t.u + .5) % 1 - .5) < .075) & (t.v > .03)); t.cor(FEL, (t.v > .93) & (t.n[..., 1] > -.3)); return t.img
FO = dict(porca=u1('cabeca', porca_, 1.7), domo=u1('cabeca', lambda t: (t.cor(c1('3c2638')), t.cor(TI, (t.n[..., 1] < -.35) | (t.v < .10)), t.img)[-1], 1.1), colar=u1('bico', ferro_, 1.), bico=u1('bico', broca_, 1.3), pernaf=(('coxaf', 'pef'), (.52,), metal_f(FE, FEE, FEL, -.1, .93), 1.), pernat=(('coxat', 'pet'), (.52,), metal_f(FE, FEE, FEL, -.1, .93), 1.))
A.monta(m, mc.TRI, None, {}, FO); M = Maquina(m, {f'{k}{l}': (f'coxa{k}_{l}', [], f'pe{k}_{l}', []) for k in 'ft' for l in 'ED'})
C = lambda x, y=0, z=0: {'cabeca': (x, y, z)}; L_ = .117 * 1.0; PE = lambda f=(0, 0, 0, 0), t=(0, 0, 0, 0), w=1: {**{f'@f{l}': (*f, w) for l in 'ED'}, **{f'@t{l}': (*t, w) for l in 'ED'}}
espera = lambda t: {**M.no, 'pos': (0, -.006 - .006 * S(t), 0), **C(1.5 * S(t, 1, .1), 2 * S(t, 1, .3), 0), 'bico': (1.2 * S(t, 2), 0, 0)}; Z = espera(0)
def andar(t): return {**{k: anda(L_, (t + d) % 1, .62, .34) for k, d in (('@fE', 0), ('@tD', 0), ('@fD', .5), ('@tE', .5))}, 'pos': (0, -.010 + .012 * abs(S(t)), 0), **C(2 * S(t, 2, .2), 5 * S(t, 1, .1), 6 * S(t)), 'bico': (3 * S(t, 2), 0, 0)}
recua = {**M.no, 'pos': (0, -.030, -.10), **C(-13)}; fura = {**PE((0, 0, .10, 0), (0, 0, .06, 0)), 'pos': (0, -.012, .15), **C(9), 'bico': (-3, 0, 0)}
ataque = cena((0, Z), (.26, recua), (.36, {**recua, 'pos': (0, -.038, -.115), **C(-16)}), (.51, fura), (.58, {**fura, **C(12, 0, 5)}), (.66, {**fura, **C(11, 0, -5)}), (.82, {**M.no, 'pos': (0, -.018, .03), **C(-4)}), (1, Z))
dano = cena((0, Z), (.14, {**M.no, 'pos': (0, .002, -.07), **C(-17, 10, 8)}, 'bate'), (.36, {**M.no, 'pos': (0, -.035, -.05), **C(8, -6, -7)}), (.60, {**M.no, 'pos': (0, -.020, -.02), **C(4, 4, 5)}), (1, Z))
def vitoria(t): h = max(0., S(t, 2)); g = max(0., -S(t, 2)); return {**PE((0, h * .14, 0, 0), (0, h * .14, 0, 0)), 'pos': (0, .105 * h - .030 * g, 0), 'salto': .075 * h, **C(-13 * h + 5 * g, 0, 9 * S(t)), 'bico': (-4 * h, 0, 0)}
solto = PE((0, 0, 0, 0), (0, 0, 0, 0), 0); cai = {**solto, 'quadril': (0, 0, 61), **C(2, 6, 0), 'coxaf_E': (-10, 0, 10), 'coxat_E': (12, 0, 8), 'coxaf_D': (8, 0, 14), 'coxat_D': (-6, 0, 10)}
queda = cena((0, Z), (.12, {**M.no, 'pos': (0, .004, -.05), **C(-14, 0, -8)}, 'bate'), (.30, {**M.no, 'pos': (0, -.02, 0), **C(4, 0, 12)}), (.50, {**cai, 'quadril': (0, 0, 66)}, 'cai'), (.60, {**cai, 'quadril': (0, 0, 55)}, 'bate'), (.70, cai), (1, cai))
M.faz(dict(espera=2.4, andar=.8, ataque=1.15, dano=.9, vitoria=1.2, queda=1.9), espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: fura o chao com o bico, fica preso e se solta com um tranco. reacao (pedra dura): esfrega a ponta de lado e examina o risco
preso = {'pos': (0, -.010, .02), **C(14.5)}
M.gesto('natural', 72, (8, {'pos': (0, 0, -.03), **C(-9)}), (14, {'pos': (0, .004, -.045), **C(-13)}), (24, {**preso, **C(13)}, 'bate'), (32, {**preso, **C(14.5, 0, 6)}), (40, {**preso, 'pos': (0, -.016, .025), **C(15, 0, -6)}), (46, {**preso, 'pos': (0, -.020, .010), **C(15.5, 0, 5)}), (52, {**preso, 'pos': (0, -.022, -.035), **C(13)}), (57, {'pos': (0, .012, -.09), **C(-18), 'bico': (-6, 0, 0)}, 'bate'), (64, {'pos': (0, -.018, -.03), **C(5)}))
M.gesto('reacao', 36, (4, {**C(5, 9, 0)}), (10, {'pos': (0, -.008, .02), **C(14, 13, 0)}), (16, {'pos': (0, -.008, .02), **C(14, -13, 7)}), (21, {'pos': (0, -.008, .01), **C(13, 5, 0)}), (28, {'pos': (0, -.004, -.03), **C(5, 7, 13)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_f(m, A, 'domo', 'fagulha', 51, 180, 23, 13, 48, 24, volta='3c2638', solta=(.9, .8, 1.), longe=4.6)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_f(.35, 1.8), folga=2))
