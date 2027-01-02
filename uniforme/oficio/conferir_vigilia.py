"""Confere os arquivos do caderno do Vigilia: python conferir_vigilia.py [v002 v040]  (faixa de IDs)"""
import sys, os, json, struct, re, glob, numpy as np; from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__))+'/vigilia'; a, b = [int(x[1:]) for x in (sys.argv[1:3] or ('v001', 'v040'))]; erros, tot = [], []
def abre(f): d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; return json.loads(d[20:20+n]), d[28+n:], d
for i in range(a, b+1):
    k = f'v{i:03d}'; p = f'{AQ}/vigilia_{k}'; falta = [e for e in ('.glb', '.png', '.json', '.blend', '_vistas.jpg') if not os.path.exists(p+e)]
    if falta: erros.append((k, 'falta', falta)); continue
    F = json.load(open(p+'.json', encoding='utf8')); im = Image.open(p+'.png'); (im.mode == 'RGBA' and im.size == (512, 512) and im.getpixel((0, 0))[3] == 0) or erros.append((k, 'miniatura', im.mode, im.size)); fs = sorted(glob.glob(p+'.glb')+glob.glob(p+'_*.glb'))
    isinstance(F['arquivo'], dict) and len(fs) != (6 if 'capa_destacavel' in F else 3) and erros.append((k, 'corpos', len(fs)))
    for f in fs:
        G, B, d = abre(f); re.search(rb'[A-Za-z]:[\\/]Users|@gmail', d) and erros.append((k, 'caminho local')); tri = 0
        for A in G['accessors']:
            if A['componentType'] == 5126:
                v = G['bufferViews'][A['bufferView']]; o = v.get('byteOffset', 0)+A.get('byteOffset', 0); n = A['count']*dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)[A['type']]; np.isfinite(np.frombuffer(B, '<f4', n, o)).all() or erros.append((k, 'numero invalido'))
        for m in [x for x in G['meshes'] if 'abelo' not in x.get('name', '')]:                # o cabelo arrumado vai junto do chapeu, mas nao e da peca
            for q in m['primitives']:
                A = G['accessors'][q['indices']]; tri += A['count']//3; v = G['bufferViews'][A['bufferView']]; I = np.frombuffer(B, {5123: '<u2', 5125: '<u4', 5121: 'u1'}[A['componentType']], A['count'], v.get('byteOffset', 0)+A.get('byteOffset', 0)); I.max() < G['accessors'][q['attributes']['POSITION']]['count'] or erros.append((k, 'indice fora'))
                if 'WEIGHTS_0' in q['attributes']: W = G['accessors'][q['attributes']['WEIGHTS_0']]; v = G['bufferViews'][W['bufferView']]; w = np.frombuffer(B, '<f4', W['count']*4, v.get('byteOffset', 0)+W.get('byteOffset', 0)).reshape(-1, 4) if W['componentType'] == 5126 and not v.get('byteStride') else None; w is not None and abs(w.sum(1)-1).max() > .01 and erros.append((k, 'pesos', float(abs(w.sum(1)-1).max())))
        nomes = [n.get('name') for n in G['nodes']]; [erros.append((k, 'parte sumiu', x)) for x in F.get('partes', {}) if x not in nomes]
        if f == fs[0]: tot.append((tri, k, F['nome'], F['grupo']))
        mx = 10000 if F['grupo'] in ('Construções', 'Produção') else 6000; tri > mx and erros.append((k, 'triangulos', tri))
print(len(tot), 'objetos,', sum(x[0] for x in tot)//max(1, len(tot)), 'triangulos em media; maiores', sorted(tot)[-4:]); print('problemas:', erros or 'nenhum')
