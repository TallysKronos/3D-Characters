"""330 Makim, bebe (linha Makareu): peixe-bola verde de barriga redonda, capuz marinho de beira dourada que termina em gancho para tras, triangulo vermelho na testa, onda violeta no flanco, narizinho, duas patinhas-nadadeira de beira vermelha, no com corda trancada e pipinha creme, e leque de cauda de beira dourada. A arte mostra a boca aberta com lingua: o queixo e uma tampa verde que escorrega para dentro da barriga.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=774)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
from maka import Molde, risco
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_VD, _AZ, _VM, _OU, _CR = ('8adcb8', '4c9182'), ('2e3072', '1a2048'), ('fb6464', 'bb4044'), ('f5d29a', 'c8976d'), ('fbf3e2', 'd8c4a8')
verd, azul, verm, ouro, creme = (dupla(*c) for c in (_VD, _AZ, _VM, _OU, _CR)); VD, VDE, AZ, AZE, VM, VME, OU, OUE, CR, CRE, VI, TINTA, GOELA, LING = map(c1, (*_VD, *_AZ, *_VM, *_OU, *_CR, 'bd86e6', '14162c', '7c2030', 'f0605e'))
R = Regua(.0026, 1045, 482); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Makim', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1040, 372)); m.osso('cabeca', 'corpo', p(0, 1030, 372)); m.osso('queixo', 'cabeca', p(0, 1034, 326)); m.osso('asa', 'cabeca', p(50, 1002, 414), True); m.osso('cauda1', 'cabeca', p(0, 1108, 360)); m.osso('vara', 'cabeca', p(0, 1083, 312)); m.osso('fita1', 'vara', p(0, 1151, 197))
# ---- bola
XC, YC, RX, RY, RZ = 1024, 363, 74, 78, 95; tr = lambda a, X, Y: p(a, X, Y)
def sup(a, Y, f=1.): q = 1 - (a / RX) ** 2 - ((Y - YC) / RY) ** 2; return p(a, XC - (RZ * np.sqrt(max(q, 0)) + f), Y)
def baixa(X): return 1 - .33 * degrau(X, 1016, 1052)      # atras do gancho o lombo desce
def lado(X, Y, f=0.): q = 1 - ((X - XC) / RZ) ** 2 - ((Y - YC) / (RY * (baixa(X) if Y < YC else 1))) ** 2; return (RX * np.sqrt(max(q, 0)) + f, X, Y)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VDE, Y > 410 + 5 * np.sin((X - 930) / 40)); fr = X < 962
    b = np.where(fr, np.interp(a, [0, 8, 20, 33, 46, 60, 74], [350, 338, 327, 324, 327, 334, 345]), np.interp(X, [962, 975, 990, 1010, 1035, 1058, 1080, 1120], [325, 326, 333, 346, 353, 347, 328, 318])); b = np.where((X > 940) & (X < 976) & ~fr, np.interp(X, [962, 976], [325, 326]), b)
    on = np.interp(X, [984, 1005, 1030, 1052, 1075, 1100, 1114], [380, 380, 374, 366, 362, 367, 378]); fx = np.interp(Y, [334, 350, 366, 381], [986, 996, 998, 984]); baixo = (X > fx) & (Y > b) & (Y < on); t.cor(AZ, baixo); t.cor(VI, (X > 984) & (abs(Y - on) < np.interp(X, [984, 1010, 1050, 1090, 1114], [.3, 2.4, 3.6, 3.4, 2])))
    cap = Y < b; t.cor(AZ, cap); t.cor(VD, cap & (np.hypot((X - 1000) / 21, (Y - 312) / 18) < 1) & (np.hypot((X - 993) / 17, (Y - 318) / 14) > 1) & (a > 12)); t.cor(OU, cap & (Y > b - 4.6)); g = np.interp(Y, [286, 340], [17, 6]); tri = cap & fr & (Y < 338) | cap & (X < 975) & (Y < 338); t.cor(OU, tri & (a < g + 3.6)); t.cor(VM, tri & (a < g - .5) & (Y < 337))
    u = (X < 990) & (Y > 375) & (Y < 404.6) & (a < 17.5 * np.sqrt(np.clip(1 - ((Y - 375) / 29.5) ** 2, 0, 1))); t.cor(GOELA, u); t.cor(LING, u & (np.hypot(a / 13, (Y - 403) / 15) < 1)); return t.img
LA, VO = np.radians(np.linspace(0, 180, 17)), np.radians(np.linspace(0, 180, 19)); ball = [[p(RX * np.sin(l) * np.sin(v) if 0 < v < 3.14 else 0, XC - RZ * np.sin(l) * np.cos(v), YC - RY * np.cos(l) * (baixa(XC - RZ * np.sin(l) * np.cos(v)) if l < 1.57 else 1)) for v in VO] for l in LA]
couro(m, ('cabeca',), ball, np.ones((17, 19, 1)), pele, 2.6, p(0, XC, YC))
chapa(m, 'queixo', [[sup(s * 22 * np.sqrt(1 - (r * .96) ** 2.4), 371.5 + 38 * r, -2.2 if abs(s) == 1 or r in (0, 1) else .8) for s in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)] for r in (0, .09, .25, .42, .6, .76, .89, 1)], 1.4 * K, lambda t: (t.cor(VD), t.cor(VDE, R.Y(t.y) > 410 + 5 * np.sin((R.X(t.z) - 930) / 40)), t.img)[-1], (0, 0, 1), False, 1.6)
elip(m, 'cabeca', sup(0, 366, .5), (8.4 * K, 6 * K, 7.6 * K), verd, False, 11)
# ---- gancho do capuz
def gan(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(OU, (t.n[..., 1] < -.25) & (X > 1020)); t.cor(OU, (a < 3.4) & (t.n[..., 1] > 0) | (t.v > .86)); return t.img
pmecha(m, 'cabeca', R, [(0, 978, 304, 14), (0, 1002, 294, 21), (0, 1024, 287, 19), (0, 1042, 277, 10), (0, 1060, 270, 0)], gan, 1.35, False, 12, 2., 2)
# ---- anel dourado, no, corda e pipinha
AR = [lado(X, Y, 1.4) for X, Y in ((1085, 318), (1092, 328), (1099, 341), (1105, 356), (1109, 371), (1110, 386), (1107, 398))]; AR = [(4, 1083, 311)] + AR; M.fio('cabeca', SV(AR, 1), 3.4, ouro, True, 7)
M.no('cabeca', (0, 1082, 312), (1, .1, 0), 11.5, verd, False, 3, .6); M.no('vara', (0, 1081, 304), (0, 1, .2), 9, verd, False, 2)
CD = SV([(0, 1081, 304), (0, 1075, 282), (0, 1079, 258), (0, 1092, 235), (0, 1111, 218), (0, 1132, 208), (0, 1151, 197)], 4); M.tranca('vara', CD, 8., (verm, verd), 11); M.no('fita1', (0, 1153, 195), (0, .6, -.8), 6.6, verd, False, 2)
def pipa(t): w = np.where(t.h < .46, t.h / .46, (1 - t.h) / .54); t.cor(CR); t.cor(OU, (t.w > 1 - .13 / np.maximum(w, .12)) | (abs(t.c - .5) * w < .024) | (abs(t.h - .46) < .016) | (t.h < .06) | (t.h > .94)); return t.img
M.losango('fita1', (0, 1156, 192), (-.90, .30, .30), (0, .70, -.72), 31, 84, .46, pipa, 4.4)
# ---- patinhas-nadadeira
def patin(t): t.cor(VD); t.cor(VDE, (t.f > .90) & (t.r < .72)); t.cor(VM, t.r > .72 + .08 * t.f); return t.img
M.leque('asa', [(44, 996, 407), (48, 1003, 405), (50, 1012, 407)], [(55, 1000, 455), (72, 1008, 456), (90, 1016, 440), (90, 1030, 420)], patin, 10., por=5, linhas=5, recorte=.10, olha=(.4, .5, .8))
# ---- cauda em leque de beira dourada
def rabo(t):
    b = .66 + .10 * np.sin(np.pi * (t.q % 1)) ** .7; t.cor(VM); t.cor(VME, (t.f > .95) & (t.r > b)); q = (t.r < b) & (t.q > .28) & (t.q < 2.80); t.cor(AZ, q); t.cor(AZE, q & (t.r < .14)); t.cor(VM, (t.r < b) & (t.r > .30) & (abs(t.q - 2.0) < .16)); t.cor(VD, q & (np.hypot((t.q - 1.45) / .42, (t.r - .46) / .15) < 1) & (np.hypot((t.q - 1.62) / .38, (t.r - .39) / .13) > 1)); t.cor(OU, (t.r > .925) | (t.c < .03) | (t.c > .97)); return t.img
M.leque('cauda1', [(6, 1090, 316), (20, 1104, 336), (22, 1108, 362), (8, 1112, 392)], [(28, 1156, 248), (122, 1220, 316), (122, 1224, 396), (62, 1190, 428)], rabo, 4., por=7, linhas=6, olha=(-.55, .1, .8), barriga=[-.02, .14, .18], cava=-8)
# ---- movimento: boia no ar aos pulinhos e da uma barrigada
anima_voa(m, .10, bate=20., ritmo=3, golpe='mergulho', queda='costas', mexe={'vara': (4, 0, 5), 'fita1': (3, 0, 4), 'cauda1': (3, 7, 0)}, tempos=dict(espera=2.4, andar=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); f = sup; EA, EY = 34, 352; NO = uni(np.cross(V(*f(EA + 9, EY)) - V(*f(EA - 9, EY)), V(*f(EA, EY - 9)) - V(*f(EA, EY + 9)))); NO = uni(NO * V(.9, .5, 1.1)); OC = V(*f(EA, EY)); print('olho', OC, NO)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .092 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.sqrt(np.clip(1 - u * u, 0, 1)); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .94); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '14162c', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 13 * K, 16 * K, 0, 0, _VD[0], [[130, 232, 214], [32, 148, 146], [12, 74, 88]], 'makim', 4.4)
yb = float(R.p(0, 0, 375)[1]); MED['boca'] = dict(y=round(yb, 4), z=round(float(sup(0, 375)[2]), 4), l=round(18 * K, 4), fim=round(float(sup(0, 375, -9)[2]), 4), k=.08, teto=round(yb, 4), pintada=0)
CARAS = rv.caras(dict(abre=1.15, bravo=0, pupila=1., boca=.85, sorriso=0), feliz=dict(boca=.95, arco=.9, sorriso=0), animado=dict(abre=1.25, boca=1., sorriso=0), bravo=dict(abre=1., bravo=.9, boca=.6, sorriso=0), assustado=dict(abre=1.35, bravo=0, pupila=.6, boca=.6), piscadinha=dict(abre=1.1, boca=.8, sorriso=0), triste=dict(abre=1., boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(abre=.6, boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
