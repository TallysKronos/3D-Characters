"""Refaz na capa_dobracula so os clipes de locomocao.py, com o mesmo simulador; os outros ficam como estavam. uso: python loco_capa.py nome   (depois de animar.py nome loco)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')
import sys, tempfile
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, os.path.join(AQ, '..', 'leve', 'acessorios')]
import acessorios as A, balanco as B, animar
def curto(s):
    i = s.index("    for n in ('captura',"); j = s.index('\n', i); s = s[:i]+"    for n in ('pular', 'aterrissar', *VIZ_):"+s[j:]
    for a, b in (("        if n in Q: Qm, vel_", "        if False: Qm, vel_"), ("QO = {n: pn.ossos(x, Q[n]) for n, x in X.items()}", "QO = {n: pn.ossos(x, Q[n]) for n, x in X.items() if n in LOCO_}")): assert s.count(a) == 1, a; s = s.replace(a, b)
    return s.replace("X = {n: alisa(", "LOCO_ = "+repr(animar.LOCO)+"; X = {n: alisa(", 1)
def enxuga(G, Bi):                                       # joga fora os dados que nenhum clipe usa mais
    use = {}; no = bytearray(); ac, bv = [], []
    def leva(i):
        if i not in use:
            a = dict(G['accessors'][i]); v = dict(G['bufferViews'][a['bufferView']]); o = v.get('byteOffset', 0)
            while len(no) % 4: no.append(0)
            v['byteOffset'] = len(no); no.extend(Bi[o:o+v['byteLength']]); bv.append(v); a['bufferView'] = len(bv)-1; ac.append(a); use[i] = len(ac)-1
        return use[i]
    for m in G['meshes']:
        for p in m['primitives']: p['attributes'] = {k: leva(i) for k, i in p['attributes'].items()}; p['indices'] = leva(p['indices']); assert not p.get('targets')
    for s in G['skins']: s['inverseBindMatrices'] = leva(s['inverseBindMatrices'])
    for x in G.get('images', []):                        # a textura vai embutida
        v = dict(G['bufferViews'][x['bufferView']]); o = v.get('byteOffset', 0)
        while len(no) % 4: no.append(0)
        v['byteOffset'] = len(no); no.extend(Bi[o:o+v['byteLength']]); bv.append(v); x['bufferView'] = len(bv)-1
    for a in G['animations']: [s.update(input=leva(s['input']), output=leva(s['output'])) for s in a['samplers']]
    G['accessors'], G['bufferViews'] = ac, bv; return no
def faz(n):
    tmp = os.path.join(tempfile.mkdtemp(), 'capa.glb'); arq = f'{AQ}/acessorios/{n}/capa_dobracula.glb'; c = A.Corpo(n); _, _, f = A.G_.LISTA['capa_dobracula']; pe = c.osso['leftFoot']; c.osso['leftFoot'] = pe-[0, 0, A.BARRA[n]]; p = f(c); c.osso['leftFoot'] = pe; o = A.assenta(p, c); p.grava(tmp, o, dict(tipo='costas')); b = p.base
    A.compile = lambda s, *a: compile(curto(s), *a); A.balanco(n)['balanca'](n, [(M*c.t, *q) for M, *q in p.malhas], lambda S_, T_: b(S_, T_)*c.t, tmp); A.acerta_tempo(n, tmp)
    G, Bi = B.abre(arq); g, b2 = B.abre(tmp); assert [x.get('name') for x in g['nodes']] == [x.get('name') for x in G['nodes']]; antes = [a['name'] for a in G['animations']]; novo = {a['name']: a for a in g['animations']}; ja = {}
    def leva(i):
        if i not in ja:
            a = dict(g['accessors'][i]); v = g['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0)
            while len(Bi) % 4: Bi.append(0)
            G['bufferViews'].append(dict(buffer=0, byteOffset=len(Bi), byteLength=v['byteLength'])); Bi.extend(b2[o:o+v['byteLength']]); a['bufferView'] = len(G['bufferViews'])-1; G['accessors'].append(a); ja[i] = len(G['accessors'])-1
        return ja[i]
    for a in novo.values(): [s.update(input=leva(s['input']), output=leva(s['output'])) for s in a['samplers']]
    G['animations'] = [novo.get(a['name'], a) for a in G['animations']]; assert [a['name'] for a in G['animations']] == antes and set(novo) == set(animar.LOCO); Bi = enxuga(G, Bi); B.fecha(arq, G, Bi); print(n, len(novo), 'clipes refeitos,', len(antes), 'no total', os.path.getsize(arq)//1024, 'KB')
if __name__ == '__main__': faz(sys.argv[1])
