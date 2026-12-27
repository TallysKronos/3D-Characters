"""giro e tranco dos tamers que estao no jogo hoje (leve/animados), para comparar com os de uniforme"""
import json, struct, sys, numpy as np, medir
D = {}
for n in ('kael', 'kaela', 'rubi', 'bento'):
    d = open(f'../leve/animados/{n}_leve.glb', 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; g = json.loads(d[20:20+L]); B = d[28+L:]; hb = {x['node']: x['bone'] for x in g['extensions']['VRM']['humanoid']['humanBones']}
    def le(i): a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; return np.frombuffer(B, '<f4', a['count']*dict(SCALAR=1, VEC3=3, VEC4=4)[a['type']], v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(a['count'], -1).astype(float)
    for a in g['animations']:
        G = T = 0; q2 = []; bg = bt = ''
        for c in a['channels']:
            if c['target']['path'] != 'rotation' or c['target']['node'] not in hb: continue
            q = le(a['samplers'][c['sampler']]['output'])
            if len(q) < 3: q2.append(0.); continue
            w = medir.qmul(q[1:], q[:-1]); v = 2*np.degrees(np.sign(w[:, 3:])*w[:, :3]); gi = 2*np.degrees(np.arccos(np.clip(abs(w[:, 3]), 0, 1))).max(); ac = np.linalg.norm(np.diff(v, axis=0), axis=1); q2.append((ac**2).mean())
            if gi > G: G, bg = gi, hb[c['target']['node']]
            if ac.max() > T: T, bt = ac.max(), hb[c['target']['node']]
        D.setdefault(a['name'], []).append((G, bg, T, bt, np.sqrt(np.mean(q2))))
json.dump({k: [max(x[0] for x in v), max(x[2] for x in v), max(x[4] for x in v)] for k, v in D.items()}, open('_dados/atual.json', 'w'))
for k, v in D.items(): print(f'{k:20s}', *['giro %5.1f %-12s tranco %5.1f %-12s |' % (x[0], x[1][:12], x[2], x[3][:12]) for x in v])
