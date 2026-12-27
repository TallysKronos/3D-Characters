"""As fantasias de leve/ (vermelha, pirata e ave) nos tres corpos de uniforme. O desenho das pecas e o de leve/look_*.py, lido de la sem alterar nada; aqui so muda o corpo em que elas se apoiam.
uso: python fantasias.py nome [look] [variante]   -> _dados/nome_look_variante.pkl, saida/fantasias/*.png e .vrm. Os clipes saem de anima_fantasias.py
O corpo sem casaco nao existe na prancha: sai do corpo comum (corpo_b.py) nas larguras medidas no uniforme, descontado o tecido. As pecas nascem nas alturas do corpo comum e descem depois para as nossas (assenta)."""
import sys, os, math, json, pickle, struct, types, numpy as np
import vrm, medidas, acessorios as AC; from vrm import EIX, K, AQ
RAIZ = os.path.join(AQ, '..'); LE = f'{RAIZ}/leve'; N = AC.N; LOOKS = dict(vermelho=('capuz', 'mascara'), pirata=('chapeu', 'mascara'), ave=('capuz', 'mascara')); KP = .011
sm = lambda t: (lambda u: u*u*(3-2*u))(min(1, max(0, t))); ler = lambda f: open(f'{RAIZ}/{f}', encoding='utf8').read()
CAB = ('cabelo', 'escuro', 'cacho', 'lisa', 'trevo'); ROUPA = dict(casaco=.13, calca=.07, perna=.07, manga=.11, bota=.17)       # espessura do tecido, em decimos de metro
class Vector(np.ndarray):
    def __new__(c, v): return np.asarray(v, float).view(c)
class KDTree:                                            # o mesmo que mathutils.kdtree, em numpy
    def __init__(s, n): s.p, s.i = [], []
    def insert(s, p, i): s.p.append(np.asarray(p, float)); s.i.append(i)
    def balance(s): s.P = np.array(s.p)
    def find_n(s, p, n): d = np.linalg.norm(s.P-np.asarray(p, float), axis=1); return [(s.P[k], s.i[k], float(d[k])) for k in np.argsort(d)[:n]]
    def find(s, p): return s.find_n(p, 1)[0]
class Medida:
    """tamanho do corpo por baixo do uniforme, no espaco normalizado pela cabeca (o mesmo dos acessorios)"""
    def __init__(s, n):
        _, a = vrm.constroi(n, True); m = a['m']; P = AC.de(a['V']); tp = np.array([m['tipos'][i] for i in m['TP']]); dono = np.full(len(P), '', dtype='<U12')
        for q in set(tp): dono[np.unique(m['T'][(tp == q) & (m['TM'] == 0)])] = q
        s.n, s.a, s.tp = n, a, tp; s.k, s.dy, s.z0 = AC.norma(n, P, dono); s.o = np.array([0, s.dy, s.z0]); q = (P-s.o)/s.k; s.q = q; s.J = {b: (AC.de(p)-s.o)/s.k for b, p in a['T'].items()}; J = s.J; s.dono = dono
        def am(t): T = q[m['T'][tp == t]]; u = np.array([(i/6, j/6) for i in range(7) for j in range(7-i)]); return np.einsum('uk,nkj->nuj', np.c_[1-u.sum(1), u], T).reshape(-1, 3)
        s.am = {t: am(t) for t in ('casaco', 'calca', 'perna', 'manga', 'bota', 'cinto', 'pele', 'sola')}; chao = -s.z0/s.k; pn = s.am['perna']; pn = pn[pn[:, 0] > 0]; cin = s.am['cinto'][:, 2].mean(); vir = s.am['calca'][:, 2].min()
        s.ky = [150, 299, 344, 596, 758, 1010, 1412, 1502]; s.kz = [J['Neck'][2]+149*KP, J['Neck'][2], J['LeftUpperArm'][2], cin, vir, J['LeftLowerLeg'][2], J['LeftFoot'][2], chao]; s.z = lambda y: float(np.interp(y, s.ky, s.kz)) if y < 1502 else chao-(y-1502)*KP
        def corte(t, z, h=.10, lado=False):              # meia largura, frente e costas de uma peca na altura z
            p = s.am[t]; p = p[(abs(p[:, 2]-z) < h) & ((p[:, 0] > .02) if lado else True)]
            if len(p) < 6: return None
            e = ROUPA[t]; return (p[:, 0].min()+e, p[:, 0].max()-e, -(p[:, 1].min()+e), -(p[:, 1].max()-e)) if lado else (abs(p[:, 0]).max()-e, -(p[:, 1].min()+e), -(p[:, 1].max()-e))
        s.tr = [(y, *corte('casaco', s.z(y))) for y in range(400, 600, 20)]+[(y, *corte('calca', s.z(y))) for y in range(620, 759, 18)]; s.tr = np.array(s.tr); s.tr[:, 1:] /= KP; s.tr[:, 1:] = np.array([np.convolve(np.pad(c, 1, 'edge'), [.25, .5, .25], 'valid') for c in s.tr[:, 1:].T]).T
        s.pr = np.array([(y, *(corte('perna', s.z(y), lado=True) or corte('bota', s.z(y), lado=True))) for y in (792, 822, 858, 895, 930, 962, 1010, 1056, 1085, 1118, 1155, 1195, 1235, 1275, 1315, 1350, 1385)]); s.pr[:, 1:] /= KP; s.pr[:, 1:] = np.array([np.convolve(np.pad(c, 1, 'edge'), [.25, .5, .25], 'valid') for c in s.pr[:, 1:].T]).T
        mg = s.am['manga']; mg = mg[mg[:, 0] > 0]; e = ROUPA['manga']; s.xo, s.xc, s.xp = J['LeftUpperArm'][0]/KP, J['LeftLowerArm'][0]/KP, J['LeftHand'][0]/KP; s.az = J['LeftUpperArm'][1]
        XT = lambda a_: float(np.interp(a_, [0, 109, 128, 335, 525, 700], [0, s.xo-19, s.xo, s.xc, s.xp, s.xp+175])); s.XT = XT; br = []
        for a_ in (128, 158, 205, 265, 322, 373, 408): c = mg[abs(mg[:, 0]-XT(a_)*KP) < .12]; br.append((a_, (np.ptp(c[:, 1])+np.ptp(c[:, 2]))/4/KP-e/KP, -(c[:, 1].min()+c[:, 1].max())/2/KP))
        mo = q[np.unique(m['T'][tp == 'mao'])]; mo = mo[(mo[:, 0] > J['LeftHand'][0]-.22) & (mo[:, 0] < J['LeftHand'][0]+.12)]; r = (np.ptp(mo[:, 1])+np.ptp(mo[:, 2]))/4/KP; br += [(470, (br[-1][1]+r)/2*1.0, -(mo[:, 1].min()+mo[:, 1].max())/2/KP), (525, r+.5, -(mo[:, 1].min()+mo[:, 1].max())/2/KP)]; s.br = np.array(br)
        d = J['LeftToes']-J['LeftFoot']; s.giro = math.atan2(d[0], -d[1]); so = s.am['sola']; so = so[so[:, 0] > 0]-J['LeftFoot']; c, g = math.cos(s.giro), math.sin(s.giro); so = np.c_[so[:, 0]*c+so[:, 1]*g, -so[:, 0]*g+so[:, 1]*c]; s.pe = ((so[:, 0].min()+so[:, 0].max())/2/KP+J['LeftFoot'][0]/KP, np.ptp(so[:, 0])/2/KP-9, -(so[:, 1].min()+J['LeftFoot'][1])/KP-13, -(so[:, 1].max()+J['LeftFoot'][1])/KP+10)
        nk = q[(dono == 'pele') & (q[:, 2] < q[dono == 'pele'][:, 2].min()+.12)]; s.pesc = (abs(nk[:, 0]).max()/KP, -nk[:, 1].min()/KP, -nk[:, 1].max()/KP)
TPL = [(286,34,36,-28),(299,42.5,45,-37),(309,58,49,-45),(321,86,54,-55),(336,110,59,-60),(352,112,68,-62),(368,110,78,-62),(384,108,86,-60),(400,107,91,-57),(418,107,92,-53),(438,104,88,-48),(458,97,80,-43),(482,91,74,-39),(508,85,71,-36),(534,81,69,-36),(560,83,69,-40),(586,92,71,-51),(612,105,75,-63),(640,118,78,-73),(668,128,80,-80),(696,136,81,-84),(724,142,82,-83),(754,145.5,80,-75)]
TPE = [(792,9,146,82,-66),(822,14,145.5,79,-61),(858,21,141,74,-56),(895,28,135,68,-51),(930,35,130,61,-46),(962,41,126,55,-42),(1010,47,126,48,-40),(1056,55,133,41,-48),(1085,61,140,37,-54),(1118,64,148,35,-59),(1155,66,151,33,-59),(1195,72,150,30,-54),(1235,80,146,26,-47),(1275,86,141,23,-42),(1315,92,138,20,-37),(1350,94,136,19,-34),(1385,92,139,20,-34)]
MEIA = [(118,40),(133,36),(153,34),(173,31.5),(213,29),(253,28),(293,25.5),(320,25),(345,26.5),(373,27),(400,25.5),(433,22),(473,19),(505,17.5),(525,17)]
def moldador(M):
    """leva um ponto do corpo comum (px) para a largura e a fundura deste corpo; a altura fica a do corpo comum"""
    T, P = np.array(TPL, float), np.array(TPE, float); I = lambda y, A, k: float(np.interp(y, A[:, 0], A[:, k])); w0, f0, b0 = M.pesc; omb = M.xo/128; alto = [(286, w0+2, f0+2, b0-2), (299, w0+7, f0+6, b0-7), (321, 86*omb, None, None), (336, 110*omb, None, None), (384, 108*omb, None, None)]; f4, b4 = M.tr[0, 2], M.tr[0, 3]
    alto = [(y, w, f if f is not None else f0+(f4-f0)*{321: .30, 336: .5, 384: .92}[y], b if b is not None else b0+(b4-b0)*{321: .45, 336: .7, 384: .97}[y]) for y, w, f, b in alto]; R = np.array(alto+[tuple(r) for r in M.tr]); PR = M.pr
    def molda(p):
        x, y, f = p; a = abs(x); s = 1 if x > 0 else -1 if x < 0 else 0; t = sm((a-70)/30)*sm((400-y)/12)*sm((y-292)/20) if a < 330 else 1.; yt = y
        fr, bk = I(y, T, 2), I(y, T, 3); xt = x*I(y, R, 1)/I(y, T, 1); ft = I(y, R, 3)+(f-bk)/(fr-bk)*(I(y, R, 2)-I(y, R, 3))
        if y > 758 and a > 0:
            u = sm((y-758)/34); xi, xo, fr, bk = (I(y, P, k) for k in (1, 2, 3, 4)); Xi, Xo, Fr, Bk = (I(y, PR, k) for k in (1, 2, 3, 4)); xl, fl = s*(Xi+(a-xi)/(xo-xi)*(Xo-Xi)), Bk+(f-bk)/(fr-bk)*(Fr-Bk)
            if y > 1385: q = sm((y-1385)/62); c, hw, F, B = M.pe; xl, fl = xl*(1-q)+q*s*(c+(a-117)*hw/39), fl*(1-q)+q*(B+(f+47)/175*(F-B))
            xt, ft = xt*(1-u)+xl*u, ft*(1-u)+fl*u
        if t > 0: k = np.interp(a, M.br[:, 0], M.br[:, 1])/np.interp(a, *zip(*MEIA)); cf = np.interp(a, M.br[:, 0], M.br[:, 2]); xt, yt, ft = xt*(1-t)+s*M.XT(a)*t, y*(1-t)+(344+(y-344)*k+max(0, np.interp(a, M.br[:, 0], M.br[:, 1])-46)*sm((320-a)/150))*t, ft*(1-t)+(cf+(f+2)*k)*t
        return (xt, yt, ft)
    return molda
def corpo_comum(M):
    """malha do corpo comum ja nas medidas deste corpo, com aneis, pesos e juntas, pela receita de corpo_b.py"""
    g = dict(math=math, np=np, sm=sm, molda=moldador(M), PESCOCO=(1.68, 1.45, 1.80), objs=[None], decs=[], pot=lambda v, e: math.copysign(abs(v)**e, v), I=lambda x, p: float(np.interp(x, [q[0] for q in p], [q[1] for q in p])), LIGA=[]); c = ler('corpo_b.py').split('MALHA, BAIXO')[0]; assert 'n = len(a); [fc(' in c; exec(c.replace('n = len(a); [fc(', 'LIGA.append((list(a), list(b))); n = len(a); [fc('), g); return g
DENSO = (('CT = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]', 'CT = list(range(32))'), ('C7 = [0, 3, 6, 10, 13, 16, 20]', 'C7 = list(range(0, 24, 2))'), ('A8 = [0, 3, 5, 8, 10, 13, 15, 18]', 'A8 = list(range(20))'))       # os corpos novos tem mais malha que os de leve/: a roupa acompanha
def oficina(M, look, var):
    """roda leve/fantasias.py e o look no corpo comum; devolve as pecas e a pintura"""
    g = corpo_comum(M); D = {}; n = M.n; fem = n == 'feminino'; m = M.a['m']; cb = M.dono == 'pele'; CAB0 = M.q[cb]; ic = np.nonzero(cb)[0]; pos = {v: i for i, v in enumerate(ic)}; DC = {}
    for k, d in m['morfs'].items():
        A = np.zeros((len(ic), 3))
        for v, x in d.items():
            if v in pos: A[pos[v]] = np.asarray(x)*K*10/M.k
        DC[k] = A
    e = dict(math=math, np=np, json=json, sm=sm, g=g, D=D, ler=ler, Vector=Vector, KDTree=KDTree, PERS=n, MENINO=not fem, FEM=fem, LOOK=look, VAR=var, LG=g['LIGA'], CAB0=CAB0, DCAB=DC, bpy=None); s = ler('leve/fantasias.py')
    for a, b in (("GRANDE = PERS in ('bento', 'rubi'); DB = dict(bento=.72, rubi=.80).get(PERS, 1.); DP = .6 if GRANDE else 1.", "GRANDE = True; GORDO = PERS == 'robusto'; DB = .72 if GORDO else .9; DP = .6 if GORDO else .85"),): assert s.count(a) == 1, a; s = s.replace(a, b)
    exec(compile(s, 'leve/fantasias.py', 'exec'), e); e['fecha'] = lambda *a, **k: None; suaviza(e); t = ler(f'leve/look_{look}.py').split('# ---------- pecas')[1]
    for a, b in DENSO: t = t.replace(a, b)
    for a, b in AJUSTE.get(look, ()): assert t.count(a) >= 1, a; t = t.replace(a, b)
    exec(compile(t, f'leve/look_{look}.py', 'exec'), e)
    if look != 'vermelho': e['cores'](pele='%02X%02X%02X' % tuple(int(x) for x in cor_mao(m, M.tp == 'mao')[0]))
    e['abre']('Roupa')
    for l in range(2): e['malha']([e['anel'](f'braco{l}', t_, list(range(0, 20, 2)), d) for t_, d in ((430, 0), (485, 0), (525, -1))], 'roxo' if look == 'vermelho' else 'pele')       # pulso: liga a manga a mao
    if look == 'ave' and fem:                             # em leve/ a perna dela vem do corpo; aqui, da mesma oficina: um pedaco de pele e a meia ate a bota
        for l in range(2): AN = [e['anel'](f'perna{l}', y, list(range(0, 24, 2)), d) for y, d in ((800, 0), (930, 0), (932, 3), (1010, 3), (1085, 3), (1155, 3), (1235, 3), (1330, 3))]; e['malha'](AN, ['pele']+['marinho']*6)
    return e
def suaviza(e):
    """mais segmentos nas curvas longas (manga, capuz, cauda, gola): os corpos novos sao mais lisos que os de leve/, e a roupa facetada destoava"""
    from base import curva
    malha, capuz, toro = e['malha'], e['capuz'], e['toro']
    def malha2(an, *a, **k):
        A_ = e['A_']; ini = len(A_['F']); r = malha3(an, *a, **k)
        if len(an[0]) == 32:                             # tampo do ombro quase deitado: a conta de 'fora' de leve/ podia virar a face para dentro
            for q in range(ini, len(A_['F'])):
                P = [A_['V'][i] for i in A_['F'][q]]
                if np.mean(P, 0)[2] > e['pz'](335) and e['nor_'](P)[2] < -.3: A_['F'][q] = A_['F'][q][::-1]
        return r
    def malha3(an, cor, volta=True, painel=None, vira=False, dentro_=None, tom=None, tri=False):
        if len(an) < 4 or an[0] is an[-1] or len({len(a) for a in an}) > 1 or any(i is None for a in an for i in a): return malha(an, cor, volta, painel, vira, dentro_, tom, tri)
        A_ = e['A_']; P = np.array([[A_['V'][i] for i in a] for a in an]); d = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1), 1e-4))]; no, de = [an[0]], []
        for b in range(len(an)-1):
            n = min(3, int((d[b+1]-d[b])/.34)) if not (callable(cor) or painel) or painel else 0
            for q in range(1, n+1):
                t = d[b]+(d[b+1]-d[b])*q/(n+1); u = q/(n+1); X = np.array([[float(curva(d, P[:, k, x])(t)) for x in range(3)] for k in range(P.shape[1])]); w = [None if A_['W'][i] is None else A_['W'][i]*(1-u)+A_['W'][j]*u for i, j in zip(an[b], an[b+1])]; no.append([e['ponto'](p, y) for p, y in zip(X, w)]); de.append(b)
            no.append(an[b+1]); de.append(b)
        c2 = cor if isinstance(cor, str) else (lambda b, k: cor(de[b], k)) if callable(cor) else [cor[b] for b in de]; malha(no, c2, volta, painel, vira, dentro_, (lambda b, k: tom(de[b], k)) if callable(tom) else tom, tri)
    def capuz2(an, *a, **k):
        A = np.array(an, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A[:, [0, 1, 4]], axis=0), axis=1))]; t = np.sort(np.r_[d, [(d[i]+d[i+1])/2 for i in range(1, len(d)-1)]]); B = np.stack([curva(d, A[:, x])(t) for x in range(A.shape[1])], 1); k['cols'] = 24; return capuz([tuple(b) for b in B], *a, **k)
    def toro2(cy, cf, rx, rfr, rtr, tv, th, seg, lados, cor, incl=0., w=None, tom=None):
        if isinstance(seg, int): return toro(cy, cf, rx, rfr, rtr, tv, th, seg*2, lados, cor, incl, w, tom)
        s = [y for i, a in enumerate(seg) for y in (a, (a+(seg[(i+1) % len(seg)]+(360 if i == len(seg)-1 else 0)))/2)]; return toro(cy, cf, rx, rfr, rtr, tv, th, s, lados, (lambda b, k: cor(b//2, k)) if callable(cor) else cor, incl, w, tom)
    e.update(malha=malha2, capuz=capuz2, toro=toro2)
AJUSTE = dict(ave=(('e0 = 40 if GRANDE else 8', 'e0 = 40 if GORDO else 8'),), vermelho=(('((606, 9+rx_*.6', '((606, 15+rx_*.6'), ("forra([sa[0], sa[-1]], 'vesc', np.array([0, 0, pz(MD(700)[0])]))", "forra(sa, 'vesc', np.array([0, 0, pz(MD(700)[0])]), d=.05)")), pirata=(('CS = [4, 7, 10, 13, 16, 19, 22, 25, 28]', 'CS = list(range(4, 29))'), ('fb+d_)', 'fb+d_+(16 if GORDO else 0))'), ('((574, 9), (604, 10), (690, 16), (754, 20))', '((574, 9), (604, 11), (645, 17), (690, 18), (754, 21))'), ("['azul2', 'azul', 'azul'], volta=False", "['azul2', 'azul', 'azul', 'azul'], volta=False"), ('forra([sa[1], sa[-1]]', 'forra(sa[1:]'), ('(.45, 26, (90', '(.45, 38, (90')))       # poucas colunas cortavam a curva do quadril e a calca furava a aba
OSSO = lambda b: b[0].upper()+b[1:]
def assenta(M, V, W):
    """das alturas do corpo comum para as deste corpo: tronco e pernas pela regua, braco inteiro junto com o ombro, pe virado como o nosso"""
    o = V.copy(); bra = np.array([sum(x for b, x in w.items() if any(q in b for q in ('Arm', 'Hand', 'Index', 'Middle', 'Ring', 'Little', 'Thumb'))) for w in W]); cb = np.array([w.get('Head', 0) for w in W]); y = 254-(V[:, 2]+1.05)/KP; za = np.array([M.z(q) for q in y]); zb = V[:, 2]+M.z(344)+1.05+90*KP; z = za*(1-bra)+zb*bra; o[:, 2] = z*(1-cb)+V[:, 2]*cb
    for l, s in (('Left', 1), ('Right', -1)):
        p = np.array([w.get(l+'Foot', 0)+w.get(l+'Toes', 0) for w in W])*np.clip((1440-y)/-60+.0, 0, 1) if False else np.array([w.get(l+'Foot', 0)+w.get(l+'Toes', 0) for w in W]); c0 = M.J[l+'Foot']; a = M.giro*s*p; d = o[:, :2]-c0[:2]; o[:, :2] = c0[:2]+np.stack([d[:, 0]*np.cos(a)-d[:, 1]*np.sin(a), d[:, 0]*np.sin(a)+d[:, 1]*np.cos(a)], 1)
    return o
def bate(T, c, d):                                       # distancia do centro c, no rumo d, ate a peca (triangulos T)
    o = np.full(len(d), np.inf); a, u, v = T[:, 0], T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]
    for i, (p, r) in enumerate(zip(np.broadcast_to(c, d.shape), d)):
        h = np.cross(r, v); q = (u*h).sum(1); q = np.where(abs(q) < 1e-9, 1e-9, q); w = p-a; x = (w*h).sum(1)/q; k = np.cross(w, u); y = (k*r).sum(1)/q; t = (v*k).sum(1)/q; b = (x > -1e-6) & (y > -1e-6) & (x+y < 1+1e-6) & (t > .05)
        if b.any(): o[i] = t[b].min()
    return o
def cabelo_dentro(M, var, e):                            # o que passaria do capuz (ou do chapeu) e recolhido para dentro dele, sem afundar no cranio
    o = e['OBJ_']['Touca_Fantasia']; T = np.array([[o['V'][f[0]], o['V'][f[a]], o['V'][f[a+1]]] for f in o['F'] for a in range(1, len(f)-1)])
    def f(m):
        if var == 'chapeu': AC.acomoda(M.n)(m)
        q = np.stack([m['V'][:, 0], m['V'][:, 1], m['V'][:, 2]], -1)*K*10; q = (q-M.o)/M.k; h = np.isin(M.dono, CAB); pele = M.dono == 'pele'; k = np.nonzero(h | pele)[0]; k = k[~pele[k] | (q[k, 2] > .55)]; z = q[:, 2]
        if var == 'capuz' and M.n == 'masculino': u = np.clip((-q[:, 1]-.35)/.35, 0, 1)*np.clip((1.45-z)/.35, 0, 1)*np.clip((z-.45)/.15, 0, 1)*h; q[:, 2] -= .12*u
        if var == 'chapeu': c = np.stack([0*z[k], 0*z[k]+.05, z[k]], 1); a = q[k]-c
        else: c = np.array([0, .20, .20]); a = q[k]-c
        d = np.linalg.norm(a, axis=1); r = a/np.maximum(d, 1e-6)[:, None]; L = bate(T, c, r)-np.where(pele[k], .10, .05)
        if var == 'capuz': el = 1/np.linalg.norm(r/[1.20, 1.45, 1.24], axis=1); L = np.where(np.isfinite(L), L, np.where(pele[k], np.inf, np.maximum(el, 0)))
        L = np.where((var == 'chapeu') & (z[k] < 1.02), np.where(z[k] < .72, np.inf, L+(1.02-z[k])*.5), L); d2 = np.minimum(d, L)
        if var == 'capuz':                               # o cabelo da frente continua por fora da testa
            P = q[pele]-c; Pd = np.linalg.norm(P, axis=1); Pr = P/Pd[:, None]
            for i, v in enumerate(k):
                if h[v] and q[v, 1] < .1: d2[i] = max(d2[i], min(d[i], Pd[(Pr@r[i]).argmax()]+.05))
        q[k] = c+r*d2[:, None]; m['V'][k] = (q[k]*M.k+M.o)/(K*10)
        for v in np.nonzero(h & ((z > .45) | (var == 'capuz')))[0]: m['W'][v] = {'Head': 1.}
    return f
def monta(n, look, var):
    M = Medida(n); e = oficina(M, look, var); m = M.a['m']; m = {k: (dict(v) if isinstance(v, dict) else v.copy() if isinstance(v, (np.ndarray, list)) else v) for k, v in m.items()}; nome = f'{n}_{look}_{var}'
    m['V'] = m['V'].astype(float); var == 'mascara' or cabelo_dentro(M, var, e)(m)
    luva = look == 'vermelho'; tp = M.tp; mao = tp == 'mao'; fica = (m['TM'] == 0) | mao; PAL = e['PAL']; tx0 = m['tex'][1]
    if 'pele' not in PAL: e['cores'](pele='%02X%02X%02X' % tuple(int(x) for x in cor_mao(m, mao)[0]))
    im = pinta(e, cor_mao(m, mao)[1]); H = im.shape[0]; TU = m['TU'].copy()
    if var != 'mascara':                                 # o alto da testa, sob a aba, ganha a cor do cabelo: nas frestas entre as mechas nao aparece pele
        q = np.nonzero((tp == 'pele') & (M.q[m['T']][:, :, 2].mean(1) > (.64 if n == 'masculino' else .84)))[0]; tc = m['tex'][0]; u = m['TU'][np.isin(tp, ('cabelo',))].mean(1); H0 = tc.shape[0]; px = tc[np.clip(((1-u[:, 1])*H0).astype(int), 0, H0-1), np.clip((u[:, 0]*H0).astype(int), 0, H0-1)].astype(int); c, k = np.unique(px, axis=0, return_counts=True); TU[q] = u[np.abs(px-c[k.argmax()]).sum(1).argmin()]
    V, W, T, U, TP, TM, C = [m['V']], list(m['W']), [m['T'][fica]], [], [], [], [m['C']]; nt = len(m['tipos']); m['tipos'] = list(m['tipos'])+['fantasia', 'mascara']; m['nomes'] = list(m['nomes'])+[look, 'mascara']
    if luva:                                             # luva ate a primeira junta; dali em diante, garra
        dq = np.array([max(w, key=w.get) for w in m['W']]); Nn = np.cross(*(lambda P: (P[:, 1]-P[:, 0], P[:, 2]-P[:, 0]))(M.q[m['T']])); Nn /= np.maximum(np.linalg.norm(Nn, axis=1, keepdims=True), 1e-9)
        for i in np.nonzero(mao)[0]: gar = sum('Distal' in dq[v] or 'Intermediate' in dq[v] for v in m['T'][i]) >= 2; TU[i] = [((PAL['creme' if gar else 'roxo'][0]*64+32)/1024, 1-((1 if Nn[i, 2] < -.45 else 0)*64+32)/1024)]*3
        for l in ('Left', 'Right'):
            for d in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'): b = f'{l}{d}Distal'; A = np.asarray(m['J'][b][1], float); B0 = np.asarray(m['J'][f'{l}{d}Intermediate' if f'{l}{d}Intermediate' in m['J'] else f'{l}{d}Proximal'][1], float); u = vrm.un(A-B0); k = np.nonzero(dq == b)[0]; h = (V[0][k]-A)@u; t = np.clip(h/max(h.max(), 1e-6), 0, 1); ax = A+u*h[:, None]; V[0][k] = ax+(V[0][k]-ax)*(1-.72*t**1.2)[:, None]+u*(t**2*h.max()*.35)[:, None]      # ponta afinada e um pouco mais comprida
    else:                                                # a mao continua com a pintura dela: a faixa vem do atlas do uniforme para o rodape do novo
        u = m['TU'][mao]; y0 = int((1-u[..., 1].max())*1024)-3; y1 = int((1-u[..., 1].min())*1024)+4; alt = y1-y0; assert len(e['PAINEL']) < 3 or y0 >= 0; im[1024-alt:] = tx0[y0:y1]; TU[mao, :, 1] = 1-((1-TU[mao, :, 1])*1024-y0+1024-alt)/1024
    U.append(TU[fica]); TP.append(m['TP'][fica]); TM.append(m['TM'][fica]); base = len(V[0]); J = dict(m['J']); R = M.a['R']; A = M.a['A']; Tt = M.a['T']
    for b in [b for b in J if 'Coat' in b or b in ('Bag', 'ZipperPull', 'Goggles')]: del J[b]
    cad = []
    for c in e['CADEIA']:
        p = np.array(c['pontos'], float); W0 = [{OSSO(c['pai']): 1.}]*len(p); q = assenta(M, p, W0)*M.k+M.o; q = np.stack([-q[:, 0], q[:, 2], q[:, 1]], 1)/10
        for i in range(4): b = f"Roupa_{c['nome']}_{i}"; pa = OSSO(c['pai']) if not i else f"Roupa_{c['nome']}_{i-1}"; J[b] = (pa, EIX.T@q[i]/K); R[b] = np.eye(3); A[b] = Tt[b] = q[i]
        cad.append(f"Roupa_{c['nome']}_0")
    NB = [OSSO(b) for b in e['NB']]; NB = [b.replace('Roupa_', 'Roupa_') for b in NB]; mor = {k: dict(v) for k, v in m['morfs'].items()}
    for nm, o in e['OBJ_'].items():
        P = np.array(o['V'], float); solto = [w is None for w in o['W']]; w_ = []
        for w in o['W']:
            if w is None: w_.append({'Head': 1.}); continue
            i = np.argsort(-w)[:4]; q = {}
            for j in i:
                if w[j] > .004: q[NB[j]] = q.get(NB[j], 0)+float(w[j])
            s = sum(q.values()); w_.append({b: x/s for b, x in q.items()})
        P2 = assenta(M, P, w_); P2 = np.where(np.array(solto)[:, None], P, P2); P2 = P2*M.k+M.o; Q = np.stack([-P2[:, 0], P2[:, 2], P2[:, 1]], 1)/10; X = np.zeros_like(Q)
        for i, (p, w) in enumerate(zip(Q, w_)): B = sum(x*R[b] for b, x in w.items()); t = sum(x*(Tt[b]-R[b]@A[b]) for b, x in w.items()); X[i] = np.linalg.solve(B, p-t)
        X = X@EIX/K; so, mo = np.zeros((len(P), 3)), np.zeros(len(P)); Xl = list(X); Wl = list(w_); Pl = list(P)
        for f in o['F']: k = e['nor_']([o['V'][i] for i in f]); so[f] += k; mo[f] += 1
        rm = {i for i in range(len(mo)) if mo[i] and np.linalg.norm(so[i]) < .12*mo[i]}; t_ = nt+(nm.startswith('Mascara'))
        for f, c in zip(o['F'], o['C']):
            uv = e['uv_de']([o['V'][i] for i in f], c); g = []
            for i in f:
                if i in rm: Xl.append(X[i]); Wl.append(w_[i]); Pl.append(P[i]); i = len(Xl)-1
                g.append(i)
            for a in range(1, len(g)-1): T.append(np.array([[g[0]+base, g[a]+base, g[a+1]+base]])); U.append(np.array([[uv[0], uv[a], uv[a+1]]])); TP.append([t_]); TM.append([1])
        if t_ > nt:                                      # a mascara acompanha a boca: cada ponto copia os quatro pontos de pele mais proximos
            for i, p in enumerate(Pl):
                s = e['solo'](p)[2]
                for k, d in e['DCAB'].items():
                    x = sum(d[j]*y for j, y in s)*M.k/10/K
                    if abs(x).max() > .01: mor.setdefault(k, {})[base+i] = x
        V.append(np.array(Xl)); W += Wl; C.append(np.ones(len(Xl))); base += len(Xl)
    V = np.vstack(V); T = np.vstack(T).astype(int); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; vira = np.linalg.det(np.array([[-1., 0, 0], [0, 0, 1], [0, 1, 0]])) ; Nv = np.zeros_like(V); fn = np.cross(b-a, c-a); fn /= np.maximum(np.linalg.norm(fn, axis=1, keepdims=True), 1e-9)
    for k in range(3): x, y = V[T[:, (k+1) % 3]]-V[T[:, k]], V[T[:, (k+2) % 3]]-V[T[:, k]]; x /= np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-9); y /= np.maximum(np.linalg.norm(y, axis=1, keepdims=True), 1e-9); np.add.at(Nv, T[:, k], fn*np.arccos(np.clip((x*y).sum(1), -1, 1))[:, None])
    Nv /= np.maximum(np.linalg.norm(Nv, axis=1, keepdims=True), 1e-9); Nv[:len(m['N'])] = np.where((np.linalg.norm(V[:len(m['N'])]-M.a['m']['V'], axis=1) < 1e-6)[:, None], m['N'], Nv[:len(m['N'])]); W = [w if all(b in J for b in w) else {b if b in J else 'Hips': x for b, x in w.items()} for w in W]
    from PIL import Image; os.makedirs(f'{AQ}/saida/fantasias', exist_ok=True); png = f'{AQ}/saida/fantasias/{nome}.png'; Image.fromarray(im).save(png, optimize=True); us = np.unique(T); ix = np.full(len(V), -1); ix[us] = np.arange(len(us))       # so os pontos usados
    r = dict(V=V[us], T=ix[T], TU=np.vstack(U), TM=np.concatenate(TM), TP=np.concatenate(TP), N=Nv[us], C=np.concatenate(C)[us], W=[W[i] for i in us], morfs={k: {int(ix[v]): x for v, x in d.items() if ix[v] >= 0} for k, d in mor.items()}, tipos=m['tipos'], nomes=m['nomes'], J=J, png=dict(cabeca=f'{AQ}/saida/{n}/{n}_cabeca.png', uniforme=png), cadeias=cad, titulo=f'{n.capitalize()} {look} {var}')
    pickle.dump(r, open(f'{AQ}/_dados/{nome}.pkl', 'wb')); vrm.constroi(n, True, True, None, r)[0].grava(f'{AQ}/saida/fantasias/{nome}.vrm'); fa = np.isin(r['TP'], (nt, nt+1)); print(nome, 'triangulos', len(T), 'roupa', int(fa.sum()), 'juntas', len(J)); return r
def cor_mao(m, mao): uv = m['TU'][mao].mean(1); px = m['tex'][1][np.clip(((1-uv[:, 1])*1024).astype(int), 0, 1023), np.clip((uv[:, 0]*1024).astype(int), 0, 1023)]; c, k = np.unique(px, axis=0, return_counts=True); return c[np.argsort(-k)[:2]]
def pinta(e, sombra):
    s = ler('leve/fantasias.py'); s = s[s.index('def pinta():'):s.index('def uv_de(')]; s = s.replace('im = im.reshape(TX, s, TX, s, 3).mean((1, 3));', 'return im.reshape(TX, s, TX, s, 3).mean((1, 3));'); exec(s, e); im = np.round(e['pinta']()*255).astype('u1'); i = e['PAL']['pele'][0]; im[64:192, i*64:(i+1)*64] = sombra; return im
if __name__ == '__main__':
    a = sys.argv[1:]
    for l, vs in LOOKS.items():
        for v in vs:
            if (len(a) < 2 or a[1] == l) and (len(a) < 3 or a[2] == v): monta(a[0], l, v)
