"""Montaria: liga o soulmonster que carrega e o tamer que vai sentado.

    python mascotes/montaria.py                mede a montaria e grava leve/montaria.json (onde a mao do tamer segura, quadro a quadro)
    bash leve/animar.sh _leve                  refaz os clipes dos tamers, que leem essa tabela
    python mascotes/montaria.py --confere      mede o encaixe de cada tamer: assento, mao, e quanto o corpo entra na montaria

No jogo: 1) a montaria usa a 'escala' do extras; 2) o tamer vira filho do osso 'assento', sem giro nem deslocamento, com escala 1/escala; 3) os dois clipes
(espera + montado, andar + montado_andar, correr + montado_correr) tem a mesma duracao: comece juntos e misture juntos.
Medidas em metros, no referencial do tamer: origem no assento, x = direita dele, -z = frente."""
import glob, json, os, sys
import numpy as np
import carinho as c
AQUI = os.path.dirname(os.path.abspath(__file__)); TAB = os.path.join(AQUI, '..', 'leve', 'montaria.json'); ARQ = os.path.join(AQUI, 'dex', '505_elyntros_montaria.glb'); PEGA = ((-.40, .33, .20), (-.30, .24, .12))      # perto daqui, no alto da ombreira; quem tem braco curto usa o segundo
class Monta(c.Mon):
    def __init__(s, f=ARQ): super().__init__(f); s.ia = s.nome.index('assento'); s.K = s.an['espera']['extras']['escala']; s.dono = np.array([s.nome[j] for j in s.J])[s.Jv[np.arange(len(s.P)), s.W.argmax(1)]]
    def visto(s, clipe, t): po = s.pose(clipe, t); R, p = s.mundo(po)[s.ia]; return ((s.pele(po) - p) @ R) * s.K, p * s.K
    def tempos(s, clipe): d = max(float(s.le(q['input']).max()) for q in s.an[clipe]['samplers']); return np.linspace(0, d, round(d * 30) + 1)
def tabela():
    m = Monta(); V, _ = m.visto('espera', 0); T = V[m.T]; cen = T.mean(1); n = c.un(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])); k = (m.dono[m.T[:, 0]] == 'braco_D') & (n[:, 1] > .45); I = [np.nonzero(k)[0][np.linalg.norm(cen[k] - g, axis=1).argmin()] for g in PEGA]; o = {}
    for a, e in ((a, m.an[a]['extras']) for a in ('espera', 'andar', 'correr')):
        ts = m.tempos(a); L = [m.visto(a, t) for t in ts]; q = [[v[m.T[i]] for v, _ in L] for i in I]
        o[e['tamer']] = dict(t=[round(float(t), 4) for t in ts], mao=[[np.round(x.mean(0), 4).tolist() for x in r] for r in q], normal=[[np.round(c.un(np.cross(x[1] - x[0], x[2] - x[0])), 3).tolist() for x in r] for r in q], sobe=[round(float(p[1]), 4) for _, p in L], lado=[round(float(p[0]), 4) for _, p in L])
    json.dump(o, open(TAB, 'w'), separators=(',', ':')); print('mao em', [r[0] for r in o['montado']['mao']], 'normal', [r[0] for r in o['montado']['normal']], {k: (len(v['t']), round(float(np.ptp(v['sobe'])), 3)) for k, v in o.items()})
def confere():
    m = Monta(); ruim = 0
    for f in sorted(glob.glob(os.path.join(c.LEVE, '*_leve.glb'))):
        t = c.Arq(f); hb = {b['bone']: b['node'] for b in t.G['extensions']['VRM']['humanoid']['humanBones']}; G = 1.35 if os.path.basename(f)[:4] in ('rubi', 'bent') else 1.; r = np.array([q * (G if i in (0, 1, 4, 5) else 1) for i, (_, _, q) in enumerate(c.CAPS)])
        for a, e in ((a, m.an[a]['extras']['tamer']) for a in ('espera', 'andar', 'correr')):
            ts = m.tempos(a)[::max(1, len(m.tempos(a)) // 12)]; tb = json.load(open(TAB))[e]; pen, mao = {}, []
            for x in ts:
                V, _ = m.visto(a, x); P = np.r_[V, V[m.T].mean(1)]; dn = np.r_[m.dono, m.dono[m.T[:, 0]]]; k = np.abs(P).max(1) < 1.6; P, dn = P[k], dn[k]; M = t.mundo(t.pose(e, x)); J = {k: M[i][1] for k, i in hb.items()}; J['topo'] = J['head'] + M[hb['head']][0] @ [0, .13, 0]
                for (p, q, _), ra in zip(c.CAPS, r):
                    if q in ('leftHand',): continue
                    C = np.array([[J.get(p, J['head']), J.get(q, J['head'])]]); c0, d = C[0][0], C[0][1] - C[0][0]; u = np.clip((P - c0) @ d / max(d @ d, 1e-9), 0, 1); w = ra - np.linalg.norm(P - c0 - u[:, None] * d, axis=1); i = w.argmax(); pen[q] = max(pen.get(q, (-9, '')), (w[i], dn[i]))
                mao.append(min(np.linalg.norm(J['leftHand'] - np.array(r[int(np.abs(np.array(tb['t']) - x).argmin())])) for r in tb['mao']))
            pi = ', '.join('%s %d %s' % (k, v * 1000, o) for k, (v, o) in pen.items() if v > .012); print('%-11s %-15s pulso a %3.0f-%3.0f mm do apoio; entra mm: %s' % (os.path.basename(f)[:-9], e, min(mao) * 1000, max(mao) * 1000, pi))
if __name__ == '__main__': confere() if '--confere' in sys.argv else tabela()
