"""1028 Canhastro, versao viagem: leva o tamer no pescoco, decola ate virar estrela, voa no espaco e pousa. Mesma malha e pintura de 1028_canhastro_vivo.py, com outros clipes.
Ossos sem malha: 'assento' (o tamer vira filho dele, sem giro nem deslocamento, com escala 1/escala) e 'jato_*' (boca de cada canhao e propulsor; o fogo sai no +y do osso).
No extras de cada clipe: escala, tamer (clipe que toca no mesmo relogio), repete, vira (proximo clipe), chao (pes no chao) e raiz = [[t, lado, alto, frente]], em metros do jogo: quanto o JOGO desloca o objeto; o clipe fica no lugar.
No voo o quadril fica parado na altura 'pivo' (metros do jogo): e em volta dele que a nave vira. Os seis clipes de voo tem a mesma duracao e a mesma fase: misture os pesos conforme o comando."""
import importlib, json, os, struct, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from astro_vivo import *
from lowpoly import V, qmul, quat, uni, vira
from anima import Pernas, cena, pes, mistura
b = importlib.import_module('1028_canhastro_vivo'); m, A = b.m, b.A
ESCALA, T_VOO = 2.0, 2.4
m.nome = 'Canhastro_viagem'; m.anims = [a for a in m.anims if a[0] in ('espera', 'andar')]; m.gestos = {}; m.depois = []; pn = Pernas(m)
# ---- assento e bocas de fogo
q180 = (0., 1., 0., 0.); eixo = lambda c: uni(V(*A.p(*c[1])) - V(*A.p(*c[0]))); jatos = {}
m.osso('assento', 'tronco', V(0, 1.66, -.15)); GIRO = {'assento': q180}
for n_, pai, c in (('jato_canhao', 'antebraco', b.mc.CAN), ('jato_prop', 'prop', b.mc.PRO)):
    for l, e in (('E', 1), ('D', -1)): m.osso(f'{n_}_{l}', f'{pai}_{l}', V(*A.p(*c[1])) * V(e, 1, 1)); GIRO[f'{n_}_{l}'] = vira((0, 1, 0), eixo(c) * V(e, 1, 1))
m.encaixes = tuple(GIRO)
ar = lambda *q: dois(m, *q); PR = lambda x=0, y=0, z=0: par_('prop', x, y, z); rb = lambda x=0, z=0, y=0: rabo(m, x, z, y)
gira = lambda ps, x=0, y=0, z=0: {**ps, 'quadril': qmul(quat((x, y, z)), quat(ps.get('quadril', (0, 0, 0))))}      # giro no mundo, por fora da pose
Z = {k: v for k, v in next(a for a in m.anims if a[0] == 'espera')[2][0].items() if k not in ('pos', 'salto')}
ALTO, RAIZ, INFO = {}, {}, {}
def clipe(nome, dur, f, repete=False, alto=None, raiz=None, **info):
    """alto(t) = 0 pes no chao, 1 quadril preso no pivo. raiz(t) = (lado, alto, frente) em metros do jogo."""
    m.anim(nome, dur, lambda t: pn.resolve(dict(f(t)))); n = len(m.anims[-1][1]); ts = np.linspace(0, 1, n); INFO[nome] = dict(repete=repete, chao=alto is None, **info)
    if alto: ALTO[nome] = [alto(t) for t in ts]
    if raiz: RAIZ[nome] = [[float(t * dur), *map(float, raiz(t))] for t in ts]
def fixa(s):                                                                 # depois de assentar: no voo o quadril nao sobe nem desce com as patas
    for nome, _, ps in s.anims:
        for i, p in enumerate(ps):
            p.update(GIRO)
            if nome in ALTO: x, y, z = p['pos']; w = ALTO[nome][i]; p['pos'] = (x * (1 - w), y * (1 - w), z * (1 - w))
COMECA = dict(montar='espera', desmontar='espera', decolar='espera', chegar_espaco='voo_rapido', voo_freia='voo', entrar_planeta='voo', voo_arranca='voo_parado', pousar='mergulho')
def emenda(s, k=12):
    """Depois das molas: o comeco e o fim de cada clipe caem na pose exata do vizinho, e a correcao some em k quadros."""
    s.vezes = getattr(s, 'vezes', 0) + 1
    if s.vezes < 2: return
    A = {a[0]: a[2] for a in s.anims}; inv = lambda q: (-q[0], -q[1], -q[2], q[3]); nomes = [o[0] for o in s.ossos]
    for n, ps in sorted(A.items(), key=lambda q: not INFO.get(q[0], dict(repete=True))['repete']):      # primeiro os que repetem
        for viz, i0, passo in ((COMECA.get(n), 0, 1), (n if INFO.get(n, dict(repete=True))['repete'] else INFO[n].get('vira'), len(ps) - 1, -1)):
            if viz not in A: continue
            alvo, meu = A[viz][0], ps[i0]; D = {o: qmul(quat(alvo.get(o, (0, 0, 0))), inv(quat(meu.get(o, (0, 0, 0))))) for o in nomes}; dp = V(*alvo['pos']) - V(*meu['pos'])
            for j in range(min(k, len(ps) // 2)): w = 1 - sv(j / k); p = ps[i0 + j * passo]; p.update({o: qmul(mistura((0, 0, 0), D[o], w), quat(p.get(o, (0, 0, 0)))) for o in nomes}); p['pos'] = tuple(V(*p['pos']) + dp * w)
m.depois = [fixa, emenda]
sv = lambda t, a=0, b=1: (lambda x: x * x * (3 - 2 * x))(float(np.clip((t - a) / (b - a), 0, 1)))
# ---- agachado: a cauda vira rampa
AG = {**ar((.74, .06, .60), (.22, .74, .64)), **pes((.10, 0, .10, 0)), 'baixa': .60, 'leva': .02, 'quadril': (46, 0, 0), 'tronco': (20, 0, 0), 'cabeca': (-44, 0, 0), 'cauda1': (-14, 0, 0), 'cauda2': (-40, 0, 0), 'cauda3': (4, 0, 0), **PR(0, 0, 10)}
desce = {**AG, 'baixa': .66, 'cabeca': (-36, 0, 0)}; olha = {**AG, 'cabeca': (-40, 24, 6)}
Z0 = {**Z, **pes(), 'baixa': .05}
clipe('montar', 4.4, cena((0, Z0), (.20, desce, 'suave'), (.27, AG), (.42, olha), (.60, {**AG, 'baixa': .62}), (.70, {**AG, 'baixa': .61}), (.86, {**Z0, 'baixa': .16, 'tronco': (8, 0, 0)}), (1, Z0)), tamer='viagem_montar', vira='espera')
clipe('desmontar', 3.8, cena((0, Z0), (.22, desce), (.30, AG), (.60, olha), (.80, AG), (1, Z0)), tamer='viagem_desmontar', vira='espera')
# ---- voo
RE = ((.62, -.76, -.20), (.24, -.97, -.04)); PERNA = {**par('coxa', 16, 0, 3), **par('canela', 4), **par('pe', 46)}
VOO = {**ar(*RE), **PERNA, 'quadril': (62, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (-62, 0, 0), **PR(-62, 0, 6), 'cauda1': (-30, 0, 0), 'cauda2': (-22, 0, 0), 'cauda3': (-20, 0, 0)}
RAP = {**VOO, **ar((.50, -.84, -.22), (.12, -.99, -.03)), 'quadril': (74, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-70, 0, 0), **PR(-68, 0, 2), 'cauda1': (-36, 0, 0), 'cauda2': (-26, 0, 0), 'cauda3': (-26, 0, 0)}
def onda(P, k=1., tr=0., ac=0.):
    """Vida por cima da pose de voo: respira, a cauda ondula atrasada e o fogo faz tremer (tr)."""
    def f(t):
        s = lambda n=1, d=0.: S(t, n, d); R = dict(P); mais = {'quadril': (1.6 * k * s(1), 0, 0), 'tronco': (-1.4 * k * s(1, -.08), 0, 0), 'cabeca': (1.6 * k * s(1, -.16), 0, 0), 'cauda1': (3 * k * s(1, -.10), 0, 2.5 * k * s(1, .1)), 'cauda2': (5 * k * s(1, -.20), 0, 4 * k * s(1, 0)), 'cauda3': (7 * k * s(1, -.30), 0, 6 * k * s(1, -.12)), **par('coxa', 2 * k * s(1, -.12)), **par('canela', 3 * k * s(1, -.2)), **par('braco', 1.2 * k * s(1, -.1), 0, 1.2 * k * s(1, .1) + tr * s(12)), **PR(tr * s(14, .3), 0, tr * s(12, .1))}
        for o, v in mais.items(): R[o] = qmul(quat(R.get(o, (0, 0, 0))), quat(v))
        return R
    return f
def curva(l, forca=1.):                                                      # l = 1 esquerda (+x), -1 direita: tomba para dentro, o canhao de fora empurra
    fora, dentro = ('D', 'E') if l > 0 else ('E', 'D'); P = {**VOO, **aponta(m, fora, (.80, -.58, -.12), (.46, -.88, .06)), **aponta(m, dentro, (.52, -.82, -.24), (.10, -.99, .02)), 'cabeca': qmul(quat((0, 0, 14 * l)), quat((-58, 0, 0))), **{o: (x, 0, z * l) for o, x, z in (('cauda1', -30, -9), ('cauda2', -22, -14), ('cauda3', -20, -16))}}
    return gira(P, 0, 7 * l, -34 * l)
SOBE = {**gira(VOO, -24), 'cabeca': (-62, 0, 0), 'cauda1': (-20, 0, 0), 'cauda2': (-14, 0, 0), **par('coxa', 22, 0, 3)}; DESCE = {**gira(VOO, 22), 'cabeca': (-54, 0, 0), 'cauda1': (-40, 0, 0), 'cauda2': (-30, 0, 0), **par('coxa', 6, 0, 3)}
PARA = {**ar((.80, -.56, -.20), (.46, -.88, .10)), **par('coxa', -14, 0, 4), **par('canela', 34), **par('pe', 30), 'quadril': (24, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-26, 0, 0), **PR(-74, 0, 8), 'cauda1': (-24, 0, 0), 'cauda2': (-4, 0, 0), 'cauda3': (0, 0, 0)}
um = lambda t: 1.
for n, P, k, tr in (('voo', VOO, 1, .25), ('voo_rapido', RAP, .6, .7), ('voo_esquerda', curva(1), 1, .25), ('voo_direita', curva(-1), 1, .25), ('voo_sobe', SOBE, 1, .4), ('voo_desce', DESCE, 1, .2)): clipe(n, T_VOO, onda(P, k, tr), True, um, tamer='viagem_' + n)
paira = onda(PARA, 1.3, .3); clipe('voo_parado', T_VOO, paira, True, um, raiz=lambda t: (0, .10 * S(t) - .0, 0), tamer='viagem_voo_parado')
V0, R0, P0 = onda(VOO, 1, .25)(0), onda(RAP, .6, .7)(0), paira(0)
coice = {**P0, **ar((.84, -.50, .10), (.55, -.60, .60)), 'quadril': (-14, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-14, 0, 0), **par('coxa', -42, 0, 6), **par('canela', 50), **PR(-30, 0, 16), **rb(12)}
clipe('voo_freia', 1.5, cena((0, V0), (.46, coice), (.58, {**coice, 'quadril': (-18, 0, 0)}), (1, P0)), alto=um, tamer='viagem_voo_freia', vira='voo_parado')
recua = {**P0, **ar((.84, -.40, -.36), (.50, -.80, .34)), 'quadril': (6, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-18, 0, 0), **par('coxa', -34, 0, 4), **par('canela', 58), **PR(-56, 0, 14)}
clipe('voo_arranca', 1.4, cena((0, P0), (.30, recua), (.68, R0), (.76, R0), (1, V0)), alto=um, tamer='viagem_voo_arranca', vira='voo')
# ---- decolar: liga os propulsores, agacha, dispara, vira foguete e some como estrela
aceso = {**Z0, **ar((.86, -.40, -.30), (.60, -.78, -.16)), 'baixa': .14, 'tronco': (4, 0, 0), 'cabeca': (-15, 0, 0), **PR(-46, 0, 14)}
fundo = {**ar((.84, -.44, -.32), (.52, -.80, -.30)), **pes((.10, 0, .04, 0)), 'baixa': .56, 'quadril': (22, 0, 0), 'tronco': (14, 0, 0), 'cabeca': (-34, 0, 0), **PR(-58, 0, 10), 'cauda1': (-14, 0, 0), 'cauda2': (-6, 0, 0)}
FOG = gira({**RAP, 'cabeca': (-34, 0, 0)}, -72); estica = {**ar((.60, -.78, -.16), (.30, -.95, -.10)), **pes((.02, .02, -.05, 34), peso=.0), 'quadril': (4, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-22, 0, 0), **par('coxa', 10, 0, 3), **par('canela', 4), **par('pe', 40), **PR(-68, 0, 4), 'cauda1': (-24, 0, 0), 'cauda2': (-16, 0, 0)}
DD, T0 = 6.4, .40                                                            # T0: instante em que sai do chao
sobe_ = lambda t: (lambda s: 7. * s + 2.2 * s ** 2 + 9.5 * s ** 3)(max(0, t - T0) * DD)
dec = cena((0, Z0), (.10, aceso, 'bate'), (.17, {**aceso, 'baixa': .10}), (.31, fundo), (.37, {**fundo, 'baixa': .62}), (.415, estica, 'bate'), (.55, FOG), (1, FOG))
def treme(t):
    R = dec(t); w = 1.1 * sv(t, .05, .30) * (1 - .5 * sv(t, .5, .7))
    for o, v in {**PR(w * S(t, 61), 0, w * S(t, 53, .2)), **par('braco', 0, 0, .6 * w * S(t, 57)), 'tronco': (.5 * w * S(t, 59), 0, 0), 'cauda3': (5 * w * S(t, 9), 0, 6 * w * S(t, 7))}.items(): R[o] = qmul(quat(R.get(o, (0, 0, 0))), quat(v))
    return R
clipe('decolar', DD, treme, alto=lambda t: sv(t, T0 - .005, T0 + .10), raiz=lambda t: (0, sobe_(t), 0), tamer='viagem_decolar', vira='(carrega o espaco)', liga=round(.05 * DD, 2), sai=round(T0 * DD, 2), estrela=round(.93 * DD, 2))
# ---- chegar ao espaco: a estrela cresce, passa do ponto e assenta no voo
clipe('chegar_espaco', 2.6, cena((0, R0), (.55, R0), (.72, {**gira(V0, -16), 'cabeca': (-50, 0, 0), **PR(-46, 0, 12)}, 'suave'), (1, V0)), alto=um, raiz=lambda t: (0, 0, -420 * (1 - (1 - (1 - min(1, t / .74)) ** 3)) + 1.6 * np.sin(np.pi * sv(t, .60, 1))), tamer='viagem_chegar_espaco', vira='voo')
# ---- entrar no planeta: mergulha; a atmosfera e efeito do jogo. Depois pousa de pe, freando com os quatro jatos para baixo
MERG = {**gira(RAP, 26), 'cabeca': (-46, 0, 0), **ar((.42, -.89, -.18), (.04, -1., -.02))}; mg = onda(MERG, .5, 1.1)
clipe('entrar_planeta', 1.6, cena((0, V0), (.30, {**gira(V0, -18), 'cabeca': (-66, 0, 0), **PR(-52, 0, 10)}), (1, mg(0))), alto=um, tamer='viagem_entrar_planeta', vira='mergulho')
clipe('mergulho', T_VOO, mg, True, um, tamer='viagem_mergulho')
freio = {**ar((.86, -.48, .16), (.42, -.90, .14)), **pes((.10, .02, .06, 20), peso=0.), 'quadril': (-2, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-15, 0, 0), **par('coxa', -30, 0, 5), **par('canela', 40), **par('pe', 10), **PR(-80, 0, 12), 'cauda1': (-10, 0, 0), 'cauda2': (4, 0, 0), 'cauda3': (4, 0, 0)}
toca = {**ar((.84, -.52, .14), (.50, -.72, .48)), **pes((.10, 0, .08, 0)), 'baixa': .14, 'quadril': (2, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-18, 0, 0), **PR(-60, 0, 10)}; afunda = {**toca, **ar((.80, -.58, .10), (.56, -.56, .60)), 'baixa': .52, 'quadril': (18, 0, 0), 'tronco': (16, 0, 0), 'cabeca': (-22, 0, 0), 'cauda1': (-18, 0, 0)}
DP, TP = 4.2, .58; cai_ = lambda t: 34 * (1 - min(1, t / TP)) ** 2 * (1 + .6 * (1 - min(1, t / TP)))
clipe('pousar', DP, cena((0, mg(0)), (.24, freio), (.50, {**freio, 'quadril': (-2, 0, 0), **par('coxa', -20, 0, 5), **par('canela', 28)}), (TP, toca), (.67, afunda, 'bate'), (.74, {**afunda, 'baixa': .48}), (1, Z0)), alto=lambda t: 1 - sv(t, TP - .16, TP), raiz=lambda t: (0, cai_(t), 0), tamer='viagem_pousar', vira='espera', toca=round(TP * DP, 2))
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
    for a in g['animations']: k = a['name']; a['extras'] = dict(escala=ESCALA, assento='assento', pivo=pivo, **(INFO.get(k) or dict(repete=True, chao=True, tamer='viagem_' + k)), **({'raiz': np.round(RAIZ[k], 3).tolist()} if k in RAIZ else {}))
    j = json.dumps(g, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4); r = B[20 + n:]; open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 20 + len(j) + len(r), len(j), 0x4E4F534A) + j + r)
if __name__ == '__main__':
    f = os.path.splitext(os.path.abspath(__file__))[0] + '.glb'; ok = rv.grava(m, f, b.pinta, b.MED, b.caras_v(.45), folga=2); extras(f); sys.exit(0 if ok else 1)
