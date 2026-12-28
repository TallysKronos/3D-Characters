"""1052 Abissonda, montaria: tubarao-martelo abissal que nada no ar, com dois sinos no lugar das nadadeiras, cauda em lua dupla, fitas e cabine de bolha. Numero provisorio.
O volume mora em abissonda_corpo.py. A bolha e transparente e vai em 1052_abissonda_bolha.glb: filha do osso 'bolha' (dobradica de tras; girar X para tras abre). Osso 'assento' = quadril de quem monta, filho do tronco."""
import json, os, struct, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from nectar_vivo import Flor, elos
from goma_vivo import cadeia
import abissonda_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Abissonda', (2048, 2048), 32000, min_tri=300)
AZ, AZE, TU, TUL, TUE, CR, CRE, OU, OUE, OUL, FI, FIE, JD, JDL, JDE, BM = map(c1, ('1d3073', '131f4d', '17b3ba', '62e2dc', '0d7f95', 'f6dfbf', 'cfaa8f', 'f3a821', 'b86a12', 'ffdc6e', 'dc2233', '9d1431', '2cdcc0', 'c8fff2', '14a08f', '4e0f24')); PT2 = c1('0e1233')
DOB = (0, 243, -88); ASS = (0, 258, -20)
for n_, pai, c, d in (('quadril', None, (0, 300, 10), 0), ('cabeca', 'quadril', (0, 300, 120), 0), ('cauda1', 'quadril', (0, 304, -120), 0), ('cauda2', 'cauda1', (0, 286, -222), 0), ('cauda3', 'cauda2', (0, 226, -296), 0), ('lua', 'cauda3', (4, 160, -311), 1), ('sino', 'quadril', tuple(mc.T0), 1), ('badalo', 'sino', tuple(mc.P0), 1),
                      ('bolha', 'quadril', DOB, 0), ('assento', 'quadril', ASS, 0), ('borla', 'quadril', (92, 256, -94), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corrente_(nome, pai, L, fr):
    a = pai; R = [(0, pai)]
    for i, (f, q) in enumerate(zip(fr, elos(A, L, fr))): m.osso(f'{nome}{i + 1}', a, p(*q), True); a = f'{nome}{i + 1}'; R.append((f if i else 0, a + '_E'))
    return R[1:]
CF = corrente_('f', 'quadril', mc.F1, (.02, .28, .52, .76)); CG = corrente_('g', 'quadril', mc.F2, (.02, .28, .52, .76))
m.encaixes = ('assento', 'bolha')
# ---- pintura
def crista(x, passo):
    """Beira de onda: sobe devagar e quebra; devolve altura 0..1."""
    f = (x / passo) % 1; return np.where(f < .74, (f / .74) ** 1.8, (1 - f) / .26 * .9)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); c, w, h = [I(-z, [-q[0] for q in mc.CO], [q[i] for q in mc.CO]) for i in (1, 2, 3)]; k = np.degrees(np.arctan2(b / w, (Y - c) / h))
    t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.35) | (Y > 262) & (b < 56) & (abs(z) < 62) & (t.n[..., 0] * np.sign(a) < .1) & (Y < 345) & (Y > 250) & (t.n[..., 1] > -.2) & (b < 50))
    tz = z < -262; lim = np.where(tz, 60, 58 + 34 * crista(-z + 14, 66.)); claro = (k < lim) & (z < 20) & (z > -300); f = ((-z + 14) / 66.) % 1
    claro &= ~((np.hypot((f - .86) * 66, (k - 66) * .9) < 9) & (z < -30)); meio = (b < 2 + 20 * np.clip((-z - 110) / 150, 0, 1)) & (z < -110); dente = (z < -110) & (k < 24 + 20 * serra(-z / 40.)) & (b < w * .75); claro &= ~(meio | dente)
    claro |= (z >= 20) & (k < 62); t.cor(CR, claro); t.cor(CRE, claro & (t.n[..., 1] < -.72) & (z > -110)); t.cor(TU, (b < 5) & (Y < c) & (z < -112) & (z > -300)); return t.img
FAIXA = [(-1, 312), (14, 308), (35, 300), (56, 292), (90, 288), (125, 292), (150, 299), (150, 248), (138, 257), (108, 261), (73, 258), (55, 264), (42, 271), (20, 287), (-1, 298)]
def cabeca_(t):
    """Faixa turquesa em V sobre a testa azul, barriga creme com labaredas, boca e os dois olhinhos de cima da boca."""
    a, Y, z = P_(A, t); b = abs(a); t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.45); mart = (b > 66) & (z > 120)
    cl = (Y > 300 + b * .03) & (z > 60) & ~(mart & (b > 80)) & (b < 86); t.cor(CR, cl); t.cor(CRE, cl & (t.n[..., 1] < -.60))
    t.cor(AZ, cl & (z < 236) & poli(b, Y, [(90, 290), (56, 296), (50, 306), (58, 312), (55, 330), (63, 320), (65, 336), (72, 323), (74, 340), (90, 322)]))
    fx = (z > 120) & poli(b, Y, FAIXA) & (t.n[..., 2] > -.2); t.cor(TU, fx); t.cor(TUE, fx & poli(b, Y, [(-1, 313), (14, 309), (35, 301), (56, 293), (90, 289), (125, 293), (125, 288), (90, 283), (56, 287), (34, 296), (12, 304), (-1, 307)])); t.cor(TUL, fx & poli(b, Y, [(22, 290), (44, 273), (62, 264), (92, 265), (130, 263), (92, 269), (62, 269), (44, 279)]))
    t.cor(TU, (z > 170) & poli(b, Y, [(-1, 252), (22, 254), (46, 262), (16, 267), (-1, 280)])); t.cor(TUE, (z > 170) & poli(b, Y, [(-1, 252), (6, 252), (4, 268), (-1, 278)]))
    an = b > 138; t.cor(TU, an & (Y < 299) & (t.n[..., 2] > -.35)); t.cor(TUL, an & (Y < 268) & (t.n @ uni(V(.1, .75, .65)) > .95)); t.cor(AZE, an & (t.n[..., 1] < -.55))
    q = z > 180; t.cor(TT, q & poli(b, Y, [(29, 301), (40, 297), (58, 294), (57, 303), (48, 307.5), (36, 306.5)])); oc = q & poli(b, Y, [(32, 301.5), (42, 299), (55, 297), (54, 302.5), (47, 305.5), (37, 305)]); t.cor(c1('fbb21c'), oc); t.cor(TT, oc & (abs(b - 43) < 1.7))
    g_ = q & poli(b, Y, [(-1, 319), (16, 317), (34, 311), (44, 306), (52, 303), (52, 318), (46, 330), (34, 340), (18, 346), (-1, 348)]); fundo = g_ & (z < 253 - .0185 * b * b); t.cor(BM, fundo); t.cor(c1('2c0716'), fundo & (z < 206)); return t.img
def chifre_(t): t.cor(AZ); t.cor(TU, (t.n[..., 2] > .25) & (t.v < .8) & (t.n[..., 0] * np.sign(t.x) > -.55) | (t.n[..., 0] * np.sign(t.x) > .5) & (t.n[..., 2] > -.3)); return t.img
def sino_(t):
    a, Y, z = P_(A, t); Q = np.stack([abs(a), Y, z], -1) - mc.T0; h = Q @ mc.EIX; t.cor(OU); t.cor(OUL, (t.n @ uni(V(-.2, .55, .80)) > .93) & (h < 124)); t.cor(OUE, (t.n[..., 1] < -.35) | (abs(h - 33) < 1.6) | (abs(h - 60) < 1.6) | (abs(h - 121) < 1.8))
    for l, (h0, d) in enumerate(((104, 0.), (119, .5))): u = (t.u * 9 + d) % 1 - .5; r_ = np.hypot(u * 2, (h0 - h) / 21.); fx = (h < h0) & (h > 64) & (r_ < 1.); t.cor(OU, fx); t.cor(AZ, fx & ((r_ > .66) | (r_ < .36)))
    t.cor(OUL, (h > 131) & (t.n[..., 1] > .1)); return t.img
def dentro_(t): t.cor(AZE); t.cor(PT2, t.v > .45); return t.img
def lua_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(AZ); t.cor(TU, poli(b, Y, [(18, 10), (46, 15), (76, 24), (102, 38), (126, 58), (143, 82), (156, 110), (158, 160), (149, 150), (143, 118), (128, 88), (108, 65), (88, 50), (66, 42), (46, 40), (40, 30)]))
    c = poli(b, Y, [(46, 40), (66, 42), (88, 50), (106, 64), (116, 78), (108, 84), (98, 78), (92, 84), (97, 92), (84, 92), (74, 82), (66, 74), (58, 80), (62, 90), (50, 90), (42, 84), (50, 60)]); t.cor(CR, c); t.cor(CRE, c & poli(b, Y, [(106, 64), (116, 78), (108, 84), (98, 78)])); t.cor(TUL, poli(b, Y, [(24, 14), (52, 20), (80, 30), (74, 34), (50, 26)])); return t.img
ouro_ = lambda t: (t.cor(OU), t.cor(OUE, t.n[..., 1] < -.25), t.cor(OUL, t.n @ uni(V(-.35, .80, .48)) > .94), t.img)[-1]
def jade_(t): t.cor(JD); t.cor(JDE, t.n[..., 1] < -.40); t.cor(JDL, t.n @ uni(V(-.45, .62, .64)) > .93); return t.img
def fita_(t): t.cor(FI); w = abs(2 * t.u - 1); t.cor(FIE, (t.n[..., 1] < -.25) | (w < .10) & (t.v > .55) | (t.v < .06)); return t.img
rubra_ = liso(FI, FIE, -.15); couro_ = liso(AZ, AZE, -.10)
FO = dict(chifre=u1('cabeca', chifre_, 1.), dente=u1('cabeca', liso(BR, c1('d9cfd6'), -.75), 1.2), lingua=u1('cabeca', liso(c1('e2515f'), c1('b32c48'), -.1), .9), lua=u1('lua', lua_, 1.2), piso=u1('quadril', couro_, .6), beira=u1('quadril', ouro_, .8), bola=u1('quadril', ouro_, .9), estofo=u1('quadril', couro_, .8), arco=u1('quadril', ouro_, .8), painel=u1('quadril', couro_, .7), manche=u1('quadril', ouro_, .8), sino=u1('sino', sino_, 1.1), dentro=u1('sino', dentro_, .6), conta=u1('badalo', ouro_, .8), badalo=u1('badalo', jade_, 1.),
          corda=u1('quadril', rubra_, .7), no=u1('quadril', rubra_, .8), fita=u1('f1', fita_, .9), fitb=u1('g1', fita_, .9), fitc=u1('borla', fita_, .9))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'cauda3' if Y < 226 and z < -270 else 'cauda2' if z < -222 else 'cauda1' if z < -125 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, .9), cabeca=(cabeca_, 1.7)), FO); cadeia(m, 'f1', CF); cadeia(m, 'g1', CG)
# ---- movimento: nada com o corpo inteiro; cauda, fitas e badalos chegam atrasados
M = Flor(m, .34, {'f': 4, 'g': 4}); Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; CA = lambda x=0, y=0, z=0, k=1.3: {'cauda1': (x, y, z), 'cauda2': (x * k, y * k, z), 'cauda3': (x * k * k, y * k * k, z)}; LU = lambda x=0, z=0: lados('lua', (x, 0, z)); SI = lambda x=0, z=0: lados('sino', (x, 0, z)); BA = lambda x=0, z=0: lados('badalo', (x, 0, z)); FT = lambda x=0, y=0, z=0: {**M.c('f', x, y, z, .15), **M.c('g', x, y, z, .15)}; BB = lambda g=0: {'bolha': (-g, 0, 0), 'borla_E': (0, 0, 0), 'borla_D': (0, 0, 0)}
def vivo_(t, f):
    f = min(f, 2.2); c = {f'cauda{i + 1}': (2.6 * f * k * S(t, 1, -.10 - .10 * i), 0, 1.2 * f * S(t, 1, -.2 - .1 * i)) for i, k in enumerate((1., 1.4, 1.7))}
    return {**c, **LU(5 * f * S(t, 1, -.46), 2.5 * f * S(t, 1, -.5)), **SI(2.2 * f * S(t, 1, -.14), 1.6 * f * S(t, 1, -.2)), **BA(6 * f * S(t, 1, -.34), 5 * f * S(t, 1, -.42)), 'bolha': (0, 0, 0), **lados('borla', (3 * f * S(t, 1, -.3), 0, 2 * f * S(t, 1, -.2)))}
def golpe(Z):                                                              # recua, junta os sinos atras, mergulha e bate os dois sinos: a onda sai do toque
    arma = {**M.no, 'salto': .78, 'pos': (0, 0, -.42), **Q(-15), **CB(-6), **CA(-4), **LU(-7), **SI(24, 6), **BA(16), **FT(6, 0, 4), 'bolha': (0, 0, 0)}; bate = {**M.no, 'salto': .30, 'pos': (0, 0, .62), **Q(15), **CB(-9), **CA(6), **LU(11), **SI(-30, -10), **BA(-34, -8), **FT(-10, 0, -3), 'bolha': (0, 0, 0)}
    return cena((0, Z), (.28, arma), (.37, {**arma, 'salto': .84, **Q(-17), **CA(-5), **SI(28, 7), **BA(22)}), (.53, bate, 'cai'), (.62, {**bate, 'pos': (0, 0, .56), **Q(9), **CA(-2.5), **LU(-7), **SI(10, 4), **BA(26, 6), **FT(6)}), (.72, {**bate, 'salto': .34, 'pos': (0, 0, .36), **Q(4), **CB(-3), **CA(2), **LU(3), **SI(-7, -2), **BA(-18, -4), **FT(-3)}), (.86, {**M.no, 'salto': .36, 'pos': (0, 0, .10), **CA(-2), **SI(3), **BA(9), 'bolha': (0, 0, 0)}), (1, Z))
Z = M.clipes(dict(espera=3.6, andar=1.8, ataque=2.0, dano=1.1, vitoria=2.4, queda=2.8), golpe, vivo_, voa={**SI(12), **BA(-6), **FT(-9), **LU(5)}, dor={**CA(-4, 6), **SI(-12, 8), **BA(18), **FT(-8)}, festa=lambda t, h: {**CA(-9 * h, 8 * h * S(t, 2, -.1)), **LU(-12 * h, 8 * h * S(t, 2, -.2)), **SI(20 * h * S(t, 3), 10 * h), **BA(-26 * h * S(t, 3, -.12), 0), **FT(-6 * h, 0, 8 * h), **CB(-8 * h)}, murcha={**CB(5, 5, 4), **Q(3, 0, 6), **CA(5, 6), **LU(14, -10), **SI(4, 5), **BA(6), **FT(9, 0, 3)}, gira=0, inclina=6)
# natural: abre a bolha, sacode os sinos (um, depois o outro) e fecha. reacao: desce e encosta o focinho, de lado
so = lambda o, x: {o: (x, 0, 0)}
M.gesto('natural', 144, (16, {**CB(-6), **Q(-3)}), (40, {**CB(-3, 8), **BB(62), **CA(-3)}), (47, {**CB(-2, 8), **BB(57), **so('sino_E', -16), **so('badalo_E', 18)}), (54, {**CB(-1, 7), **BB(59), **so('sino_E', 13), **so('badalo_E', -24)}), (62, {**CB(0, 2), **BB(58), **so('sino_E', -5), **so('badalo_E', 14), **so('sino_D', -16), **so('badalo_D', 18)}), (70, {**CB(-1, -7), **BB(58), **so('sino_D', 13), **so('badalo_D', -24)}), (79, {**CB(-1, -6), **BB(56), **so('sino_D', -4), **so('badalo_D', 12)}), (104, {**CB(3), **BB(0), **CA(3)}, 'cai'), (109, {**CB(1), **BB(3.5), **CA(2)}), (115, {**CB(1), **BB(0)}), (130, {**Q(2), **CB(-2)}))
of = {'salto': -.24, 'pos': (.04, 0, .06), **Q(8, -4, -3), **CB(6, 13, 9), **CA(-6, 9), **LU(-6), **SI(8), **BA(-6), 'bolha': (0, 0, 0)}
M.gesto('reacao', 84, (10, {'salto': .04, **CB(-6, 5), **CA(3)}), (28, of), (40, {**of, **CB(3, 14, 13), **CA(-4, -10), **LU(4), **BA(5)}), (52, {**of, **CB(7, 12, 8), **CA(-6, 10), **LU(-6), **BA(-5)}), (63, {**of, **CB(4, 13, 11), **CA(-3, -6)}), (74, {'salto': .02, **CB(-3, 3), **CA(2)}))
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'abissonda', 'cabeca', 180, 282, 21, 18.5, 22, foco=(-.10, -.02), pup=(.12, .46), brilho=(.16, .40, .14, .20), volta='101a3c', solta=(1.35, .5, 1.), sobe=.024, iris=((255, 220, 40), (255, 200, 16), (240, 158, 8)), longe=9.)
pinta_ = pinta; LA, AL = rv.np.array(MED['olho'][2]), rv.np.array(MED['olho'][3])
def pinta(t):                                                              # palpebra turquesa: o fundo do olho, que aparece quando ele fecha, tem a cor da faixa
    pinta_(t); e = [q / np.linalg.norm(q) for q in (LA, AL)]; d = np.stack([abs(t.x), t.y, t.z], -1) - OC
    if rv.LIMPA: t.cor(TU, np.hypot(d @ e[0] / (21 * K), d @ e[1] / (18.5 * K)) < .88)
    return t.img
m.pecas[-1]['pinta'] = pinta
def bolha_glb():
    """Vidro em arquivo proprio: posicoes contadas a partir do osso 'bolha', brilho por vertice na cor (RGBA)."""
    P, N, T = mc.bolha(); P = P - np.array(p(*DOB)); lz = N @ uni(V(-.55, .72, .45)); su = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)[:, None] ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1)[:, None]); C = np.tile(np.array([.36, .70, 1., .30]), (len(P), 1)); C = C + (np.array([.20, .45, .95, .42]) - C) * su(-N[:, 1], -.35, .1)
    arco = np.exp(-((lz - .90) / .022) ** 2) * (N[:, 1] > .45) * (N[:, 0] < -.1); C = C + (np.array([1., 1, 1, .92]) - C) * su(arco, .35, .8)
    B = b''; V_ = []; AC = []
    for X, ct, ty, tg in ((P.astype('<f4'), 5126, 'VEC3', 34962), (N.astype('<f4'), 5126, 'VEC3', 34962), (C.astype('<f4'), 5126, 'VEC4', 34962), (T.astype('<u2').reshape(-1), 5123, 'SCALAR', 34963)):
        b = X.tobytes(); V_.append(dict(buffer=0, byteOffset=len(B), byteLength=len(b), target=tg)); B += b + b'\0' * (-len(b) % 4); AC.append(dict(bufferView=len(AC), componentType=ct, count=len(X), type=ty, **(dict(min=X.min(0).tolist(), max=X.max(0).tolist()) if not AC else {})))
    j = json.dumps(dict(asset=dict(version='2.0', generator='mascotes/dex/1052_abissonda_vivo.py'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name='Bolha', mesh=0, extras=dict(osso='bolha', abre='girar X negativo'))], meshes=[dict(primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, COLOR_0=2), indices=3, material=0)])], materials=[dict(name='vidro_sem_contorno', alphaMode='BLEND', pbrMetallicRoughness=dict(baseColorFactor=[1, 1, 1, 1], metallicFactor=0, roughnessFactor=1))], accessors=AC, bufferViews=V_, buffers=[dict(byteLength=len(B))]), separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    open(os.path.join(AQUI, '1052_abissonda_bolha.glb'), 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + B)
if __name__ == '__main__': bolha_glb(); sys.exit(grava(m, __file__, pinta, MED, caras_n(.55, 1.9, .5, .45, -.4), folga=2))
