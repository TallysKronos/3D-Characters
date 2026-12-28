"""Pintura, olho e movimento da familia do Fornalodonte (1041 a 1044): casca de pao laranja com miolo creme, corpo marrom, flor de cinco petalas, olho branco de iris vermelha e boca aberta com lingua.
Telhas: cada fatia gira na propria beira de cima e desliza pela normal; e assim que o casco levanta, respira e fecha. fecha_labio: a pele abaixo da boca segue o osso do queixo, e o rosto do jogo abre e fecha a boca."""
import os, sys
from rocha_vivo import *
from fole_vivo import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dex'))
from pao import _em as em_
from corpos import anima_bipede, bipede, dois, pes
CR, CRE, CRL, LD, LDE, FB, FL, FLO, CM, CME, CML, MR, MRE, MRL, ES, ESE, PATCH, COX, COXC, BC_, BCF, LG, LGE, BL, FO1, FO2, FO3, FER, FERL, RIS, UNH = map(c1, ('fbae4f', 'e8913a', 'fdc678', 'b3622f', '8a4526', 'ffe9a0', 'feebbc', 'c26a2c', 'fedea6', 'e8b06a', 'fdebbc', '96593f', '643a2d', 'b97a50', '56383a', '3e2529', 'fcdaab', '7c4c42', 'c4846a', '74292f', '4a1720', 'fd8076', 'e25e62', 'fb8f7c', 'ff9a1e', 'f2700c', 'ffd452', '553c36', '8d6a58', 'fdc67c', '8a4a20'))
def flor_(t, x, y, R, w=0., giro=0., c=FL, o=FLO, onde=True):
    """Flor de cinco petalas com contorno: x, y no desenho (y para baixo), R = do centro a ponta."""
    d = np.hypot(x, y) - R * .52
    for k in range(5): g = np.radians(giro + 72 * k); d = np.minimum(d, np.hypot(x - np.sin(g) * R * .60, y + np.cos(g) * R * .60) - R * .40)
    w = w or R * .075; t.cor(o, onde & (d < w)); t.cor(c, onde & (d < -w * .15)); return d
def laje_(A, tag, flor=None, risco=True, cor=None, beira=-.35, giro=0., base=None):
    """Fatia de pao: casca chapada em cima, beira de miolo embaixo e dos lados, grossura marrom. flor = (u, v, R)."""
    L = A.LA[tag]; q = L['q']; vt, vs = L['v'], L['s']; c0, l0, l1 = cor or (CR, LD, LDE)
    if flor: e = lambda du, dv: V(*em_(np.array(L['P']), flor[0] + du, flor[1] + dv)); FC_ = e(0, 0); E1 = uni(e(.2, 0) - e(-.2, 0)); E2 = e(0, .25) - e(0, -.25); E2 = uni(E2 - E1 * (E1 @ E2))
    def f(t):
        s = np.interp(t.v, vt, vs); i = np.clip(t.u * (len(q) - 1), 0, len(q) - 1); u, v = (np.interp(i, np.arange(len(q)), q[:, k]) * s for k in (0, 1)); cima = t.v < vt[3] - 1e-6; x, y = u * L['w'], v * L['h']; m = min(L['w'], L['h']); r = np.maximum(s, 1e-3)
        t.cor(c0); w = 1 - np.clip(5.5 / m, .05, .16)
        if risco: t.cor(RIS, cima & (abs(abs(u) - abs(v)) * m < 1.5) & (r < .66) & (r > .10))
        t.cor(FB, cima & (r > w) & ((v > .80 * r) | ((abs(u) > .80 * r) & (v > beira)))); t.cor(l0, ~cima); t.cor(l1, ~cima & (t.n[..., 1] < -.30))
        if flor: d = np.stack(P_(A, t), -1); d[..., 0] = abs(d[..., 0]) if L['par'] else d[..., 0]; d = d - FC_; X, Y_ = d @ E1, d @ E2; g = np.linalg.norm(d, axis=-1) / np.maximum(np.hypot(X, Y_), 1e-6); flor_(t, X * g, Y_ * g * .92, flor[2], giro=giro, onde=cima)
        return t.img
    return f
def pe_(A, c, dx=14., Y0=0., cor=(CM, CME)):
    """Pata de miolo com dois riscos de dedo: c = (lado, z) do centro."""
    def f(t): a, Y, z = P_(A, t); a = abs(a); t.cor(cor[0]); t.cor(cor[1], t.n[..., 1] < -.30); t.cor(UNH, (abs(abs(a - c[0]) - dx - (Y - Y0) * .05) < 1.5) & (Y > Y0) & (z > c[1])); return t.img
    return f
def boca_p(t, b, Y, onde, L, h, fundo=None, m=(2.6, .6)):
    """Boca pintada pela medida, e nao pelo gomo: contorno escuro liso e miolo vinho. L = a mesma lista (Y, meia largura) do volume; h = meia altura de cada fatia; fundo = mascara do ceu da boca."""
    y = [L[0][0] - h, *[q[0] for q in L], L[-1][0] + h * .8]; w = [L[0][1], *[q[1] for q in L], L[-1][1] * .45]
    for c, k in ((TT, m[0]), (BC_, m[1])): t.cor(c, onde & (b < np.interp(Y, y, w) + k) & (Y > y[0] - k) & (Y < y[-1] + k))
    if fundo is not None: t.cor(BCF, onde & fundo & (b < np.interp(Y, y, w)) & (Y > y[0]) & (Y < y[-1]))
class Telhas:
    """Ossos das fatias: T.gira({tag: graus}) levanta a beira de baixo; T.sai({tag: metros}) afasta do corpo. Cada fatia gira na beira de cima."""
    def __init__(s, m, A, onde):
        s.p, s.par = {}, {}
        for tag, pai in onde.items():
            L = A.LA[tag]; W = np.array(L['P']) * [1, -1, 1] * A.U + [0, A.chao * A.U, 0]; f = np.array(L['fora']) * [1, -1, 1] * A.U + [0, A.chao * A.U, 0]; h, b = W[0].mean(0), W[-1].mean(0); n = uni(np.cross(W[0, -1] - W[0, 0], W[-1].mean(0) - W[0].mean(0))); n = n if n @ (W.reshape(-1, 3).mean(0) - f) > 0 else -n
            if not L['par']: h[0] = b[0] = n[0] = 0; n = uni(n)
            m.osso('t' + tag, pai, tuple(h - n * L['esp'] * A.U * .5), *([True] if L['par'] else [])); s.p[tag] = (n, uni(np.cross(b - h, n))); s.par[tag] = L['par']
    def gira(s, D, um=None):
        R = {}
        for k, g in D.items():
            q = np.radians(g) / 2; w = s.p[k][1] * np.sin(q); q = (*(float(x) for x in w), float(np.cos(q)))
            if not s.par[k]: R['t' + k] = q
            else: R.update({o: v for o, v in espelha('t' + k, q).items() if not um or o.endswith(um)})
        return R
    def sai(s, D, um=None):
        R = {}
        for k, h in D.items():
            v = s.p[k][0] * h
            if not s.par[k]: R['@~t' + k] = (*v, 0, 1)
            else: R.update({o: x for o, x in (('@~t' + k + '_E', (*v, 0, 1)), ('@~t' + k + '_D', (-v[0], v[1], v[2], 0, 1))) if not um or o.endswith(um)})
        return R
    def folhas(s, A, flor={}, dens=.85, **k): return {t: u1('t' + t, laje_(A, t, flor.get(t), **k), dens) for t in s.p}
VERM = ((246, 92, 22), (150, 26, 14), (64, 8, 12)); LAR = ((255, 150, 40), (226, 84, 14), (96, 24, 12))
def olho_v(m, A, PL, nome, a, Y, L, H, giro=0, iris=VERM, longe=5.4, w=.50, **k):
    """Olho branco de iris em pe, com contorno grosso em cima; a mesma folha do olho_b, com outro desenho parado."""
    base, MED = olho_b(m, A, PL, nome, a, Y, L, H, giro, iris=iris, longe=longe, **k); q = m.pecas[-1]; NO = V(*MED['olho'][1]); LA, AL = eixos(NO, giro); fe = k.get('fecha'); la, _ = eixos(NO, giro if fe is None else fe); K = A.U; kk = H * K / .084; OC = V(*MED['olho'][0]) + la * (.005 + k.get('dx', 0.)) * L * K / .135 - AL * .0075 * kk; volta = k.get('volta', 'fedea6')
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / (L * K), d @ AL / (H * K); t.cor(c1(volta))
        if not rv.LIMPA: r = np.hypot(u, v); t.cor(TT, np.hypot(u, v - .05) < 1.10); t.cor(BR, r < .93); x = u + .22; g = np.hypot(x / w, v / .90); t.cor(c1('45090e'), (g < 1) & (r < .97)); t.cor(tuple(iris[0]) and np.array(iris[0]) / 255. if 0 else c1('%02x%02x%02x' % iris[0]), (g < .88) & (v < -.12) & (r < .95)); t.cor(TT, np.hypot(x / (w * .44), (v + .02) / .46) < 1); t.cor(BR, np.hypot((x + .04) / (w * .42), (v - .50) / .26) < 1)
        return t.img
    q['pinta'] = pinta; return pinta, MED
def labio(Yt, Yb, w, z0, cai=30.):
    """Peso do queixo na boca: cresce do labio de cima (Yt) ao de baixo (Yb), para a boca inteira achatar por igual em vez de so o meio subir; abaixo dela some em `cai`."""
    return lambda a, Y, z: np.clip((Y - Yt) / (Yb - Yt), 0, 1) * suave_((Yb + cai + 4 - Y) / cai) * suave_((w * 2.0 - abs(a)) / (w * .85)) * suave_((z - z0) / 26)
def fecha_labio(m, A, PL, parte, Yt, Yb, w, z0, base='cabeca', cai=26.):
    f = labio(Yt, Yb, w, z0, cai); pesap(m, A, PL, parte, (base, 'queixo'), lambda a, Y, z: [f(a, Y, z)])
def gesto_b(m, nome, quadros, *cenas):
    """Gesto de bipede com os pes presos: a pose passa pela cinematica da base, e a espera continua por baixo."""
    from anima import Pernas
    pn = Pernas(m); P0 = next(a[2] for a in m.anims if a[0] == 'espera'); n = len(P0) - 1; k = max(1, round(quadros / n)); so = {o: v for o, v in P0[0].items() if o.split('_')[0] not in ('coxa', 'canela', 'pe')}; base = {**so, **pes(), 'baixa': .015}; base.pop('pos', None); D = cena((0, base), *[(c[0] / quadros, {**base, **c[1]}, *c[2:]) for c in cenas], (1, base)); nm = [o[0] for o in m.ossos]
    def f(t): r = dict(D(t)); r['baixa'] = r.get('baixa', .015) - .012 * S((t * k) % 1); return {o: v for o, v in pn.resolve(r).items() if o in nm or o in ('pos', 'salto')}
    m.anim(nome, quadros / 24, f); m.gestos = {**getattr(m, 'gestos', {}), nome: k}
    if len(m.gestos) == 1:
        from manta_vivo import _emenda
        m.depois = [*getattr(m, 'depois', []), _emenda]
def caras_p4(brabo=0., abre=1.5, pup=1.15, f=1.):
    """f = quanto do queixo fecha a boca de todo (depende da distancia do osso ao labio)."""
    return caras_g(brabo, abre, pup, .3, -.55, {k: round(v * f, 3) for k, v in dict(feliz=.10, animado=.25, bravo=.08, triste=-.72, assustado=.15, desconfiado=-.76, piscadinha=0, dormindo=-.84, ferido=-.45).items()})
