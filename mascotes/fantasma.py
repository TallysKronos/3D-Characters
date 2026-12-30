"""Partes de fantasma: ciano translucido, neon e cintilante (Breuivo, 1062).
fantasma('x.glb') entra depois de grava: poe os triangulos ciano no fim da lista e anota a faixa em extras.fantasma. A malha continua uma so: motor que nao conhece a anotacao desenha o ciano opaco, sem buraco.
O efeito mora em fantasma.js: quem desenha o mon chama fantasma(T, malha, contorno, dados)."""
import io, json, struct
import numpy as np
from PIL import Image
TIPO = {5123: '<u2', 5125: '<u4', 5126: '<f4'}
def ciano(C):
    """0 = pelo, 1 = fantasma; a mesma conta esta no shader."""
    C = C.astype(float) / 255; return np.clip((np.minimum(C[..., 1], C[..., 2]) - C[..., 0] - .18) / .22, 0, 1)
def fantasma(arq, tinta=(28, 18, 38), **dados):
    b = open(arq, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); q = g['meshes'][0]['primitives'][0]; ac = lambda i: g['accessors'][i]; ini = lambda i: g['bufferViews'][ac(i)['bufferView']].get('byteOffset', 0) + ac(i).get('byteOffset', 0)
    F = np.frombuffer(bytes(B), TIPO[ac(q['indices'])['componentType']], ac(q['indices'])['count'], ini(q['indices'])).reshape(-1, 3); U = np.frombuffer(bytes(B), '<f4', ac(q['attributes']['TEXCOORD_0'])['count'] * 2, ini(q['attributes']['TEXCOORD_0'])).reshape(-1, 2)
    v = g['bufferViews'][g['images'][0]['bufferView']]; T = np.asarray(Image.open(io.BytesIO(bytes(B[v['byteOffset']:v['byteOffset'] + v['byteLength']]))).convert('RGB')); H, W = T.shape[:2]; k = ciano(T); t = U[F]; luz = np.zeros(len(F))
    for i, j in ((.34, .33), (.8, .1), (.1, .8), (.1, .1), (.45, .45), (.1, .45), (.45, .1)): p = t[:, 0] * (1 - i - j) + t[:, 1] * i + t[:, 2] * j; luz = np.maximum(luz, k[(p[:, 1] * H).astype(int).clip(0, H - 1), (p[:, 0] * W).astype(int).clip(0, W - 1)])
    e = luz > .05; r = g['materials'][0].get('extras', {}).get('rosto', {}).get('retangulo')
    if r: c = t.mean(1); e &= ~((c[:, 0] > r[0]) & (c[:, 0] < r[2]) & (c[:, 1] > r[1]) & (c[:, 1] < r[3]))          # o olho brilha, mas nao fica transparente
    c = t.mean(1); esc = ~e & (np.abs(T[(c[:, 1] * H).astype(int).clip(0, H - 1), (c[:, 0] * W).astype(int).clip(0, W - 1)].astype(int) - tinta).max(1) < 4)          # nariz e bigodes: ja sao tinta, sem contorno
    if r: esc &= ~((c[:, 0] > r[0]) & (c[:, 0] < r[2]) & (c[:, 1] > r[1]) & (c[:, 1] < r[3]))
    N = np.concatenate([F[~e & ~esc], F[esc], F[e]]); o = ini(q['indices']); B[o:o + N.nbytes] = N.tobytes(); g['materials'][0].setdefault('extras', {})['fantasma'] = dict(inicio=int((~e).sum() * 3), conta=int(e.sum() * 3), contorno=int((~e & ~esc).sum() * 3), opaco=.78, brilho=1., pulso=1.6, **dados)
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); open(arq, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B)); print('fantasma:', int(e.sum()), 'triangulos')
