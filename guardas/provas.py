"""Provas para olhar: python provas.py nome -> provas/nome_servico.gif (os clipes de servico em sequencia) ; python provas.py folha -> provas/guardas.png (os tres em 4 vistas). Precisa da variavel B com o Blender"""
import sys, os, subprocess, glob, shutil
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); B = os.environ['B']; os.makedirs(f'{A}/provas', exist_ok=True); GU = ('iara', 'sargento_bento', 'dario')
def filma(n, q, clipes, lado, passo): 
    P = f'{A}/_dados/p_{n}'; subprocess.run([B, '-b', '--factory-startup', '--python-exit-code', '1', '--python', f'{A}/../uniforme/filme.py', '--', f'{A}/animados/{n}.glb', P, n, str(lado), str(passo), q]+clipes, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); return P
def tira(P, n, c, q): return [Image.open(f).convert('RGB') for f in sorted(glob.glob(f'{P}/{n}_{c}_{q}_???.png'))]
if sys.argv[1] == 'folha':
    o = Image.new('RGB', (4*480, 3*600), (205, 211, 218))
    for j, n in enumerate(GU):
        P = filma(n, '0,45,90,180', ['espera:0'], 600, 2)
        for i, q in enumerate((0, 45, 90, 180)): o.paste(tira(P, n, 'espera', q)[0].crop((60, 0, 540, 600)), (i*480, j*600))
    o.save(f'{A}/provas/guardas.png'); print(o.size)
else:
    n = sys.argv[1]; shutil.rmtree(f'{A}/_dados/p_{n}', ignore_errors=True); C = ['walk', 'avistar', 'correr', 'abordar', 'pedir_licenca', 'desafiar', 'batalha', 'atacar', 'vitoria', 'derrota']; P = filma(n, '35', C, 360, 2); fs = []
    for c in C: t = tira(P, n, c, 35); fs += t*(3 if c in ('walk', 'correr') else 1)
    p = [f.crop((40, 20, 340, 360)).quantize(96, dither=0) for f in fs]; p[0].save(f'{A}/provas/{n}_servico.gif', save_all=True, append_images=p[1:], duration=67, loop=0, optimize=True); print(n, len(fs), os.path.getsize(f'{A}/provas/{n}_servico.gif')//1024, 'KB')
