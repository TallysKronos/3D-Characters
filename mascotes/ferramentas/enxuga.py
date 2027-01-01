"""Tira do .glb o que nenhum movimento usa e os quadros que uma reta entre os vizinhos ja reproduz. Malha, cores e texturas saem byte a byte iguais. De dentro de mascotes/:
    python ferramentas/enxuga.py <pasta de saida> [arquivo.glb ...]      (sem arquivos: todo o elenco)"""
import sys
from passe import *
GRAU, PASSO = .04, .00012      # erro maximo por osso: graus, e deslocamento em alturas do corpo
def poucos(t, v, erro, lim):
    """Menor conjunto de chaves em que a reta entre elas fica dentro do limite."""
    k = [0]; n = len(t); fim = lambda a, b: b - a < 2 or erro(v[a + 1:b], v[a] + (v[b] - v[a]) * ((t[a + 1:b] - t[a]) / (t[b] - t[a]))[:, None]).max() <= lim
    while k[-1] < n - 1:
        a = k[-1]; b = a + 1; s = 1
        while b < n - 1 and fim(a, min(n - 1, b + s)): b = min(n - 1, b + s); s *= 2
        while s > 1:
            s //= 2
            if b + s <= n - 1 and fim(a, b + s): b += s
        k.append(b)
    return np.array(k)
def angulo(q, r): return np.degrees(4 * np.arcsin(np.clip(np.linalg.norm(q - un(r), axis=1) / 2, 0, 1)))
def enxuga(p, saida, so=None):
    """so = nomes dos clipes a reduzir; os outros ficam com todas as chaves."""
    g, B, A = le(p); g = json.loads(json.dumps(g)); N = bytearray(); bv, ac, visto, de = [], [], {}, {}; pos = [m['attributes']['POSITION'] for h in g['meshes'] for m in h['primitives']]; Y = np.concatenate([A(i)[:, 1] for i in pos]); H = float(np.ptp(Y)) or 1.
    def bloco(b, **x):
        while len(N) % 4: N.append(0)
        bv.append(dict(buffer=0, byteOffset=len(N), byteLength=len(b), **x)); N.extend(b); return len(bv) - 1
    def novo(v, tipo, lim=False):
        v = np.asarray(v, '<f4'); c = (tipo, lim, v.tobytes())
        if c in visto: return visto[c]
        a = dict(bufferView=bloco(v.tobytes()), componentType=5126, count=len(v), type=tipo)
        if lim: a['min'], a['max'] = [float(v.min())], [float(v.max())]
        ac.append(a); visto[c] = len(ac) - 1; return visto[c]
    velho = {}
    def vista(i):
        if i not in velho: v = g['bufferViews'][i]; o = v.get('byteOffset', 0); velho[i] = bloco(B[o:o + v['byteLength']], **{k: x for k, x in v.items() if k not in ('buffer', 'byteOffset', 'byteLength')})
        return velho[i]
    def fica(i):
        if i not in de: a = dict(g['accessors'][i]); assert 'sparse' not in a; a['bufferView'] = vista(a['bufferView']); ac.append(a); de[i] = len(ac) - 1
        return de[i]
    for h in g['meshes']:
        for m in h['primitives']:
            m['attributes'] = {k: fica(i) for k, i in m['attributes'].items()}
            if 'indices' in m: m['indices'] = fica(m['indices'])
            if 'targets' in m: m['targets'] = [{k: fica(i) for k, i in x.items()} for x in m['targets']]
    for s in g.get('skins', []):
        if 'inverseBindMatrices' in s: s['inverseBindMatrices'] = fica(s['inverseBindMatrices'])
    for i in g.get('images', []):
        if 'bufferView' in i: i['bufferView'] = vista(i['bufferView'])
    for a in g['animations']:
        S = []; T = max(float(A(s['input'])[-1, 0]) for s in a['samplers'])
        for c in a['channels']:
            s = a['samplers'][c['sampler']]; t, v = A(s['input'])[:, 0].astype(float), A(s['output']).astype(float); w = c['target']['path']; reta = s.get('interpolation', 'LINEAR') == 'LINEAR'
            if reta and (so is None or a['name'] in so) and len(t) > 2 and w in ('rotation', 'translation'):
                if w == 'rotation': v = liga(un(v))
                k = poucos(t, v, angulo if w == 'rotation' else lambda x, y: np.linalg.norm(x - y, axis=1), GRAU if w == 'rotation' else PASSO * H); t, v = t[k], v[k]
            S.append(dict(input=novo(t, 'SCALAR', True), output=novo(v, g['accessors'][s['output']]['type']), interpolation=s.get('interpolation', 'LINEAR'))); c['sampler'] = len(S) - 1
        a['samplers'] = S
    while len(N) % 4: N.append(0)
    g['accessors'], g['bufferViews'] = ac, bv; g['buffers'] = [dict(byteLength=len(N))]; j = json.dumps(g, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4); d = os.path.join(saida, os.path.basename(p)); open(d, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(N)) + struct.pack('<I4s', len(j), b'JSON') + j + struct.pack('<I4s', len(N), b'BIN\0') + N); return os.path.getsize(p), os.path.getsize(d)
def tenta(z):
    try: return z[0], enxuga(*z)
    except Exception as e: return z[0], repr(e)
if __name__ == '__main__':
    saida = sys.argv[1]; os.makedirs(saida, exist_ok=True); L = sys.argv[2:] or [acha(n) for n in elenco()]
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(tenta, [(p, saida) for p in L], chunksize=6))
    ok = [r[1] for r in R if not isinstance(r[1], str)]; print(len(R), 'arquivos |', round(sum(a for a, _ in ok) / 1e6, 1), '>', round(sum(b for _, b in ok) / 1e6, 1), 'MB | falharam', [r for r in R if isinstance(r[1], str)][:5])
