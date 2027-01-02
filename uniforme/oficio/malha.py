"""Modelador dos itens de oficio: formas redondas com sombra lisa de desenho animado.
Usa as ferramentas de uniforme/bases/kit.py (torno, tubo, placa...), mas a pintura e outra: cada material ganha um quadro na folha,
com a luz na horizontal e o desenho (veio, brilho, degrade) na vertical. A curva fica lisa com poucos triangulos.
Medidas em metros. x = direita, -y = frente, z = alto. Ferramentas e armas: a mao fica na origem, como em uniforme/armas."""
import sys, os, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQ, '..', 'bases')]
import kit
from kit import Base, curva, roda, un, rgb, regular, SIMB, Image
AQ = os.path.dirname(os.path.abspath(__file__)); Q = 128
CORES = dict(madeira='#b87843:veio', clara='#dca76a:veio', escura='#7d4d33:veio', casca='#80543c:casca', palha='#e6bd62:veio', fibra='#d9c98a:veio', corda='#d8b97e:veio', couro='#8a5638', couro2='#b06f43',
 pedra='#a3a7b3:pedra', pedra2='#7f8494:pedra', pedra3='#c9c4bd:pedra', tijolo='#c0705a:pedra', barro='#c97b52', terra='#6e4a36:pedra', ferro='#aeb9cc:metal', aco='#73809b:metal', grafite='#4b5266:metal', cobre='#e08a4b:metal', ouro='#f7ba35:metal', prata='#dfe6f2:metal',
 vidro='#cdeef2:metal', alma='#1fb6e6>#a5f4ff:cristal', gelo='#6fc3ef>#eafcff:cristal', obsidiana='#3a2c50>#221a33:cristal', carvao='#3b3a47:pedra', marinho='#24457f', azul='#2f7fd0', ciano='#35cbe8', creme='#fdf0d5', branco='#ffffff', rolha='#d5a06a', vermelho='#e2483d', vinho='#9c2f45', laranja='#f58a2e', amarelo='#ffcf45',
 verde='#64b548', verde2='#3d8a45', musgo='#8fbf4d', roxo='#8c5bc9', rosa='#f49ab5', osso='#f0e2c4', lona='#e9d9b4', brasa='#ffdf5a>#f4662a', fogo='#ff8a2a>#fff0a0', miolo='#fbe3ae', massa='#eab566>#c9803f', tinta='#1d2133')
def quadro(c):
    """um material: 'cor', 'cor:desenho' ou 'corDeCima>corDeBaixo:desenho'"""
    c = CORES.get(c, c); cor, _, d = c.partition(':'); a, _, b = cor.partition('>'); a = rgb(CORES.get(a, a).split(':')[0]); b = rgb(CORES.get(b, b).split(':')[0]) if b else a
    u = (np.arange(Q)+.5)/Q; v = u[:, None]; u = u[None]; on = np.sin(v*37+1)*.5+np.sin(v*83+2)*.3+np.sin(v*151)*.2; k = dict(veio=.045, casca=.09, pedra=.03).get(d, 0.); w = u+on*k
    base = a+(b-a)*(np.clip(v*1.2-.1, 0, 1)[..., None]); base = np.broadcast_to(base, (Q, Q, 3)).copy(); som, luz = base*[.68, .62, .76], base+(255-base)*.36
    if d == 'metal': im = np.where((w < .2)[..., None], base*[.74, .72, .86], np.where((w < .47)[..., None], som, np.where((w < .76)[..., None], base, luz))); im = np.where(((w > .88) | ((w > .60) & (w < .635)))[..., None], base+(255-base)*.72, im)
    elif d == 'cristal': im = np.where((w < .36)[..., None], som, np.where((w < .66)[..., None], base, np.where((w < .86)[..., None], luz, base+(255-base)*.75)))
    else: im = np.where((w < .43)[..., None], som, np.where((w < .84)[..., None], base, luz))
    if d in ('veio', 'casca'):
        for i, (p, e) in enumerate(((.07, .010), (.19, .016), (.33, .008), (.46, .018), (.58, .009), (.71, .015), (.83, .009), (.94, .014))): im = np.where((abs(v+np.sin(u*9+i)*.006-p) < e*(1.7 if d == 'casca' else 1))[..., None], im*[.80, .74, .74], im)
    if d == 'pedra': im = np.where((np.sin(v*61)*np.sin(u*43+v*17) > .93)[..., None], im*.86, im)
    return np.clip(im, 0, 255).astype(np.uint8)
def normais(V, T, graus):
    """normal por canto: alisa a curva e respeita a quina viva"""
    ix = np.unique(np.round(V, 6), axis=0, return_inverse=True)[1].reshape(-1)[T]; fa = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); fu = un(fa); O = np.repeat(fu[:, None], 3, 1); c = np.cos(np.radians(graus)); g = ix.reshape(-1); od = np.argsort(g, kind='stable'); gs = g[od]; co = np.flatnonzero(np.r_[True, gs[1:] != gs[:-1], True]); O = O.reshape(-1, 3); S = np.zeros_like(O)
    for a, b in zip(co[:-1], co[1:]): k = od[a:b]; f = k//3; m = (fu[f]@fu[f].T > c); S[k] = m@fa[f]
    n = np.linalg.norm(S, axis=1); O[n > 1e-14] = S[n > 1e-14]/n[n > 1e-14, None]; return O.reshape(-1, 3, 3), ix
def olha(d, lado=(0, 0, 1)):
    """giro que leva a frente (-y) para d, com o alto perto de lado"""
    y = -un(d); z = np.asarray(lado, float); z = z if abs(z@y) < .95 else np.array([0, 1., 0]); z = un(z-y*(z@y)); return np.stack([np.cross(y, z), y, z], 1)
def gira(x=0, y=0, z=0): return roda((0, 0, 1), z)@roda((0, 1, 0), y)@roda((1, 0, 0), x)
class Peca(Base):
    quina, gira, alto = 40, 25, 16
    def __init__(s, nome, tipo='oficio', **k): super().__init__(nome, tipo, '#ffffff'); s.P = []; s.vinco = None; s.__dict__.update(k)
    def _(s, V, F, U=None, area=None, cor=None, liso=False, volta=False, W=None): p = super()._(V, F, U, None, cor or 'madeira', liso, volta, W); p['uv'] = U is not None; p['fe'] = False; p['vinco'] = s.vinco; return p
    def grade(s, A, area=None, cor=None, **k): p = super().grade(A, area, cor, **k); p['fe'] = bool(k.get('fecha')); return p
    def monta(s):
        ord_ = list(dict.fromkeys(p['cor'] for p in s.P)); L = 2
        while L*L < len(ord_): L *= 2
        H = L//2 if len(ord_) <= L*L//2 else L; im = np.zeros((H*Q, L*Q, 3), np.uint8)
        for i, c in enumerate(ord_): im[i//L*Q:i//L*Q+Q, i % L*Q:i % L*Q+Q] = quadro(c)
        V, N, T, TU, TP, b = [], [], [], [], [], 0
        for ip, p in enumerate(s.P):
            v, t = p['V'], p['T']; d = CORES.get(p['cor'], p['cor']).partition(':')[2]; n, ix = normais(v, t, p['vinco'] or dict(cristal=8, pedra=48).get(d, s.quina)); luz = np.clip(n@s.LUZ*.5+.5, 0, 1); i = ord_.index(p['cor'])
            if d in ('veio', 'casca', 'pedra') and not (p['fe'] and d != 'pedra'):
                e = np.argsort(np.ptp(v, axis=0)); q = (v-v.min(0))/np.maximum(np.ptp(v, axis=0), 1e-9); w = np.clip((q[:, e[0]]*.35+q[:, e[1]]*.65), 0, 1)[t]
            else: w = p['U'][:, :, 0 if d in ('veio', 'casca') else 1] if p['uv'] else np.full(t.shape, .5)
            m = .03; TU.append(np.stack([(i % L+m+luz*(1-2*m))/L, 1-(i//L+m+np.clip(w, 0, 1)*(1-2*m))/H], 2)); nv = np.zeros((ix.max()+1, 3)); np.add.at(nv, ix.reshape(-1), n.reshape(-1, 3)); nn = np.zeros_like(v); nn[t.reshape(-1)] = un(nv)[ix.reshape(-1)]; V.append(v); N.append(nn); T.append(t+b); TP.append(np.full(len(t), ip)); b += len(v)
        V, T = np.concatenate(V), np.concatenate(T); N = np.concatenate(N); ix = np.unique(np.round(V, 5), axis=0, return_inverse=True)[1].reshape(-1); nv = np.zeros((ix.max()+1, 3)); np.add.at(nv, ix, N); k = np.linalg.norm(nv, axis=1) > .05; N = np.where(k[ix][:, None], un(nv)[ix], N); s.m = dict(V=V, N=N, T=T, TU=np.concatenate(TU), W=[None]*len(V), tex=im, C=np.ones(len(V)), TM=np.zeros(len(T), int), TP=np.concatenate(TP)); return s.m
    # ---- formas
    def massa(s, p, r, cor, n=14, m=8, R=None, f=None, q=1.):
        """bola, ovo ou almofada: r = raio ou (x, y, z); q < 1 deixa mais quadrada; f(V unitario) -> V deforma"""
        a = np.linspace(np.pi/2, -np.pi/2, m+1); b = np.arange(n)*2*np.pi/n+np.pi/2; g = lambda x: np.sign(x)*abs(x)**q; A = np.array([[(g(np.cos(x))*g(np.cos(y)), g(np.cos(x))*g(np.sin(y)), g(np.sin(x))) for y in b] for x in a]); A = f(A.reshape(-1, 3)).reshape(A.shape) if f else A; A = A*np.broadcast_to(r, 3); A = A if R is None else A@np.asarray(R).T; s.grade(A+np.asarray(p, float), cor=cor, fecha=True); return s
    def bloco(s, tam, p=(0, 0, 0), cor='madeira', r=.01, R=None, seg=2, afina=1., f=None):
        """caixa de quina redonda; p = meio da base"""
        h = np.asarray(tam, float)/2; r = min(r, *(h*.98)); la = [(a, 1) for a in np.linspace(np.pi/2, 0, seg+1)]+[(-a, -1) for a in np.linspace(0, np.pi/2, seg+1)]; A = []
        for a, sz in la:
            l = []
            for k in range(4):
                sx, sy = ((1, 1), (-1, 1), (-1, -1), (1, -1))[k]
                for b in np.linspace(k*np.pi/2, (k+1)*np.pi/2, seg+1): l.append((sx*(h[0]-r)+r*np.cos(a)*np.cos(b), sy*(h[1]-r)+r*np.cos(a)*np.sin(b), sz*(h[2]-r)+r*np.sin(a)))
            A.append(l)
        A = np.array(A); A[..., :2] *= (1+(afina-1)*(A[..., 2:]/h[2]+1)/2); A[..., 2] += h[2]; A = f(A.reshape(-1, 3)).reshape(A.shape) if f else A; A = A if R is None else A@np.asarray(R).T; d = s.grade(A+np.asarray(p, float), cor=cor, fecha=True, tampas=True); d['fe'] = False; d['U'][..., 1] = (lambda z: 1-(z-z.min())/max(np.ptp(z), 1e-9))(d['V']@(np.array([0, 0, 1.]) if R is None else np.asarray(R)[:, 2]))[d['T']]; return s
    def vira(s, perf, p=(0, 0, 0), cor='barro', n=20, d=(0, 0, 1), m=0, chato=1.): s.torno(curva(perf, m) if m else perf, n, p, d, cor=cor, chato=chato); return s
    def borda(s, perf, p=(0, 0, 0), cor='pedra', n=28):
        """anel vazado: perf = contorno fechado [(altura, raio)], de fora para dentro"""
        a = np.arange(n)*2*np.pi/n; s.grade(np.array([[np.asarray(p, float)+[np.cos(x)*r, np.sin(x)*r, z] for x in a] for z, r in [*perf, perf[0]]]), cor=cor, fecha=True); return s
    def cano(s, P, r, cor, n=8, m=None, volta=False, chato=1., lado=None): s.tubo(P, r, n, cor=cor, m=m or (len(P) if len(P) > 6 else 10), volta=volta, chato=chato, lado=lado); return s
    def aro(s, p, R_, r, cor='ouro', d=(0, 0, 1), n=20, k=6, chato=1.): G = olha(d); a = np.arange(n)*2*np.pi/n; s.tubo([np.asarray(p, float)+G@np.array([np.cos(x)*R_, 0, np.sin(x)*R_]) for x in a], r, k, cor=cor, volta=True, chato=chato); return s
    def chapa(s, C, p=(0, 0, 0), cor='ferro', esp=.01, bis=.008, d=(0, -1, 0), R=None, crista=(), borda=None, lado=(0, 0, 1), passo=None):
        """contorno (x, z) virado para d, com a beira em chanfro"""
        C = np.asarray(C, float); s.placa(C, esp, bis, esp*.35 if borda is None else borda, crista, cor=cor, onde=p, R=olha(d, lado) if R is None else R, passo=passo or max(np.ptp(C, axis=0))/7); return s
    def simbolo(s, nome, p, t, cor='ouro', d=(0, -1, 0), esp=None, gira_=0, lado=(0, 0, 1)): a = np.radians(gira_); C = (SIMB[nome] if isinstance(nome, str) else np.asarray(nome, float))*t; return s.chapa(C@np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]), p, cor, esp or t*.14, t*.13, d, lado=lado, passo=t*.6)
    def cristal(s, p, d, c, r, cor='alma', n=6): s.vira([(0, r*.55), (c*.12, r), (c*.66, r*.86), (c, 0)], p, cor, n, d); return s
    def folha_(s, p, d, c, l, cor='verde', lado=(0, -1, 0), dobra=.25, m=6):
        """folha curva com nervura; dobra = quanto a ponta cai para o lado"""
        d = un(d); f = un(np.asarray(lado, float)-d*(np.asarray(lado, float)@d)); x = np.cross(d, f); A = []
        for t in np.linspace(0, 1, m+1): w = l*np.sin(np.pi*min(1, t*.92+.08))**.8*(1-.15*t); q = np.asarray(p, float)+d*c*t+f*c*dobra*t*t; A.append([q-x*w+f*w*.35, q, q+x*w+f*w*.35])
        A = np.array(A); s.grade(np.concatenate([A, A[:, ::-1]-f*.0015], 1), cor=cor, fecha=True, volta=False); q = s.P[-1]; n = np.cross(q['V'][q['T'][:, 1]]-q['V'][q['T'][:, 0]], q['V'][q['T'][:, 2]]-q['V'][q['T'][:, 0]]); i = n[:len(n)//2]@f
        if (np.linalg.norm(n, axis=1)*np.where(np.arange(len(n)) % (len(n)//(m)) < len(n)//(m)//2, n@f, 0)).sum() < 0: q['T'] = q['T'][:, ::-1]; q['U'] = q['U'][:, ::-1]
        return s
    def rebite(s, p, r=.006, cor='ouro', d=(0, -1, 0)): return s.vira([(0, r), (r*.5, r*.8), (r*.75, 0)], p, cor, 7, d)
    def corda(s, p, R_, h, cor='fibra', d=(0, 0, 1), n=4, r=None, cr=14): r = r or h/n/1.7; [s.aro(np.asarray(p, float)+un(d)*h*((i+.5)/n-.5), R_+r*.3, r, cor, d, cr, 5) for i in range(n)]; return s
    def junta(s, o, p=(0, 0, 0), R=None, t=1.):
        for q in o.P: v = q['V']*t; v = v if R is None else v@np.asarray(R).T; s.P.append(dict(q, V=v+np.asarray(p, float)))
        return s
    def chao(s): z = min(p['V'][:, 2].min() for p in s.P); [p.__setitem__('V', p['V']-[0, 0, z]) for p in s.P]; return s
    def icone(s, *a, **k):
        if not getattr(s, 'rola', 0): return kit.icone(s, *a, **k)
        m = s.m if hasattr(s, 'm') else s.monta(); R = roda((0, 1, 0), s.rola); o = Peca(s.nome, gira=s.gira, alto=s.alto); o.m = dict(m, V=m['V']@R.T, N=m['N']@R.T); return kit.icone(o, *a, **k)
