"""Mede cada clipe quadro a quadro, com a malha inteira deformada. uso: python medir.py nome
giro = maior giro de um osso num quadro (graus); tranco = maior mudanca de giro entre dois quadros seguidos; emenda = pior salto da malha entre o fim e o comeco (mm);
chao = ponto mais baixo (mm); perna/braco/bolsa = quanto o pano entra na perna, o braco no tronco e a mao na bolsa (mm, pior quadro, e quantos quadros passam de 8 mm)"""
import sys, pickle, json, numpy as np, animar, colide
AQ = animar.AQ
def grupo(C, *nm): return np.isin(C.dono, [C.ix[b] for b in nm if b in C.ix])
def mede(n):
    C = animar.Corpo(n); o = pickle.load(open(f'{AQ}/_dados/{n}_final.pkl', 'rb')); ix = C.ix; res = {}; B = colide.Corpos(C); kc = np.nonzero(grupo(C, *[f'{l}Coat{s}{i}' for l in ('Left', 'Right') for s in animar.SEG for i in (1, 2)]))[0]; todos = np.arange(0, len(C.V), 2); corpo = ~np.isin(C.dono, [i for b, i in ix.items() if 'Hair' in b])[todos]
    # o que ja encosta no repouso nao conta
    for nome, (t, Q, H, W0, ex) in o.items():
        R = animar.q2m(Q); W, P = C.mundo(R, H); d = np.degrees(2*np.arccos(np.clip(abs((Q[1:]*Q[:-1]).sum(-1)), 0, 1))); vet = np.array([[2*np.degrees(np.sign(q[3]) *q[:3]) for q in fr] for fr in np.stack([qmul(Q[1:, j], Q[:-1, j]) for j in range(Q.shape[1])], 1)]); ac = np.linalg.norm(np.diff(vet, axis=0), axis=-1); X = C.pele(W, P, todos); r = dict(giro=[round(float(d.max()), 1), C.ordem[int(d.max(0).argmax())], int(d.max(1).argmax())], tranco=[round(float(ac.max()), 1), C.ordem[int(ac.max(0).argmax())], int(ac.max(1).argmax())], suave=round(float(np.sqrt((ac**2).mean())), 2), chao=round(float(X[:, corpo, 1].min()*1000), 1))
        if ex.get('repete'): r['emenda'] = round(float(np.linalg.norm(X[0]-X[-1], axis=1).max()*1000), 2)
        Xc = C.pele(W, P, kc); pe = np.stack([q.fundo(W, P, Xc) for q in B.perna]).max(0).max(1); M = [C.pele(W, P, k) for k in B.mao.values()]; br = np.stack([q.fundo(W, P, Y).max(1) for q in B.tronco for Y in M]).max(0); bo = np.stack([B.bolsa(W, P, Y).max(1) for Y in M]).max(0); mu = np.zeros(len(t))
        if 'parede' in ex: rz = np.array(ex.get('raiz', [[0, 0]]*len(t))); mu = colide.fora(X, None, (-ex['parede']+rz[:, 0], np.full(len(t), ex.get('borda', 9.))-rz[:, 1])).max(1)
        for nm, x in (('perna', pe), ('braco', br), ('bolsa', bo), ('parede', mu)): r[nm] = [round(float(x.max()*1000), 1), int((x > .008).sum()), int(x.argmax())]
        r['quadros'] = len(t); res[nome] = r
    json.dump(res, open(f'{AQ}/_dados/{n}_medida.json', 'w'), indent=1); print('==', n); at = json.load(open(f'{AQ}/_dados/atual.json'))
    for c, r in res.items(): h = at.get(c); print(f"{c:20s} giro {r['giro'][0]:5.1f} {r['giro'][1][:13]:13s}@{r['giro'][2]:<3d} tranco {r['tranco'][0]:5.1f} {r['tranco'][1][:13]:13s}@{r['tranco'][2]:<3d} (hoje {h[0]:5.1f} {h[1]:5.1f}) " % () if h else f"{c:20s} giro {r['giro'][0]:5.1f} tranco {r['tranco'][0]:5.1f} (hoje nao tem) ", end=''); print('emenda', r.get('emenda', '-'), 'chao', r['chao'], ' '.join(f'{k} {r[k][0]:.0f}mm x{r[k][1]} @{r[k][2]}' for k in ('perna', 'braco', 'bolsa', 'parede') if r[k][0] > 4), 'de', r['quadros'])
def qmul(a, b):                                        # a * conj(b)
    x1, y1, z1, w1 = a.T; x2, y2, z2, w2 = b.T; x2, y2, z2 = -x2, -y2, -z2; q = np.stack([w1*x2+x1*w2+y1*z2-z1*y2, w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2, w1*w2-x1*x2-y1*y2-z1*z2], 1); return q
if __name__ == '__main__': mede(sys.argv[1])
