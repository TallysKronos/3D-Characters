"""1099 Veuprumo, adulto: tigre de gelo pesado que carrega uma esfera numa rede e uma foice. Hibrido de combate; numero provisorio.
O volume mora em veuprumo_corpo.py; movimento em fera.py; tempos dos golpes em hibridos-soulslike/eventos.json (30 quadros por segundo)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from portao_vivo import *
from fera import *
import veuprumo_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Veuprumo', (2048, 2048), 52000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 262, -96), 0), ('cintura', 'quadril', (0, 262, -54), 0), ('lombo', 'cintura', (0, 252, -14), 0), ('peito', 'lombo', (0, 240, 54), 0), ('pescoco', 'peito', (0, 226, 146), 0), ('cabeca', 'pescoco', (0, 216, 206), 0), ('queixo', 'cabeca', (0, 250, 224), 0), ('orelha', 'cabeca', (50, 184, 250), 1), ('crina', 'pescoco', (0, 200, 150), 0), ('carga', 'peito', (0, 226, -30), 0), ('lamina', 'peito', (-60, 120, 60), 0), ('colar', 'peito', (0, 322, 206), 0),
                      ('escapula', 'peito', (62, 190, 66), 1), ('braco', 'escapula', (106, 250, 94), 1), ('antebraco', 'braco', (119, 314, 80), 1), ('mao', 'antebraco', (125, 390, 189), 1), ('coxa', 'quadril', (72, 272, -106), 1), ('canela', 'coxa', (98, 328, -76), 1), ('pe', 'canela', (102, 394, -126), 1), ('dedoa', 'mao', (95, 440, 212), 1), ('dedob', 'mao', (155, 440, 212), 1), ('dedota', 'pe', (78, 442, -84), 1), ('dedotb', 'pe', (126, 442, -84), 1), ('bochecha', 'cabeca', (40, 234, 250), 1), ('maca', 'cabeca', (34, 218, 262), 1), ('pano', 'peito', (94, 208, -40), 1), ('cauda', 'quadril', (0, 258, -146), 0), ('cauda2', 'cauda', (0, 262, -200), 0), ('cauda3', 'cauda2', (0, 346, -209), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
BC_, LI, NV, TE, RX, VM, OU2, GE, MR, RS = C2('fbf4ea', 'cfc0dc'), C2('46307c', '2f2058'), C2('2f2a66', '1f1b48'), C2('219aa4', '15707c'), C2('8f46b8', '6a3090'), C2('e2343a', 'a01f2c'), C2('f7bd26', 'c07f12'), C2('4fd3f4', '1c9fd4'), C2('7d4630', '55301f'), C2('ee8aa2', 'bd5a78')
def listra(t, fase, w, onde=True): v = abs(fase % 1 - .5) < w; duo(t, v & (w > .012) & onde, LI, t.n @ SD > .46)
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; duo(t, t.v > -9, BC_, s); fr = z > 40; bs = t.n[..., 1] < -.55
    tras = (z < -50) & (Y > 262); omb = fr & (b > 74) & (Y < 312); tor = ~tras & ~omb
    listra(t, (z + .55 * (Y - 240) + 9 * np.sin(Y / 17) + .10 * b) / 42, .21 * suave_((330 - Y) / 50) * suave_((Y - 190) / 26 + .4), tor & ~bs)
    listra(t, (.86 * Y + .30 * z + 8 * np.sin(z / 15) + 5 * np.sin(b / 9)) / 35, .25 * suave_((428 - Y) / 24) * (.55 + .45 * np.cos(z / 26 + 2.2) ** 2), tras)
    listra(t, (.80 * Y - .52 * z + 8 * np.sin((Y + z) / 21)) / 37, .22 * suave_((Y - 168) / 30) * (.60 + .40 * np.sin(z / 24) ** 2), omb)
    br = (z > 84) & (b > 70) & (Y > 300) & (Y < 392) & (Y + .45 * (z - 150) > 296); duo(t, br, NV, s)
    for c, x0, z0, y0, y1, w in ((125, (-49, -17, 17, 49), 150, 404, 436, 7), (102, (-41, -14, 14, 41), -124, 414, 442, 6)):
        q = (Y > y0) & (z > z0) & ((z < 0) if c == 102 else fr)
        for x in x0: duo(t, q & (Y < y1 + 3 * (x % 5)) & (abs(b - c - x * .93) < w * np.clip((y1 + 3 * (x % 5) - Y) / 26, 0, 1) ** .7), LI, s)
        for x in (x0[0] + x0[1], 0, x0[2] + x0[3]): t.cor(TT, q & (Y > y0 + 22) & (abs(b - c - x / 2) < .9))
    vinco = np.clip(t.dobra, 0, 1); fora = (Y < 432) & ~bs      # a luz do jogo e chapada: o vinco entre dois musculos precisa vir pintado
    for lim, cor_ in ((.20, (.86, .82, .93)), (.38, (.66, .60, .80))): q = fora & (vinco > lim); t.img[q] = (t.img[q] * np.array(cor_)).astype(t.img.dtype)
    if os.environ.get('SO_COR'): print('vinco', np.percentile(vinco, (10, 50, 75, 90, 97)).round(2))
    return t.img
def cabeca_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .40; duo(t, t.v > -9, BC_, s); f = z > 238
    duo(t, f & (abs(((Y + .80 * b) / 15) % 1 - .5) < .20 * suave_((206 - Y - .3 * b) / 22)) & (b > 1.5) & (b < 44), LI, s); duo(t, f & (Y < 206) & (b < 2.6 * suave_((206 - Y) / 14)), LI, s)
    duo(t, f & poli(b, Y, [(8, 215), (12, 206), (27, 196), (47, 186), (41, 198), (39, 205), (33, 212), (22, 217), (13, 220)]), LI, s)
    for y, k in ((226, .16), (234, .20), (242, .22)): t.cor(c1('d8415a'), f & (b > 30) & (b < 52) & (abs(Y - y + k * (b - 30)) < 1.7 * np.clip((52 - b) / 14, 0, 1)))
    for y in (231, 236, 241): t.cor(LI[1], (z > 296) & (np.hypot((b - 15 - (y - 231) * .5) / 1.5, (Y - y) / 1.4) < 1))
    t.cor(TT, (z > 300) & (b < 1.0) & (Y > 228) & (Y < 246)); den = (Y > 243) & (t.n[..., 1] < -.42) & (z > 214) & (b < 33); duo(t, den, C2('7d2440', '4d1328'), t.n[..., 1] < -.8); return t.img
def queixo_t(t): a, Y, z = P_(A, t); s = t.n @ SD > .40; duo(t, t.v > -9, BC_, s); duo(t, (t.n[..., 1] > .35) & (abs(a) < 30), C2('b53d5c', '7d2440'), z < 250); return t.img
def mecha_t(escura):
    def f(t):
        s = t.n @ SD > .52; q = np.sin(2 * np.pi * t.u * 2); duo(t, t.v > -1, BC_, s)
        if escura: duo(t, (t.v > .16 + .10 * abs(q)) & (abs((t.u * 2) % 1 - .5) < .33 * np.clip((t.v - .10) / .25, 0, 1)) | (t.v > .70 + .07 * q), LI, s)
        else: duo(t, t.v > .80 + .07 * q, LI, s)
        return t.img
    return f
def orelha_t(t): duo(t, t.v > -1, BC_, t.n @ SD > .5); duo(t, t.n[..., 2] < -.1, LI, t.n[..., 1] < 0); duo(t, (t.n[..., 2] > .55) & (t.v > .05) & (t.v < .78), RS, t.v > .55); return t.img
def cauda_t(t): s = t.n @ SD > .34; duo(t, t.v > -1, BC_, s); z_ = .025 * abs((t.u * 7) % 1 - .5); duo(t, (abs(((t.v + z_) * 6.4 + .15) % 1 - .5) < .23) | (t.v + 1.6 * z_ > .84), LI, s); return t.img
_i = np.arange(120) + .5; _h = np.arccos(1 - 2 * _i / 120); _g = np.pi * (1 + 5 ** .5) * _i; CEL = np.stack([np.cos(_g) * np.sin(_h), np.cos(_h), np.sin(_g) * np.sin(_h)], 1)
def esfera_t(t):
    """Gelo em favos: cada ponto pertence ao centro mais perto; a divisa clara e onde dois centros empatam."""
    a, Y, z = P_(A, t); v = uni(np.stack([a - mc.CB[0], mc.CB[1] - Y, z - mc.CB[2]], -1) / mc.RB); d = v @ CEL.T; i = d.argmax(-1); o = np.sort(d, -1); duo(t, t.v > -1, GE, (v[..., 1] < -.30) | (i % 5 == 0)); t.cor(c1('8fe9fb'), (i % 4 == 1) & (v[..., 1] > -.1)); t.cor(c1('c4f6ff'), o[..., -1] - o[..., -2] < .013); t.cor(BRA, np.hypot(v @ uni(V(1, .1, -.8)) - .06, v[..., 1] - .72) < .14); return t.img
def gelo_t(t): q = t.n @ uni(V(-.45, .75, .5)); t.cor(GE[0]); t.cor(GE[1], q < -.12); t.cor(c1('a9f0ff'), q > .55); return t.img
def trama_t(t): duo(t, t.v > -1, VM, t.n @ SD > .30); return t.img
def no_t(t): duo(t, t.v > -1, VM, t.n @ SD > .30); x = np.sin(2 * np.pi * t.u * 2); t.cor(c1('6e1420'), (abs(x) < .16) & (t.v > .2)); return t.img
def manga_t(i):
    def f(t): s = t.n @ SD > .42; duo(t, t.v > -1, (BC_, TE, BC_)[i], s); duo(t, t.v > (.80, .84, .66)[i], NV, s); duo(t, t.v < (.10, .12, .10)[i], NV, s); return t.img
    return f
def pano_t(t):
    a, Y, z = P_(A, t); s = abs(t.n[..., 0]) < .30; duo(t, t.v > -1, C2('fdf0d2', 'd9c3b8'), s); duo(t, (Y < 312 + .5 * (z + 80)) & (z < -34) & (Y > 226 - .35 * (z + 34)), RX, s); duo(t, (z > -36) & (Y > 236) & (Y < 300 - .9 * z) & (z > -30 + .16 * (Y - 236)), NV, s); duo(t, Y > 326 + .8 * abs(z + 44), TE, s); return t.img
def par_(o, f, d=1.): return u1(o, f, d)
mj, me = mecha_t(False), mecha_t(True); T3 = lambda c, k=.35: tom(c, k)
FO = {'nariz': u1('cabeca', bola_t(LI, .95), 1.6), 'goela': u1('cabeca', T3(C2('4d1328', '2e0a18')), .6), 'lingua': u1('queixo', T3(C2('f07f98', 'c4526f')), 1.2), 'dentec': u1('cabeca', T3(C2('fffbee', 'd8cfd6')), 1.2), 'denteb': u1('queixo', T3(C2('fffbee', 'd8cfd6')), 1.2), 'orelha': u1('orelha', orelha_t, 1.2),
      'unhaa': u1('dedoa', bola_t(LI, .93), 1.2), 'unhab': u1('dedob', bola_t(LI, .93), 1.2), 'unhata': u1('dedota', bola_t(LI, .93), 1.2), 'unhatb': u1('dedotb', bola_t(LI, .93), 1.2), 'jubam': u1('pescoco', T3(BC_, .2), .4), 'barba': u1('cabeca', mj, 1.), 'cavanhaque': u1('queixo', mj, 1.2), 'topete': u1('cabeca', me, 1.), 'tufot': u1('canela', mj, .8), 'cauda': (('cauda', 'cauda2', 'cauda3'), (.30, .62), cauda_t, 1.),
      **{f'juba{i}{x}': u1(o, f, 1.) for i, o in ((1, 'cabeca'), (2, 'cabeca'), (3, 'crina'), (4, 'crina')) for x, f in (('', mj), ('e', me))}, 'esfera': u1('carga', esfera_t, 1.5), 'tampa': u1('carga', gelo_t, 1.), 'rede': u1('carga', trama_t, .9), 'no': u1('carga', no_t, 1.), 'nol': u1('carga', trama_t, .8), 'argola': u1('carga', T3(OU2), 1.), 'arnes': u1('peito', trama_t, .9), 'noa': u1('peito', no_t, 1.), 'colar': u1('peito', trama_t, 1.), 'noc': u1('colar', no_t, 1.2), 'losango': u1('colar', gelo_t, 1.4), 'babado': u1('colar', T3(C2('fdf0d2', 'd9c3b8')), .9), 'babadoe': u1('colar', T3(NV), .9),
      'pano': u1('pano', pano_t, 1.3), 'pano_v': u1('pano', trama_t, .7), 'vareta': u1('pano', trama_t, .8), 'bola': u1('pano', bola_t(OU2), 1.1), 'manga0': (('braco', 'antebraco'), lambda v: .5 * np.clip((.8 - v) / .5, 0, 1), manga_t(0), 1.), 'manga1': u1('antebraco', manga_t(1), 1.), 'manga2': u1('antebraco', manga_t(2), 1.), 'punho': u1('mao', trama_t, .9), 'punhot': u1('pe', trama_t, .9), 'cabo': u1('lamina', T3(MR), 1.), 'lamina': u1('lamina', gelo_t, 1.2), 'amarra': u1('lamina', trama_t, .8)}
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'queixo': return 'queixo'
    if parte == 'cabeca': return 'bochecha' if nome == 'canto' and Y > 250 else 'maca' if nome == 'maca' else 'cabeca'      # a bochecha acompanha metade da mandibula; a maca do rosto sobe no rosnado
    if nome == 'dedo': return 'mao' if Y < 430 else 'dedoa' if a < 125 else 'dedob'
    if nome == 'dedot': return 'pe' if Y < 437 else 'dedota' if a < 102 else 'dedotb'
    if nome in ('tronco', 'peito', 'peitoral', 'dorsal'): return 'pescoco' if z > 150 else 'peito' if z > 30 else 'lombo' if z > -34 else 'cintura' if z > -80 else 'quadril'
    if nome in ('gluteo', 'coxa', 'joelho', 'canela', 'jarrete'): return ('quadril' if Y < 272 else 'coxa') if nome == 'gluteo' else ('quadril' if Y < 264 else 'coxa') if nome == 'coxa' else 'coxa' if nome == 'joelho' and Y < 330 else 'canela' if Y < 394 else 'pe'
    return {'escapula': 'escapula', 'ombro': 'braco', 'triceps': 'braco', 'biceps': 'braco', 'cotovelo': 'braco' if Y < 312 else 'antebraco', 'antebraco': 'antebraco' if Y < 386 else 'mao', 'pe': 'mao', 'dedo': 'mao'}.get(nome, 'pe')
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_t, 2.6), queixo=(queixo_t, 1.6), corpo=(corpo_t, 1.7)), FO)
M = Fera(m, lacos=('trote', 'correr', 'captura'), est=0., leve=('dedo', 'orelha', 'cauda', 'cabeca', 'queixo', 'pescoco', 'crina', 'pano', 'colar', 'lamina', 'carga'), molas={'crina': (2.4, .34, 7), 'carga': (3.2, .42, 4), 'colar': (1.8, .20, 26), 'pano': (1.7, .24, 18), 'cauda2': (1.5, .34, 14), 'cauda3': (1.3, .28, 18), 'orelha': (3., .3, 9)}); no, L = M.no, M.L; print('perna', round(L, 3))
if not os.environ.get('SO_COR'):
    import veuprumo_clipes as vc; vc.anima(m, M)
else:
    # prova das juntas: poses fortes, uma por clipe, para olhar ombro, cotovelo, joelho e a coluna em arco antes de animar
    PV = dict(andar=({'cintura': (0, -14, 0), 'lombo': (0, -16, 0), 'peito': (0, -18, 0), 'pescoco': (0, -22, 0), 'cabeca': (0, -22, 0), 'quadril': (0, 12, 0), 'cauda': (0, 26, 0)}, {}), ataque=({'peito': (-8, 10, -6), 'lombo': (0, 8, 0)}, {'@bE': (.10, 1.05, .30, -30, 1)}), dano=({'pos': (0, -.24, -.10), 'cintura': (6, 0, 0), 'lombo': (6, 0, 0), 'pescoco': (-10, 0, 0)}, {}), vitoria=({'quadril': (-22, 0, 0), 'cintura': (-10, 0, 0), 'lombo': (-8, 0, 0), 'peito': (-8, 0, 0), 'pos': (0, .10, -.10)}, {'@bE': (0, .7, .2, -20, 1), '@bD': (0, .45, .1, -10, 1)}), queda=({'pos': (0, -.06, 0), 'cintura': (14, 0, 0), 'lombo': (12, 0, 0)}, {'@E': (0, 0, .55, 0, 1), '@D': (0, .12, -.75, 40, 1), '@bE': (0, 0, .35, 0, 1), '@bD': (0, 0, -.55, 0, 1)}))
    ST = {**no, '@bD': (0, 0, .34, 0, 1), '@bE': (0, 0, -.40, 0, 1), '@D': (0, 0, -.24, 0, 1), '@E': (0, 0, .20, 0, 1)}      # base da prancha: pata direita da frente adiantada, diagonal atras
    M.faz(dict(espera=.4, andar=.4, ataque=.4, dano=.4, vitoria=.4, queda=.4), espera=lambda t: dict(ST), **{k: (lambda t, v=v: M.soma(ST, v[0]) | v[1]) for k, v in PV.items()})
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'veuprumo', 26, 208, 13., 7.6, 26, parte='cabeca', iris=((130, 240, 255), (36, 176, 220), (10, 60, 110)), volta='46307c', z1=360, w=.42)
if __name__ == '__main__':
    r = grava(m, __file__, pinta, MED, caras_p4(.9, 1.35, .9, 1.), folga=2)
    if not os.environ.get('SO_COR'): vc.arquivos(m, M)
    sys.exit(r)
