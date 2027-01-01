"""Leva espera, andar, ataque, dano, vitoria e queda aprovados para dentro dos modelos do jogo. So entra em quem tem a MESMA malha e o mesmo esqueleto;
versao propria do jogo fica como esta, e os outros clipes (corrida, montado, carinho...) nao mudam. Nunca copie o .glb inteiro por cima. De dentro de mascotes/:
    python ferramentas/leva_ao_jogo.py <public/3d do jogo> <pasta de saida> <pasta com os modelos cheios *_coreo.glb> <comparacao.json>"""
import sys, tempfile, shutil
from passe import *
from enxuga import enxuga
SEIS = ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda')
def junta(z):
    n, m, jogo, saida, cheios = z
    try:
        g, B, A = le(os.path.join(jogo, n + '.glb')); h, _, D = le(os.path.join(cheios, m + '_coreo.glb')); g = json.loads(json.dumps(g)); N = bytearray(B[:g['buffers'][0]['byteLength']]); onde = {x['name']: i for i, x in enumerate(g['nodes']) if x.get('name')}; po = {i: onde[x['name']] for i, x in enumerate(h['nodes']) if x.get('name')}; assert all(np.allclose(x.get(k, d), g['nodes'][po[i]].get(k, d), atol=1e-4) for i, x in enumerate(h['nodes']) if i in po for k, d in (('translation', [0, 0, 0]), ('rotation', [0, 0, 0, 1]))), 'esqueleto diferente'; novo = {a['name']: a for a in h['animations']}
        def poe(v, tipo, lim):
            while len(N) % 4: N.append(0)
            v = np.asarray(v, '<f4'); g['bufferViews'].append(dict(buffer=0, byteOffset=len(N), byteLength=v.nbytes)); N.extend(v.tobytes()); a = dict(bufferView=len(g['bufferViews']) - 1, componentType=5126, count=len(v), type=tipo)
            if lim: a['min'], a['max'] = [float(v.min())], [float(v.max())]
            g['accessors'].append(a); return len(g['accessors']) - 1
        for a in g['animations']:
            if a['name'] not in SEIS: continue
            b = novo[a['name']]; vi = {}; S = []
            for s in b['samplers']:
                if s['input'] not in vi: vi[s['input']] = poe(D(s['input']), 'SCALAR', True)
                S.append(dict(input=vi[s['input']], output=poe(D(s['output']), h['accessors'][s['output']]['type'], False), interpolation='LINEAR'))
            a['samplers'], a['channels'] = S, [dict(sampler=k['sampler'], target=dict(k['target'], node=po[k['target']['node']])) for k in b['channels']]
        while len(N) % 4: N.append(0)
        g['buffers'][0]['byteLength'] = len(N); j = json.dumps(g, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4); d = tempfile.mkdtemp(); p = os.path.join(d, n + '.glb')
        with open(p, 'wb') as f: f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(N)) + struct.pack('<I4s', len(j), b'JSON') + j + struct.pack('<I4s', len(N), b'BIN\0') + N)
        r = enxuga(p, saida, SEIS); shutil.rmtree(d); return n, (os.path.getsize(os.path.join(jogo, n + '.glb')), r[1])
    except Exception as e: return n, repr(e)
if __name__ == '__main__':
    jogo, saida, cheios, comp = sys.argv[1:5]; os.makedirs(saida, exist_ok=True); L = [(r['jogo'], r['dex'][0], jogo, saida, cheios) for r in json.load(open(comp)) if r['dex'] and r['dex'][1] == 'malha igual' and not r['mudados']]
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(junta, L, chunksize=4))
    ok = [r[1] for r in R if not isinstance(r[1], str)]; print(len(ok), 'prontos |', round(sum(a for a, _ in ok) / 1e6, 1), '>', round(sum(b for _, b in ok) / 1e6, 1), 'MB | falharam', [r for r in R if isinstance(r[1], str)][:5])
