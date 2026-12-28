"""1050 Marasqui, montaria da linha do batuque: siri de carapaca azul em ondas, seis patas em lamina, duas pincas compridas e uma sela de ouro com estribos. Vigilante. O outro caminho do Batuqueiro. Numero provisorio.
O volume mora em marasqui_corpo.py; cores, olho e movimento da linha em batuque_vivo.py. O osso 'assento' e o quadril de quem monta, preso ao tronco."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import marasqui_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Marasqui', (1024, 1024), 26000, min_tri=300); PT = mc.PT
for n_, pai, c, d in (('quadril', None, (0, 215, -20), 0), ('cabeca', 'quadril', (0, 205, 100), 0), ('assento', 'quadril', (0, 88, 0), 0), ('estribo', 'quadril', (124, 240, 33), 1), ('garra', 'quadril', (104, 228, 96), 1), ('pinca', 'garra', (166, 266, 126), 1), ('dedo', 'pinca', (166, 284, 176), 1), *[q for k, (h, j, c, q_) in PT.items() for q in (('coxa' + k, 'quadril', h, 1), ('pe' + k, 'coxa' + k, c, 1))]): m.osso(n_, pai, p(*c), *([True] if d else []))
AZ, AZE, AZL = map(c1, ('27457f', '1a2c56', '7fa3d6'))      # o azul desta forma e mais fundo
LJ, LJE, LJF, LJC = map(c1, ('f6a623', 'cc7a12', '8a4e0c', 'ffcf62'))
def corpo_(t): a, Y, z = P_(A, t); t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.05) | (Y > 214)); v = Y > 252; t.cor(CJE, v); return t.img
CRO = [(-1, 275), (-1, 120), (16, 130), (52, 140), (84, 120), (90, 160), (66, 214), (48, 226), (20, 240), (0, 254)]
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(MR_); t.cor(MRE_, (t.n[..., 1] < -.45) | (Y > 236) & (z < 200)); fr = z > 120; t.cor(CJ, fr & (Y < I(b, [0, 10, 30, 52, 70], [242, 232, 204, 180, 164])) & (Y > I(b, [0, 14, 30, 52, 74], [150, 178, 186, 164, 152])))
    q = (z > 170) & (Y > I(b, [0, 10, 24, 44], [251, 246, 241, 238])); t.cor(CJ, q); t.cor(CJE, q & (t.n[..., 1] < -.55)); return t.img
def carapaca_(t):
    a, Y, z = P_(A, t); fora = t.v < .487; b = abs(a); t.cor(AZ); t.cor(AZE, ~fora | (t.n[..., 1] < .30)); t.cor(AZL, fora & (b < 2.6) & (z < -92) & (z > -158)); t.cor(AZL, fora & (t.n @ uni(V(-.42, .80, -.30)) > .992) & (z < -40)); g = abs(t.v - .487) < .036; t.cor(CJ, g); t.cor(CJE, g & ((t.v > .487) | (t.n[..., 1] < -.2)))
    x = b - 40 - 16 * np.sin((z - 60) / 26.); t.cor(CJ, fora & (z > 66) & (z < 142) & (abs(x) < 3.2)); return t.img
def lamina_(t):
    a, Y, z = P_(A, t); c, s = np.cos(2 * np.pi * t.u), np.sin(2 * np.pi * t.u); t.cor(VM); t.cor(VME, (t.n[..., 1] < -.62) | (t.n[..., 0] * np.sign(a) < -.50)); beira = I(z, [110, 170, 245, 300, 345, 395, 440, 473], [318, 346, 365, 367, 364, 368, 380, 392]); f = Y > beira; t.cor(CJ, f); t.cor(CJE, f & (t.n[..., 1] < -.80)); fora = t.n[..., 0] * np.sign(a) > -.05
    x, y = -(z - 196), Y - 300; t.cor(CJ, fora & (np.hypot(x, y) < 37)); caracol(t, x, y, 38, 250, 1.35, .13, -1, VM, fora)
    for q in ((252, 326), (285, 337), (316, 346)): t.cor(PT_, fora & oval(z, Y, q, 10.5, 12.5))
    t.cor(VML, (c > .93) & (s * np.sign(a) > -.1) & (t.v > .16) & (t.v < .70)); return t.img
def pe_(t): t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.10) | (t.n @ uni(V(-.55, .2, .35)) < -.25)); t.cor(AZL, (t.n @ uni(V(-.30, .62, .72)) > .962) & (t.v > .12) & (t.v < .7)); return t.img
def sela_(t): t.cor(LJ); t.cor(LJE, (t.n[..., 1] < .10)); t.cor(LJF, t.n[..., 1] < -.25); return t.img
couro_ = liso(LJ, LJE, -.05, LJC, .96)
FO = {'coroa': u1('cabeca', mecha_, 1.), 'mecha': u1('cabeca', mecha_, 1.), 'carapaca': u1('quadril', carapaca_, 1.2), 'bracop': (('quadril', 'garra'), (.08,), pe_, .9), 'lamina': u1('pinca', lamina_, 1.6), 'dedo': (('pinca', 'dedo'), (.18,), liso(VM, VME, -.35, VML, .985), 1.), 'sela': u1('quadril', sela_, 1.), 'beira': u1('quadril', couro_, .9), 'correia': u1('quadril', couro_, .9), 'cinta': u1('quadril', couro_, .8), 'estribo': u1('estribo', couro_, .9), 'rebite': u1('quadril', liso(CJ, CJE, -.2), .6)}
for k in PT: FO.update({'coxa' + k: u1('coxa' + k, pe_, .8), 'junta' + k: u1('quadril', azul_, .6), 'pe' + k: u1('pe' + k, pe_, .9), 'punho' + k: u1('pe' + k, creme_, .7)})
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'cabeca' if parte == 'cabeca' else 'quadril', dict(corpo=(corpo_, .8), cabeca=(cabeca_, 2.2)), FO)
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; GA = lambda x=0, y=0, z=0: lados('garra', (x, y, z)); PI = lambda x=0, y=0, z=0: lados('pinca', (x, y, z)); DE = lambda x=0, y=0: lados('dedo', (x, y, 0)); ESb = lambda x=0, z=0: lados('estribo', (x, 0, z))
so = lambda l, o, x=0, y=0, z=0: {f'{o}_{l}': (x, y if l == 'E' else -y, z if l == 'E' else -z)}
def mexe(t, f): return {**GA(-2 * f - 1.6 * f * S(t, 1, -.1), 1.2 * f * S(t, 1, .1), 0), **PI(-1.4 * f * S(t, 1, -.24), 1.2 * f * S(t, 1, -.05), 0), **DE(-2.5 * f * max(0, S(t, 1, .3))), **ESb(3 * f * S(t, 1, -.25), 1.5 * f * S(t, 1, -.2)), 'cabeca': (1.2 * f * S(t, 1, -.15), 0, 0)}
FALTA = {}
class Pernado(Caranguejo):
    """Caranguejo de coxa e canela rigidas: a ponta da pata fica no lugar e a junta dobra (o motor comum estica a canela como pistao, e aqui ela descolava da coxa)."""
    def resolve(s, ps):
        ps = dict(ps); R = {o: quat(v) for o, v in ps.items() if o in s.nomes}; gq = R.get('quadril', quat((0, 0, 0))); r = s.p['quadril']; pos = V(*ps.get('pos', (0, 0, 0))); falta = 0
        for k in s.pn:
            x, y, z, *_ = ps.get('@' + k, (0, 0, 0, 0, 1)); h, c, q = s.p['coxa' + k], s.p['pe' + k], s.ponta[k]; A0, B0 = c - h, q - c; la, lb = np.linalg.norm(A0), np.linalg.norm(B0); H = gira_v(gq, h - r) + r + pos; v = q + V(x, y, z) - H; d = np.linalg.norm(v); D = np.clip(d, abs(la - lb) + .004, (la + lb) * .998); falta = max(falta, abs(d - D)); u = v / d
            w = gira_v(gq, A0); pl = w - u * (w @ u); pl = pl / np.linalg.norm(pl); e = (la * la + D * D - lb * lb) / (2 * D); A1 = u * e + pl * np.sqrt(max(0, la * la - e * e)); B1 = u * D - A1; n0, n1 = uni(np.cross(A0, B0)), uni(np.cross(A1, B1))
            def gira(a, b): g = vira(uni(a), uni(b)); return qmul(vira(gira_v(g, n0), n1), g)
            G1, G2 = gira(A0, A1), gira(B0, B1); R['coxa' + k] = qmul(inv(gq), G1); R['pe' + k] = qmul(inv(G1), G2)
        FALTA['pior'] = max(FALTA.get('pior', 0), falta); return {**R, 'pos': tuple(pos), 'salto': float(ps.get('salto', 0))}
Pernado.ponta = {k + l: V(*p(*q_)) * ((1, 1, 1) if l == '_E' else (-1, 1, 1)) for k, (h, j, c, q_) in PT.items() for l in ('_E', '_D')}
def mede(nome, dur, pose, fps=24, _anim=m.anim): FALTA['pior'] = 0; _anim(nome, dur, pose, fps); FALTA[nome] = FALTA.pop('pior')
m.anim = mede
M = Pernado(m, [k + s for k in PT for s in ('_E', '_D')], {'f_E': 0, 'm_D': .04, 't_E': .08, 'f_D': .5, 'm_E': .54, 't_D': .58}, .25, mexe)
def golpe(Z):                                                              # recolhe e abre as pincas, avanca e fecha as duas numa tesourada
    vai = lambda z, y=0.: {'@' + k: (0, y, z, 0, 1) for k in M.pn}            # todas as patas juntas: bote curto, sem arrastar
    arma = {**M.no, 'pos': (0, -.06, -.09), **Q(-6), **CB(5), **GA(-12, 16, 0), **PI(-10, 20, 0), **DE(-16), **ESb(8)}; bate = {**vai(.27), 'pos': (0, -.05, .34), **Q(4), **CB(-7), **GA(-8, -4, 0), **PI(-3, -15, 0), **DE(-18), **ESb(-14)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'pos': (0, -.075, -.10), **GA(-14, 19, 0)}), (.47, {**vai(.13), 'pos': (0, .0, .13), 'salto': .10, **Q(-3), **CB(0), **GA(-12, 8, 0), **PI(-8, 4, 0), **DE(-20), **ESb(6)}), (.57, bate, 'cai'), (.63, {**bate, **DE(9), 'pos': (0, -.075, .35)}, 'bate'), (.73, {**bate, **DE(4), 'pos': (0, -.05, .30), **ESb(8)}), (.85, {**vai(.12), 'pos': (0, .0, .13), 'salto': .06, **Q(-2), **GA(-5, 2, 0), **ESb(-4)}), (1, Z))
M.clipes(dict(espera=3., andar=.92, ataque=1.45, dano=1., vitoria=1.5, queda=2.1), golpe, .50, vit=lambda t, h, g: {**GA(-26 * h, 10 * h, 0), **PI(-20 * h, 6 * h, 0), **DE(-18 * h + 14 * g), **CB(-8 * h, 0, 5 * S(t)), **ESb(-10 * h)}, fim={**GA(-7, 12, 0), **PI(-15, 8, 0), **DE(3), **CB(12, 5, 5), **ESb(0, -6)}, dor={**{'@' + k: (0, .05, -.20, 0, 1) for k in M.pn}, **GA(-10, 12, 0), **PI(-6, 6, 0), **DE(-12), **CB(-9, -8, 6)})
# natural: vigia os dois lados e estala uma pinca de cada vez. reacao: ergue as pincas em guarda e abaixa a sela, convidando a montar
olha_ = lambda e: {**Q(0, 5 * e, 0), **CB(-3, 20 * e, 4 * e)}
M.gesto('natural', 120, (14, olha_(1)), (24, {**olha_(1), **so('E', 'garra', -13, 5), **so('E', 'pinca', -9, 4), **so('E', 'dedo', -18)}), (30, {**olha_(1), **so('E', 'garra', -12, 5), **so('E', 'pinca', -7, 4), **so('E', 'dedo', 9)}, 'bate'), (42, {**olha_(1), **CB(3, 16, 2)}), (60, olha_(-1)), (70, {**olha_(-1), **so('D', 'garra', -13, 5), **so('D', 'pinca', -9, 4), **so('D', 'dedo', -18)}), (76, {**olha_(-1), **so('D', 'garra', -12, 5), **so('D', 'pinca', -7, 4), **so('D', 'dedo', 9)}, 'bate'), (90, {**olha_(-1), **CB(3, -16, -2)}), (106, {**CB(4, 0, 0), 'pos': (0, -.03, 0)}))
baixa = {'pos': (0, -.26, -.02), **Q(3), **CB(-10), **GA(-6, 9, 0), **PI(-9, 6, 0), **ESb(-3)}
M.gesto('reacao', 78, (10, {'pos': (0, .03, -.05), **Q(-5), **CB(-4), **GA(-22, 8, 0), **PI(-14, 5, 0), **DE(-14)}), (17, {'pos': (0, .02, -.04), **Q(-4), **CB(-4), **GA(-20, 8, 0), **PI(-12, 5, 0), **DE(8)}, 'bate'), (32, baixa), (46, {**baixa, **CB(-6, 0, 9), 'pos': (0, -.27, -.02)}), (56, {**baixa, **CB(-8, 0, 7)}), (68, {'pos': (0, -.08, 0), **CB(-3)}))
print('ponta da pata longe do alvo, no pior quadro (mm):', {k: round(x * 1000) for k, x in FALTA.items()}); rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'marasqui', 'cabeca', 33, 222, 22, 14, 32, foco=(-.16, .0), pup=(.24, .66), brilho=(.12, .34, .12, .22), solta=(1., .5, 1), iris=((255, 220, 50), (252, 200, 24), (240, 160, 14)))
m.encaixes = [*getattr(m, 'encaixes', []), 'assento']
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p(.9, 1.9, .55, -.3), folga=2))
