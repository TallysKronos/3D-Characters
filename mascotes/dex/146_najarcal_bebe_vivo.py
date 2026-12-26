"""146 Najarcal bebe, refeita do zero pela ficha: cabeca em cunha lisa, queixo em gancho, capuz em concha com bico na testa, pescoco em S, duas voltas de corpo inteirico, corda trancada e meia-lua na ponta; olho azul sem branco e nenhuma boca (o vao do gancho e so forma).
Medidas lidas na ficha com regua (1 ponto = .002475). Do 146 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from vivo import *
import serpente as sp
K = .002475; Y = lambda y: (501 - np.asarray(y, float)) * K; Z = lambda x: (1020 - np.asarray(x, float)) * K
CR, CRE, CRR, TE, TEE, TED, TINTA = map(c1, ('feecd2', 'd5b695', 'b89470', '20a0a4', '157779', '0c5759', '0a1218'))
m = Mascote('Najarcal bebe', (1024, 1024), 11000, min_tri=300)
m.osso('tronco', None, (0, .10, .06)); m.osso('pescoco1', 'tronco', (0, .290, .250)); m.osso('pescoco2', 'pescoco1', (0, .470, .110)); m.osso('cabeca', 'pescoco2', (0, .650, .050)); OV = []
# ---- cabeca em cunha: fatias de tras para a frente (z, topo, base, meia largura)
SZ = np.array([(-.185, .800, .735, .070), (-.165, .850, .706, .118), (-.120, .872, .694, .134), (-.070, .876, .676, .140), (-.020, .868, .654, .138), (.030, .850, .630, .130), (.075, .826, .614, .118), (.112, .797, .605, .103), (.145, .766, .604, .086), (.172, .738, .608, .068), (.193, .712, .616, .049), (.207, .690, .627, .029), (.213, .659, .659, .0)])
def fatia(z, c, b, w):
    o = []; me = b + (c - b) * .40
    for g in np.linspace(0, np.pi, 17): co, si = np.cos(g), np.sin(g); o.append((w * si ** .88 if 0 < g < 3.14 else 0, me + ((c - me) if co > 0 else (me - b)) * np.sign(co) * abs(co) ** 1.0, z))
    return o
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); b = np.interp(z, SZ[:, 0], SZ[:, 2]); t.cor(CRE, (y < b + .004) & (z < .14) | (z < -.10)); t.cor(CRE, (z < .06) & (y > np.interp(z, [-.12, .06], [.80, .838])))
    if OV: d = np.stack([a, y, z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; t.cor(TINTA, (abs(d @ OV[1]) < .035) & poli(u, v, [(.10, .97), (.60, 1.02), (1.46, .74), (1.03, -.05), (.84, .36), (.48, .78)]))
    return t.img
molde(m, 'cabeca', [fatia(*q) for q in SZ], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- queixo em gancho
def queixo(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] > .15) & (t.z < .165) | (t.n[..., 1] < -.75)); return t.img
gx = np.array([(0, .600, -.020, .062, .055), (0, .545, .012, .064, .050), (0, .505, .058, .060, .040), (0, .488, .108, .050, .030), (0, .488, .150, .038, .023), (0, .503, .178, .026, .018), (0, .530, .184, .014, .011), (0, .545, .176, 0, 0)]); sp.Corpo(m, ['cabeca'], [], gx, np.cross(uni(np.gradient(gx[:, :3], axis=0)), V(-1, 0, 0)), n=2).pele(queixo, 12, 1.4)
# ---- corpo: pescoco em S, uma volta em cima, meia volta embaixo e a ponta para tras
E = lambda g, A, B, y, r, z=.075: (A * np.sin(np.radians(g)), y, z + B * np.cos(np.radians(g)), r)
ponta = (0, .232, -.386); P = [(*ponta, .024), (.004, .165, -.362, .046), (.050, .112, -.300, .066), (.128, .094, -.205, .082), E(478, .212, .225, .094, .092), E(445, .220, .232, .096, .097), E(410, .220, .235, .097, .098), E(372, .216, .236, .098, .099), E(334, .210, .232, .104, .101), E(298, .200, .220, .130, .106), E(264, .186, .200, .168, .106), E(228, .176, .184, .206, .100), E(190, .168, .172, .230, .096), E(150, .166, .168, .240, .094), E(110, .164, .164, .243, .094), E(72, .150, .152, .243, .096), E(40, .100, .130, .245, .100), (.018, .270, .186, .103), (0, .318, .166, .096), (0, .378, .118, .088), (0, .440, .058, .078), (0, .505, .008, .070), (0, .575, -.018, .068), (0, .660, -.020, .070)]
nb = 6; bar = [(-q[0], .10, .075 - q[2]) for q in P[:-nb - 2]] + [(-.4, .3, .7), (-.05, .1, 1)] + [(0, .3, 1), (0, .6, 1), (0, .7, 1), (0, .5, 1), (0, .1, 1), (0, 0, 1)]
c = sp.Corpo(m, ['tronco', 'pescoco1', 'pescoco2', 'cabeca'], [(.018, .262, .186), (0, .470, .035), (0, .600, -.02)], P, bar, .05)
def couro_(t):
    t.cor(CR); t.cor(CRE, t.n[..., 1] < -.38); x = c.perto((0, .318, .166)); t.cor(CRE, t.s > c.perto((0, .47, .035)) - .05 * np.cos(np.radians(t.ang))); t.cor(CRR, (t.s > x - .10) & (abs(t.ang - 52 - 60 * np.clip(t.s - x, 0, .2)) < 1.6) & (t.s < x + .16)); return t.img
c.pele(couro_, 14, 1.3)
# ---- capuz em concha
M = np.array([(932, 171), (944, 151), (962, 131), (988, 111), (1015, 100), (1045, 97), (1078, 103), (1108, 120), (1132, 147), (1147, 178), (1150, 210), (1141, 240), (1121, 270), (1093, 294), (1064, 309), (1042, 319)], float)
R = np.array([(934, 171, 0), (956, 153, 10), (978, 142, 24), (1000, 138, 38), (1020, 140, 51), (1040, 148, 63), (1056, 161, 74), (1069, 178, 83), (1079, 197, 88), (1086, 216, 90), (1088, 236, 87), (1085, 255, 78), (1077, 273, 64), (1066, 290, 46), (1053, 306, 28), (1042, 317, 12)], float)
t_ = np.linspace(0, np.radians(112), 8); gc = [[(r[2] / np.sin(t_[-1]) * K * np.sin(a), float(Y(p[1] + (r[1] - p[1]) * (1 - np.cos(a)) / (1 - np.cos(t_[-1])))), float(Z(p[0] + (r[0] - p[0]) * (1 - np.cos(a)) / (1 - np.cos(t_[-1]))))) for a in t_] for p, r in zip(M, R)]
def concha(t):
    f = t.u < .5; t.cor(TE); t.cor(TEE, f & (t.y < np.interp(abs(t.x) / K, [0, 15, 35, 55, 75, 97], Y([318, 305, 280, 252, 232, 221])))); t.cor(TEE, f & (abs(t.x) < .0035)); t.cor(TED, ~f); return t.img
al = almofada(gc, .013, (0, .3, -1)); couro(m, ['cabeca'], al, np.ones(al.shape[:2] + (1,)), concha, 1.6, (0, .72, -.05))
# ---- corda trancada e meia-lua
q_ = [ponta, (0, .300, -.372), (0, .374, -.368), (0, .448, -.376), (0, .505, -.394), (0, .528, -.418)]; m.osso('cauda1', 'tronco', q_[0]); m.osso('cauda2', 'cauda1', q_[2])
def corda(t): t.cor(TE); t.cor(TED, (t.v * 7 + t.u * .9) % 1 < .24); return t.img
Q = suave([(*p, .0195) for p in q_], 3); Q[:, 3] = .0195 + .0022 * np.sin(np.arange(len(Q)) * 2.1)
m.tubo('cauda1', [(*p, p[3]) for p in Q[:8]], corda, 8, (1, 0, 0), livre=True, tampa=False, dens=2.4); m.tubo('cauda2', [(*p, p[3]) for p in Q[6:]], corda, 8, (1, 0, 0), livre=True, tampa=False, dens=2.4)
teal = lambda t: (t.cor(TE), t.cor(TEE, t.n[..., 1] < -.3), t.img)[-1]
for o, p, d in (('cauda1', V(*q_[0]), uni(V(*q_[1]) - V(*q_[0]))), ('cauda2', V(*q_[5]), uni(V(*q_[5]) - V(*q_[4])))):
    for e in (-.013, .013): sp.argola(m, o, p + d * e, d, .024, .0145, teal, 10, 6)
L = np.array([(0, float(Y(y)), float(Z(x)), .027 * min(1, r / 13), r * K) for x, y, r in [(1188, 286, 4), (1205, 288, 9), (1223, 297, 14), (1235, 316, 17), (1233, 338, 15), (1217, 358, 9), (1196, 373, 0)]])
sp.Corpo(m, ['cauda2'], [], L, np.cross(uni(np.gradient(L[:, :3], axis=0)), V(-1, 0, 0)), n=2).pele(lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.30), t.img)[-1], 10, 1.4)
src = open(AQUI + '/146_najarcal_bebe.py', encoding='utf8').read(); exec(compile(src[src.index('P = lambda a, b, c'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); GIRO, A, B = 30, .047, .029; OC, NO = rv.pousa(m, cara, .088, .712, .020); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '0193ed', 'feecd2', '0a1218', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('najarcal_bebe', OC, NO, KO, iris=[[40, 170, 244], [2, 132, 224], [2, 84, 160]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.75, bravo=.3, pupila=.9, boca=0, sorriso=0), bravo=dict(bravo=1.), assustado=dict(pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c_ in CARAS.values(): c_['boca'] = 0      # sem boca: o vao do queixo e so forma
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
