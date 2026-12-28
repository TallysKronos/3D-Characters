"""1044 Fornalodonte, adulto: anfitriao enorme, casco de tijolos de pao com brasa nos vaos, garras de miolo e um forno de lenha no peito, com porta que abre. Numero provisorio.
O volume mora em fornalodonte_corpo.py; cores, olho e movimento da familia em pao_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from pao_vivo import *
import fornalodonte_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Fornalodonte', (1024, 1024), 24000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 320, -70), 0), ('peito', 'quadril', (0, 300, 40), 0), ('cabeca', 'peito', (0, 220, 150), 0), ('queixo', 'cabeca', (0, 234, 160), 0), ('porta', 'peito', (0, 360, mc.fz(0, 358) + 8), 0), ('coxaa', 'quadril', (136, 226, 34), 1), ('aa1', 'coxaa', (190, 300, 82), 1), ('pea', 'aa1', (184, 404, 156), 1), ('coxab', 'quadril', (126, 320, -160), 1), ('peb', 'coxab', (162, 440, -160), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
CAS = ['ba', 'bb', 'bc', 'bd', 'be', 'bf', 'bg', 'bh', 'bi', 'ca', 'cb', 'cc']; T = Telhas(m, A, {k: 'quadril' for k in CAS})
ELM = c1('fccf86')
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(ES); t.cor(ESE, t.n[..., 1] < -.35); casco = (z < np.interp(Y, [100, 160, 210, 330], [130, 70, -20, -149])) & (Y < 330) | (Y < 96); t.cor(FO1, casco); t.cor(FO2, casco & (t.n[..., 1] < .15)); v = t.eh('ventre') & (Y > 236); t.cor(c1('a87f70'), v); t.cor(c1('86604f'), v & ((t.n[..., 1] < -.35) | (z < 60)))
    f = (z > 120) & (t.n[..., 2] > .1); r = np.hypot(b / 56, (Y - 330) / 53); dentro = f & (((Y < 332) & (r < 1)) | ((Y >= 332) & (Y < 360) & (b < 56))); t.cor(FO2, dentro); t.cor(FO3, dentro & (np.hypot(b / 40, (Y - 344) / 40) < 1)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CM); t.cor(CME, t.n[..., 1] < -.62); t.cor(ES, z < 178); t.cor(BL, (z > 200) & (np.hypot((b - 48) / 8, (Y - 213) / 5) < 1)); boca_p(t, b, Y, z > 200, mc.BO, 5, z < 222, (2.6, .9)); return t.img
def braco_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(COX); t.cor(ES, (t.n[..., 1] < -.25) | (t.n[..., 0] * np.sign(a) < -.55) | (Y < 226)); t.cor(PATCH, (t.n[..., 2] > .10) & poli(b, Y, [(112, 250), (134, 228), (170, 240), (182, 262), (166, 300), (128, 306)])); t.cor(ES, t.eh('mao') & (Y > 446)); return t.img
def perna_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(COX); t.cor(ES, (t.n[..., 1] < -.30) | (t.n[..., 0] * np.sign(a) < -.50)); lado = t.n[..., 0] * np.sign(a) > .25; t.cor(COXC, lado & poli(z, Y, [(-232, 330), (-150, 318), (-112, 356), (-128, 420), (-176, 404), (-214, 372)])); t.cor(COXC, (t.n[..., 2] < -.3) & poli(b, Y, [(120, 306), (176, 300), (214, 340), (196, 372), (128, 350)])); return t.img
def garra_t(t): t.cor(PATCH); t.cor(c1('d9a072'), (t.n[..., 1] < -.20) | (t.n[..., 0] * np.sign(t.x) > .62)); t.cor(CML, abs(t.u - .5) < .02); return t.img
def bracel_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CR); t.cor(CRE, (t.n[..., 0] * np.sign(a) < -.35)); t.cor(LD, t.n[..., 1] < -.55); t.cor(LD, (t.v < .16) | (t.v > .80)); t.cor(FB, (t.v > .74) & (t.v < .80)); d = abs(b - 190) / 9 + abs(Y - 318) / 26; t.cor(FB, (z > 130) & (d < 1)); return t.img
def tij_(t, f=None): return t.img
TJ = lambda k: laje_(A, k, None, False, (CR, LD, LDE), 2.)
def porta_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(c1('d2620e')); r = np.where(Y < 332, np.hypot(b / 46, (Y - 332) / 44), b / 46); t.cor(FO1, (r < 1) & (Y < 354)); t.cor(LDE, t.v > .80); flor_(t, a, Y - 322, 31, onde=t.v < .8); return t.img
def soleira_(t): a, Y, z = P_(A, t); t.cor(CR); t.cor(LD, (t.n[..., 1] < -.3) | (t.v > .75)); t.cor(LD, (abs((a / 26. + .5) % 1 - .5) < .035) | (Y < 361)); return t.img
FO = {**T.folhas(A), 'elmo': u1('cabeca', laje_(A, 'elmo', (0, .02, 30), False, (ELM, LD, LDE), beira=-1.), 2.), 'espinho': u1('cabeca', laje_(A, 'espinho', None, False), .9), 'bochecha': u1('cabeca', laje_(A, 'bochecha', None, False), .9), 'tijolo': u1('peito', None, 1.), 'porta': u1('porta', porta_, 1.5), 'soleira': u1('peito', soleira_, 1.), 'lingua': u1('queixo', liso(LG, LGE, -.35), 1.), 'dente': u1('cabeca', liso(BR, CML, -.4), .5), 'garra': u1('pea', garra_t, 1.), 'unha': u1('peb', liso(PATCH, c1('d9a072'), -.3), .7), 'bracel': u1('aa1', bracel_, 1.)}
FO['tijolo'] = u1('peito', lambda t: (t.cor(CR), t.cor(FB, (t.v > .46) & (t.v < .52)), t.cor(LD, t.v > .52), t.cor(LDE, (t.v > .52) & (t.n[..., 1] < -.3)), t.img)[-1], 1.)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return 'peito' if nome == 'ventre' and z > 0 else 'quadril'
    if parte == 'braco': return 'pea' if nome == 'mao' or Y > 390 else 'coxaa' if Y < 270 else 'aa1'
    return 'cabeca' if parte == 'cabeca' else ('coxab' if Y < 410 else 'peb')
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, .8), cabeca=(cabeca_, 2.2), braco=(braco_, .8), perna=(perna_, .7)), FO); pedras(m, A, dict(dobra='peito'), dict(dobra=[c1(x) for x in ('8d6a58', '6b4c43', '553c36', '43302c', '33231f')]), fio=1.); fecha_labio(m, A, PL, 'cabeca', 224, 248, 23, 195, cai=12)
pesap(m, A, PL, 'corpo', ('quadril', 'peito'), lambda a, Y, z: [suave_((z - 20) / 100) * suave_((230 - abs(a)) / 60)])
AN = dict(ba=.0, bb=.05, bc=.05, bd=.12, be=.15, bf=.22, bg=.12, bh=.2, bi=.26, ca=.10, cb=.18, cc=.26)      # o calor corre da frente para tras
respira = lambda t, f=1.: T.sai({k: .016 * f * S(t, 1, .1 - v) for k, v in AN.items()}); casco = lambda h=0., g=0.: T.sai({k: h * (1 - .5 * v / .26) for k, v in AN.items()}) | T.gira({k: g for k in AN})
CB = lambda x=0, y=0, z=0, h=0., f=0.: {'cabeca': (x, y, z), '@~cabeca': (0, h, f, 0, 1)}; PT_ = lambda x=0, y=0, z=0, h=0.: {'peito': (x, y, z), '@~peito': (0, h, 0, 0, 1)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; PO = lambda g=0: {'porta': (g, 0, 0)}
M = Rocha(m, ['a_E', 'a_D', 'b_E', 'b_D'], {'a_E': 0, 'b_D': .10, 'a_D': .5, 'b_E': .60}, .44, respira); M.estica('a', ('aa1',), [.42]); dois_ = lambda x, y, z, g=0: {**M.pe('a_E', x, y, z, g), **M.pe('a_D', -x, y, z, g)}
def golpe(Z):                                                              # empina, junta calor no casco e desaba com as seis garras
    arma = {**M.no, 'pos': (0, .22, -.30), **dois_(.02, .85, .10, -24), **Q(-15), **CB(9), **PT_(-3), **casco(.05, 5)}; bate = {**M.no, 'pos': (0, -.20, .36), **dois_(-.02, 0, .50), **Q(9), **CB(-9, 0, 0, .03), **PT_(2), **casco(-.012, -1)}
    return cena((0, Z), (.14, {**M.no, 'pos': (0, -.10, .02), **Q(3), **CB(4)}), (.38, arma), (.47, {**arma, **dois_(.02, .90, .08, -27), **casco(.06, 6)}), (.58, bate, 'bate'), (.68, {**bate, 'pos': (0, -.24, .32), **casco(.045, 4)}), (.84, {**M.no, 'pos': (0, -.04, .12), **dois_(0, .05, .16, -3), **casco(.012, 1)}), (1, Z))
M.clipes(dict(espera=3.6, andar=1.5, ataque=1.8, dano=1.1, vitoria=2.0, queda=2.6), golpe, .60, vit=lambda t, h, g: {'salto': .08 * h, 'pos': (0, .24 * h - .16 * g, 0), **CB(-12 * h, 0, 4 * S(t)), **casco(.05 * h, 5 * h), **PO(26 * h)}, fim={**CB(10, 6, 3, -.05), 'quadril': (3, 0, 2), **casco(-.014, -1), 'pos': (0, -.36, .05)}, dor=casco(.03, 6)); rv.fecha_boca(m)
# natural: finca as garras, abre a porta do forno e regula o calor levantando os tijolos em onda. reacao (filhote com frio): abaixa o peito, abre so uma fresta e abriga o lado exposto com o braco
def calor(x, h=.055, g=6.): return T.sai({k: h * float(suave_(1.3 - abs(x - v / .26 * 2.) * .9)) for k, v in AN.items()}) | T.gira({k: g * float(suave_(1.3 - abs(x - v / .26 * 2.) * .9)) for k, v in AN.items()})
finca = {**dois_(.03, 0, .07), 'pos': (0, -.10, .05), **Q(3), **CB(4)}; aberto = {**finca, 'pos': (0, .05, -.04), **Q(-4), **CB(-8), **PT_(-3), **PO(88)}
M.gesto('natural', 120, (8, {**M.pe('a_E', .03, .22, .06, -12), 'pos': (-.03, .02, 0), **CB(3, 5)}), (13, {**M.pe('a_E', .03, 0, .07), 'pos': (-.01, -.05, .02), **CB(3, 3)}, 'cai'), (19, {**M.pe('a_E', .03, 0, .07), **M.pe('a_D', -.03, .22, .06, -12), 'pos': (.03, .02, .02), **CB(3, -5)}), (24, finca, 'cai'), (38, {**aberto, **PO(62), **CB(-2), **calor(-.6)}), (48, {**aberto, **PO(94), **calor(.1)}), (58, {**aberto, **CB(-9, 6), **calor(.8)}), (67, {**aberto, **CB(-8, -4), **calor(1.4)}), (77, {**aberto, **CB(-5), **PO(80), **calor(2.1)}), (92, {**finca, 'pos': (0, -.02, .02), **CB(5), **PO(-1), **calor(3.0)}, 'cai'), (97, {**finca, 'pos': (0, -.03, .02), **CB(4), **PO(5)}), (102, {**finca, 'pos': (0, -.02, .01), **PO(0)}), (112, {'pos': (0, .02, 0), **CB(-2)}))
abriga = {**M.pe('a_E', -.26, 0, .32, 0), **M.pe('a_D', -.05, 0, .10), 'pos': (.06, -.26, .10), **Q(5, -5, -3), **CB(15, 13, 5, -.06), **PT_(3, 0, 0, -.03), **PO(34), **casco(.018, 1.5)}
M.gesto('reacao', 60, (5, {**CB(6, 9), 'pos': (0, .03, 0)}), (13, {**M.pe('a_E', -.12, .26, .20, -12), 'pos': (.02, -.06, .03), **Q(1, -2, -1), **CB(11, 11, 3), **PO(8)}), (20, {**abriga, 'pos': (.05, -.18, .08)}, 'cai'), (27, abriga), (36, {**abriga, 'pos': (.06, -.24, .10), **CB(17, 15, 6, -.06), **casco(.026, 2.5)}), (43, {**abriga, **CB(14, 12, 5, -.05)}), (52, {**M.pe('a_E', -.10, .20, .14, -8), 'pos': (.02, -.05, .02), **CB(4, 5), **PO(4)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'fornalodonte', 27, 199, 17, 16, 16, volta='fedea6', solta=(1.1, .5, 1.), fecha=8, dx=.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.7, 1.3, 1., .64), folga=2))
