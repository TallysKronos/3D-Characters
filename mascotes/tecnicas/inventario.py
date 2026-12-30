"""Um modelo por forma (o _vivo vence o antigo) e o que o esqueleto dele permite."""
import os, re, glob, json, struct, collections
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FORA = re.compile(r'_(voo|viagem|bolha)$')
def cabecalho(f):
    b = open(f, 'rb').read(200000 + os.path.getsize(f) * 0 + 2000000); n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20 + n])
def modelos():
    d = {}
    for f in sorted(glob.glob(os.path.join(M, '*.glb')) + glob.glob(os.path.join(M, 'dex', '*.glb'))):
        n = os.path.basename(f)[:-4]
        if FORA.search(n): continue
        k = re.sub(r'_vivo$', '', n)
        if k not in d or n.endswith('_vivo'): d[k] = f
    return d
def ossos(f):
    j = cabecalho(f); s = j['skins'][0]['joints'] if j.get('skins') else []; return [j['nodes'][i]['name'] for i in s], j
if __name__ == '__main__':
    d = modelos(); print(len(d)); c = collections.Counter(); fam = collections.defaultdict(list); est = collections.Counter()
    for k, f in d.items():
        o, j = ossos(f); s = set(o); b = {re.sub(r'(_[ED])?$', '', re.sub(r'\d+(?=(_[ED])?$)', '#', x)) for x in s}; c.update(b)
        t = tuple(x for x in ('braco_E', 'mao_E', 'coxa_E', 'pe_E', 'meia_E') if x in s); fam[t].append(k)
        for x in j['animations']: est[x['name']] += 1
    for t, v in sorted(fam.items(), key=lambda q: -len(q[1])): print(len(v), t, v[:6] if len(v) > 20 else v)
    print(c.most_common(110)); print(est.most_common(25))
