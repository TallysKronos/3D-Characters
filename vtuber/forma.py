"""Forma da personagem: sliders de rosto e corpo aplicados sobre o VRM base (o que sai do Blender, fiel ao desenho).
uso: python vtuber/forma.py base.vrm forma.json saida.vrm
Cada slider vai de -100 a 100 (0 = desenho) e e um campo de deslocamento avaliado na posicao ORIGINAL do ponto; os campos se somam. Por isso pele, olhos,
boca, expressoes, cabelo, roupa, ossos e colisores andam juntos, e a previa do editor e igual ao arquivo gerado."""
import json, struct, sys, os
import numpy as np

# id, nome, secao, forca do lado negativo, explicacao
SLIDERS = [
 ('peso', 'Peso', 'Corpo', .55, 'Emagrece ou engorda o corpo inteiro e o rosto'),
 ('barriga', 'Barriga', 'Corpo', .5, ''), ('quadril', 'Quadril', 'Corpo', .6, ''), ('ombros', 'Ombros', 'Corpo', .7, 'Largura dos ombros'),
 ('bracos', 'Braços', 'Corpo', .6, 'Grossura'), ('pernas', 'Pernas', 'Corpo', .6, 'Grossura'), ('cabeca', 'Tamanho da cabeça', 'Corpo', .7, ''),
 ('bochecha', 'Bochecha', 'Rosto', .7, 'Volume entre a boca e a mandíbula'), ('maca', 'Maçã do rosto', 'Rosto', .8, 'Volume abaixo dos olhos'), ('mandibula', 'Mandíbula', 'Rosto', .7, 'Largura'),
 ('queixo', 'Queixo: volume', 'Queixo', .45, 'Mais fino ou mais redondo'), ('queixo_altura', 'Queixo: comprimento', 'Queixo', .8, ''), ('queixo_frente', 'Queixo: para a frente', 'Queixo', 1, ''),
 ('nariz_frente', 'Nariz: projeção', 'Nariz', .7, 'Aparece de perfil'), ('nariz', 'Nariz: tamanho', 'Nariz', .6, ''), ('nariz_altura', 'Nariz: altura', 'Nariz', 1, ''),
 ('boca', 'Boca: tamanho', 'Boca', .6, ''), ('boca_altura', 'Boca: altura', 'Boca', 1, ''), ('boca_frente', 'Boca: projeção', 'Boca', .8, 'Aparece de perfil'),
 ('olhos', 'Olhos: tamanho', 'Olhos', 1, ''), ('olhos_distancia', 'Olhos: distância', 'Olhos', 1, ''), ('olhos_altura', 'Olhos: altura', 'Olhos', 1, ''),
 ('orelhas', 'Orelhas: tamanho', 'Orelhas', .8, '')]
IDS = [s[0] for s in SLIDERS]; NEG = {s[0]: s[3] for s in SLIDERS}
def forca(k, v): v = max(-100., min(100., float(v)))/100; return v if v >= 0 else v*NEG[k]
def d(t): t = np.clip(t, 0, 1); return t*t*(3-2*t)
sino = lambda x, c, l: np.exp(-((x-c)/l)**2)

class Vrm:
    TIPO = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}; COMP = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
    def __init__(s, arq):
        b = open(arq, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; s.g = json.loads(b[20:20+n]); s.b = bytearray(b[28+n:]); g = s.g
        s.V = g['extensions']['VRM']; s.queixo = g['asset']['extras']['queixo']; s.hum = {h['node']: h['bone'] for h in s.V['humanoid']['humanBones']}; s.no = {b: n for n, b in s.hum.items()}
        s.pai = {c: i for i, q in enumerate(g['nodes']) for c in q.get('children', [])}; s.osso = np.zeros((len(g['nodes']), 3))
        for i in range(len(g['nodes'])):
            k = i
            while k is not None: s.osso[i] += g['nodes'][k].get('translation', [0, 0, 0]); k = s.pai.get(k)
        s.juntas = g['skins'][0]['joints']; s.grupo = np.array([s._grupo(j) for j in range(len(g['nodes']))]); s.malhas = []; ini = 0
        for m in g['meshes']:
            a = m['primitives'][0]['attributes']; P = s.ler(a['POSITION']).astype(float); J = np.array(s.juntas)[s.ler(a['JOINTS_0'])]; W = s.ler(a['WEIGHTS_0']); w = np.zeros((len(P), 5))
            for k in range(4): np.add.at(w, (np.arange(len(P)), s.grupo[J[:, k]]), W[:, k])
            s.malhas.append(dict(nome=m['name'], P=P, w=w, attr=a, alvos=[t['POSITION'] for t in m['primitives'][0].get('targets', [])], ini=ini)); ini += len(P)
    def _grupo(s, j):          # 0 tronco, 1 pescoco, 2 cabeca, 3 braco, 4 perna; ossos de cabelo e roupa seguem o osso humano de onde saem
        while j not in s.hum:
            if j not in s.pai: return 0
            j = s.pai[j]
        n = s.hum[j].lower(); return 2 if n == 'head' else 1 if n == 'neck' else 4 if any(q in n for q in ('leg', 'foot', 'toes')) else 3 if n[:4] in ('left', 'righ') and 'shoulder' not in n else 0
    def _vista(s, i): a = s.g['accessors'][i]; return a, np.dtype(s.TIPO[a['componentType']]), s.COMP[a['type']], s.g['bufferViews'][a['bufferView']].get('byteOffset', 0)+a.get('byteOffset', 0)
    def ler(s, i): a, t, k, o = s._vista(i); return np.frombuffer(bytes(s.b[o:o+a['count']*k*t.itemsize]), t).reshape(-1, k)
    def gravar(s, i, x):
        a, t, k, o = s._vista(i); x = np.asarray(x, t).reshape(-1, k); assert len(x) == a['count']; s.b[o:o+x.nbytes] = x.tobytes()
        if 'min' in a: a['min'], a['max'] = x.min(0).tolist(), x.max(0).tolist()
    def salvar(s, arq):
        js = json.dumps(s.g, separators=(',', ':')).encode(); js += b' '*(-len(js) % 4); tmp = arq+'.tmp'
        with open(tmp, 'wb') as f: f.write(struct.pack('<III', 0x46546C67, 2, 28+len(js)+len(s.b))+struct.pack('<II', len(js), 0x4E4F534A)+js+struct.pack('<II', len(s.b), 0x004E4942)+s.b)
        os.replace(tmp, arq)

def campos(v, P, w, ids=IDS):
    """deslocamento em metros de cada slider no valor 100, para os pontos P (metros) com pesos w por grupo -> {id: (n, 3)}"""
    P = np.asarray(P, float); X, Y, Z = P.T; tr, pe, ca, br, pn = w.T; lado = np.sign(X); aX = np.abs(X); R = {}
    u = X*10; x = np.abs(u); y = 1015-(Y-v.queixo)*4000; f = -Z*10       # medidas do desenho: x e f em unidades de 400 px, y em px para baixo
    mp = v.g['asset']['extras'].get('mapa')
    if mp: kx = np.interp(y, *zip(*mp['x'])); u, x = u/kx, x/kx; y = np.interp(y, [q[1] for q in mp['y']], [q[0] for q in mp['y']])       # cabeca de outra forma: procura cada parte onde ela estava na B
    zero = np.zeros(len(P)); osso = lambda n: v.osso[v.no[n]]
    def rosto(dx=zero, dy=zero, df=zero): return np.c_[dx*.1, -np.asarray(dy)/4000, -np.asarray(df)*.1]*ca[:, None]       # dx, df em unidades; dy em px (positivo desce)
    def em_volta(k, cx, cy, cz, n): return np.c_[(X-cx)*k*n[0], (Y-cy)*k*n[1], (Z-cz)*k*n[2]]
    # ---- rosto
    r = {}
    r['bochecha'] = rosto(lado*.072*sino(y, 868, 105)*d((x-.12)/.42)*d((f+.25)/.4)*d((y-660)/130), df=.065*sino(x, .38, .25)*sino(y, 860, 80)*d((y-670)/90)*d((x-.10)/.18)*d(f/.3))
    r['maca'] = rosto(lado*.020*sino(y, 745, 60)*d((x-.35)/.3)*d((f+.1)/.3), df=.055*sino(x, .44, .20)*sino(y, 750, 62)*d((x-.12)/.18)*d(f/.3))
    r['mandibula'] = rosto(lado*.080*sino(y, 905, 95)*d((x-.06)/.36)*d((f+.15)/.35))
    fq = d((f-.36)/.24); r['queixo'] = rosto(u*.55*sino(y, 995, 82)*(1-d((x-.10)/.55))*fq, df=.030*sino(y, 965, 50)*(1-d((x-.1)/.35))*fq)
    fm = d((f-.28)/.36); r['queixo_altura'] = rosto(dy=48*d((y-875)/140)*fm); r['queixo_frente'] = rosto(df=.075*d((y-885)/100)*fm*(1-d((x-.22)/.40)))
    r['nariz_frente'] = rosto(df=.062*sino(x, 0, .085)*np.where(y < 728, sino(y, 728, 48), sino(y, 728, 26))*d((f-.6)/.2))
    n = (1-d((np.hypot(x/.10, (y-738)/42)-.6)/1.2))*d((f-.6)/.2); r['nariz'] = rosto(u*.9*n, (y-738)*.45*n, .022*n); r['nariz_altura'] = rosto(dy=-26*n)
    m = (1-d((np.hypot(x/.24, (y-862)/62)-.8)/.9))*d((f-.45)/.2); r['boca'] = rosto(u*.45*m, (y-855)*.45*m, -.55*d(x/.2)*x*.45*m)       # recua o que abre, para nao estufar a 45 graus
    r['boca_altura'] = rosto(dy=-18*m); r['boca_frente'] = rosto(df=.050*sino(x, 0, .20)*sino(y, 853, 34)*d((f-.5)/.2))
    o = (1-d((np.hypot((x-.46)/.44, (y-600)/105)-.85)/.75))*d(x/.14)*d((f-.05)/.3); r['olhos'] = rosto(lado*(x-.45)*.22*o, (y-605)*.22*o); r['olhos_distancia'] = rosto(lado*.055*o); r['olhos_altura'] = rosto(dy=-22*o)
    e = d((x-.70)/.10)*(1-d((np.hypot((y-660)/130, (f+.03)/.24)-.75)/.6))*(1-d((x-1.)/.35)); r['orelhas'] = rosto(lado*np.minimum(x-.72, .3)*.35*e, (y-690)*.32*e, (f-.02)*.32*e)
    # ---- corpo: o membro engrossa em volta do proprio osso; as funcoes dependem so da posicao, entao a roupa acompanha a pele
    ys = lambda q: np.interp(Y, *zip(*sorted(q))); H, C = osso('hips')[1], osso('leftUpperArm')[1]; zt = np.interp(Y, [H, C], [0, .004])
    def tronco(kx, kz): return np.c_[X*kx, zero, (Z-zt)*kz]
    J = np.array([osso(q) for q in ('leftFoot', 'leftLowerLeg', 'leftUpperLeg')]); px = lado*np.abs(np.interp(Y, J[:, 1], J[:, 0])); pz = np.interp(Y, J[:, 1], J[:, 2])
    kp = ys([(0, .04), (.10, .08), (.20, .22), (.36, .62), (.54, .60), (.72, 1.), (.90, 1.)])
    def perna(k):
        dx = (X-px)*k; dentro = dx*lado < 0; dx = np.where(dentro, dx*np.clip(aX/.055, 0, 1), dx); return np.c_[dx, zero, (Z-pz)*k]        # o lado de dentro nao cruza o meio
    a, q, m_ = (abs(osso('left'+n)[0]) for n in ('UpperArm', 'LowerArm', 'Hand')); kb = np.interp(aX, [a-.03, a+.06, q, m_-.05, m_+.01, m_+.20], [.35, 1., .75, .40, .16, .10]); by, bz = osso('leftUpperArm')[1:]
    def braco(k): return np.c_[zero, (Y-by)*k, (Z-bz)*k]
    soma = lambda t=0, b=0, p=0, g=0: tr[:, None]*t+br[:, None]*b+pn[:, None]*p+pe[:, None]*g
    pan = sino(Y, H+.115, .10)*d(-Z/.06)*(1-.5*np.clip(aX/.20, 0, 1)**2)        # so a frente
    kt = ys([(H-.10, .30), (H, .34), (H+.10, .36), (H+.22, .24), (H+.33, .12), (C+.04, .03)]); pn_, pz_ = osso('neck'), osso('head')
    omb = np.c_[lado*.030, zero, zero]; tro = (d((aX-.03)/.11)*d((Y-(C-.16))/.13))[:, None]
    r['peso'] = soma(tronco(kt*.78, kt*.9)+np.c_[zero, zero, -.026*pan]+.45*omb*tro, braco(.42*kb)+.45*omb, perna(.46*kp), np.c_[X*.20, zero, (Z-pn_[2])*.12]*d((Y-1.25)/.05)[:, None])+.85*r['bochecha']+.55*r['mandibula']+.45*r['queixo']
    r['barriga'] = soma(tronco(.14*sino(Y, H+.09, .10), 0)+np.c_[zero, zero, -.060*pan])
    kq = .26*np.where(Y > H-.02, sino(Y, H-.02, .09), sino(Y, H-.02, .16)); r['quadril'] = soma(tronco(kq, kq*.6), 0, np.c_[X*kq, zero, (Z-pz)*kq*.6])
    r['ombros'] = soma(omb*tro, omb)
    r['bracos'] = soma(0, braco(.45*kb)); r['pernas'] = soma(0, 0, perna(.38*kp))
    r['cabeca'] = em_volta(.16, *pz_, (1, 1, 1))*ca[:, None]
    return {k: r[k] for k in ids}

def ler_forma(arq): return {k: float(x) for k, x in json.load(open(arq, encoding='utf-8'))['valores'].items() if k in NEG and x} if os.path.exists(arq) else {}
def gravar_forma(arq, valores):
    with open(arq, 'w', encoding='utf-8', newline='\n') as f: json.dump(dict(valores={k: round(float(valores.get(k, 0))) for k in IDS}), f, indent=1, ensure_ascii=False); f.write('\n')

def deslocar(v, P, w, valores):
    a = {k: forca(k, x) for k, x in valores.items() if x}; D = np.zeros((len(P), 3))
    if a:
        for k, c in campos(v, P, w, list(a)).items(): D += a[k]*c
    return D

def aplicar(base, valores, saida):
    v = Vrm(base); g = v.g; valores = {k: x for k, x in valores.items() if x}
    for m in v.malhas:
        D = deslocar(v, m['P'], m['w'], valores); v.gravar(m['attr']['POSITION'], m['P']+D)
        for i in m['alvos']:
            M = v.ler(i).astype(float); mexe = np.abs(M).max(1) > 1e-7
            if mexe.any(): M[mexe] += deslocar(v, m['P'][mexe]+M[mexe], m['w'][mexe], valores)-D[mexe]; v.gravar(i, M)
    # ossos: dos humanos, so os bracos andam (ombros e peso); os de cabelo e roupa seguem a malha
    n = len(g['nodes']); w = np.eye(5)[v.grupo]; novo = v.osso+deslocar(v, v.osso, w, valores); hum = np.array([i in v.hum for i in range(n)])
    novo[hum] = v.osso[hum]+((novo-v.osso)*(v.grupo == 3)[:, None])[hum]
    for i in v.juntas: p = v.pai.get(i); g['nodes'][i]['translation'] = (novo[i]-(novo[p] if p is not None else 0)).tolist()
    I = v.ler(g['skins'][0]['inverseBindMatrices']).copy(); I[:, 12:15] = -novo[v.juntas]; v.gravar(g['skins'][0]['inverseBindMatrices'], I)
    sa = v.V['secondaryAnimation']
    for ic, c in enumerate(sa['colliderGroups']):
        presos = [(novo[k], m['hitRadius']) for m in sa['boneGroups'] if ic in m['colliderGroups'] for x in m['bones'] for k in g['nodes'][x]['children']]
        k = c['node']; gr = np.eye(5)[[v.grupo[k]]*2]
        for e in c['colliders']:
            o = e['offset']; p = v.osso[k]+[o['x'], o['y'], -o['z']]; r = e['radius']
            if v.grupo[k] == 0:
                p = p+[0, 0, deslocar(v, [p+[.033, 0, -r]]*2, gr, valores)[0, 2]]        # frente do moletom, sob os cordoes
                for q, hit in presos:        # recua a esfera ate nenhum cordao comecar dentro dela
                    a = q-p; R = r+hit+.0005
                    if np.linalg.norm(a) < R: p = p+[0, 0, a[2]+np.sqrt(R*R-a[0]**2-a[1]**2)]
            else:
                dl, dc = deslocar(v, [p+[r, 0, 0], p], gr, valores); s = 1+.16*forca('cabeca', valores.get('cabeca', 0)) if v.grupo[k] == 2 else 1; p = p+(p-v.osso[k])*(s-1); e['radius'] = float(r*s+max(-.006, .6*(dl[0]-dc[0]-r*(s-1))))
            if g['nodes'][k]['name'].endswith('UpperLeg'):        # coxa fina: a esfera encolhe ate nenhuma fita comecar dentro dela
                for q, hit in presos: e['radius'] = float(min(e['radius'], max(.02, np.linalg.norm(q-p)-hit-.0005)))
            q = p-novo[k]; e['offset'] = dict(x=float(q[0]), y=float(q[1]), z=float(-q[2]))
    g['asset']['extras']['forma'] = valores; v.salvar(saida); return v

if __name__ == '__main__':
    base, forma, saida = sys.argv[1:4]; val = ler_forma(forma); aplicar(base, val, saida); print('FORMA', ', '.join(f'{k} {x:+.0f}' for k, x in val.items()) or 'igual ao desenho')
