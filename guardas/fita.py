"""tira de quadros: python fita.py nome clipe:giro[:t,t..] ... -> _dados/fita_nome.jpg (roda filme.py; FACES passa adiante)"""
import sys, os, subprocess, glob, shutil
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); B = os.environ['B']; n = sys.argv[1]; sai = os.environ.get('SAI', f'{A}/_dados/fita_{n}.jpg'); P = f'{A}/_dados/q_{n}'; shutil.rmtree(P, ignore_errors=True); os.makedirs(P); g = {}; lado = os.environ.get('LADO', '300')
for x in sys.argv[2:]: c, q, t = x.split(':'); g.setdefault(q, []).append((c, t))
for q, l in g.items(): subprocess.run([B, '-b', '--factory-startup', '--python-exit-code', '1', '--python', f'{A}/../uniforme/filme.py', '--', f'{A}/animados/{n}.glb', P, n, lado, '2', q]+[f'{c}:{t}' for c, t in l], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
L = [[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'{P}/{n}_{c}_{q}_???.png'))] for c, q, _ in (x.split(':') for x in sys.argv[2:])]; w = L[0][0].width; o = Image.new('RGB', (w*max(map(len, L)), w*len(L)))
[[o.paste(x, (i*w, j*w)) for i, x in enumerate(l)] for j, l in enumerate(L)]; o.save(sai, quality=88); print(sai, o.size)
