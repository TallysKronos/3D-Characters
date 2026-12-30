"""Terceira técnica (área de 7 m) para todos os mons, por tipo de corpo.

    python tecnicas/lote.py elenco             só classifica (escreve elenco.csv)
    python tecnicas/lote.py tudo [n]           gera todos, n processos (padrão 3)
    python tecnicas/lote.py 119 265 ...        gera só os que têm esses nomes

Três camadas: 1) coreografia do tipo de corpo (PROGRAMAS); 2) o golpe do próprio mon, tirado do clipe `ataque` e casado com o
impacto; 3) apoios, mira, caudas e panos calculados. Para trocar o tipo de um mon, escreva em ajustes.json: {"119_lacustrel": {"tipo": "guerreiro"}}.
Saída: clipes/<mon>.glb (só o clipe `tecnica3`) e relatorio.csv.
"""
import os, sys, re, csv, json, zlib, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from solo import *
from inventario import modelos
N, IMP, RAIO, F0 = 97, 72, 7., np.arange(97.)
ESTAGIO = {'bebe': 1.35, 'crianca': 1.7, 'jovem': 1.95, 'adulto': 2.2}
sem = lambda s: s.lower().translate(str.maketrans('áàâãéêíóôõúç', 'aaaaeeiooouc'))
def fichas():
    d = {}
    for l in list(csv.reader(open(os.path.join(AQUI, '..', 'refs', 'soulmons-501', 'Indice.csv'), encoding='utf-8-sig'), delimiter=';'))[1:]: d[int(l[0])] = (l[1], sem(l[2]).split()[0], sem(l[3]))
    return d
AJ = json.load(open(os.path.join(AQUI, 'ajustes.json'), encoding='utf8')) if os.path.exists(os.path.join(AQUI, 'ajustes.json')) else {}
def novos_estagios(n):                                       # famílias de quatro fora do índice: bebê, criança, jovem, adulto
    if 969 <= n <= 1044: return ('bebe', 'crianca', 'jovem', 'adulto')[(n - 969) % 4]
    return {962: 'bebe', 963: 'crianca', 964: 'jovem', 502: 'bebe', 503: 'crianca', 504: 'jovem', 1046: 'bebe', 1047: 'crianca', 1048: 'jovem'}.get(n, 'adulto')

# ------------------------------------------------------------------ corpo: descobre pés, asas, massa
class Mob:
    def __init__(s, nome, f):
        s.nome = nome; m = s.m = Mon(f); s.J = m.J; s.n = len(s.J); nj = [m.nome[i] for i in s.J]; s.nj = nj; ix = {i: k for k, i in enumerate(s.J)}; s.ix = {a: k for k, a in enumerate(nj)}
        s.pai = [ix.get(m.pai.get(i), -1) for i in s.J]; s.off = np.array([m.no[i].get('translation', (0, 0, 0)) for i in s.J], float); s.ordem = []
        while len(s.ordem) < s.n: s.ordem += [k for k in range(s.n) if k not in s.ordem and (s.pai[k] < 0 or s.pai[k] in s.ordem)]
        s.raiz = s.ordem[0]; s.ref = np.zeros((s.n, 3))
        for k in s.ordem: s.ref[k] = s.off[k] + (s.ref[s.pai[k]] if s.pai[k] >= 0 else 0)
        s.B = np.array([mat(m.base[i][0]) for i in s.J]); s.Bp = np.array([m.base[i][1] for i in s.J], float); s.W0, s.X0 = s.fk(s.B, s.Bp[s.raiz])
        s.V = m.P; s.dom = m.Jv[np.arange(len(m.P)), m.W.argmax(1)]; X = m.V0; s.y0 = min(0., X[:, 1].min()); lo, hi = np.percentile(X, 1, 0), np.percentile(X, 99, 0); s.H = float(X[:, 1].max()); s.larg, s.comp = float(hi[0] - lo[0]), float(hi[2] - lo[2]); s.frente = float(hi[2])
        s.sub = [[k] for k in range(s.n)]
        for k in reversed(s.ordem):
            if s.pai[k] >= 0: s.sub[s.pai[k]] += s.sub[k]
        # pés: a junta mais funda de cada galho que encosta no chão, com cadeia de até dois ossos acima
        s.pes = []; chao = X[:, 1] < s.y0 + .035 * s.H; NAO = re.compile('fita|cauda|rabo|capa|saia|pano|laco|vela|asa|cabeca|corpo|tronco|queixo|ten|lanca|espada|vara|cajado|haste|tail|quadril|orelha|franja|juba|crina|pingo|gota|borla|foice|escudo|martelo|leque|cacho|manto|broto|folha')
        for k in range(s.n):
            q = chao & (s.dom == k)
            if q.sum() < 4 or NAO.match(nj[k]): continue
            if not (re.match('pe|mao|pata|casco|garra|canela|antebraco|perna|roda|bota|dedo|meia|coxa', nj[k])): continue
            if any(re.match('pe|mao|pata|garra', nj[c]) and (chao & (s.dom == c)).sum() >= 4 for c in s.sub[k][1:]): continue
            c2 = s.pai[k]; c1 = s.pai[c2] if c2 >= 0 else -1; perna = lambda j: j >= 0 and j != s.raiz and re.match('coxa|canela|braco|antebraco|meia|perna|pata|ombro', nj[j]); P = X[q]; b = V(P[:, 0].mean(), min(P[:, 1].min(), .01), P[:, 2].mean())
            s.pes.append(dict(o=k, cad=(c1, c2) if perna(c2) and perna(c1) else None, um=c2 if perna(c2) and not perna(c1) else None, bola=b, loc=s.W0[k].T @ (b - s.X0[k]), z=float(b[2]), x=float(b[0])))
        par = {nj[p['o']] for p in s.pes}; s.pes = [p for p in s.pes if len(s.pes) < 3 or not re.match('mao|antebraco', nj[p['o']]) or nj[p['o']][:-1] + ('D' if nj[p['o']][-1] == 'E' else 'E') in par]   # mão só conta como pé se a outra também apoia
        if len(s.pes) == 1: s.pes = []
        z = [p['z'] for p in s.pes]; meio_ = (max(z) + min(z)) / 2 if z else 0; s.quad = bool(z) and len(z) >= 4 and max(z) - min(z) > .16 * s.H
        for p in s.pes: p['tras'] = s.quad and p['z'] < meio_; p['L'] = float(np.linalg.norm(s.off[p['cad'][1]]) + np.linalg.norm(s.off[p['o']])) if p['cad'] else float(max(.05, s.X0[p['o']][1]))
        pes = {j for p in s.pes for j in ([p['o'], *(p['cad'] or ()), *([p['um']] if p['um'] is not None else [])])}; s.L = float(np.median([p['L'] for p in s.pes])) if s.pes else .25 * s.H
        s.pernas = pes; s.asas = [k for k in range(s.n) if re.match('asa', nj[k]) and not (s.pai[k] >= 0 and re.match('asa', nj[s.pai[k]]))]; s.bracos = [k for k in range(s.n) if re.match('braco', nj[k]) and k not in pes]; s.arma = any(re.match('espada|lanca|foice|martelo|cajado|vara|cruz|leque|escudo|haste|bastao|arco$|arma|remo|chave', o) for o in nj)
        asa = np.isin(s.dom, [j for a in s.asas for j in s.sub[a]]); s.env = float(np.ptp(X[asa, 0])) / s.H if asa.sum() > 20 else 0; corpo = X[~asa & ~np.isin(s.dom, [k for k in range(s.n) if re.match('fita|cauda|rabo|capa|vela|pano|vibora', nj[k])])]; e = np.percentile(corpo, 95, 0) - np.percentile(corpo, 5, 0); s.massa = float(e[0] * e[2] / s.H ** 2)
        s.meio = V(0, float(np.median(corpo[:, 1])), float(np.median(corpo[:, 2]))); s.sobra = float(X[:, 1].min()) > .06 * s.H
        # ponta de cada junta: direção média do que ela carrega
        s.dir = np.zeros((s.n, 3)); s.prof = np.zeros(s.n, int)
        for k in s.ordem:
            q = np.isin(s.dom, s.sub[k]); s.dir[k] = un(m.P[q].mean(0) - s.ref[k]) if q.any() else V(0, -1, 0); s.prof[k] = 0 if s.pai[k] < 0 else s.prof[s.pai[k]] + 1
        s.solto = np.array([.9 if re.match('fita|capa|laco|pano|franja|borla|manto|faixa|saia|babado|ten|fio', o) else .75 if re.match('cauda|rabo|vibora|tail|t\\d', o) else .35 if re.match('orelha|crista|juba|crina|topete|antena|broto|pingo|gota|sino|cacho|vela|pipa|tufo', o) else 0. for o in nj]); s.solto[list(pes)] = 0
        s._ataque()
    def fk(s, L, p0):
        W, X = np.zeros((s.n, 3, 3)), np.zeros((s.n, 3))
        for k in s.ordem:
            a = s.pai[k]
            if a < 0: W[k], X[k] = L[k], p0
            else: W[k], X[k] = W[a] @ L[k], X[a] + W[a] @ s.off[k]
        return W, X
    def _ataque(s):                                          # amostra o golpe do mon e acha o instante em que ele chega mais longe
        m = s.m; s.at = None
        if 'ataque' not in m.an: return
        a = m.an['ataque']; T = max(float(m.le(x['input']).max()) for x in a['samplers']); q = [m.pose('ataque', t) for t in np.linspace(0, T, 49)]; s.at = np.array([[quat(mat(p[i][0])) for i in s.J] for p in q])
        s.atp = np.array([p[s.J[s.raiz]][1] for p in q]); alc = []
        for i in range(49): W, X = s.fk(np.array([mat(x) for x in s.at[i]]), s.atp[i]); alc.append(np.sort((X + np.einsum('nij,nj->ni', W, s.dir) * .12 * s.H)[:, 2])[-3:].mean())
        alc = np.array(alc); alc -= np.linspace(0, .02, 49) * s.H; s.tc = int(np.clip(alc[8:42].argmax() + 8, 10, 38))
    def golpe(s, t):                                         # pose do ataque no tempo (0..48)
        i = int(np.clip(np.floor(t), 0, 47)); w = np.clip(t - i, 0, 1); a, b = s.at[i], s.at[i + 1]; b = np.where((a * b).sum(1, keepdims=True) < 0, -b, b); q = a * (1 - w) + b * w; return q / np.linalg.norm(q, axis=1, keepdims=True)

# ------------------------------------------------------------------ tipo
def tipo(b, nome, est):
    if nome in AJ and 'tipo' in AJ[nome]: return AJ[nome]['tipo']
    n, np_ = sem(nome), len(b.pes); casco = re.search('caval|cerv|potro|pocotinho|touro|celet|paiot|bode|carneir|cordeir|avelin|girafulo|javali|runalce|alce|cernebr|gazel|fardin|lhama|equin|unic|corcel|cebr', n); per = re.search('tatu|tartar|jabuti|capiba|hipo|rino|elef|urso|gravurso|besour|caranguej|recif|mamut|dino|fornalod|crostrito|paofossil|basalt|rocha|magnol|geodrac|canhast|preguic|boi|trincasco|bastiatu|marasqui|salicraca|jorrim|salim|anquil|triss', n); pes_ = b.massa
    if np_ >= 5 or re.search('aranh|caranguej|orvalatriz|lamborv|pingulha', n) and np_ >= 4: return 'inseto'
    if b.quad: return 'pesado' if per or pes_ > .62 else 'coice' if casco and est != 'bebe' else 'travesso' if est == 'bebe' else 'rapina' if b.env > 1.5 and est == 'adulto' else 'cacador'
    if np_ >= 2:
        if est == 'bebe': return 'travesso'
        if b.env > 1.35: return 'rapina'
        if per or pes_ > .55: return 'bruto'
        return 'guerreiro' if b.arma else ('acrobata', 'guerreiro', 'conjurador')[zlib.crc32(n.split('_')[1 if n[0].isdigit() and '_' in n else 0].encode()) % 3] if b.bracos else 'acrobata'
    if est == 'bebe' and not b.sobra: return 'quique'
    if b.env > .7 or b.asas and b.sobra: return 'rapina'
    cad = sum(bool(re.match('cauda|corpo\\d|pescoco|vibora', o)) for o in b.nj)
    return 'serpente' if cad >= 4 or re.search('anaconda|najar|serp|cobra|enguia|minhoc|lagart', n) else 'nadador' if b.sobra else 'quique'

# Cada salto: (destino [direita, frente] em raios, sai, chega, altura m, volta frontal, volta lateral, giro no chão, curva). O 'O' é o alvo.
PROGRAMAS = {
 'cacador':    dict(de=(0, -.78), saltos=[((-.50, -.52), 11, 14, .15, 0, 0, 0, 14), ((-.82, -.14), 17, 21, .22, 0, 0, 0, 14), ((.60, .60), 25, 42, 1.35, 1, 0, 0, 22), ((.76, -.36), 50, 61, .75, 0, 1, 0, 24), ('O', 68, 72, .45, 0, 0, 0, 10)]),
 'coice':      dict(de=(0, -.78), saltos=[((.52, -.50), 11, 15, .25, 0, 0, 0, 14), ((.74, .02), 18, 23, .35, 0, 0, 0, 14), ((.36, .60), 27, 33, .45, 0, 0, 0, 16), ((-.42, .50), 37, 44, .6, 0, 0, 0, 16), ((-.60, -.06), 48, 54, .5, 0, 0, 0, 18), ('O', 58, 65, .5, 0, 0, 180, 0)], fim='coice'),
 'pesado':     dict(de=(0, -.78), saltos=[((-.34, -.60), 13, 19, .16, 0, 0, 0, 10), ((-.46, -.22), 25, 32, .22, 0, 0, 0, 10), ('O', 38, 46, .40, 0, 0, 0, 8)], fim='tombo'),
 'inseto':     dict(de=(0, -.78), saltos=[((.44, -.62), 9, 12, .08, 0, 0, 0, 8), ((.76, -.20), 15, 19, .10, 0, 0, 0, 8), ((.62, .42), 23, 28, .12, 0, 0, 0, 8), ((-.06, .70), 32, 37, .12, 0, 0, 0, 8), ((-.58, .30), 41, 46, .10, 0, 0, 0, 8), ('O', 51, 57, .5, 0, 0, 0, 0)], fim='tombo'),
 'guerreiro':  dict(de=(0, -.78), saltos=[((.46, -.44), 11, 17, .30, 0, 0, 0, 12), ((.52, .30), 23, 31, .55, 0, 0, 360, 12), ((-.44, .40), 37, 47, .95, 1, 0, 0, 14), ('O', 57, 71, 1.25, 0, 0, 360, 8)]),
 'bruto':      dict(de=(0, -.78), saltos=[((-.30, -.56), 12, 19, .25, 0, 0, 0, 8), ((-.40, -.20), 26, 34, .35, 0, 0, 0, 8), ('O', 46, 72, 2.6, 0, 0, 0, 4)], fim='pancada'),
 'acrobata':   dict(de=(0, -.78), saltos=[((.55, -.42), 10, 16, .45, 0, 1, 0, 10), ((.52, .46), 20, 31, 1.05, 1, 0, 0, 12), ((-.52, .46), 35, 45, .9, 0, -1, 0, 12), ((-.62, -.26), 49, 56, .7, 0, 0, 360, 12), ('O', 61, 72, 1.5, 1, 0, 0, 6)]),
 'conjurador': dict(de=(0, -.78), saltos=[((-.48, -.42), 11, 20, .55, 0, 0, 360, 16), ((-.36, .44), 24, 34, .85, 0, 0, 360, 18), ('O', 40, 72, 2.7, 0, 0, 720, 20)], fim='pancada'),
 'travesso':   dict(de=(0, -.62), saltos=[((.36, -.46), 10, 17, .45, 0, 0, 0, 10), ((.48, .10), 22, 31, .75, 1, 0, 0, 12), ((-.04, .46), 36, 45, .75, 0, 1, 0, 12), ((-.42, .02), 49, 56, .5, 0, 0, 0, 12), ('O', 61, 72, 1.25, 1, 0, 0, 6)]),
 'quique':     dict(de=(0, -.62), saltos=[((.34, -.44), 9, 18, .6, 0, 0, 0, 10), ((.42, .22), 23, 34, .95, 1, 0, 0, 10), ((-.34, .30), 39, 50, 1.2, 0, 1, 0, 10), ('O', 56, 72, 1.9, 1, 0, 0, 6)], fim='pancada'),
 'rapina':     dict(de=(0, -.78), voo=[(8, 0), (20, 1.4), (38, 2.9), (54, 3.5), (61, 3.3), (72, .02)], rota=[((.70, -.30), 22), ((.55, .52), 32), ((-.45, .60), 43), ((-.52, -.34), 57), ('O', 72)], mergulho=(56, 70)),
 'nadador':    dict(de=(0, -.78), voo=[(6, .1), (20, .5), (34, 1.0), (48, 1.7), (58, 2.4), (63, 2.4), (72, .02)], rota=[((.68, -.30), 18), ((.58, .48), 28), ((-.40, .56), 38), ((-.56, -.10), 48), ((-.22, -.34), 57), ('O', 72)], volta=(57, 71), rolo=(20, 34)),
 'serpente':   dict(de=(0, -.78), voo=[(8, 0), (46, .02), (52, .1), (62, 1.5), (72, .02)], rota=[((-.66, -.34), 17), ((-.56, .44), 27), ((.40, .56), 37), ((.60, -.14), 46), ((.40, -.30), 53), ('O', 72)], onda=(6, 52), rolo=(55, 70)),
}
def monta(b, tp, K):
    """Curvas do corpo por quadro (unidades do modelo, graus) e janelas de apoio."""
    P = PROGRAMAS[tp]; R = RAIO / K; r = np.random.default_rng(zlib.crc32(b.nome.encode())); esp = -1 if r.random() < .5 else 1; amp = .92 + .12 * r.random(); alto = np.clip(1.15 - .35 * b.massa, .7, 1.1) * (.9 + .2 * r.random()) / K
    pl = lambda q: V(-q[0] * esp * R * amp, q[1] * R * amp); de = pl(P['de']); sal = P.get('saltos'); fim = P.get('fim')
    alvos = [pl(s[0]) if s[0] != 'O' else None for s in (sal or P['rota'])]; ult = next(p for p in reversed(alvos) if p is not None); d = un(-ult)
    pare = max(.45 / K + .30 * b.frente, .16 * R) if fim != 'pancada' and tp not in ('rapina', 'nadador', 'serpente') else .45 / K + .35 * max(.2 * b.H, b.frente)
    if fim == 'coice': pare = .45 / K + .75 * abs(np.percentile(b.m.V0[:, 2], 4))
    pts = [de] + [p if p is not None else -d * pare for p in alvos]; ang = [np.degrees(np.arctan2(*(pts[i + 1] - pts[i]))) for i in range(len(pts) - 1)]; ang = list(np.degrees(np.unwrap(np.radians(ang))))
    cv = [s[7] for s in sal] if sal else [26] * len(ang); vira = [np.sign(((ang[min(i + 1, len(ang) - 1)] - ang[i]) or (ang[i] - ang[i - 1])) or 1) for i in range(len(ang))]
    via = Percurso([(pts[i], ang[i] - vira[i] * cv[i], pts[i + 1], ang[i] + vira[i] * cv[i], .36) for i in range(len(ang))]); C = {k: [(0, 0)] for k in ('alto', 'pitch', 'roll', 'giro')}; ap = []; tuck = []; L = b.L
    a0 = [ang[i] - vira[i] * cv[i] for i in range(len(ang))]; a1 = [ang[i] + vira[i] * cv[i] for i in range(len(ang))]; final = np.degrees(np.arctan2(*(-pts[-1]))); final = a1[-1] + (final - a1[-1] + 180) % 360 - 180; S, Y = [(0, 0)], [(0, 0), (5, 0)]
    if sal:
        ac, pi, ro, gi = 0, 0, 0, 0; peso = 1.25 if tp in ('pesado', 'bruto') else 1.; creep = lambda i: min(.10, .30 * L / via.T[i][2]) if b.pes else .0
        ant = -9
        for i, (alvo, sai, che, h, fr, la, gr, _) in enumerate(sal):
            prox = sal[i + 1][1] if i + 1 < len(sal) else None; h = h * alto; S += [(sai - 2, i), (sai, i + creep(i)), (che, i + 1 - (creep(i) if che < IMP else .03))]; Y += [(sai - 1, a0[i] + gi), (che, a1[i] + gi + (180 * (gr == 180) + 360 * round(gr / 360) if gr else 0))]
            if gr: gi += 180 if gr == 180 else gr
            fundo = -.30 * L * peso; C['alto'] += [(sai - max(2, (sai - max(ant, 0)) * .4), fundo), (sai, -.03 * L)]
            for u in (.25, .5, .75): C['alto'].append((sai + (che - sai) * u, 4 * h * u * (1 - u) * (1 if u < .7 or che < 70 else 1.12)))
            C['alto'] += [(che, -.04 * L)]; v = -13 if h > .2 / K else -7
            C['pitch'] += [(sai - 2, pi + 9), (sai + (che - sai) * .15, pi + v)]
            if fr: C['pitch'] += [(sai + (che - sai) * u, pi + 360 * w) for u, w in ((.3, .10), (.5, .46), (.7, .80), (.88, .98))]; pi += 360
            C['pitch'] += [(che, pi + (6 if che < 70 else -4)), (che + 2, pi + 12 * peso)]
            if la:
                g = 360 * la * esp; C['roll'] += [(sai + (che - sai) * u, ro + g * w) for u, w in ((.1, 0), (.35, .3), (.6, .72), (.9, 1))]; ro += g
            else: C['roll'] += [(sai, ro + 7 * -vira[i] * (cv[i] > 9)), (che, ro)]
            tuck.append((sai, che, 1. if fr or la else .45 if gr else 0.)); ap.append((ant, sai, i)); ant = che
        ap.append((ant, 200, len(sal))); t0 = ant; S += [(t0 + 4, len(sal))]; Y += [(t0 + 5, final + gi - (0 if fim != 'coice' else 0)), (96, final + gi)]
        if fim == 'coice': base = a1[-1] + gi; Y[-2:] = [(t0, base), (96, base)]; C['pitch'] += [(t0 + 2, pi + 6), (69, pi - 8), (72, pi + 34), (75, pi + 30), (80, pi - 4), (88, pi)]; C['alto'] += [(69, -.24 * L), (72, .02 * L), (75, 0), (80, -.22 * L), (92, 0)]
        elif fim == 'tombo': q = 40 if tp == 'pesado' else 30; C['pitch'] += [(t0 + 4, pi + 8), (62, pi - q), (67.5, pi - q - 3), (72, pi + 7), (76, pi + 4), (88, pi)]; C['alto'] += [(t0 + 4, -.22 * L), (62, -.10 * L), (67.5, -.07 * L), (72, -.14 * L), (76, -.32 * L), (92, 0)]
        else: C['alto'] += [(76, -.40 * L * peso), (80, -.34 * L), (92, 0)]; C['pitch'] += [(77, pi + 12), (90, pi)]
    else:
        ro = 0; te = [q[1] for q in P['rota']]; S += [(8, 0)] + [(t, i + 1.) for i, t in enumerate(te)]; Y += [(9, a0[0])] + [(t, a1[i] if i + 1 == len(te) else (a1[i] + a0[i + 1]) / 2) for i, t in enumerate(te)] + [(78, final), (96, final)]
        C['alto'] += [(4, -.12 * L)] + [(t, h * alto) for t, h in P['voo']] + [(77, -.22 * L), (92, 0)]; C['pitch'] += [(8, -10), (20, -14)]; C['roll'] += [(10, 0), (22, -24 * vira[0]), (44, -24 * vira[0])]
        if 'mergulho' in P: a, z = P['mergulho']; C['roll'] += [(a, 0)]; C['pitch'] += [(44, -6), (a - 2, -22), (a + 5, 52), (z - 4, 48), (IMP, -26), (77, 8), (90, 0)]
        else:
            fi = 0
            if 'volta' in P: a, z = P['volta']; C['pitch'] += [(44, -8), (a, -16), (a + (z - a) * .35, 110), (a + (z - a) * .7, 268), (z, 352), (75, 368), (90, 360)]; fi = 360
            else: C['pitch'] += [(46, 6), (52, 10), (58, -34), (66, 30), (72, 14), (77, 6), (90, 0)]
            a, z = P['rolo']; C['roll'] = [(0, 0), (a, 0), (a + (z - a) * .4, 140 * esp), (z, 360 * esp)]
        ap = [(-9, 8, 0), (IMP, 200, len(te))]; tuck.append((8, IMP, .7))
    S += [(96, len(ang))]
    f = {k: curva(sorted({round(float(x), 3): y for x, y in v}.items())) for k, v in {**C, 'S': S, 'Y': Y}.items()}
    pos = np.array([via(f['S'](t)) for t in F0]); cur = {k: np.array([f[k](t) for t in F0]) for k in f}; cur['pos'] = pos; cur['ponto'] = np.array([via(x) for x in np.linspace(0, len(ang) - 1e-6, 90)])
    return cur, ap, tuck, final
def apoios(b, ap, cur):
    """Quando cada pé toca e solta. Dianteiros recebem antes; os traseiros são os últimos a empurrar."""
    base = lambda p, t: (lambda G: V(cur['pos'][t][0], 0, cur['pos'][t][1]) + G @ p['bola'])(ry(cur['Y'][t])); T = [[] for _ in b.pes]
    for a, z, i in ap:
        n = z - a
        for k, p in enumerate(b.pes):
            lado = int(p['x'] > 0); t0, t1 = a, z
            if a > 0 and b.quad: t0, t1 = (a + (lado if n > 4 else 0), z - (2 if n > 4 else 1)) if not p['tras'] else (a + min(2, max(0, n // 2)) + (lado if n > 7 else 0), z)
            elif a > 0: t0 = a + (lado if n > 4 else 0)
            elif b.quad and not p['tras']: t1 = z - 2
            if z < 100: T[k].append([max(0, t0), min(96, t1), base(p, int(np.clip((max(t0, 0) + t1) / 2 if a > 0 else 0, 0, 96)))])
            else:
                s = 84 + 2 * ((k * 2 + lado) % 4); e = 1 if p['x'] > 0 else -1; q = base(p, min(96, max(t0 + 3, 77))) + ry(cur['Y'][90]) @ V(e * .10 * b.L, 0, (.10 if not p['tras'] else -.06) * b.L); T[k].append([max(t0, 0), s, q]); T[k].append([s + 4, 96, base(p, 96)])
    return T

def coreografa(b, tp, K):
    """Tenta com força total; se as pernas não alcançam o chão, inclina e agacha menos até caber."""
    melhor = None
    for g in (1., .85):      # menos que isso apaga o gesto aprovado
        s = _coreografa(b, tp, K, g); nota = s[7] - .04 * float(s[4].max()) if len(b.pes) else 1.      # apoio que sobrou, menos o deslize
        if melhor is None or nota > melhor[0] + .04: melhor = (nota, s[:7])
        if melhor[0] > .85: break
    return melhor[1]
def _coreografa(b, tp, K, forca):
    cur, ap, tuck, final = monta(b, tp, K); dv = cur['pitch'] - 360 * np.round(cur['pitch'] / 360); perto = np.abs(dv) < 48; cur['pitch'] = np.where(perto, cur['pitch'] - dv * (1 - forca), cur['pitch']); cur['alto'] = np.where(cur['alto'] < 0, cur['alto'] * forca, cur['alto'])
    dr = cur['roll'] - 360 * np.round(cur['roll'] / 360); cur['roll'] = np.where(np.abs(dr) < 20, cur['roll'] - dr * (1 - forca), cur['roll'])
    pe = apoios(b, ap, cur); fim = PROGRAMAS[tp].get('fim')
    if fim == 'tombo':                                       # as patas da frente sobem com o corpo e caem no impacto
        for k, p in enumerate(b.pes):
            if not p['tras'] if b.quad else False:
                t = pe[k][-2]; pe[k][-2:-1] = [[t[0], max(t[0], 53), t[2]], [72, t[1], t[2] + ry(final) @ V(0, 0, .12 * b.L)]]
    if fim == 'coice':
        for k, p in enumerate(b.pes):
            if p['tras']: t = pe[k][-2]; pe[k][-2:-1] = [[t[0], 68, t[2]], [79, t[1] if t[1] > 80 else 84, t[2]]]
    quer = sum(z - a + 1 for w in pe for a, z, _ in w); ar = np.array([next((np.sin(np.pi * (f - a) / (z - a)) ** .7 * w for a, z, w in tuck if a < f < z), 0.) for f in F0]); voa = np.array([next(((f - a) / (z - a) for a, z, w in tuck if a < f < z), -1.) for f in F0]); vel = np.gradient(cur['pos'], axis=0); giro_ = np.radians(np.gradient(cur['Y']))
    est = [np.zeros((b.n, 3)), np.zeros((b.n, 3))]; ES = {}; lift = np.zeros(N); som = np.clip((ar > .3).astype(float), 0, 1); vs = b.V[::3]; Js, Ws = b.m.Jv[::3], b.m.W[::3]; ds = b.dom[::3]
    anca = [b.X0[(p['cad'] or (p['o'],))[0]] for p in b.pes if p['tras'] == (fim == 'tombo')]; pivo = np.mean(anca, 0) if anca and fim in ('tombo', 'coice') else b.meio      # empina pela anca, escoiceia pelo ombro
    for passada in range(13):
        Q, Pz, err, baixo = [], [], np.zeros(len(b.pes)), np.zeros(N); ef = np.zeros((len(b.pes), N)); wa = None; x, v = np.zeros((b.n, 3)), np.zeros((b.n, 3)); hist = []
        for f in range(N):
            L = b.B.copy(); G = ry(cur['Y'][f]); p = V(cur['pos'][f][0], 0, cur['pos'][f][1]); Rb = rx(cur['pitch'][f]) @ rz(cur['roll'][f]); h = cur['alto'][f] + lift[f]
            # camada 2: o golpe do próprio mon
            wg = float(suave((f - 54) / 7) * suave((95 - f) / 9)) if b.at is not None and fim not in ('coice',) else 0.; wg *= .4 if fim in ('tombo',) else 1
            if wg > 0:
                t0_ = max(0, b.tc - 24); t = t0_ + (b.tc - t0_) * np.clip((f - 52) / 20, 0, 1) ** 1.1 if f <= IMP else b.tc + (46 - b.tc) * np.clip((f - 74) / 20, 0, 1); g = b.golpe(t)
                for k in range(b.n): L[k] = meio(L[k], mat(g[k]), wg * (.35 if k == b.raiz else 1.))
            # camada 1: intenção do corpo
            corre = min(1., np.hypot(*vel[f]) * K / .35) * (1 - ar[f]); arma = suave((f - 60) / 6) * suave((74 - f) / 3)
            agacha = float(np.clip(-cur['alto'][f] / max(.3 * b.L, 1e-6), 0, 1)) if 3 < f < 94 else 0.; solto_ = float(voa[f] >= 0) * np.sin(np.pi * max(0, voa[f])) ** .5 * (1 - ar[f]) * float(f < 60 or fim != 'pancada')
            if 'tronco' in b.ix and b.ix['tronco'] != b.raiz: L[b.ix['tronco']] = rx(26 * ar[f] + (5 if b.quad else 15) * agacha - (8 if b.quad else 14) * solto_ - 12 * arma * (fim == 'pancada') + 16 * suave((f - 71) / 3) * suave((90 - f) / 12)) @ L[b.ix['tronco']]
            for k in b.bracos:
                e = 1 if b.off[k][0] > 0 else -1; q = rx(42 * max(corre, agacha) * (1 - solto_) - 30 * ar[f] - 38 * solto_ * (1.25 if e > 0 else .75)) @ rz(-e * 16 * ar[f] + e * (10 * corre + 34 * solto_))
                if fim == 'pancada' and not b.arma: q = rx(-125 * suave((f - 52) / 10) * suave((74.5 - f) / 4)) @ q
                L[k] = q @ L[k]
            if b.asas:
                me = PROGRAMAS[tp].get('mergulho'); bate = 46 * np.sin(f * .55) * (0 if not me else suave((f - 6) / 6) * suave((me[0] - f) / 5)); fecha = 0 if not me else suave((f - me[0]) / 5) * suave((me[1] - 1 - f) / 4); abre = suave((f - 66) / 5) * suave((86 - f) / 10); fecha = max(fecha, .7 * ar[f]) if not me else fecha
                for k in b.asas: e = 1 if b.off[k][0] > 0 else -1; L[k] = ry(e * (48 * fecha - 14 * abre)) @ rz(e * (bate - 10 * fecha + 22 * abre)) @ L[k]
            on = PROGRAMAS[tp].get('onda')
            if on: A = 27 * suave((f - on[0]) / 6) * suave((on[1] + 6 - f) / 8); [L.__setitem__(k, ry(A * np.sin(f * .42 - b.prof[k] * .95)) @ L[k]) for k in range(b.n) if re.match('cauda|corpo\\d|pescoco|vibora', b.nj[k])]
            # soltos: respondem ao giro do corpo e ao vento da corrida, com atraso por profundidade
            Wr = G @ Rb; w = np.zeros(3)
            if wa is not None: q = quat(wa.T @ Wr); q = -q if q[3] < 0 else q; w = np.degrees(2 * q[:3])
            wa = Wr; hist.append((np.clip(w, -30, 30), Wr.T @ V(vel[f][0], (cur['alto'][min(f + 1, 96)] - cur['alto'][max(f - 1, 0)]) / 2, vel[f][1]) * K))
            for k in np.nonzero(b.solto)[0]:
                dl = min(8, 1 + 2 * max(0, b.prof[k] - 1)); wd, vd = hist[max(0, len(hist) - 1 - dl)]; sv = np.linalg.norm(vd); ven = np.cross(b.dir[k], -vd / max(sv, 1e-6)) * min(1, sv / .4) * 26; alvo = np.clip((-wd * .9 + ven) * b.solto[k], -32, 32) * float(suave(f / 5)); v[k] += (alvo - x[k]) * .16 - v[k] * .5; x[k] += v[k]; L[k] = eul(*x[k]) @ L[k]
            # pernas no ar: estendem na saída, recolhem no meio, buscam o chão na chegada
            W, X = b.fk(L, V(0, 0, 0)); c0 = pivo; r0 = b.Bp[b.raiz] + (b.golpe_y(f) if hasattr(b, 'golpe_y') else 0); W0 = Wr @ L[b.raiz]; X0 = p + V(0, h, 0) + G @ (c0 + Rb @ (r0 - c0)); W, X = np.einsum('ij,njk->nik', W0 @ L[b.raiz].T, W), X0 + (X - X[b.raiz]) @ (W0 @ L[b.raiz].T).T
            solta = np.zeros(b.n, bool)
            for k, P in enumerate(b.pes):
                o = P['o']; con, Pp, ang = 0., None, 0.
                for a, z, q in pe[k]:
                    q_ = 1. if a <= f <= z else suave((f - a + 3.2) / 3.2) if f < a else suave(1 - (f - z) / 3.6)
                    if q_ > con: con, Pp, ang = q_, q, (28 * suave((f - z + 2) / 3) if z < 92 and tp != 'pesado' else 0)
                # pata solta sobe enquanto o corpo anda: nada se arrasta
                an_, px_ = max((z for a, z, _q in pe[k] if z < f), default=-9), min((a for a, z, _q in pe[k] if a > f), default=120); anda = min(1., max(np.hypot(*vel[f]), abs(giro_[f]) * np.hypot(P['x'], P['z'])) * K / .03); qa_, qb_ = next((q for a, z, q in pe[k] if z == an_), None), next((q for a, z, q in pe[k] if a == px_), None); anda = 1. if qa_ is not None and qb_ is not None and px_ - an_ < 8 and np.linalg.norm(qa_ - qb_) * K > .01 else anda; vao = max(.24 * max(P['L'], .1 * b.H), .045 / K) * min(1., (f - an_) / 1.6, (px_ - f) / 1.6) * anda if con < 1 else 0.
                u = voa[f]; pa = W[b.pai[o]] if not P['cad'] else W[b.pai[P['cad'][0]]]; livre = X[o].copy(); Ol = W[o]
                if P['cad']:
                    c1, c2 = P['cad']; S_ = X[c1]; frente = b.quad and not P['tras']
                    if u >= 0:
                        bal = np.interp(u, [0, .25, .5, .75, 1], [55, 44, 34, 46, 40] if frente else [-52, -40, 34, 26, 12] if b.quad else [-34 if P['x'] > 0 else 22, 10, 36, 24, 8]); al = .96 - .42 * ar[f] - .10 * np.sin(np.pi * u); d = rz((1 if P['x'] > 0 else -1) * (5 + 6 * ar[f])) @ rx(-bal) @ V(0, -1, 0); livre = S_ + pa @ d * al * P['L']; Ol = pa @ rx(-bal * .4 + 40 * np.sin(np.pi * u))
                    elif fim == 'coice' and P['tras'] and 66 < f < 80: q_ = suave((f - 68) / 4) * suave((80 - f) / 5); d = rx(20 * (1 - q_) + 88 * q_) @ V(0, -1, 0); livre = S_ + pa @ d * (.62 + .36 * q_) * P['L']; Ol = pa @ rx(70 * q_)
                    elif fim == 'tombo' and not P['tras'] and 50 < f < 74: d = rx(-46 - 12 * (P['x'] > 0)) @ V(0, -1, 0); livre = S_ + pa @ d * .78 * P['L']; Ol = pa @ rx(-10)
                    Oc = ry(cur['Y'][min(f, 96)]) @ rx(ang) @ b.W0[o]; O = meio(Ol, Oc, con) if con else Ol; T = livre
                    if con: T = livre * (1 - con) + (Pp - O @ P['loc']) * con
                    if con < 1: T = T + V(0, max(0, .004 + vao - (T + O @ P['loc'])[1]), 0)
                    reta = un(b.X0[o] - b.X0[c1]); dob = b.X0[c2] - b.X0[c1]; dob = dob - reta * (reta @ dob); g0 = un(dob) if np.linalg.norm(dob) > .07 * P['L'] else V(0, 0, (np.sign(dob[2]) if abs(dob[2]) > .02 * P['L'] else -1 if b.quad else 1) or 1)      # o joelho dobra para onde já aponta no repouso
                    r1, r2, falta = dois_ossos(S_, T, b.off[c2], b.off[o], pa @ g0, g0); W[c1], W[c2], W[o] = r1, r2, O; X[c2] = S_ + r1 @ b.off[c2]; X[o] = X[c2] + r2 @ b.off[o]; L[c1], L[c2], L[o] = pa.T @ r1, r1.T @ r2, r2.T @ O
                    if con >= 1: ef[k, f] = float(np.linalg.norm(X[o] + O @ P['loc'] - Pp)) / P['L'] * 100
                else:                                        # pé curto, sem joelho: desliza a junta até um limite
                    O = meio(Ol, ry(cur['Y'][f]) @ b.W0[o], con) if con else Ol; T = livre * (1 - con) + ((Pp if Pp is not None else livre) - O @ P['loc']) * con if con else livre.copy(); T = T + V(0, max(0, vao - (T + O @ P['loc'])[1]), 0) if con < 1 else T; d = T - X[o]; m_ = max(.7 * max(P['L'], .1 * b.H), .06 / K); d *= min(1, m_ / max(1e-9, np.linalg.norm(d))); X[o] = X[o] + d; W[o] = O; L[o] = W[b.pai[o]].T @ O; solta[o] = True
                    if con >= 1: ef[k, f] = float(np.linalg.norm(X[o] + O @ P['loc'] - Pp)) / P['L'] * 100
            for k in b.ordem:                                # refaz o que pende das pernas
                a = b.pai[k]
                if a >= 0 and k not in b.pernas and any(j in b.pernas for j in (a,)): X[k] = X[a] + W[a] @ b.off[k]; W[k] = W[a] @ L[k]
            # emenda com a espera
            Lq = G.T @ W[b.raiz]; Xq = G.T @ (X[b.raiz] - p); L[b.raiz] = Lq; tr = {o: W[b.pai[o]].T @ (X[o] - X[b.pai[o]]) for o in np.nonzero(solta)[0]}; we = float(max(suave(1 - f / 2.5), suave((f - 91) / 5)))
            if we: L = np.array([meio(L[k], b.B[k], we) for k in range(b.n)]); Xq = Xq * (1 - we) + b.Bp[b.raiz] * we; tr = {o: t * (1 - we) + b.off[o] * we for o, t in tr.items()}
            Q.append(L.copy()); Pz.append((Xq, tr))
            y = (np.einsum('nj,nkj->nk', Ws, W[Js][:, :, 1, :].transpose(0, 1, 2)[:, :, :].reshape(len(vs), -1, 3) @ np.ones(3)[:, None] if False else np.zeros((len(vs), 4))) if False else None)
            yy = np.zeros(len(vs))
            for c in range(4): j = Js[:, c]; yy += Ws[:, c] * (np.einsum('ni,ni->n', W[j][:, 1, :], vs - b.ref[j]) + X[j][:, 1])
            pes_o = np.array([P['o'] for P in b.pes] or [-1]); q = ~np.isin(ds, pes_o); baixo[f] = min(0, np.percentile(yy[q], .4) if q.any() else 0, 9)
        lim = -.012 * b.H; err = ef.max(1) if len(b.pes) else err; mexeu = False
        if passada < 12:                                      # a pata solta antes (ou toca depois) quando a perna não alcança mais
            for k in range(len(b.pes)):
                novo = []
                for a, z, q in pe[k]:
                    a0_, z0_ = a, z
                    ruim = [f for f in range(int(a), int(min(96, z)) + 1) if ef[k, f] > 2]
                    if ruim:                                 # fica com o maior trecho em que o pé realmente alcança
                        c = [a - 1, *ruim, z + 1]; a, z = max(((c[i] + 1, c[i + 1] - 1) for i in range(len(c) - 1)), key=lambda w: w[1] - w[0])
                    mexeu |= (a, z) != (a0_, z0_)
                    if z - a >= 1: novo.append([a, z, q])
                    else: mexeu = True
                pe[k] = novo
        if passada < 4 and baixo.min() < lim:                # sobe o corpo onde ele entraria no chão, com entrada e saída macias
            d = np.maximum(0, lim * .5 - baixo); d[[0, 96]] = 0; g = np.array([max(d[max(0, i - 2):i + 3]) for i in range(N)]); g = np.convolve(np.pad(g, 2, 'edge'), [.1, .22, .36, .22, .1], 'valid'); g[:3] *= [0, .4, .8]; g[-3:] *= [.8, .4, 0]; lift += g; mexeu = True
        if not mexeu: break
    # nenhum braço, orelha ou arma muda mais de 50 graus num quadro (hélices e rodas ficam livres)
    A = np.array([[quat(m) for m in L] for L in Q])
    for k in range(b.n):
        if k == b.raiz or re.match('rotor|helice|roda|folha|cata|mola', b.nj[k]): continue
        q = A[:, k].copy()
        for i in range(1, N): q[i] = -q[i] if q[i] @ q[i - 1] < 0 else q[i]
        lim_ = 65 if k in b.pernas else 50; mudou = False
        for _ in range(14):
            d = np.degrees(2 * np.arccos(np.clip(np.abs((q[1:] * q[:-1]).sum(1)), 0, 1))); i = np.nonzero(d > lim_)[0]
            if not len(i): break
            m = np.zeros(N); [m.__setitem__(slice(max(1, j - 1), min(N - 1, j + 3)), 1) for j in i]
            if k in b.pernas: m *= np.array([0. if any(a <= f <= z for P, w in zip(b.pes, pe) if k in (P['o'], *(P['cad'] or ())) for a, z, _q in w) else 1. for f in range(N)])      # apoio não se mexe
            s = q.copy(); s[1:-1] = .25 * q[:-2] + .5 * q[1:-1] + .25 * q[2:]; s /= np.linalg.norm(s, axis=1, keepdims=True); q = q * (1 - m[:, None]) + s * m[:, None]; q /= np.linalg.norm(q, axis=1, keepdims=True); mudou = True
        if mudou:
            for i in range(N): Q[i][k] = mat(q[i])
    return Q, Pz, cur, pe, err, baixo, final, sum(z - a + 1 for w in pe for a, z, _ in w) / max(1, quer)

def confere(b, Q, Pz, cur, pe):
    """Refaz os ossos a partir do que vai gravado e mede o deslize de cada apoio (% da perna)."""
    e = 0.; off = b.off.copy(); pior = 0
    for f in range(N):
        b.off = off.copy()
        for o, tr in Pz[f][1].items(): b.off[o] = tr
        W, X = b.fk(Q[f], Pz[f][0]); G = ry(cur['Y'][f]); p = V(cur['pos'][f][0], 0, cur['pos'][f][1])
        for P, w in zip(b.pes, pe):
            for a, z, q in w:
                if a <= f <= z:
                    d = float(np.linalg.norm(p + G @ (X[P['o']] + W[P['o']] @ P['loc']) - q)) / P['L'] * 100
                    if d > e: e, pior = d, f
    b.off = off; return e, pior

def grava_clipe(b, arq, Q, Pz, extras):
    B = bytearray(); G = dict(asset=dict(version='2.0', generator='tecnicas/lote.py'), nodes=[], accessors=[], bufferViews=[], animations=[], buffers=[{}], scenes=[dict(nodes=[b.raiz])], scene=0)
    for k in range(b.n):
        x = dict(name=b.nj[k], translation=[round(float(v), 6) for v in b.off[k]]); f = [c for c in range(b.n) if b.pai[c] == k]
        if f: x['children'] = f
        G['nodes'].append(x)
    def poe(a, tipo, ct=5126, **e):
        while len(B) % 4: B.append(0)
        G['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes)); B.extend(a.tobytes()); G['accessors'].append(dict(bufferView=len(G['bufferViews']) - 1, componentType=ct, count=len(a), type=tipo, **e)); return len(G['accessors']) - 1
    t = (F0 / FPS).astype('<f4'); tt = poe(t, 'SCALAR', min=[0.], max=[float(t[-1])]); sa, ca = [], []
    def canal(o, c, y): sa.append(dict(input=tt, output=y, interpolation='LINEAR')); ca.append(dict(sampler=len(sa) - 1, target=dict(node=int(o), path=c)))
    for k in range(b.n):
        q = np.array([quat(L[k]) for L in Q])
        for i in range(1, N): q[i] = -q[i] if q[i] @ q[i - 1] < 0 else q[i]
        canal(k, 'rotation', poe(np.round(q * 32767).astype('<i2'), 'VEC4', 5122, normalized=True))
    canal(b.raiz, 'translation', poe(np.array([p[0] for p in Pz], '<f4'), 'VEC3'))
    for o in Pz[0][1]: canal(o, 'translation', poe(np.array([p[1][o] for p in Pz], '<f4'), 'VEC3'))
    G['animations'] = [dict(name='tecnica3', samplers=sa, channels=ca, extras=extras)]
    while len(B) % 4: B.append(0)
    G['buffers'][0]['byteLength'] = len(B); j = json.dumps(G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4); open(arq, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B))

def ficha(nome, F):
    m = re.match(r'(\d+)_', nome); n = int(m[1]) if m else 0; f = F.get(n) if n < 502 else None
    return (f[1] if f and f[1] in ESTAGIO else novos_estagios(n) if n else 'crianca'), (f[2] if f else '')
def um(a):
    nome, f, est, elem, so = a
    try:
        b = Mob(nome, f); tp = tipo(b, nome, est); K = ESTAGIO[est] * (1.1 if tp in ('pesado', 'bruto') and est == 'adulto' else 1) / b.H; base = dict(mon=nome, tipo=tp, estagio=est, elemento=elem, pes=len(b.pes), massa=round(b.massa, 2), asa=round(b.env, 1))
        if so: return base
        Q, Pz, cur, pe, err, baixo, final = coreografa(b, tp, K); os.makedirs(os.path.join(AQUI, 'clipes'), exist_ok=True)
        ex = dict(tipo=tp, elemento=elem, fps=FPS, escala=K, raio=RAIO, impacto=IMP / FPS, raiz=[[round(i / FPS, 4), round(float(cur['pos'][i][0]), 4), 0, round(float(cur['pos'][i][1]), 4), round(float(np.radians(cur['Y'][i])), 4)] for i in range(N)], planta=[[round(float(v), 3) for v in q] for q in cur['ponto']])
        grava_clipe(b, os.path.join(AQUI, 'clipes', nome + '.glb'), Q, Pz, ex); longe = float(np.hypot(*cur['pos'].T).max()) * K
        real = confere(b, Q, Pz, cur, pe)
        passo = max(float(np.degrees(2 * np.arccos(np.clip(abs(quat(Q[i][k]) @ quat(Q[i + 1][k])), 0, 1)))) for i in range(N - 1) for k in range(b.n) if k != b.raiz and k not in b.pernas) if b.n > 1 else 0
        return {**base, 'deslize': round(real[0], 1), 'quadro': real[1], 'fundo_cm': round(float(baixo.min()) * K * 100, 1), 'raio_m': round(longe, 2), 'tranco': round(passo), 'erro': ''}
    except Exception as e:
        import traceback; return dict(mon=nome, tipo='?', erro=repr(e)[:80] + ' ' + traceback.format_exc().splitlines()[-3].strip()[:90])
if __name__ == '__main__':
    import multiprocessing as mp, collections, time
    a = sys.argv[1:] or ['elenco']; so = a[0] == 'elenco'; tudo = so or a[0] == 'tudo'; F = fichas(); t = time.time()
    L = [(k, f, *ficha(k, F), so) for k, f in modelos().items() if k != '503_leapardx' and (tudo or any(re.match(rf'{x}(_|$)', k) or x == k for x in a))]
    with mp.Pool(int(a[1]) if tudo and len(a) > 1 else 3) as P: r = P.map(um, L, chunksize=4)
    if tudo:
        with open(os.path.join(AQUI, 'elenco.csv' if so else 'relatorio.csv'), 'w', newline='', encoding='utf8') as h: w = csv.DictWriter(h, list(max(r, key=len)), delimiter=';', extrasaction='ignore'); w.writeheader(); w.writerows(r)
    if tudo and not so:
        arq = {x[0]: os.path.relpath(x[1], os.path.join(AQUI, '..')).replace(os.sep, '/') for x in L}; json.dump([dict(mon=x['mon'], tipo=x['tipo'], elemento=x.get('elemento', ''), arq=arq[x['mon']]) for x in r if not x.get('erro')], open(os.path.join(AQUI, 'visor.json'), 'w'))
    d = collections.defaultdict(list); [d[x['tipo']].append(x) for x in r]; print(len(r), 'mons em', round(time.time() - t), 's')
    if so: [print(f'{k} ({len(v)}):', ' '.join(re.sub(r'_(bebe|crianca|jovem|adulto)$', lambda m: m[0][:2], x['mon']) for x in v)) for k, v in d.items()]
    elif len(r) < 13: [print(x) for x in r]
    else:
        for k, v in d.items(): q = lambda c: [x[c] for x in v if c in x]; print(k, len(v), {c: (round(float(np.median(q(c))), 1), max(q(c), key=abs)) for c in ('deslize', 'fundo_cm', 'raio_m', 'tranco') if q(c)})
    [print('ERRO', x['mon'], x['erro']) for x in r if x.get('erro')]
