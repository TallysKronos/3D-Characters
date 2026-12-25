"""Junta os visualizadores de uma colecao em uma pagina so: python mascotes/colecao.py  ->  starters_filtro.html
Rode antes: python mascotes/filtro.py <nome> para cada um."""
import glob, json, os, sys, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
LINHAS = {'Túneis': ['Torrim', 'Furatoca', 'Riscatu', 'Barrancor'], 'Cais': ['Boiote', 'Remisco', 'Bicavela', 'Rebocaré'], 'Pomar': ['Grãofo', 'Saltisco', 'Girafulô', 'Semevento'], 'Papel': ['Dobrinco', 'Dobrim', 'Dóber', 'Dobrácula'], 'Crianças': ['Rabbito', 'Rai / Saber']}   # 'Papel' e 'Crianças' sao rotulos provisorios
if len(sys.argv) > 1:                                                          # python mascotes/colecao.py dex: indice leve do acervo, 12 por linha; abre os dex/NNN_nome_filtro.html que ficam ao lado (juntos passariam de 100 MB)
    F = sorted(glob.glob(os.path.join(AQUI, 'dex', '[0-9]*_filtro.html'))); N = [os.path.basename(f)[:-len('_filtro.html')].replace('_', ' ') for f in F]
    LINHAS = {f'{N[i][:3]} a {N[min(i + 11, len(N) - 1)][:3]}': N[i:i + 12] for i in range(0, len(N), 12)}; js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--')
    h = open(os.path.join(AQUI, 'colecao.html'), encoding='utf-8').read().replace('TITULO', 'SoulMonsters').replace('/*LINHAS*/null', js(LINHAS)).replace('/*PAGINAS*/null', js({n: 'dex/' + os.path.basename(f) for n, f in zip(N, F)}))
    open(os.path.join(AQUI, 'dex_filtro.html'), 'w', encoding='utf-8', newline='\n').write(h); sys.exit(print('dex_filtro.html', len(N), 'mons', len(h) // 1024, 'KB'))
chave = lambda n: unicodedata.normalize('NFD', n.split(' /')[0]).encode('ascii', 'ignore').decode().lower(); le = lambda a: open(os.path.join(AQUI, a), encoding='utf-8').read()
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--'); P = {chave(n): le(chave(n) + '_filtro.html') for l in LINHAS.values() for n in l}
h = le('colecao.html').replace('TITULO', 'Mascotes de SoulMonsters').replace('/*LINHAS*/null', js(LINHAS)).replace('/*PAGINAS*/null', js(P))
open(os.path.join(AQUI, 'starters_filtro.html'), 'w', encoding='utf-8', newline='\n').write(h); print('starters_filtro.html', len(h) // 1024, 'KB')
