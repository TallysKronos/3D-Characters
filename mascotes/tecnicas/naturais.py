"""Andar, correr, esperas e encontros entre dois mons, por tipo de corpo.

    python tecnicas/naturais.py <pasta 3d do jogo> <saída> [n processos] [modelo ...]

`passo` e `corre` são ciclos de 24 quadros. O pé de apoio recua em velocidade constante e o arquivo guarda `anda` (quanto o corpo avança
por ciclo, em unidades do modelo): o jogo acerta a cadência pela velocidade e o pé não patina. Os gestos (esperas e encontros) usam as
mesmas chaves de rapidos.py: tempo -1 é a saída, 0 o auge, 1 o repouso. Corrigir pelo tipo, nunca mon por mon.
"""
import rapidos as R
from rapidos import *
NC = 24; tau = 2 * np.pi; sen = lambda x: float(np.sin(tau * x)); cosn = lambda x: float(np.cos(tau * x)); FPSG = 25.
GESTOS = dict(olha=(30, 75), estica=(28, 70), coca=(30, 72), ola=(24, 60), cheira=(28, 66), brinca=(24, 62), impoe=(22, 56), recua=(24, 64), aninha=(32, 76))
# passo: quanto o pé recua no apoio (em pernas), apoio, altura do pé, sobe-desce, balanço lateral (graus), giro da bacia, inclinação, braço
JEITO = {
 'cacador':    dict(a=(.86, .64, .30, .030, 2.5, 5, 1, 0),   c=(1.25, .30, .46, .11, 2, 0, 2, 0),  marcha='galope'),
 'coice':      dict(a=(.90, .62, .36, .034, 2, 4, 0, 0),     c=(1.30, .27, .55, .13, 1.5, 0, 1, 0), marcha='galope'),
 'pesado':     dict(a=(.74, .70, .20, .026, 4.5, 4, 1, 0),   c=(.98, .46, .30, .06, 4, 4, 3, 0),   marcha='trote'),
 'inseto':     dict(a=(.62, .62, .28, .018, 1.5, 3, 0, 0),   c=(.82, .50, .36, .03, 2.5, 4, 2, 0), marcha='tripe'),
 'guerreiro':  dict(a=(.92, .61, .26, .040, 3, 8, 3, 26),    c=(1.20, .36, .62, .10, 3, 11, 14, 42)),
 'bruto':      dict(a=(.80, .66, .22, .050, 7, 9, 5, 24),    c=(1.00, .44, .42, .09, 7, 10, 13, 34)),
 'conjurador': dict(a=(.78, .63, .20, .026, 2, 6, 2, 15),    c=(1.10, .38, .48, .07, 2.5, 8, 15, 24)),
 'acrobata':   dict(a=(.96, .59, .34, .050, 3.5, 10, 3, 32), c=(1.30, .32, .72, .13, 3, 12, 15, 50)),
 'rapina':     dict(a=(.74, .63, .32, .036, 6, 6, 2, 12),    c=(1.08, .38, .56, .10, 4, 8, 11, 20)),
 'travesso':   dict(a=(.72, .60, .34, .050, 9, 8, 1, 24),    c=(1.02, .38, .54, .13, 7, 9, 9, 36), marcha='galope'),
 'nadador':    dict(a=(.74, .62, .3, .03, 3, 6, 2, 14),      c=(1.0, .4, .5, .08, 3, 8, 8, 22)),
 'serpente':   dict(a=(.6, .62, .3, .02, 3, 6, 2, 10),       c=(.9, .4, .5, .05, 3, 8, 5, 20)),
 'quique':     dict(a=(.7, .62, .3, .03, 6, 6, 1, 18),       c=(1.0, .4, .5, .12, 5, 8, 6, 30)),
}
def fases(b, tp, corre):
    """Instante em que cada pé toca o chão."""
    P = b.pes; m = JEITO[tp].get('marcha'); e = lambda p: 0 if p['x'] > 0 else 1
    if len(P) >= 5:                                          # três apoios de cada vez, com uma onda leve de trás para a frente
        r = {}
        for l in (0, 1):
            for i, k in enumerate(sorted([k for k in range(len(P)) if e(P[k]) == l], key=lambda k: P[k]['z'])): r[k] = (.5 * ((i + l) % 2) + .05 * i) % 1
        return [r[k] for k in range(len(P))]
    if b.quad:
        if not corre: return [(.5 * e(p) + (0 if p['tras'] else .25)) % 1 for p in P]           # traseira e, um quarto depois, a dianteira do mesmo lado
        if m == 'galope': return [(.12 * e(p) if p['tras'] else .46 + .13 * e(p)) for p in P]      # duas de trás, duas da frente, corpo recolhido no ar
        return [(.5 * e(p) + (0 if p['tras'] else .5)) % 1 for p in P]                          # trote: diagonais
    return [.5 * e(p) for p in P]
def cic(y): return np.concatenate([y, y[:1]])
def suaviza(y, n=2):
    for _ in range(n): y = .25 * np.roll(y, 1) + .5 * y + .25 * np.roll(y, -1)
    return y
def pe_em(u, d, A):
    """Fase do pé (0 = toque): deslocamento, altura 0..1 e giro do pé em graus (positivo = ponta para baixo)."""
    if u < d: x = u / d; return A * (1 - 2 * x), 0., 26 * float(suave((x - .72) / .28)) - 10 * (1 - float(suave(x / .14)))
    x = (u - d) / (1 - d); v = 2 * A * (1 - d) / d           # no ar: sai e chega com a velocidade do chão
    h00, h10, h01, h11 = 2*x**3 - 3*x**2 + 1, x**3 - 2*x**2 + x, -2*x**3 + 3*x**2, x**3 - x**2; v = min(v, 3.2 * A)
    return -A * h00 - v * h10 + A * h01 - v * h11, float(np.sin(np.pi * x ** .85) ** 1.15), 26 * (1 - float(suave(x / .35))) + 20 * float(np.sin(np.pi * min(1, x / .6))) * (x < .6) - 10 * float(suave((x - .7) / .3))
CARACOL = {'acervo/256', 'acervo/257', 'acervo/291', 'acervo/424'}      # escorregam mesmo pequenos
def marcha(b, tp, corre, est='bebe'):
    j = JEITO[tp]; pas, d, alt, bob, rol, yaw, inc, bra = j['c' if corre else 'a']; r = np.random.default_rng(zlib.crc32(b.nome.encode())); v = .93 + .14 * r.random(3); pas *= v[0]; rol *= v[1]; bra *= v[2]
    H, L = b.H, b.L; quad = b.quad; n6 = len(b.pes) >= 5; gal = corre and quad and j.get('marcha') == 'galope'; F = fases(b, tp, corre); tem = bool(b.pes); voa = not tem and (b.sobra or tp in ('nadador', 'rapina')); cobra = not tem and tp == 'serpente'; pula = not tem and not voa and not cobra; desliza = pula and (est in ('jovem', 'adulto') or b.nome in CARACOL); pula = pula and not desliza
    if tem and not quad and not n6: L = min(L, .55 * H)
    A = pas * L / 2; zc = {}
    for P in b.pes:                                          # o apoio fica debaixo do quadril ou do ombro, e a passada não passa do alcance da perna
        if not P['cad']: zc[P['o']] = 0.; A = min(A, .55 * max(P['L'], .12 * H)); continue
        c1, c2 = P['cad']; o = P['o']; h0 = b.X0[c1] - b.X0[o]; mx = .99 * (np.linalg.norm(b.off[c2]) + np.linalg.norm(b.off[o])); zc[o] = .75 * h0[2]; alt_ = h0[1] - (.13 if corre else .07) * P['L']; livre = np.sqrt(max(1e-9, mx * mx - alt_ * alt_ - h0[0] ** 2)); A = min(A, max(.22 * P['L'], livre - abs(h0[2] - zc[o])))
    anda = 2 * A / d
    if voa: anda = (.9 if corre else .55) * H * 1.5
    if cobra: anda = (.95 if corre else .6) * max(b.comp, .5 * H)
    if desliza: anda = (.8 if corre else .45) * H
    if pula: anda = (1.0 if corre else .5) * H
    tr, cb = b.ix.get('tronco', -1), b.ix.get('cabeca', -1); cad = lambda q: [k for k in range(b.n) if re.match(q, b.nj[k])]; caudas, corpos = cad('cauda|rabo|vibora|tail'), cad(r'corpo\d|pescoco'); prof = {k: sum(x in caudas for x in anc(b, k)) for k in caudas}; pc = {k: sum(x in corpos for x in anc(b, k)) for k in corpos}
    ante = [k for k in range(b.n) if re.match('antebraco', b.nj[k]) and k not in b.pernas]; Q, Pz = [], []; T = np.arange(NC) / NC; peso = 1 + .5 * min(1, b.massa)
    # corpo: baixo no duplo apoio andando (pêndulo), baixo no meio do apoio correndo (mola)
    if gal: alto = np.array([bob * L * np.sin(tau * (t - .62)) for t in T]); pit = np.array([(5.5 if tp != 'travesso' else 7) * np.sin(tau * (t - .10)) for t in T])
    elif quad and not corre or n6: alto = np.array([bob * L * np.cos(2 * tau * (t - .37)) for t in T]); pit = np.array([1.1 * np.sin(2 * tau * (t - .1)) for t in T])
    elif corre: alto = np.array([bob * L * -np.cos(2 * tau * (t - d / 2)) for t in T]); pit = np.array([1.6 * np.sin(2 * tau * (t - d / 2)) for t in T])
    else: alto = np.array([bob * L * .6 * np.cos(2 * tau * (t - d / 2)) for t in T]); pit = np.array([1.2 * np.sin(2 * tau * (t - .02)) for t in T])
    if corre: alto = alto - .05 * L
    pit = pit * curta(b)
    if voa: alto = np.array([(.035 if corre else .03) * H * np.sin(tau * t) for t in T]); pit = np.array([2.5 * np.cos(tau * t) for t in T])
    if cobra: alto *= 0; pit *= 0
    if desliza: alto = np.array([.012 * H * (1 + np.sin(tau * t)) for t in T]); pit = np.array([(7 if corre else 3) + 1.6 * np.sin(tau * (t - .2)) for t in T]) * (.4 if b.nome in CARACOL else 1)      # manto e casco: escorrega, inclina e ondula
    if pula:
        ch, h = (.34, .30) if corre else (.46, .13); alto = np.array([0 if t < ch else 4 * h * H * ((t - ch) / (1 - ch)) * (1 - (t - ch) / (1 - ch)) for t in T]) * float(np.clip(1.15 - .5 * b.massa, .6, 1))
        pit = np.array([(9 if corre else 5) * np.sin(np.pi * t / ch) if t < ch else -(11 if corre else 6) * np.cos(np.pi * (t - ch) / (1 - ch)) for t in T]); pit = suaviza(pit, 2)
    passes = 5 if tem else 1; desce = np.zeros(NC); falha = 0
    for passada in range(passes):
        Q, Pz, teto, falha = [], [], np.zeros(NC), 0
        for f, t in enumerate(T):
            c1_ = cosn(t - d / 2)                             # +1 quando o apoio é do lado esquerdo do corpo (x > 0)
            lado = 0 if gal else c1_; Rb = ry(yaw * sen(t + .25) * (.4 if quad or n6 else 1) if not voa else 3 * sen(t)) @ rx((inc if not quad else inc * .4) + pit[f] + (10 if corre else 4) * voa) @ rz(rol * (.7 if quad else 1) * -lado * (0 if voa or cobra else .5 if desliza else 1))
            dx = (.020 if quad or n6 else .045) * L * (rol / 3) ** .5 * lado * (.5 if corre else 1) if tem else (.03 * H * sen(t) if cobra or voa else 0); dv = V(dx, alto[f] - desce[f], 0); LL = b.B.copy()
            if tr >= 0 and tr != b.raiz:
                if gal: LL[tr] = rx(-9 * np.sin(tau * (t - .02))) @ LL[tr]                       # a coluna abre no salto e recolhe no ar
                elif quad or n6: LL[tr] = ry(-yaw * .5 * sen(t + .25)) @ rz(rol * .5 * lado) @ LL[tr]
                else: LL[tr] = ry(-1.7 * yaw * sen(t + .25)) @ rx(.35 * inc - .6 * pit[f]) @ rz(rol * 1.2 * lado) @ LL[tr]   # ombro contra a bacia
            for k in corpos:
                if cobra or voa: LL[k] = ry((17 if corre else 21) * (1 if cobra else .5) * sen(t - .17 * (pc[k] + 1)) / max(1, len(corpos) / 5) ** .5) @ LL[k]
                elif quad: LL[k] = rx((-4 if gal else 2.5) * np.sin((1 if gal else 2) * tau * (t - .2))) @ LL[k]
            for k in caudas:
                p = prof[k]; g = (13 if tem else 20) / max(1, len(caudas) / 4) ** .5; at_ = t - .11 * (p + 1)
                LL[k] = (rx(-6 * (p == 0) * corre + (7 if gal else 0) * sen(at_)) @ ry(g * (.45 if gal else 1) * sen(at_ + .25))) @ LL[k]
            for k in b.bracos:                               # braço contra a perna do mesmo lado; armado, balança menos
                e = 1 if b.off[k][0] > 0 else -1; g = bra * (.38 if b.arma else 1); s_ = sen(t + (.25 if e > 0 else -.25) + .02)
                if tem and not quad: LL[k] = rx(g * s_ - (6 if corre else 0)) @ rz(e * (5 if corre else 0)) @ LL[k]
                elif voa: LL[k] = rx((16 if corre else 9) + 9 * sen(t - .12)) @ LL[k]
                elif pula: LL[k] = rz(e * (26 * float(alto[f] > .02 * H))) @ LL[k] if False else rz(e * 20 * min(1, alto[f] / (.12 * H))) @ LL[k]
            for k in ante:
                e = 1 if b.X0[k][0] > 0 else -1; s_ = sen(t + (.25 if e > 0 else -.25) - .05)
                if tem and not quad: LL[k] = rx(-(24 if corre else 6) * (.4 if b.arma else 1) + g_ante(bra) * min(0, s_) * (.4 if b.arma else 1)) @ LL[k]
            for k in b.asas:
                e = 1 if b.off[k][0] > 0 else -1
                if voa or not tem: LL[k] = ry(e * 10 * cosn(t)) @ rz(e * (34 if corre else 26) * sen(t + .5 - .02)) @ LL[k]       # a batida para baixo é que levanta o corpo
                elif corre: LL[k] = rz(e * (12 + 9 * sen((1 if gal else 2) * t))) @ LL[k]
                else: LL[k] = rz(e * 2.5 * sen(2 * t)) @ LL[k]
            for k in np.nonzero(b.solto)[0]:
                if k in caudas: continue
                w = b.solto[k]; q = t - .09 * max(0, b.prof[k] - 1); LL[k] = rx(w * ((13 if corre else 4) * (1 if b.dir[k][1] < 0 else -.5) + (7 if corre else 5) * sen((1 if gal or voa or cobra or pula else 2) * q))) @ rz(w * 5 * sen(q + .1) * (0 if gal else 1)) @ LL[k]
            W0 = Rb @ LL[b.raiz]; pivo = b.meio; X0 = pivo + dv + Rb @ (b.Bp[b.raiz] - pivo); W, X = b.fk(np.array([W0 if k == b.raiz else LL[k] for k in range(b.n)]), X0)
            if cb >= 0 and cb != b.raiz and not cobra:         # olhar firme: a cabeça desfaz a maior parte do balanço
                alvo = rx((2.5 if quad else 1) * np.sin(2 * tau * (t - .28)) * (0 if gal else 1)) @ b.W0[cb]; LL[cb] = W[b.pai[cb]].T @ meio(W[cb], alvo, .72); W, X = b.fk(np.array([W0 if k == b.raiz else LL[k] for k in range(b.n)]), X0)
            solta = {}
            for P, fi in zip(b.pes, F):
                o = P['o']; u = (t - fi) % 1; tras = quad and P['tras']; Al = P['L'] / max(b.L, 1e-6); z, h, g = pe_em(u, d, A); g *= (1. if not quad else .8) * (.35 if n6 else 1) * (1.1 if corre else 1); h *= alt * min(P['L'], 1.3 * L) * (1 if not (quad and corre) or tras else 1.1); bola = P['bola'] + V(-P['x'] * (.22 if not quad and not n6 else .05) * (1.2 if corre else 1), h, zc[o] + z + (0 if not gal else (.04 if not tras else .10) * L))
                O = rx(g) @ b.W0[o]; alvo = bola - O @ P['loc']; fundo = float((alvo + O @ P['loc'])[1]); alvo = alvo + V(0, max(0, .0 - fundo), 0)
                if P['cad']:
                    c1, c2 = P['cad']; pa = W[b.pai[c1]]; l1, l2 = np.linalg.norm(b.off[c2]), np.linalg.norm(b.off[o]); hor = np.hypot(*(alvo - X[c1])[[0, 2]]); mx = .992 * (l1 + l2)
                    vao = alvo - X[c1]; perto = np.linalg.norm(vao); mn = max(.52 * (l1 + l2), 1.12 * abs(l1 - l2))
                    if u >= d and perto < mn: alvo = alvo + V(0, -(mn - perto) * 1.15, 0); alvo[1] = max(alvo[1], -(O @ P['loc'])[1])      # joelho dobra, mas não fecha
                    if u < d: teto[f] = max(teto[f], X[c1][1] - alvo[1] - np.sqrt(max(1e-9, mx * mx - hor * hor)))      # quanto o corpo tem de baixar para a perna alcançar
                    reta = un(b.X0[o] - b.X0[c1]); dob = b.X0[c2] - b.X0[c1]; dob = dob - reta * (reta @ dob); gg = un(dob) if np.linalg.norm(dob) > .07 * P['L'] else V(0, 0, (np.sign(dob[2]) if abs(dob[2]) > .02 * P['L'] else -1 if quad else 1) or 1)
                    r1, r2, falta = dois_ossos(X[c1], alvo, b.off[c2], b.off[o], pa @ b.W0[b.pai[c1]].T @ gg, gg); W[c1], W[c2], W[o] = r1, r2, O; X[c2] = X[c1] + r1 @ b.off[c2]; X[o] = X[c2] + r2 @ b.off[o]; LL[c1], LL[c2], LL[o] = pa.T @ r1, r1.T @ r2, r2.T @ O
                    if u < d: falha = max(falha, falta / P['L'] * 100)
                else: dd = alvo - X[o]; m_ = .75 * max(P['L'], .1 * H); dd *= min(1, m_ / max(1e-9, np.linalg.norm(dd))); X[o] = X[o] + dd; W[o] = O; LL[o] = W[b.pai[o]].T @ O; solta[o] = 1
            LL[b.raiz] = W[b.raiz]; Q.append(LL.copy()); Pz.append((X[b.raiz].copy(), {o: W[b.pai[o]].T @ (X[o] - X[b.pai[o]]) for o in solta}))
        if teto.max() < .004 * L: break
        g = np.maximum(np.maximum(teto, np.roll(teto, 1)), np.roll(teto, -1)); desce = np.minimum(desce + suaviza(np.minimum(g, .2 * L), 2), .2 * L)
    q = np.array([[quat(m) for m in X_] for X_ in Q]); q = np.concatenate([q, q[:1]]); Pz.append(Pz[0])
    for k in range(b.n):
        for i in range(1, NC + 1): q[i, k] = -q[i, k] if q[i, k] @ q[i - 1, k] < 0 else q[i, k]
        for _ in range(30):                                   # laço sem tranco: espalha giro rápido pelos vizinhos, dando a volta
            g = np.degrees(2 * np.arccos(np.clip(np.abs((q[1:, k] * q[:-1, k]).sum(1)), 0, 1))); i = np.nonzero(g > 44)[0]
            if not len(i): break
            y = q[:-1, k].copy(); y0, y1 = np.roll(y, 1, 0), np.roll(y, -1, 0); y0 = np.where((y0 * y).sum(1, keepdims=True) < 0, -y0, y0); y1 = np.where((y1 * y).sum(1, keepdims=True) < 0, -y1, y1); w = np.zeros(NC); w[np.concatenate([(i + z) % NC for z in (-1, 0, 1, 2)])] = 1; z = .25 * y0 + .5 * y + .25 * y1; y = y * (1 - w[:, None]) + z * w[:, None]; y /= np.linalg.norm(y, axis=1, keepdims=True); q[:-1, k] = y; q[-1, k] = y[0]
            for i in range(1, NC + 1): q[i, k] = -q[i, k] if q[i, k] @ q[i - 1, k] < 0 else q[i, k]
    g = np.degrees(2 * np.arccos(np.clip(np.abs((q[1:] * q[:-1]).sum(2)), 0, 1))); return q, Pz, dict(tranco=float(g.max()), pe=falha, baixa=float(desce.max() / H * 100)), anda, float(L)
def curta(b):
    """Perna curta para o corpo: inclinar menos, senão o pé solta do chão."""
    return 1. if not b.pes else float(np.clip(b.L / (.34 * b.comp if b.quad or len(b.pes) >= 5 else .24 * b.H), .3, 1))
g_ante = lambda bra: .55 * bra

# ------------------------------------------------------------------ esperas e encontros
def gesto(b, tp, q):
    s = 1 if zlib.crc32((b.nome + q).encode()) % 2 else -1; quad = b.quad; arm = bool(b.bracos); pe = len(b.pes); solto = not pe; le, la = ('E', 'D') if s > 0 else ('D', 'E'); P, Bl, Bo = 'pe' + le, 'b' + le, 'b' + la; asa = bool(b.asas); f = .75 if tp in ('pesado', 'bruto', 'inseto') else 1.
    pode = pe >= 3 and quad; brs = arm and not quad
    if q == 'olha':                                          # olha para um lado, espera, olha para o outro: o corpo vai um pouco depois da cabeça
        return [(-.72, {'cy': 24*s, 'cp': -4, 'yaw': 2*s}), (-.35, {'cy': 27*s, 'cp': -6, 'yaw': 4*s, 'ty': 5*s, 'cauda': .3*s, 'corpo': .2*s}), (.05, {'cy': -20*s, 'cp': 2, 'yaw': -1*s, 'ty': -3*s, 'cauda': -.2*s}), (.42, {'cy': -25*s, 'cp': -3, 'yaw': -4*s, 'ty': -5*s, 'cauda': -.35*s, 'corpo': -.2*s}), (.8, {'cy': -5*s, 'yaw': -1*s})], s
    if q == 'estica':
        if quad and pe < 5: return [(-.55, {'z': -.05, 'alto': -.12, 'pitch': 7*f, 'cp': -8, 'cauda': .3*s}), (0, {'z': -.10, 'alto': -.24, 'pitch': 13*f, 'cp': -17, 'boca': .8, 'cauda': .7*s}), (.25, {'z': -.10, 'alto': -.23, 'pitch': 12*f, 'cp': -19, 'boca': .9, 'cauda': .6*s}), (.62, {'z': .03, 'alto': -.02, 'pitch': -2, 'cp': 3, 'boca': 0})], s   # espreguiça para trás, como gato
        if tp == 'rapina' or asa: return [(-.5, {'alto': -.10, 'pitch': 5, 'asa': -.3, 'cp': 5}), (-.05, {'alto': -.01, 'pitch': -8, 'asa': 1.1, 'cp': -7, 'cauda': .3}), (.2, {'pitch': -7, 'asa': .9, 'cp': -8, 'boca': .5}), (.38, {'asa': 1.15, 'pitch': -6}), (.72, {'asa': -.12, 'alto': -.03})], s
        if brs: return [(-.5, {'alto': -.08, 'tp': 5, 'cp': 6, Bl: 1, Bo: 1}), (0, {'tp': -9, 'pitch': -2, 'cp': -11, 'boca': .8, 'ty': 5*s, Bl: 8, Bo: 8}), (.24, {'tp': -10, 'pitch': -3, 'cp': -12, 'boca': .8, 'ty': 7*s, Bl: 8, Bo: 8}), (.62, {'alto': -.06, 'tp': 4, Bl: 1, Bo: 1}), (.9, {Bl: 0, Bo: 0})], s
        return [(-.5, {'alto': -.05, 'pitch': 7, 'cp': 5, 'corpo': .5*s}), (0, {'pitch': -11*f, 'cp': -9, 'boca': .8, 'cauda': .7*s, 'corpo': -.3*s}), (.25, {'pitch': -10*f, 'cp': -10, 'boca': .7, 'cauda': .5*s}), (.65, {'pitch': 3, 'cauda': -.2*s})], s
    if q == 'coca':
        if quad and pe < 5 and tp in ('coice', 'pesado'): return [(-.6, {'cp': 9, 'yaw': 3*s}), (-.35, {'cp': 12, P: 1, 'alto': -.03}), (-.15, {'cp': 13, P: 3}), (.05, {'cp': 12, P: 1}), (.25, {'cp': 13, P: 3, 'cauda': .4*s}), (.5, {'cp': 5, P: 0}), (.75, {'cp': -3})], s         # raspa o chão
        if quad and pe < 5: return [(-.62, {'cy': 10*s, 'cp': 10, 'roll': -3*s}), (-.36, {'cy': 12*s, 'cp': 15, 'roll': -5*s, P: 14, 'alto': -.05}), (-.16, {'cy': 9*s, 'cp': 20, 'roll': -5*s, P: 15}), (.04, {'cy': 13*s, 'cp': 15, 'roll': -5*s, P: 14}), (.24, {'cy': 9*s, 'cp': 20, 'roll': -5*s, P: 15}), (.5, {'cp': 5, P: 0}), (.75, {'cp': -2})], s      # lambe a pata
        if tp == 'guerreiro' and b.arma: return [(-.55, {'alto': -.08, 'ty': 12*s, 'cy': -8*s, 'golpe': .3}), (-.1, {'alto': -.10, 'ty': 15*s, 'tp': 5, 'cy': 4*s, 'cp': 8, 'golpe': .45}), (.25, {'alto': -.05, 'ty': 6*s, 'cp': 5, 'golpe': .3}), (.65, {'ty': -3*s, 'cp': -4, 'golpe': .05})], s     # confere a arma
        if brs: return [(-.6, {'cy': 8*s, 'cp': 8, Bl: 1}), (-.32, {'cy': 10*s, 'cp': 11, 'ty': -4*s, Bl: 10}), (-.18, {'cy': 7*s, 'cp': 13, 'ty': -5*s, Bl: 11}), (-.04, {'cy': 11*s, 'cp': 10, 'ty': -4*s, Bl: 10}), (.1, {'cy': 7*s, 'cp': 13, 'ty': -5*s, Bl: 11}), (.24, {'cy': 10*s, 'cp': 10, Bl: 10}), (.55, {'cp': 2, Bl: 0})], s                     # coça a cabeça
        if asa: return [(-.6, {'cy': 24*s, 'cp': 10, 'asa': .15}), (-.35, {'cy': 34*s, 'cp': 18, 'asa': .3}), (-.18, {'cy': 32*s, 'cp': 11, 'asa': .3}), (0, {'cy': 35*s, 'cp': 18, 'asa': .3}), (.18, {'cy': 32*s, 'cp': 11, 'asa': .25}), (.5, {'cy': 6*s, 'cp': 0, 'asa': .5}), (.62, {'asa': -.1}), (.74, {'asa': .3})], s                                   # arruma as penas
        return [(-.6, {'roll': 4*s, 'pitch': 3}), (-.36, {'yaw': 9*s, 'roll': -5*s, 'cauda': .7*s, 'corpo': .4*s}), (-.2, {'yaw': -10*s, 'roll': 6*s, 'cauda': -.8*s, 'corpo': -.4*s}), (-.04, {'yaw': 10*s, 'roll': -6*s, 'cauda': .8*s, 'corpo': .4*s}), (.12, {'yaw': -8*s, 'roll': 4*s, 'cauda': -.6*s, 'corpo': -.3*s}), (.3, {'yaw': 4*s, 'cauda': .3*s}), (.7, {'pitch': -2})], s                                              # sacode o corpo
    if q == 'ola':
        if brs: return [(-.6, {'alto': -.05, 'tp': 4, 'cp': 5, Bl: 1}), (-.32, {'tp': -3, 'cp': -5, 'cy': 5*s, 'ty': -4*s, Bl: 12}), (-.12, {'cy': -4*s, Bl: 13, 'boca': .5, 'roll': 1.5*s}), (.08, {'cy': 5*s, Bl: 12, 'boca': .5}), (.28, {'cy': -3*s, Bl: 13, 'cp': 3}), (.62, {'alto': -.05, 'tp': 8, 'cp': 7, Bl: 0})], s                                       # acena e curva a cabeça
        if tp in ('serpente', 'nadador') and solto: return [(-.6, {'pitch': 6, 'corpo': -.5*s}), (-.25, {'pitch': -9, 'cy': 10*s, 'corpo': .7*s, 'cauda': .8*s, 'boca': .4}), (.05, {'pitch': -8, 'cy': -10*s, 'corpo': -.7*s, 'cauda': -.8*s, 'boca': .4}), (.35, {'pitch': 5, 'cp': 7, 'corpo': .4*s, 'cauda': .5*s}), (.7, {'cauda': -.2*s})], s
        if asa and not quad: return [(-.6, {'alto': -.08, 'pitch': 7, 'cp': 8}), (-.3, {'pitch': -5, 'asa': .8, 'cp': -8, 'boca': .6}), (-.1, {'asa': .3, 'cp': 2}), (.1, {'pitch': -5, 'asa': .8, 'cp': -7, 'boca': .6}), (.4, {'pitch': 9, 'cp': 9, 'asa': -.1}), (.75, {'pitch': -1})], s
        return [(-.62, {'alto': -.05, 'cp': -7, 'cauda': .7*s}), (-.4, {'cp': 10, 'cauda': -.8*s, 'boca': .3}), (-.18, {'cp': -7, 'roll': 3*s, 'cauda': .9*s, 'boca': .5, P: 2 if pode else 0}), (.04, {'cp': 9, 'cauda': -.9*s, 'roll': 3*s, P: 1 if pode else 0}), (.26, {'cp': -5, 'cauda': .8*s, P: 0}), (.5, {'cp': 5, 'cauda': -.6*s}), (.75, {'cauda': .3*s})], s                            # acena com a cabeça, abana e estende a pata
    if q == 'cheira':                                        # estica o pescoço, fareja em curtos e recolhe
        c = 13 if quad or solto else 9; return [(-.6, {'z': .04, 'pitch': 3*f, 'cp': c*.6, 'cauda': .2*s}), (-.3, {'z': .09, 'alto': -.06, 'pitch': 6*f, 'tp': 4, 'cp': c, 'cy': 5*s, 'cauda': -.2*s}), (-.17, {'z': .09, 'alto': -.06, 'pitch': 6*f, 'tp': 4, 'cp': c - 6, 'cy': 3*s}), (-.04, {'z': .10, 'alto': -.06, 'pitch': 6*f, 'tp': 4, 'cp': c, 'cy': -3*s}), (.09, {'z': .10, 'alto': -.06, 'pitch': 6*f, 'tp': 4, 'cp': c - 6, 'cy': -5*s}), (.22, {'z': .09, 'alto': -.06, 'pitch': 5*f, 'tp': 3, 'cp': c, 'cauda': .5*s}), (.55, {'z': -.03, 'pitch': -4, 'cp': -7, 'cy': 9*s, 'cauda': -.5*s}), (.8, {'cy': 2*s, 'cauda': .3*s})], s
    if q == 'brinca':
        if quad and pe < 5: return [(-.6, {'z': -.05, 'alto': -.24, 'pitch': 13*f, 'cp': -12, 'cauda': 1*s}), (-.35, {'z': -.05, 'alto': -.24, 'pitch': 14*f, 'cp': -13, 'cy': 9*s, 'cauda': -1*s, 'boca': .6}), (-.12, {'z': -.05, 'alto': -.23, 'pitch': 13*f, 'cp': -13, 'cy': -9*s, 'cauda': 1*s, 'boca': .6}), (.12, {'alto': .15*f, 'ar': 1, 'pitch': -6, 'yaw': 8*s, 'cauda': -.6*s, 'boca': .5}), (.32, {'alto': -.12, 'yaw': 6*s, 'pitch': 3, 'cauda': .8*s}), (.52, {'alto': .09*f, 'ar': 1, 'yaw': -6*s, 'pitch': -4, 'cauda': -.6*s}), (.72, {'alto': -.08, 'pitch': 2, 'cauda': .4*s})], s   # reverência de convite e dois pulinhos
        return [(-.7, {'alto': -.14, 'pitch': 5, Bl: 1, Bo: 1}), (-.45, {'alto': .13*f, 'ar': 1, 'pitch': -4, 'roll': 6*s, 'yaw': 8*s, Bl: 8, Bo: 8, 'asa': .8, 'boca': .6, 'cauda': .7*s}), (-.2, {'alto': -.14, 'pitch': 4, 'roll': -2*s, Bl: 4, Bo: 4, 'asa': -.2}), (.05, {'alto': .15*f, 'ar': 1, 'pitch': -4, 'roll': -6*s, 'yaw': -8*s, Bl: 8, Bo: 8, 'asa': .8, 'boca': .7, 'cauda': -.7*s}), (.3, {'alto': -.13, 'pitch': 4, Bl: 4, Bo: 4, 'asa': -.2}), (.52, {'alto': .07*f, 'ar': 1, 'pitch': -2, Bl: 1, Bo: 1, 'asa': .4, 'boca': .4}), (.75, {'alto': -.06, Bl: 0, Bo: 0})], s
    if q == 'impoe':                                         # cresce, avança e pisa: ameaça sem encostar
        if quad or pe >= 5: return [(-.55, {'z': -.04, 'alto': -.08, 'pitch': 3, 'cp': 9, 'cauda': .4*s}), (-.2, {'z': -.02, 'pitch': -8*f, 'cp': -4, 'boca': .5, P: 1 if pode else 0, 'asa': .9, 'cauda': .7*s}), (0, {'z': .07, 'alto': -.10, 'pitch': 5*f, 'cp': 6, 'boca': 1, P: 0, 'asa': 1, 'cauda': .7*s}), (.25, {'z': .06, 'alto': -.09, 'pitch': 5*f, 'cp': 4, 'cy': 5*s, 'boca': 1, 'asa': .9, 'cauda': -.4*s}), (.65, {'pitch': -1, 'asa': .3, 'cp': 2})], s
        return [(-.5, {'alto': -.10, 'pitch': 5, 'tp': 5, Bl: 1, Bo: 1, 'corpo': -.4*s}), (-.1, {'z': .03, 'pitch': -8*f, 'tp': -6, 'cp': 7, 'boca': .8, Bl: 4, Bo: 4, 'asa': 1.1, 'corpo': .4*s, 'cauda': .6*s}), (.05, {'z': .06, 'alto': -.10, 'pitch': 3, 'tp': 5, 'cp': 3, 'boca': 1, Bl: 4, Bo: 4, 'asa': 1.1, 'cauda': .4*s}), (.35, {'z': .05, 'alto': -.07, 'pitch': 2, 'tp': 4, 'cy': 5*s, 'boca': .8, Bl: 4, Bo: 4, 'asa': .9}), (.72, {'alto': -.02, Bl: 0, Bo: 0, 'asa': .2})], s
    if q == 'recua':                                         # baixa, desvia o olhar e encolhe
        return [(-.55, {'z': -.04, 'pitch': -5, 'cp': -5, 'boca': .2}), (0, {'z': -.09, 'alto': -.22, 'pitch': 6, 'tp': 8, 'cp': 9, 'cy': 13*s, 'asa': -.4, Bl: 3 if brs else 0, Bo: 3 if brs else 0, 'cauda': .5*s, 'corpo': .3*s}), (.35, {'z': -.09, 'alto': -.22, 'pitch': 6, 'tp': 8, 'cp': 10, 'cy': 9*s, 'asa': -.4, Bl: 3 if brs else 0, Bo: 3 if brs else 0, 'cauda': .3*s}), (.7, {'z': -.03, 'alto': -.06, 'cp': 3, 'cy': -4*s, Bl: 0, Bo: 0})], s
    # aninha: encosta de lado, esfrega a cabeça duas vezes e fica um instante
    return [(-.62, {'z': .06, 'yaw': 5*s, 'pitch': 2, 'cp': 4}), (-.32, {'z': .10, 'yaw': 8*s, 'roll': -5*s, 'pitch': 3, 'cy': 11*s, 'cp': 7, 'tp': 3, 'cauda': .5*s, 'corpo': .3*s}), (-.08, {'z': .10, 'yaw': 7*s, 'roll': -6*s, 'pitch': 3, 'cy': 5*s, 'cp': -5, 'tp': 3, 'cauda': -.5*s}), (.16, {'z': .10, 'yaw': 8*s, 'roll': -6*s, 'pitch': 3, 'cy': 11*s, 'cp': 7, 'tp': 3, 'cauda': .5*s}), (.42, {'z': .09, 'yaw': 7*s, 'roll': -6*s, 'pitch': 2, 'cy': 7*s, 'cp': 1, 'cauda': -.3*s}), (.75, {'z': .01, 'cp': -3, 'cauda': .2*s})], s
def _gesto(b, tp, q):
    ch, s = gesto(b, tp, q); k = .5 if b.quad or len(b.pes) >= 5 else .75; u = curta(b); k *= u; return [(t, {n: v * (k if n == 'z' else u * (.7 if tp in ('pesado', 'inseto') else 1) if n in ('pitch', 'yaw', 'roll') and not c.get('ar') else .7 if n in ('pitch', 'cp', 'cy') and tp in ('pesado', 'inseto') else 1) for n, v in c.items()}) for t, c in ch], s
R.PATA.update({14: (-.30, .80, .72), 15: (-.34, .98, .58)}); R.gesto = _gesto; R.CLIPES = GESTOS; R.BRACO.update({10: (.10, .92, .42), 11: (-.08, .98, .30), 12: (.55, .85, .30), 13: (.12, .98, .30)})
def faz(a):
    modelo, arq, tp, est, saida = a
    try:
        b = Mob(modelo, arq); tp = tp or tipo(b, modelo.split('/')[-1], est); out = dict(modelo=modelo, tipo=tp, perna=0, quatro=bool(b.quad or len(b.pes) >= 5), pes=[[b.nj[k] if k is not None else None for k in ((P['cad'] or (None, None)) + (P['o'],))] for P in b.pes], clipes={}); med = {}
        def grava(q, A, Pz, fps, n, imp, tq, tp_, mais={}):
            os_ = []
            for k in range(b.n):
                i = poda(A[:, k], tq)
                if len(i) == 1 and np.abs(np.abs(A[0, k] @ quat(b.B[k])) - 1) < 1e-5 and q not in ('passo', 'corre'): pass
                os_.append([b.nj[k], 'q', b64(np.array(i, 'u1')), b64(np.round(A[i, k] * 32767).astype('<i2'))])
            for nome, y in [(b.nj[b.raiz], np.array([p[0] for p in Pz]))] + [(b.nj[o], np.array([p[1][o] for p in Pz])) for o in Pz[0][1]]: i = poda(y, tp_); os_.append([nome, 'p', b64(np.array(i, 'u1')), b64(np.round(y[i] * 4096).astype('<i2'))])
            out['clipes'][q] = dict(fps=fps, n=n, impacto=imp / fps, ossos=os_, **mais)
        for q in ('passo', 'corre'): A, Pz, m, anda, L = marcha(b, tp, q == 'corre', est); out['perna'] = round(L, 4); grava(q, A, Pz, 24., NC + 1, 0, .003, .0015, dict(anda=round(anda, 4))); med[q] = m
        for q, (imp, n) in GESTOS.items(): A, Pz, m = anima(b, tp, q); grava(q, A, Pz, FPSG, n, imp, .004, .002); med[q] = m
        json.dump(out, open(os.path.join(saida, modelo.replace('/', '_') + '.json'), 'w', encoding='utf8'), separators=(',', ':')); return modelo, tp, med
    except Exception as e:
        import traceback; return modelo, '?', repr(e)[:90] + ' | ' + traceback.format_exc().splitlines()[-3].strip()[:140]
if __name__ == '__main__':
    import multiprocessing as mp, time, collections
    jogo, saida = sys.argv[1:3]; np_ = int(sys.argv[3]) if len(sys.argv) > 3 else 3; so = sys.argv[4:]; os.makedirs(saida, exist_ok=True); L = json.load(open(os.path.join(AQUI, 'elenco_jogo.json'), encoding='utf8')); t = time.time()
    L = [(m, os.path.join(jogo, m + '.glb'), tp, est, saida) for m, tp, est in L if not so or m in so]
    with mp.Pool(np_) as p: Z = p.map(faz, L, chunksize=4)
    bons = [r for r in Z if r[1] != '?']; [print('ERRO', r[0], r[2]) for r in Z if r[1] == '?']; print(len(bons), 'de', len(Z), 'em', round(time.time() - t), 's', dict(collections.Counter(r[1] for r in bons)))
    for q in ('passo', 'corre', *GESTOS):
        for k in ('tranco', 'pe', 'baixa', 'fundo'):
            v = sorted(((r[2][q][k], r[0]) for r in bons if k in r[2][q]), key=lambda x: -abs(x[0]))
            if v: print(q, k, round(float(np.median([x[0] for x in v])), 1), [(round(x[0], 1), x[1]) for x in v[:4]])
