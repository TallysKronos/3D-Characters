"""Mede a fluidez dos clipes direto do GLB, com as metas de tecnicas/NADO.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez.py 1065_velavolta 1066_caravelume ...          (nome sem _vivo; mais de um = tabela)
emenda  = maior salto de um osso entre o ultimo e o primeiro quadro dos clipes que repetem (graus)
tranco  = maior mudanca de velocidade de um osso entre dois quadros (graus por quadro), no pior clipe
cauda   = curso da cauda de ponta a ponta, em comprimentos do corpo (golfinho: perto de .20)
peito   = o mesmo curso no terco da frente (tem de ser bem menor)
atraso  = quanto a ponta da cauda chega depois da raiz dela, em fracao da batida (onda que viaja > 0)
St      = Strouhal na velocidade de cruzeiro que a tabela assume (0,20 a 0,40)
puxa    = parte do ciclo em que o remo vai para tras;  fio = graus que a pa gira na volta, em relacao a puxada"""
import json, os, struct, sys
import numpy as np
M = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def le(n):
    b = open(os.path.join(M, 'dex', n + '_vivo.glb'), 'rb').read(); k = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + k]); B = b[28 + k:]; T = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}; C = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
    def A(i): a = g['accessors'][i]; o = g['bufferViews'][a['bufferView']].get('byteOffset', 0) + a.get('byteOffset', 0); return np.frombuffer(B, T[a['componentType']], a['count'] * C[a['type']], o).reshape(a['count'], -1)
    return g, A
def mat(q): x, y, z, w = np.moveaxis(q, -1, 0); return np.stack([np.stack(r, -1) for r in ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)), (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)), (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))], -2)
def clipe(g, A, nome):
    a = next(x for x in g['animations'] if x['name'] == nome); t = max((A(s['input'])[:, 0] for s in a['samplers']), key=len); n = len(t); Q, P = {}, {}
    for c in a['channels']: v = A(a['samplers'][c['sampler']]['output']); v = np.repeat(v[:1], n, 0) if len(v) < n else v; (Q if c['target']['path'] == 'rotation' else P)[c['target']['node']] = v.astype(float)
    pai = {f: i for i, x in enumerate(g['nodes']) for f in x.get('children', [])}; R, X = {}, {}
    def mundo(i):
        if i in R: return R[i], X[i]
        r = mat(Q[i]) if i in Q else np.repeat(np.eye(3)[None], n, 0); p = P.get(i, np.repeat(np.array(g['nodes'][i].get('translation', (0, 0, 0)), float)[None], n, 0))
        if i in pai: r0, x0 = mundo(pai[i]); X[i] = (r0 @ p[..., None])[..., 0] + x0; R[i] = r0 @ r
        else: R[i], X[i] = r, p
        return R[i], X[i]
    for i in g['skins'][0]['joints']: mundo(i)
    return t, Q, R, X
ang = lambda a, b: np.degrees(2 * np.arccos(np.clip(abs((a * b).sum(-1)), 0, 1)))
def mede(n):
    g, A = le(n); J = g['skins'][0]['joints']; nm = {x['name']: i for i, x in enumerate(g['nodes'])}; at = g['meshes'][0]['primitives'][0]['attributes']; V_ = A(at['POSITION']); D = A(at['JOINTS_0'])[np.arange(len(V_)), A(at['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4); L = np.ptp(V_[:, 2]); o = dict(nome=n); em, tr = [], []
    for a in g['animations']:
        t, Q, _, _ = clipe(g, A, a['name'])
        for i, q in Q.items():
            if a['name'] in ('espera', 'andar', 'vitoria'): em.append((float(ang(q[0], q[-1])), a['name'], g['nodes'][i]['name']))
            q = q * np.where(np.r_[1, np.cumprod(np.sign((q[1:] * q[:-1]).sum(-1)) + 0.)][:, None] < 0, -1, 1); w = 2 * np.degrees(np.diff(q, axis=0)); d = np.linalg.norm(np.diff(w, axis=0), axis=1); tr.append((float(d.max()) if len(d) else 0., a['name'], g['nodes'][i]['name']))
    o['emenda'], o['tranco'] = max(em), max(tr); t, Q, R, X = clipe(g, A, 'andar'); T = t[-1]
    def ponta(i, onde):                                                     # caminho de um ponto da malha preso ao osso i
        j = J.index(i); k = np.flatnonzero(D == j); k = k[onde(V_[k])]; loc = (np.c_[V_[k], np.ones(len(k))] @ ib[j])[:, :3].mean(0); return (R[i] @ loc) + X[i]
    fim = lambda v: v[:, 2] <= np.quantile(v[:, 2], .12); cau = [nm[x] for x in ('leme', 'rabo4', 'rabo3', 'cauda3', 'cauda4') if x in nm]
    if cau: y = ponta(cau[0], fim)[:, 1]; r = X[nm.get('rabo2', cau[0])][:, 1]; c = ponta(nm['cabeca'], lambda v: v[:, 2] >= np.quantile(v[:, 2], .9))[:, 1]; f = lambda v: np.angle(np.fft.rfft(v[:-1])[1]); o['cauda'], o['peito'] = np.ptp(y) / L, np.ptp(c) / L; o['atraso'] = ((f(r) - f(y)) / (2 * np.pi)) % 1; o['Hz'] = 1 / T
    if 'pa_E' in nm:
        x = ponta(nm['pa_E'], lambda v: np.linalg.norm(v - v.mean(0), axis=1) >= 0); c = X[nm['quadril']]; z = x[:, 2] - c[:, 2]; v = np.gradient(z); o['puxa'] = float((v < 0).mean()); e = ponta(nm['pa_E'], lambda v: v[:, 1] <= np.quantile(v[:, 1], .05)) - X[nm['remo_E']]; u = e / np.linalg.norm(e, axis=1)[:, None]; q = R[nm['remo_E']]; s = q @ np.array([0, 1., 0]); s = s - u * (s * u).sum(1)[:, None]; s /= np.linalg.norm(s, axis=1)[:, None]; r = np.array([0, 1., 0]) - u * u[:, 1:2]; r /= np.linalg.norm(r, axis=1)[:, None]; g_ = np.degrees(np.unwrap(np.arctan2((np.cross(r, s) * u).sum(1), (s * r).sum(1)))); o['fio'] = float(np.ptp(g_))
    o['L'] = L; return o
if __name__ == '__main__':
    for n in sys.argv[1:]:
        o = mede(n.removesuffix('_vivo')); print(f"{o['nome']:22s} L {o['L']:.2f} m | emenda {o['emenda'][0]:.2f} ({o['emenda'][1]}/{o['emenda'][2]}) | tranco {o['tranco'][0]:.1f} ({o['tranco'][1]}/{o['tranco'][2]})" + (f" | {o['Hz']:.2f} Hz, cauda {o['cauda']:.3f}, peito {o['peito']:.3f}, atraso {o['atraso']:.2f}, St .30 a {o['Hz'] * o['cauda'] * o['L'] / .3:.2f} m/s" if 'cauda' in o else '') + (f" | puxa {o['puxa']:.2f}, fio {o['fio']:.0f}" if o.get('fio', 0) > 60 else ''))
