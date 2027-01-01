"""Nivel 2: coreografia por tipo de corpo, no jeito aprovado do Veuprumo. Escreve uma vez, serve a todos do tipo. Rode de dentro de mascotes/:
    python ferramentas/coreo.py <pasta de saida> <tipo> [modelo ...]        (tipo de tecnicas/relatorio.csv)
De cada modelo ficam: a base da espera, o golpe proprio (bracos e arma), a passada, a pose final da queda e as duracoes. O corpo por baixo e novo:
curvas em cadeia que nao param no meio, pes presos com dois ossos e passo de verdade, pancada que desce pela coluna, queda em dois tempos.
Corrija a coreografia ou o TIPO, nunca mon por mon. O que passe.py ja faz (vitoria, natural, reacao) continua dele."""
import csv, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from passe import *
from passe import _trata
ARMA = re.compile(r'espada|lanca|foice|martelo|cajado|vara|cruz|escudo|haste|bastao|arma|remo|chave|cetro|sabre|prato|foguete|leque'); SOLTO = re.compile(r'cauda|rabo|fita|capa|laco|pano|borla|manto|faixa|saia|babado|ten|fio|orelha|crista|juba|topete|antena|pingo|pinga|gota|sino|cacho|vela|pipa|tufo|veu|gola|franja|couro|aba|gio')
# energia do corpo por tipo: quanto o tronco mexe, quanto o corpo afunda, tamanho do passo do golpe, balanco do andar
E_ = lambda corpo, peso, bote, ginga: dict(corpo=corpo, peso=peso, bote=bote, ginga=ginga)
TIPO = dict(guerreiro=E_(1., 1., 1., 1.), conjurador=E_(.8, .7, .45, .8), acrobata=E_(1.15, .9, 1.1, 1.2), bruto=E_(1.1, 1.5, .9, 1.3), rapina=E_(.9, .8, .8, 1.), quique=E_(1., 1., .8, 1.2), travesso=E_(1.1, .9, .9, 1.3),
    cacador=E_(1., .9, 1., 1.), pesado=E_(.95, 1.35, .8, 1.15), nadador=E_(1.1, .8, .8, 1.1), serpente=E_(1., .9, .8, 1.), coice=E_(.9, .9, 1., .9), inseto=E_(.6, .5, .6, .5))
grau = np.radians
def giro(p, y=0., r=0.): p, y, r = np.broadcast_arrays(p, y, r); return qm(eixo((0, 1, 0), grau(y)), qm(eixo((1, 0, 0), grau(p)), eixo((0, 0, 1), grau(r))))
def mista(a, b, w): b = np.where((a * b).sum(-1, keepdims=True) < 0, -b, b); return un(a + (b - a) * np.asarray(w)[..., None])
def degrau(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
CADEIA = dict(raiz=-.6, quadril=-1.2, tronco=0., cabeca=1.4, queixo=.4, bE=.8, bD=.8, aE=1.8, aD=1.8, asa=1.6); PANCADA = dict(raiz=.9, quadril=1.5, tronco=.5, cabeca=-.4, queixo=0., bE=1.2, bD=1.2, aE=2.2, aD=2.2, asa=1.6)
class Duplo(Corpo):
    def __init__(s, p):
        super().__init__(p); s.an = {a['name']: a for a in s.g['animations']}; s.raiz = s.ordem[0]; z = np.zeros(1); s.Qb, s.Xb = s.clipe(s.an['espera'], z); s.Rb, s.Pb = s.mundo(s.Qb, s.Xb)
        s.L_ = s.patas(); s.perna = float(np.mean([np.linalg.norm(s.Xb[b][0]) + np.linalg.norm(s.Xb[c][0]) for _, b, c in s.L_] or [0.])); s.mem = {i for l in s.L_ for i in l}
        s.sub = {i: [i] for i in s.J}
        for i in reversed(s.ordem):
            if s.pai.get(i) in s.sub: s.sub[s.pai[i]] += s.sub[i]
        s.osso = {n: s.id[n] for n in ('tronco', 'cabeca', 'queixo') if n in s.id and s.id[n] in s.J}; s.arma = {}
        for n in ('braco', 'antebraco'):
            for l in 'ED':
                if n + '_' + l in s.id: s.osso[n[0] + ('' if n == 'braco' else '') + l if n == 'braco' else 'a' + l] = s.id[n + '_' + l]
        s.lado = {l: (1. if s.Pb[s.osso['b' + l]][0, 0] >= 0 else -1.) for l in 'ED' if 'b' + l in s.osso and s.osso['b' + l] not in s.mem}
        for l in s.lado: s.arma[l] = any(ARMA.match(s.nome[i]) for i in s.sub[s.osso['b' + l]])
        for l in s.L_:                                  # bota e dedos separados contam como pe
            N_ = [gv(qi(s.Rb[l[2]]), gv(s.Rb[j], s.nuvem[j]) + s.Pb[j] - s.Pb[l[2]]) for j in s.sub[l[2]] if j in s.nuvem and not SOLTO.match(s.nome[j])]
            if N_: s.nuvem[l[2]] = np.concatenate(N_)
        s.pesub = {j for l in s.L_ for j in s.sub[l[2]]}; s.solto = [i for i in s.ordem if SOLTO.match(s.nome[i]) and i not in s.mem]; s.asas = [i for i in s.J if re.match(r'asa_?[ED]?$|asa1?_[ED]$', s.nome[i])]; s.rijo = [i for i in s.nuvem if i not in s.solto and not ARMA.match(s.nome[i]) and i not in s.mem and i not in s.pesub]
        s.duro = {i: float(np.max(np.linalg.norm(s.nuvem[i], axis=1))) for i in s.nuvem}
    def patas(s): L = [l for l in s.pernas() if s.nome[l[2]].startswith('pe_')]; assert len(L) == 2, 'nao tem duas pernas'; return sorted(L, key=lambda l: -s.Pb[l[2]][0, 0])
    def dur(s, n): return max(float(s.A(m['input'])[-1, 0]) for m in s.an[n]['samplers'])
    def gira(s, Q, i, D, R=None):
        """Soma um giro dado nos eixos do corpo (x = lado, y = cima, z = frente), seja qual for o eixo do osso."""
        p = s.pai.get(i); r = (s.Rb if R is None else R)[p] if p in s.Rb else np.array([[0, 0, 0, 1.]]); Q[i] = un(qm(qi(r), qm(D, qm(r, Q[i]))))
    def corpo(s, t, K, atr=CADEIA, laco=False, base=None):
        """K = [(quadro, {canal: valores})]. Cada canal e uma curva continua, com o atraso dele na cadeia."""
        n = len(t); f = t * FPS; F = f[-1]; Q, X = base if base else ({i: np.repeat(s.Qb[i], n, 0) for i in s.J}, {i: np.repeat(s.Xb[i], n, 0) for i in s.J}); Q, X = dict(Q), {i: v.copy() for i, v in X.items()}; T = np.array([k[0] for k in K], float); e = np.clip(np.minimum(f, F - f) / (.14 * F), 0, 1); e = e * e * (3 - 2 * e)
        def c(nome, m=3):
            V = np.array([(tuple(np.atleast_1d(k[1].get(nome, 0.))) + (0.,) * m)[:m] for k in K], float); return macia(T, V, np.clip(f - atr.get(nome, 0) * e, 0, F)).T
        x, y, z = c('raiz'); X[s.raiz] += np.stack([x, y, z], 1) * s.perna; Q[s.raiz] = qm(giro(*c('quadril')), Q[s.raiz])
        for o in ('tronco', 'cabeca'):
            if o in s.osso and s.osso[o] != s.raiz: s.gira(Q, s.osso[o], giro(*c(o)))
        if 'queixo' in s.osso: s.gira(Q, s.osso['queixo'], giro(c('queixo', 1)[0]))
        for l, sg in s.lado.items():
            fr, ab, to = c('b' + l); k = .55 if s.arma[l] else 1.; s.gira(Q, s.osso['b' + l], giro(-fr * k, to * sg * k, ab * sg * k))
            if 'a' + l in s.osso: s.gira(Q, s.osso['a' + l], giro(-c('a' + l, 1)[0] * k))
        ab = c('asa', 1)[0]
        for i in s.asas: s.gira(Q, i, eixo((0, 0, 1), grau(ab) * (1 if s.Pb[i][0, 0] >= 0 else -1)))
        return Q, X
    def apoia(s, i, R, lift):
        """Altura do tornozelo para a sola (qualquer angulo) ficar a 'lift' do chao."""
        L = s.nuvem.get(i)
        if L is None: return s.Pb[i][0, 1] + lift
        y0 = min(float((gv(s.Rb[i][:, None], L[None]) + s.Pb[i][:, None])[..., 1].min()), .01 * s.H); return y0 + lift - gv(R[:, None], L[None])[..., 1].min(1)
    def passos(s, t, P_):
        """P_ = {0 ou 1: [(q0, q1, (x, z) final em pernas a partir da base, altura)]}; 0 = pe do lado +x."""
        f = t * FPS; alvo, Rp = {}, {}
        for k, (a, b, i) in enumerate(s.L_):
            x = np.zeros((len(t), 2)); al = np.zeros(len(t)); inc = np.zeros(len(t)); ant = np.zeros(2)
            for q0, q1, d, h in P_.get(k, []):
                u = np.clip((f - q0) / (q1 - q0), 0, 1); d = np.array(d, float); m = degrau(degrau(u) * .5 + u * .5); x += (d - ant) * m[:, None]; al += h * np.sin(np.pi * u) ** 2; sg = np.sign((d - ant)[1]) or 1; inc += sg * (18 * np.sin(np.pi * np.clip(u / .6, 0, 1)) ** 2 - 9 * np.sin(np.pi * np.clip((u - .55) / .45, 0, 1)) ** 2) * min(1, np.linalg.norm(d - ant) / .15); ant = d
            Rp[i] = qm(giro(inc), np.repeat(s.Rb[i], len(t), 0)); y = s.apoia(i, Rp[i], al * s.perna); alvo[i] = np.stack([s.Pb[i][0, 0] + x[:, 0] * s.perna, y, s.Pb[i][0, 2] + x[:, 1] * s.perna], 1)
        return alvo, Rp
    def pisa(s, Q, X, alvo, Rp, laco=False, forca=None):
        """Dois ossos; o joelho dobra sempre para o lado da base; o quadril cede quando a perna nao alcanca."""
        Q0 = dict(Q)
        for _ in range(3):
            R, P = s.mundo(Q, X); fa = np.zeros(len(X[s.raiz]))
            for a, b, i in s.L_: l = np.linalg.norm(X[b][0]) + np.linalg.norm(X[i][0]); l0 = max(np.linalg.norm(s.Pb[i] - s.Pb[a]), .975 * l); d = alvo[i] - P[a]; h2 = (d[:, [0, 2]] ** 2).sum(1); fa = np.maximum(fa, -d[:, 1] - np.sqrt(np.maximum(l0 * l0 - h2, (.3 * l) ** 2)))
            if fa.max() < 1e-4 * s.H: break
            k = np.hanning(7); k /= k.sum(); g = np.array([fa[max(0, i - 1):i + 2].max() for i in range(len(fa))]); g = np.convolve(np.pad(g[:-1], 3, 'wrap') if laco else np.pad(g, 3, 'edge'), k, 'valid'); g = np.r_[g, g[:1]] if laco else g; X[s.raiz][:, 1] -= np.maximum(g, fa)
        R, P = s.mundo(Q, X)
        for a, b, i in s.L_:
            la, lb = np.linalg.norm(X[b][0]), np.linalg.norm(X[i][0]); h = P[a]; pp = R[s.pai[a]]; r0 = s.Rb[s.pai[a]]; J0 = gv(qi(r0), s.Pb[b] - s.Pb[a]); F0 = gv(qi(r0), s.Pb[i] - s.Pb[a]); j0, f0 = J0[0], F0[0]; e0 = un(f0); do = j0 - e0 * (j0 @ e0); fr = gv(qi(r0), np.array([[0, 0, 1.]]))[0]; do = do if np.linalg.norm(do) > .06 * s.perna else (fr * (1 if do @ fr >= -.01 * s.perna else -1))
            v = alvo[i] - h; d = np.clip(np.linalg.norm(v, axis=1), abs(la - lb) * 1.02, (la + lb) * .9995); u = un(v); po = gv(pp, np.repeat(un(do)[None], len(v), 0)); po = un(po - u * (po * u).sum(1, keepdims=True)); c = (la * la + d * d - lb * lb) / (2 * d); j = h + u * c[:, None] + po * np.sqrt(np.maximum(la * la - c * c, 0))[:, None]; pe = h + u * d[:, None]
            Ra = R[a]; Ra = qm(entre(gv(Ra, X[b]), j - h), Ra); Rb_ = qm(Ra, Q[b]); Rb_ = qm(entre(gv(Rb_, X[i]), pe - j), Rb_); w = 1. if forca is None else forca; A_, B_, C_ = un(qm(qi(pp), Ra)), un(qm(qi(Ra), Rb_)), un(qm(qi(Rb_), Rp[i])); Q[a], Q[b], Q[i] = [liga(mista(q0, q1, w * np.ones(len(v)))) for q0, q1 in ((Q0[a], A_), (Q0[b], B_), (Q0[i], C_))]
        return Q, X
    def molas(s, Q, X, t, forca=1., laco=False):
        """Cauda, capa e fitas seguem o corpo com atraso, molas de verdade em vez de pose."""
        R, P = s.mundo(Q, X); n = len(t)
        for i in s.solto:
            p = s.pai.get(i)
            if p not in R or i not in s.nuvem: continue
            w = np.zeros((n, 3)); q = qm(R[p][1:], qi(R[p][:-1])); q = q * np.where(q[:, 3:] < 0, -1, 1); w[1:] = np.degrees(2 * q[:, :3]); c = s.nuvem[i].mean(0); dr = un(gv(R[i], np.repeat(c[None], n, 0))); v = np.zeros((n, 3)); v[1:] = np.diff(P[i], axis=0) / s.H; al = -.9 * w - np.cross(dr, v) * 420 * .35; al = np.clip(al, -16, 16) * forca * (.35 if s.nome[i].startswith('orelha') else .8); x = np.zeros((n, 3)); a = b = np.zeros(3)
            for volta in range(2 if laco else 1):
                for f in range(n): b = b + (al[f] * 1.6 - a) * .16 - b * .42; a = a + b; x[f] = a
            if not laco: x *= degrau((t[-1] - t) / (.2 * t[-1]))[:, None]; x *= degrau(t / (.08 * t[-1]))[:, None]
            loc = gv(qi(R[p]), x); an = np.linalg.norm(loc, axis=1); Q[i] = un(qm(eixo(un(loc), grau(an)), Q[i]))
        return Q
    def chao(s, Q, X, piso=0., pes=False):
        """Corpo (sem pes, arma e panos) nao atravessa o chao."""
        R, P = s.mundo(Q, X); y = np.min([(gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None])[..., 1].min(1) for i in s.rijo + ([l[2] for l in s.L_ if l[2] in s.nuvem] if pes else [])], 0); f = np.maximum(0, piso - y)
        if f.max() > 1e-4 * s.H: k = np.hanning(7); k /= k.sum(); g = np.array([f[max(0, i - 3):i + 4].max() for i in range(len(f))]); X[s.raiz][:, 1] += np.convolve(np.pad(g, 3, 'edge'), k, 'valid')
        return Q, X
    def ergue(s, Q, X, livre):
        """Arma comprida que entraria no chao: o ombro levanta o que falta, macio."""
        for l in s.lado:
            ar = [i for i in s.sub[s.osso['b' + l]] if i in s.nuvem and ARMA.match(s.nome[i])]
            for _ in range(3 if ar else 0):
                R, P = s.mundo(Q, X); N_ = np.concatenate([gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None] for i in ar], 1); k = N_[..., 1].argmin(1); p = N_[np.arange(len(k)), k]; o = s.osso['b' + l]; v = p - P[o]; r = np.maximum(np.linalg.norm(v[:, [0, 2]], axis=1), .15 * s.H); f = np.clip((min(livre, -.008 * s.H) - p[:, 1]) / r, 0, .6)
                if f.max() < .004: break
                h = np.hanning(9)[1:-1]; h /= h.sum(); f = np.convolve(np.pad(np.array([f[max(0, i - 2):i + 3].max() for i in range(len(f))]), 3, 'edge'), h, 'valid'); ex = un(np.cross(v * [1, 0, 1], [0, 1., 0])); pp = R[s.pai[o]]; Q[o] = un(qm(qi(pp), qm(eixo(ex, f), qm(pp, Q[o]))))
        return Q, X
    def sola(s, Q, X, laco=False):
        """Depois de tudo: perna, bota ou corpo ainda abaixo do chao sobe o que falta."""
        for _ in range(3):
            R, P = s.mundo(Q, X); al, Rp, pior = {}, {}, 0.; n = len(X[s.raiz]); h = np.hanning(7); h /= h.sum(); sua = lambda f: np.convolve(np.pad(np.array([f[max(0, i - 1):i + 2].max() for i in range(n)]), 3, 'wrap' if laco else 'edge'), h, 'valid')
            for a, b, i in s.L_:
                y = np.min([(gv(R[j][:, None], s.nuvem[j][None]) + P[j][:, None])[..., 1].min(1) for j in {b, *s.sub[i]} if j in s.nuvem and j not in s.solto] or [np.zeros(n)], 0); f = np.maximum(0, -.004 * s.H - y); pior = max(pior, f.max()); g = np.maximum(sua(f), f) if f.max() > 0 else f; al[i] = P[i] + np.stack([0 * g, g, 0 * g], 1); Rp[i] = R[i]
            y = np.min([(gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None])[..., 1].min(1) for i in s.rijo], 0); f = np.maximum(0, -.004 * s.H - y); pior = max(pior, f.max())
            if pior < .002 * s.H: break
            if f.max() > 0: X[s.raiz][:, 1] += np.maximum(sua(f), f)
            Q, X = s.pisa(Q, X, al, Rp, laco)
        return Q, X
    def alisa(s, Q, lim=42.):
        for i in s.J:
            if i in s.solto: continue
            q = liga(Q[i])
            for _ in range(12):
                a = np.degrees(2 * np.linalg.norm(np.diff(q, 2, axis=0), axis=1)); j = np.flatnonzero(a > lim)
                if not len(j): break
                m = np.zeros(len(q)); [m.__setitem__(slice(max(1, x - 1), min(len(q) - 1, x + 4)), .7) for x in j]; g = q.copy(); g[1:-1] = .25 * q[:-2] + .5 * q[1:-1] + .25 * q[2:]; q = un(q + (g - q) * m[:, None])
            Q[i] = q
        return Q
    def quadros(s, n): T = s.dur(n); return np.linspace(0, T, max(2, round(T * FPS)) + 1)
class Quatro(Duplo):
    """Quatro patas (ou seis). L_ = frente +x, frente -x, tras +x, tras -x, meias. Nao tem bracos: a mao e pata."""
    mao_max = .40
    def pernas(s): return super().pernas() + [(s.id['meia_' + l], s.id['meia2_' + l], s.id['meia3_' + l]) for l in 'ED' if 'meia3_' + l in s.id]
    def patas(s):
        g = {k: sorted([l for l in s.pernas() if s.nome[l[2]].startswith(k)], key=lambda l: -s.Pb[l[2]][0, 0]) for k in ('mao_', 'pe_', 'meia3_')}; assert len(g['mao_']) == len(g['pe_']) == 2, 'nao tem quatro patas'; s.vao = abs(float(np.mean([s.Pb[l[0]][0, 2] for l in g['mao_']]) - np.mean([s.Pb[l[0]][0, 2] for l in g['pe_']]))); return g['mao_'] + g['pe_'] + g['meia3_']
    def assenta(s, Q, X):
        """Pose final da queda: o corpo encosta no chao; de barriga, as patas pousam esticadas; de lado, so acompanham o corpo."""
        q0, x0 = {i: v[-1:].copy() for i, v in Q.items()}, {i: v[-1:].copy() for i, v in X.items()}; per = {j for l in s.L_ for j in l} | {j for l in s.L_ for j in s.sub[l[2]]}; corpo = [i for i in s.rijo if i in s.nuvem and i not in per and i not in s.solto]
        def baixo(R, P, L): return min(float((gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None])[..., 1].min()) for i in L)
        R, P = s.mundo(q0, x0); g = baixo(R, P, corpo); de_pe = float(gv(qm(R[s.raiz], qi(s.Rb[s.raiz])), np.array([[0, 1., 0]]))[0, 1]) > .75; pata = {l[2]: baixo(R, P, [l[2]]) for l in s.L_ if l[2] in s.nuvem}
        if g < .03 * s.H: return Q, X
        q1, x1 = {i: v.copy() for i, v in q0.items()}, {i: v.copy() for i, v in x0.items()}; cai = max(0., g - .004 * s.H); x1[s.raiz][:, 1] -= cai; R, P = s.mundo(q1, x1); alvo, Rp = {}, {}
        for a, b, i in s.L_:
            if not de_pe or pata.get(i, 0) - cai < .12 * s.H: Rp[i] = R[i].copy(); alvo[i] = P[i].copy(); alvo[i][:, 1] = np.maximum(P[i][:, 1], s.apoia(i, Rp[i], 0.)); continue
            Rp[i] = s.Rb[i].copy(); l = np.linalg.norm(x1[b][0]) + np.linalg.norm(x1[i][0]); y = s.apoia(i, Rp[i], 0.); d = (P[i] - P[a])[0, [0, 2]]; b0 = (s.Pb[i] - s.Pb[a])[0, [0, 2]]
            if np.linalg.norm(d) < .25 * l: d = b0 + np.array([np.sign(s.Pb[a][0, 0]) * .3 * l, 0])
            d = d / max(np.linalg.norm(d), 1e-6) * np.sqrt(max((.94 * l) ** 2 - float(y[0] - P[a][0, 1]) ** 2, (.2 * l) ** 2)); alvo[i] = np.array([[P[a][0, 0] + d[0], y[0], P[a][0, 2] + d[1]]])
        q1, x1 = s.pisa(q1, x1, alvo, Rp); R, P = s.mundo(q1, x1); f = baixo(R, P, [i for i in {*corpo, *per} if i in s.nuvem])
        if f < -.03 * s.H: x1[s.raiz][:, 1] += -.03 * s.H - f; R, P = s.mundo(q1, x1)
        if baixo(R, P, corpo) > g + .01 * s.H or x1[s.raiz][0, 1] > x0[s.raiz][0, 1] + .01 * s.H: return Q, X
        Q, X = {i: v.copy() for i, v in Q.items()}, {i: v.copy() for i, v in X.items()}
        for i in s.J: Q[i][-1:] = q1[i]; X[i][-1:] = x1[i]
        return Q, X
# ---------- a coreografia
def andar4(s, E):
    """Passo em quatro tempos (tras, frente do mesmo lado, tras, frente), trote em diagonal ou tripe de inseto: o ritmo e o do proprio mon."""
    t = s.quadros('andar'); n = len(t); Qo, Xo = s.clipe(s.an['andar'], t); Ro, Po = s.mundo(Qo, Xo); ph = t / t[-1]; z = [Po[l[2]][:, 2] for l in s.L_]; A = [np.ptp(v) / 2 for v in z]; am = float(np.mean(A[:4]))
    if am < .04 * s.perna or min(A[:4]) < .2 * am: return None
    fs = [-np.angle(np.fft.rfft(v[:-1])[1]) / (2 * np.pi) for v in z]; h = fs[2]; ft = (fs[0] - h) % 1; anda = .12 < ft < .38 or .62 < ft < .88; ft = .25 if anda else .5 if .38 <= ft <= .62 else 0.; fF = h + ft; fs = [fF, fF + .5, h, h + .5] + [h + .5, h][:len(s.L_) - 4]; AP = .66 if anda else .56; am = min(am, .46 * s.perna); g = E['ginga'] * float(np.clip(am / (.26 * s.perna), .45, 1.2))
    Q = {i: v.copy() for i, v in Qo.items()}; X = {i: v.copy() for i, v in Xo.items()}
    for i in [s.raiz, *s.osso.values()]:
        if i not in s.mem: q = liga(Qo[i]); Q[i] = np.repeat(un(q[:-1].mean(0))[None], n, 0)
    X[s.raiz] = np.repeat(X[s.raiz][:-1].mean(0)[None], n, 0); alvo, Rp = {}, {}
    for k, (a, b, i) in enumerate(s.L_):
        u = np.mod(ph - fs[k] + .02, 1.); no = u >= AP; v = np.clip((u - AP) / (1 - AP), 0, 1); sai = -2 * am / AP * (1 - AP); zz = np.where(no, -am * (1 - v * v * (3 - 2 * v)) + sai * (v * (1 - v) ** 2 + v * v * (v - 1)) + am * v * v * (3 - 2 * v), am * (1 - 2 * u / AP)); fr = k < 2
        sobe = np.where(no, np.sin(np.pi * v ** .85) ** 2, 0) * (.17 if fr else .14) * min(1., am / s.perna / .3); inc = np.where(no, (34 if fr else 26) * (1 - degrau(v / .6)) - 8 * degrau((v - .5) / .5), (34 if fr else 26) * degrau((u / AP - .76) / .24) - 8 * (1 - degrau(u / AP / .14))) * min(1., am / (.28 * s.perna))
        Rp[i] = qm(giro(inc), np.repeat(s.Rb[i], n, 0)); alvo[i] = np.stack([np.full(n, s.Pb[i][0, 0] * .94), s.apoia(i, Rp[i], sobe * s.perna), (z[k].max() + z[k].min()) / 2 + zz], 1)
    c1 = lambda f, d=0.: np.cos(2 * np.pi * (ph - f - d)); s1 = lambda f, d=0.: np.sin(2 * np.pi * (ph - f - d)); bob = lambda f, d=0.: np.cos(4 * np.pi * (ph - f - AP / 2 - d)); B = (.022 if anda else .034) * g * E['peso'] ** .5; inclina = lambda d=0.: -np.degrees(np.clip((bob(fF, d) - bob(h, d)) * B * s.perna / max(s.vao, .5 * s.perna), -.09, .09))
    X[s.raiz] += np.stack([.030 * s1(h) * g, -.030 - .3 * B + B * bob(h), .010 * bob(h, .1) * g], 1) * s.perna; yq, yt = -5.5 * c1(h) * g, -5.5 * c1(fF, .02) * g; rq, rt = 2.8 * s1(h, .02) * g, 2.4 * s1(fF, .04) * g
    Q[s.raiz] = qm(giro(inclina(), yq, rq), Q[s.raiz])
    if 'tronco' in s.osso: s.gira(Q, s.osso['tronco'], giro(1.3 * bob(fF, .08) * g, yt - yq, rt - rq))
    if 'cabeca' in s.osso: s.gira(Q, s.osso['cabeca'], giro(-.8 * inclina(.03) - 2.6 * bob(fF, .16) * g, -.75 * yt + 1.2 * s1(fF, .1) * g, -.7 * rt))
    Q, X = s.pisa(Q, X, alvo, Rp, True); return t, {i: liga(q) for i, q in Q.items()}, X
def ataque4(s, E):
    """O golpe e o do mon; por baixo o corpo senta nas patas de tras, estica a coluna no golpe e volta."""
    a = s.an['ataque']
    for nv in range(3):
        _, t, (Q, X), *_r = _trata(s, a, nv)
        if not _r[-1]: break
    else: _trata(s, a, 1); Q, X = s.bruto
    Q = dict(Q); f = t * FPS; F = f[-1]; Qo, Xo = s.clipe(a, t); Ro, Po = s.mundo(Qo, Xo); q = [i for i in s.nuvem if i not in s.solto and (i in s.sub[s.osso['cabeca']] or i in {j for l in s.L_[:2] for j in s.sub[l[2]]})]; z = np.max([(gv(Ro[i][:, None], s.nuvem[i][None]) + Po[i][:, None])[..., 2].max(1) for i in q], 0); tc = float(np.clip(f[int(np.argmax(z * ((f > .15 * F) & (f < .8 * F))))], .25 * F, .65 * F))
    alto = max(float(np.ptp(Po[l[2]][:, 1])) for l in s.L_[:4]) / s.perna; gy = 0.
    for i in (s.raiz, s.osso['tronco'], s.osso['cabeca']): v = gv(Ro[i], np.array([[0, 0, 1.]])); gy = max(gy, np.degrees(np.ptp(np.unwrap(np.arctan2(v[:, 0], v[:, 2])))), np.degrees(np.ptp(np.unwrap(np.arctan2(v[:, 1], np.linalg.norm(v[:, [0, 2]], axis=1))))))
    k = E['corpo'] * float(np.clip(1.15 - gy / 110, .2, 1.)); y = E['peso'] * float(np.clip(1.1 - 1.6 * alto, .15, 1.)); b = E['bote'] * float(np.clip(1.1 - 1.6 * alto, .1, 1.))
    # os apoios vem do passe; a pata que esta no ar acompanha o corpo, senao ele passa por cima dela e o cotovelo sobe
    R1, P1 = s.mundo(Q, X); alvo0 = {p[2]: P1[p[2]].copy() for p in s.L_}; Rp = {p[2]: R1[p[2]].copy() for p in s.L_}; ar = {}
    for *_, i in s.L_: so = np.maximum(0, alvo0[i][:, 1] - s.apoia(i, Rp[i], 0.)); ar[i] = degrau(so / (.09 * s.H))[:, None]
    cot = lambda P: max(float(((P[b_] - P[a_])[:, 1] / np.linalg.norm(s.Pb[a_][0] - s.Pb[b_][0])).max()) for a_, b_, _ in s.L_[:2]); teto = max(cot(Po) + .06, .22); Q1, X1 = Q, X; d = F - tc; melhor = None
    for corta, m in ((1., 1.), (.6, .6), (.2, .3), (-.5, .1), (-1.4, 0.), (-2.4, 0.)):      # o corpo desce so ate onde o cotovelo aguenta e a cabeca nao entra no chao; se preciso ele sobe
        y_ = y * max(corta, 0); up = .07 * max(-corta, 0); b_ = b * (.5 + .5 * max(corta, 0)); K = [(0, {}), (.55 * tc, dict(raiz=(0, -.09 * y_ + up, -.13 * b_), quadril=(2 * k, 0, 0), tronco=(4 * k, 0, 0), cabeca=(-7 * k, 0, 0), queixo=2, asa=10)), (tc, dict(raiz=(0, -.03 * y_ + up, .20 * b_), quadril=(-2 * k, 0, 0), tronco=(-4 * k, 0, 0), cabeca=(5 * k, 0, 0), queixo=8, asa=-12)), (tc + .13 * d, dict(raiz=(0, -.10 * y_ + up, .23 * b_), quadril=(2 * k, 0, 0), tronco=(5 * k * m, 0, 0), cabeca=(11 * k * m, 0, 0), queixo=3, asa=-5)), (tc + .34 * d, dict(raiz=(0, -.06 * y_ + up, .15 * b_), quadril=(1 * k, 0, 0), tronco=(2 * k, 0, 0), cabeca=(3 * k, 0, 0), asa=0)), (tc + .62 * d, dict(raiz=(0, -.02 * y_, .04 * b_), cabeca=(-3 * k, 0, 0), asa=2)), (F, {})]
        Q, X = s.corpo(t, K, base=({i: v.copy() for i, v in Q1.items()}, {i: v.copy() for i, v in X1.items()})); anda = X[s.raiz] - X1[s.raiz]; alvo = {i: v + ar[i] * anda for i, v in alvo0.items()}; Pn = s.mundo(Q, X)[1]
        for a_, _, i in s.L_[:2]: desce = np.maximum(s.apoia(i, Rp[i], 0.), np.minimum(alvo[i][:, 1], Pn[a_][:, 1] + (Po[i] - Po[a_])[:, 1] + .01 * s.H)); h_ = np.hanning(5)[1:-1] / 2; desce = np.convolve(np.pad(desce - alvo[i][:, 1], 1, 'edge'), h_, 'valid'); alvo[i][:, 1] += ar[i][:, 0] * desce      # no ar a pata fica tao abaixo do ombro quanto no golpe antigo
        Q, X = s.pisa(Q, X, alvo, Rp); Q, X = s.chao(Q, X, -.004 * s.H); Q, X = s.pisa(Q, X, alvo, Rp); R2, P2 = s.mundo(Q, X); fundo = min(float((gv(R2[i][:, None], s.nuvem[i][None]) + P2[i][:, None])[..., 1].min()) for i in {*s.rijo, *[j for l in s.L_ for j in l if j in s.nuvem]}) / s.H; c_ = max(0., cot(P2) - teto) + 8 * max(0., -.012 - fundo)
        if melhor is None or c_ < melhor[0] - .02: melhor = (c_, Q, X)
        if c_ <= 0: break
    return t, melhor[1], melhor[2]
def espera(s, E):
    t = s.quadros('espera'); Q, X = s.clipe(s.an['espera'], t); w = 2 * np.pi * t / t[-1]; r = .5 - .5 * np.cos(w); r2 = .5 - .5 * np.cos(w - .5); g = np.sin(w); X[s.raiz] = X[s.raiz] + np.stack([.030 * g, -.012 * r, 0 * r], 1) * s.perna; k = E['corpo']
    Q[s.raiz] = qm(giro(0 * r, 1.2 * g * k, -.9 * g * k), Q[s.raiz])
    if 'tronco' in s.osso: s.gira(Q, s.osso['tronco'], giro(-1.8 * r * k, -1.6 * g * k, 1.0 * g * k))
    if 'cabeca' in s.osso: s.gira(Q, s.osso['cabeca'], giro(1.6 * r2 * k, (1.2 * g - 1.6 * np.sin(w - .9) + 1.6 * np.sin(-.9)) * k, .5 * g * k))
    for l, sg in s.lado.items(): s.gira(Q, s.osso['b' + l], giro(1.2 * r2, 0 * r, 1.8 * r2 * sg))
    al, Rp = s.passos(t, {}); return t, *s.pisa(Q, X, al, Rp, True)
def andar(s, E):
    t = s.quadros('andar'); n = len(t); Qo, Xo = s.clipe(s.an['andar'], t); Ro, Po = s.mundo(Qo, Xo); ph = t / t[-1]; z = [Po[l[2]][:, 2] for l in s.L_]; A = [np.ptp(v) / 2 for v in z]; am = max(A)
    if am < .06 * s.perna or min(A) < .3 * am: return None
    c = np.fft.rfft(z[0][:-1] - z[1][:-1])[1]; fi = -np.angle(c) / (2 * np.pi); meio = np.mean([(v.max() + v.min()) / 2 for v in z]); am = min(am, .62 * s.perna); Q = {i: v.copy() for i, v in Qo.items()}; X = {i: v.copy() for i, v in Xo.items()}; g = E['ginga'] * float(np.clip(am / (.30 * s.perna), .5, 1.25))
    # base: media do ciclo antigo, para a arma e a postura de cada um ficarem
    for i in [s.raiz, *s.osso.values()]: q = liga(Qo[i]); Q[i] = np.repeat(un(q[:-1].mean(0))[None], n, 0)
    X[s.raiz] = np.repeat(X[s.raiz][:-1].mean(0)[None], n, 0); C = lambda d=0.: np.cos(2 * np.pi * (ph - fi - d)); D = lambda d=0.: np.cos(4 * np.pi * (ph - fi - d))      # C = 1 quando a perna +x esta mais a frente
    AP = .58; alvo, Rp = {}, {}
    for k, (a, b, i) in enumerate(s.L_):
        u = np.mod(ph - fi - (.5 if k else 0) + .02, 1.); no = u >= AP; v = np.clip((u - AP) / (1 - AP), 0, 1); m = -np.pi; zz = np.where(no, 0, am * (1 - 2 * u / AP)); sai = -2 * am / AP * (1 - AP); h00, h10, h01, h11 = 1 - v * v * (3 - 2 * v), v * (1 - v) ** 2, v * v * (3 - 2 * v), v * v * (v - 1); zz = np.where(no, -am * h00 + sai * h10 + am * h01 + sai * h11, zz)
        sobe = np.where(no, np.sin(np.pi * v ** .85) ** 2, 0) * .17 * am / .3 * min(1., .3 / (am / s.perna) + .25); inc = np.where(no, 30 * (1 - degrau(v / .55)) - 14 * degrau((v - .45) / .55), 30 * degrau((u / AP - .72) / .28) - 14 * (1 - degrau(u / AP / .16))) * min(1., am / (.28 * s.perna))
        Rp[i] = qm(giro(inc), np.repeat(s.Rb[i], n, 0)); alvo[i] = np.stack([np.full(n, s.Pb[i][0, 0] * .9), s.apoia(i, Rp[i], sobe), meio + zz], 1)
    X[s.raiz] += np.stack([-.045 * np.sin(2 * np.pi * (ph - fi)) * -g, -.035 - .028 * D(.05) * g, .012 * D(.17) * g], 1) * s.perna
    Q[s.raiz] = qm(giro(2. + 1.2 * D(.08) * g, -7 * C() * g, 3.2 * np.sin(2 * np.pi * (ph - fi - .03)) * g), Q[s.raiz])
    if 'tronco' in s.osso: s.gira(Q, s.osso['tronco'], giro(2. + 1.8 * D(.13) * g, 14 * C(.035) * g, -4.4 * np.sin(2 * np.pi * (ph - fi - .06)) * g))
    if 'cabeca' in s.osso: s.gira(Q, s.osso['cabeca'], giro(-3. - 2.2 * D(.19) * g, -7 * C(.05) * g, 1.4 * np.sin(2 * np.pi * (ph - fi - .09)) * g))
    for l, sg in s.lado.items():
        k = (.35 if s.arma[l] else 1.) * g; mesma = C(.06) * sg; s.gira(Q, s.osso['b' + l], giro(20 * mesma * k + 2, 0 * ph, 3. * sg * k))
        if 'a' + l in s.osso: s.gira(Q, s.osso['a' + l], giro(-(9 - 9 * C(.12) * sg) * k))
    al = alvo; Q, X = s.pisa(Q, X, al, Rp, True); return t, {i: liga(q) for i, q in Q.items()}, X
def ataque(s, E):
    a = s.an['ataque']
    for nv in range(3):
        _, t, (Q, X), *_r = _trata(s, a, nv)
        if not _r[-1]: break
    else: _trata(s, a, 1); Q, X = s.bruto
    Q = dict(Q); f = t * FPS; F = f[-1]; Qo, Xo = s.clipe(a, t); Ro, Po = s.mundo(Qo, Xo); best = None
    for l in s.lado:
        q = [i for i in s.sub[s.osso['b' + l]] if i in s.nuvem and i not in s.solto]
        if q: z = np.max([(gv(Ro[i][:, None], s.nuvem[i][None]) + Po[i][:, None])[..., 2].max(1) for i in q], 0); z = z - z[0]; i = int(np.argmax(z * ((f > .15 * F) & (f < .8 * F)))); best = max(best or (-1, 0, 0), (float(z[i]), i, l))
    if best is None: best = (0, int(.45 * F), 'D')
    al, ic, l = best; tc = float(np.clip(f[ic], .25 * F, .65 * F)); sg = -s.lado.get(l, -1.); gy = 0.
    for i in (s.raiz, s.osso.get('tronco', s.raiz)): v = gv(Ro[i], np.array([[0, 0, 1.]]) if i == s.raiz else gv(qi(Ro[i][:1]), np.array([[0, 0, 1.]]))); y = np.unwrap(np.arctan2(v[:, 0], v[:, 2])); gy = max(gy, np.degrees(np.ptp(y)))
    pule = max(float(np.ptp(Po[p[2]][:, 1])) for p in s.L_) > .22 * s.perna; an = np.ptp(np.array([Po[p[2]][:, 2] for p in s.L_]), 1).max() > .2 * s.perna; k = E['corpo'] * float(np.clip(1.15 - gy / 140, .25, 1.)); b = E['bote'] * (0. if pule or an else 1.); y = E['peso'] * (.3 if pule else 1.)
    K = [(0, {}), (.55 * tc, dict(raiz=(0, -.07 * y, -.07 * b), quadril=(-2 * k, -9 * sg * k, 0), tronco=(-4 * k, -11 * sg * k, 0), cabeca=(2 * k, 15 * sg * k, 0), queixo=2, asa=8)), (tc, dict(raiz=(0, -.13 * y, .17 * b), quadril=(5 * k, 11 * sg * k, 0), tronco=(8 * k, 10 * sg * k, 0), cabeca=(-9 * k, -16 * sg * k, 0), queixo=10, asa=-10)), (tc + .16 * (F - tc), dict(raiz=(0, -.15 * y, .19 * b), quadril=(6 * k, 13 * sg * k, 0), tronco=(10 * k, 13 * sg * k, 0), cabeca=(-11 * k, -20 * sg * k, 0), queixo=6, asa=-6)), (tc + .55 * (F - tc), dict(raiz=(0, -.05 * y, .06 * b), quadril=(1 * k, 3 * sg * k, 0), tronco=(1 * k, 2 * sg * k, 0), cabeca=(-1 * k, -4 * sg * k, 0), asa=2)), (F, {})]
    R1, P1 = s.mundo(Q, X); alvo = {p[2]: P1[p[2]].copy() for p in s.L_}; Rp = {p[2]: R1[p[2]].copy() for p in s.L_}; Q, X = s.corpo(t, K, base=(Q, X))
    if b:
        fr = 0 if s.lado.get(l, -1) < 0 else 1; al2, _ = s.passos(t, {fr: [(.50 * tc, tc - .5, (0, .30 * b), .09), (tc + .50 * (F - tc), tc + .82 * (F - tc), (0, 0), .06)]}); i = s.L_[fr][2]; al0, _ = s.passos(t, {}); alvo[i] = alvo[i] + al2[i] - al0[i]
    Q, X = s.pisa(Q, X, alvo, Rp); Q, X = s.chao(Q, X, -.004 * s.H); return t, *s.pisa(Q, X, alvo, Rp)
def queda(s, E):
    """Recua com o golpe, os joelhos cedem, o corpo bate e assenta. A pose final e a do proprio mon."""
    t = s.quadros('queda'); n = len(t); F = t[-1] * FPS; f = t * FPS; Qo, Xo = s.clipe(s.an['queda'], t); Qo, Xo = s.assenta(Qo, Xo) if hasattr(s, 'assenta') else (Qo, Xo); Ro, Po = s.mundo(Qo, Xo); fim = {i: Qo[i][-1:] for i in s.J}; k, y = E['corpo'], E['peso']; a, b, c = .10 * F, .30 * F, .50 * F
    def vai(d, sobra=.05): return macia(np.array([0, a, b, c, c + .10 * F, c + .2 * F, F * 1.2]), np.array([[0], [0], [.36], [1.], [1 - sobra], [1.], [1.]]), np.clip(f - d, 0, F * 1.2))[:, 0]
    Q, X = {}, {i: np.repeat(s.Xb[i], n, 0) for i in s.J}
    for i in s.J:
        o = s.nome[i]; d = -1. if i == s.raiz else 1. if o == 'tronco' else 3. if o == 'cabeca' else 2.4 if o.startswith('braco') else 3.4 if re.match('antebraco|mao', o) else 0. if i in s.mem else 3.6; Q[i] = mista(np.repeat(s.Qb[i], n, 0), np.repeat(fim[i], n, 0), vai(d, .05 if i not in s.mem else 0.))
    w = vai(-1.); X[s.raiz] = s.Xb[s.raiz] + (Xo[s.raiz][-1] - s.Xb[s.raiz][0]) * w[:, None]
    K = [(0, {}), (.055 * F, dict(raiz=(0, -.03, -.10), quadril=(-4 * k, 3, 2), tronco=(-12 * k, 8 * k, 3), cabeca=(-15 * k, 10 * k, 6), queixo=16, bE=(14, 22), bD=(20, 18), aE=16, aD=22, asa=20)), (.20 * F, dict(raiz=(0, -.10 * y, -.02), quadril=(5 * k, 0, 0), tronco=(9 * k, -4 * k, 0), cabeca=(12 * k, -5 * k, -3), queixo=8, bE=(10, 6), bD=(8, 6), aE=8, aD=10, asa=-8)), (.42 * F, {}), (F, {})]
    Q, X = s.corpo(t, K, PANCADA, base=(Q, X)); s.molas(Q, X, t, .9); alvo, Rp = {}, {}; Pf, Rf = {l[2]: Po[l[2]][-1] for l in s.L_}, {l[2]: Ro[l[2]][-1:] for l in s.L_}
    for j, (p, q, i) in enumerate(s.L_): u = degrau((f - (.17 + .12 * j / len(s.L_)) * F) / (.24 * F)); Rp[i] = mista(np.repeat(s.Rb[i], n, 0), np.repeat(Rf[i], n, 0), u); alvo[i] = s.Pb[i] * (1 - u)[:, None] + Pf[i] * u[:, None]; alvo[i][:, 1] = np.maximum(alvo[i][:, 1] + .04 * s.perna * np.sin(np.pi * u), s.apoia(i, Rp[i], 0.) * (1 - u) + u * alvo[i][:, 1])
    leva = 1 - degrau((f - .47 * F) / (.12 * F)); base = {i: X[i].copy() for i in (s.raiz,)}; Q, X = s.pisa(Q, X, alvo, Rp, forca=leva); X[s.raiz] = X[s.raiz] * leva[:, None] + base[s.raiz] * (1 - leva)[:, None]
    Re, Pe = s.mundo({i: fim[i] for i in s.J}, {i: Xo[i][-1:] for i in s.J}); fy = float(np.min([(gv(Re[i][:, None], s.nuvem[i][None]) + Pe[i][:, None])[..., 1].min() for i in s.rijo])); return t, *s.chao(Q, X, min(0., fy), True)
class Livre(Duplo):
    def pernas(s): return [l for l in super().pernas() if not s.nome[l[1]].startswith('bota')]      # peca entre canela e pe: tres ossos, a perna segue o proprio mon
    """Sem pernas: voa, nada, quica ou rasteja. Quem tem perninha de um osso so (coxa e pe) gira a coxa para o pe ficar no lugar."""
    mao_max = .07
    nada = False
    def __init__(s, p):
        super().__init__(p); s.porte = float(np.clip((s.H / 1.05) ** .5, .72, 1.7)); s.curta = [(s.pai[i], i) for i in s.J if re.match(r'pe[a-z]?(_[ED])?$', s.nome[i]) and s.pai.get(i) in s.J and re.match('coxa', s.nome[s.pai[i]]) and s.Pb[i][0, 1] < .45 * s.H] if not s.L_ else []; s.aranha = any(re.match(r'(pata\d|p[abcd]|bota[ft]?)_[ED]$', x) for x in s.nome.values()) and not s.L_ and not s.curta
        s.perna = s.perna if s.L_ else .40 * s.H * (.35 if s.curta or s.aranha else 1.); s.mem |= {i for l in s.curta for i in l}; s.rijo = [i for i in s.rijo if i not in s.mem] or [i for i in s.nuvem if i not in s.mem]
        ya = lambda n: s.toca(*s.clipe(s.an[n], s.quadros(n))) / s.H; e, a = ya('espera'), ya('andar'); s.modo = 'pernas' if s.L_ or s.curta else 'voa' if e.min() > .02 and a.min() > -.02 else 'quica' if np.ptp(a) > .04 else 'pernas' if s.aranha else 'rasteja'
        s.solta = []
        if not s.L_ and not s.curta and not s.aranha:
            pe = [i for i in s.J if i in s.nuvem and re.match(r'(pe|pata|perna)_[ED]$', s.nome[i])]; baixo = lambda i: float((gv(s.Rb[i], s.nuvem[i]) + s.Pb[i])[:, 1].min()) / s.H
            if s.modo == 'voa': s.solto += [i for i in pe if i not in s.solto]      # perninha pendurada balanca atrasada
            elif pe and max(map(baixo, pe)) < .03:                                 # pe solto que pisa: fica plantado enquanto o corpo mexe
                s.solta = pe; s.perna *= .5
                if s.modo == 'rasteja': s.modo = 'pernas'
        s.ponta = [i for i in s.asas if re.match(r'asa1?_', s.nome[i])] or [i for i in s.J if re.match(r'(aba|nada1?|nadadeira|f1|b1|gola)_[ED]$', s.nome[i])]
    def patas(s): return sorted([(s.pai[s.pai[i]], s.pai[i], i) for i in s.J if re.match(r'pe[a-z]?_[ED]$', s.nome[i]) and re.match(r'(aa|bb|canela|a|b(?!ota))\w*\d?_', s.nome[s.pai[i]]) and s.pai.get(s.pai[i]) in s.J], key=lambda l: -s.Pb[l[2]][0, 0])
    assenta = Quatro.assenta
    def toca(s, Q, X, so=None): R, P = s.mundo(Q, X); return np.min([(gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None])[..., 1].min(1) for i in (so or s.rijo + [j for l in [*s.L_, *s.curta] for j in l if j in s.nuvem])], 0)
    def firma(s, Q, X, R1, P1):
        """Pes voltam para onde o golpe os queria, depois que o corpo mudou."""
        if s.L_: Q, X = s.pisa(Q, X, {l[2]: P1[l[2]] for l in s.L_}, {l[2]: R1[l[2]] for l in s.L_})
        if s.curta:
            R, P = s.mundo(Q, X); erro = np.mean([P1[i][:, 1] - P[a][:, 1] + np.sqrt(np.maximum(np.linalg.norm(X[i], axis=1) ** 2 - ((P1[i] - P[a])[:, [0, 2]] ** 2).sum(1), 0)) for a, i in s.curta], 0); X[s.raiz][:, 1] += erro; R, P = s.mundo(Q, X)
            for a, i in s.curta: p = R[s.pai[a]]; q = qm(entre(P[i] - P[a], P1[i] - P[a]), R[a]); Q[a] = un(qm(qi(p), q)); Q[i] = un(qm(qi(q), R1[i]))
        if s.solta:
            R, P = s.mundo(Q, X)
            for i in s.solta:
                p = s.pai[i]
                if s.Pb[i][0, 1] > .2 * s.H: m = s.nuvem[i][gv(s.Rb[i], s.nuvem[i])[:, 1].argmin()][None]; alvo = gv(R1[i], np.repeat(m, len(P[i]), 0)) + P1[i]; Q[i] = un(qm(qi(R[p]), qm(entre(gv(R[i], np.repeat(m, len(P[i]), 0)), alvo - P[i]), R[i])))      # perna alta: aponta para onde pisava
                else: Q[i] = un(qm(qi(R[p]), R1[i])); X[i] = gv(qi(R[p]), P1[i] - P[p])
        return Q, X
    def onda(s, Q, t, w, A=5., voltas=1, laco=True):
        """Onda que nasce no corpo e cresce ate a ponta de cada cauda, fita ou pescoco comprido."""
        fim = 1. if laco else np.clip(np.minimum(t, t[-1] - t) / (.2 * t[-1]), 0, 1)
        for i in s.J:
            m = re.match(r'(cauda|rabo|fita|cacho|ten|barra)\w*?(\d+)', s.nome[i]) or re.match(r'(cauda|rabo|orelha|leme)()', s.nome[i])
            if m and i != s.raiz: d = int(m[2] or 1); lat = s.Pb[i][0, 0] / s.H; s.gira(Q, i, giro(.7 * A * np.sin(w * voltas - 1. * d - 1.2 + 3 * lat) * fim, A * (.7 + .3 * d) * np.sin(w * voltas - 1. * d - .3) * fim))
        return Q
    def cauda(s, Q, t, w, A):
        """Cauda e fita que ja balancam: mesmo compasso, arco maior e a ponta chegando depois. As paradas ganham a onda."""
        par = {}
        for i in s.J:
            m = re.match(r'(cauda|rabo|fita|cacho|ten|barra)\w*?(\d+)', s.nome[i]) or re.match(r'(cauda|rabo|leme)()', s.nome[i])
            if not m or i == s.raiz: continue
            m0 = un(liga(Q[i])[:-1].mean(0)); d = qm(np.repeat(qi(m0[None]), len(t), 0), Q[i]); d = d * np.sign(d[:, 3:] + 1e-9); g = 2 * np.degrees(np.arccos(np.clip(d[:, 3], -1, 1))).max()
            if g < 3: par[i] = Q[i]; continue
            v = d[:, :3] * float(np.clip((38 if s.nada else 24) / g, 1., 2.1 if s.nada else 1.7)); Q[i] = move(liga(qm(np.repeat(m0[None], len(t), 0), un(np.c_[v, np.sqrt(np.maximum(1 - (v * v).sum(1), .01))]))), t, .8 * s.porte * int(m[2] or 1), True)
        W = s.onda({i: q.copy() for i, q in Q.items()}, t, w, A)
        for i in par: Q[i] = W[i]
        return Q
# ---------- sem pernas
def esperaL(s, E):
    t = s.quadros('espera'); Q, X = s.clipe(s.an['espera'], t); w = 2 * np.pi * t / t[-1]; R1, P1 = s.mundo(Q, X); k = E['corpo']; g = np.sin(w); r = .5 - .5 * np.cos(w); voa = s.modo == 'voa'
    if voa: X[s.raiz] = X[s.raiz] + np.stack([.05 * g, 0 * g, .025 * (np.sin(w - 1.) + np.sin(1.))], 1) * s.perna; Q[s.raiz] = qm(giro(1.6 * np.sin(2 * w) * k, 2. * g * k, -2.6 * g * k), Q[s.raiz])
    elif s.modo != 'pernas': Q[s.raiz] = qm(giro(.8 * np.sin(2 * w), 0 * g, -1.2 * g * k), Q[s.raiz])
    c = s.osso.get('cabeca')
    if c is not None and c != s.raiz: s.gira(Q, c, giro(1.4 * (np.sin(w - .7) + np.sin(.7)) * k, 2.4 * (np.sin(w - .9) + np.sin(.9)) * k, 1.1 * g * k))
    b = {i: Q[i][:1].copy() for i in s.J}; Q = s.onda(Q, t, w, 3.)
    for i in s.J: Q[i] = un(qm(Q[i], np.repeat(qm(qi(Q[i][:1]), b[i]), len(t), 0)))      # o ciclo continua comecando na pose de sempre
    return t, *s.firma(Q, X, R1, P1)
def patinhas(s, E):
    """Muitas patas ou perna de um osso: os pes ficam com o passo do proprio mon e o corpo ganha peso por cima deles."""
    _, t, (Q, X), *_r = _trata(s, s.an['andar'], 0); Q = {i: liga(q).copy() for i, q in Q.items()}; X = {i: v.copy() for i, v in X.items()}; n = len(t); w = 2 * np.pi * t / t[-1]; R1, P1 = s.mundo(Q, X); pes = [l[-1] for l in [*s.L_, *s.curta]] or s.solta or [i for i in s.J if re.match(r'(pata\d|p[abcd]|pe[ft])_[ED]$', s.nome[i])]
    g = np.zeros(n // 2 + 1, complex)
    for i in pes: z = np.fft.rfft((P1[i][:-1, 2] if np.ptp(P1[i][:, 2]) > .01 * s.H else gv(R1[i], np.repeat([[0, -1., 0]], n, 0))[:-1, 2])); z = z * (1 if s.Pb[i][0, 0] >= 0 else -1) * (1 if s.Pb[i][0, 2] >= 0 else -1); g[:len(z)] += z
    h = int(np.abs(g[1:4]).argmax() + 1); fi = h * w + np.angle(g[h]); k = E['ginga'] * s.porte ** -.5 * (.7 if s.aranha else 1.); c = s.osso.get('cabeca')
    Q[s.raiz] = qm(giro(1.8 * k * np.sin(2 * fi - .5), 4.2 * k * np.cos(fi), -4.8 * k * np.sin(fi)), Q[s.raiz]); X[s.raiz] = X[s.raiz] + np.stack([.016 * np.sin(fi), -.012 + .012 * np.cos(2 * fi), 0 * fi], 1) * s.H * k
    if c is not None and c != s.raiz: s.gira(Q, c, giro(-3.5 * k * np.sin(2 * fi - 1.3 * s.porte), -3.4 * k * np.cos(fi - .3), 3. * k * np.sin(fi - .4)))
    for i in s.J:
        if re.match(r'(casco|casca|tampa|tub\w*|moeda|crosta|fork|assento|teto|copa|concha|garra|chave|pend|sino|haste|fecho|saco)', s.nome[i]) and i != s.raiz: s.gira(Q, i, giro(2.6 * k * np.sin(2 * fi - 1.6), 0 * fi, 2.8 * k * np.sin(fi - 1.1)))
    Q = s.cauda(Q, t, fi, 6.); s.molas(Q, X, t, .7, True); Q, X = s.firma(Q, X, R1, P1); y = s.toca(Q, X)
    if s.aranha: X[s.raiz][:, 1] += s.toca(*_r_base(s, t)) - y
    if getattr(s, 'especial', False):
        Qo, Xo = _r_base(s, t); p = np.maximum(0, np.minimum(s.fundo(*s.mundo(Qo, Xo)), 0) - .004 * s.H - s.fundo(*s.mundo(Q, X)))[:-1]; h = np.hanning(7); h /= h.sum()
        if p.max() > 0: p = np.max([np.roll(p, j) for j in range(-3, 4)], 0); p = np.convolve(np.pad(p, 3, 'wrap'), h, 'valid'); X[s.raiz][:, 1] += np.r_[p, p[:1]]
    return t, Q, X
def _r_base(s, t): return s.clipe(s.an['andar'], t)
def andarL(s, E):
    if s.modo == 'pernas': return patinhas(s, E)
    t = s.quadros('andar'); n = len(t); Qo, Xo = s.clipe(s.an['andar'], t); w = 2 * np.pi * t / t[-1]; k = E['ginga'] * s.porte ** -.7;      # pequeno sacode, grande desliza
    Q = {i: liga(q).copy() for i, q in Qo.items()}; X = {i: v.copy() for i, v in Xo.items()}; r = s.raiz; y = s.toca(Qo, Xo); H = s.H
    pe = [s.id[n] for n in ('pescoco', 'pescoco1', 'pescoco2', 'corpo1', 'corpo2', 'corpo3', 'esp1', 'esp2') if n in s.id]
    if s.modo == 'rasteja' and pe:        # serpente: a onda sobe do rolo ate a cabeca, que quase nao sai do rumo
        A = [9., -15., 12.][:len(pe)] if len(pe) > 1 else [10.]; Q[r] = qm(giro(1.5 * np.sin(2 * w), 5. * np.sin(w), -2. * np.sin(w - .4)), Q[r]); X[r][:, 2] += .030 * H * np.sin(2 * w - .6)
        for d, (i, a) in enumerate(zip(pe, A)): s.gira(Q, i, giro(3.5 * np.sin(2 * w - .7 * (d + 1)), a * np.sin(w - .7 * (d + 1)), -.35 * a * np.sin(w - .7 * (d + 1))))
        if 'cabeca' in s.osso: s.gira(Q, s.osso['cabeca'], giro(-3 * np.sin(2 * w - 1.6), -4. * np.sin(w) - sum(a * np.sin(w - .7 * (d + 1)) for d, a in enumerate(A)) * .8, 0 * w))
        Q = s.cauda(Q, t, w, 7.); X[r][:, 1] += y - s.toca(Q, X); return t, Q, X
    if s.modo == 'rasteja': Q[r] = qm(giro(1. * np.sin(2 * w), 2.2 * np.sin(w), -1.6 * np.sin(w - .6)), Q[r]); Q = s.onda(Q, t, w, 4.); X[r][:, 1] += y - s.toca(Q, X); return t, Q, X
    m0 = un(liga(Q[r])[:-1].mean(0)); meio = X[r][:-1].mean(0)
    if s.modo == 'quica':
        f = np.fft.rfft(y[:-1]); h = int(np.abs(f[1:4]).argmax() + 1); alt = float(np.clip(np.ptp(y), .06 * H, .24 * H)); topo = -np.angle(f[h]) / (2 * np.pi); u = np.mod(h * t / t[-1] - topo + .5, 1.); ar = .62; v = np.clip((u - .5) / ar + .5, 0, 1); arco = alt * 4 * v * (1 - v); q = 2 * np.pi * (u - .5); amassa = np.clip((np.abs(u - .5) - ar / 2) / (.5 - ar / 2), 0, 1)
        Q[r] = qm(giro(9 * k * np.sin(q) + 3 * degrau(amassa), 0 * q, 3.2 * k * np.sin(w if h > 1 else w - .8)), np.repeat(m0[None], n, 0)); X[r] = np.repeat(meio[None], n, 0); X[r][:, 2] += .02 * H * np.sin(q)
        c = s.osso.get('cabeca')
        if c is not None and c != r: s.gira(Q, c, giro(-8 * k * np.sin(q - .8), 0 * q))
        Q = s.cauda(Q, t, 2 * np.pi * (h * t / t[-1] - topo), 7.); s.molas(Q, X, t, 1., True); X[r][:, 1] += arco - s.toca(Q, X); return t, Q, X
    # voo e nado: a batida da asa e o que levanta o corpo
    R, P = s.mundo(Qo, Xo); asa = None
    for i in s.ponta:
        c = gv(R[i], np.repeat(s.nuvem[i].mean(0)[None], n, 0))[:, 1] if i in s.nuvem else np.zeros(n); g = np.fft.rfft((c - c.mean())[:-1]); g[0] = 0; j = int(np.abs(g).argmax())
        if j and 2 * abs(g[j]) / n > .008 * H: asa = (j, -np.angle(g[j])) if asa is None else asa
    if asa and s.asas: h, fa = asa; fi = h * w - fa + np.pi; B = .070 * H * k; bate = 1.
    else: h, fi = 1, w; B = .055 * H * k; bate = 0.
    if h > 3: fi = w; h = 1; bate = 0.
    ca = s.id.get('cauda1')               # nado de golfinho: focinho desce junto com a cauda, e o corpo arqueia em vez de gangorrar
    if ca in s.J and ca != r and s.Pb[ca][0, 2] - s.Pb[s.osso.get('cabeca', r)][0, 2] < -.10 * H:
        m1 = un(liga(Q[ca])[:-1].mean(0)); d = gv(qm(Q[ca], np.repeat(qi(m1[None]), n, 0)), np.repeat([[0, 0, -1.]], n, 0))[:, 1]; g = np.fft.rfft(d[:-1]); g[0] = 0; j = int(np.abs(g).argmax())      # d > 0 = cauda sobe
        if j <= 3 and 2 * abs(g[j]) / n > .06: h = j; fi = h * w + np.angle(g[j]) + 1.5 * np.pi; s.nada = True
    y0 = float(y[:-1].mean()); vy = -np.sin(fi)
    Q[r] = qm(giro((2 if s.nada else 6 if bate else 4) - (4.5 if s.nada else 7 if bate else 7.5) * k * vy, (2.2 if bate else 6.) * k * np.sin(w), -(4.2 if bate else 3.) * k * np.sin(w - .5)), np.repeat(m0[None], n, 0)); X[r] = np.repeat(meio[None], n, 0) + np.stack([.030 * H * k * np.sin(w), B * np.cos(fi), .016 * H * np.sin(fi - .6)], 1)
    for o, a in (('tronco', .4), ('cabeca', .8)):
        i = s.osso.get(o)
        if i is not None and i != r: s.gira(Q, i, giro(-(2 if bate else 3) * a - 4 * a * k * np.sin(fi - .7 * a), -(2. if bate else 6.) * a * k * np.sin(w - .5 * a), 3. * a * k * np.sin(w - .5)))
    Q = s.cauda(Q, t, fi if h < 3 else w, 6. if bate else 9.); s.molas(Q, X, t, .8, True); X[r][:, 1] += max(0., .02 * H - float(s.toca(Q, X).min())) + min(0., y0 - float(s.toca(Q, X).mean())) * .0; return t, Q, X
def ataqueL(s, E):
    a = s.an['ataque']; z = _trata(s, a, 0); t, (Q, X) = z[1], z[2]; Q = {i: liga(q).copy() for i, q in Q.items()}; X = {i: v.copy() for i, v in X.items()}; f = t * FPS; F = f[-1]; Qo, Xo = s.clipe(a, t); Ro, Po = s.mundo(Qo, Xo); R1, P1 = s.mundo(Q, X); c = s.osso.get('cabeca', s.raiz)
    fr = np.max([(gv(Ro[i][:, None], s.nuvem[i][None]) + Po[i][:, None])[..., 2].max(1) for i in s.rijo], 0); ic = int(np.argmax((fr - fr[0]) * ((f > .15 * F) & (f < .75 * F)))); tc = float(np.clip(f[ic], .28 * F, .62 * F)); d = F - tc; q = Ro[s.raiz]; gir = float(np.degrees(2 * np.arccos(np.clip(np.abs((q[1:] * q[:-1]).sum(-1)), 0, 1))).sum()); dz = float(np.ptp(Po[s.raiz][:, 2])) / s.H
    k = E['corpo'] * float(np.clip(1.25 - gir / 330, .15, 1.)); b = E['bote'] * float(np.clip(1.2 - 1.1 * dz, .35, 1.)); voa = s.modo == 'voa'; y = .9 if voa else 0.
    K = [(0, {}), (.50 * tc, dict(raiz=(0, .16 * y, -.20 * b), quadril=(-9 * k, 0, 3 * k), tronco=(-5 * k, 0, 0), cabeca=(5 * k, 0, 0), queixo=2, asa=16)), (tc, dict(raiz=(0, -.10 * y, .26 * b), quadril=(9 * k, 0, -2 * k), tronco=(6 * k, 0, 0), cabeca=(-9 * k, 0, 0), queixo=9, asa=-16)), (tc + .15 * d, dict(raiz=(0, -.16 * y, .30 * b), quadril=(6 * k, 0, -3 * k), tronco=(7 * k, 0, 0), cabeca=(7 * k, 0, 0), queixo=4, asa=-8)), (tc + .42 * d, dict(raiz=(0, .05 * y, .14 * b), quadril=(-4 * k, 0, 1 * k), tronco=(-2 * k, 0, 0), cabeca=(3 * k, 0, 0), asa=7)), (tc + .72 * d, dict(raiz=(0, .03 * y, -.02 * b), quadril=(1.5 * k, 0, 0), cabeca=(-2 * k, 0, 0), asa=-2)), (F, {})]
    if s.modo == 'pernas': K = [(u, {o: tuple(.45 * np.atleast_1d(v)) for o, v in m.items()}) for u, m in K]
    if s.modo == 'rasteja' and s.raiz != s.osso.get('tronco'): K = [(u, {o: tuple((.15 if o == 'quadril' else 1.) * np.atleast_1d(v)) for o, v in m.items()}) for u, m in K]
    Q, X = s.corpo(t, K, base=(Q, X))
    if 'casca' in s.id: s.gira(Q, s.id['casca'], giro(macia(np.array([0, .5 * tc, tc, tc + .15 * d, tc + .42 * d, tc + .72 * d, F]), np.array([[0.], [-7], [5], [9], [-4], [1.5], [0]]), np.clip(f - 1.5, 0, F))[:, 0] * k))
    Q = s.onda(Q, t, 2 * np.pi * f / F * 2, 4., laco=False); Q, X = s.firma(Q, X, R1, P1); y0, y1 = s.toca(Qo, Xo), s.toca(Q, X); p = np.maximum(0, np.minimum(y0, 0) - .004 * s.H - y1)
    if s.modo in ('quica', 'rasteja'): p = np.where(y0 < .02 * s.H, np.maximum(y0, 0) - y1, p)
    h = np.hanning(7); h /= h.sum(); X[s.raiz][:, 1] += np.convolve(np.pad(p, 3, 'edge'), h, 'valid') if s.modo in ('quica', 'rasteja') else np.convolve(np.pad(np.array([p[max(0, i - 3):i + 4].max() for i in range(len(p))]), 3, 'edge'), h, 'valid'); return t, *rente(s, Q, X, Qo, Xo)
def forca(s, Q, X):
    """Tamanho do movimento: quanto cada parte percorre, em alturas do corpo."""
    R, P = s.mundo(Q, X); return float(np.mean([np.ptp(P[i] + gv(R[i], np.repeat(s.nuvem[i].mean(0)[None], len(P[i]), 0)), axis=0).max() for i in s.nuvem])) / s.H
def torce(s, Qo, Q):
    """Quanto a pior junta de perna ou pe dobra alem do que ja dobrava no original, em graus."""
    g = lambda q, i: float(np.degrees(2 * np.arccos(np.clip(np.abs((un(q[i]) * s.Qb[i]).sum(-1)), 0, 1))).max()); return max([g(Q, i) - g(Qo, i) for i in s.J if re.match(r'(pe|canela|bota|coxa|pata|perna|p[abcd])\w*_[ED]$', s.nome[i])] or [0.])
def proprio(s, n):
    """O clipe do mon sem as paradas; a tentativa que perder forca nao serve."""
    a = s.an[n]; t = s.quadros(n); Qo, Xo = s.clipe(a, t); fo = forca(s, Qo, Xo)
    for nv in range(3):
        z = _trata(s, a, nv); Q, X = z[2]
        if not z[-1] and forca(s, Q, X) > .93 * fo: break
    else: Q, X = Qo, Xo
    return t, {i: liga(q).copy() for i, q in Q.items()}, {i: v.copy() for i, v in X.items()}, Qo, Xo
def reage(s, E):
    """Dano: a reacao e a do proprio mon (tampa que abre, saco que achata). Por cima entram a onda que passa do ponto e volta e as partes soltas atrasadas."""
    t, Q, X, Qo, Xo = proprio(s, 'dano'); F = t[-1] * FPS; u = F / 27.; k = .45 * E['corpo']; R1, P1 = s.mundo(Q, X); preso = getattr(s, 'aranha', False); g = 0. if preso else 1.; livre = isinstance(s, Livre)
    K = [(0, {}), (3 * u, dict(raiz=(0, 0, -.05 * g), quadril=(-3 * k * g, 4 * k * g, 3 * k * g), tronco=(-5 * k, 6 * k, 3 * k), cabeca=(-9 * k, 9 * k, 6 * k), queixo=8, bE=(6, 10), bD=(9, 8), aE=8, aD=10, asa=12)), (9 * u, dict(quadril=(3 * k * g, -3 * k * g, -3 * k * g), tronco=(6 * k, -5 * k, -2 * k), cabeca=(9 * k, -8 * k, -4 * k), queixo=2, bE=(8, 3), bD=(9, 3), aE=9, aD=8, asa=-12)), (15.5 * u, dict(quadril=(-1.5 * k * g, 1.5 * k * g, 1.5 * k * g), tronco=(-2 * k, 2 * k, 1 * k), cabeca=(-4 * k, 4 * k, 2 * k), asa=5)), (F, {})]
    Q, X = s.corpo(t, K, PANCADA, base=(Q, X)); s.molas(Q, X, t, .6)
    if livre: Q, X = s.firma(Q, X, R1, P1)
    elif s.L_: Q, X = s.pisa(Q, X, {l[2]: P1[l[2]] for l in s.L_}, {l[2]: R1[l[2]] for l in s.L_})
    return t, *rente(s, Q, X, Qo, Xo)
def rente(s, Q, X, Qo, Xo, folga=.006):
    """Nada entra no chao mais do que ja entrava no original."""
    if getattr(s, 'modo', '') == 'pernas' and not s.L_:      # patinha curta: a sola fica na altura que o original pede
        if s.curta or s.solta: Ro, Po = s.mundo(Qo, Xo); Q, X = s.firma(Q, X, Ro, Po)
        X[s.raiz][:, 1] += s.toca(Qo, Xo) - s.toca(Q, X); return Q, X
    p = np.maximum(0, np.minimum(s.fundo(*s.mundo(Qo, Xo)), 0) - folga * s.H - s.fundo(*s.mundo(Q, X)))
    if p.max() > 0: h = np.hanning(7); h /= h.sum(); X[s.raiz][:, 1] += np.convolve(np.pad(np.array([p[max(0, i - 3):i + 4].max() for i in range(len(p))]), 3, 'edge'), h, 'valid')
    return Q, X
def tomba(s, E):
    """Queda sem pernas: a cena e a do proprio mon; quem parava no ar pousa, quem bate no chao quica de leve e as partes soltas chegam depois."""
    t, Q, X, Qo, Xo = proprio(s, 'queda'); n = len(t); f = t * FPS; F = f[-1]; r = s.raiz; y = s.toca(Q, X); sobra = max(0., float(y[-1])) if y[-1] > .02 * s.H else 0.; X[r][:, 1] -= sobra * degrau((f - .3 * F) / (.3 * F)); y = s.toca(Q, X); k = .4 * E['corpo']; R1, P1 = s.mundo(Q, X)
    K = [(0, {}), (.05 * F, dict(tronco=(-5 * k, 5 * k, 2 * k), cabeca=(-9 * k, 8 * k, 5 * k), queixo=8, asa=10, bE=(6, 10), bD=(9, 8))), (.18 * F, dict(tronco=(5 * k, -4 * k, 0), cabeca=(8 * k, -5 * k, -3 * k), asa=-8)), (.32 * F, {}), (F, {})]
    Q, X = s.corpo(t, K, PANCADA, base=(Q, X)); s.molas(Q, X, t, .6)
    if s.modo == 'pernas': Q, X = s.firma(Q, X, R1, P1)
    alto = np.flatnonzero(y > y[-1] + .035 * s.H)
    if s.modo in ('voa', 'quica') and len(alto) and alto[-1] < n - 8:
        c = f[alto[-1] + 1]; q = lambda i, m, h: h * 4 * np.clip((f - i) / m, 0, 1) * (1 - np.clip((f - i) / m, 0, 1)); m = min(.15 * F, .5 * (F - c)); X[r][:, 1] += q(c, m, .045 * s.H) + q(c + m, .6 * m, .012 * s.H)
    return t, *rente(s, Q, X, Qo, Xo)
def mede(s, Q, X, t, n):
    R, P = s.mundo(Q, X); y = np.min([(gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None])[..., 1].min(1) for i in s.rijo + [l[2] for l in s.L_ if l[2] in s.nuvem]], 0); ar = [i for i in s.nuvem if ARMA.match(s.nome[i])]; ya = np.min([(gv(R[i][:, None], s.nuvem[i][None]) + P[i][:, None])[..., 1].min(1) for i in ar], 0) if ar else y * 0
    c = {i: np.degrees(2 * np.linalg.norm(np.diff(Q[i], 2, axis=0), axis=1)) for i in s.J if i not in s.solto}; q = max(c, key=lambda i: c[i].max()); d = 0.
    if n not in ('andar', 'queda'):
        for *_, i in s.L_:
            for u, w in blocos(apoio(P[i][:, 1] / s.H, t)): d = max(d, float(np.ptp(P[i][u:w][:, [0, 2]], 0).max()))
    m = medidas(s, Q, X, t, {}); return dict(parado=m['parado'], tranco=float(c[q].max()), qual=s.nome[q], quadro=int(c[q].argmax()), deriva=100 * d / s.H, fundo=100 * float(y.min()) / s.H, arma=100 * float(ya.min()) / s.H)
def um(z):
    n, tp, saida = z
    try:
        K_ = json.load(open(os.path.join(M, 'tecnicas', 'corpos.json'))); tem = lambda g: any(n.removesuffix('_vivo') in d.get(g, []) for d in K_.values()); sp = tem('sem pernas') or tem('pes soltos') or tem('pernas no ar'); q4 = tem('quatro patas') or sp; s = (Livre if sp else Quatro if q4 else Duplo)(acha(n)); s.especial = tem('pes soltos') or tem('pernas no ar'); E = TIPO[tp]; C, L = {}, []; faz = dict(espera=esperaL, andar=andarL, ataque=ataqueL, dano=reage, queda=tomba) if sp else dict(espera=espera, andar=andar4, ataque=ataque4, dano=reage, queda=queda) if q4 else dict(espera=espera, andar=andar, ataque=ataque, dano=reage, queda=queda)
        for a in s.g['animations']:
            k = a['name']
            if k in FORA: continue
            if q4 and not sp: s.mao_max = .40 if k == 'ataque' else .07        # fora do golpe, pata erguida na pose e gesto, nao apoio
            t0 = s.quadros(k); Q0, X0 = s.clipe(a, t0); m0 = mede(s, {i: liga(q) for i, q in Q0.items()}, X0, t0, k); m0['forca'] = forca(s, Q0, X0); peca = .85 if k == 'dano' or sp and k in ('ataque', 'queda') else 0.; r = faz.get(k); r = r(s, E) if r else None
            if r is None: _, t, (Q, X), *_x = trata(s, a); r = (t, Q, X); k2 = 'passe'
            else: k2 = 'novo'
            t, Q, X = r
            if k2 == 'novo' and k != 'espera': Q, X = s.ergue(Q, X, m0['arma'] * s.H / 100)
            if k in ('ataque', 'dano', 'queda'): Q = s.alisa(Q)
            if k2 == 'novo' and k in ('ataque', 'dano', 'andar') and not sp: Q, X = s.sola(Q, X, k == 'andar')
            Q = {i: liga(q) for i, q in Q.items()}; m1 = mede(s, Q, X, t, k); m1['forca'] = forca(s, Q, X); m1['junta'] = torce(s, Q0, Q) if sp else 0.; cot = lambda Q, X: max(float(((P_[b] - P_[a_])[:, 1] / np.linalg.norm(s.Pb[a_][0] - s.Pb[b][0])).max()) for P_ in [s.mundo(Q, X)[1]] for a_, b, _ in s.L_[:2]) if q4 and not sp and k == 'ataque' else -1.; m0['cot'] = cot(Q0, X0); m1['cot'] = cot(Q, X); ruim = lambda m1: [x for x, v in (('tranco', m1['tranco'] > max(45, 1.35 * m0['tranco'])), ('pe', m1['deriva'] > max(1.5, m0['deriva'])), ('chao', m1['fundo'] < min(-1.5, m0['fundo'] - 1)), ('arma', m1['arma'] < min(-3, m0['arma'] - (4 if k != 'queda' else 12))), ('fraco', m1['forca'] < peca * m0['forca']), ('junta', m1['junta'] > 35), ('cotovelo', m1['cot'] > max(.32, m0['cot'] + .14))) if v]; mal = ruim(m1); por = '+'.join(mal)
            for mm in ((s.mao_max, .07, .40) if q4 and not sp else (s.mao_max,)) if mal and (k2 == 'novo' or q4) else ():      # nao serviu neste corpo: fica o passe, se ele for limpo
                s.mao_max = mm; _, t2, (Q2, X2), *_x = trata(s, a); Q2 = {i: liga(q) for i, q in Q2.items()}; m2 = mede(s, Q2, X2, t2, k); m2['forca'] = forca(s, Q2, X2); m2['junta'] = torce(s, Q0, Q2) if sp else 0.; m2['cot'] = cot(Q2, X2)
                if not ruim(m2): t, Q, X, m1, k2, mal = t2, Q2, X2, m2, 'passe', []; break
            if mal and q4: t, Q, X, m1, k2, mal = t0, {i: liga(q) for i, q in Q0.items()}, X0, m0, 'antigo', []
            C[k] = (t, Q, X); m1['por'] = por; L.append((k, m0, m1, k2, mal))
        grava(s, C, os.path.join(saida, n.removesuffix('_vivo') + '_coreo.glb')); return n, L
    except Exception as e:
        import traceback; return n, repr(e) + traceback.format_exc()[-300:]
if __name__ == '__main__':
    saida, tp, L_ = sys.argv[1], sys.argv[2], sys.argv[3:]; os.makedirs(saida, exist_ok=True)
    if tp in ('duas', 'quatro', 'sem', 'especial'): K_ = json.load(open(os.path.join(M, 'tecnicas', 'corpos.json'))); de = {n: k for k, d in K_.items() if k != 'guerreiro' for g in dict(duas=['duas pernas'], quatro=['quatro patas'], sem=['sem pernas'], especial=['pes soltos', 'pernas no ar'])[tp] for n in d.get(g, [])}; Z_ = [(n, de[n.removesuffix('_vivo')], saida) for n in elenco() if n.removesuffix('_vivo') in de and (not L_ or n in L_)]
    elif L_: Z_ = [(n, tp, saida) for n in L_]
    else: do = {l[0] for l in csv.reader(open(os.path.join(M, 'tecnicas', 'relatorio.csv'), encoding='utf-8-sig'), delimiter=';') if l[1] == tp}; L_ = [n for n in elenco() if n.removesuffix('_vivo') in do]; Z_ = [(n, tp, saida) for n in L_]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(um, Z_, chunksize=2))
    json.dump(R, open(os.path.join(saida, 'coreo_' + tp + '.json'), 'w'), default=float); B = [z for z in R if not isinstance(z[1], str)]; print(len(R), tp, '| falharam', [(z[0], z[1][-160:]) for z in R if isinstance(z[1], str)][:4])
    for k in ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda'):
        Y = [c for z in B for c in z[1] if c[0] == k]; f = lambda i, m: np.mean([c[i][m] for c in Y])
        if Y: print(f"{k:8} novos {sum(c[3] == 'novo' for c in Y):3} | parado {100 * f(1, 'parado'):3.0f}>{100 * f(2, 'parado'):3.0f}% | tranco {f(1, 'tranco'):5.1f}>{f(2, 'tranco'):5.1f} pior {max(c[2]['tranco'] for c in Y):4.0f} | pe {f(1, 'deriva'):4.1f}>{f(2, 'deriva'):4.1f}% | fundo {f(1, 'fundo'):5.1f}>{f(2, 'fundo'):5.1f}% pior {min(c[2]['fundo'] for c in Y):5.1f} | arma {f(1, 'arma'):5.1f}>{f(2, 'arma'):5.1f}%")
    Z = [(z[0].removesuffix('_vivo'), c[0], '+'.join(c[4]), c[2]['qual'] + '@' + str(c[2]['quadro'])) for z in B for c in z[1] if c[4]]; print('olhar:', len(Z)); [print('  ', *z) for z in Z[:40]]
