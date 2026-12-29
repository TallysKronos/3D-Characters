"""Motor das técnicas em área: o corpo percorre a arena em metros e as patas travam no chão.

Segue o estudo soulmonsters-skills-animation-study: raiz no mundo -> pose -> apoios -> cauda e cabeça.
Tudo é calculado a partir da pose de referência a cada quadro; só a cauda tem memória (mola).
Convenção: +Y sobe, +Z é a frente, +X é a esquerda da criatura. Graus: +x inclina o focinho para baixo, +y vira à esquerda, +z tomba à direita.
"""
import os, sys, json, struct
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(AQUI))
from carinho import Mon
FPS = 60
V = lambda *a: np.array(a, float)
un = lambda v: v / max(1e-9, np.linalg.norm(v))
suave = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0., 1.))
def rx(g): c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(g): c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(g): c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
eul = lambda p, y=0, r=0: ry(y) @ rx(p) @ rz(r)
def quat(R):
    w = np.sqrt(max(0, 1 + R[0, 0] + R[1, 1] + R[2, 2])) / 2; x = np.sqrt(max(0, 1 + R[0, 0] - R[1, 1] - R[2, 2])) / 2; y = np.sqrt(max(0, 1 - R[0, 0] + R[1, 1] - R[2, 2])) / 2; z = np.sqrt(max(0, 1 - R[0, 0] - R[1, 1] + R[2, 2])) / 2
    k = int(np.argmax([w, x, y, z]))
    if k == 0: x, y, z = (R[2, 1] - R[1, 2]) / (4 * w), (R[0, 2] - R[2, 0]) / (4 * w), (R[1, 0] - R[0, 1]) / (4 * w)
    elif k == 1: w, y, z = (R[2, 1] - R[1, 2]) / (4 * x), (R[0, 1] + R[1, 0]) / (4 * x), (R[0, 2] + R[2, 0]) / (4 * x)
    elif k == 2: w, x, z = (R[0, 2] - R[2, 0]) / (4 * y), (R[0, 1] + R[1, 0]) / (4 * y), (R[1, 2] + R[2, 1]) / (4 * y)
    else: w, x, y = (R[1, 0] - R[0, 1]) / (4 * z), (R[0, 2] + R[2, 0]) / (4 * z), (R[1, 2] + R[2, 1]) / (4 * z)
    return un(V(x, y, z, w))
def mat(q): x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def meio(A, B, w):                                          # mistura curta entre dois giros
    a, b = quat(A), quat(B); b = -b if a @ b < 0 else b; return mat(un(a * (1 - w) + b * w))
def curva(chaves):
    """Curva por quadros-chave sem passar do ponto (PCHIP): [(quadro, valor), ...]."""
    x = np.array([k[0] for k in chaves], float); y = np.array([k[1] for k in chaves], float)
    if len(x) == 1: return lambda f: float(y[0])
    h, d = np.diff(x), np.diff(y) / np.diff(x); m = np.zeros(len(x))
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0: a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    def f(t):
        t = float(np.clip(t, x[0], x[-1])); i = int(np.clip(np.searchsorted(x, t, 'right') - 1, 0, len(h) - 1)); u = (t - x[i]) / h[i]
        return float(y[i] * (1 + 2 * u) * (1 - u) ** 2 + m[i] * h[i] * u * (1 - u) ** 2 + y[i + 1] * u * u * (3 - 2 * u) + m[i + 1] * h[i] * u * u * (u - 1))
    return f
class Percurso:
    """Trechos de Bézier ligando os pontos da planta; cada trecho anda por distância, não pelo parâmetro."""
    def __init__(s, trechos):
        s.T = []
        for p0, g0, p1, g1, k in trechos:
            p0, p1 = V(*p0), V(*p1); c = np.linalg.norm(p1 - p0) * k; d = lambda g: V(np.sin(np.radians(g)), np.cos(np.radians(g))); u = np.linspace(0, 1, 400)[:, None]
            q = (1-u)**3*p0 + 3*(1-u)**2*u*(p0 + d(g0)*c) + 3*(1-u)*u*u*(p1 - d(g1)*c) + u**3*p1; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; s.T.append((q, L / L[-1], L[-1]))
    def __call__(s, x):
        i = int(np.clip(np.floor(x), 0, len(s.T) - 1)); q, L, _ = s.T[i]; u = np.clip(x - i, 0, 1); return V(np.interp(u, L, q[:, 0]), np.interp(u, L, q[:, 1]))

PATAS = {'FE': ('braco_E', 'antebraco_E', 'mao_E'), 'FD': ('braco_D', 'antebraco_D', 'mao_D'), 'TE': ('coxa_E', 'canela_E', 'pe_E'), 'TD': ('coxa_D', 'canela_D', 'pe_D')}
class Corpo:
    def __init__(s, glb, altura):
        s.m = Mon(glb); m = s.m; s.no = {n: i for i, n in enumerate(m.nome)}; s.loc = {n: V(*m.no[i].get('translation', (0, 0, 0))) for n, i in s.no.items()}; s.pai = {n: m.nome[m.pai[i]] if i in m.pai else None for n, i in s.no.items()}
        s.ref = {}; [s._ref(n) for n in s.no]; s.top = float(m.P[:, 1].max()); s.k = altura / s.top; s.ossos = [m.nome[i] for i in m.J]; s.espera = {n: mat(m.base[s.no[n]][0]) for n in s.ossos}; s.esp_pos = m.base[s.no['quadril']][1]
        dom = m.Jv[np.arange(len(m.P)), m.W.argmax(1)]; s.dom = np.array(s.ossos)[dom]; s.bola, s.sola = {}, {}
        for k, (a, b, c) in PATAS.items():                  # almofada: o ponto de apoio, debaixo da raiz dos dedos
            X = c_ = m.P[s.dom == c]; X = X[X[:, 1] < .02]; s.sola[k] = c_[::3] - s.ref[c]; s.bola[k] = V(s.ref[c][0], 0., np.percentile(X[:, 2], 62)) - s.ref[c]
        s.seg = {k: (s.loc[b], s.loc[c]) for k, (a, b, c) in PATAS.items()}; s.perna = {k: sum(map(np.linalg.norm, v)) for k, v in s.seg.items()}; s.HQ = float(s.ref['quadril'][1])
    def _ref(s, n): s.ref[n] = s.ref[n] if n in s.ref else s.loc[n] + (s._ref(s.pai[n]) if s.pai[n] else 0); return s.ref[n]

def quadro3(u, v): v = un(v - u * (u @ v)); return np.stack([u, v, np.cross(u, v)], 1)
def dois_ossos(S, T, a0, b0, guia, guia0):
    """Duas articulações até T. Devolve os giros no mundo e quanto faltou de alcance."""
    a, b = np.linalg.norm(a0), np.linalg.norm(b0); v = T - S; D = np.linalg.norm(v); u = v / D if D > 1e-6 else V(0, -1, 0); d = np.clip(D, abs(a - b) + 1e-3, (a + b) * .9992)
    x = (a * a - b * b + d * d) / (2 * d); h = np.sqrt(max(0, a * a - x * x)); g = guia - u * (u @ guia); g = un(g) if np.linalg.norm(g) > 1e-3 else V(0, 0, -1)
    J = S + x * u + h * g; A, B = un(J - S), un(S + d * u - J); n0 = np.cross(un(guia0), V(0, -1, 0)); n = np.cross(g, u)
    f = lambda e, q: np.stack([e, un(np.cross(un(q - e * (e @ q)), e)), un(q - e * (e @ q))], 1)
    return f(A, n) @ f(un(a0), n0).T, f(B, n) @ f(un(b0), n0).T, max(0., D - (a + b) * .9992)

def grava_glb(corpo, saida, clipe, Q, extras, passo=.5):
    """Copia o modelo e acrescenta o clipe. Q: por quadro, {osso: (giro local 3x3, posição ou None)}."""
    m = corpo.m; G, B = json.loads(json.dumps(m.G)), bytearray(m.B); G['animations'] = [a for a in G['animations'] if a['name'] != clipe]
    def poe(a, tipo):
        while len(B) % 4: B.append(0)
        a = np.asarray(a, '<f4'); G['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes)); B.extend(a.tobytes()); d = dict(bufferView=len(G['bufferViews']) - 1, componentType=5126, count=len(a), type=tipo)
        if tipo == 'SCALAR': d.update(min=[float(a.min())], max=[float(a.max())])
        G['accessors'].append(d); return len(G['accessors']) - 1
    tt = poe(np.arange(len(Q)) * passo / FPS, 'SCALAR'); sa, ca = [], []
    for o in corpo.ossos:
        q = np.array([quat(x[o][0]) for x in Q])
        for i in range(1, len(q)): q[i] = -q[i] if q[i] @ q[i - 1] < 0 else q[i]
        sa.append(dict(input=tt, output=poe(q, 'VEC4'), interpolation='LINEAR')); ca.append(dict(sampler=len(sa) - 1, target=dict(node=corpo.no[o], path='rotation')))
        if o == 'quadril': sa.append(dict(input=tt, output=poe(np.array([x[o][1] for x in Q]), 'VEC3'), interpolation='LINEAR')); ca.append(dict(sampler=len(sa) - 1, target=dict(node=corpo.no[o], path='translation')))
    G['animations'].append(dict(name=clipe, samplers=sa, channels=ca, extras=extras))
    while len(B) % 4: B.append(0)
    G['buffers'][0]['byteLength'] = len(B); j = json.dumps(G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4)
    open(saida, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B))
