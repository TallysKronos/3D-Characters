"""Ferramentas das versoes com rosto vivo que partem do corpo antigo: cores chapadas, corpo com trocas, cabeca modelada numa regua e levada para outra."""
import os, types
import numpy as np
import rosto_vivo as rv
from lowpoly import V, rampa, uni
DEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dex')
c1 = lambda h: rampa(h)
def dois(r, sombra, cor): r[:] = [rampa(sombra)[0] if i < len(r) / 2 - .5 else rampa(cor)[0] for i in range(len(r))]; return r      # uma cor e uma sombra, no lugar da rampa
def corpo(nome, trocas=(), fora=(), tri=12000, atlas=1024, **dados):
    """Executa o script original com trocas de texto (cada trecho tem de existir uma vez) e sem as linhas que comecam por `fora`."""
    src = open(f'{DEX}/{nome}.py', encoding='utf8').read()
    for a, b in trocas: assert src.count(a) == 1, (src.count(a), a[:80]); src = src.replace(a, b)
    L = src.split('\n')
    for f in fora: assert sum(l.startswith(f) for l in L) == 1, f
    base = types.ModuleType(nome[4:] + '_corpo'); base.__file__ = f'{DEX}/{nome}.py'; base.__dict__.update(dados); exec(compile('\n'.join('' if l.startswith(tuple(fora) or ('\0',)) else l for l in L), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = tri; m.atlas = (atlas, atlas); return base, m
def fina(G):
    """Grade da vela com o dobro de linhas e colunas: a borda pintada segue a curva e o verso nao atravessa a frente (so para grades de 3 colunas)."""
    G = np.array(G, float); a, b, c = G[:, 0], G[:, 1], G[:, 2]; q = lambda s: a * (1 - s) * (1 - 2 * s) + b * 4 * s * (1 - s) + c * s * (2 * s - 1); G = np.stack([q(s) for s in (0, .25, .5, .75, 1)], 1); M = np.zeros((2 * len(G) - 1, *G.shape[1:])); M[::2] = G; M[1::2] = (G[1:] + G[:-1]) / 2; return [[V(*p) for p in l] for l in M]
def avesso(*pares):
    """Verso do pano: a mesma pintura, cada cor na propria sombra."""
    P = [(c1(a)[0], c1(b)[0]) for a, b in pares]
    def f(img):
        s = img.copy()
        for a, b in P: s[(img == a).all(-1)] = b
        return s
    return f
def leva(m, i0, k, de, para):
    """Pecas de i0 em diante: escala k em volta de `de`, que vai para `para`. A pintura continua na regua em que foi feita."""
    d, p = V(*de), V(*para)
    for q in m.pecas[i0:]:
        q['P'] = (q['P'] - d) * k + p; f = q['pinta']
        def nova(t, f=f):
            g = (t.x, t.y, t.z, t.p); t.x, t.y, t.z = ((c - b) / k + a for c, a, b in zip(g[:3], d, p)); t.p = np.stack([t.x, t.y, t.z], -1); r = f(t); t.x, t.y, t.z, t.p = g; return r
        q['pinta'] = nova
    return lambda x: (V(*x) - d) * k + p
def afim(antes, depois):
    """Escala e deslocamento por eixo que levam uma peca de antes para depois (proporcao mexe na cabeca depois de pronta)."""
    A, B = antes.reshape(-1, 3), depois.reshape(-1, 3); k = np.ptp(B, 0) / np.ptp(A, 0); d = B.mean(0) - A.mean(0) * k; assert abs(A * k + d - B).max() < 2e-3, abs(A * k + d - B).max(); return k, d
def eixos(no, giro, fino=1.):
    """Lado e alto do plano do olho, ja girados (graus: canto de fora sobe)."""
    n = uni(V(*no)); la = uni(V(n[2], 0, -n[0])); al = np.cross(n, la); al = al if al[1] > 0 else -al; g = np.radians(giro); return la * np.cos(g) + al * np.sin(g), (al * np.cos(g) - la * np.sin(g)) * fino
def olho(med, la, al, ponto=None, frente=None):
    f = lambda v: [round(float(x), 5) for x in v]; o = med['olho']; med['olho'] = [f(ponto) if ponto is not None else o[0], f(frente) if frente is not None else o[1], f(la), f(al)]; return med
def amendoa(m, osso, OC, NO, A, B, giro, cor, volta, tinta='1c0c16', lados=(-.020, .003, .0045, .006, .0065), oval=False):
    """Olho sem branco: folha em amendoa rente a pele, toda da cor da iris; a palpebra (volta) desce por cima. Devolve (pintura, k, medida do olho)."""
    LA, AL = eixos(NO, giro); NO = uni(V(*NO)); OC = V(*OC); lente = (lambda u: np.sqrt(np.clip(1 - u * u, 0, 1))) if oval else (lambda u: np.clip(1 - abs(u) ** 1.75, 0, 1)); k = B / .092; s = .070 * k / A; h = [x * A / .055 for x in lados]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; r = np.maximum(abs(v) / np.maximum(lente(u), 1e-3), abs(u)); t.cor(c1(volta))
        if not rv.LIMPA: t.cor(c1(tinta)); t.cor(c1(cor), r < .88); t.cor(c1(tinta), np.hypot(u / .2, v / .6) < 1)
        return t.img
    g = np.linspace(0, 2 * np.pi, 25); g[-1] = 0; m.pecas.append(dict(osso=osso, P=np.array([[OC + (LA * np.cos(x) * A + AL * np.sign(np.sin(x)) * lente(np.cos(x)) * B) * r + NO * e for x in g] for r, e in zip((1., 1., .85, .45, 0), h)]), n=24, pinta=pinta, par=True, dens=4., tampa=False, livre=False, solido=True))
    f = lambda v: [round(float(x), 5) for x in v]; return pinta, k, [f(OC + LA * .026 * k / s + AL * .002 * k), f(NO), f(LA * s), f(AL)]
def rente(m, OC, NO, A, B, giro, k, reto, sobe=.006, oval=False):
    """Depois de `amendoa`: troca a folha grossa por uma sem espessura (fechado, o olho nao deixa contorno) e devolve a medida do olho com a palpebra em outro giro (reto), para o olho fechado nao inclinar tanto quanto a forma."""
    q = m.pecas.pop(); NO = uni(V(*NO)); OC = V(*OC); la, al = eixos(NO, giro); lente = (lambda u: np.sqrt(np.clip(1 - u * u, 0, 1))) if oval else (lambda u: np.clip(1 - abs(u) ** 1.75, 0, 1))
    m.placa(q['osso'], [OC + NO * sobe + la * A * np.cos(g) + al * np.sign(np.sin(g)) * lente(np.cos(g)) * B for g in np.linspace(0, 2 * np.pi, 25)[:-1]], q['pinta'], olha=tuple(NO), par=True, dens=5.)
    s = .070 * k / A; LA, AL = eixos(NO, reto); f = lambda v: [round(float(x), 5) for x in v]; return [f(OC + LA * .026 * k / s + AL * .002 * k), f(NO), f(LA * s), f(AL)]
def suave(P, n=3):
    """Curva que passa pelos mesmos pontos com n vezes mais aneis."""
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); R = []
    for i in range(len(P) - 1):
        a, b, c, d = Q[i:i + 4]
        for t in np.arange(n) / n: R.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(R + [P[-1]])
class Plano:
    """Faz as vezes da pele para uma carta solta: sem volume por baixo, a pintura usa so t.u e t.v."""
    G = []
    def campo(s, P, tudo=False): z = np.zeros(len(P)); return (z, z.astype(int), z) if tudo else z
    def normal(s, P): return np.broadcast_to(V(0, 0, 1), P.shape).copy()
def fita(m, ossos, juntas, P, giro, frente, verso, dens=2., passa=.09, grosso=.16):
    """Fita inteira (par) que dobra sem emenda: P = [(x, y, z, meia largura)], juntas = onde (0..1) cada osso novo assume, giro = graus de torcao por ponto. frente/verso pintam com t.u (0 dentro, 1 fora) e t.v (0 raiz, 1 ponta)."""
    P = np.asarray(P, float); X, w = P[:, :3], P[:, 3]; T = uni(np.gradient(X, axis=0)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; L = s[-1]; s /= L
    C = uni(np.cross(V(0, 0, 1), T)); N = np.cross(T, C); a = np.radians(np.interp(s, np.linspace(0, 1, len(giro)), giro))[:, None]; C, N = C * np.cos(a) + N * np.sin(a), N * np.cos(a) - C * np.sin(a)
    nomes = [o[0] for o in m.ossos]; J = np.array([nomes.index(o) for o in ossos]); e = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); g = np.array([np.ones(len(s))] + [e((s - j) / (2 * passa) + .5) for j in juntas] + [np.zeros(len(s))]); W = (g[:-1] - g[1:]).T; W /= W.sum(1, keepdims=True)
    for lado, pinta in ((1, frente), (-1, verso)):
        A = np.stack([X - C * w[:, None], X + N * (lado * grosso * w)[:, None], X + C * w[:, None]], 1); Q = np.stack([np.broadcast_to(np.array([0, .5, 1]) * 2 * w.max(), (len(s), 3)), np.repeat(-s[:, None] * L, 3, 1)], -1); tr = []
        for i in range(len(s) - 1):
            for c in (0, 1):
                for t in ([(i, c), (i, c + 1), (i + 1, c + 1)], [(i, c), (i + 1, c + 1), (i + 1, c)]):
                    p = [A[k] for k in t]; n = np.cross(p[1] - p[0], p[2] - p[0])
                    if np.linalg.norm(n) > 1e-9: tr.append(t if n @ N[i] * lado > 0 else t[::-1])
        k = np.array(tr); r = k[..., 0]; m.pecas.append(dict(osso=ossos[0], carta=A[r, k[..., 1]], q=Q[r, k[..., 1]], J=np.broadcast_to(J, r.shape + (3,)).copy(), W=np.round(W[r], 3), pinta=pinta, par=True, dens=dens, livre=False, pele=Plano()))
class Oco:
    """Faz as vezes da pele para um corpo oco: so da a direcao de fora, para as sombras."""
    G = []
    def __init__(s, c, k): s.c, s.k = V(*c), V(*k)
    def campo(s, P, tudo=False): z = np.zeros(len(P)); return (z, z.astype(int), z) if tudo else z
    def normal(s, P): return uni((P - s.c) * s.k)
    def sombra(s, P, N): return np.zeros(len(P))
def couro(m, ossos, G, W, pinta, dens=2., centro=(0, .4, 0), k=(1, 1, 1)):
    """Pele inteirica (par) que dobra sem emenda: grade G [linha][coluna] da metade +X e peso W [linha][coluna][osso] de ate 3 ossos. Na pintura, t.u corre pela linha e t.v de cima para baixo."""
    G, W = np.asarray(G, float), np.asarray(W, float); R, C = G.shape[:2]; falta = 3 - len(ossos); ossos = list(ossos) + [ossos[0]] * falta; W = np.concatenate([W, np.zeros(W.shape[:2] + (falta,))], -1); W = np.round(W / W.sum(-1, keepdims=True), 3); nomes = [o[0] for o in m.ossos]; J = np.array([nomes.index(o) for o in ossos]); c = V(*centro)
    L = np.concatenate([np.zeros((R, 1)), np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2), 1)], 1); f = np.where(L[:, -1:] > 1e-6, L / np.maximum(L[:, -1:], 1e-9), np.linspace(0, 1, C)); y = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; Q = np.stack([f * L[:, -1].max(), np.repeat(-y[:, None], C, 1)], -1); tr = []
    for i in range(R - 1):
        for j in range(C - 1):
            for t in ([(i, j), (i, j + 1), (i + 1, j + 1)], [(i, j), (i + 1, j + 1), (i + 1, j)]):
                p = [G[a] for a in t]
                if np.linalg.norm(np.cross(p[1] - p[0], p[2] - p[0])) > 1e-9: tr.append(t)
    t = np.array(tr); r, q = t[..., 0], t[..., 1]; A = G[r, q]; vol = (np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]) * (A.mean(1) - c)).sum(); s = slice(None, None, 1 if vol > 0 else -1)
    m.pele = getattr(m, 'pele', None) or Oco(centro, k)      # avisa a malha que ha vertices com mais de um osso
    m.pecas.append(dict(osso=ossos[0], carta=A[:, s], q=Q[r, q][:, s], J=np.broadcast_to(J, r.shape + (len(J),)).copy(), W=W[r, q][:, s], pinta=pinta, par=True, dens=dens, livre=False, pele=Oco(centro, k)))
def degrau(y, a, b): x = np.clip((np.asarray(y, float) - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def almofada(G, esp, olha=(1, 0, 1)):
    """Fecha uma grade em volta, com espessura: devolve a grade em laco (frente e verso) para o couro."""
    G = np.asarray(G, float); N = uni(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); N = N if (N @ V(*olha)).sum() > 0 else -N; I = G - N * esp; a = lambda p, q: np.concatenate([p, q[::-1], p[:1]]); return np.array([a(I[0], I[0])] + [a(g, i) for g, i in zip(G, I)] + [a(I[-1], I[-1])])
def elip(m, osso, c, r, pinta, par=True, n=9, eixo='y', dens=1.):
    """Bolinha oval lisa: r = raios em x, y, z; eixo = por onde correm os aneis."""
    c = V(*c); a = np.radians([-90, -62, -24, 24, 62, 90]); x, y, z = r
    if eixo == 'y': m.tubo(osso, [(*(c + V(0, y * np.sin(q), 0)), x * np.cos(q) * (abs(q) < 1.5), z * np.cos(q) * (abs(q) < 1.5)) for q in a], pinta, n, (0, 0, 1), par, dens, livre=not par)
    else: m.tubo(osso, [(*(c + V(0, 0, z * np.sin(q))), x * np.cos(q) * (abs(q) < 1.5), y * np.cos(q) * (abs(q) < 1.5)) for q in a], pinta, n, (0, 1, 0), par, dens, livre=not par)
def cinto(m, osso, pts, r, pinta, n=7, par=True):
    """Cano deitado em volta do corpo: o corte fica sempre em pe, sem torcer quando o fio vira para tras (o friso torce)."""
    P = np.array(pts, float); T = uni(np.gradient(P, axis=0)); C = uni(np.cross(T, V(0, 1, 0))); m.tubo(osso, [(*p, r, r) for p in P], pinta, n, (0, 1, 0), par, tampa=False, livre=not par, tang=T, corte=C, dens=.8)
def grava(m, arq, pinta, med, caras, **k): return 0 if rv.grava(m, os.path.splitext(os.path.abspath(arq))[0] + '.glb', pinta, med, caras, **k) else 1
