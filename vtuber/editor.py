"""Editor de forma: pagina local com previa 3D e sliders. uso: python vtuber/editor.py [kael|bento] [--sem-navegador] [--porta 8137]
Le vtuber/base.vrm, grava vtuber/forma.json e gera vtuber/personagem_b.vrm; com "kael" ou "bento", usa a pasta de mesmo nome (portas 8138 e 8139). So atende este computador (127.0.0.1)."""
import json, os, subprocess, sys, threading, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
import forma as F
QUEM = next((q for q in ('kael', 'bento') if q in sys.argv[1:]), 'b'); NOME, PASTA, BLEND, VRM = (QUEM.capitalize(), os.path.join(RAIZ, QUEM), os.path.join(QUEM, QUEM+'.blend'), QUEM+'.vrm') if QUEM != 'b' else ('Personagem B', AQUI, 'cabeca_v6.blend', 'personagem_b.vrm')
BASE, FORMA, SAIDA = (os.environ.get(e) or os.path.join(PASTA, n) for e, n in (('EDITOR_BASE', 'base.vrm'), ('EDITOR_FORMA', 'forma.json'), ('EDITOR_SAIDA', VRM)))
EXPR = [('', 'Neutra'), ('blink', 'Piscar'), ('a', 'Boca aberta'), ('o', 'Boca em O'), ('joy', 'Alegria'), ('angry', 'Raiva')]

def garantir_base():
    if os.path.exists(BASE): return
    bl = [os.environ.get('BLENDER', '')]+[rf'C:\Program Files\Blender Foundation\Blender {v}\blender.exe' for v in ('5.3', '5.1')]; b = next((x for x in bl if x and os.path.exists(x)), None)
    if not b: sys.exit('Falta o base.vrm e o Blender 5.3 ou 5.1 nao foi encontrado para gera-lo.')
    print('Gerando o modelo base no Blender (so na primeira vez)...')
    subprocess.run([b, '-b', os.path.join(RAIZ, BLEND), '--python-exit-code', '1', '--python', os.path.join(AQUI, 'exportar_vrm.py'), '--', BASE, NOME], check=True, stdout=subprocess.DEVNULL)

garantir_base(); v = F.Vrm(BASE); g = v.g; NV = sum(len(m['P']) for m in v.malhas); P = np.vstack([m['P'] for m in v.malhas]); W = np.vstack([m['w'] for m in v.malhas])
def estatico():
    N, U, A, I, partes, n = [], [], [], [], [], 0
    lado = np.array([0 if v.grupo[i] != 3 else (1 if v.hum.get(i, '').startswith('left') else 2) for i in range(len(g['nodes']))])
    for m, gm in zip(v.malhas, g['meshes']):
        a = m['attr']; N.append(v.ler(a['NORMAL'])); U.append(v.ler(a['TEXCOORD_0'])); J = np.array(v.juntas)[v.ler(a['JOINTS_0'])]; w = v.ler(a['WEIGHTS_0']); A.append(np.c_[(w*(lado[J] == 1)).sum(1), (w*(lado[J] == 2)).sum(1)])
        for p in gm['primitives']: i = v.ler(p['indices']).ravel()+m['ini']; partes.append(dict(ini=n, n=len(i), mat=p['material'])); I.append(i); n += len(i)
    solda = np.unique(np.round(P*1e6), axis=0, return_inverse=True)[1].ravel()
    return b''.join(np.asarray(x, t).tobytes() for x, t in ((np.vstack(N), '<f4'), (np.vstack(U), '<f4'), (np.vstack(A), '<f4'), (solda, '<u4'), (np.concatenate(I), '<u4'))), partes, n
EST, PARTES, NI = estatico()
def malha(expr):           # posicoes de repouso (ja com a expressao) e um campo por slider
    Q = P.copy()
    if expr:
        gr = next(q for q in v.V['blendShapeMaster']['blendShapeGroups'] if q['presetName'] == expr); m = v.malhas[0]
        for b in gr['binds']: Q[:len(m['P'])] += v.ler(m['alvos'][b['index']])*b['weight']/100
    C = F.campos(v, Q, W); return b''.join(np.asarray(x, '<f4').tobytes() for x in [Q]+[C[k] for k in F.IDS])
def meta():
    om = [v.no['leftUpperArm'], v.no['rightUpperArm']]; C = F.campos(v, v.osso[om], np.eye(5)[[3, 3]])
    return dict(sliders=[dict(id=a, nome=b, secao=c, neg=d, dica=e) for a, b, c, d, e in F.SLIDERS], valores=F.ler_forma(FORMA), nv=NV, ni=NI, partes=PARTES, expressoes=EXPR, texturas=len(g['textures']),
        pivos=v.osso[om].tolist(), pivos_d={k: C[k].tolist() for k in F.IDS}, cabeca=v.osso[v.no['head']].tolist(), altura=float(P[:, 1].max()),
        materiais=[dict(nome=p['name'], f=p['floatProperties'], v=p['vectorProperties'], t=p['textureProperties']) for p in v.V['materialProperties']])
def salvar(valores):
    val = {k: max(-100, min(100, round(float(x)))) for k, x in valores.items() if k in F.NEG}; F.aplicar(BASE, {k: x for k, x in val.items() if x}, SAIDA); F.gravar_forma(FORMA, val)
    r = subprocess.run([sys.executable, os.path.join(AQUI, 'validar_vrm.py'), SAIDA], capture_output=True, text=True, encoding='utf-8', errors='replace', env={**os.environ, 'PYTHONIOENCODING': 'utf-8'})
    return dict(ok=r.returncode == 0, resumo=(r.stdout.strip().splitlines() or [r.stderr[-300:]])[-1], arquivo=os.path.basename(SAIDA))

TRAVA = threading.Lock()
class Pedido(BaseHTTPRequestHandler):
    def log_message(s, *a): pass
    def local(s): return s.headers.get('Host') in (f'127.0.0.1:{PORTA}', f'localhost:{PORTA}')
    def manda(s, b, tipo='application/octet-stream', cod=200):
        if isinstance(b, (dict, list)): b, tipo = json.dumps(b, ensure_ascii=False).encode(), 'application/json; charset=utf-8'
        s.send_response(cod); s.send_header('Content-Type', tipo); s.send_header('Content-Length', str(len(b))); s.send_header('Cache-Control', 'no-store'); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        if not s.local(): return s.manda(dict(erro='so local'), cod=403)
        u = urlparse(s.path); c = u.path
        if c == '/': return s.manda(open(os.path.join(AQUI, 'editor.html'), 'rb').read().replace(b'Editor da personagem', f'Editor: {NOME}'.encode()), 'text/html; charset=utf-8')
        if c == '/meta': return s.manda(meta())
        if c == '/estatico': return s.manda(EST)
        if c == '/malha':
            e = parse_qs(u.query).get('expr', [''])[0]; return s.manda(malha(e)) if e in dict(EXPR) else s.manda(dict(erro='expressao'), cod=400)
        if c.startswith('/textura/') and c[9:].isdigit() and int(c[9:]) < len(g['textures']):
            i = g['images'][g['textures'][int(c[9:])]['source']]; b = g['bufferViews'][i['bufferView']]; o = b.get('byteOffset', 0); return s.manda(bytes(v.b[o:o+b['byteLength']]), 'image/png')
        s.manda(dict(erro='nao existe'), cod=404)
    def do_POST(s):
        if not s.local() or s.headers.get('Origin') not in (f'http://127.0.0.1:{PORTA}', f'http://localhost:{PORTA}') or s.path != '/salvar': return s.manda(dict(erro='recusado'), cod=403)
        try:
            with TRAVA: r = salvar(json.loads(s.rfile.read(min(100000, int(s.headers.get('Content-Length', 0)))))['valores'])
            s.manda(r)
        except Exception as e: s.manda(dict(ok=False, resumo=f'{type(e).__name__}: {e}'), cod=500)

if __name__ == '__main__':
    PORTA = int(sys.argv[sys.argv.index('--porta')+1]) if '--porta' in sys.argv else dict(kael=8138, bento=8139).get(QUEM, 8137); end = f'http://127.0.0.1:{PORTA}/'
    try: srv = ThreadingHTTPServer(('127.0.0.1', PORTA), Pedido)
    except OSError: print('O editor ja parece estar aberto em', end); '--sem-navegador' in sys.argv or webbrowser.open(end); sys.exit()
    print('Editor aberto em', end, '\nDeixe esta janela aberta enquanto usa. Para fechar: Ctrl+C.', flush=True)
    if '--sem-navegador' not in sys.argv: threading.Timer(.5, webbrowser.open, [end]).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
