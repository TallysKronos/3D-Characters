"""Junta o tamer animado com um ou mais acessorios num GLB so, para ver. uso: python veste.py nome saida.glb peca [peca...]
Peca parada vai presa ao osso; a capa leva os proprios ossos e clipes. Com chapeu, usa animados/nome_chapeu.glb."""
import sys, os, json, struct, shutil; import acessorios as A
def cab(f): d = open(f, 'rb').read(); return json.loads(d[20:20+struct.unpack('<I', d[12:16])[0]])
def junta():
    s = open(f'{A.LA}/balanco.py', encoding='utf8').read()
    for a, b in (("g['skins']", "g.setdefault('skins', [])"), ("g['animations']", "g.setdefault('animations', [])"), ("for k in n: G[k] += g[k]", "for k in n: G[k] += g.get(k, [])"), ("x['bone'] == 'chest'", "x['bone'] == g['nodes'][0]['extras']['osso']"), ("for x in g['images']", "for x in g.get('images', [])"), ("for x in g['textures']", "for x in g.get('textures', [])")): i = s.index('def junta('); s = s[:i]+s[i:].replace(a, b)
    d = dict(__file__=f'{A.LA}/balanco.py', __name__='b'); exec(compile(s, 'b', 'exec'), d); return d['junta']
def veste(n, sai, pecas):
    fs = [f'{A.AQ}/acessorios/{n}/{p}.glb' for p in pecas]; ch = any(cab(f)['nodes'][0]['extras']['cabelo'] == 'chapeu' for f in fs); shutil.copy(f'{A.AQ}/animados/{n}{"_chapeu" if ch else ""}.glb', sai); J = junta(); [J(sai, f, sai) for f in fs]
if __name__ == '__main__': veste(sys.argv[1], sys.argv[2], sys.argv[3:])
