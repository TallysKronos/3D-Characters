"""195 Solguarda, adulto: leao em pe de juba-capuz de pipa, orelhas redondas, cavanhaque de ouro, tronco em pipa com varas de bambu, dois escudos de meio sol que se unem na guarda e faixas de duas pontas. A ficha mostra o rugido de boca aberta, por isso este tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=725)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_
from canino_vivo import pata
from dragao_pipa import rente_
from corpos import *
_CR, _LA, _AM, _MR, _BB = ('ffe8c4', 'dcb488'), ('fb7c18', 'c8560c'), ('fdc02c', 'd8921a'), ('742810', '4c180a'), ('f2b234', 'b47a1c')
creme, laranja, amar, marrom, bambu = (dupla(*c) for c in (_CR, _LA, _AM, _MR, _BB)); CR, CRE, LA, LAE, AM, AME, MR, MRE, BB, BBE, TINTA, NARIZ, BOCA, GOELA, LING, DENTE = map(c1, (*_CR, *_LA, *_AM, *_MR, *_BB, '1c0e0a', '5a3222', 'a03040', '501422', 'f08890', 'fff8ea'))
R = Regua(.0027, 1015, 538); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Solguarda', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1016, 330), p(0, 1016, 300), p(0, 1016, 172), p(40, 1030, 212), p(62, 1050, 254), p(84, 1012, 272), p(17, 1012, 338), p(49, 1028, 430), p(70, 1029, 506))
m.osso('queixo', 'cabeca', p(0, 1000, 148)); m.osso('escudo', 'mao', p(84, 1000, 272), True); m.osso('pano', 'quadril', p(0, 996, 330)); m.osso('fita1', 'quadril', p(12, 1034, 326)); m.osso('fita2', 'quadril', p(6, 1036, 330)); m.osso('orelha', 'cabeca', p(46, 1036, 100), True)
# ---- tronco em pipa
TR = [(354, 1016, 1016, 0), (342, 1034, 998, 17), (324, 1034, 998, 18), (300, 1034, 997, 17), (270, 1037, 993, 24), (236, 1041, 988, 34), (212, 1042, 988, 41), (198, 1038, 996, 31), (186, 1032, 1002, 19), (165, 1030, 1002, 17), (146, 1028, 1004, 16)]; fr = rente_(TR, -1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.35) | (X > 1030)); f = X < 1016
    for y, h in ((246, 13), (198, 9)): v = f & (abs(Y - y - h * .5 + .95 * a) < h) & (Y > 196); t.cor(LA, v)
    b = ~f & (abs(Y - 262 + .9 * a) < 9) | ~f & (abs(Y - 292 + .9 * a) < 6); t.cor(LAE, b); t.cor(CRE, (Y > 326)); return t.img
tronco_(m, R, TR, (330, 300), corpo_, 2.)
VA = [(37, 200), (37, 216), (35, 232), (29, 256), (22, 284), (15, 314)]; VP = [p(a, fr(a * .96, Y, 2), Y) for a, Y in VA]; friso(m, 'tronco', VP, 3.2 * K, bambu, True, 7)
for i in (0, 2, 4): no(m, 'tronco', VP[i], 4.4 * K, bambu, tuple(uni(V(*VP[min(i + 1, 5)]) - V(*VP[max(i - 1, 0)]))), True, 7, .8)
# ---- cinto, pano da frente e faixas
for Y, r in ((320, 5.4), (328, 5.4)): friso(m, 'quadril', [p(22 * np.sin(g), 1016 - 24 * np.cos(g), Y + 2 * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 17)[:-1]], r * K, amar, False, 7, True)
no(m, 'quadril', p(0, 990, 325), 10 * K, amar, (1, 0, 0), False, 9)
chapa(m, 'pano', [[p(-w, X, Y), p(0, X - 2, Y - c), p(w, X, Y)] for X, Y, w, c in ((992, 332, 7, 0), (986, 360, 9, 0), (985, 390, 10, 2), (988, 414, 11, 12))], 4 * K, lambda t: (t.cor(LA), t.cor(LAE, t.c > .52), t.img)[-1], (0, 0, 1), False, 1.8)
def fx(t): t.cor(AM); q = ((t.r * 2.2 + t.c * .5) % 1) < .45; t.cor(LA, q); t.cor(AME, (t.c > .52) & ~q); t.cor(LAE, (t.c > .52) & q); return t.img
def faixa(o, L, tri):
    Q = suave(np.array(L, float), 3); petala(m, p, K, o, [tuple(x) for x in Q], fx, (.2, 1, .5), False, 4, 2, 1.6); a, X, Y, _ = L[-1]; no(m, o, p(a, X, Y), 7 * K, amar, tuple(uni(V(*p(*tri[0])) - V(*p(a, X, Y)))), False, 8)
    b, c = tri; chapa(m, o, [[p(a, X, Y - 1), p(a, X, Y), p(a, X, Y + 1)], [p(*((np.array((a, X, Y)) + np.array(q)) / 2)) for q in (b, tuple((np.array(b) + np.array(c)) / 2), c)], [p(*b), p(*((np.array(b) + np.array(c)) / 2)), p(*c)]], 5 * K, folha_(*_LA), (.7, .3, .7), False, 1.8)
faixa('fita1', [(10, 1036, 326, 7), (34, 1054, 346, 9), (72, 1082, 358, 10), (112, 1112, 356, 10), (144, 1140, 372, 8), (160, 1158, 396, 4)], ((200, 1192, 412), (164, 1166, 446)))
faixa('fita2', [(4, 1036, 330, 7), (18, 1052, 360, 9), (44, 1072, 386, 10), (78, 1096, 396, 10), (108, 1116, 412, 8), (124, 1130, 436, 4)], ((162, 1164, 456), (124, 1134, 486)))
# ---- pernas de leao
def per(t): Y = R.Y(t.y); s = volta(t, 235) > .45; t.cor(CR); t.cor(CRE, s); b = (volta(t, 70 - 1.0 * (Y - 350)) > .62) & (Y > 338) & (Y < 424) | (Y > 436) & (Y < 500) & (volta(t, 300 + 1.2 * (Y - 440)) > .70); t.cor(LA, b); t.cor(LAE, b & s); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((15, 1016, 328, 13, 19), (23, 1010, 350, 19, 25), (32, 1007, 378, 19, 22), (41, 1011, 406, 16, 18), (49, 1027, 431, 12, 13), (55, 1031, 456, 11, 11), (62, 1030, 482, 11.5, 11.5), (70, 1028, 506, 14, 13), (73, 1025, 522, 15, 15))], (430, 502), per, 1.7, 13)
pata(m, R, 'pe', 79 * K, 1042, 976, 508, 27 * K, creme)
# ---- bracos de pano enrolado
def man(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); b = ((t.v * 2.6 + t.u * 1.0) % 1) < .40; t.cor(LA, b); t.cor(LAE, b & (t.n[..., 1] < -.35)); return t.img
seg = lambda o, L, c, n=11: m.tubo(o, [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in L], c, n, (.13, .1, .95), True, 1.7)
seg('braco', [(36, 1030, 206, 15, 17), (47, 1035, 222, 18, 18), (56, 1044, 240, 16, 17), (62, 1050, 254, 13, 13)], man); elip(m, 'antebraco', p(62, 1050, 254), (13.5 * K,) * 3, creme, True, 10); seg('antebraco', [(62, 1050, 254, 13, 13), (68, 1040, 259, 17, 18), (76, 1026, 266, 18, 18), (81, 1017, 270, 13, 14)], man)
seg('antebraco', [(77, 1024, 267, 17, 18), (80, 1018, 269.5, 19, 19), (83, 1012, 271.5, 16, 17)], amar)
for s in (1, -1): punho_v(m, p(84 * s, 1003, 272), K, .92, s, creme, creme)
# ---- escudos de meio sol
EA, EY, ER = 91, 270, 84; xe = lambda a, r: 985 - 9 * (1 - r * r) + .10 * (a - EA); ep = lambda g, r: p(EA + ER * r * np.cos(g), xe(EA + ER * r * np.cos(g), r), EY + ER * r * np.sin(g))
def esc(t):
    a, Y = abs(t.x) / K - EA, R.Y(t.y) - EY; r = np.hypot(a, Y) / ER; g = np.degrees(np.arctan2(Y, np.maximum(a, 1e-3))); t.cor(CR); d = abs((g + 90) % 36 - 18); t.cor(LA, (r > .47) & (d < 18 * (.90 - r) / .43)); t.cor(AM, abs(r - .47) < .018); v = t.c > .995; t.cor(CRE, v); return t.img
chapa(m, 'escudo', [[ep(g, r) for g in np.radians(np.linspace(-90, 90, 13))] for r in (.02, .25, .5, .75, 1)], 4 * K, esc, (0, 0, 1), True, 2.6)
friso(m, 'escudo', [ep(g, 1.02) for g in np.radians(np.linspace(-90, 90, 15))], 4.2 * K, bambu, True, 7); friso(m, 'escudo', [p(EA - 1, 984 - 6 * (1 - y * y), EY + (ER + 4) * y) for y in np.linspace(-1, 1, 7)], 4.4 * K, bambu, True, 7)
for y in (-1, -.5, .5, 1): no(m, 'escudo', p(EA - 1, 984 - 6 * (1 - y * y), EY + (ER + 2) * y), 5.8 * K, bambu, (0, 1, 0), True, 8, .8)
for g in np.radians((-60, -30, 0, 30, 60)): no(m, 'escudo', ep(g, 1.02), 5.4 * K, bambu, (-np.sin(g), -np.cos(g), 0), True, 8, .8)
friso(m, 'escudo', [p(EA + 2, 986, EY - 16), p(86, 1003, EY - 12), p(84, 1003, 272), p(86, 1003, EY + 16), p(EA + 2, 986, EY + 20)], 4 * K, marrom, True, 6)
# ---- cabeca de leao: focinho reto, queixo que ruge
E, L = R.p(0, 0, 139)[1], R.p(0, 0, 147)[1]; ma = rv.massa; Kr = rv.Cranio([ma((0, R.p(0, 0, 127)[1], .012), (.083, .068, .060, .076, .070)), ma((0, E, .068), (.043, .030, .043, .086, .110), 2.5), ma((0, R.p(0, 0, 124)[1], .062), (.027, .038, .030, .102, .080))], E, L, .070, ceu=.013, solda=5)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) & (X > 975) | (X > 1008)); t.cor(CRE, (a > 24) & (Y > 138)); t.cor(LA, (X < 1000) & poli(a, Y, [(8, 115), (15, 110.5), (25, 109), (32, 113), (24, 111.5), (15, 113.5)])); t.cor(TINTA, (X < 966) & (a < .7) & (Y > 143)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .085)); return t.img
Kr.molda(m, molde, cara, [-.056, -.045, -.025, 0, .022, .042, .058, .070, .082, .094, .106, .118, .128, .137], 4.6)
def quei(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - .008); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .085)); return t.img
Kr.mandibula(m, molde, quei, [.044, .058, .072, .086, .100, .114, .126], 2.4, fundo=.011)
m.tubo('queixo', [(0, L - .009, .066, .020, .004), (0, L - .007, .084, .022, .005), (0, L - .007, .106, .017, .004), (0, L - .009, .122, 0, 0)], lambda t: t.cor(LING).img, 8, (0, 1, 0)); den = lambda t: t.cor(DENTE).img
m.tubo('cabeca', [(.021, L + .006, .122, .005, .005), (.021, L - .006, .123, .004, .004), (.020, L - .016, .122, 0, 0)], den, 6, par=True, tampa=False); m.tubo('queixo', [(.015, L - .006, .120, .004, .004), (.015, L + .009, .121, 0, 0)], den, 6, par=True, tampa=False)
m.tubo('cabeca', [(*p(0, 956.5, 142), 1.4 * K, 2 * K), (*p(0, 955, 139), 3.8 * K, 3 * K), (*p(0, 955, 133.5), 7.6 * K, 3.8 * K), (*p(0, 957.5, 129.5), 6.8 * K, 3.4 * K), (*p(0, 963, 126.5), 0, 0)], lambda t: t.cor(NARIZ).img, 9, livre=True, dens=2.5)
m.tubo('queixo', [(*p(0, 976, 151), 6 * K, 6 * K), (*p(0, 975, 158), 9.5 * K, 7 * K), (*p(0, 973, 170), 12 * K, 8 * K), (*p(0, 975, 178), 8 * K, 6 * K), (*p(0, 979, 189), 0, 0)], lambda t: (t.cor(AM), t.cor(AME, t.n[..., 1] < -.2), t.cor(AME, abs(t.x) / K < .8), t.img)[-1], 6, (0, 0, 1), livre=True, dens=2.6)
# ---- juba-capuz de pipa: da abertura para tras
CP = [[(0, 971, 119), (0, 984, 88), (0, 1006, 64), (0, 1038, 53), (0, 1086, 94), (0, 1123, 172)], [(18, 982, 102), (28, 996, 84), (36, 1018, 76), (40, 1046, 78), (34, 1090, 116), (0, 1124, 176)], [(43, 1000, 122), (62, 1006, 112), (78, 1022, 114), (84, 1048, 120), (66, 1092, 142), (0, 1118, 190)], [(64, 1006, 145), (80, 1010, 146), (94, 1024, 156), (102, 1050, 167), (76, 1090, 176), (0, 1106, 206)], [(36, 994, 178), (52, 998, 178), (70, 1014, 184), (88, 1046, 190), (62, 1078, 204), (0, 1086, 224)], [(0, 978, 204), (0, 974, 224), (38, 992, 206), (66, 1034, 206), (52, 1062, 222), (0, 1062, 238)]]
def cap(t):
    c, r = t.c * 5, t.r; s = (t.n[..., 1] < -.30); t.cor(AM); t.cor(AME, s); l = (c < .92 - .95 * r) | (c > 1.9 + .3 * r) & (c < 3.1) & (r > .16) | (c > 4.35) & (r < .34); t.cor(LA, l); t.cor(LAE, l & s); q = (r > .62) & (c > .5) & (c < 3); t.cor(AM, q); t.cor(AME, q & (c > 1.8)); t.cor(CR, (c > 3.05) & (c < 3.75 + .5 * r) & (r > .14) & (r < .62)); t.cor(CRE, (c > 3.05) & (c < 3.75 + .5 * r) & (r > .14) & (r < .62) & s); t.cor(LA, (r < .035)); v = t.c > .995; t.cor(MR, v); t.cor(MRE, v & (r > .45)); return t.img
CG = chapa(m, 'cabeca', [[p(*CP[c][r]) for c in range(6)] for r in range(6)], 5 * K, cap, (.3, .5, .3), True, 1.7); forro(m, 'cabeca', CG, (.3, .5, .3), 9 * K, lambda t: (t.cor(MR), t.cor(MRE, t.z < -.02), t.img)[-1])
petala(m, p, K, 'cabeca', [(28, 1002, 126, 6), (31, 1003, 134, 6), (33, 1006, 143, 0)], folha_(*_CR), (.8, 0, .6), True, 3, 2, 2.)
def ore(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.4); return t.img
eo = uni(V(.52, .10, .85)); co = V(*p(46, 1034, 90)); disco = lambda L, c, n: m.tubo('orelha', [(*(co + eo * h * K), r * K, r * K) for h, r in L], c, n, (0, 1, 0), True, 2.2, tang=[tuple(eo)] * len(L)); disco([(-7, 9), (-4, 17), (3, 18), (6, 15.5)], ore, 14); disco([(3, 10.5), (7.4, 10), (8, 8)], lambda t: t.cor(LA).img, 12)
# ---- movimento: escudos abertos em repouso; guarda une o sol e empurra
cs, fs = repouso(m); firme = lambda f=0., b=0.: {**aponta(m, 'E', (cs[0], cs[1] + .03 * b, cs[2]), fs), **aponta(m, 'D', (cs[0], cs[1] + .03 * b, cs[2]), fs)}
def guarda(Z, pn):
    Z = {**Z, **firme()}; D2 = lambda c, f, pose: mira(m, mira(m, pose, 'D', c, f), 'E', c, f); giro = lambda g: {'escudo_E': (0, g, 0), 'escudo_D': (0, -g, 0)}
    abre = {**D2((.90, -.25, -.30), (.75, .10, .65), {**pes((.10, 0, .16, 0), (.10, 0, -.20, 6)), 'baixa': .20, 'leva': -.05, 'tronco': (-8, 0, 0), 'cabeca': (-6, 0, 0)}), **giro(24)}
    une = {**D2((.18, -.42, .89), (-.66, .16, .73), {**pes((.08, 0, .40, 0), (.12, 0, -.36, 20)), 'baixa': .28, 'leva': .06, 'tronco': (8, 0, 0), 'cabeca': (-4, 0, 0)}), **giro(0)}
    emp = {**D2((-.10, -.14, .98), (-.55, .10, .83), {**pes((.08, 0, .56, 0), (.12, 0, -.46, 28)), 'baixa': .34, 'leva': .12, 'tronco': (14, 0, 0), 'cabeca': (-10, 0, 0)}), **giro(0)}
    return cena((0, Z), (.22, abre), (.34, une, 'bate'), (.42, {**une, 'baixa': .32}), (.50, emp, 'bate'), (.68, {**emp, 'leva': .125}), (.86, {**Z, 'baixa': .14}), (1, Z))
def deita(f): k = min(1, max(0, (f - .10) / .25)); return {'escudo_E': (-46 * k, 20 * k, 0), 'escudo_D': (-46 * k, -20 * k, 0)}
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=23, pesado=.2, cenas=dict(ataque=guarda), troca=dict(espera=lambda f: firme(f, S(f)), andar=lambda f: firme(f, S(f, 2)), queda=deita), tempos=dict(ataque=1.5), mexe={'pano': (4, 0, 0), 'fita1': (5, 4, 4), 'fita2': (6, 5, 4), 'orelha': (3, 0, 0)})
nivela(m, 'escudo_E'); nivela(m, 'escudo_D'); rv.fecha_boca(m)
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 12, 8.6 * K, 4.4 * K; OC, NO = rv.pousa(m, cara, 17 * K, R.p(0, 0, 122)[1], .016); NO = uni(NO * V(1, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f6a420', 'dcb488', '1c0e0a', (-.022, .0018, .0032, .0046, .0056))
MED = rv.medidas('solguarda', OC, NO, KO, iris=[[255, 206, 84], [240, 154, 28], [170, 88, 12]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 8, .0050)
CARAS = rv.caras(dict(abre=1.5, bravo=.55, pupila=.50, boca=0, sorriso=0), feliz=dict(boca=.35), animado=dict(boca=.8), bravo=dict(bravo=1.3, boca=1.), assustado=dict(pupila=.4, boca=.5), piscadinha=dict(boca=0), ferido=dict(boca=.25), dormindo=dict(arco=.2))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
