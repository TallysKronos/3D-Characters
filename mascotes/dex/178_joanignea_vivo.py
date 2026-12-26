"""178 Joanignea, refeita do zero: joaninha-piao que flutua, cupula vermelha de sombra unica, borda e mastro de ouro, painel de pipa com flor, olhos ovais dourados na faixa escura, cone de tres degraus e laco de quatro fitas; nao tem boca.
Medidas lidas na prancha de volta (pranchas/178_volta.png), porque a ficha e so pixel art. Do 178 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from medidas import *
from voo import poli
_RU, _OU, _NO, _CR, _PT = ('e8384a', 'ae1c38'), ('f4b030', 'b8741a'), ('3a2c38', '241a24'), ('fdeedc', 'dcbfa8'), ('5c3040', '3a1a28'); RU, RUE, OU, OUE, NO_, NOE, CR, CRE, PT, PTE, TINTA = map(c1, (*_RU, *_OU, *_NO, *_CR, *_PT, '140c14'))
L_ = uni(V(-.42, .62, .66)); luzd = lambda a, b, k=-.05: lambda t: (t.cor(a), t.cor(b, t.n @ L_ < k), t.img)[-1]      # uma cor e uma sombra, com a luz de cima
rubi, ouro, noite, ponta = luzd(RU, RUE), luzd(OU, OUE, .02), luzd(NO_, NOE), luzd(PT, PTE)
K = .0033; q = lambda x, Y, z: (x * K, (318 - Y) * K, z * K); m = Mascote('Joanignea', (1024, 1024), 15000, min_tri=300)
Q = (62, 72, -58); m.osso('tronco', None, q(0, 188, 0)); m.osso('laco', 'tronco', q(*Q)); m.osso('fita1', 'laco', q(68, 70, -63)); m.osso('fita2', 'laco', q(68, 76, -63))
# ---- cupula: borda que sobe em arco na frente e mostra o rosto
R0, RY = 104, 113; bor = lambda h: 208 - 46 * np.maximum(0, np.cos(h * .95)) ** 2.6; hs = np.linspace(-np.pi, np.pi, 33)
def cas(t):
    d = np.stack([t.x / (R0 * K), (t.y - (318 - 205) * K) / (RY * K), t.z / (R0 * K)], -1); d = d / (np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9); s = d @ L_ < .16; t.cor(RU); t.cor(RUE, s)
    for h, e, r in ((36, 42, .25), (-36, 42, .25), (92, 26, .25), (-92, 26, .25), (146, 36, .26), (-146, 36, .26)): h, e = np.radians(h), np.radians(e); t.cor(NO_, np.arccos(np.clip(d @ V(np.sin(h) * np.cos(e), np.sin(e), np.cos(h) * np.cos(e)), -1, 1)) < r)
    return t.img
chapa(m, 'tronco', [[q(R0 * np.cos(e) * np.sin(h), min(bor(h), 205) if i == 0 else 205 - (205 - bor(h)) * (1 - i / 9) ** 1.0 * np.cos(e) - RY * np.sin(e) * (1 - (205 - bor(h)) / RY * np.cos(e) * (1 - i / 9)), R0 * np.cos(e) * np.cos(h)) for h in hs] for i, e in enumerate(np.radians((0, 11, 22, 33, 44, 55, 66, 76, 84, 89.5)))], 4 * K, cas, (0, 1, 0), False, 2.4)
def cil(o, L, c, n=28, dens=1.4, **k): m.tubo(o, [(*q(0, Y, 0), r * K, r * K) for Y, r in L], c, n, (0, 0, 1), dens=dens, livre=True, **k)
# ---- rosto escuro na frente, vermelho atras
def cara(t): h = np.arctan2(t.x, t.z); t.cor(RU); t.cor(RUE, (t.n @ L_ < .2) | (t.y < q(0, 212, 0)[1])); f = abs(h) < 1.72; t.cor(NO_, f); t.cor(NOE, f & ((t.y > q(0, 184, 0)[1]) | (t.y < q(0, 224, 0)[1]))); return t.img
cil('tronco', [(246, 56), (238, 70), (226, 81), (212, 90), (196, 95), (180, 95), (164, 88)], cara, 32, 3., tampa=False)
aro_ = lambda f, r, k: chapa(m, 'tronco', [[q((r(h) + k * np.cos(s)) * np.sin(h), f(h) - k * np.sin(s), (r(h) + k * np.cos(s)) * np.cos(h)) for h in hs] for s in np.radians((130, 90, 45, 0, -45, -90, -130))], .8 * K, ouro, (0, 1, 0), False, 1.2)      # meia rosca: friso torce quando a volta passa pelo lado
aro_(bor, lambda h: R0 + 1, 6.4); baixo = lambda h: 212 + 26 * np.maximum(0, np.cos(h * .88)) ** .8; rb = lambda h: 93 - 19 * np.maximum(0, np.cos(h * .88)); aro_(baixo, rb, 5.2)
# ---- cone de degraus
chapa(m, 'tronco', [[q(r * np.sin(h), Y0 + (baixo(h) - 212) * w, r * np.cos(h)) for h in hs] for Y0, r, w in ((213, 93, 1), (231, 82, .45), (248, 58, 0))], 3 * K, ouro, (0, -1, 0), False, 1.2)
cil('tronco', [(262, 20), (261, 43), (256, 53), (248, 58), (243, 54), (240, 30)], ouro); cil('tronco', [(279, 14), (278, 28), (273, 38), (264, 44), (259, 41), (256, 20)], ouro, 24); cil('tronco', [(294, 8), (293, 18), (289, 24), (280, 29), (276, 26), (273, 12)], ouro, 20); cil('tronco', [(318, 0), (306, 9), (292, 19), (289, 17)], ponta, 16, tampa=False)
# ---- mastro, bracos e painel de pipa
T, F, B, G_, A_ = (0, 58, 0), (0, 160, 104), (0, 203, -106), (0, 88, 46), (20, 94, -16); LB = (67, 146, -66); vara = lambda P, r: friso(m, 'tronco', [q(*x) for x in P], r * K, ouro, False, 8)
vara([F, (0, 128, 92), (0, 104, 68), G_, T], 5.6); vara([T, (0, 80, -48), (0, 112, -86), (0, 156, -107), B], 5.6); vara([T, Q], 5); vara([Q, LB], 5); vara([T, A_], 4.6)
for s in (1, -1): vara([T, (s * 42, 80, -4), (s * 78, 108, -10)], 5); elip(m, 'tronco', q(s * 79, 109, -10), (8.5 * K,) * 3, ouro, False, 12)
for a, r in ((T, 14), (F, 16.5), (B, 16.5), (LB, 10), (G_, 9)): elip(m, 'tronco', q(*a), (r * K,) * 3, ouro, False, 14)
def flor(t): x, y = (t.c - .52) * 1.05, (t.r - .46) * 1.; d, g = np.hypot(x, y), np.arctan2(x, y); f = abs(((g / (2 * np.pi) * 5 + .5) % 1) - .5) * 2; t.cor(CR); t.cor(CRE, t.r < .14); t.cor(RU, d < .30 * (1.04 - .55 * f ** 2)); t.cor(CR, d < .055); return t.img
mx_ = lambda a, b, f: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f); n_ = uni(np.cross(V(*q(*Q)) - V(*q(*T)), V(*q(*A_)) - V(*q(*T))))
for s in (1, -1): chapa(m, 'tronco', [[tuple(V(*q(*mx_(mx_(T, Q, c), mx_(A_, LB, c), r))) + n_ * s * 1.2 * K) for c in (0, .5, 1)] for r in (0, .5, 1)], 1.6 * K, flor, tuple(n_ * s), False, 2.4)
for s in (1, -1): m.placa('tronco', [q(s * 1.5, 60, 2), q(s * 1.5, 88, 46), q(s * 1.5, 100, 4)], lambda t: t.cor(c1('8c7080')).img, None, (s, 0, 0), False, 1., livre=True)
# ---- laco: duas contas e quatro fitas em onda
d_ = uni(V(.78, 0, -.62)); w_ = uni(V(.62, 0, .78)); elip(m, 'laco', q(*Q), (13 * K,) * 3, rubi, False, 14); elip(m, 'laco', tuple(V(*q(*Q)) + d_ * 19 * K), (10 * K,) * 3, rubi, False, 12)
def fita(o, L, c, e):
    c, e = c1(c), c1(e); P = [tuple(V(*q(*Q)) + d_ * s * K + V(0, -y * K, 0) + w_ * z * K) + (w * K,) for s, y, w, z in L]
    lamina(m, o, suave(np.array(P), 2), 2.4 * K, lambda t: (t.cor(c), t.cor(e, (t.r < .26) | (t.c > .60) & (t.r < .74) | (t.r > .86) & (t.c < .3)), t.img)[-1], tuple(w_), 3 * K, False, 2.)
fita('fita1', [(16, -4, 5, 0), (34, -20, 12, 4), (54, -40, 18, -3), (78, -54, 20, 3)], *_RU); fita('laco', [(18, 0, 4, 0), (40, 1, 9, 4), (66, -6, 13, -2), (92, -2, 1, 3)], *_CR); fita('fita2', [(16, 4, 5, 0), (32, 26, 13, 4), (52, 50, 18, -3), (74, 68, 20, 3)], *_RU); fita('fita2', [(46, 62, 6, -4), (50, 84, 10, 1), (62, 104, 11, 5), (70, 116, 5, 2)], *_CR)
src = open(AQUI + '/178_joanignea.py', encoding='utf8').read(); exec(compile(src[src.index('FT = lambda a'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 0, .033, .058; OC, NO = rv.pousa(m, cara, 31 * K, q(0, 205, 0)[1], .02); NO = uni(NO)      # o rosto inclina: olho sem a inclinacao dele fica solto no perfil
from vivo import eixos; GIRO = min(range(-30, 31), key=lambda g: abs(eixos(NO, g)[1][0])); print('giro do olho a prumo', GIRO)
pinta, KO, OLHO = amendoa(m, 'tronco', OC + NO * .002, NO, A, B_, GIRO, 'fcc21c', '3a2c38', '140c14', (-.022, .0015, .0028, .0042, .0050), True)
MED = rv.medidas('joanignea', OC, NO, KO, iris=[[255, 214, 70], [252, 194, 28], [236, 160, 20]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, GIRO, .007, True)
CARAS = rv.caras(dict(abre=2.3, bravo=0, pupila=.02, boca=0, sorriso=0), bravo=dict(abre=1.9, bravo=1.), triste=dict(abre=2., bravo=-.8), desconfiado=dict(abre=1., olharX=0), ferido=dict(abre=.8), dormindo=dict(arco=.3))
for c in CARAS.values(): c.update(boca=0, pupila=.02)      # nao tem boca; olho liso de lanterna
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
