"""Junta os visualizadores de uma colecao em uma pagina so: python mascotes/colecao.py  ->  starters_filtro.html
Rode antes: python mascotes/filtro.py <nome> para cada um."""
import json, os, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
LINHAS = {'Túneis': ['Torrim', 'Furatoca', 'Riscatu', 'Barrancor'], 'Cais': ['Boiote', 'Remisco', 'Bicavela', 'Rebocaré'], 'Pomar': ['Grãofo', 'Saltisco', 'Girafulô', 'Semevento'], 'Papel': ['Dobrinco', 'Dobrim', 'Dóber', 'Dobrácula'], 'Crianças': ['Rabbito', 'Rai / Saber']}   # 'Papel' e 'Crianças' sao rotulos provisorios
chave = lambda n: unicodedata.normalize('NFD', n.split(' /')[0]).encode('ascii', 'ignore').decode().lower(); le = lambda a: open(os.path.join(AQUI, a), encoding='utf-8').read()
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--'); P = {chave(n): le(chave(n) + '_filtro.html') for l in LINHAS.values() for n in l}
h = le('colecao.html').replace('TITULO', 'Mascotes de SoulMonsters').replace('/*LINHAS*/null', js(LINHAS)).replace('/*PAGINAS*/null', js(P))
open(os.path.join(AQUI, 'starters_filtro.html'), 'w', encoding='utf-8', newline='\n').write(h); print('starters_filtro.html', len(h) // 1024, 'KB')
