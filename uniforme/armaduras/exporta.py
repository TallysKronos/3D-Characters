"""Exporta as armaduras: python exporta.py set nome [base]   (base = refaz tambem o tamer dividido; so precisa se o uniforme ou os clipes mudarem)
 saida/base/<nome>.glb            tamer animado com o uniforme dividido em malhas que o jogo esconde: Casaco, Bolsa, Punhos, Calca, Maos, Botas, Cabelo e Rosto
 saida/<set>/<nome>/<peca>.glb    uma peca, com o mesmo esqueleto e os mesmos nomes de ossos, sem clipes; extras.esconde diz quais malhas do tamer somem
 veste(nome, pecas, saida)        junta tamer e pecas num arquivo so, para conferir em movimento (pecas = ['brasalvor/luvas', ...] ou o caminho de um .glb)"""
import sys, io, json, struct, importlib, pickle, numpy as np
from forja import *; import vrm; from PIL import Image
PARTES = dict(Casaco=('casaco', 'forro', 'manga', 'cinto', 'pelo', 'faixa', 'dragona', 'insignia', 'puxador', 'aro', 'lente', 'tira'), Bolsa=('bolsa', 'aba', 'botaob'), Punhos=('punho',), Calca=('bacia', 'perna', 'joelheira'), Maos=('mao',), Botas=('bota', 'sola'))
ESCONDE = dict(capacete=['Cabelo'], peitoral=['Casaco', 'Punhos', 'Bolsa'], calca=['Calca', 'Bolsa'], luvas=['Maos', 'Punhos'], botas=['Botas']); TAMTEX = dict(peitoral=1024)
def le(f): b = open(f, 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20+L]), bytearray(b[28+L:])
def abre(f): g = vrm.Glb(); g.G, g.B = le(f); return g
CT = {5121: ('u1', 1), 5123: ('<u2', 2), 5125: ('<u4', 4), 5126: ('<f4', 4)}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def dado(g, i): a = g.G['accessors'][i]; v = g.G['bufferViews'][a['bufferView']]; t, z = CT[a['componentType']]; n = NC[a['type']]; x = np.frombuffer(bytes(g.B[v.get('byteOffset', 0)+a.get('byteOffset', 0):][:a['count']*n*z]), t); return x.reshape(-1, n) if n > 1 else x
def textura(n):
    """o uniforme pintado de novo sem a sombra do casaco na calca: com o peitoral no lugar do casaco, ela parecia um short por cima"""
    import inspect, pintar, cabelo; D = medidas.TODOS[n]; c = corpo.Corpo(D); k = cabeca.Cabeca(c); cabelo.Cabelo(k); m = montagem.monta(c.pecas); f = inspect.getsource(pintar.Pintor.p_perna); a = "T.tinta(C['calca_s'], T.y-hem-6-14*(1-np.clip(abs(T.x)/w, 0, 1))**.8*1.4); T.tinta(C['calca_s'], np.maximum((.55-T.n[:, 0])*16, T.y-hem-46+(.95-np.clip(T.n[:, 0], 0, 1))*60));"; assert a in f
    e = dict(vars(pintar)); exec(('class X:\n'+f.replace(a, "T.tinta(C['calca_s'], (.55-T.n[:, 0])*16);")), e); vp, vc = pintar.Pintor.p_perna, pintar.Pintor.p_calca; pintar.Pintor.p_perna = e['X'].p_perna; pintar.Pintor.p_calca = lambda s, T: (T.tinta(s.C['calca'], T.t*0-9), T.tinta(s.C['calca_s'], (T.n[:, 2]+.45)*14))
    try: return pintar.atlas(m, D, k)[0]['uniforme']
    finally: pintar.Pintor.p_perna, pintar.Pintor.p_calca = vp, vc
def limpa(g):
    """tira do arquivo o que ninguem usa mais (a textura antiga)"""
    G = g.G; us = {}; B = bytearray(); nv = []
    def usa(o, k='bufferView'):
        i = o[k]
        if i not in us:
            while len(B) % 4: B.append(0)
            v = dict(G['bufferViews'][i]); b = v.get('byteOffset', 0); v['byteOffset'] = len(B); B.extend(g.B[b:b+v['byteLength']]); us[i] = len(nv); nv.append(v)
        o[k] = us[i]
    for a in G['accessors']:
        if 'bufferView' in a: usa(a)
        if 'sparse' in a: usa(a['sparse']['indices']); usa(a['sparse']['values'])
    for i in G['images']: usa(i)
    G['bufferViews'] = nv; g.B = B
def base(n):
    """divide a malha Uniforme pelas pecas do casaco, sem copiar vertices: cada parte e um trecho da mesma lista de triangulos"""
    g = abre(f'{UN}/animados/{n}.glb'); G = g.G; m = vrm.constroi(n)[1]['m']; nm = np.array([q[:-2] if q.endswith('_e') else q for q in m['nomes']]); com = (m['C'][m['T']] > 0).all(1); iu = next(i for i, q in enumerate(G['meshes']) if q['name'] == 'Uniforme'); no = next(i for i, q in enumerate(G['nodes']) if q.get('mesh') == iu); pr = G['meshes'][iu]['primitives']; novo = {k: [] for k in PARTES}; vistos = 0
    for p, c in zip(pr, (True, False)):
        k = np.nonzero((m['TM'] == 1) & (com == c))[0]; I = dado(g, p['indices']).reshape(-1, 3); assert len(I) == len(k); a = G['accessors'][p['indices']]; v = G['bufferViews'][a['bufferView']]; d = nm[m['TP'][k]]; o = v.get('byteOffset', 0); pos = 0; z = I.itemsize
        for q, ns in PARTES.items():
            J = I[np.isin(d, ns)]; vistos += len(J)
            if not len(J): continue
            g.B[o+pos:o+pos+J.size*z] = J.tobytes(); G['accessors'].append(dict(bufferView=a['bufferView'], byteOffset=pos, componentType=a['componentType'], count=int(J.size), type='SCALAR')); novo[q].append(dict(p, indices=len(G['accessors'])-1)); pos += J.size*z
    assert vistos == (m['TM'] == 1).sum(), set(nm[m['TP'][m['TM'] == 1]])-{x for v in PARTES.values() for x in v}
    for i, (q, pp) in enumerate(novo.items()):
        if i == 0: G['meshes'][iu] = dict(name=q, primitives=pp); G['nodes'][no]['name'] = q
        else: G['meshes'].append(dict(name=q, primitives=pp)); G['nodes'].append(dict(name=q, mesh=len(G['meshes'])-1, skin=0)); G['scenes'][0]['nodes'].append(len(G['nodes'])-1)
    next(i for i in G['images'] if i['name'].endswith('_uniforme'))['bufferView'] = g.vista(png(textura(n))); limpa(g)
    f = f'{AQ}/saida/base/{n}.glb'; os.makedirs(os.path.dirname(f), exist_ok=True); g.grava(f); return f
def png(a): b = io.BytesIO(); Image.fromarray(a).save(b, 'PNG', optimize=True); return b.getvalue()
def esqueleto(m, extra):
    """nos e pele iguais aos do tamer (a malha fica na pose A e a matriz de ligacao leva para a T, como em vrm.py)"""
    o, pai, A, T, R = vrm.ossos(m); ix = {b: i for i, b in enumerate(o)}; g = vrm.Glb(); G = g.G; G['nodes'] = [dict(name=b, translation=[float(x) for x in (T[b]-T[pai[b]] if pai[b] else T[b])]) for b in o]
    for b in o:
        if pai[b]: G['nodes'][ix[pai[b]]].setdefault('children', []).append(ix[b])
    IB = np.zeros((len(o), 4, 4), '<f4')
    for b, i in ix.items(): Q = np.eye(4); Q[:3, :3] = R[b]; Q[:3, 3] = -R[b]@A[b]; IB[i] = Q.T
    G['skins'] = [dict(joints=list(range(len(o))), skeleton=0, inverseBindMatrices=g.dado(IB, 'MAT4'))]; G.update(images=[], textures=[], materials=[], meshes=[], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], extensionsUsed=['KHR_materials_unlit'], extras=extra); G['scenes'] = [dict(nodes=[0], extras=extra)]; return g, ix
def material(g, nome, tex): G = g.G; G['images'].append(dict(name=nome, mimeType='image/png', bufferView=g.vista(tex))); G['textures'].append(dict(source=len(G['images'])-1, sampler=0)); return len(G['textures'])-1
def mat(g, nome, t): g.G['materials'].append(dict(name=nome, pbrMetallicRoughness=dict(baseColorFactor=[1., 1., 1., 1.], metallicFactor=0., roughnessFactor=.9, baseColorTexture=dict(index=t)), extensions=dict(KHR_materials_unlit={}))); return len(g.G['materials'])-1
def malha(g, ix, nome, m, grupos, mats):
    """grupos: listas de triangulos, um material para cada"""
    V = m['V']@vrm.EIX.T*vrm.K; N = m['N']@vrm.EIX.T; q = np.linalg.norm(N, axis=1, keepdims=True); N = np.where(q > 1e-6, N/np.maximum(q, 1e-6), [0, 1., 0]); JO = np.zeros((len(V), 4), '<u2'); WE = np.zeros((len(V), 4), '<f4'); pr = []
    for i, w in enumerate(m['W']):
        z = sorted(w.items(), key=lambda t: -t[1])[:4]; t = sum(x for _, x in z)
        for k, (b, x) in enumerate(z): JO[i, k] = ix[b]; WE[i, k] = x/t
    for k, mt in zip(grupos, mats):
        if not len(k): continue
        u, inv = np.unique(np.c_[m['T'][k].reshape(-1), np.round(m['TU'][k].reshape(-1, 2), 6)], axis=0, return_inverse=True); vi = u[:, 0].astype(int); uv = np.stack([u[:, 1], 1-u[:, 2]], 1).astype('<f4'); pr.append(dict(attributes=dict(POSITION=g.dado(V[vi].astype('<f4'), 'VEC3', True, 34962), NORMAL=g.dado(N[vi].astype('<f4'), 'VEC3', alvo=34962), TEXCOORD_0=g.dado(uv, 'VEC2', alvo=34962), JOINTS_0=g.dado(JO[vi], 'VEC4', alvo=34962), WEIGHTS_0=g.dado(WE[vi], 'VEC4', alvo=34962)), indices=g.dado(inv.reshape(-1).astype('<u2' if len(u) < 65535 else '<u4'), 'SCALAR', alvo=34963), material=mt))
    G = g.G; G['meshes'].append(dict(name=nome, primitives=pr)); G['nodes'].append(dict(name=nome, mesh=len(G['meshes'])-1, skin=0)); G['scenes'][0]['nodes'].append(len(G['nodes'])-1)
COM_COS = ['noveloz', 'fedim']                            # o cos com laco e uma malha solta: so aparece com estas camisas; com o casaco ou uma armadura ele furaria a saia
MOLDES = {}                                              # calcular o corpo leva 20 s: uma vez por tamer basta
def peca(st, n, q):
    S = __import__('materiais').set_(st, 'liso' in sys.argv); M = MOLDES[n] = MOLDES.get(n) or Molde(n); m = forja(S.PECAS[q](M, P := S.Pinta(M)), M.D, P, {**TAMTEX, **getattr(S, 'TEX', {})}.get(q, 512) if hasattr(S, 'TEX') else 512); d = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); m['J'] = d['J']; ex = dict(set=st, peca=q, corpo=n, esconde=getattr(S, 'ESCONDE', {}).get(q, ESCONDE[q])); g, ix = esqueleto(m, ex); tx = [mat(g, f'{st}_{q}', material(g, f'{st}_{q}', png(m['tex'])))]; cos = np.isin(m['TP'], [i for i, x in enumerate(m['nomes']) if q == 'calca' and x.startswith(getattr(S, 'COS', ('\0',)))]); malha(g, ix, f'{st}_{q}', m, [np.nonzero(~cos)[0]], tx); cos.any() and (ex.update(cos=dict(malha=f'{st}_cos', so_com=COM_COS)), malha(g, ix, f'{st}_cos', m, [np.nonzero(cos)[0]], tx)); nt = len(m['T'])
    if q == 'capacete':                                  # o cabelo do proprio tamer, ja arrumado para este elmo; substitui a malha Cabelo
        d['V'], d['W'] = getattr(S, 'cabelo', getattr(S, 'cabelo_do_elmo', None))(M, d); tp = np.array([d['tipos'][i] for i in d['TP']]); h = np.isin(tp, CABELO); com = (d['C'][d['T']] > 0).all(1); V, T = d['V'], d['T']; N = np.zeros_like(V); f = np.cross(V[T[h][:, 1]]-V[T[h][:, 0]], V[T[h][:, 2]]-V[T[h][:, 0]]); [np.add.at(N, T[h][:, k], f) for k in range(3)]; x = np.linalg.norm(N, axis=1) > 1e-6; d['N'] = np.where((x & ((norma(N)*d['N']).sum(1) > -.2))[:, None], norma(N), d['N']); t = d['tex'][0]; z = t.shape[0]; U = d['TU'][h]*z; mk = np.zeros((z, z), bool)
        for a in U: x0, y0 = a.min(0).astype(int)-4; x1, y1 = a.max(0).astype(int)+5; mk[max(z-y1, 0):z-y0, max(x0, 0):x1] = True
        t = np.where(mk[..., None], t, 40).astype(np.uint8); it = material(g, f'{n}_cabelo', png(t)); malha(g, ix, f'{st}_cabelo', d, [np.nonzero(h & com)[0], np.nonzero(h & ~com)[0]], [mat(g, f'{n}_cabelo', it), mat(g, f'{n}_cabelo_sem_contorno', it)])
    f = f'{AQ}/saida/{st}/{n}/{q}.glb'; os.makedirs(os.path.dirname(f), exist_ok=True); g.grava(f); print(n, q, nt, 'triangulos', os.path.getsize(f)//1024, 'KB')
def veste(n, pecas, sai):
    g = abre(f'{AQ}/saida/base/{n}.glb'); G = g.G; some = set(); J = [G['nodes'][j]['name'] for j in G['skins'][0]['joints']]
    for x in pecas:
        h = abre(x if x.endswith('.glb') else f'{AQ}/saida/{x.split("/")[0]}/{n}/{x.split("/")[1]}.glb'); H = h.G; some |= set(H['extras']['esconde']); assert J == [H['nodes'][j]['name'] for j in H['skins'][0]['joints']]; assert abs(dado(g, G['skins'][0]['inverseBindMatrices'])-dado(h, H['skins'][0]['inverseBindMatrices'])).max() < 1e-5
        while len(g.B) % 4: g.B.append(0)
        o, bv, ac, im, tx, mt, ms = len(g.B), *[len(G[k]) for k in ('bufferViews', 'accessors', 'images', 'textures', 'materials', 'meshes')]; g.B += h.B
        G['bufferViews'] += [dict(v, byteOffset=v['byteOffset']+o) for v in H['bufferViews']]; G['accessors'] += [dict(a, bufferView=a['bufferView']+bv) for a in H['accessors']]; G['images'] += [dict(i, bufferView=i['bufferView']+bv) for i in H['images']]; G['textures'] += [dict(t, source=t['source']+im) for t in H['textures']]
        for q in H['materials']: q['pbrMetallicRoughness']['baseColorTexture']['index'] += tx; G['materials'].append(q)
        for q in H['meshes']:
            for p in q['primitives']: p['attributes'] = {k: v+ac for k, v in p['attributes'].items()}; p['indices'] += ac; p['material'] += mt
            if q['name'].endswith('_cos') and not {f'{c}/peitoral' for c in H['extras']['cos']['so_com']} & set(pecas): continue
            G['meshes'].append(q); G['nodes'].append(dict(name=q['name'], mesh=len(G['meshes'])-1, skin=0)); G['scenes'][0]['nodes'].append(len(G['nodes'])-1)
    for i in list(G['scenes'][0]['nodes']):
        if G['nodes'][i]['name'] in some and 'mesh' in G['nodes'][i]: G['scenes'][0]['nodes'].remove(i); del G['nodes'][i]['mesh'], G['nodes'][i]['skin']
    G.get('extensions', {}).pop('VRM', None); G['extensionsUsed'] = [e for e in G.get('extensionsUsed', []) if e != 'VRM']; os.makedirs(os.path.dirname(sai) or '.', exist_ok=True); g.grava(sai); return sum(G['accessors'][p['indices']]['count']//3 for i in G['scenes'][0]['nodes'] if 'mesh' in G['nodes'][i] for p in G['meshes'][G['nodes'][i]['mesh']]['primitives'])
if __name__ == '__main__':
    st, n = sys.argv[1:3]; ('base' in sys.argv or not os.path.exists(f'{AQ}/saida/base/{n}.glb')) and base(n); [peca(st, n, q) for q in ESCONDE if not [a for a in sys.argv if a.startswith('so=')] or 'so='+q in sys.argv]
    for nome, ps in dict(completo=list(ESCONDE), so_capacete=['capacete'], so_peitoral=['peitoral'], so_calca=['calca'], so_luvas=['luvas'], so_botas=['botas'], mix_a=['capacete', 'luvas', 'botas'], mix_b=['peitoral', 'botas'], mix_c=['peitoral', 'luvas'], mix_d=['calca', 'botas'], mix_e=['peitoral', 'calca']).items(): print(n, nome, veste(n, [f'{st}/{q}' for q in ps], f'{AQ}/_prova/{st}_{n}_{nome}.glb'), 'triangulos no total')
