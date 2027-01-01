"""Os nove elementos dos efeitos de golpe. Cada um e uma folha (cores e desenho), uma faisca e um jeito de mexer.
 cores = claro, cor, detalhe e fundo. jeito: corre = pressa do miolo; ondula = balanco; rasga = beira desfiada; corpo = opacidade; brilho = quanto acende; nucleo = largura do miolo claro
 As areas CENTRO, BORDA e RASTRO correm de cima para baixo e repetem espelhadas: desenhe riscos compridos, sem moldura."""
from fluido import *
def fios(area, *L, k=1):
    """riscos compridos e ondulados. L = (cor, quantos, largura)"""
    def f(p):
        R = np.random.default_rng(k); y = np.linspace(-.05, 1.05, 26)
        for c, n, w in L:
            for i in range(n): x = (i+R.uniform(.2, .8))/n; a, b, q = R.uniform(.015, .05), R.uniform(0, 6), R.uniform(.25, .7); y0 = R.uniform(-.2, 1-q*.6); z = y0+(y+.05)/1.1*q; g = np.sin(np.linspace(0, np.pi, 26))*w/2; m = x+a*np.sin(z*9+b); p.forma([*zip(m-g, z), *zip((m+g)[::-1], z[::-1])], c, 0)
    return lambda s: s.pinta(area, f)
def pingos(area, nome, c, n, sz, k=2):
    def f(p): R = np.random.default_rng(k); [p.simb(nome, R.uniform(.05, .95), R.uniform(.05, .95), sz*R.uniform(.5, 1.2), c, 0, R.uniform(0, 360)) for _ in range(n)]
    return lambda s: s.pinta(area, f)
def cacos(area, cs, n=5, k=3):
    """placas de pedra ou gelo, com a cor mudando de uma para outra"""
    def f(p):
        R = np.random.default_rng(k); X = np.stack(np.meshgrid(np.linspace(0, 1, n+1), np.linspace(0, 1, n+1)), -1)+R.uniform(-.07, .07, (n+1, n+1, 2)); X = (X-.5)*1.2+.5
        for i in range(n):
            for j in range(n): q = [X[i, j], X[i, j+1], X[i+1, j+1], X[i+1, j]]; d = [(q[0], q[1], q[2]), (q[0], q[2], q[3])] if (i+j) % 2 else [(q[0], q[1], q[3]), (q[1], q[2], q[3])]; [p.forma([tuple(a) for a in z], cs[R.integers(len(cs))], 0) for z in d]
    return lambda s: s.pinta(area, f)
junto = lambda *F: lambda s: [f(s) for f in F]
GOTA = np.array([(0, 1), (.22, .45), (.50, -.05), (.55, -.45), (.35, -.80), (0, -.95), (-.35, -.80), (-.55, -.45), (-.50, -.05), (-.22, .45)])
LASCA = np.array([(-.2, 1), (.35, .55), (.55, -.2), (.1, -1), (-.45, -.4), (-.5, .3)]); PO = np.stack([np.cos(np.linspace(0, 6.283, 20)[:-1])*.8, np.sin(np.linspace(0, 6.283, 20)[:-1])*.8], 1)
def jeito(corre=1., ondula=.5, rasga=.5, corpo=.95, brilho=1.3, nucleo=.45): return dict(corre=corre, ondula=ondula, rasga=rasga, corpo=corpo, brilho=brilho, nucleo=nucleo)
def todas():
    """golpes = a sequencia sugerida: o que voa ou corta, o que bate e o que fica"""
    return dict(
    fogo=dict(cores='#fff3c4 #ff7a1f #ffc83d #b3200f', faisca='chama', golpes=['bola', 'explosao', 'coluna'], jeito=jeito(1.3, .85, .70, .96, 1.5, .44), pinta=junto(fios('borda', ('#e8480f', 7, .10), ('#ffa52e', 9, .06), ('#ffd45a', 6, .03)), fios('centro', ('#ffe07a', 7, .09), ('#ffffff', 5, .06)), fios('rastro', ('#d8380f', 8, .09), ('#ff8a2a', 7, .05)))),
    agua=dict(cores='#f2fdff #2f9be8 #a8ecff #0d4f9c', faisca=GOTA, golpes=['lua', 'coroa', 'espiral'], jeito=jeito(.9, .55, .30, .82, 1.25, .34), pinta=junto(fios('borda', ('#1f7fd0', 6, .12), ('#6cc8f6', 8, .06), ('#d8f6ff', 5, .022)), fios('centro', ('#c4f0ff', 7, .08)), pingos('centro', PO, '#8fdcff', 12, .03), fios('rastro', ('#1a68b4', 6, .10), ('#58b8f0', 8, .05)), pingos('borda', PO, '#e6faff', 9, .018))),
    vento=dict(cores='#ffffff #a6ead0 #e6fff2 #4fae9a', faisca='folha', golpes=['lua', 'corte', 'espiral'], jeito=jeito(1.8, .60, .60, .70, 1.2, .26), pinta=junto(fios('borda', ('#7fd8bb', 9, .05), ('#d2fbe8', 11, .03), ('#ffffff', 6, .012)), fios('centro', ('#dcfff0', 9, .05)), fios('rastro', ('#74c8b2', 9, .05), ('#c2f5e0', 9, .025)))),
    eletrico=dict(cores='#ffffff #ffd92e #fff59a #7a4fe0', faisca='raio', golpes=['lanca', 'raio', 'estrela'], jeito=jeito(2.6, .95, .45, .98, 1.5, .32), pinta=junto(fios('borda', ('#ffb81f', 7, .07), ('#fff27a', 9, .04), ('#9a74ff', 4, .03)), fios('centro', ('#fff9b8', 8, .07)), fios('rastro', ('#8f66f0', 7, .09), ('#ffe65a', 8, .035)))),
    terra=dict(cores='#f6ddb0 #b9793f #e0b070 #59351f', faisca=LASCA, golpes=['trio', 'brota', 'onda'], jeito=jeito(.5, .40, .75, 1., 1.05, .30), pinta=junto(cacos('borda', ['#a8683a', '#c58a4f', '#9a5d34', '#b9793f']), cacos('centro', ['#f0d09a', '#e6c188', '#fae6bf']), fios('rastro', ('#7a4a2a', 8, .10), ('#c9986a', 8, .05)), pingos('rastro', LASCA, '#d8ad7a', 12, .025))),
    gelo=dict(cores='#ffffff #7fd6f5 #d9f7ff #3f6fc0', faisca='brilho', golpes=['trio', 'brota', 'estrela'], jeito=jeito(.45, .18, .25, .92, 1.35, .40), pinta=junto(cacos('borda', ['#6cc6ee', '#93e0fa', '#58b2e4', '#aeeaff'], 4, 5), cacos('centro', ['#eafaff', '#d2f3ff', '#ffffff'], 4, 6), fios('rastro', ('#5a92d8', 7, .09), ('#b6e8ff', 7, .04)), pingos('borda', 'brilho', '#ffffff', 8, .03))),
    natureza=dict(cores='#fbffd6 #63bf4a #ff9ec4 #1f6a3c', faisca='folha', golpes=['fita', 'flor', 'cura'], jeito=jeito(.7, .50, .25, .96, 1.2, .30), pinta=junto(fios('borda', ('#3f9c40', 6, .10), ('#9adf62', 8, .05), ('#d8f79a', 5, .02)), fios('centro', ('#e2f79a', 7, .07)), pingos('borda', 'folha', '#8ad65a', 9, .04), fios('rastro', ('#2f8444', 8, .09), ('#7cc858', 8, .04)))),
    sombra=dict(cores='#e6d2ff #6a3fd0 #ff6ad5 #1c0f45', faisca='lua', golpes=['bola', 'puxa', 'xis'], jeito=jeito(.8, 1.0, .85, .96, 1.25, .24), pinta=junto(fios('borda', ('#3a1f8f', 7, .13), ('#8f5cf0', 8, .05), ('#ff7fe0', 3, .018)), fios('centro', ('#c79bff', 8, .08), ('#8a55e6', 5, .05)), fios('rastro', ('#140a36', 8, .11), ('#5a34b8', 7, .05)))),
    luz=dict(cores='#ffffff #ffd66b #fff4c0 #d98a1f', faisca='estrela', golpes=['lanca', 'estrela', 'cura'], jeito=jeito(1.1, .35, .30, .85, 1.45, .34), pinta=junto(fios('borda', ('#ffc040', 7, .08), ('#ffeca0', 9, .05), ('#ffffff', 5, .02)), fios('centro', ('#fff6cf', 8, .07)), pingos('borda', 'brilho', '#ffffff', 9, .03), fios('rastro', ('#eda93a', 7, .09), ('#ffe69a', 8, .04)))))
def _filma(q):
    """grava uma prova num projeto de teste separado. Nao toca no jogo"""
    import subprocess, shutil, tempfile, glob; G = os.environ.get('GODOT') or 'godot'; P = tempfile.mkdtemp(prefix='efeito_')
    try:
        shutil.copytree(PASTA, f'{P}/efeitos'); [shutil.copy(f'{AQ}/godot/{a}', f'{P}/efeitos/{a}') for a in ('efeito.gd', 'efeito.gdshader')]; shutil.copy(f'{AQ}/godot/prova.gd', P); b = glob.glob(f'{AQ}/../../mascotes/**/dober.glb', recursive=True); b and shutil.copy(b[0], f'{P}/alvo.glb.bin')
        open(f'{P}/project.godot', 'w').write('config_version=5\n[application]\nconfig/name="prova"\nrun/main_scene="res://prova.tscn"\n[display]\nwindow/size/viewport_width=1600\nwindow/size/viewport_height=720\n[rendering]\nanti_aliasing/quality/msaa_3d=2\n'); open(f'{P}/prova.tscn', 'w').write('[gd_scene load_steps=2 format=3]\n[ext_resource type="Script" path="res://prova.gd" id="1"]\n[node name="Prova" type="Node3D"]\nscript = ExtResource("1")\n')
        r = subprocess.run([G, '--path', P, '--position', '-4000,0', '--fixed-fps', '60', '--write-movie', f'{P}/{q}.avi', '--', q], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=400); e = [l for l in (r.stdout+r.stderr).splitlines() if 'ERROR' in l]
        if e or not os.path.exists(f'{P}/{q}.avi'): return q, 'FALHOU', *dict.fromkeys(e)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{P}/{q}.avi', '-an', '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{AQ}/_prova/efeitos_{q}.mp4'], check=True); return q, 'gravado'
    finally: shutil.rmtree(P, ignore_errors=True)
def video(*quais):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex: [print(*r, sep='\n ') for r in ex.map(_filma, quais or ('elementos', 'formas'))]
