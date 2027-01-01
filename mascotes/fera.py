"""Motor dos hibridos de combate (1099 em diante): quatro patas presas no mundo, curva de avanco separada e 30 quadros por segundo.

1. Clipe no lugar: a raiz anda numa curva propria (`raiz(q)` = lado, frente, rumo) que vai para um arquivo a parte. Cada pata e dada em metros do mundo; o clipe recebe a conta inversa, entao a pata plantada nao escorrega quando o jogo aplica a curva.
2. Pata: lista de voos (q0, q1, (lado, frente), rumo, [(q, lado, alto, frente, ponta), ...]). Entre dois voos ela esta plantada. Os pontos do meio sao relativos ao corpo; saida e chegada saem do mundo.
3. Escapula: desliza pela caixa toracica junto com a pata da frente antes de o cotovelo abrir.
4. Pescoco, juba, carga, colar e cauda tem mola propria e chegam depois.
"""
import os
import numpy as np
from lowpoly import V, quat, qmul, vira, matriz
from anima import S, cena, inv, pisa, mistura
from nado import gira
from carga import Carga
PATAS = ('E', 'D', 'bE', 'bD'); FPS = 30
# limites das juntas: tronco e boca em graus por eixo (x, y, z); cotovelo e joelho pelo angulo de dentro (fechado, aberto)
LIM = dict(cintura=(18, 18, 9), lombo=(18, 20, 9), peito=(24, 24, 12), pescoco=(46, 40, 16), cabeca=(38, 40, 20)); BOCA = (-14, 26); DOBRA = {'@b': (34, 166), '@': (48, 150)}
def cabe(v, m):
    """Limite macio: livre ate 80 por cento do curso, depois resiste."""
    a = abs(v); k = .8 * m; return v if a <= k else float(np.sign(v) * (k + (m - k) * np.tanh((a - k) / (m - k))))
sv = lambda x: float(np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)))
def rot(g, p): c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); return np.array([p[0] * c + p[1] * s, -p[0] * s + p[1] * c])      # rumo positivo = para a esquerda (+x)
def macia(T, X):
    """Curva que passa pelos pontos sem passar do ponto: Hermite com tangente limitada, parada nas pontas."""
    T, X = np.array(T, float), np.array(X, float); d = np.diff(X, axis=0) / np.diff(T)[:, None]; m = np.zeros_like(X)
    for i in range(1, len(T) - 1): a, b = d[i - 1], d[i]; m[i] = np.where(a * b > 0, 2 * a * b / (a + b + 1e-12 * np.sign(a + b + 1e-30)), 0)
    def f(t): i = int(np.clip(np.searchsorted(T, t, 'right') - 1, 0, len(T) - 2)); h = T[i + 1] - T[i]; u = np.clip((t - T[i]) / h, 0, 1); return (2 * u ** 3 - 3 * u * u + 1) * X[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (3 * u * u - 2 * u ** 3) * X[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
    return f
class Fera(Carga):
    def __init__(s, m, lacos=(), esc=13., piso=('colar', 'cauda', 'pano', 'pescoco', 'crina'), **k):
        s.densos = ('correr',)      # apoio curto demais para 30 poses por segundo: a pata escorregava entre uma pose e outra
        # SO='skill1 correr' no ambiente gera so esses clipes, para ajustar rapido
        pura = m.anim; so = os.environ.get('SO', '').split(); m.anim = lambda n, d, f: pura(n, d, f, FPS * (4 if n in s.densos else 1)) if not so or n in ('espera', *so) else None; super().__init__(m, **k); s.lacos = ('espera', 'andar', 'vitoria', *lacos); s.piso, s.esc, s.curvas, s.abre, s.fica, s.voos = piso, esc, {}, (), (), {}
        s.olhar = {}; s.casa = {q: V(*s.p[('mao_' if q[0] == 'b' else 'pe_') + q[-1]])[[0, 2]] for q in PATAS}
    def _molas(s, P, J, repete=None): super()._molas(P, J, s.lacos); s._piso(P, J)
    def _piso(s, P, J):
        """Pingente, pano, cauda e cabeca nunca entram no chao: o osso levanta so o necessario, no plano em que ele cairia (pingente para a frente, pano para fora, cauda e pescoco inteiros pela base)."""
        pos = {o[0]: o[2] for o in s.m.ossos}; I = {}
        for o in s.nomes:
            if o in s.piso or o[:-2] in s.piso:      # o osso responde por tudo que esta pendurado nele
                F = [o]
                for f in s.nomes: F += [f] if s.pai[f] in F and not f.startswith(('crina', 'orelha')) else []
                I[o] = [(f, x[::max(1, len(x) // 700)]) for f in F for x in [P[J == s.nomes.index(f)] - pos[f]] if len(x)]
        eixo = {o: V(0, 0, 1 if o[-1] == 'E' else -1) if o.startswith('pano') else V(1 if o.startswith(('cauda', 'crina')) else -1, 0, 0) for o in I}; q_ = lambda e, g: (*(e * np.sin(np.radians(g) / 2)), float(np.cos(np.radians(g) / 2)))
        def mundo(ps, o):
            c = [o]
            while s.pai[c[0]]: c.insert(0, s.pai[c[0]])
            g, t = quat(ps.get(c[0], (0, 0, 0))), pos[c[0]] + V(*ps.get('pos', (0, 0, 0)))
            for a, b in zip(c, c[1:]): t = gira(g, pos[b] - pos[a] + V(*ps.get('~' + b, (0, 0, 0)))) + t; g = qmul(g, quat(ps.get(b, (0, 0, 0))))
            return g, t
        grade = np.arange(0, 115, 3.)
        for nome, _, C in s.m.anims:
            for o in I:                                                          # primeiro acha o giro de cada quadro, depois alisa no tempo e so entao aplica
                A, M_ = np.zeros(len(C)), []
                for h, ps in enumerate(C):
                    g, t0 = mundo(ps, o); M_.append(g); g_, t_, X_ = {o: g}, {o: V(0, 0, 0)}, []
                    for f, x in I[o]:
                        if f != o: b = s.pai[f]; t_[f] = gira(g_[b], pos[f] - pos[b]) + t_[b]; g_[f] = qmul(g_[b], quat(ps.get(f, (0, 0, 0))))
                        X_.append(x @ matriz(g_[f]).T + t_[f])
                    x = np.concatenate(X_); bx = lambda r: float((x @ matriz(q_(eixo[o], r)).T)[:, 1].min()) + t0[1]
                    if bx(0) < .012:
                        y = np.array([bx(r) for r in grade]); k = int(np.argmax(y >= .012)) if (y >= .012).any() else int(y.argmax()); A[h] = grade[k]
                        if y[k] >= .012 and k: A[h] = np.interp(.012, [y[k - 1], y[k]], [grade[k - 1], grade[k]])
                        if o == 'pescoco' and A[h] > 20: A[h] = 0      # a barba fica atras do queixo: erguer o pescoco a enterra mais; ai quem resolve e a pose, recolhendo o queixo
                if not A.any(): continue
                n = len(A); laco = nome in s.lacos; v = np.r_[A[:-1], A[:-1], A[:-1], A[:1]] if laco else np.pad(A, 6, 'edge'); v = np.max([np.roll(v, d) for d in range(-2, 3)], 0); v = np.mean([np.roll(v, d) for d in range(-2, 3)], 0); v = v[n - 1:2 * n - 1] if laco else v[6:-6]
                for ps, g, r in zip(C, M_, v):
                    if r > .01: ps[o] = qmul(qmul(quat(ps.get(o, (0, 0, 0))), inv(g)), qmul(q_(eixo[o], r), g))
    def resolve(s, ps, dep=None, dt=0):
        ps = dict(ps); Y = {q: ps.pop('@y' + q)[0] for q in PATAS if '@y' + q in ps}; garra = {q: ps.pop('@g' + q)[0] for q in PATAS if '@g' + q in ps}
        for o, m_ in LIM.items():
            if len(ps.get(o, ())) == 3: ps[o] = tuple(cabe(v, x) for v, x in zip(ps[o], m_))
        if len(ps.get('queixo', ())) == 3: ps['queixo'] = (float(np.clip(ps['queixo'][0], *BOCA)), *ps['queixo'][1:])
        for l in 'ED':
            d = ps.get('@b' + l, (0,) * 5); e = 'escapula_' + l; ps[e] = tuple(qmul(quat((float(np.clip(-s.esc * d[2], -11, 11)), 0, 0)), quat(ps.get(e, (0, 0, 0)))))
        pt = {q: ps.get('@' + q, (0,) * 5)[3] for q in PATAS}; alt = {q: ps.get('@' + q, (0,) * 5)[1] for q in PATAS}; dx_ = {}
        if 'dedoa_E' in s.nomes:      # dedo: fica chato quando o calcanhar sobe, relaxa e fecha no ar, abre ao receber peso; garra = estica no golpe
            s.pe.sola_viva = {}
            for q in PATAS:
                w = sv(alt[q] / .12); x = dx_[q] = (1 - w) * -max(pt[q], 0) + w * (12 - .25 * pt[q]) - 26 * garra.get(q, 0.); k = '@b' if q[0] == 'b' else '@'; mx = matriz(quat((x, 0, 0))).T; s.pe.sola_viva['@' + q] = np.concatenate([s.pe.sola[k]] + [X @ mx + j for X, j in s.pe.dedos[k]])      # a perna mede a sola com os dedos ja dobrados
        R = s._cabe_perna(ps, dep, dt)
        if 'dedoa_E' in s.nomes:
            for q in PATAS: w = sv(alt[q] / .12); g = garra.get(q, 0.); x = dx_[q]; y = (1 - w) * 5 - w * 4 + 8 * g; e = 1 if q[-1] == 'E' else -1; o = 'dedo' if q[0] == 'b' else 'dedot'; R[o + 'a_' + q[-1]] = (x, -e * y, 0); R[o + 'b_' + q[-1]] = (x, e * y, 0)
        if 'bochecha_E' in s.nomes:
            b = ps.get('queixo', (0, 0, 0)); b = float(b[0]) if len(b) == 3 else 0.
            for l in 'ED': R['bochecha_' + l] = (.42 * b, 0, 0); R['maca_' + l] = (-.40 * max(0., b - 2), 0, 0)
        for q, g in Y.items(): o = ('mao_' if q[0] == 'b' else 'pe_') + q[-1]; w = quat((pt[q], 0, 0)); R[o] = qmul(quat(R[o]), qmul(qmul(inv(w), quat((0, g, 0))), w))
        return R
    def _cabe_perna(s, ps, dep, dt):
        """Cotovelo e joelho dentro do curso: o corpo cede um pouco (sobe ou desce) em vez de a perna esticar como vara ou fechar demais."""
        y0 = ps.get('pos', (0, 0, 0)); dy = 0.
        for _ in range(4):
            R = super().resolve({**ps, 'pos': (y0[0], y0[1] + dy, y0[2])}, dep, dt); quer = []
            for k in PATAS:
                if ps.get('@' + k, (0,) * 5)[1] > .02 or ps.get('@' + k, (0, 0, 0, 0, 1))[4] < .9: continue
                t = '@b' if k[0] == 'b' else '@'; a, b, c = ((o + '_' + k[-1]) for o in (('braco', 'antebraco', 'mao') if t == '@b' else ('coxa', 'canela', 'pe'))); u = s.p[a] - s.p[b]; v = gira(quat(R.get(b, (0, 0, 0))), s.p[c] - s.p[b]); la, lb = np.linalg.norm(u), np.linalg.norm(v); g = float(np.degrees(np.arccos(np.clip(u @ v / la / lb, -1, 1)))); mi, mx = DOBRA[t]; d = lambda g: float(np.sqrt(la * la + lb * lb - 2 * la * lb * np.cos(np.radians(g))))
                if g > mx: quer.append(d(mx) - d(g))
                elif g < mi and ps.get('pos', (0, 0, 0))[1] > -.28: quer.append(d(mi) - d(g))      # deitado pode fechar
            if not quer: break
            dy += max(-.05, min(.05, min(quer) if min(quer) < 0 else max(quer))) * 1.05
        s.cedeu = max(getattr(s, 'cedeu', 0.), abs(dy)); return R
    # ---------- ciclos: fases e apoios do estudo
    def ciclo(s, t, atraso, comp, alto, apoio, calc=2, bico=14, pende=12, lado=0., centro=-.34):
        """centro: a pata da frente descansa bem a frente do ombro; no passo ela trabalha embaixo dele."""
        R = {}
        for q in PATAS: x, y, z, g = pisa(t - atraso[q], comp, alto, apoio, calc, bico, pende, lado); R['@' + q] = (x, y, z + (centro if q[0] == 'b' else 0), g, 1)
        return R
    def reage(s, patas, base=-.085, afunda=(.020, .012), lado=.045, giro=(9., 10.), rola=(4., 4.5), cabeca=(3.5, .085), arfa=2., n=240):
        """Corpo que nasce das patas: patas(t) = as quatro em um ciclo. Devolve corpo(t).
        Quadril gira com a passada de tras e o peito com a da frente; os ossos do meio recebem a diferenca, com atraso, e a curva corre pela coluna. O peso pende para o lado que segura; cada pancada de pata afunda o corpo e depois a cabeca."""
        F = [patas(i / n) for i in range(n)]; z = {k: np.array([f['@' + k][2] for f in F]) for k in PATAS}; ar = {k: np.array([f['@' + k][1] for f in F]) for k in PATAS}; f_ = np.fft.rfftfreq(n, 1 / n); lisa = lambda x, h: np.fft.irfft(np.fft.rfft(x) * np.exp(-(f_ / h) ** 2), n)
        seg = {k: lisa((ar[k] < .004).astype(float), 5.) for k in PATAS}; bate = {}
        for k in PATAS:
            c = ar[k] < .004; i0 = next(i for i in range(n) if c[i] and not c[i - 1]); u = ((np.arange(n) - i0) / n) % 1; bate[k] = u / .06 * np.exp(1 - u / .06)      # afunda rapido, volta devagar
        dF, dT = z['bE'] - z['bD'], z['E'] - z['D']; am = lambda x: x / (abs(x).max() + 1e-9); gq, gp = -giro[0] * am(lisa(dT, 2.5)), -giro[1] * am(lisa(dF, 2.5)); pF, pT = lisa(seg['bE'] - seg['bD'], 2.5), lisa(seg['E'] - seg['D'], 2.5); bF, bT = bate['bE'] + bate['bD'], bate['E'] + bate['D']; bF, bT = bF - bF.mean(), bT - bT.mean(); x_ = lado * am(lisa(.6 * pF + .4 * pT, 1.5)); y_ = -afunda[0] * bF - afunda[1] * bT
        at = lambda v, t, d=0.: float(np.interp(((t - d) % 1) * n, np.arange(n + 1), np.r_[v, v[:1]]))
        def corpo(t):
            q = at(gq, t); p = at(gp, t, .02); m1, m2 = at(gq, t, .03) * .66 + at(gp, t, .0) * .34, at(gq, t, .05) * .33 + at(gp, t, .01) * .67; rq, rp = -rola[0] * at(am(pT), t), -rola[1] * at(am(pF), t, .01); k = at(gp, t, cabeca[1])
            c = {'pos': (at(x_, t), base + at(y_, t), .012 * at(am(bT), t, .10)), 'quadril': (arfa * .5 * at(am(bT), t, .02) , q, rq), 'cintura': (0, m1 - q, .3 * (rp - rq)), 'lombo': (-.4 * arfa * at(am(bT), t, .05), m2 - m1, .35 * (rp - rq)), 'peito': (arfa * at(am(bF), t, .02), p - m2, .35 * (rp - rq)), 'pescoco': (cabeca[0] * at(am(bF), t, cabeca[1]), -.62 * k, -.4 * rp), 'cabeca': (-.75 * cabeca[0] * at(am(bF), t, cabeca[1] + .05), -.38 * at(gp, t, cabeca[1] + .05), -.35 * rp),
                 'cauda': (0, -1.4 * at(gq, t, .10), -.8 * rq), 'cauda2': (0, -1.2 * at(gq, t, .18), 0), 'colar': (-.8 * arfa * at(am(bF), t, .1), 0, 0)}
            for l in 'ED': o = 'D' if l == 'E' else 'E'; e = 1 if l == 'E' else -1; c['escapula_' + l] = (0, 0, e * 3.2 * (at(seg['b' + l], t) - .6)); c['orelha_' + l] = (2.5 * at(am(bF), t, .12), 0, 0)      # a espadua de quem segura sobe pelo dorso
            return c
        return corpo
    def anda(s, nome, dur, comp, apoio, atraso): s.voos[nome] = {q: [((atraso[q] + apoio) % 1 * dur * FPS, (atraso[q] + 1) % 1 * dur * FPS)] for q in PATAS}; v = comp * s.L / apoio; n = round(dur * FPS); s.curvas[nome] = [(0., v * i / n, 0.) for i in range(n + 1)]
    # ---------- clipes presos no mundo
    def preso(s, nome, N, corpo, raiz=lambda q: (0., 0., 0.), patas={}, chao={}):
        """Devolve pose(t). corpo = [(quadro, pose, ritmo)]; chao = {pata: (lado, frente)} de onde ela ja sai plantada, em metros a partir do lugar de repouso."""
        C = corpo if callable(corpo) else cena(*[(q[0] / N, *q[1:]) for q in corpo]); s.curvas[nome] = [tuple(float(v) for v in raiz(q)) for q in range(N + 1)]; s.voos[nome] = {k: [(float(v[0]), float(v[1])) for v in patas.get(k, [])] for k in PATAS}; K = {}
        def rel(q, w, th): x, z, r = raiz(q); return rot(-r, np.array(w) - [x, z]), th - r
        for k in PATAS:
            c, onde, rumo, L = s.casa[k], np.array(chao.get(k, (0, 0)), float) + s.casa[k], 0., []; e = 1 if k[-1] == 'E' else -1
            for q0, q1, (x, z), r, meio in patas.get(k, []):
                novo = np.array([x * e, z]) + c if r == 0 else rot(r, c) + [x * e, z]; a, ra = rel(q0, onde, rumo); b, rb = rel(q1, novo, r); mm = meio
                if isinstance(meio, (int, float)): h = (a + b) / 2 - c; mm = [((q0 + q1) / 2, e * h[0], meio, h[1], 10)]
                T = [q0] + [p[0] for p in mm] + [q1]; X = [[*(a - c), 0, 0]] + [[p[1] * e, p[3], p[2], p[4]] for p in mm] + [[*(b - c), 0, 0]]; L.append((q0, q1, macia(T, X), onde.copy(), rumo, novo, r, ra, rb)); onde, rumo = novo, r
            K[k] = (c, e, L, onde, rumo, np.array(chao.get(k, (0, 0)), float) + c)
        def pose(t):
            q = t * N; P = dict(C(t))
            for k, (c, e, L, fim, rf, ini) in K.items():
                p = None; onde, rumo = ini, 0.
                for q0, q1, f, o0, r0, o1, r1, ra, rb in L:
                    if q >= q1: onde, rumo = o1, r1
                    elif q > q0: p = f(q); y = ra + (rb - ra) * sv((q - q0) / (q1 - q0)); break
                    else: break
                if p is None: d, y = rel(q, onde, rumo); p = [*(d - c), 0, 0]
                P['@' + k] = (e * p[0] / s.L, p[2] / s.L, p[1] / s.L, p[3], 1)
                if abs(y) > 1e-6: P['@y' + k] = (y, 0, 0, 0, 1)
            return P
        return pose
    ATRASO = dict(quadril=-1.2, cintura=-.7, lombo=-.3, peito=0., escapula=-.6, pescoco=.8, cabeca=1.5, queixo=.4, orelha=2.2, colar=1.5, cauda=2.4, cauda2=4.2)
    def cadeia(s, N, base, K, atraso={}):
        """Golpe em cadeia. K = [(quadro, dif)], dif = soma sobre a espera, em graus. Nenhum osso para numa pose de passagem: so para onde o movimento inverte. Cada osso tem o seu atraso em quadros (quadril puxa, cauda chega por ultimo), que some nas pontas do clipe."""
        at = {**s.ATRASO, **atraso}; T = [q for q, _ in K]; O = sorted({o for _, d in K for o in d}); F = {o: macia(T, [d.get(o, (0, 0, 0)) for _, d in K]) for o in O}
        def corpo(t):
            q = t * N; D = {}
            for o in O:
                d = at.get(o, at.get(o[:-2], 0.)); w = min(1., q / 4, (N - q) / 7); D[o] = tuple(float(v) for v in F[o](float(np.clip(q - d * max(0., w), 0, N))))
            return s.soma(base, D)
        return corpo
    def garras(s, f, N, G):
        """G = {pata: [(quadro, quanto)]}: a garra abre e estica durante o golpe."""
        F = {k: macia([q for q, _ in v], [[x] for _, x in v]) for k, v in G.items()}
        def pose(t): P = f(t); P.update({'@g' + k: (float(g(t * N)[0]), 0, 0, 0, 1) for k, g in F.items()}); return P
        return pose
    PANCADA = dict(cabeca=-.4, pescoco=0., peito=.5, lombo=1., cintura=1.3, quadril=1.7)      # o golpe recebido entra pela frente e desce pela coluna
    def vida(s, nome, quadros, K, passos=()):
        """Gesto vivo por cima da espera, em cadeia. quadros a 24 por segundo; passos = [(quadro inicial, final, pata, alto, frente, ponta)]: levanta e devolve no mesmo lugar, em pernas."""
        k = max(1, round(quadros / 24 / s.d)); f = s.cadeia(quadros, {}, K)
        def g(t):
            P = s.soma(s.esp((t * k) % 1), f(t))
            for a, b, p, y, z, r in passos: u = float(np.clip((t * quadros - a) / (b - a), 0, 1)); w = np.sin(np.pi * u) ** 2; P = s.soma(P, {'@' + p: (0, y * w, z * w, r * w, 1)}) if w > 1e-6 else P
            return P
        s.m.anim(nome, quadros / 24, lambda t: s.resolve(g(t), g(min(1, t + 1 / quadros)))); s.m.gestos[nome] = k; s.tudo()
    def mira(s, nome, N, K):
        """Olhar do golpe: K = [(quadro, lado, alto, piscada)]."""
        f = macia([k[0] for k in K], [k[1:] for k in K]); s.olhar[nome] = [tuple(round(float(v), 3) for v in f(q)) for q in range(N + 1)]
    def extra(s, nome, dur, f): s.m.anim(nome, dur, lambda t: s.resolve(f(t))); s.tudo()
    def _emenda(s, m):
        """Fim e comeco dos clipes de uma vez so: apenas o que tem mola encosta na espera. Perna e raiz ficam como estao, senao a pata plantada escorrega."""
        super()._emenda(m); a = {n: C for n, _, C in m.anims}; z = a['espera'][0]
        for n, C in a.items():
            if n in s.lacos or n in m.gestos or n not in s.curvas: continue
            u = len(C) - 1
            for i, p in enumerate(C):
                w = max(0 if n in s.abre else sv(1 - i / 4), 0 if n in s.fica else sv(1 - (u - i) / 8))
                if w > 0:
                    for o in s.nomes:
                        if o.startswith(tuple(s.molas)): p[o] = mistura(p.get(o, (0, 0, 0)), z.get(o, (0, 0, 0)), w)
    def vira(s, nome, graus, N, passos, corpo, alto=.10, agacha=-.05):
        """Virada no lugar: a pata de dentro sai primeiro, em passos curtos na diagonal; a garupa alinha por ultimo."""
        e = 'E' if graus > 0 else 'D'; o = 'D' if e == 'E' else 'E'; ordem = ('b' + e, o, 'b' + o, e); u = (N - 6) / (passos + .45); du = u * .62; P = {}
        r = lambda q: (0., 0., graus * (.5 * sv((q - 1) / (N - 5)) + .5 * float(np.clip((q - 1) / (N - 5), 0, 1))))
        for i, k in enumerate(ordem): P[k] = [(2 + u * (j + i * .15) if i < 2 else 2 + u * (j + .30 + i * .10), 2 + u * (j + i * .15) + du if i < 2 else 2 + u * (j + .30 + i * .10) + du, (0, 0), graus * (j + 1) / passos, alto) for j in range(passos)]
        return s.preso(nome, N, corpo, r, P)
    def volta(s, nome, graus, N, passos=2, base={}, ch={}, calma=1., alto=.12):
        """Virada em cadeia: olho, cabeca, peito, cintura e quadril tem cada um a sua curva de rumo no mundo; o corpo curva em arco e a garupa so sai do lugar quando a coluna ja puxou.
        ch = onde cada pata descansa alem de `casa` (metros); calma 1 = imponente, 0 = combate. O peso sai de cima da pata antes de ela levantar."""
        e_ = 1. if graus > 0 else -1.; G = abs(graus); s5 = lambda u: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(float(np.clip(u, 0, 1)) ** .86); K = N / 60; tq = np.arange(0, N + .01, .25)
        cur = lambda a, d: (lambda q: G * s5((q - a * K) / (d * K))); cab_, pei_, qua_ = cur(3, 30 + 6 * calma), cur(9, 39), cur(18 - 2 * (1 - calma), 38); mole = lambda x, m: m * np.tanh(x / m)
        def rumos(q): h = qua_(q); c = h + mole(pei_(q) - h, 46.); return h, c, c + mole(cab_(q) - c + 5 * calma * np.exp(-((q / K - 38) / 6) ** 2), 58.)
        rz = lambda q: .5 * (rumos(q)[0] + rumos(q)[1]); zs = [float(s.p[o][2]) for o in ('quadril', 'cintura', 'lombo', 'peito')]; PC = (.30, .35, .35)
        def espinha(q):
            """Quadril e peito no mundo, so pelos rumos."""
            h, c, _ = rumos(q); P = rot(e_ * h, [0, zs[0]]); H, a = P, h
            for i in range(3): P = P + rot(e_ * a, [0, zs[i + 1] - zs[i]]); a += PC[i] * (c - h)
            return H, P, e_ * h, e_ * c
        # passos: a frente abre com a pata de dentro; a garupa vem um tempo atras, sempre em par diagonal com a frente
        d_, o_ = ('E', 'D') if e_ > 0 else ('D', 'E'); u = (N - 15 * K) / (2 * passos + 1.15); L_ = sorted([(8 * K + i * u, 'b' + (d_, o_)[i % 2]) for i in range(2 * passos)] + [(8 * K + (i + 1.35) * u, (d_, o_)[i % 2]) for i in range(2 * passos)]); ordem = [k for _, k in L_]; P, onde, rumo = {k: [] for k in PATAS}, {k: s.casa[k] + np.array(ch.get(k, (0, 0))) for k in PATAS}, dict.fromkeys(PATAS, 0.); casa = dict(onde)
        for i, (q0, k) in enumerate(L_):
            fim = k not in ordem[i + 1:]; q1 = q0 + u * (.80 if fim else .88); H, C, h, c = espinha(min(q1 + (.6 if k[0] == 'b' else .45) * u, N)); g = graus if fim else (c if k[0] == 'b' else h)
            w = rot(graus, casa[k]) if fim else (C + rot(c, s.casa[k] + .15 * (casa[k] - s.casa[k]) - [0, zs[3] + .05]) if k[0] == 'b' else H + rot(h, s.casa[k] + .4 * (casa[k] - s.casa[k]) - [0, zs[0]])); r = rot(g, s.casa[k]); lado = 1 if k[-1] == 'E' else -1
            P[k].append((q0, q1, ((w[0] - r[0]) * lado, w[1] - r[1]), g, alto * (1. if k[0] == 'b' else .75) * (.8 + .4 * min(1, abs(g - rumo[k]) / 45)))); onde[k], rumo[k] = w, g
        # peso: o centro do corpo procura o meio das patas que vao segurar
        X = np.zeros((len(tq), 2)); baque = np.zeros(len(tq))
        for i, q in enumerate(tq):
            W, Q = [], []
            for k in PATAS:
                x, w = casa[k], 1.
                for q0, q1, (a, b), g, _ in P[k]:
                    r = rot(g, s.casa[k]); y = np.array([r[0] + a * (1 if k[-1] == 'E' else -1), r[1] + b]); x = x + (y - x) * sv((q - q0) / (q1 - q0)); w *= 1 - sv((q - q0 + 5 * K) / (5 * K)) * (1 - sv((q - q1 + 1) / (4 * K))); baque[i] += np.exp(-((q - q1 - 2.2 * K) / (2.2 * K)) ** 2)
                W.append(w + .05); Q.append(x)
            W, Q = np.array(W), np.array(Q); X[i] = rot(-e_ * rz(q), (W[:, None] * Q).sum(0) / W.sum() - Q.mean(0))
        g_ = np.exp(-(np.arange(-24, 25) / 4 / (2.6 * K)) ** 2 / 2); g_ /= g_.sum(); X = np.stack([np.convolve(np.pad(v, 24, 'edge'), g_, 'valid') for v in X.T], 1); env = np.array([sv(q / (5 * K)) * sv((N - q) / (6 * K)) for q in tq]); X = np.c_[mole(.42 * X[:, 0], .11), mole(.30 * X[:, 1], .07)] * env[:, None]
        gira_ = np.gradient([rumos(q)[0] for q in tq], tq) * e_
        def corpo(t):
            q = t * N; h, c, k = rumos(q); r = rz(q); H = espinha(q)[0]; o = rot(-e_ * r, H) - [0, zs[0]]; x, z = (float(np.interp(q, tq, v)) for v in X.T); b = float(np.interp(q, tq, baque)); m_ = float(np.interp(q, tq, env)); arco = np.sin(np.pi * np.clip(q / N, 0, 1)) ** 2; d = c - h; f = k - c; gv = float(np.interp(q, tq, gira_)); j = lambda a, w: float(np.exp(-((q / K - a) / w) ** 2)) * m_
            B_ = {'pos': (o[0] + x, -.045 * arco - .016 * b, o[1] + z), 'quadril': (1.5 * j(24, 8), e_ * (h - r), -34 * x), 'cintura': (1.2 * arco, e_ * PC[0] * d, -.06 * e_ * d), 'lombo': (1.0 * arco, e_ * PC[1] * d, -.07 * e_ * d), 'peito': (2.5 * j(16, 8) - 1.5 * j(40, 9), e_ * PC[2] * d, 22 * x),
                  'pescoco': (5 * j(17, 9) - 5 * calma * j(42, 9), e_ * .52 * f, 0), 'cabeca': (-3 * j(17, 9) + 2 * calma * j(42, 9), e_ * .48 * f, -.13 * e_ * f), 'queixo': (-9 * calma * m_, 0, 0), 'cauda': (6 * m_, -2.6 * K * gv - .35 * e_ * d, 0), 'cauda2': (0, -1.8 * K * gv, 0)}
            for l in 'ED': de = (l == 'E') == (e_ > 0); B_['orelha_' + l] = (0, (-16 if l == 'E' else 16) * j(5 if de else 9, 5), 0)
            return s.soma(base, B_)
        foco = lambda q: (e_ * float(np.tanh((G * s5(q / (8 * K)) - rumos(q)[2]) / 26)), -.15 * calma * float(np.exp(-((q / K - 8) / 6) ** 2)), float(np.exp(-((q / K - 7.5) / 1.6) ** 2)) if calma > .5 else 0.)
        s.olhar[nome] = [tuple(round(v, 3) for v in foco(q)) for q in range(N + 1)]; s.rumos = getattr(s, 'rumos', {}); s.rumos[nome] = [tuple(e_ * v for v in rumos(q)) for q in range(N + 1)]
        return s.preso(nome, N, corpo, lambda q: (0., 0., e_ * rz(q)), P, {k: (v[0] * (1 if k[-1] == 'E' else 1), v[1]) for k, v in ch.items()})
