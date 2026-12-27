"""Pintura, olho e movimento da familia da Rolhama (989 a 992): metal carmim e dourado, mangueira roxa listrada, olho amarelo de fenda. Nenhum tem boca.
Maquina: perna de pistao. O pe fica plantado, o quadril aponta para ele e os segmentos deslizam o que faltar; por isso a perna estica e encolhe de verdade."""
import os
from novelo_vivo import *
from anima import inv, mistura, passada, roda as gira_v
VC, VCE, VCL, OR, ORE, ORL, PP, PPE, INT, PIN, PRE = map(c1, ('e8385e', '9a1c3e', 'ffd0d6', 'ffca48', 'cb862c', 'fff2b0', '74325e', '451a3c', '3a1230', '5c2650', '1c0a18'))
canto = lambda t, lado=1, k=.90: t.n[..., 0] * lado * .766 - t.n[..., 2] * .643 > k      # sombra: faixa atras, do lado +a
def pontos(A, tag, t, claro=True):
    """Rebites pintados nos lugares guardados por rebites()."""
    for a, Y, z, r in getattr(A, 'reb', {}).get(tag, []):
        c = A.p(a, Y, z); d = np.sqrt((t.x - c[0]) ** 2 + (t.y - c[1]) ** 2 + (t.z - c[2]) ** 2) / A.U; t.cor(ORE, d < r * 1.55); t.cor(ORL, d < r * .95)
def ouro_a(A, tag, lado=1, risco=()):
    """Metal dourado: sombra numa lateral e na beira de baixo; lado = -1 nas pecas em par."""
    def f(t):
        t.cor(OR); t.cor(ORE, canto(t, lado) | (t.n[..., 1] < -.5) | (t.v > .93)); t.cor(ORL, (abs(t.n[..., 0] * lado + .42) < .07) & (t.n[..., 2] > 0) & (t.v > .2) & (t.v < .7))
        for v in risco: t.cor(ORE, abs(t.v - v) < .02)
        pontos(A, tag, t); return t.img
    return f
def lata_(c, e, l, lado=1, gomos=0, tiras=0, brilho=((-.10, .30), (.17, .30), (.62, .30)), alto=.17):
    """Cupula ou tubo carmim: sombra larga num lado, brilho alongado, costuras escuras (gomos) e tiras douradas (tiras)."""
    def f(t):
        u = (t.u + .5) % 1 - .5; t.cor(c); t.cor(e, canto(t, lado) | (t.n[..., 1] < -.5))
        for b, v in brilho: d = ((t.u - b + .5) % 1 - .5) + (t.v - v) * .05; t.cor(l, (d / .026) ** 2 + ((t.v - v) / alto) ** 2 < 1)
        if gomos: t.cor(e, abs((t.u * gomos) % 1 - .5) > .5 - .007 * gomos)
        if tiras: q = abs((t.u * tiras + .5) % 1 - .5) / tiras; t.cor(PRE, q < .0135); t.cor(OR, q < .0095)
        return t.img
    return f
cano_r = lata_(VC, VCE, VCL, -1, brilho=((-.07, .5),), alto=.42)
roxo_, escuro_i, gota_, bola_v = duo(PP, PPE, -.30), duo(INT, INT), duo(PIN, PRE, -.55), lambda t: (t.cor(VC), t.cor(VCE, (t.n[..., 1] < -.42) | canto(t, 1)), t.cor(VCL, t.n @ uni(V(-.45, .62, .64)) > .955), t.img)[-1]
def listras_(n, fase=0.):
    def f(t): q = (t.v * n + fase) % 1; b = t.n[..., 1] < -.35; o = q < .5; t.cor(PP); t.cor(PPE, b); t.cor(OR, o); t.cor(ORE, o & b); return t.img
    return f
def raiado_(n, w=.42): return lambda t: (t.cor(OR), t.cor(ORE, canto(t)), t.cor(PP, abs((t.u * n) % 1 - .5) < w / 2 * (.7 + .5 * t.v)), t.cor(PPE, (abs((t.u * n) % 1 - .5) < w / 2 * (.7 + .5 * t.v)) & canto(t)), t.img)[-1]
def cone_(tira=False):
    """Bota do pistao: gomos carmim com sulco escuro e, na maior, uma tira dourada na frente."""
    def f(t):
        q = abs((t.u * 8) % 1 - .5); t.cor(VC); t.cor(VCE, (t.n[..., 0] < -.6)); t.cor(PPE, q > .43); t.cor(VCL, (abs((t.u * 8) % 1 - .30) < .05) & (t.v > .30) & (t.v < .72) & (t.n[..., 0] > -.3))
        if tira: d = abs((t.u * 4 + .5) % 1 - .5) / 4; t.cor(PRE, d < .040); t.cor(OR, d < .028)
        return t.img
    return f
def chave(t, a, Y, cx, cy, r, cor=PRE):
    """Buraco da fechadura: roda em cima e saia que abre embaixo."""
    t.cor(cor, np.hypot(a - cx, Y - cy) < r); t.cor(cor, (Y > cy) & (Y < cy + r * 2.6) & (abs(a - cx) < r * (.42 + .16 * (Y - cy) / r)))
def chapa_(A, cx, cy, r, w, h, rr):
    def f(t):
        a, Y = t.x / A.U, A.chao - t.y / A.U; t.cor(OR); t.cor(ORE, (t.v < .33) | (a > cx + w * .46)); chave(t, a, Y, cx, cy, r)
        for x in (-1, 1):
            for y in (-1, 1): d = np.hypot(a - cx - x * w * .36, Y - h[(y + 1) // 2]); t.cor(ORE, d < rr * 1.5); t.cor(ORL, d < rr * .9)
        return t.img
    return f
AMARELO = ((255, 236, 60), (255, 224, 20), (240, 190, 8))
def globo(m, A, nome, a, Y, L, H, z, iris=AMARELO, cor='ffe420', volta='c02a4e', solta=1.6, longe=5.4, fenda_=(.92, .62), pai='cabeca', NO=(0, 0, 1.), DX=-1.2):
    """Olho de uma cor so com a pupila em fenda, curvado como a pele: z(a, Y) = profundidade em cada ponto. A palpebra e do metal em volta.
    O jogo desenha o olho espelhado em |x|; para um olho so, no meio, os pontos dele ficam gravados DX metros ao lado e o osso `olho` os traz de volta (ver grava_c)."""
    K = A.U; NO = uni(V(*NO)); OC = V(*A.p(a, Y, z(a, Y))); m.osso('olho', pai, tuple(OC)); pinta, KO, md = amendoa(m, 'olho', OC, NO, L * K, H * K, 0, cor, volta, '1c0a18', (-.02, .0012, .0022, .0032, .0040), True); q = m.pecas[-1]; q.update(par=False, livre=True)
    for i, d in enumerate((-9., -1., solta, solta, solta)): q['P'][i, :, 2] = [(z(x / K, A.chao - y / K) + d) * K for x, y in q['P'][i, :, :2]]
    q['pinta0'] = pinta; q['pinta'] = lambda t: _desvia(t, pinta, OC[0]); MED = rv.medidas(nome, OC, NO, KO, iris=[list(x) for x in iris], longe=longe); MED['olho'] = md; md[2], md[3] = [round(x * fenda_[0], 5) for x in md[2]], [round(x * fenda_[1], 5) for x in md[3]]; MED['olho'][0][0] = round(-DX - (OC[0] - (md[0][0] - OC[0])), 5) if DX < 0 else round(md[0][0] + DX, 5); m.olho_dx = DX; return q['pinta'], MED
def _desvia(t, pinta, x0):
    """A pintura do olho usa |x|; aqui ele e um so, entao a folha e pintada como se estivesse no lado +a."""
    v = t.x; t.x = abs(v - x0) * 0 + (v if x0 > 0 else v + 10); r = pinta(t) if x0 > 0 else _meio(t, pinta, v); t.x = v; return r
def _meio(t, pinta, v):
    g = pinta.__closure__; n = pinta.__code__.co_freevars; OC = g[n.index('OC')].cell_contents; o = OC.copy(); OC[0] += 10; r = pinta(t); OC[:] = o; return r
def grava_c(m, arq, pinta, MED, caras, folga=2):
    """Grava e leva os pontos do olho para o lado, com a matriz do osso trazendo-os de volta: em cena nada muda, mas o desenho do olho deixa de sair espelhado."""
    import json, struct
    ok = grava(m, arq, pinta, MED, caras, folga=folga); g = os.path.splitext(os.path.abspath(arq))[0] + '.glb'; b = open(g, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; G = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); dx = m.olho_dx
    def ve(i, tipo, c): a = G['accessors'][i]; o = G['bufferViews'][a['bufferView']]['byteOffset'] + a.get('byteOffset', 0); return np.frombuffer(B, tipo, a['count'] * c, o).reshape(-1, c)
    at = G['meshes'][0]['primitives'][0]['attributes']; k = [o[0] for o in m.ossos].index('olho'); P, J, W = ve(at['POSITION'], '<f4', 3), ve(at['JOINTS_0'], 'u1', 4), ve(at['WEIGHTS_0'], '<f4', 4); e = J[np.arange(len(J)), W.argmax(1)] == k; P[e, 0] += dx; ve(G['skins'][0]['inverseBindMatrices'], '<f4', 16)[k, 12] -= dx; a = G['accessors'][at['POSITION']]; a['min'], a['max'] = P.min(0).tolist(), P.max(0).tolist()
    j = json.dumps(G, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); open(g, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B)); print('olho: pontos levados', int(e.sum())); return ok
def caras_s(brabo=.0, cabeca=1., abre=2.1, pup=.50):
    C = rv.caras(dict(abre=abre, bravo=brabo, pupila=pup, boca=0, sorriso=0), feliz=dict(abre=abre * .55, arco=0, bravo=-.1, baixo=.6), bravo=dict(bravo=.75, abre=abre * .9), assustado=dict(bravo=0, abre=2.4), triste=dict(bravo=-.6, abre=abre * .7), animado=dict(bravo=0, abre=2.4), dormindo=dict(abre=.0, arco=.42, bravo=0), piscadinha=dict(pisca=-1, arco=.5), desconfiado=dict(abre=1.15, bravo=.3, baixo=.2, olharX=.12))
    for n, c in C.items(): c.update(boca=0, inclina=c.get('inclina', 0) * cabeca, tomba=c.get('tomba', 0) * cabeca, pupila=pup * {'assustado': .55, 'animado': 1.35, 'feliz': 1.2, 'bravo': .8}.get(n, 1))
    return C
class Maquina:
    """Seis clipes, gestos e pernas de pistao. pernas = {chave: (quadril, [segmentos], pe, [quanto cada um desliza, 0..1])}. Numa pose: '@chave' = (lado, alto, frente, ponta, peso) do pe, em metros; '@~osso' = (x, y, z, 0, 1) desliza o osso; 'pos' = desloca o corpo (y = sobe ou desce, com os pes no lugar); 'salto' tira tudo do chao."""
    def __init__(s, m, pernas={}): s.m, s.pn, s.p, s.pai, s.nomes = m, pernas, {o[0]: o[2] for o in m.ossos}, {o[0]: o[1] for o in m.ossos}, [o[0] for o in m.ossos]; s.no = {'@' + k: (0, 0, 0, 0, 1) for k in pernas}; s.L = min([s.p[v[0]][1] - s.p[v[2]][1] for v in pernas.values()] or [1])
    def resolve(s, ps):
        ps = dict(ps); r = s.nomes[0]; R = {o: quat(v) for o, v in ps.items() if o in s.nomes}; D = {o[2:]: V(*v[:3]) * v[4] for o, v in ps.items() if o[:2] == '@~'}; G, T = {r: R.get(r, quat((0, 0, 0)))}, {r: s.p[r] + V(*ps.get('pos', (0, 0, 0)))}
        def mundo(o):
            if o not in G: a = s.pai[o]; mundo(a); T[o] = gira_v(G[a], s.p[o] - s.p[a] + D.get(o, 0)) + T[a]; G[o] = qmul(G[a], R.get(o, quat((0, 0, 0))))
            return G[o], T[o]
        for k, (h, seg, pe, fr) in s.pn.items():
            x, y, z, ponta, peso = ps.get('@' + k, (0, 0, 0, 0, 1)); gp, _ = mundo(s.pai[h]); G.pop(h, None); _, q = mundo(h); d0 = s.p[pe] - s.p[h]; L0 = np.linalg.norm(d0); d0 = d0 / L0; v = s.p[pe] + V(x, y, z) - q; e = (np.linalg.norm(v) - L0) * peso; g = vira(d0, gira_v(inv(gp), v / np.linalg.norm(v))); ch = [h, *seg, pe]; R[h] = mistura(R.get(h, (0, 0, 0)), g, peso); ant = 0
            for o, f in zip(ch[1:], [*fr, 1.]): D[o] = D.get(o, 0) + d0 * e * (f - ant); ant = f
            w = qmul(gp, R[h]); R[pe] = mistura(R.get(pe, (0, 0, 0)), qmul(inv(w), quat((ponta, 0, 0))), peso)
        S_ = {**R, 'pos': tuple(V(*ps.get('pos', (0, 0, 0)))), 'salto': float(ps.get('salto', 0))}; S_.update({'~' + o: tuple(float(x) for x in v) for o, v in D.items()}); return S_
    def soma(s, a, b):
        R = dict(a)
        for o, v in b.items():
            if o == 'salto': R[o] = R.get(o, 0) + v
            elif o == 'pos': R[o] = tuple(V(*R.get(o, (0, 0, 0))) + V(*v))
            elif o[0] == '@': w = R.get(o, (0, 0, 0, 0, 1)); R[o] = (*[p * w[4] + q * v[4] for p, q in zip(w[:4], v[:4])], w[4] if o[1] != '~' else 1)
            else: R[o] = qmul(quat(R.get(o, (0, 0, 0))), quat(v))
        return R
    def faz(s, dur, **c):
        for n in ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda'): s.m.anim(n, dur[n], lambda t, f=c[n]: s.resolve(f(t)))
        s.esp, s.d = c['espera'], dur['espera']; s.m.molas = None; s.tudo()
    def tudo(s):
        """Todo clipe diz onde esta cada osso que desliza."""
        K = {o for _, _, P in s.m.anims for p in P for o in p if o[0] == '~'}
        for _, _, P in s.m.anims:
            for p in P: [p.setdefault(o, (0, 0, 0)) for o in K]
    def gesto(s, nome, quadros, *cenas):
        k = max(1, round(quadros / 24 / s.d)); f = cena((0, s.no), *[(q[0] / quadros, {**s.no, **q[1]}, *q[2:]) for q in cenas], (1, s.no)); s.m.anim(nome, quadros / 24, lambda t: s.resolve(s.soma(s.esp((t * k) % 1), f(t)))); s.m.gestos = {**getattr(s.m, 'gestos', {}), nome: k}; s.tudo()
def anda(L, f, comp, alto, apoio=.6, ponta=0): x, y, z, p = passada(f, comp, alto, apoio, ponta or 1e-6); return (0, float(y) * L, float(z) * L, float(p) if ponta else 0, 1)
desliza = lambda *v: (*v, 0, 1)
