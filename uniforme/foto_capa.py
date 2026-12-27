"""Os clipes de foto na capa_dobracula, com o mesmo simulador dos outros clipes dela. So acrescenta: os clipes que ja existiam ficam como estavam.
uso: python foto_capa.py nome   (depois dos clipes de foto do tamer)   nome: masculino, feminino, robusto, kael, kaela, bento, rubi"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')
import sys, tempfile
AQ = os.path.dirname(os.path.abspath(__file__)); LA = os.path.join(AQ, '..', 'leve', 'acessorios'); sys.path[:0] = [AQ, LA]
import foto_leve as F, balanco as B
PASSOS = """    X['espera'] = ciclo(Q['espera'], brisa, par, 2); par = X['espera'][0]
    lev = pn.roda(Q['foto_levar'], par.copy(), par*0, ar=lambda t: 0.); X['foto_mirar'] = ciclo(Q['foto_mirar'], lambda t: brisa(t*4/3.2)*.6, lev[-1], 3); mi = X['foto_mirar'][0]
    for n, x, fim in (('foto_levar', lev, mi), ('foto_clicar', pn.roda(Q['foto_clicar'], mi.copy(), mi*0, ar=lambda t: 0.), mi), ('foto_baixar', pn.roda(Q['foto_baixar'], mi.copy(), mi*0, ar=lambda t: 0.), par)):
        N_ = len(x); m = min(14, N_//2)
        for f in range(N_-m, N_): k = suave((f-(N_-m)+1)/m); x[f] = x[f]*(1-k)+fim*k
        X[n] = x
"""
def curto(s):                                            # troca, so na memoria, a lista de clipes do simulador
    i, j = s.index("    X['espera'] = ciclo("), s.index("    QO = {n: pn.ossos" if "    QO = {n: pn.ossos" in s else "    X = {n: alisa("); assert i < j; return s[:i]+PASSOS+s[j:]
def faz(n):
    tmp = os.path.join(tempfile.mkdtemp(), 'capa.glb')
    if n in ('masculino', 'feminino', 'robusto'):
        import acessorios as A; arq = f'{AQ}/acessorios/{n}/capa_dobracula.glb'; c = A.Corpo(n); A.CICLOS = A.CICLOS+('foto_mirar',); _, _, f = A.G_.LISTA['capa_dobracula']; pe = c.osso['leftFoot']; c.osso['leftFoot'] = pe-[0, 0, A.BARRA[n]]; p = f(c); c.osso['leftFoot'] = pe; o = A.assenta(p, c); p.grava(tmp, o, dict(tipo='costas')); b = p.base
        A.compile = lambda s, *a: compile(curto(s), *a)       # acessorios.balanco() monta o simulador; aqui ele passa por curto()
        A.balanco(n)['balanca'](n, [(M*c.t, *q) for M, *q in p.malhas], lambda S_, T_: b(S_, T_)*c.t, tmp); A.acerta_tempo(n, tmp)
    else:
        import oficina, pecas; arq = f'{LA}/{n}/capa_dobracula.glb'; c = oficina.Corpo(f'{LA}/../{n}_leve.vrm'); f = pecas.LISTA['capa_dobracula'][2]; p = f(c); p.grava(tmp, c.osso[p.osso], dict(tipo='costas')); d = dict(__file__=f'{LA}/balanco.py', __name__='balanco_foto'); exec(compile(curto(open(f'{LA}/balanco.py', encoding='utf8').read()), 'balanco_foto', 'exec'), d); d['balanca'](n, p.malhas, p.base, tmp)
    g, b = B.abre(tmp); F.junta(arq, g, b)
    if n in ('kael', 'kaela', 'bento', 'rubi'): B.junta(f'{LA}/../animados/{n}_leve.glb', arq, f'{LA}/../animados/{n}_leve_capa.glb')
if __name__ == '__main__': faz(sys.argv[1])
