"""Uma vez por computador: faz os dados dos tres corpos, que roupa e armadura usam e nao vao para o git. python preparar.py [refaz]"""
import os, sys, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); UN = os.path.abspath(os.path.join(AQ, '..')); C = ('masculino', 'feminino', 'robusto')
def roda(cmds):
    P = [(c[-1], subprocess.Popen([sys.executable, *c], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, errors='replace')) for c, d in cmds]
    for n, p in P:
        e = p.communicate()[1]; print(n, 'pronto' if p.returncode == 0 else 'FALHOU\n'+e[-800:]); p.returncode and sys.exit(1)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf8'); falta = lambda f: 'refaz' in sys.argv or not os.path.exists(f)
    roda([(['gerar.py', n], UN) for n in C if falta(f'{UN}/_dados/{n}.pkl')])
    roda([(['-c', f"import sys; sys.path[:0] = ['.', '..']; import exporta; exporta.base(sys.argv[1])", n], f'{UN}/armaduras') for n in C if falta(f'{UN}/armaduras/saida/base/{n}.glb')])
    print('corpos prontos')
