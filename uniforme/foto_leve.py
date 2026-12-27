"""Os quatro clipes de tirar foto (foto.py) nos tamers de leve/. Roda o motor de leve/animar.py sem altera-lo e acrescenta os clipes a leve/animados/*.glb; os outros clipes ficam byte a byte como estavam.
uso: python foto_leve.py nome [so_base]   -> leve/animados/nome_*.glb (o uniforme e as fantasias). Antes: python camera.py nome mede. Rode de novo sempre que leve/animar.sh refizer os arquivos
nome: kael, kaela, bento, rubi"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, glob, json, contextlib, tempfile
AQ = os.path.dirname(os.path.abspath(__file__)); LE = os.path.join(AQ, '..', 'leve'); sys.path[:0] = [AQ, os.path.join(LE, 'acessorios')]
import balanco as B
FOTO = ('foto_levar', 'foto_mirar', 'foto_clicar', 'foto_baixar')
def clipes(vrm, n):                                      # o comeco do motor, os gestos e a escrita, num arquivo temporario
    s = open(f'{LE}/animar.py', encoding='utf8').read(); c = '# ---------- escrita: trilhas'; i = s.index('# -- escalar e rolar'); f = s.index("sen = pele(*resolve(s1)[:2]); print('LEAN'"); s = s[:i]+f"CLIPES = {{}}\nCAMJ = {f'{AQ}/_dados/{n}_camera.json'!r}\n"+open(f'{AQ}/foto.py', encoding='utf8').read()+'\n'+s[s.index(c):f]
    sai = os.path.join(tempfile.mkdtemp(), 'f.glb'); av = sys.argv; sys.argv = ['animar.py', vrm, sai]
    try: exec(compile(s, 'leve/animar.py', 'exec'), dict(__name__='motor', __file__=os.path.abspath(f'{LE}/animar.py')))
    finally: sys.argv = av
    return B.abre(sai)
def limpa(G, Bi):                                        # tira os clipes de foto de uma rodada anterior: estao sempre no fim do arquivo
    ve = [a for a in G['animations'] if a['name'] in FOTO]
    if ve:
        i = min(s[k] for a in ve for s in a['samplers'] for k in ('input', 'output')); v = G['accessors'][i]['bufferView']; del Bi[G['bufferViews'][v]['byteOffset']:]; del G['accessors'][i:]; del G['bufferViews'][v:]; G['animations'] = [a for a in G['animations'] if a['name'] not in FOTO]
def junta(arq, g, b, so=FOTO):                           # leva os clipes de (g, b) para o fim de arq, copiando os dados como estao
    G, Bi = B.abre(arq); assert [x.get('name') for x in g['nodes']] == [x.get('name') for x in G['nodes']], arq; limpa(G, Bi); ja = {}
    def leva(i):
        if i not in ja:
            a = dict(g['accessors'][i]); v = g['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0)
            while len(Bi) % 4: Bi.append(0)
            G['bufferViews'].append(dict(buffer=0, byteOffset=len(Bi), byteLength=v['byteLength'])); Bi.extend(b[o:o+v['byteLength']]); a['bufferView'] = len(G['bufferViews'])-1; G['accessors'].append(a); ja[i] = len(G['accessors'])-1
        return ja[i]
    for a in g['animations']:
        if a['name'] in so: [s.update(input=leva(s['input']), output=leva(s['output'])) for s in a['samplers']]; G['animations'].append(a)
    B.fecha(arq, G, Bi); print(os.path.basename(arq), len(G['animations']), 'clipes')
if __name__ == '__main__':
    n = sys.argv[1]
    for v in sorted(glob.glob(f'{LE}/{n}_*.vrm')):
        q = os.path.basename(v)[:-4]; a = f'{LE}/animados/{q}.glb'
        if os.path.exists(a) and ('so_base' not in sys.argv or q == f'{n}_leve'): junta(a, *clipes(v, n))
