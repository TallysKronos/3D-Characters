"""Quatro apoios para um bipede de Torto (Breuivo, 1062): prende as maos no chao por conta exata e monta clipes que misturam o de pe com o de quatro.
maos(m, pn, pose, alvos): alvos = {'E': (para fora, altura, frente, giro do punho em graus)} em metros do mundo, no pulso."""
import numpy as np
from lowpoly import V, uni, qmul, quat
from anima import roda, pes, Pernas
from corpos import aponta, inv, onde, vira
from voo_vivo import mistura
def q_(v): return tuple(v) if len(v) == 4 else quat(v)
def lugar(m, pn, pose, osso):
    """Como `onde`, contando tambem o quanto a pose abaixa o corpo."""
    T, G = onde(m, pn, dict(pose), osso); return T - V(0, pose.get('baixa', 0) * pn.L, 0), G
def maos(m, pn, pose, alvos, polo=(.55, .10, -1.), peso=1., guina=78., unhas=()):
    """Leva cada pulso ao alvo. polo = para onde o cotovelo dobra (x para fora). peso mistura com o braco que a pose ja tinha. guina vira o dorso da mao para a frente. unhas: pontas da mao esquerda, do pulso, em metros: o pulso nunca desce a ponto de elas furarem o chao."""
    R = dict(pose); o = {n[0]: V(*n[2]) for n in m.ossos}; T0, GT = lugar(m, pn, dict(pose), 'tronco')
    for l, (fora, alt, fr, pul) in alvos.items():
        e = 1 if l == 'E' else -1; s = '_' + l; GM = qmul(quat((pul, 0, 0)), quat((0, -guina * e, 0))); alt = max([alt] + [-roda(GM, V(e * q[0], q[1], q[2]))[1] for q in unhas]); S_ = T0 + roda(GT, o['braco' + s] - o['tronco']); la = np.linalg.norm(o['antebraco' + s] - o['braco' + s]); lb = np.linalg.norm(o['mao' + s] - o['antebraco' + s]); t = V(e * fora, alt, fr) - S_; D = np.linalg.norm(t); d = float(np.clip(D, abs(la - lb) * 1.05, (la + lb) * .997)); u = t / D
        c = (la * la + d * d - lb * lb) / (2 * d); h = np.sqrt(max(0, la * la - c * c)); k = V(polo[0] * e, polo[1], polo[2]); k = uni(k - u * (k @ u)); E = u * c + k * h; x = V(e, 1, 1); f = lambda v: tuple(roda(inv(GT), uni(v)) * x)
        r = aponta(m, l, f(E), f(u * d - E)); W = qmul(GT, qmul(r['braco' + s], r['antebraco' + s])); r['mao' + s] = qmul(inv(W), GM)
        for n, v in r.items(): R[n] = mistura(q_(pose.get(n, (0, 0, 0))), v, peso) if peso < 1 else v
    return R
def falta(m, pn, pose, alvos, unhas=(), guina=78.):
    """Quanto o corpo precisa descer, em metros, para as maos que pisam alcancarem o chao."""
    o = {n[0]: V(*n[2]) for n in m.ossos}; T0, GT = lugar(m, pn, dict(pose), 'tronco'); f = 0.
    for l, (fora, alt, fr, pul) in alvos.items():
        e = 1 if l == 'E' else -1; s = '_' + l; GM = qmul(quat((pul, 0, 0)), quat((0, -guina * e, 0))); chao = max([-roda(GM, V(e * q[0], q[1], q[2]))[1] for q in unhas] or [alt]); w = float(np.clip(1 - (alt - chao) / .08, 0, 1))
        S_ = T0 + roda(GT, o['braco' + s] - o['tronco']); L = .985 * (np.linalg.norm(o['antebraco' + s] - o['braco' + s]) + np.linalg.norm(o['mao' + s] - o['antebraco' + s])); h = np.hypot(e * fora - S_[0], fr - S_[2]); f = max(f, w * (S_[1] - chao - np.sqrt(max(0., L * L - h * h))))
    return f
def clipe(m, nome, dur, pose, alvos=None, peso=None, unhas=()):
    """pose(f), alvos(f), peso(f) -> clipe assado quadro a quadro, com pes e maos presos."""
    pn = Pernas(m); nm = {o[0] for o in m.ossos} | {'pos', 'salto'}
    def f(t):
        P = pose(t); w = 1. if peso is None else float(peso(t))
        if alvos and w > 0 and unhas and not P.get('salto'):
            for _ in range(1): P = {**P, 'baixa': P.get('baixa', 0) + w * min(.14, falta(m, pn, P, alvos(t), unhas)) / pn.L}
        if alvos and w > 0: P = maos(m, pn, P, alvos(t), peso=w, unhas=unhas)
        return {o: v for o, v in pn.resolve(dict(P)).items() if o in nm}
    m.anim(nome, dur, f)
def trilha(*K):
    """(f, (a, b, ...)) -> funcao suave que passa por todos os pontos."""
    F = [k[0] for k in K]; Q = np.array([k[1] for k in K], float)
    def f(t):
        i = int(np.clip(np.searchsorted(F, t, 'right') - 1, 0, len(F) - 2)); w = np.clip((t - F[i]) / (F[i + 1] - F[i]), 0, 1); w = w * w * (3 - 2 * w); return tuple(Q[i] * (1 - w) + Q[i + 1] * w)
    return f
