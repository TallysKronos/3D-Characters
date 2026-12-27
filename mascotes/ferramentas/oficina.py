"""Oficina dos mons com rosto vivo: tudo o que se repete a cada trio. Rode de dentro de mascotes/. NOME = 199_tramadraco_cavaleiro (sem _vivo).

    python ferramentas/oficina.py faltam [quantos]              formas do indice que ainda nao tem 3D
    python ferramentas/oficina.py ficha 203                     copia a ficha para ferramentas/_saida/ficha_203.png
    python ferramentas/oficina.py regua 203 640,10,1500,380 [2] recorta a ficha, amplia e poe grade com os numeros da propria ficha
    python ferramentas/oficina.py gera NOME NOME NOME           gera ate 3 por vez, mostra triangulos e erros, copia para o visor
    python ferramentas/oficina.py carinho NOME NOME NOME        repoe o clipe carinho (gerar de novo apaga) e copia para o visor
    python ferramentas/oficina.py confere NOME NOME NOME        7 animacoes, 10 caras, textura limpa; e se algum original mudou no git
    python ferramentas/oficina.py visor liga | desliga          cria ou apaga .claude/launch.json (servidor "ver", porta 8765)
    python ferramentas/oficina.py prancha SAIDA.jpg FOTO1 FOTO2 199:10,85,650,850 195:... 198:...
                                                                arte ao lado do 3D; FOTO1 = 45 graus, frente, perfil; FOTO2 = costas, feliz, bravo (3x3, tamanho 450)
Em codigo: from ferramentas.oficina import troca; troca('dex/x.py', [('velho', 'novo'), ...])   cada velho tem de existir exatamente uma vez
"""
import csv, glob, json, os, re, shutil, struct, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(AQUI); RAIZ = os.path.dirname(M); SAIDA = os.path.join(AQUI, '_saida'); VISOR = os.path.join(AQUI, 'visor'); FORMAS = os.path.join(M, 'refs', 'soulmons-501')
CLIPES = ['espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda', 'carinho']; LYNX = {502, 503, 504, 505}      # numeros da linha do Leaflynx, que no indice sao de outros mons
AMB = {**os.environ, 'OPENBLAS_NUM_THREADS': '1', 'PYTHONIOENCODING': 'utf8'}

def troca(arq, pares):
    s = open(arq, encoding='utf8').read()
    for a, b in pares:
        if s.count(a) != 1: raise ValueError(f'{s.count(a)} vezes: {a[:120]}')
        s = s.replace(a, b)
    open(arq, 'w', encoding='utf8', newline='\n').write(s)

def ficha(n):
    from PIL import Image
    os.makedirs(SAIDA, exist_ok=True); return Image.open(glob.glob(f'{glob.escape(FORMAS)}/Formas/{int(n):03d} -*/Concept*')[0]).convert('RGB')

def regua(n, caixa, k=2):
    from PIL import ImageDraw, ImageFont
    x0, y0, x1, y1 = map(int, caixa.split(',')); k = int(k); im = ficha(n).crop((x0, y0, x1, y1)); im = im.resize((im.width * k, im.height * k), 3); d = ImageDraw.Draw(im); f = ImageFont.load_default(16)
    for x in range(-(-x0 // 20) * 20, x1, 20): g = x % 100 == 0; d.line(((x - x0) * k, 0, (x - x0) * k, im.height), fill=(255, 60, 60) if g else (255, 205, 205)); g and d.text(((x - x0) * k + 2, 0), str(x), fill=(200, 0, 0), font=f)
    for y in range(-(-y0 // 20) * 20, y1, 20): g = y % 100 == 0; d.line((0, (y - y0) * k, im.width, (y - y0) * k), fill=(60, 60, 255) if g else (205, 205, 255)); g and d.text((2, (y - y0) * k + 1), str(y), fill=(0, 0, 200), font=f)
    s = os.path.join(SAIDA, f'regua_{int(n):03d}.png'); im.save(s); return s

def em_tres(f, nomes):
    with ThreadPoolExecutor(3) as e: return list(e.map(f, nomes))

def ao_visor(n):
    if os.path.isdir(VISOR): shutil.copy(os.path.join(M, 'dex', n + '_vivo.glb'), VISOR)

def gera(n):
    r = subprocess.run([sys.executable, os.path.join('dex', n + '_vivo.py')], cwd=M, env=AMB, capture_output=True, text=True, encoding='utf8', errors='replace'); t = r.stdout + r.stderr
    if r.returncode == 0: ao_visor(n)
    L = [l for l in t.splitlines() if re.search('triang|APROV|REPROV|rros|ERRO', l)]; return '== ' + n + '\n' + '\n'.join(x[:300] for x in (L if r.returncode == 0 else L + t.splitlines()[-6:])), r.returncode

def carinho(n):
    p = os.path.join(SAIDA, 'carinho_' + n); os.makedirs(p, exist_ok=True); r = subprocess.run([sys.executable, 'carinho.py', '--grava', n + '_vivo'], cwd=M, env={**AMB, 'PARA': p, 'NUCLEOS': '1'}, capture_output=True, text=True, encoding='utf8', errors='replace'); g = os.path.join(p, n + '_vivo.glb'); ok = r.returncode == 0 and os.path.exists(g)
    if ok: shutil.copy(g, os.path.join(M, 'dex')); ao_visor(n)
    return f'== {n}' + ('' if ok else '  FALHOU') + '\n' + '\n'.join(x[:190] for x in (r.stdout + ('' if ok else r.stderr)).splitlines()[-4:]), 0 if ok else 1

def confere(n):
    b = open(os.path.join(M, 'dex', n + '_vivo.glb'), 'rb').read(); g = json.loads(b[20:20 + struct.unpack('<I', b[12:16])[0]]); a = [x['name'] for x in g['animations']]; r = g['materials'][0].get('extras', {}).get('rosto', {}); falta = [c for c in CLIPES + (['natural', 'reacao'] if int(re.match(r'\d+', n)[0]) >= 981 else []) if c not in a]
    e = ([f'faltam clipes {falta}'] if falta else []) + ([f"{len(r.get('expressoes', {}))} caras"] if len(r.get('expressoes', {})) != 10 else []) + (['sem textura limpa'] if 'imagem' not in r else []); return f"{n}: {'; '.join(e) or 'certo'}", len(e)

def faltam():
    L = list(csv.reader(open(os.path.join(FORMAS, 'Indice.csv'), encoding='utf-8-sig'), delimiter=';'))[1:]; tem = {int(re.match(r'\d+', os.path.basename(p))[0]) for p in glob.glob(os.path.join(M, 'dex', '[0-9]*.glb'))} - LYNX
    fora = {28, 85, 86, 87, 88, 168, 949, 950, 951}      # modelos que moram em mascotes/, sem numero
    return [r for r in L if int(r[0]) not in tem | fora]

def visor(liga):
    d = os.path.join(RAIZ, '.claude'); a = os.path.join(d, 'launch.json')
    if liga:
        if os.path.exists(a): return 'ja existe .claude/launch.json: olhe antes de trocar'
        os.makedirs(d, exist_ok=True); json.dump(dict(version='0.0.1', configurations=[dict(name='ver', runtimeExecutable=sys.executable, runtimeArgs=['-m', 'http.server', '8765', '--bind', '127.0.0.1', '-d', VISOR], port=8765)]), open(a, 'w', encoding='utf8')); return 'ligado: preview_start com name "ver"'
    if os.path.exists(a) and [c['name'] for c in json.load(open(a, encoding='utf8'))['configurations']] == ['ver']: os.remove(a)
    if os.path.isdir(d) and not os.listdir(d): os.rmdir(d)
    return 'desligado'

def prancha(saida, f1, f2, *itens):
    from PIL import Image, ImageDraw, ImageFont
    a, b = (Image.open(f).convert('RGB') for f in (f1, f2)); C = 346; T = ImageFont.load_default(20); P = lambda im: im.width / 3
    cel = lambda im, c, l: im.crop([int(v) for v in (c * P(im) + 1, l * P(im) + 1, min((c + 1) * P(im), im.width - 6), min((l + 1) * P(im), im.height - 6))]).resize((C, C)); W = Image.new('RGB', (C * 7, C * len(itens) + 34), (30, 32, 40)); d = ImageDraw.Draw(W)
    for i, t in enumerate(('Arte', 'Agora', 'Frente', 'Perfil', 'Costas', 'Feliz', 'Bravo')): d.text((i * C + 10, 6), t, fill='white', font=T)
    for l, it in enumerate(itens):
        n, cx = it.split(':'); x = ficha(n).crop([int(v) for v in cx.split(',')]); x.thumbnail((C, C)); q = Image.new('RGB', (C, C), 'white'); q.paste(x, ((C - x.width) // 2, (C - x.height) // 2))
        for i, y in enumerate([q] + [cel(a, c, l) for c in range(3)] + [cel(b, c, l) for c in range(3)]): W.paste(y, (i * C, 34 + l * C))
    W.save(saida, quality=88); return saida

if __name__ == '__main__':
    o, *x = sys.argv[1:] or ['']; ruim = 0
    if o in ('gera', 'carinho', 'confere') and x:
        for t, r in em_tres({'gera': gera, 'carinho': carinho, 'confere': confere}[o], [n.removesuffix('_vivo') for n in x]): print(t); ruim += r
        if o == 'confere': g = subprocess.run(['git', 'status', '--short', 'dex'], cwd=M, capture_output=True, text=True, encoding='utf8').stdout.splitlines(); print('mudaram no git:', [l[3:] for l in g if l[:2].strip() == 'M'] or 'nenhum')
    elif o == 'faltam': L = faltam(); print(len(L), 'formas sem 3D'); [print(*r[:5], sep=' | ') for r in L[:int(x[0]) if x else 12]]
    elif o == 'ficha' and x: s = os.path.join(SAIDA, f'ficha_{int(x[0]):03d}.png'); ficha(x[0]).save(s); print(s)
    elif o == 'regua' and len(x) > 1: print(regua(*x))
    elif o == 'visor' and x: print(visor(x[0] == 'liga'))
    elif o == 'prancha' and len(x) > 3: print(prancha(*x))
    else: print(__doc__); ruim = 1
    sys.exit(1 if ruim else 0)
