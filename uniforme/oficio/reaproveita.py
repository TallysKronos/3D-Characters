"""Traz uma arma ja aprovada (uniforme/armas/saida, lida do git) para o caderno, sem mexer na malha, na pega nem na textura."""
import io, json, struct, subprocess, numpy as np
from PIL import Image
from vigilia import *
TIPO = {5123: '<u2', 5125: '<u4', 5121: 'u1', 5126: '<f4'}; LARG = dict(SCALAR=1, VEC2=2, VEC3=3)
def le(nome):
    d = subprocess.run(['git', 'show', f'HEAD:uniforme/armas/saida/{nome}.glb'], cwd=f'{malha.AQ}/../..', capture_output=True, check=True).stdout; n = struct.unpack('<I', d[12:16])[0]; G = json.loads(d[20:20+n]); B = d[28+n:]
    def dado(i): a = G['accessors'][i]; v = G['bufferViews'][a['bufferView']]; w = LARG[a['type']]; return np.frombuffer(B, TIPO[a['componentType']], a['count']*w, v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, w)
    q = G['meshes'][0]['primitives'][0]; v = G['bufferViews'][G['images'][0]['bufferView']]; im = Image.open(io.BytesIO(B[v.get('byteOffset', 0):][:v['byteLength']])).convert('RGB')
    return [dado(q['attributes'][k]).astype(float) for k in ('POSITION', 'NORMAL', 'TEXCOORD_0')]+[dado(q['indices']).reshape(-1, 3).astype(int), np.asarray(im)]
class Pronta(Movel):
    """mesma interface do Movel, com a malha ja pronta; fontes = [(arquivo, deslocamento)]; na argila usa so a luz"""
    def monta(s):
        E = np.asarray(vrm.EIX, float); arg = malha.quadro is not quadro; L = [le(f) for f, _ in s.fontes]; H = max(l[4].shape[0] for l in L); ims = [np.asarray(Image.fromarray(l[4]).resize((l[4].shape[1]*H//l[4].shape[0], H))) for l in L]; tot = sum(i.shape[1] for i in ims); x = b = 0; K = dict(V=[], N=[], T=[], TU=[])
        for (f, d), (V, N, U, T, _), im in zip(s.fontes, L, ims):
            V, N = V@E+np.array(d, float), N@E; K['V'].append(V); K['N'].append(N); K['T'].append(T+b); w = np.clip(N[T]@s.LUZ*.5+.5, .01, .99); K['TU'].append(np.stack([w, w*0+.5], 2) if arg else np.stack([(x+U[:, 0]*im.shape[1])/tot, 1-U[:, 1]], 1)[T]); b += len(V); x += im.shape[1]
        K = {k: np.concatenate(v) for k, v in K.items()}; n = len(K['V']); s.m = dict(K, W=[None]*n, tex=malha.quadro('x') if arg else np.concatenate(ims, 1), C=np.ones(n), TM=np.zeros(len(K['T']), int), TP=np.zeros(len(K['T']), int)); return s.m
def pronta(n, fontes, rola=0, **k): o = Pronta(n, **{'gira': 20, 'alto': 12, **k}); o.rola = rola; o.fontes = [(fontes, (0, 0, 0))] if isinstance(fontes, str) else fontes; return o
