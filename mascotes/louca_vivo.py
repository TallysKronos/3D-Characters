"""Pintura da familia do Loucatlas (1071 a 1074): porcelana branca com cobalto, creme, ouro, fita vermelha e ervilha. O movimento mora em carga.py."""
from bordado_vivo import *
from carga import Carga
from nado import eixo_q
BL, BLE, CO, COE, COC, NV, NVE, CR, CRE, CRC, VD, VDE, VDC, RS, RSE = map(c1, ('f6f6f8', 'c3cae6', '2e62e6', '2346ad', '6f9bff', '40559c', '2f3f78', 'f8ead0', 'd5c1a2', 'fff8e8', '78c422', '4d9216', 'd9f7a0', 'dc3a30', 'a3231f'))
AZUL = ((92, 196, 255), (22, 108, 222), (8, 20, 66))
co_, cr_, ver_, erv_ = liso(CO, COE, -.30), liso(CR, CRE, -.35), liso(RS, RSE, -.25), liso(VD, VDE, -.30, VDC, .93)
def petala_(x, y, g, L, w, base=.0):
    g = np.radians(g); s, c = np.sin(g), np.cos(g); u = (x * s + y * c) / L; d = x * c - y * s; q = np.clip((u - base) / (1 - base), 0, 1); return (u > base) & (u < 1) & (abs(d) < w * np.sin(np.pi * q ** .85))
def flor(x, y, curva=True):
    """Lotus de cobalto: base em (0, 0), petala do meio com altura 1."""
    M = petala_(x, y, 0, 1., .19, .05) | petala_(x, y, 40, .92, .17, .12) | petala_(x, y, -40, .92, .17, .12) | petala_(x, y, 74, .88, .12, .16) | petala_(x, y, -74, .88, .12, .16); M &= ~((abs(x) < .022) & (y < .5))
    if curva: b = abs(x) - 1.02; r = np.hypot(b, y - .52); M |= (r < .30 - .10 * (b > .1)) & (r > .17) & ((y > .48) | (b < -.10))
    return M
def onda_(ang, q, n, meio, h):
    """Friso de ondas entre dois aneis: ang em radianos, q = raio relativo."""
    f = (ang * n / (2 * np.pi)) % 1; y = (q - meio) / h; r = np.hypot((f - .42) * 2.1, y * 1.0); return ((abs(y - .55 * np.sin(2 * np.pi * f)) < .34) | (r < .30)) & (abs(y) < 1)
def base_louca(t, corte=-.35): b = t.n[..., 1] < corte; t.cor(BL); t.cor(BLE, b); return b
def azul_(t, m, b): t.cor(CO, m); t.cor(COE, m & b)
def disco_louca(A, c, n, R, lotus=True, W=10, duplo=False):
    """Prato pintado no proprio plano: n = eixo (lado, alto, frente)."""
    n = uni(V(*n)); e1 = uni(np.cross(n, (0, 0, 1.))); e1 = e1 if np.linalg.norm(e1) > .1 else V(1, 0, 0); e2 = np.cross(n, e1); C = V(*A.p(*c)); K = A.U
    def f(t):
        d = np.stack([t.x, t.y, t.z], -1) - C; x, y, h = d @ e1 / (R * K), d @ e2 / (R * K), t.n @ n; q, a = np.hypot(x, y), np.arctan2(y, x); b = h < -.25; t.cor(BL); t.cor(BLE, b); cima = (abs(h) if duplo else h) > .25
        if lotus: m = cima & ((q > .80) & (q < .85)); w = a; [m.__ior__(cima & petala_(x, y, g, .74, .13, .10)) for g in range(0, 360, 45)]; m |= cima & onda_(a, q, 16, .66, .09)
        else: m = cima & (((q > .46) & (q < .49)) | ((q > .20) & (q < .225)) | onda_(a, q, W, .72, .13))
        azul_(t, m, b)
        if not duplo: v = h < -.05; w = v & (q > .90) & (q < .94); [w.__ior__(v & petala_(x, y, g, .84, .15, .42)) for g in range(0, 360, 45)]; azul_(t, w, b)
        return t.img
    return f
def lacos(o, tag, solto=None):
    """Pintura e ossos de um laco do kit."""
    r = u1(solto or o, ver_, .8); return {tag + 'o': u1(o, ouro_, .8), tag + 'va': u1(o, ver_, .8), tag + 'vb': u1(o, ver_, .8), tag + 'fa': r, tag + 'fb': r, tag + 'r': u1(o, ouro_, .7)}
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}
Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
PO = lambda x=0, y=0, z=0: {'pos': (x, y, z)}
HD = lambda x=0, y=0, z=0: {'@cab': (x, y, z, 0, 1)}
PE = lambda k, x=0, y=0, z=0, g=0: {'@' + k: (x, y, z, g, 1)}
P4 = lambda x=0, y=0, z=0, g=0: {'@' + k: (x, y, z, g, 1) for k in ('E', 'D', 'bE', 'bD')}
DS = lambda o, x=0, y=0, z=0: {'@~' + o: (x, y, z, 0, 1)}
EV = lambda x=0, z=0: {'@erv': (x, 0, z, 0, 1)}
def pata_v(A, Y0, alto, picos=4, c=(0, 0), cor=(CR, CRE), pe=(CO, COE), redondo=1.):
    """Pata creme com a bota de cobalto em bicos. c = (lado, z) do eixo da pata, perto do pe."""
    def f(t):
        a, Y, z = P_(A, t); g = np.arctan2(abs(a) - c[0], z - c[1]); b = t.n @ SD > .40; t.cor(cor[0]); t.cor(cor[1], b); m = Y > Y0 + alto * abs(((g * picos / (2 * np.pi) + .5) % 1) - .5) * 2 if redondo == 1. else Y > Y0 + alto * (abs(((g * picos / (2 * np.pi) + .5) % 1) - .5) * 2) ** redondo; t.cor(pe[0], m); t.cor(pe[1], m & b); return t.img
    return f
