"""1056 Aurivento, versao montaria: leva o tamer na base do pescoco e voa por Kronasta. Mesma malha e pintura de 1056_aurivento_vivo.py, com os clipes de montar e voar.
Mesmo contrato de 1028_canhastro_viagem.py: o tamer e filho do osso 'assento' com escala 1/escala; extras de cada clipe: escala, assento, pivo, tamer, repete, vira, chao e raiz = [[t, lado, alto, frente]] em metros do jogo.
Os seis clipes de voo e o voo_parado tem a mesma duracao e a mesma fase de batida: misture os pesos conforme o comando."""
import importlib, json, os, struct, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from lowpoly import V, qmul, quat, uni, vira
from anima import cena, pes, mistura, inv
b = importlib.import_module('1056_aurivento_vivo'); m, A, W, T = b.m, b.A, b.W, b.T
ESCALA, T_VOO = 2.4, 2.6
m.nome = 'Aurivento_voo'; m.anims = [a for a in m.anims if a[0] in ('espera', 'andar')]; m.gestos = {}; m.depois = []; pn = b.PernasAsa(m)
m.osso('assento', 'tronco', V(*A.p(0, 194, -2))); GIRO = {'assento': (0., 1., 0., 0.)}; m.encaixes = tuple(GIRO)
ar, HA, ATRAS, rumo = (lambda c, f: T.r((c, f), (c, f))), b.HA, b.ATRAS, b.rumo_c; sv = lambda t, a=0, b=1: (lambda x: x * x * (3 - 2 * x))(float(np.clip((t - a) / (b - a), 0, 1)))
gira = lambda ps, x=0, y=0, z=0: {**ps, 'quadril': qmul(quat((x, y, z)), quat(ps.get('quadril', (0, 0, 0))))}
Z = {k: v for k, v in next(a for a in m.anims if a[0] == 'espera')[2][0].items() if k not in ('pos', 'salto')}
par = lambda o, x=0, y=0, z=0: lados(o, (x, y, z)); ALTO, RAIZ, INFO, BOIA = {}, {}, {}, {}
PALMA = V(*A.p(*(b.mc.PC + b.mc.PD * 21))); O3 = {n: V(*c) for n, _, c in m.ossos}; PAI = {n: q for n, q, _ in m.ossos}
def oferece(ps, alvo, w, l='E', dedos=(.86, 0, .50), cima=1):
    """Leva a palma ate o alvo (metros do jogo), virada para cima (cima = 1) ou para o chao (-1). w = quanto vale."""
    if w <= 0: return ps
    from anima import roda
    G, T_ = {}, {}
    for n, q, _ in m.ossos:
        G[n] = qmul(G[q], quat(ps.get(n, (0, 0, 0)))) if q else quat(ps.get(n, (0, 0, 0))); T_[n] = roda(G[q], O3[n] - O3[q]) + T_[q] if q else O3[n] + V(*ps.get('pos', (0, 0, 0)))
    e = V(1 if l == 'E' else -1, 1, 1); d = uni(V(*dedos)) * e; gm = b.vv.giro_q((0, -1, 0), (0, 0, -1), d, (0, cima, 0)); o1, o2, o3 = f'braco_{l}', f'antebraco_{l}', f'mao_{l}'; J = V(*alvo) * e / ESCALA - roda(gm, PALMA * e - O3[o3]) + V(0, min(T_[f'pe_{x}'][1] - O3[f'pe_{x}'][1] for x in 'ED'), 0); h = T_[o1]; t = J - h; a0, b0 = O3[o2] - O3[o1], O3[o3] - O3[o2]; la, lb = np.linalg.norm(a0), np.linalg.norm(b0); D = min(np.linalg.norm(t), (la + lb) * .995); u = uni(t); c = (la * la + D * D - lb * lb) / (2 * D); y = np.sqrt(max(0, la * la - c * c)); pl = V(.75, .35, -.55) * e; pl = uni(pl - u * (pl @ u)); j = u * c + pl * y
    g1 = vira(a0, j); g2 = qmul(vira(roda(g1, b0), u * D - j), g1)
    for o, q in ((o1, qmul(inv(G[PAI[o1]]), g1)), (o2, qmul(inv(g1), g2)), (o3, qmul(inv(g2), gm))): ps[o] = mistura(ps.get(o, (0, 0, 0)), q, w)
    return ps
def clipe(nome, dur, f, repete=False, alto=None, raiz=None, boia=None, mao=None, **info):
    """alto(t) = 0 pes no chao, 1 quadril preso no pivo. raiz(t) = (lado, alto, frente) em metros do jogo. boia(t) = quanto o corpo sobe com a batida, em metros do modelo."""
    m.anim(nome, dur, lambda t: (lambda p: oferece(oferece(p, *mao(t)), APOIO, mao(t)[1], 'D', (.62, -.22, .75), -1) if mao else p)(pn.resolve(dict(f(t))))); n = len(m.anims[-1][1]); ts = np.linspace(0, 1, n); INFO[nome] = dict(repete=repete, chao=alto is None, **info)
    if alto: ALTO[nome] = [alto(t) for t in ts]
    if raiz: RAIZ[nome] = [[float(t * dur), *map(float, raiz(t))] for t in ts]
    if boia: BOIA[nome] = [boia(t) for t in ts]
def fixa(s):
    for nome, _, ps in s.anims:
        for i, p in enumerate(ps):
            p.update(GIRO)
            if nome in RAIZ:                                                  # perto do chao: nada atravessa o piso, e o corpo so sobe o que falta
                w = ALTO[nome][i]; h = RAIZ[nome][i][2] / ESCALA; x, _, z = p['pos']; p['pos'] = (x * (1 - w), 0, z * (1 - w)); pr = -float(s.pose_pontos(p)[:, 1].min()) - h; g = -pr * w; e = .16 * np.exp(-(g / .6) ** 2) * min(1, w * 4); p['pos'] = (x * (1 - w), pr + .5 * (g + np.sqrt(g * g + e * e)), z * (1 - w))
            elif nome in ALTO: x, y, z = p['pos']; w = ALTO[nome][i]; p['pos'] = (x * (1 - w), y * (1 - w) + (BOIA[nome][i] if nome in BOIA else 0), z * (1 - w))
COMECA = dict(montar='espera', desmontar='espera', decolar='espera', voo_freia='voo', voo_arranca='voo_parado', pousar='voo_parado')
def emenda(s, k=12):
    """Depois das molas: o comeco e o fim de cada clipe caem na pose exata do vizinho, e a correcao some em k quadros."""
    s.vezes = getattr(s, 'vezes', 0) + 1
    if s.vezes < 2: return
    A_ = {a[0]: a[2] for a in s.anims}; nomes = [o[0] for o in s.ossos]
    for n, ps in sorted(A_.items(), key=lambda q: not INFO.get(q[0], dict(repete=True))['repete']):
        for viz, i0, passo in ((COMECA.get(n), 0, 1), (n if INFO.get(n, dict(repete=True))['repete'] else INFO[n].get('vira'), len(ps) - 1, -1)):
            if viz not in A_: continue
            alvo, meu = A_[viz][0], ps[i0]; D = {o: qmul(quat(alvo.get(o, (0, 0, 0))), inv(quat(meu.get(o, (0, 0, 0))))) for o in nomes}; dp = V(*alvo['pos']) - V(*meu['pos'])
            for j in range(min(k, len(ps) // 2)): w = 1 - sv(j / k); p = ps[i0 + j * passo]; p.update({o: qmul(mistura((0, 0, 0), D[o], w), quat(p.get(o, (0, 0, 0)))) for o in nomes}); p['pos'] = tuple(V(*p['pos']) + dp * w)
m.depois = [fixa, emenda]
# ---- batida: desce aberta e com forca, sobe meio fechada; a ponta chega depois
def batida(f, meio=10., amp=28., k=2, varre=0., fecha=16., torce=0., **q):
    g = lambda x: (lambda u: np.cos(2 * np.pi * (u + .055 * np.sin(2 * np.pi * u))))(x)      # 1 no alto, -1 embaixo; desce mais depressa do que sobe
    sobe = max(0., -np.sin(2 * np.pi * (f * k - .02))); return W.abre(pulso=lambda at: meio + amp * g(f * k - at * 1.15), fecha=varre + fecha * sobe, leque=1 - .22 * sobe * min(1, amp / 28), torce=torce + 10 * np.sin(2 * np.pi * f * k) * min(1, amp / 28), **q)
boia_ = lambda amp, k=2: (lambda t: float(-amp * np.cos(2 * np.pi * (t * k - .10))))
SOLTO = {**b.solto, '@rabo': (0, 0, 0, 0, 0)}
RETO = rumo((0, -.985, -.17), (0, -.97, -.25), (0, -.94, -.34), (0, -.95, -.30), (0, -.98, -.18)); PERNA = {**par('coxa', 18, 0, -5), **par('canela', 6), **par('pe', 58)}
VOO = {**ar((.42, -.50, .76), (.02, -.95, .30)), **PERNA, 'quadril': (77, 0, 0), 'tronco': (10, 0, 0), 'pesc1': (27, 0, 0), 'pesc2': (14, 0, 0), 'cara': (-139, 0, 0), **RETO, **SOLTO, **HA(26)}
RAP = {**VOO, 'quadril': (82, 0, 0), 'tronco': (8, 0, 0), 'pesc1': (30, 0, 0), 'cara': (-143, 0, 0), **ar((.34, -.76, .56), (-.06, -.98, .18)), **HA(28)}
def onda(P, asa, k=1., n=2):
    """Vida por cima da pose: o corpo reage a cada batida, a cauda ondula atrasada e a auréola flutua."""
    def f(t):
        s = lambda q=1, d=0.: S(t, q, d); R = {**P, **asa(t)}; mais = {'quadril': (2.6 * k * s(n, .10), 0, 0), 'tronco': (-2.4 * k * s(n, .02), 0, 0), 'pesc1': (-2.4 * k * s(n, -.04), 0, 0), 'pesc2': (-2.4 * k * s(n, -.10), 0, 0), 'cara': (4.6 * k * s(n, -.02), 0, 0), 'halo': (4 * k * s(n, -.22), 0, 2.5 * k * s(1, .1)), **{f'c{i + 1}': ((3.5 + 1.7 * i) * k * s(n, -.10 - .12 * i), (2.5 + 1.5 * i) * k * s(1, -.1 * i), 0) for i in range(5)}, **par('coxa', 3 * k * s(n, -.12)), **par('canela', 4 * k * s(n, -.22)), **par('pe', 4 * k * s(n, -.3)), **par('braco', 2 * k * s(n, -.1)), **par('antebraco', 3 * k * s(n, -.2))}
        for o, v in mais.items(): R[o] = qmul(quat(R.get(o, (0, 0, 0))), quat(v))
        return R
    return f
def curva(l):                                                                # l = 1 esquerda (+x): tomba para dentro, asa de dentro mais baixa e recolhida, pescoco olha a curva
    P = {**VOO, 'pesc1': qmul(quat((27, 0, 0)), quat((0, 0, 8 * l))), 'pesc2': (14, 0, 9 * l), 'cara': qmul(quat((-139, 0, 0)), quat((0, 14 * l, -10 * l))), **{o: qmul(q, quat((0, 0, -(4 + 2.5 * i) * l))) for i, (o, q) in enumerate(RETO.items())}}
    f, d = ('D', 'E') if l > 0 else ('E', 'D'); return gira(P, 0, 6 * l, -36 * l), lambda t: {**batida(t, 16, 13, fecha=8, lado=f), **batida(t, 8, 11, varre=9, fecha=8, lado=d)}
SOBE = {**gira(VOO, -30), 'cara': (-126, 0, 0), 'pesc1': (24, 0, 0)}; DESCE = {**gira(RAP, 20), 'cara': (-134, 0, 0), **par('coxa', 2, 0, -6)}
PARA = {**ar((.52, -.70, .48), (.10, -.80, .60)), **par('coxa', -34, 0, 0), **par('canela', 52), **par('pe', 30), 'quadril': (30, 0, 0), 'tronco': (4, 0, 0), 'pesc1': (18, 0, 0), 'cara': (-60, 0, 0), **HA(12), **rumo((0, -.90, -.44), (0, -.97, -.24), (0, -1, .02), (0, -.96, .26), (0, -.90, .42)), **SOLTO}
um = lambda t: 1.; PV = {n: onda(P, a, k) for n, P, a, k in (('voo', VOO, lambda t: batida(t, 7, 26), 1.), ('voo_rapido', RAP, lambda t: batida(t, 8, 33, varre=8, fecha=20), 1.2), ('voo_esquerda', *curva(1), .6), ('voo_direita', *curva(-1), .6), ('voo_sobe', SOBE, lambda t: batida(t, 12, 40, varre=-6, fecha=22), 1.4), ('voo_desce', DESCE, lambda t: W.abre(pulso=lambda at: 20 + 3 * S(t, 2, -at), fecha=34, leque=.72), .45), ('voo_parado', PARA, lambda t: batida(t, 6, 44, varre=-8, fecha=24, inclina=0), 1.3))}
BO = dict(voo=.05, voo_rapido=.05, voo_esquerda=.025, voo_direita=.025, voo_sobe=.08, voo_desce=.01, voo_parado=.10)
for n, f in PV.items(): clipe(n, T_VOO, f, True, um, boia=boia_(BO[n]), tamer='voo_' + n)
V0, P0 = PV['voo'](0), PV['voo_parado'](0); ab = lambda *a, **k: {**SOLTO, **W.abre(*a, **k)}
# ---- frear e arrancar no ar
coice = {**P0, **ab(30, frente=6), **ar((.62, -.50, .60), (.30, -.30, .90)), 'quadril': (2, 0, 0), 'tronco': (-8, 0, 0), 'cara': (-36, 0, 0), **par('coxa', -56, 0, 2), **par('canela', 58), **HA(12)}
clipe('voo_freia', 1.9, cena((0, V0), (.30, coice), (.52, {**coice, **ab(-34, inclina=0), 'tronco': (6, 0, 0), **HA(8)}), (.74, {**P0, **ab(34, fecha=12)}), (1, P0)), alto=um, tamer='voo_voo_freia', vira='voo_parado')
recua = {**P0, **ab(52, frente=4), 'quadril': (22, 0, 0), 'tronco': (-6, 0, 0), 'cara': (-52, 0, 0), **par('coxa', -48), **par('canela', 80), **HA(8)}
clipe('voo_arranca', 1.8, cena((0, P0), (.28, recua), (.52, {**RAP, **ab(-40), **HA(18)}), (.78, {**RAP, **ab(30, fecha=16)}), (1, V0)), alto=um, tamer='voo_voo_arranca', vira='voo')
# ---- montar e descer: abaixa ate o peito perto do chao e estende a mao de degrau; o manto escorre para os lados
Z0 = {**Z, **pes(), **W.pousa(), 'baixa': .012}
AG = {**W.pousa(0, 1, (6, 4), 8), **{f'@{c}E': (0, 0, 0, 0, 0) for c in W.cad}, **{o: q for o, q in W.abre(44, fecha=-22, inclina=52).items() if o.endswith('_E')}, **ar((.72, -.52, .46), (.20, -.62, .76)), **pes((.12, 0, .04, 0), (.12, 0, -.10, 0)), 'baixa': .74, 'leva': -.02, 'quadril': (34, 0, 0), 'tronco': (24, 0, 0), 'cabeca': (-30, 0, 0), 'cara': (-10, 0, 0), **HA(-6)}
olha = {**AG, 'cabeca': (-26, 26, 0)}
# a palma: espera no chao com o tamer do lado de fora da asa, sobe com ele em cima e fica na altura do ombro
APOIO = V(.98, .40, 1.25); BAIXO, ALTA = V(1.02, .20, 1.30), V(.80, .84, 1.24); D_M, D_D = 5.6, 4.8
sobe_mao = lambda t, a, b_: BAIXO + (ALTA - BAIXO) * sv(t, a, b_)
SM, SD = (2.25, 3.00), (2.05, 2.85)                                          # quando a mao sobe (montar) e desce (desmontar), em segundos; tamer: voo_tamer.py le daqui
clipe('montar', D_M, cena((0, Z0), (.15, olha), (.24, olha), (.52, {**AG, 'baixa': .72}), (.66, {**AG, 'baixa': .75}), (.90, {**Z0, 'baixa': .08, 'tronco': (5, 0, 0), **HA(3)}), (1, Z0)), mao=lambda t: (sobe_mao(t * D_M, *SM), sv(t, .06, .17) * (1 - sv(t, .68, .82))), tamer='voo_montar', vira='espera')
clipe('desmontar', D_D, cena((0, Z0), (.22, AG), (.30, {**AG, 'baixa': .75}), (.62, olha), (.80, olha), (1, Z0)), mao=lambda t: (sobe_mao(-t * D_D, -SD[1], -SD[0]), sv(t, .10, .24) * (1 - sv(t, .82, .96))), tamer='voo_desmontar', vira='espera')
# ---- decolar: abre o manto inteiro, agacha, e duas batidas enormes arrancam ele do chao
abre_ = {**Z0, **SOLTO, '@rabo': (0, 0, 0, 0, 1), **W.abre(40, fecha=-12), 'baixa': .03, 'tronco': (-10, 0, 0), 'cabeca': (-14, 0, 0), **ar((.70, -.40, .20), (.40, -.70, .55)), **HA(8)}
fundo = {**abre_, **W.abre(62, fecha=-14, inclina=24), 'baixa': .46, 'quadril': (20, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (-26, 0, 0), **HA(-6)}
DD, T0 = 4.4, .47
salta = {**P0, **ab(-42, inclina=6), 'quadril': (12, 0, 0), 'tronco': (2, 0, 0), 'cara': (-52, 0, 0), **par('coxa', 6), **par('canela', 6), **par('pe', 46), **HA(-14)}
clipe('decolar', DD, cena((0, Z0), (.20, abre_), (.28, {**abre_, **W.abre(46, fecha=-13)}), (.42, fundo), (T0 + .085, salta), (.70, {**P0, **ab(56, fecha=10), 'quadril': (22, 0, 0)}), (.84, {**P0, **ab(-40), **HA(-10)}), (1, P0)), alto=lambda t: sv(t, T0 - .01, T0 + .10), raiz=lambda t: (0, 7. * (lambda x: 1 - (1 - x) ** 2.4)(max(0, t - T0) / (1 - T0)), 0), tamer='voo_decolar', vira='voo_parado', liga=round(.12 * DD, 2), sai=round(T0 * DD, 2))
# ---- pousar: desce de pe, freia com tres batidas, toca, afunda e deixa o manto cair no chao
DP, TP = 4.2, .56
freio = {**P0, **ab(34, frente=4), 'quadril': (8, 0, 0), 'tronco': (0, 0, 0), 'cara': (-44, 0, 0), **par('coxa', -24), **par('canela', 34), **par('pe', -6), **HA(6), **rumo((0, -.70, -.71), (0, -.70, -.71), (0, -.80, -.60), (0, -.90, -.42), (0, -.95, -.30))}
toca = {**Z0, **SOLTO, '@rabo': (0, 0, 0, 0, 1), **W.abre(24, fecha=-10), 'baixa': .10, 'tronco': (4, 0, 0), 'cabeca': (-10, 0, 0)}; afunda = {**toca, **W.abre(16, fecha=-14, inclina=20), 'baixa': .44, 'quadril': (14, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (-22, 0, 0), **HA(-8)}
clipe('pousar', DP, cena((0, P0), (.12, {**freio, **ab(-36)}), (.25, {**freio, **ab(44)}), (.37, {**freio, **ab(-16)}), (.50, {**freio, **ab(36, fecha=-6)}), (TP + .01, toca), (.66, afunda, 'bate'), (.73, {**afunda, 'baixa': .40}), (.92, {**Z0, 'baixa': .05, **HA(3)}), (1, Z0)), alto=lambda t: 1 - sv(t, TP - .14, TP), raiz=lambda t: (0, 7 * (1 - min(1, t / TP)) ** 1.8, 0), tamer='voo_pousar', vira='espera', toca=round(TP * DP, 2))
def chao_de_verdade(s, velho=m.confere):
    """No voo nao ha chao: confere so os clipes que pisam, com a altura que o jogo soma em decolar e pousar."""
    tudo = s.anims; so = []
    for n, t, ps in tudo:
        if n in ALTO and min(ALTO[n]) == 1: continue
        so.append((n, t, [{**p, 'pos': (p['pos'][0], p['pos'][1] + (RAIZ[n][i][2] / ESCALA if n in RAIZ else 0), p['pos'][2])} for i, p in enumerate(ps)]))
    s.anims = so; ok = velho(); s.anims = tudo; return ok
m.confere = lambda: chao_de_verdade(m)
def extras(f):
    B = open(f, 'rb').read(); n = struct.unpack('<I', B[12:16])[0]; g = json.loads(B[20:20 + n]); pivo = round(float(m.ossos[0][2][1]) * ESCALA, 3)
    for a in g['animations']: k = a['name']; a['extras'] = dict(escala=ESCALA, assento='assento', pivo=pivo, **(INFO.get(k) or dict(repete=True, chao=True, tamer='voo_' + k)), **({'raiz': np.round(RAIZ[k], 3).tolist()} if k in RAIZ else {}))
    j = json.dumps(g, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4); r = B[20 + n:]; open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 20 + len(j) + len(r), len(j), 0x4E4F534A) + j + r)
if __name__ == '__main__':
    f = os.path.splitext(os.path.abspath(__file__))[0] + '.glb'; ok = rv.grava(m, f, b.pinta, b.MED, b.CX, folga=2); extras(f); sys.exit(0 if ok else 1)
