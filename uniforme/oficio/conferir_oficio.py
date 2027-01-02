"""Confere os arquivos gerados: python conferir_oficio.py"""
import os, json, struct, re, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(f'{AQ}/catalogo.json', encoding='utf8')); ruim = []; tam = tri = 0
MEIO = dict(cama=(1.06, 1.52), suporte=(.87, .61), mesa=(1.43, .56), cadeira=(.32, .31), banqueta=(.25, .25), banco=(1.4, .28), escrivaninha=(1.02, .52), estante=(.81, .24), armario=(.78, .22), candelabro=(.38, .38), adega=(.75, .42), barril=(.4, .4), caixote=(.35, .37), vaso=(.45, .45), jarro=(.3, .3), atril=(.25, .26), boneco=(.4, .29), cozinha=(1.28, .52), atelier=(1.5, .56), **{'bau-grande': (.96, .57), 'criado-mudo': (.28, .17), 'mesa-refeicao': (1.5, .62)})
for x in C:
    if x['grupo'] == 'equipamento': continue
    f = f"{AQ}/{x['modelo']}"; b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20+n]); bn = b[28+n:]; tam += len(b); tri += x['triangulos']; e = lambda t: ruim.append((x['id'], t))
    if struct.unpack('<4sII', b[:12]) != (b'glTF', 2, len(b)): e('cabecalho')
    for a in g['accessors']:
        v = g['bufferViews'][a['bufferView']]; d = np.frombuffer(bn, {5126: '<f4', 5123: '<u2', 5125: '<u4'}[a['componentType']], a['count']*dict(SCALAR=1, VEC2=2, VEC3=3)[a['type']], v.get('byteOffset', 0))
        if not np.isfinite(d.astype(float)).all(): e('numero invalido')
    P = g['meshes'][0]['primitives'][0]; lo = g['accessors'][P['attributes']['POSITION']]; 
    if x['triangulos'] > 20000: e(f"{x['triangulos']} triangulos")
    if g['accessors'][P['attributes']['POSITION']]['count'] > 65535: e('vertices demais')
    if re.search(rb'[A-Za-z]:[\\/]Users|@[a-z]+\.com', b): e('caminho ou e-mail')
    if x['origem'] == 'chao' and x['grupo'] not in ('plantas',) and abs(lo['min'][1]) > .06: e(f"chao em {lo['min'][1]:.3f}")
    if x['origem'] == 'mao' and not (lo['min'][1] < 0 < lo['max'][1]): e('mao fora do cabo')
    if x['id'] in MEIO and x['grupo'] == 'moveis':
        for k, j in ((0, 0), (1, 1)):
            if x['tamanho'][k]/2 > MEIO[x['id']][j]+.09: e(f"passa do espaco do jogo: {x['tamanho'][k]/2:.2f} > {MEIO[x['id']][j]}")
    if not os.path.exists(f"{AQ}/{x['icone']}"): e('sem icone')
print(len(C), 'itens,', sum(x['grupo'] != 'equipamento' for x in C), 'modelos novos,', f'{tam/1e6:.1f} MB, media {tri//max(1, sum(x["grupo"] != "equipamento" for x in C))} triangulos'); print('problemas:', ruim or 'nenhum')
