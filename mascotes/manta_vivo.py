"""Pintura, olho e gestos da familia da Sebarraia (981 a 984): roxo com uma sombra, faixa amarela, fio rosa que termina em gota magenta e olho branco sem pupila. Nenhum deles tem boca na arte.
gesto() grava os clipes natural e reacao: partem da espera, somam a cena e voltam a ela."""
from chorume_vivo import *
from vivo import eixos
from corpos import qmul, quat
RX, RXE, RXN, RXC, LL, AM, AME, RS, RSE, MG, MGE, MGL, BR = map(c1, ('7e30d2', '5a1e9c', '3a1470', 'a052ea', 'e6a8ff', 'ffdc22', 'e0a010', 'f2206e', 'b01258', 'c424e4', '7a14a8', 'f6a6ff', 'ffffff'))
u1 = lambda o, f, d=1.: (o, (), f, d)
serra = lambda x: abs((x % 1) - .5) * 2
def fio_(v0, c=RS, e=RSE, g=MG, ge=MGE, gl=MGL):
    """Fio e gota: v0 = onde a gota comeca (2 = so fio)."""
    def f(t):
        baixo = t.n[..., 1] < -.35; t.cor(c); t.cor(e, baixo)
        if v0 < 1: d = t.v > v0 - .04 * np.cos(4 * np.pi * t.u); t.cor(g, d); t.cor(ge, d & ((t.n[..., 0] < -.45) | (t.n[..., 1] < -.55))); w = (t.v - v0) / (1 - v0); t.cor(gl, d & (np.hypot((t.n[..., 0] - .30) / .26, (w - .60) / .22) < 1) & (t.n[..., 2] > .1))
        return t.img
    return f
def fios(A, **ossos):
    """FO dos fios: tag = (ossos, cortes); acha sozinho onde a gota comeca."""
    R = {}
    for tag, G, par, _ in A.F:
        if tag not in ossos: continue
        r = np.linalg.norm(G[:, :-1] - G[:, :-1].mean(1, keepdims=True), axis=2).mean(1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G.mean(1), axis=0), axis=1))]; s /= s[-1]; k = int(r.argmax()); fim = k > 2 and r[k] > 1.5 * np.median(r); b = float(np.median(r[:max(2, k // 2 + 1)])); i = next((j for j in range(1, k) if r[j] > b + .30 * (r[k] - b)), 0); o, c, *p = ossos[tag]; R[tag] = (o, c, fio_(float(s[i]) if fim else 2, *p), 1.)
    return R
def bate(A, tag, a, Y, z1=320):
    """Ponto e normal da frente de uma peca em grade."""
    K = A.U; x, y = a * K, (A.chao - Y) * K; m = (-9, None)
    for T, G, *_ in A.F:
        if T != tag: continue
        q = np.stack([G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]], 2).reshape(-1, 4, 3)
        for t in np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]):
            (x0, y0, z0), (x1_, y1, z1_), (x2, y2, z2) = t; d = (y1 - y2) * (x0 - x2) + (x2 - x1_) * (y0 - y2)
            if abs(d) < 1e-12: continue
            u = ((y1 - y2) * (x - x2) + (x2 - x1_) * (y - y2)) / d; v = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d; w = 1 - u - v
            if min(u, v, w) > -1e-6 and (z := u * z0 + v * z1_ + w * z2) > m[0]: n = np.cross(t[1] - t[0], t[2] - t[0]); m = (z, uni(n if n[2] > 0 else -n))
    return V(x, y, m[0]), m[1]
def olho(m, A, tag, nome, a, Y, L, H, giro=0, fecha=0, eixo=None, volta='341a70', oval=True, sobe=.004, longe=5.4, solta=(1, 1, 1), dens=None):
    """Olho branco aceso. L, H = meias medidas no desenho; eixo = direcao (a, Y, z) do comprido do olho, no lugar do giro."""
    K = A.U; OC, NO = bate(A, tag, a, Y); viz = [bate(A, tag, a + x * L * .6, Y + y * H * .6) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))]; viz = [q for q in viz if q[1] is not None and q[1] @ NO > .8]; NO = uni(uni(NO + sum(q[1] for q in viz)) * V(*solta)); OC = OC + NO * max([0] + [(q[0] - OC) @ NO for q in viz])
    if eixo: la, al = eixos(NO, 0); d = uni(V(eixo[0], -eixo[1], eixo[2])); giro = fecha = float(np.degrees(np.arctan2(d @ al, d @ la))); la, _ = eixos(NO, giro); giro = fecha = giro if la @ (d - NO * (d @ NO)) > .5 else -giro
    pinta, KO, _ = amendoa(m, 'cabeca', OC + NO * .001, NO, L * K, H * K, giro, 'ffffff', volta, 'ffffff', (-.02, .0012, .0022, .0032, .0040), oval); MED = rv.medidas(nome, OC, NO, KO, iris=[[255, 255, 255]] * 3, longe=longe); MED['olho'] = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, oval); return pinta, MED
def caras(brabo=1., **k):
    C = caras_()
    for n, c in C.items(): c.update(pupila=.02, bravo=c['bravo'] * (1 if n == 'bravo' else brabo), **k)
    return C
def _quat(v): return np.array(quat(v), float)
def gesto(m, nome, quadros, *cenas):
    """Clipe extra. cenas = (quadro, pose[, ritmo]); a espera continua por baixo e o fim cai no mesmo quadro do comeco."""
    P = next(a[2] for a in m.anims if a[0] == 'espera'); n = len(P) - 1; k = max(1, round(quadros / n)); D = cena((0, {}), *[(c[0] / quadros, *c[1:]) for c in cenas], (1, {})); nomes = [o[0] for o in m.ossos]
    def f(t):
        x = (t * k * n) % n; i = int(x); w = x - i; a, b = P[i], P[(i + 1) % n]; R = {}
        for o in a.keys() | b.keys():
            if o == 'salto': R[o] = float(a.get(o, 0)) * (1 - w) + float(b.get(o, 0)) * w
            elif o == 'pos': R[o] = tuple(V(*a.get(o, (0, 0, 0))) * (1 - w) + V(*b.get(o, (0, 0, 0))) * w)
            else: p, q = _quat(a.get(o, (0, 0, 0))), _quat(b.get(o, (0, 0, 0))); q = -q if p @ q < 0 else q; R[o] = tuple(uni(p * (1 - w) + q * w))
        for o, v in D(t).items():
            if o == 'salto': R[o] = R.get(o, 0) + v
            elif o == 'pos': R[o] = tuple(V(*R.get(o, (0, 0, 0))) + V(*v))
            elif o in nomes: R[o] = qmul(_quat(R.get(o, (0, 0, 0))), quat(v))
        return R
    m.anim(nome, quadros / 24, f); m.gestos = {**getattr(m, 'gestos', {}), nome: k}
    if len(m.gestos) == 1: m.depois = [*getattr(m, 'depois', []), _emenda]
def _emenda(m, entra=4, sai=12):
    """Depois das molas: o comeco e o fim do gesto encostam na espera pronta, para nao haver tranco na volta."""
    if getattr(m, 'molas', None): return
    P = next(a[2] for a in m.anims if a[0] == 'espera'); n = len(P) - 1; e = lambda x: float(np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)))
    for nome, _, Q in m.anims:
        if nome not in m.gestos: continue
        u = len(Q) - 1
        for i in range(u + 1):
            w = max(e(1 - i / entra), e(1 - (u - i) / sai))
            if w <= 0: continue
            x = (i / u * m.gestos[nome] * n) % n; j = int(x); f = x - j; a, b, c = P[j], P[(j + 1) % n], Q[i]; R = dict(c); R['pos'] = tuple(V(*c.get('pos', (0, 0, 0))) * (1 - w) + (V(*a.get('pos', (0, 0, 0))) * (1 - f) + V(*b.get('pos', (0, 0, 0))) * f) * w)
            for o in (a.keys() | b.keys() | c.keys()) - {'pos', 'salto'}: p, q, r = (_quat(d.get(o, (0, 0, 0))) for d in (a, b, c)); q = -q if p @ q < 0 else q; p = uni(p * (1 - f) + q * f); p = -p if p @ r < 0 else p; R[o] = tuple(uni(r * (1 - w) + p * w))
            Q[i] = R
def lados(o, E, D=None): D = E if D is None else (D[0], -D[1], -D[2]); D = (E[0], -E[1], -E[2]) if D is E else D; return {o + '_E': E, o + '_D': D}
