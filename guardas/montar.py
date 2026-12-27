"""Blender: blender -b --factory-startup --python montar.py -- nome   (rode anima_g.py antes)
O montar.py dos tamers de uniforme rodando para os guardas: salva saida/nome/nome.blend e saida/nome/nome.glb. So a capa, o rabo de cavalo e os brincos tem direcao propria de osso."""
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(A, '..', 'uniforme'); sys.path[:0] = [A, U]; s = open(os.path.join(U, 'montar.py'), encoding='utf8').read()
def troca(a, b):
    global s; assert s.count(a) == 1, a; s = s.replace(a, b)
troca("sys.path.insert(0, A); import medidas", "import medidas_g, medidas")
troca("open(f'{A}/_dados/masculino.pkl', 'rb')", "open(f'{A}/../uniforme/_dados/masculino.pkl', 'rb')")
troca("    if b in FIX: return", """    if b.startswith(('capa_', 'rabo_', 'brinco_')):
        f = [q for q in J if J[q][0] == b]; p = J[b][0]; return J[f[0]][1]-J[b][1] if f else J[b][1]-J[p][1] if p.startswith(b.split('_')[0]) else np.array((0, 0, -1.))
    if b in FIX: return""")
troca("cab = {'cabelo',", "cab = {'rabo', 'cabelo',"); exec(compile(s, 'montar', 'exec'))
