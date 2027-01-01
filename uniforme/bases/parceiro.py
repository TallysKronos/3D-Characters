"""Acessorios do parceiro: a mesma receita veste qualquer criatura, porque a medida sai do corpo dela (criatura.py). Cada peca se prende a um osso so, em extras.osso.
 parceiro('nome', '#a #b #c #d', 'dober', coleira='fita', pingente='guizo', dorso='sela', pinta=f, enfeita=f)   mesma ideia das armas
 python parceiro.py de=parceiro [nome] [em=dober,rabbito] [rapido]   exemplos: saida/parceiro/<criatura>/<nome>_<peca>.glb, _prova/parceiro.jpg e mapas/parceiro.png
 python parceiro.py neutras [criaturas]   formas lisas, em _prova/parceiro_neutras_<n>.jpg
Peca que nao cabe no corpo (sela em quem anda em pe, argola em quem nao tem orelha) fica de fora e entra em o.faltou."""
from kit import *
from criatura import Criatura, NA, MIOLO, TRONCO
import copy
from functools import lru_cache
FORMAS = dict(coleira='fita corda elos gola lenco espinhos', pingente='guizo medalha gema estrela', laco='simples duplo flor', peitoral='tiras placa', dorso='capa-curta capa-longa manta sela sela-alta alforje', orelha='argola faixa guizo', cabeca='flores chapeu coroa', cauda='argola laco guizos')
corpo = lru_cache(None)(Criatura); G = np.linspace(0, 360, 33)
class Parceiro(Base):
    AREAS = dict(faixa=(20, 20, 980, 110, 'FAIXA', 'coleira, tiras, coroa e faixa de orelha|dá a volta, a frente fica no meio'), pano=(20, 150, 620, 470, 'PANO', 'capa, manta, lenço, gola e chapéu|em cima: pescoço · embaixo: barra · o meio é a linha das costas'), assento=(660, 150, 340, 230, 'ASSENTO', 'visto de cima|em cima: lado da cabeça'), aba=(660, 400, 340, 220, 'ABA E ALFORJE', 'vale nos dois lados'), medalha=(20, 640, 250, 250, 'MEDALHA', 'vista de frente'), laco=(290, 640, 330, 250, 'LAÇO', 'dá a volta em cada metade'), placa=(640, 640, 360, 250, 'PLACA DO PEITO', 'vista de frente'))
    def folha_(s, A, B, area, verso='d', borda=None, fecha=False, u=None, v=None, cor=None):
        """chapa entre a face de fora A[linha, coluna] e a de dentro B, com beira; fecha = as colunas dao a volta"""
        A, B = np.asarray(A, float), np.asarray(B, float); m, n = A.shape[:2]; c = lambda e: np.linalg.norm(np.diff(A, axis=e), axis=2).sum(e).mean()
        if area: w, h = s.AREAS[area][2:4]; s.ESTICA.setdefault(area, (c(0)/h)/(c(1)*(1 if u is None else 1/np.ptp(u))/w))
        u = np.linspace(0, 1, n) if u is None else u; v = np.linspace(0, 1, m) if v is None else v; I = np.arange(m*n).reshape(m, n); F = [(I[i, j], I[i+1, j], I[i+1, j+1], I[i, j+1]) for i in range(m-1) for j in range(n-1)]; uv = np.stack(np.broadcast_arrays(np.asarray(u)[None], np.asarray(v)[:, None]), 2).reshape(-1, 2)
        a, b = A.reshape(-1, 3), B.reshape(-1, 3); Q = a[np.array(F)]; x = np.cross(Q[:, 2]-Q[:, 0], Q[:, 3]-Q[:, 1]); vira = np.einsum('ij,ij->', x, (a-b)[np.array(F)].mean(1)) < 0; w = lambda f, k: tuple(f[::-1]) if k else tuple(f)
        s._(a, [w(f, vira) for f in F], [[uv[i] for i in w(f, vira)] for f in F] if cor is None else None, area if cor is None else None, cor, liso=True); s._(b, [w(f, not vira) for f in F], None, None, verso)
        R = [(I[0], 0), (I[-1], 1)]+([] if fecha else [(I[:, 0], 1), (I[:, -1], 0)]); V = np.vstack([a, b]); k = m*n; s._(V, [w((i, j, j+k, i+k), vira ^ bool(q)) for L, q in R for i, j in zip(L[:-1], L[1:])], None, None, borda or verso); return s
    def em_(s, p, fora, cima, f):
        """monta f() num canto proprio (x = lado, -y = para fora, z = para cima) e leva a peca para p"""
        k = len(s.P); f(); y = -un(fora); z = np.asarray(cima, float); z = un(z-y*(z@y)); x = np.cross(y, z); R = np.stack([x, y, z], 1)
        for q in s.P[k:]: q['V'] = q['V']@R.T+np.asarray(p, float)
        return s
    def em(s, onde, f):
        """enfeite num encaixe (ver ENCAIXES). Meca como se o lugar tivesse 10 cm de raio: a base aumenta ou diminui para cada criatura. Lugar que o corpo nao tem e pulado"""
        if onde not in ENCAIXES: raise KeyError(f'{onde}: encaixe nao existe. Use: {" ".join(ENCAIXES)}')
        for k, p, fora, cima, u in s.Q.get(onde, ()):
            i = len(s.P); s.em_((0, 0, 0), fora, cima, lambda: f(s))
            for q in s.P[i:]: q['V'] = q['V']*(u/.10)+np.asarray(p, float)
            s.partes[k] += range(i, len(s.P))
        return s
    def marca(s, onde, k, p, fora, cima, u): s.Q.setdefault(onde, []).append((k, p, fora, cima, u)); s.E[onde] = tuple(p)
    def banda(s, an, larg, esp, folga=None, area='faixa', verso='noite', ossos=None):
        """tira que da a volta no corpo e acompanha a pele na beira de cima e na de baixo"""
        folga = .006*s.K.alto if folga is None else folga; L = [s.K.corte(an.c+an.n*larg*t, an.n, an.f, **(ossos or {})) or an for t in (.5, 0, -.5)]; L = [q if .6 < q.medio/an.medio < 1.7 else an for q in L]
        P = lambda e: np.array([[q.ponto(g)+q.normal(g)*e+(an.n*larg*t+an.n*((an.c-q.c)@an.n) if q is an else 0) for g in G-180] for q, t in zip(L, (.5, 0, -.5))]); s.folha_(P(folga+esp), P(0), area, verso, fecha=True); return s
    def roda_(s, an, fora, n=48): return [an.ponto(g, fora) for g in np.arange(n)*360/n]
    # ---- pecas soltas, no canto proprio de em_
    def laco_(s, r, forma='simples'):
        if forma == 'flor': [s.lamina_((0, -.02*r*(i % 2), 0), (np.cos(a), -.25, np.sin(a)), r*.95, r*.72, 'a' if i % 2 else 'b', forma='petala', esp=r*.07) for i, a in enumerate(np.radians(np.arange(8)*45+90))]; s.bola((0, -r*.12, 0), r*.27, 'c'); return
        for e, t in ((1., 0),)+(((.72, -.16),) if forma == 'duplo' else ()):
            for k in (-1, 1): s.torno(np.array([(.02, .10), (.25, .34), (.62, .47), (.92, .40), (1.05, .16)])*r*e, 10, (0, t*r, 0), (k, 0, .28 if t == 0 else .75), area='laco' if t == 0 else None, cor=None if t == 0 else 'b', chato=.5, liso=True)
        for k in (-1, 1): s.placa(np.array([(-.13, 0), (.13, 0), (.24, -1.0), (0, -.82), (-.24, -1.0)])*r, r*.05, r*.03, r*.02, cor='b', onde=(0, r*.08, 0), R=roda((0, 1, 0), -k*24), passo=.3)
        s.gema((0, -r*.16, 0), r*.21, 'c', (0, -1, 0), .9, 8)
    def guizo_(s, r, cor='ouro'): s.torno([(-r, r*.15), (-r*.72, r*.72), (-r*.12, r), (r*.12, r), (r*.72, r*.72), (r, r*.15)], 12, (0, 0, -r*1.15), cor=cor, liso=True); s.torno([(-r*.10, r*1.06), (r*.10, r*1.06)], 12, (0, 0, -r*1.15), cor='d'); s.caixa((r*.16, r*.5, r*.62), (0, -r*.60, -r*1.98), cor='noite', ch=.001); s.anel((0, 0, -r*.02), r*.24, r*.09, 'd', (1, 0, 0))
    def pende(s, forma, r):
        if forma == 'guizo': s.guizo_(r)
        if forma == 'medalha': s.placa(regular(16, r*1.15), r*.16, r*.14, r*.10, (), 'medalha', onde=(0, 0, -r*1.25), quad=(0, 0, r*1.15), passo=.3); s.anel((0, 0, -r*.04), r*.24, r*.09, 'd', (1, 0, 0))
        if forma == 'gema': s.gema((0, 0, -r*1.1), r*.72, 'c', (0, 0, 1), 1.35); s.anel((0, 0, -r*.1), r*.24, r*.09, 'd', (1, 0, 0))
        if forma == 'estrela': s.placa(SIMB['estrela']*r*1.25, r*.26, r*.14, r*.10, [(0, 0, r*.42)], cor='c', onde=(0, 0, -r*1.3), passo=.4); s.anel((0, 0, -r*.04), r*.24, r*.09, 'd', (1, 0, 0))
    # ---- coleira, laco e peito
    def coleira(s, forma):
        s.ESTICA.pop('faixa', None); an, H = s.K.pescoco, s.K.alto; u = min(an.medio, .16*H); s.fora = f = {'fita': .05, 'corda': .17, 'elos': .16, 'gola': .10, 'lenco': .08, 'espinhos': .07}[forma]*u+.006*H
        if forma in ('fita', 'espinhos'): s.banda(an, .36*u, .05*u); s.em_(an.ponto(90, f), an.normal(90), an.n, lambda: s.caixa((.34*u, .09*u, .44*u), (0, 0, -.22*u), cor='d', ch=.02*u))
        if forma == 'espinhos': [s.chifre(an.ponto(g, f*.7), an.normal(g), .30*u, .09*u, 'd', (0, 0, .15)) for g in np.arange(30, 331, 30) if g != 90]
        if forma == 'corda': P = lambda q: [an.ponto(g, .09*u)+(an.normal(g)*np.cos(w)+an.n*np.sin(w))*.06*u for g in np.arange(96)*3.75 for w in [np.radians(g*11)+q]]; [s.tubo(P(q), .066*u, 5, cor=c, volta=True) for q, c in ((0, 'a'), (np.pi, 'b'))]
        if forma == 'elos':
            n = int(np.clip(round(an.volta/(.30*u)), 12, 30))
            for i in range(n): g = i*360/n; t = un(an.ponto(g+4)-an.ponto(g-4)); e = an.normal(g) if i % 2 else an.n; x = np.cross(e, t); c = an.ponto(g, .09*u); s.tubo([c+t*np.cos(a)*.21*u+x*np.sin(a)*.10*u for a in np.radians(np.arange(8)*45)], .042*u, 5, cor='d' if i % 2 else 'a', volta=True)
        if forma == 'gola':
            g_ = np.linspace(-180, 180, 97); w = np.sin(np.radians(g_*12)); P = lambda e: np.array([[an.ponto(g, d*u+.004*H, (h*k-.12*d+e)*u) for g, k in zip(g_, w)] for d, h in ((0, .03), (.28, .12), (.56, .17))]); s.folha_(P(.03), P(-.03), 'pano', 'b', 'c', fecha=True); s.banda(an, .22*u, .07*u)
        if forma == 'lenco':
            s.banda(an, .24*u, .07*u); g_ = np.linspace(-82, 82, 17); R = []; r0 = an.raio(g_)
            for t in np.linspace(0, 1, 7):
                d = t*1.05*u; q = s.K.corte(an.c-an.n*d, an.n, an.f); k = (1-abs(g_)/82)**.8*.92+.08; ps = []
                for g, kk, r in zip(g_, k, r0): z = d*kk; c = an.c-an.n*z; c2 = s.K.corte(c, an.n, an.f); e = an.normal(g); b = an.ponto(g); alvo = max((c2.ponto(g)-b)@e if c2 else 0, -.02*u); ps.append(b-an.n*z+e*(min(alvo, z*.9)+.09*u))
                R.append(ps)
            A = np.array(R); N = np.array([an.normal(g) for g in g_]); s.folha_(A+N*.03*u, A, 'pano', 'b', 'b'); s.em_(an.ponto(180, .10*u), an.normal(180), an.n, lambda: s.laco_(.34*u))
        s.marca('coleira', 'coleira', an.ponto(0, f), an.normal(0), an.n, u); [s.marca('pescoco', 'coleira', an.ponto(g, f), an.normal(g), an.n, u) for g in (70, -70)]
    def pingente(s, forma): an = s.K.pescoco; u = min(an.medio, .16*s.K.alto); r = np.clip(.24*u, .018*s.K.alto, .05*s.K.alto); p = an.ponto(0, getattr(s, 'fora', .03*u)+r*.25); fr = un(an.f*[1, 1, 0]+[0, -.35, 0]); p = p+fr*max(0, *(s.pele(p-[0, 0, r*k], fr, 4*r)+.25*r for k in (1.2, 2.2))); s.em_(p, fr, (0, 0, 1), lambda: s.pende(forma, r))
    def laco(s, forma): an = s.K.pescoco; u = min(an.medio, .16*s.K.alto); g = 72 if s.K.quatro else 0; fo = getattr(s, 'fora', .03*u)+.10*u; s.em_(an.ponto(g, fo), an.normal(g), an.n if not s.K.quatro else (0, 0, 1), lambda: s.laco_(.72*u, forma))
    def peitoral(s, forma):
        an, K, H = s.K.pescoco, s.K, s.K.alto; to = K.fatia(.16) if K.quatro else K.fatia_z(K.z0+(K.z1-K.z0)*.42); u = min(to.medio, .15*H); w = .20*u; e = .05*u; to = to if K.quatro else to; s.banda(to, w, e, ossos=dict(ossos=TRONCO)); s.banda(an, w*.85, e)
        def tira(g0, g1):                                  # liga a volta do pescoco a do torax por cima da pele
            a, b = an.ponto(g0), to.ponto(g1); fo = un(an.normal(g0)+to.normal(g1)); lado = un(np.cross(b-a, fo)); M = []
            for t in np.linspace(0, 1, 9): p = a*(1-t)+b*t; M.append(p+fo*s.pele(p, fo, H*.35))
            M = np.array(M); M[1:-1] = (M[:-2]+2*M[1:-1]+M[2:])/4; M += fo*.008*H; L = np.array([[p-lado*w*.5, p, p+lado*w*.5] for p in M]); s.folha_(L+fo*e, L, 'faixa', 'noite'); return M, fo
        M, fo = tira(0, 0); tira(180, 180) if K.quatro else [tira(k, k) for k in (150, 210)]; i = 3 if K.quatro else 4; p = M[i]+fo*e; cima = un(M[i-2]-M[i+2])
        if forma == 'tiras': s.em_(p, fo, cima, lambda: (s.anel((0, -.03*u, 0), .22*u, .04*u, 'd', (0, 1, 0), 14), s.gema((0, -.05*u, 0), .13*u, 'c', (0, -1, 0), .7)))
        else: C = np.array([(0, .62), (.42, .50), (.52, .05), (.30, -.42), (0, -.68), (-.30, -.42), (-.52, .05), (-.42, .50)])*u; s.em_(p, fo, cima, lambda: (s.placa(C, .09*u, .07*u, .05*u, [(0, .1*u, .15*u), (0, -.35*u, .12*u)], 'placa', onde=(0, -.01*u, 0), quad=(0, 0, .68*u), passo=.2, bojo=lambda x, z: -x*x*.9/u), s.gema((0, -.16*u, .1*u), .12*u, 'c', (0, -1, 0), .6)))
        s.marca('peito', 'peitoral', p, fo, cima, u); s.ESTICA['placa'] = 360/250
    def pele(s, p, d, longe):
        """quanto andar de p na direcao d ate sair da pele (raio contra os triangulos do miolo)"""
        A = s.K.tri((*TRONCO, 'pescoco')); a, b, c = A[:, 0], A[:, 1], A[:, 2]; e1, e2 = b-a, c-a; o = p-d*longe*.5; h = np.cross(d, e2); q = np.einsum('ij,ij->i', e1, h); ok = abs(q) > 1e-14; q = np.where(ok, q, 1); t0 = o-a; u = np.einsum('ij,ij->i', t0, h)/q; k = np.cross(t0, e1); v = k@d/q; t = np.einsum('ij,ij->i', e2, k)/q; m = ok & (u >= 0) & (v >= 0) & (u+v <= 1) & (t > 0) & (t < longe*1.5); return t[m].max()-longe*.5 if m.any() else 0.
    # ---- costas
    def lombo(s, us, gs, folga):
        """pontos sobre o dorso de quem anda em quatro patas: estacoes us (0 = ombro, 1 = anca) e angulos gs a partir da linha das costas"""
        F = [s.K.fatia(x) or s.K.torax for x in us]; R = np.array([f.raio(180+np.asarray(gs)) for f in F]); C = np.array([f.c for f in F]); B = R.copy(); C2 = C.copy()
        for _ in range(2): B[1:-1] = np.maximum(R[1:-1], (B[:-2]+2*B[1:-1]+B[2:])/4); C2[1:-1] = (C2[:-2]+2*C2[1:-1]+C2[2:])/4
        d = np.maximum(0, np.linalg.norm(C-C2, axis=1))[:, None]; return np.array([[c+f.normal(180+g)*(r+folga+k) for g, r, k in zip(gs, rr, np.broadcast_to(dd, len(gs)))] for c, f, rr, dd in zip(C2, F, B, d)]), np.array([[f.normal(180+g) for g in gs] for f in F])
    def dorso(s, forma):
        K, H = s.K, s.K.alto; fo = .012*H
        if forma in ('capa-curta', 'capa-longa', 'manta') and K.quatro:
            a, b, ab = {'capa-curta': (-.02, .55, 78), 'capa-longa': (-.02, 1.02, 96), 'manta': (.16, .86, 88)}[forma]; gs = np.linspace(-ab, ab, 25); us = np.linspace(a, b, 13); A, N = s.lombo(us, gs, fo)
            if forma != 'manta':
                an = K.pescoco; p0 = np.array([an.ponto(180+g*.9*s.lado180(an), .05*an.medio) for g in gs]); meio = (p0+A[0])/2; n0 = np.array([an.normal(180+g*.9*s.lado180(an)) for g in gs]); meio = np.array([p+n*max(0, s.pele(p, n, .5*an.medio)+fo) for p, n in zip(meio, un(n0+N[0]))]); A = np.concatenate([p0[None], meio[None], A]); N = np.concatenate([n0[None], un(n0+N[0])[None], N]); k = np.linspace(0, 1, len(A))**2; A += N*(k*.03*H)[:, None, None]*(1+.5*np.cos(np.radians(gs*9)))[None, :, None]
                s.tubo(s.roda_(an, .06*an.medio), .06*an.medio, 6, cor='d', volta=True); s.em_(an.ponto(0, .10*an.medio), an.normal(0), an.n, lambda: s.gema((0, 0, 0), .15*min(an.medio, .16*H), 'c', (0, -1, 0), .7))
            else: s.banda(K.fatia(.40), .07*H, .008*H, ossos=dict(ossos=TRONCO))
            d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A[:, 12], axis=0), axis=1))]; s.folha_(A+N*.007*H, A-N*.002*H, 'pano', 'b', 'c', v=d/d[-1]); i = len(A)//2; s.marca('dorso', 'dorso', A[i, 12], N[i, 12], A[0, 12]-A[-1, 12], .12*H); [s.marca('flanco', 'dorso', A[i+1, j]+N[i+1, j]*.008*H, N[i+1, j], (0, 0, 1), .12*H) for j in (3, 21)]; return
        if forma in ('capa-curta', 'capa-longa'):
            an = K.pescoco; z0 = an.c[2]; c = z0-K.V[:, 2].min(); z1 = z0-c*(.50 if forma == 'capa-curta' else .86); zs = np.linspace(z0, z1, 12); gs = np.linspace(-62, 62, 25); r = np.zeros(25); L = []; ce = an.c*[0, 1, 0]; fenda = K.J[K.osso_cauda][2]+.05*H if K.cauda is not None else -9
            for i, z in enumerate(zs):
                t = i/11; q = K.fatia_z(z) if i else None; w = np.radians(180+gs*(1+.12*t)); D = np.stack([np.sin(w), -np.cos(w), 0*w], 1)
                if q is not None: r = np.maximum(r, [(q.ponto(180+g*(1+.12*t))-ce-[0, 0, z])@d for g, d in zip(gs, D)])
                else: r = np.array([an.raio(180+g)+.04*an.medio for g in gs])
                L.append(ce+[0, 0, z]+D*(r+fo*(t > 0)+.10*H*t*t*(1+.35*np.cos(np.radians(gs*12))))[:, None]); 
            A = np.array(L); N = un(np.stack([A[..., 0]-ce[0], A[..., 1]-ce[1]+.02*H, 0*A[..., 0]], 2)); v = np.linspace(0, 1, 12)
            if z1 < fenda:                                 # a cauda passa por uma abertura no meio
                k = np.clip((fenda-zs)/(.10*H), 0, 1)
                for m, j in ((slice(0, 13), 12), (slice(12, 25), 12)): B = A[:, m].copy(); sg = np.linspace(1, 0, 13) if m.start else np.linspace(0, 1, 13); B[:, :, 0] += (1 if m.start else -1)*sg[None]*k[:, None]*.09*H*(1 if A[0, 20, 0] > A[0, 4, 0] else -1); s.folha_(B+N[:, m]*.007*H, B-N[:, m]*.002*H, 'pano', 'b', 'c', u=np.linspace(0, .5, 13)+(.5 if m.start else 0), v=v)
            else: s.folha_(A+N*.007*H, A-N*.002*H, 'pano', 'b', 'c', v=v)
            s.tubo(s.roda_(an, .05*an.medio), .06*an.medio, 6, cor='d', volta=True); s.em_(an.ponto(0, .10*an.medio), an.normal(0), an.n, lambda: s.gema((0, 0, 0), .15*min(an.medio, .16*H), 'c', (0, -1, 0), .7)); s.marca('dorso', 'dorso', A[4, 12]+N[4, 12]*.008*H, N[4, 12], (0, 0, 1), .12*H); return
        if not K.quatro: raise LookupError('so veste quem anda em quatro patas')
        L = abs(K.y1-K.y0); um = .46; A, N = s.lombo(np.linspace(.20, .74, 9), np.linspace(-72, 72, 17), fo*.7); s.folha_(A+N*.006*H, A-N*.002*H, 'pano', 'b', 'c'); s.banda(K.fatia(.34), .05*H, .008*H, .016*H, ossos=dict(ossos=TRONCO))
        if forma == 'alforje':
            for k in (-1, 1):
                f = K.fatia(um); g = 180+k*84; t = (.34*L, .11*H, .20*H); s.ESTICA['aba'] = (t[2]/220)/(t[0]/340); p = f.ponto(g, fo*2+t[1]*.5); s.em_(p-[0, 0, t[2]*.55], f.normal(g)*[1, 0, 0], (0, 0, 1), lambda: (s.caixa(t, areas=dict(frente='aba'), cor='a', canto='a', ch=.02*H), s.caixa((t[0]*1.06, t[1]*1.12, t[2]*.36), (0, 0, t[2]*.72), cor='b', ch=.015*H), s.caixa((t[0]*.16, t[1]*.2, t[2]*.26), (0, -t[1]*.56, t[2]*.58), cor='d', ch=.004*H))); s.marca('flanco', 'dorso', p-[0, 0, t[2]*.55]+f.normal(g)*[1, 0, 0]*t[1]*.5+[0, 0, t[2]*.27], f.normal(g)*[1, 0, 0], (0, 0, 1), .12*H)
            B, M = s.lombo([um-.07, um+.07], np.linspace(-84, 84, 15), fo*1.9); s.folha_(B+M*.012*H, B, 'faixa', 'noite'); return
        alta = forma == 'sela-alta'; us = np.linspace(.28, .64, 13); t = np.linspace(-1, 1, 13); gs = np.linspace(-44, 44, 13); A, N = s.lombo(us, gs, fo*1.4); x = gs/44; perf = np.where(t < 0, abs(t)**3*(.085 if alta else .05), abs(t)**2.4*(.13 if alta else .06))*H; h = .026*H+perf[:, None]*(1-.55*x**2)[None]; h = h*(1-.55*abs(x)**4)[None]; U = N.copy(); U[..., 2] += .8; U = un(U); s.folha_(A+U*h[..., None], A, 'assento', 'd', 'd')
        for k in (-1, 1):
            g = np.linspace(40, 92, 8)*k; B, M = s.lombo(np.linspace(.34, .58, 7), g, fo*1.9); q = np.linspace(-1, 1, 7); B = np.array([[B[i, 0]*(1-e)+B[i, j]*e for j, e in enumerate(np.linspace(0, 1, 8)*0+1)] for i in range(7)]); B[:, -1, 2] += .05*H*q**2; s.folha_(np.swapaxes(B+M*.012*H, 0, 1), np.swapaxes(B, 0, 1), 'aba', 'd', 'd')
            s.marca('flanco', 'dorso', B[3, 5]+M[3, 5]*.022*H, M[3, 5], (0, 0, 1), .10*H); p = B[3, -1]+M[3, -1]*.02*H; s.tubo([B[3, 3]+M[3, 3]*.018*H, p, p-[0, 0, .03*H]], .008*H, 5, cor='noite'); s.em_(p-[0, 0, .03*H], (0, -1, 0), (0, 0, 1), lambda: s.tubo(np.array([(0, 0, 0), (-.035, 0, -.03), (-.035, 0, -.07), (.035, 0, -.07), (.035, 0, -.03)])*H, .008*H, 5, cor='d', volta=True))
        topo = A[0, 6]+U[0, 6]*h[0, 6]; s.gema(topo+[0, 0, .012*H], .024*H, 'c', (0, 0, 1), .9); c = A[6, 6]+U[6, 6]*h[6, 6]; s.E['assento'] = tuple(c); s.extra['assento'] = c
    # ---- cabeca, orelha e cauda
    def orelha(s, forma):
        an = s.K.orelha; u = max(an.medio, .028*s.K.alto)
        for k in (1, -1):
            i = len(s.P); s.metade = i
            if forma == 'argola': e = an.ponto(90, 0); s.em_(e-[0, 0, .25*u], an.f, (0, 0, 1), lambda: s.tubo([(np.cos(a)*.62*u, 0, np.sin(a)*.62*u) for a in np.radians(np.arange(16)*22.5)], .13*u, 6, cor='d', volta=True))
            if forma == 'faixa': s.banda(an, .8*u, .10*u, .05*u, ossos=dict(ossos=(s.K.osso_orelha,)))
            if forma == 'guizo': e = an.ponto(90, .1*u); s.em_(e, an.f, (0, 0, 1), lambda: s.guizo_(.48*u))
            if k < 0:
                for q in s.P[i:]: q['V'] = q['V']*[-1, 1, 1]; q['T'] = q['T'][:, ::-1]; q['U'] = q['U'][:, ::-1]
    def cabeca(s, forma):
        K, H = s.K, s.K.alto; t, j = K.topo, K.J[K.osso_cabeca]; h = max(t[2]-j[2], .06*H); an = K.corte(t-[0, 0, .34*h], (0, 0, 1), (0, -1, 0), (K.osso_cabeca,)); u = min(an.medio, .17*H)
        if forma == 'flores':
            s.tubo(s.roda_(an, .03*u), .07*u, 6, cor='folhagem', volta=True); n = 9
            for i in range(n): g = i*360/n; s.em_(an.ponto(g, .07*u), an.normal(g)+[0, 0, .45], (0, 0, 1), lambda: ([s.lamina_((0, 0, 0), (np.cos(a), -.3, np.sin(a)), .26*u, .20*u, 'a' if i % 2 else 'b', forma='petala', esp=.02*u) for a in np.radians(np.arange(5)*72+90)], s.bola((0, -.05*u, 0), .08*u, 'c'))); g += 180/n; s.lamina_(an.ponto(g, .04*u), an.normal(g)+[0, 0, .9], .3*u, .14*u, 'folhagem', an.normal(g))
        if forma == 'coroa': g_ = np.linspace(-180, 180, 41); P = lambda e: np.array([[an.ponto(g, e, (b+(.34*(1-abs(((g+180)/45) % 1-.5)*2)**1.2 if b > .2 else 0))*u) for g in g_] for b in (-.06, .12, .24)]); s.folha_(P(.09*u), P(.02*u), 'faixa', 'd', 'd', fecha=True); [s.gema(an.ponto(g, .10*u, .08*u), .08*u, 'c', an.normal(g), .8) for g in np.arange(0, 360, 45)]
        if forma == 'chapeu': s.em_(t-[0, 0, .10*h], (0, -1, .15), (.12, .10, 1), lambda: (s.torno([(0, .56*u), (.06*u, .60*u), (.55*u, .32*u), (1.15*u, .03*u)], 14, area='pano', liso=True), s.torno([(-.07*u, .60*u), (0, .70*u), (.10*u, .66*u), (.13*u, .55*u)], 14, cor='b', liso=True), s.bola((0, 0, 1.2*u), .16*u, 'c')))
        s.marca('testa', 'cabeca', an.ponto(0, .10*u), an.normal(0), (0, 0, 1), u); s.marca('topo', 'cabeca', t, (0, -1, 0), (0, 0, 1), u); [s.marca('tempora', 'cabeca', an.ponto(g, .06*u), an.normal(g), (0, 0, 1), u) for g in (78, -78)]
    def cauda(s, forma):
        an = s.K.cauda; u = max(an.medio, .024*s.K.alto); o = dict(ossos=dict(ossos=tuple(x for x in s.K.ossos if x.startswith(('cauda', 'rabo'))), perto=an.medio*3+.05*s.K.alto)); f = max(0, u-an.medio)
        if forma == 'argola': s.banda(an, .75*u, .22*u, .08*u, verso='d', **o); [s.tubo([an.ponto(g, .32*u, k*.42*u) for g in np.arange(24)*15], .09*u, 5, cor='d', volta=True) for k in (-1, 1)]
        if forma == 'laco': s.tubo(s.roda_(an, .05*u), .14*u, 6, cor='b', volta=True); s.em_(an.ponto(0, .30*u), an.normal(0), (0, 0, 1) if abs(an.normal(0)[2]) < .8 else an.n, lambda: s.laco_(np.clip(2.2*u, .05*s.K.alto, .09*s.K.alto)))
        if forma == 'guizos': s.tubo(s.roda_(an, .05*u), .13*u, 6, cor='a', volta=True); [s.em_(an.ponto(g, .2*u), an.normal(g)+[0, .01, 0], (0, .01, 1), lambda: s.guizo_(.55*u)) for g in (100, 180, 260)]
        s.marca('cauda', 'cauda', an.ponto(0, .25*u), an.normal(0), an.n, u)
    def lado180(s, an): return 1 if an.l[0]*s.K.torax.l[0] > 0 else -1
ENCAIXES = dict(coleira='frente da coleira', pescoco='os dois lados da coleira', peito='meio do peitoral', dorso='meio da capa ou da manta', flanco='os dois lados da manta, da sela, do alforje ou da capa de quatro patas', testa='frente da peca de cabeca', tempora='os dois lados da peca de cabeca', topo='alto da cabeca', cauda='peca da cauda')
ORDEM = ('dorso', 'peitoral', 'coleira', 'pingente', 'laco', 'orelha', 'cabeca', 'cauda')
def parceiro(nome, cores, criatura, pinta=None, enfeita=None, **pecas):
    s = Parceiro(nome, 'parceiro', cores); s.K = K = corpo(criatura); s.E = {}; s.Q = {}; s.faltou = {}; s.partes = {}
    for k, c in dict(faixa='a', pano='a', assento='b', aba='a', medalha='ouro', laco='a', placa='a').items(): s.pinta(k, lambda q: q.fundo(c))
    assert not set(pecas)-set(ORDEM), f'peca desconhecida: {set(pecas)-set(ORDEM)}'
    for k in ORDEM:
        f = pecas.get(k)
        if not f: continue
        if f not in FORMAS[k].split(): raise ValueError(f'{k}: {f} nao existe. Use: {FORMAS[k]}')
        precisa = dict(orelha=K.orelha, cauda=K.cauda, cabeca=True, dorso=K.torax if K.quatro else K.pescoco, peitoral=K.torax and K.pescoco).get(k, K.pescoco); i = len(s.P)
        if precisa is None: s.faltou[k] = 'o corpo nao tem esse lugar'; continue
        try: getattr(s, k)(f)
        except LookupError as e: s.faltou[k] = str(e); s.P = s.P[:i]; continue
        s.partes.update({'orelha_E': [*range(i, s.metade)], 'orelha_D': [*range(s.metade, len(s.P))]} if k == 'orelha' else {k: [*range(i, len(s.P))]})
    pinta and pinta(s); enfeita and enfeita(s); return s
def osso(s, k):
    """em que osso a peca se prende"""
    K = s.K
    if k.startswith('orelha'): return K.osso_orelha[:-1]+k[-1]
    if k == 'cauda': return K.osso_cauda
    if k == 'cabeca': return K.osso_cabeca
    if k in ('pingente', 'laco') and 'coleira' in s.partes: k = 'coleira'
    if k == 'dorso' and 'assento' in s.E: return K.osso_de([s.E['assento']], TRONCO)
    return K.osso_de(np.vstack([s.P[i]['V'] for i in s.partes[k]]), TRONCO if k in ('dorso', 'peitoral') else MIOLO)
def grava(s, pasta=None):
    """um .glb por peca, com a origem na junta do osso dela: no jogo, e so pendurar no osso de extras.osso"""
    L = []
    for k, I in s.partes.items():
        o = copy.copy(s); o.__dict__.pop('m', None); n = osso(s, k); J = s.K.J[n]; o.P = [dict(p, V=p['V']-J) for p in (s.P[i] for i in I)]; o.nome = f'{s.nome}_{k}'; o.extra = dict(osso=n, criatura=s.K.nome, peca=k)
        if k == 'dorso' and 'assento' in s.E: x, y, z = np.array(s.E['assento'])-J; o.extra['assento'] = [round(float(v), 4) for v in (x, z, -y)]
        L.append(Base.grava(o, f'{pasta or AQ+"/saida/parceiro"}/{s.K.nome}/{o.nome}.glb'))
    return L
def movido(s, clipe, t, **k):
    """foto no meio de um clipe: a criatura dobra e cada peca acompanha o osso dela"""
    s.m = s.m if hasattr(s, 'm') else s.monta(); P = s.K.pose(clipe, t); V = s.m['V'].copy(); N = s.m['N'].copy(); c = np.r_[0, np.cumsum([len(p['V']) for p in s.P])]
    for q, I in s.partes.items(): n = osso(s, q); R, o = P[n]; i = np.concatenate([np.arange(c[j], c[j+1]) for j in I]); V[i] = (V[i]-s.K.J[n])@R.T+o; N[i] = N[i]@R.T
    x = copy.copy(s); x.K = copy.copy(s.K); x.K.m = dict(s.K.m, V=s.K.dobra(P)); x.m = dict(s.m, V=V, N=N); m = x.K.m; f = np.cross(m['V'][m['T'][:, 1]]-m['V'][m['T'][:, 0]], m['V'][m['T'][:, 2]]-m['V'][m['T'][:, 0]]); W = np.zeros_like(m['V']); [np.add.at(W, m['T'][:, q], f) for q in range(3)]; m['N'] = un(W); return vestido(x, **k)
def vestido(s, ang=(30, 90), L=300, H=300, fundo=(232, 236, 242), alto=8., perto=0.):
    """foto da criatura com a peca"""
    K = s.K.m; m = s.m if hasattr(s, 'm') else s.monta(); n = len(K['V']); M = dict(V=np.vstack([K['V'], m['V']]), N=np.vstack([K['N'], m['N']]), T=np.vstack([K['T'], m['T']+n]), TU=np.concatenate([K['TU'], m['TU']]), TM=np.r_[K['TM'], m['TM']+len(s.K.tex)], C=np.ones(n+len(m['V']))); fs = []
    for a in ang:
        R = roda((1, 0, 0), alto)@roda((0, 0, 1), -a); V = M['V']@R.T; c = (V.max(0)+V.min(0))/2; d = np.ptp(V, axis=0); e = min(H*.92/d[2], L*.94/d[0])
        if perto: Q = V[n:]; q = (Q.max(0)+Q.min(0))/2; w = max(np.ptp(Q, axis=0)[[0, 2]].max()*perto, .34*s.K.alto); z = L/w; c, e = (q, z) if z > e else (c, e)                  # enquadra a peca
        fs.append(raster.render(dict(M, N=M['N']@R.T), [*s.K.tex, m['tex']], 0, 0, c[2], e, L, H, contorno=1.2/e, fundo=fundo, V=V-[c[0], c[1], 0]))
    return np.concatenate(fs, 1)
LISA = '#5b8fe0 #2f4f9a #ff7a6b #fbb22c'
def _um(a):
    import traceback; mon, k, f = a
    try: s = parceiro('x', LISA, mon, **({k: f} if k != 'pingente' else dict(coleira='fita', pingente=f))); return (None, s.faltou.get(k)) if s.faltou else (vestido(s, (35,) if k not in ('dorso', 'cauda') else (62,) if s.K.quatro else (140,), 260, 260, perto=1.5), len(s.m['T']))
    except Exception: return None, traceback.format_exc()[-420:]
def _ex(a):
    import importlib; de, i, mon, salva = a; s = importlib.import_module('receitas_'+de).todas()[i](mon); L = grava(s) if salva else []
    return s.nome, vestido(s, (48 if s.K.quatro else 30,), 330, 330, alto=12.), len(s.m['T']), max([os.path.getsize(x)//1024 for x in L] or [0]), len(L)
def exemplos(A):
    import importlib, time; from concurrent.futures import ProcessPoolExecutor; t0 = time.time(); pega = lambda k, d: next((a[len(k)+1:] for a in A if a.startswith(k+'=')), d); de = pega('de', 'parceiro'); MON = pega('em', 'dober,305_gravurso_crianca,265_cavalume,129_lupisco,rabbito,graofo').split(','); no = [a for a in A if '=' not in a and a != 'rapido']; T = importlib.import_module('receitas_'+de).todas(); guia(Parceiro, f'{AQ}/mapas/parceiro.png', 'Parceiro'); ix = [i for i, f in enumerate(T) if not no or any(x in f(MON[0]).nome for x in no)]
    with ProcessPoolExecutor(8) as ex: R = list(ex.map(_ex, [(de, i, m, 'rapido' not in A) for i in ix for m in MON], chunksize=2))
    n = len(MON); im = Image.new('RGB', (330*n, 330*len(ix)), '#e8ecf2'); d = ImageDraw.Draw(im)
    for j, r in enumerate(R): im.paste(Image.fromarray(r[1]), (j % n*330, j//n*330)); j % n or d.text((10, j//n*330+8), r[0], font=fonte(20), fill='#3b2140', stroke_width=3, stroke_fill='#e8ecf2')
    im.save(f'{AQ}/_prova/{de}{"_parte" if no else ""}.jpg', quality=90); print(len(ix), 'conjuntos em', n, 'criaturas;', sum(r[4] for r in R), 'arquivos;', round(time.time()-t0, 1), 's; triangulos ate', max(r[2] for r in R), '; KB por peca ate', max(r[3] for r in R))
if __name__ == '__main__' and any(a.startswith('de=') for a in sys.argv[1:]): exemplos(sys.argv[1:])
elif __name__ == '__main__':
    import time; from concurrent.futures import ProcessPoolExecutor; t0 = time.time(); sys.argv = [a for a in sys.argv if a != 'neutras']; MON = sys.argv[1].split(',') if len(sys.argv) > 1 else ['dober', '305_gravurso_crianca', '029_lacertubo', '129_lupisco', 'rabbito', 'graofo', 'girafulo']; F = [(k, f) for k, v in FORMAS.items() for f in v.split()]
    with ProcessPoolExecutor(8) as ex: R = list(ex.map(_um, [(m, k, f) for k, f in F for m in MON], chunksize=4))
    metade = -(-len(F)//3)
    for p in range(3):
        fs = F[p*metade:(p+1)*metade]; im = Image.new('RGB', (130+260*len(MON), 260*len(fs)), '#e8ecf2'); d = ImageDraw.Draw(im)
        for i, (k, f) in enumerate(fs):
            d.text((65, i*260+130), f'{k}\n{f}', font=fonte(18), fill='#3b2140', anchor='mm', align='center')
            for j, m in enumerate(MON):
                q, n = R[(p*metade+i)*len(MON)+j]
                if q is None: d.text((130+j*260+130, i*260+130), 'não leva', font=fonte(15), fill='#8d84a6', anchor='mm'); 'Traceback' in str(n) or 'File' in str(n) or 'Error' in str(n) and print(k, f, m, n); ('File' in str(n)) and print(k, f, m, n)
                else: im.paste(Image.fromarray(q), (130+j*260, i*260))
        im.save(f'{AQ}/_prova/parceiro_neutras_{p+1}.jpg', quality=90)
    print(len(F), 'formas em', len(MON), 'corpos;', round(time.time()-t0, 1), 's; triangulos ate', max([n for q, n in R if q is not None] or [0]))
