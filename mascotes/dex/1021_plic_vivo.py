"""1021 Plic, bebe: gota de orvalho que vive de boca aberta para cima, com a lingua esticada atras do primeiro pingo. Ansioso. A boca ja nasce aberta: quem se mexe e a lingua. Numero provisorio.
O volume mora em plic_corpo.py; cores e gestos da familia em orvalho_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from orvalho_vivo import *
import plic_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Plic', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 538, 0)), ('cabeca', 'quadril', (0, 450, 0)), ('li1', 'cabeca', (0, 296, 140)), ('li2', 'li1', (0, 236, 190)), ('li3', 'li2', (0, 130, 176)), ('li4', 'li3', (-28, 54, 208))): m.osso(n_, pai, p(*c))
def corpo_(t):
    a, Y, z = P_(A, t); s = a; a = abs(a); r = np.hypot(a, z); t.cor(PL_); t.cor(PLE, Y > 352 + 78 * np.cos(np.pi * np.clip(1 - r / 236, 0, 1) * .5) ** 2 - 60 * (r / 236) ** 4 + .0 * z); t.cor(PL_, Y > 519)
    for x, y, zz, w, h, g in ((-186, 352, 150, 13, 27, 0), (-150, 470, 170, 30, 17, 26), (164, 458, 160, 33, 19, -34), (150, 215, -40, 18, 32, -24), (62, 218, -150, 58, 26, 24), (-160, 330, -140, 13, 24, 20), (190, 455, -110, 34, 24, -30), (-150, 462, -170, 32, 18, 26)):
        n = uni(V(x / 230, -(y - 400) / 145, zz / 230)); d = np.stack([s - x, Y - y, z - zz], -1); q = np.radians(g); e = uni(np.cross((0, 1., 0), V(n[0], 0, n[2]))); u = d @ e; v = d[..., 1]; t.cor(PLC, (((u * np.cos(q) + v * np.sin(q)) / w) ** 2 + ((v * np.cos(q) - u * np.sin(q)) / h) ** 2 < 1) & (np.linalg.norm(d, axis=-1) < 75))
    f = (np.hypot(a / 156, (Y - 272) / 117) < 1) & (z > 8); t.cor(NG, (np.hypot(a / 159.5, (Y - 272) / 120.5) < 1) & (z > 5)); t.cor(CA, f); b = t.eh('boca'); t.cor(BOE, b); t.cor(c1('541424'), b & (z < 120)); return t.img
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(corpo_, 1.5)), dict(lingua=(('li1', 'li2', 'li3'), (.30, .56), ling_, 1.2)))
cadeia(m, 'li1', [(0, 'li1'), (.26, 'li1'), (.44, 'li2'), (.66, 'li3'), (.88, 'li4'), (1, 'li4')])
pesa(m, A, 'quadril', ('cabeca', 'quadril'), lambda a, Y, z: [suave_((Y - 330) / 180)], True); M = Maquina(m, {}); no = M.no
CB = lambda y=0, x=0, g=0, z=0, dz=0.: {**D_('cabeca', 0, y, dz), 'cabeca': (x, g, z)}; L = lambda a=0, b=0, c=0, d=0, s=0., y=0: {'li1': (a, y, 0), 'li2': (b, y, 0), 'li3': (c, y, 0), 'li4': (d, y, 0), **D_('li2', 0, s * .5, 0), **D_('li3', 0, s, 0)}
esp = lambda t: {**no, **CB(-.004 + .012 * S(t), 1.4 * S(t, 1, .1), 2 * S(t, 1, .3), 1.6 * S(t, 1, .15)), 'li1': (1.5 * S(t, 1, -.05), 0, 2 * S(t, 1, .1)), 'li2': (2.5 * S(t, 1, -.1), 0, 3 * S(t, 1, 0)), 'li3': (4 * S(t, 1, -.17), 0, 4 * S(t, 1, -.08)), 'li4': (6 * S(t, 1, -.25), 0, 5 * S(t, 1, -.16))}; Z = esp(0)
def andar(t): h, g = max(0., S(t)), max(0., -S(t)); return {'salto': .10 * h, 'quadril': (7 * S(t, 1, .1), 0, 0), **CB(.045 * h - .055 * g, -4 * g), **L(4 * h - 5 * g, 8 * h - 8 * g, 12 * S(t, 1, -.12), 14 * S(t, 1, -.2), .02 * h)}
arma = {'pos': (0, 0, -.03), 'quadril': (-13, 0, 0), **CB(-.050, -6, dz=-.02), **L(-8, -14, -18, -14, -.02)}; chico = {'pos': (0, 0, .07), 'quadril': (17, 0, 0), **CB(.040, 6, dz=.03), **L(18, 32, 20, -6, .05)}      # joga a lingua para tras e bate com ela para a frente
ataque = cena((0, Z), (.27, arma), (.36, {**arma, **CB(-.058, -8, dz=-.025), **L(-10, -17, -22, -18, -.025)}), (.49, {**CB(-.01, 0), **L(3, 6, -4, -20, .01)}), (.60, chico, 'bate'), (.70, {**chico, **L(16, 28, 10, -20, .02)}), (.84, {**CB(-.020), **L(-4, -6, -8, -8)}), (1, Z))
susto = {'pos': (0, 0, -.06), 'quadril': (-16, 6, 7), **CB(-.055, -4), **L(-8, -14, -20, -20)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {'pos': (0, 0, -.05), 'quadril': (6, -4, -6), **CB(.035), **L(6, 10, 14, 12)}), (.66, {'pos': (0, 0, -.02), 'quadril': (-2, 0, 3), **CB(-.018), **L(-3, -5, -6, -6)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .17 * h, 'quadril': (-4 * h, 0, 9 * S(t)), **CB(.055 * h - .060 * g, 0, 12 * S(t, 1, .1)), **L(-3 * h, 6 * S(t, 2, -.1), 10 * S(t, 2, -.18), 14 * S(t, 2, -.26), .035 * h, 5 * S(t, 2, .2))}
fim = {'quadril': (5, 0, 0), **CB(-.105, 6, 0, 10), **L(24, 44, 40, 20, -.03)}
queda = cena((0, Z), (.12, susto, 'bate'), (.32, {'salto': .03, 'quadril': (-6, 0, -9), **CB(.045, -6), **L(-6, -8, -10, -8)}), (.52, {**fim, **CB(-.125, 8, 0, 12)}, 'cai'), (.64, {**fim, **CB(-.080, 5, 0, 7), **L(20, 38, 32, 12, -.03)}, 'bate'), (.76, fim), (1, fim))
M.faz(dict(espera=2.4, andar=.7, ataque=1.35, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: estica a lingua atras de uma gota, encurva o topo e quica ao engolir. reacao (primeiro pingo): aponta a lingua para cima
busca = {'quadril': (6, 0, -5), **CB(.040, 7, 0, -6, .015), **L(6, 8, 6, -22, .085, -5)}; gole = {**CB(-.060, -5), **L(-4, -12, -26, -34, -.045)}
M.gesto('natural', 72, (8, {**CB(-.028, -3), **L(-3, -6, -10, -8, -.02)}), (14, {**CB(-.034, -4, 8), **L(-4, -8, -12, -10, -.025)}), (26, {'quadril': (3, 0, -3), **CB(.022, 4, 0, -3), **L(3, 5, 6, -10, .05, -3)}), (40, busca), (43, {**busca, **L(7, 9, 9, -14, .092, -6)}), (46, busca), (54, gole, 'bate'), (59, {'salto': .055, **CB(.040, 2), **L(0, -4, -14, -20, .01)}), (63, {**CB(-.038, 0), **L(0, 2, 4, 6, -.01)}, 'cai'), (67, {'salto': .012, **CB(.014), **L(0, -2, -4, -4)}))
mira = {'quadril': (-5, 0, 0), **CB(.034, -5), **L(-4, -3, -12, -46, .070)}
M.gesto('reacao', 36, (4, {**CB(-.030, -3), **L(-2, -4, -10, -14, -.02)}, 'bate'), (10, {**mira, **L(-3, -3, -8, -36, .055)}), (16, mira), (21, {**mira, **CB(.030, -5, 0, 3), **L(-4, -5, -14, -48, .066)}), (29, {**CB(-.012), **L(0, 2, 2, -8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'plic', 85, 237, 31, 40, -8, volta='faf5ee', parte='corpo', z1=300, iris=AZUL, folga=(1.10, 1.08)); cheia(MED, .58, .86)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(0., 1.75, 1.35), folga=2))
