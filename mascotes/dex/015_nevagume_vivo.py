"""015 Nevagume, refeito do zero pela ficha: tigrinho creme de listras roxas, orelha redonda, roda de corda lilas e creme com varetas de ouro, cristal pendurado, duas velas em ponta, faixa vermelha nas patas e cauda listrada com ponta de cristal; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 015 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from voo import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
CR, CRE, RX, RXE, LL, LI, LIE, OU, OUE, VM, VME, RS, TINTA = map(c1, ('fff0e2', 'e6cdc6', '3a2e6e', '261d4c', 'cfaeea', 'a878cc', '7b47a3', 'fccf3a', 'cc8c14', 'e4242c', '9c1220', 'c79ac0', '140e20')); creme, roxo, ouro, verm = duas(CR, CRE), duas(RX, RXE), duas(OU, OUE), duas(VM, VME)
R = Regua(.00131, 931, 840); K_ = R.k; p = lambda x, X, Y: tuple(R.p(x, X, Y)); F = lambda a, Y, z=0.: V(a * K_, (840 - Y) * K_, z); m = Mascote('Nevagume', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1080, 590), p(0, 930, 600), p(0, 845, 590), p(.110, 855, 640), p(.150, 795, 712), p(.176, 735, 793), p(.110, 1095, 610), p(.172, 1118, 705), p(.195, 1122, 790)); m.osso('roda', 'tronco', tuple(F(0, 530)))
def pele(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); f = np.clip((Y - 505) / 185, 0, 1); u = ((X - 850 + .55 * (Y - 510)) / 66) % 1; t.cor(RX, (abs(u - .5) < .27 * (1 - f) ** .7) & (Y < 690)); return t.img
corpo(m, R, [(1186, 640, 1186, 640, 0), (1166, 560, 1172, 696, .090), (1132, 522, 1140, 722, .135), (1085, 511, 1090, 724, .150), (1030, 520, 1030, 714, .145), (970, 545, 970, 700, .132), (910, 556, 905, 702, .128), (860, 552, 850, 718, .130), (835, 545, 815, 715, .122), (820, 540, 790, 705, .112), (810, 545, 772, 690, .100)], (3, 4.5), (7.8, 9.5), pele)
# ---- cabeca de tigre filhote: cara curta, testa larga
OV, KO = [], .36
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.62)); f = X < 742
    for q in ([(0, 562), (4, 545), (10, 522), (16, 500), (22, 500), (15, 528), (7, 556), (2, 572), (0, 572)], [(0, 500), (5, 500), (3, 530), (0, 536)], [(35, 506), (29, 528), (17, 552), (13, 570), (19, 566), (31, 545), (41, 518)], [(40, 560), (31, 568), (26, 582), (34, 576), (42, 566)]): t.cor(RX, f & poli(a, Y, q))
    for q in ([(706, 512), (726, 528), (748, 566), (752, 606), (738, 640), (720, 662), (732, 618), (728, 578), (716, 546)], [(762, 504), (786, 540), (798, 586), (792, 630), (772, 660), (780, 614), (776, 566), (764, 532)], [(812, 520), (836, 560), (840, 610), (822, 650), (824, 600), (816, 556)], [(700, 664), (716, 655), (742, 660), (758, 674), (738, 680), (716, 674)], [(724, 500), (742, 500), (746, 516), (736, 512)], [(780, 500), (800, 500), (806, 520), (794, 514)]): t.cor(RX, (a > 26) & poli(X, Y, q))
    olho_solto(t, OV, KO, '4a3c90', '140e20'); k = np.clip(a / 46, 0, 1); t.cor(TINTA, (X < 690) & (a < 46) & (abs(Y - (662 + 8 * np.sin(np.pi * k) - 9 * k ** 2)) < 1.9)); t.cor(TINTA, (X < 640) & (a < 1.3) & (Y > 648) & (Y < 663)); return t.img
cabeca(m, R, [(862, 600, 862, 600, 0), (850, 540, 850, 668, .098), (815, 512, 812, 692, .138), (775, 501, 770, 699, .152), (735, 501, 730, 699, .152), (702, 515, 702, 697, .137), (678, 534, 682, 693, .112), (660, 556, 664, 688, .083), (647, 582, 652, 682, .058), (636, 608, 640, 674, .041), (623, 630, 629, 666, .026), (617, 648, 617, 648, 0)], cara, 3.2)
m.tubo('cabeca', [(*p(0, 634, 632), .020, .006), (*p(0, 620, 636), .021, .010), (*p(0, 615, 645), .013, .010), (*p(0, 620, 654), 0, 0)], roxo, 10, (0, 1, 0), livre=True, dens=2.)
def orelha_(t): d = np.hypot((abs(t.x) - .108), t.y - F(0, 530)[1]); f = t.n[..., 2] > .15; t.cor(CR); t.cor(RX, t.n[..., 2] < -.1); t.cor(RX, f & (d < .041)); t.cor(RS, f & (np.hypot(abs(t.x) - .116, t.y - F(0, 537)[1]) < .033)); return t.img
m.tubo('cabeca', [(*p(x, X, Y), a, b) for x, X, Y, a, b in ((.090, 800, 560, .040, .026), (.100, 804, 540, .052, .027), (.108, 808, 522, .053, .024), (.114, 811, 506, .044, .018), (.118, 813, 496, .026, .011), (.119, 814, 492, 0, 0))], orelha_, 14, (.35, 0, 1), True, 2.4)
mecha(m, 'cabeca', R, [(0, 778, 512, 14), (0, 768, 486, 12), (0, 757, 462, 0)], lambda t: (t.cor(LI), t.cor(LL, t.u < .4), t.cor(LIE, t.u > .78), t.img)[-1], .8, False, 5, voltas=1)
def tufo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); t.cor(RX, (t.v > .30) & (t.v < .52)); return t.img
for q, c in (([(.120, 770, 606, 24), (.166, 792, 604, 19), (.204, 818, 592, 0)], creme), ([(.118, 766, 636, 26), (.170, 786, 645, 21), (.212, 814, 648, 0)], tufo), ([(.105, 758, 664, 26), (.156, 778, 682, 21), (.194, 802, 700, 0)], creme), ([(.070, 756, 682, 24), (.114, 772, 706, 18), (.142, 794, 732, 0)], tufo)): mecha(m, 'cabeca', R, q, c, .55)
for q in ([(0, 805, 690, 46), (0, 785, 728, 34), (0, 772, 768, 0)], [(.040, 810, 690, 40), (.058, 795, 722, 27), (.070, 788, 752, 0)]): mecha(m, 'tronco', R, q, creme, .8)
# ---- pernas listradas, abertas como na arte
def anelado(passo, fase):
    def f(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); s = abs(t.x) / K_; u = ((Y + .25 * s) / passo + fase) % 1; t.cor(RX, (abs(u - .5) < .24 * np.clip((t.n[..., 0] * np.sign(t.x) + .75), 0, 1)) & (Y < 772)); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(.070, 872, 598, .030, .060), (.112, 852, 640, .062, .072), (.138, 822, 685, .062, .064), (.155, 787, 725, .057, .058), (.166, 760, 757, .054, .054), (.174, 742, 787, .056, .054), (.177, 730, 812, .055, .050)], (702, 788), anelado(36, .2))
perna(m, R, ('coxa', 'canela', 'pe'), [(.060, 1100, 556, .030, .070), (.118, 1100, 600, .072, .100), (.150, 1103, 650, .080, .100), (.170, 1115, 700, .070, .080), (.185, 1128, 740, .058, .058), (.193, 1125, 777, .054, .050), (.197, 1110, 807, .055, .050)], (705, 786), anelado(40, .1))
unha = lambda t: t.cor(RX).img
pata(m, R, 'mao', .178, 788, 664, 776, .074, creme, unha); pata(m, R, 'pe', .198, 1158, 1040, 782, .072, creme, unha)
# ---- faixa vermelha com no e duas pontas
braceleta(m, 'antebraco', p(.160, 772, 742), p(.171, 748, 772), .062, .064, .008, verm, True, 12); elip(m, 'antebraco', p(.172, 712, 762), (.026, .024, .016), verm)
for a, b, c, d in ((.160, .176, .142, .118), (.176, .190, .222, .196)): m.placa('antebraco', [p(a, 712, 768), p(b, 712, 768), p(c, 696, 808), p((c + d) / 2, 698, 803), p(d, 700, 815)], lambda t: t.cor(VM).img, lambda t: t.cor(VME).img, (0, .2, 1), True, 1.4)
# ---- roda de corda
N = 36; th = np.linspace(0, 2 * np.pi, N + 1); C0, RR = F(0, 530), 182 * K_
def corda(t): t.cor(CR); f = (t.v * 15) % 1 < .5; t.cor(LI, f); t.cor(LIE, f & (t.n[..., 1] < -.55)); return t.img
m.tubo('roda', [(C0[0] + RR * np.sin(a), C0[1] + RR * np.cos(a), 0, .0255, .0355) for a in th], corda, 8, (0, 0, 1), tampa=False, livre=True, corte=[(np.sin(a), np.cos(a), 0) for a in th], tang=[(np.cos(a), -np.sin(a), 1.) for a in th], dens=1.6)      # aneis inclinados: a listra sai torcida como corda
A, B, C, D, E, H, J, L = F(0, 372), F(48, 440), F(0, 452), F(115, 415), F(97, 494), F(166, 535), F(94, 575), F(112, 645)
for a, b in ((A, B), (B, D), (D, E), (E, H), (H, J), (E, J), (J, L)): friso(m, 'roda', [a, b], .0085, ouro, True, 6)
friso(m, 'roda', [B, C, B * V(-1, 1, 1)], .0085, ouro, False, 6)
for q in (B, D, E, H, J, L): bola(m, 'roda', tuple(q), .0155, ouro, True, 8)
for q in (A, C): bola(m, 'roda', tuple(q), .0155, ouro, False, 8)
aperta = lambda a, b, par: m.tubo('roda', [(*(V(*a) * (1 - s) + V(*b) * s), .021 * r, .033 * r) for s, r in ((0, .7), (.08, 1), (.92, 1), (1, .7))], ouro, 10, (0, 0, 1), par, livre=not par, corte=[np.cross(uni(V(*b) - V(*a)), V(0, 0, 1))] * 4)
aperta(F(0, 326), F(0, 372), False); aperta(F(154, 376), F(122, 408), True)
# ---- cristal pendurado
def cristal(t): alto, dir_ = t.y > F(0, 508)[1], t.x > 0; t.cor(LI); t.cor(LL, alto & ~dir_); t.cor(LIE, ~alto & dir_); return t.img
m.tubo('roda', [(*F(0, 454), 0, 0), (*F(0, 508), .064, .030), (*F(0, 570), 0, 0)], cristal, 4, livre=True, tampa=False, dens=1.6)
# ---- velas em ponta
tip, pe_ = F(238, 266), F(138, 392)
def vela(cor, verso, P, dz=.016):
    P = [V(*q) for q in P]; k = lambda c: (lambda t: t.cor(c).img)
    m.placa('roda', P, k(cor), k(verso), (0, 0, 1), True, 1.)
up = [pe_ + V(0, 0, .016), tip, F(131, 314), F(139, 328), F(94, 350)]; dn = [pe_ + V(0, 0, .016), tip, F(229, 437), F(213, 437), F(205, 474), F(188, 430)]; vela(LL, LI, up); vela(LI, LIE, dn); friso(m, 'roda', [pe_ + V(0, 0, .016), (pe_ + tip) / 2 + V(0, 0, .010), tip], .0045, lambda t: t.cor(LIE).img, True, 4)
# ---- cauda em S
Q = suave([(*p(x * K_, X, Y), r * K_) for x, X, Y, r in ((0, 1128, 560, 22), (0, 1140, 505, 25), (12, 1118, 440, 26), (28, 1090, 372, 27), (18, 1066, 305, 27), (-40, 1046, 250, 27), (-82, 1030, 200, 26), (-74, 1022, 150, 23), (-36, 1030, 128, 20), (4, 1036, 130, 18))], 2); Q = np.array(Q); T = uni(np.gradient(Q[:, :3], axis=0)); Cc = [V(1, 0, 0)]
for t in T: c = Cc[-1] - t * (Cc[-1] @ t); Cc.append(uni(c))
Cc = Cc[1:]; S_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q[:, :3], axis=0), axis=1))]; n_ = len(Q) - 1; cor_ = [0, n_ // 3, 2 * n_ // 3, n_]
for i, (a, b) in enumerate(zip(cor_, cor_[1:])):
    def listra(t, a=a, b=b): s = np.interp(t.v, np.linspace(0, 1, b - a + 1), S_[a:b + 1]); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); t.cor(RX, abs((s / .098 + .10 * np.sin(t.u * 2 * np.pi)) % 1 - .5) < .25); return t.img
    m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', Q[a][:3]); m.tubo(f'cauda{i + 1}', [(*q[:3], q[3], q[3]) for q in Q[a:b + 1]], listra, 10, livre=True, tampa=False, tang=T[a:b + 1], corte=Cc[a:b + 1], dens=1.4)
u_ = T[-1]; e_ = Q[-1][:3]; [m.tubo('cauda3', [(*(e_ + u_ * (d + h)), r, r) for h, r in ((-.013, .020), (-.010, .030), (.010, .030), (.013, .020))], ouro, 10, (0, 0, 1), livre=True) for d in (.002, .028)]
z_ = e_[2]; petala = lambda t: (t.cor(LI), t.cor(LL, (t.u > .02) & (t.u < .34)), t.cor(LIE, (t.u > .50) & (t.u < .84)), t.img)[-1]
m.tubo('cauda3', [(*F(X, Y, z_ + dz), a * K_, b * K_) for X, Y, dz, a, b in ((30, 134, 0, 15, 12), (62, 142, 0, 46, 24), (108, 160, 0, 44, 22), (142, 180, 0, 26, 14), (190, 186, 0, 0, 0))], petala, 6, (0, 0, 1), livre=True, tampa=False, dens=1.6)
src = open(AQUI + '/015_nevagume.py', encoding='utf8').read(); exec(compile(src[src.index("anima_quadrupede(m, 26, bote='garra'"):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, .068, R.p(0, 0, 612)[1], .014); OV[1] = uni(OV[1] * V(.7, .3, 1))
MED = rv.medidas('nevagume', OV[0], OV[1], KO, iris=[[126, 108, 206], [74, 60, 144], [40, 30, 92]], longe=4.4); MED['olho'] = plano(OV, 12)
CARAS = rv.caras(dict(abre=1., bravo=.55, pupila=.8, boca=0, sorriso=0), animado=dict(abre=1.15, bravo=.1), bravo=dict(abre=.9, bravo=1.), assustado=dict(abre=1.2, pupila=.5), triste=dict(abre=.9), piscadinha=dict(abre=1.), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
