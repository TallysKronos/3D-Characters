"""Os 24 acessorios da colecao (leve/acessorios) nos tres corpos de uniforme. As pecas sao as mesmas, importadas de la sem alterar nada; aqui so muda o corpo em que elas se apoiam.
uso: python acessorios.py nome [filtro] [sem_capa]   -> acessorios/nome/*.glb e saida/nome/nome_chapeu.vrm
A peca nasce num corpo normalizado (cabeca do tamanho das atuais; no robusto, tronco dividido por TRONCO) e volta na escala certa."""
import sys, os, json, struct, math, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); LA = os.path.join(AQ, '..', 'leve', 'acessorios'); sys.path[:0] = [AQ, LA]
import vrm, medidas; from vrm import EIX, K
import oficina, importlib.util
_s = importlib.util.spec_from_file_location('gerar_leve', f'{LA}/gerar.py'); G_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(G_)       # ha um gerar.py aqui tambem
from oficina import v3, un, sen, cos
N = ('masculino', 'feminino', 'robusto'); TRONCO = dict(masculino=1., feminino=1., robusto=1.26)
PELO = ('pelo', 'faixa', 'aro', 'lente', 'tira')         # gola de pelo e oculos: alca e cachecol se apoiam no casaco, por fora deles
BARRA = dict(masculino=.62, feminino=.50, robusto=1.40)  # quanto a capa desce alem da conta de leve/: pendurada nestes ombros ela sobe; assim a barra fica a uns 15 cm do chao, como no Kael
BOLSA = ('bolsa', 'aba', 'botao')                       # a bolsa do cinto nao conta como corpo: senao a faixa e a capa a contornam
def cabeca(n): D = medidas.TODOS[n]; z0 = (D['sola']-D['olho']['c'][1])*K*10; return z0
def norma(n, P, tipos):                                  # escala e recuo da cabeca, medidos contra a do Kael: queixo 1,43 abaixo do olho, testa em y = -1,07
    z0 = cabeca(n); q = P[tipos == 'pele']-[0, 0, z0]; q = q[abs(q[:, 0]) < .5]; quei = (medidas.TODOS[n]['rosto'][8][0]-medidas.TODOS[n]['olho']['c'][1])*K*10
    k = quei/1.43 if .85 < quei/1.43 < 1.1 else .96; f = q[(q[:, 2] > .25) & (q[:, 2] < .9)]; return k, float(f[:, 1].min()+1.07*k), z0
de = lambda p: np.stack([-p[..., 0], p[..., 2], p[..., 1]], -1)*10.
LIM = ((.45, 1.36), (.66, 1.29), (.95, 1.35), (1.35, 1.28), (1.70, 1.02), (1.95, .62), (2.05, .3))       # por dentro da menor copa: (altura, raio)
def acomoda(n):                                          # cabelo sob o chapeu: o que passa da copa e recolhido para dentro dela; a franja e a nuca ficam
    def f(m):
        tp = np.array([m['tipos'][i] for i in m['TP']]); V = m['V']; D = medidas.TODOS[n]; dono = np.full(len(V), '', dtype='<U12')
        for q in set(tp): dono[np.unique(m['T'][(tp == q) & (m['TM'] == 0)])] = q
        P = np.stack([V[:, 0], V[:, 1], V[:, 2]], -1)*K*10; k, dy, z0 = norma(n, P, dono); h = np.isin(dono, ('cabelo', 'escuro', 'cacho', 'lisa', 'trevo')); q = (P-[0, dy, z0])/k; top = q[h, 2].max(); z = q[:, 2].copy(); alto = max(top, 1.95); z = np.where(z > .8, .8+(z-.8)*(1.95-.8)/(alto-.8), z)
        w = np.clip((q[:, 2]-.10)/.42, 0, 1); w = w*w*(3-2*w); e = q[:, :2]-[0, .06]; r = np.linalg.norm(e, axis=1); L = np.interp(z, *zip(*LIM)); r2 = r-w*np.maximum(r-L, 0)-.0*r; c = q.copy(); c[:, :2] = [0, .06]+e*(r2/np.maximum(r, 1e-6))[:, None]; c[:, 2] = z
        if n == 'masculino':                             # o topete dele sobe; sob o chapeu a franja desce um pouco, para a testa nao parecer raspada
            f = np.clip((-q[:, 1]-.35)/.35, 0, 1)*np.clip((1.45-q[:, 2])/.35, 0, 1)*np.clip((q[:, 2]-.45)/.15, 0, 1)*np.isin(dono, ('cabelo', 'lisa')); c[:, 2] -= .30*f; c[:, 1] -= .05*f
        P2 = c*k+[0, dy, z0]; m['V'] = np.where(h[:, None], P2/(K*10), V)
        for v in np.nonzero(h & (q[:, 2] > .45))[0]: m['W'][v] = {'Head': 1.}           # sob a copa o cabelo nao balanca
    return f
class Corpo(oficina.Corpo):                              # as mesmas consultas (raio, volta, sobe), sobre a nossa malha na pose T
    def __init__(s, n, chapeu=False):
        s.nome = n; _, a = vrm.constroi(n, True, False, acomoda(n) if chapeu else None); m = a['m']; P = de(a['V']); tp = np.array([m['tipos'][i] for i in m['TP']]); T = P[m['T']]; dono = np.full(len(P), '', dtype='<U12')
        for q in set(tp): dono[np.unique(m['T'][(tp == q) & (m['TM'] == 0)])] = q
        s.k, s.dy, z0 = norma(n, P, dono); s.t = TRONCO[n]; s.z0 = 0.; uni = m['TM'] == 1; s.corpo = T[uni & ~np.isin(tp, BOLSA+('forro',))]/s.t; s.bolsa = T[uni & np.isin(tp, BOLSA)]/s.t; s.liso = T[uni & ~np.isin(tp, BOLSA+PELO+('forro',))]/s.t; s.cab = (T[~uni]-[0, s.dy, z0])/s.k; s.oc = v3(0, s.dy, z0)
        s.osso = {b[0].lower()+b[1:]: de(p)/s.t for b, p in a['T'].items()}
def caminho_alca(c, g, x):                               # alca que acompanha o ombro ponto a ponto: o casaco tem dragona, bolso e ombreira, e a conta de leve/ passava por dentro
    zo, za = c.osso['leftUpperArm'][2], c.osso['chest'][2]+.55; T = c.corpo[np.abs(c.corpo[:, :, 0]).max(1) < 2.6]; yc, zc = .08, min(zo-.55, za+.45); pts = []
    for a in range(-10, 191, 14): d = v3(0, cos(a), sen(a)); r = max(c.raio((g*(x+q), yc, zc), d, T) for q in (-.12, -.04, .04, .12)); pts.append((r, d))
    R = np.array([r for r, _ in pts]); R = np.maximum(R, np.convolve(np.r_[R[0], R, R[-1]], [.5, 0, .5], 'valid')); cam = [v3(g*x, yc, zc)+d*(r+.07) for r, (_, d) in zip(R, pts)]; f = cam[-1]
    volta = [c.volta(f[2]+(za-.45-f[2])*k/6, g*w, .09, 2.3) for k, w in enumerate((44, 62, 80, 98, 118, 140, 158), 0)][1:]; tras = PN.costas(c, zo-1.0, g*x*.75, .07); return [tras]+cam+volta, PN.frente(c, g*x, f[2]+.02, .20, (-.1, 0, .1))
def alca_pano(p, c, cor, linha, x=1.13):                  # a mesma alca, com mais segmentos para dar a volta no ombro
    for g in (1, -1): cam, q = caminho_alca(c, g, x); p.pano(p.rolo(cam, .15, achata=.45), 4, 24, lambda S, T, X: PN.cinza(p, (np.abs(np.abs(PN.sn(360*S))-.80) < .07) & (T*60 % 1 < .6), linha, cor), (56, 300)); p.bola(q, .13, 'ouro', 6, 2, (1, .5, 1))
import panos as PN, pecas as PC; COLAR = PC.colar; PN.alca_pano = alca_pano
def assenta(p, c):                                       # volta da cabeca (ou do tronco) normalizada para o tamanho real; devolve a origem do osso
    if p.osso == 'head': G_.mexe(p, np.eye(3)*c.k, c.oc)
    else: G_.mexe(p, np.eye(3)*c.t, v3(0, 0, 0))
    return c.osso[p.osso]*c.t
def _troca(n, t, chaves):                                # copia as chaves da malha t (vrm.constroi) para dentro de animados/n.glb, que tem a mesma malha
    b = open(f'{AQ}/animados/{n}.glb', 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; g, B = json.loads(b[20:20+L]), bytearray(b[28+L:])
    def troca(i, j):
        a, c = g['accessors'][i], t.G['accessors'][j]; assert (a['count'], a['componentType']) == (c['count'], c['componentType']); x, y = g['bufferViews'][a['bufferView']], t.G['bufferViews'][c['bufferView']]; o, u = x.get('byteOffset', 0), y.get('byteOffset', 0); B[o:o+x['byteLength']] = t.B[u:u+y['byteLength']]; [a.__setitem__(k, c[k]) for k in ('min', 'max') if k in c]
    for ma, mb in zip(g['meshes'], t.G['meshes']):
        for p, q in zip(ma['primitives'], mb['primitives']): [troca(p['attributes'][k], q['attributes'][k]) for k in chaves]
    return g, B, troca
def _guarda(g, B, f): j = json.dumps(g, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); open(f, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x004E4942)+bytes(B)); return f
def animado_chapeu(n): g, B, _ = _troca(n, vrm.constroi(n, False, False, acomoda(n))[0], ('POSITION', 'NORMAL', 'JOINTS_0', 'WEIGHTS_0')); return _guarda(g, B, f'{AQ}/animados/{n}_chapeu.glb')       # os mesmos 24 clipes, com o cabelo acomodado
def tpose(n):                                            # malha na pose T e os nomes que o simulador da capa procura
    t = vrm.constroi(n, True)[0]; g, B, troca = _troca(n, t, ('POSITION', 'NORMAL')); troca(g['skins'][0]['inverseBindMatrices'], t.G['skins'][0]['inverseBindMatrices'])
    for x in g['nodes']:
        if 'Coat' in x['name'] or x['name'] == 'Bag': x['name'] = 'Roupa_'+x['name']
        if x['name'] == 'Uniforme': x['name'] = 'Roupa'
    import animar; fa = {}
    def meio(i):                                         # andar, correr, pulo e transicoes sao gravados a 60; a capa e a camera contam em 30 quadros por segundo
        if i not in fa:
            a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; k = a['count']; w = dict(SCALAR=1, VEC3=3, VEC4=4)[a['type']]; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); x = np.frombuffer(bytes(B[o:o+4*w*k]), '<f4').reshape(k, w)[::2].tobytes()
            while len(B) % 4: B.append(0)
            g['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=len(x))); B.extend(x); g['accessors'].append(dict(a, bufferView=len(g['bufferViews'])-1, byteOffset=0, count=(k+1)//2)); fa[i] = len(g['accessors'])-1
        return fa[i]
    for a in g['animations']:
        if a['name'] in animar.LOCO: a['channels'] = [c for c in a['channels'] if c['target']['path'] != 'weights']; u = sorted({c['sampler'] for c in a['channels']}); a['samplers'] = [a['samplers'][i] for i in u]; [c.update(sampler=u.index(c['sampler'])) for c in a['channels']]; [s.update(input=meio(s['input']), output=meio(s['output'])) for s in a['samplers'] if g['accessors'][s['input']]['count'] > 1 and g['accessors'][s['output']]['count'] == g['accessors'][s['input']]['count']]
    g['buffers'][0]['byteLength'] = len(B); os.makedirs(f'{AQ}/_dados', exist_ok=True); return _guarda(g, B, f'{AQ}/_dados/{n}_tpose.glb')
CICLOS = ('espera', 'andar', 'correr', 'escalar', 'escalar_parado', 'cair', 'montado', 'montado_andar', 'montado_correr')
PARADO = ('montado', 'carinho_baixo', 'carinho_joelho', 'carinho_joelho_alto')      # sentado ou ajoelhado sem sair do lugar: a capa assenta em vez de se debater na barra do casaco
def alisa(x, Q, ciclo, parado=False, L=None):                                  # tira o tremor do pano no tempo, no espaco do peito: 1,6 quadro nos ciclos, 0,9 nos outros; comeco e fim ficam onde estavam
    F = len(x); z = np.array([(p-q[1])@q[0] for p, q in zip(x, Q)])
    if parado: h = np.array([q[1][1] for q in Q]); m = h < h.min()+.06; w = np.convolve(np.pad(m.astype(float), 6, 'edge'), np.hanning(15)[1:-1]/np.hanning(15).sum(), 'valid'); w = np.where(m, w, w*w); z = z+((.95 if ciclo else .8)*w)[:, None, None, None][:, :, :, 0:1]*(np.median(z[m], 0)-z)
    k = np.arange(-6, 7); g = np.exp(-.5*(k/(1.6 if ciclo else .9))**2); g /= g.sum()
    if ciclo: y = sum(w*z[(np.arange(F)+i) % (F-1)] for i, w in zip(k, g))
    else: e = np.concatenate([2*z[:1]-z[1:7][::-1], z, 2*z[-1:]-z[-7:-1][::-1]]); y = sum(w*e[6+i:6+i+F] for i, w in zip(k, g))
    y = np.array([p@q[0].T+q[1] for p, q in zip(y, Q)])
    if L is not None:                                    # cada trecho volta ao comprimento certo; o que passaria do chao se estende por cima dele
        tras = np.array([q[0]@[0, 0, 1.] for q in Q])*[1, 0, 1]; tras = .12*tras[:, None]/np.maximum(np.linalg.norm(tras, axis=1), .3)[:, None, None]      # rumo estavel no chao: para tras do corpo
        for l in range(L.shape[1]):
            a = y[:, :, l]; d = y[:, :, l+1]-a; d *= (L[:, l]/np.maximum(np.linalg.norm(d, axis=-1), 1e-6))[..., None]; b = a+d; h = np.maximum(b[..., 1], .028)-a[..., 1]; h = np.clip(h, -L[:, l], L[:, l]); ch = d*[1, 0, 1]+tras; n = np.linalg.norm(ch, axis=-1); r = np.sqrt(np.maximum(L[:, l]**2-h**2, 0)); b2 = a+ch*(r/np.maximum(n, 1e-6))[..., None]; b2[..., 1] = a[..., 1]+h; y[:, :, l+1] = np.where((b[..., 1] < .028)[..., None], b2, b)
    return y
def balanco(n):                                          # o simulador de leve/, com o nosso arquivo e mais o clipe de corrida, trocados so na memoria
    s = open(f'{LA}/balanco.py', encoding='utf8').read()
    for a, b in (("f'{RA}/../animados/{q}_leve.glb'", repr(tpose(n).replace('\\', '/'))), ("; par = X['espera'][0]\n", "; par = X['espera'][0]\n    X['correr'] = ciclo(Q['correr'], lambda t: np.array([0, 0, min(3.2, an['correr']['extras']['velocidade']*.9)]), X['andar'][0], 6)\n"),
        ('P[1] > C0[1]*.80', 'P[1] > C0[1]*.50'),                          # ajoelhado, a barra do casaco tambem empurra a capa
        ("QO = {n: pn.ossos(x, Q[n])", "X = {n: alisa(x, Q[n], n in CICLOS, n in PARADO, pn.L if n in PARADO and n != 'montado' else None) for n, x in X.items()}; QO = {n: pn.ossos(x, Q[n])")): assert s.count(a) >= 1, a; s = s.replace(a, b, 1)
    import animar; V = {k: v for k, v in animar.VIZ.items() if k not in ('pular', 'aterrissar')}      # transicoes: a capa sai do clipe anterior e chega no seguinte, com o vento da velocidade de cada quadro
    if "for n in ('captura'," in s:
        for a, b in (("'pular', 'aterrissar', 'carinho_baixo'", "'pular', 'aterrissar', *VIZ_, 'carinho_baixo'"), ("        if n == 'pular': va =", "        if n in VIZ_: vt = np.gradient(np.array(an[n]['extras']['avanco']))*FPS; vento = lambda t: np.array([0, 0, min(3.2, .9*np.interp(t*FPS, np.arange(len(vt)), vt))])\n        if n == 'pular': va ="), ("X['cair'][0] if n == 'aterrissar' else par; x =", "X['cair'][0] if n == 'aterrissar' else X[VIZ_[n][0]][0] if n in VIZ_ else par; x ="), ("(X['cair'][0] if n == 'pular' else par)*k", "(X['cair'][0] if n == 'pular' else X[VIZ_[n][1]][0] if n in VIZ_ else par)*k")): assert s.count(a) == 1, a; s = s.replace(a, b)
    d = dict(VIZ_=V, __file__=f'{LA}/balanco.py', __name__='balanco_uniforme', alisa=alisa, CICLOS=CICLOS, PARADO=PARADO); exec(compile(s, 'balanco_uniforme', 'exec'), d); return d
def acerta_tempo(n, arq):                                # a capa toca junto com o tamer: mesma duracao, senao sai de compasso nos ciclos (montado_andar e montado_correr)
    def le(f): b = open(f, 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20+L]), bytearray(b[28+L:])
    t, _ = le(f'{AQ}/animados/{n}.glb'); g, B = le(arq); fim = lambda j, x: max(j['accessors'][q['input']]['max'][0] for q in x['samplers']); D = {x['name']: fim(t, x) for x in t['animations']}
    for x in g['animations']:
        k = D[x['name']]/fim(g, x)
        for i in {q['input'] for q in x['samplers']}: c = g['accessors'][i]; o = g['bufferViews'][c['bufferView']].get('byteOffset', 0)+c.get('byteOffset', 0); v = np.frombuffer(B, '<f4', c['count'], o)*np.float32(k); B[o:o+4*c['count']] = v.astype('<f4').tobytes(); c['max'] = [float(v.max())]
    _guarda(g, B, arq)
def gera(n, filtro='', capa=True):
    c0, c1 = Corpo(n), Corpo(n, True); S = f'{AQ}/acessorios/{n}'; os.makedirs(S, exist_ok=True); r = {}; vrm.constroi(n, True, True, acomoda(n))[0].grava(f'{AQ}/saida/{n}/{n}_chapeu.vrm'); animado_chapeu(n)
    for nome, (tipo, mon, f) in G_.LISTA.items():
        if filtro not in nome or (not capa and 'capa' in nome): continue
        c = c1 if tipo == 'chapeu' and nome != 'orelhas_rabbito' else c0; ex = dict(soulmonster=mon, tipo=tipo, cabelo='chapeu' if c is c1 else 'solto')
        if tipo == 'mascara':
            c.nome = 'kael' if n == 'masculino' else n       # topete alto: o arco da Grifim passa por cima dele, como no Kael
            p = f(c); d = G_.folga(p, c, (0, -1, 0), c.cab); G_.mexe(p, np.eye(3), v3(0, -d, 0)); G_.elastico(p, c, d); o = assenta(p, c); t = p.grava(f'{S}/{nome}.glb', o, ex); r[nome] = (t, round(d, 2))
            p = f(c); a, g = 82, -16; Rz = np.array([[cos(a), -sen(a), 0], [sen(a), cos(a), 0], [0, 0, 1]]); Rx = np.array([[1, 0, 0], [0, cos(g), -sen(g)], [0, sen(g), cos(g)]]); G_.mexe(p, Rz@Rx*.80, v3(0, .10, .78)); d = un(Rz@[0, -1, 0]); e = min(1.2, G_.folga(p, c, d, c.cab, .02)); G_.mexe(p, np.eye(3), d*e); o = assenta(p, c); p.grava(f'{S}/{nome}_lado.glb', o, dict(ex, posicao='lado da cabeca')); r[nome+'_lado'] = (t, round(e, 2))
        else:
            cheio = c.corpo; c.corpo = c.liso if nome in ('mochila_bobim', 'asas_flautrevo', 'cachecol_jarabrasa') else cheio; PC.colar = (lambda c_, z, d, n_=12, incl=.0, yc=.12: COLAR(c_, z, d, n_, .95, yc)) if n == 'masculino' and 'coleira' in nome else COLAR       # a coleira do masculino passa por baixo das lentes
            pe = c.osso['leftFoot']; c.osso['leftFoot'] = pe-[0, 0, BARRA[n]] if 'capa' in nome else pe; p = f(c); c.osso['leftFoot'] = pe; c.corpo = cheio; a = G_.alarga(p, c) if tipo == 'chapeu' and c is c1 else ''; o = assenta(p, c); t = p.grava(f'{S}/{nome}.glb', o, ex); r[nome] = (t, a)
            if hasattr(p, 'malhas'): b = p.base; balanco(n)['balanca'](n, [(M*c.t, *q) for M, *q in p.malhas], lambda S_, T_: b(S_, T_)*c.t, f'{S}/{nome}.glb'); acerta_tempo(n, f'{S}/{nome}.glb')
    return r
if __name__ == '__main__':
    a = [x for x in sys.argv[2:] if x != 'sem_capa']; c = Corpo(sys.argv[1]); print(sys.argv[1], 'cabeca x', round(c.k, 3), 'recuo', round(c.dy, 2), 'tronco x', c.t); print(gera(sys.argv[1], a[0] if a else '', 'sem_capa' not in sys.argv))
