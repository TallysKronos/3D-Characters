"""Materiais das armaduras: cada um com a sua sombra e o seu brilho, sem sair da cor chapada.
A mistura Materia entra na frente da Pinta de um set: a pintura do set da as cores e os desenhos, sem sombra; depois cada peca recebe a sombra e o brilho do material dela.
A sombra que uma peca joga na outra vem de um mapa de sombra feito com as pecas do mesmo arquivo (nunca de outra peca do set: elas se misturam)."""
from placas import *
from pintar import rgb
SOL = norma([0, -.50, .87]); BR = norma([-.45, -.45, .77])
class Mapa:
    """profundidade vista do sol; sombra(P) = 0 a 1"""
    def __init__(s, pecas, passo=1.):
        T = np.concatenate([np.array([[p.V[f[0]], p.V[f[i]], p.V[f[i+1]]] for f in p.F for i in range(1, len(f)-1)]) for p in pecas]); s.x = np.array([1., 0, 0]); s.y = np.cross(SOL, s.x); s.p = passo; Q = np.stack([T@s.x, T@s.y], 2); s.o = Q.reshape(-1, 2).min(0)-4; Q = (Q-s.o)/passo; Z = T@SOL; n = np.ceil(Q.reshape(-1, 2).max(0)).astype(int)+5; s.n = n; s.z = np.full((n[1], n[0]), -1e9, np.float32)
        def em(i, y, x, B): z = B@Z[i]; s.z[y, x] = np.maximum(s.z[y, x], z)
        raster.pinta(Q, n[0], n[1], em)
    def sombra(s, P, N, folga=2.4, ate=42):
        c = N@SOL; P = P+N*3.; q = (np.stack([P@s.x, P@s.y], 1)-s.o)/s.p; z = P@SOL; r = np.zeros(len(P))
        for dx in (-.8, 0, .8):
            for dy in (-.8, 0, .8): i = np.clip((q+[dx, dy]).astype(int), 0, s.n-1); d = s.z[i[:, 1], i[:, 0]]-z; r += (d > folga) & (d < ate)
        return r/9*(c > .12)
def onda(P, k=1.): return (np.sin(P[:, 0]*.13*k+P[:, 2]*.05*k)+np.sin(P[:, 2]*.11*k-P[:, 0]*.07*k+1.3)+np.sin(P[:, 1]*.12*k+P[:, 2]*.08*k+2.1))/3
NOMES = dict(na_perna=Tinta2.na_perna, no_braco=Tinta2.no_braco, tronco=Tinta2.tronco, uv=Tinta2.uv)
norm_ = lambda v: norma(np.array(v, float))
tri = lambda x: abs(np.mod(x, 1)*2-1)
class Materia:
    MAT = {}                                             # tipo da peca (ou comeco dele) -> material
    def mat(s, T, c, corte=-.30, luz=None): T.tinta(s.C[c][0], T.t*0-9)
    def forma(s, T, d, c, onde=None, ink=1.1, corte=-.22): ink and T.tinta(TINTA, d-ink, onde); T.tinta(s.C[c][0], d, onde)
    def material(s, t):
        k = [x for x in s.MAT if t == x or (x.endswith('*') and t.startswith(x[:-1]))]; return s.MAT[max(k, key=len)] if k else 'tecido'
    def __call__(s, t, T):
        t, _, m = t.partition('@'); super().__call__(t, T); m = m or s.material(t) or 'nada'
        if m != 'nada': g = s.uv(T, t) if t in s.geo else None; getattr(s, 'm_'+m)(T, g, t)
    # ---- base comum
    def escurece(s, T, d, k=None, sol=True, claro=(.87, .74, .66)):
        """sombra dura onde d < 0 ou onde outra peca tapa o sol; cor escura vai para o frio, cor clara para o quente. Devolve o que ficou na luz"""
        a = np.clip(.5-d/T.px, 0, 1); a = np.maximum(a, np.clip((s.mapa.sombra(T.P, T.n)-.3)*2.5, 0, 1)) if sol and getattr(s, 'mapa', None) else a; l = (T.c@[.3, .59, .11])[:, None]/255; q = np.clip((l-.25)/.35, 0, 1); K = np.array(k if k is not None else [.64, .62, .74])*(1-q)+np.where((T.c[:, 2] > T.c[:, 0]-4)[:, None], [.76, .69, .84], claro)*q; T.c *= 1-a[:, None]*(1-K); return 1-a
    def clareia(s, T, d, f, onde, cor=(255, 250, 240)): a = np.clip(.5-d/T.px, 0, 1)*onde*f; T.c += (np.asarray(cor, float)-T.c)*a[:, None]
    def luz(s, T): return 255*np.clip(T.c/255, .03, 1)**.42
    def base_(s, T): return (abs(T.c-np.median(T.c, axis=0)).max(1) < 42)*1.
    def beira_(s, T):
        """distancia ate a quina, so nas placas"""
        return s.dist(T) if hasattr(T, 'dobra') and T.dobra[0] > 0 else None
    # ---- materiais
    def m_ouro(s, T, g, t):
        v = T.n@LZ; l = s.escurece(T, (v+.02)*13, (.80, .60, .40), claro=(.80, .60, .40)); s.clareia(T, (T.n[:, 2]+.72)*13, .45, 1-l, (255, 176, 70)); b = T.n@BR; q = onda(T.P, 1.7); s.clareia(T, (.80+.10*q-b)*13, .95, l*(q < .35), (255, 246, 205))
    def m_chapa(s, T, g, t):
        """metal escuro polido: duas faixas de reflexo atravessadas e filete na quina"""
        l = s.escurece(T, (T.n@LZ+.26)*13, (.56, .54, .68)); d = s.beira_(T); H = s.luz(T); x = T.P@(norma([-.62, .30, .72]) if d is None else norma([.80, 0, .60])); w = 34.; y = np.mod(x, w)
        f = (np.abs(T.n@BR-.35) < 2)*1.; s.clareia(T, np.maximum(abs(y-9)-4.2, 0)-.01+np.where(abs(y-9) < 4.2, -9, 0), .30, l*f, H); s.clareia(T, np.where(abs(y-16.5) < 1.1, -9., 9.), .30, l*f, H)
        if d is not None: s.clareia(T, abs(d-1.6)-.8, .55, l, H)
    def m_casco(s, T, g, t):
        """metal escuro em curva fechada (elmo): meia-lua de brilho com um fio ao lado"""
        l = s.escurece(T, (T.n@LZ-.02)*13, (.55, .53, .66)); H = s.luz(T); v = T.n@BR; esc = s.base_(T); x = T.P@norm_([.86, 0, .52]); x = x-np.median(x[v > .96]) if (v > .96).any() else x
        s.clareia(T, np.maximum((.945-v)*40, 1.6-abs(x+3)), .62, l*esc, H); s.clareia(T, (T.n[:, 2]+.55)*13, .20, 1-l, (150, 140, 220))
    def m_cano(s, T, g, t):
        """metal escuro enrolado na perna: um reflexo largo e um fino, de cima a baixo"""
        l = s.escurece(T, (T.n@LZ+.26)*13, (.56, .54, .68)); H = s.luz(T); a, y = s.na_perna(T); k = .62; esc = .35+.65*s.base_(T); z = 1.5*np.sin(y*.09)
        s.clareia(T, abs((a+34)*k-z)-4.2, .30, l*esc, H); s.clareia(T, abs((a+18)*k-z)-1.1, .30, l*esc, H); s.clareia(T, abs((a+128)*k)-2.4, .16, esc, (150, 146, 220))
    def m_tecido(s, T, g, t):
        """sem brilho: a sombra ondula como dobra e desce em cunha nas abas"""
        q = onda(T.P*[1, 1, .22], 1.5); d = (T.n@LZ+.24+getattr(s, 'ONDA', .17)*q)*13
        if g is not None:
            for u0, w, v0 in ((.27, .085, .10), (.66, .07, .22)): d = np.minimum(d, np.where(g['v'] > v0, (abs(g['u']-u0-.05*np.sin(g['v']*4))-w*(g['v']-v0)/(1-v0))*2*g['h'], 9.))
            e = g['d']; T.tinta(tuple_hex(np.median(T.c, axis=0)*[.80, .70, .62]), abs(e-3.4)-.5, (np.mod(g['topo'], 6.5) < 4)*s.base_(T))
        s.escurece(T, d)
    def m_couro(s, T, g, t):
        """brilho pequeno e apagado, vincos finos e costura clara"""
        l = s.escurece(T, (T.n@LZ+.05+.10*onda(T.P, 2.))*13, (.60, .56, .66)); s.clareia(T, (.88+.08*onda(T.P, 3.)-T.n@BR)*13, .20, l, s.luz(T))
    def m_pelo(s, T, g, t):
        """sombra em mechas, risco de fio e brilho em serra"""
        k = 5; z = tri(T.s*k); v = T.n@LZ; T.c *= (1-.30*np.clip(.5-((z-.0)*T.ext[0]/k/2-1.5*np.clip(1.15-T.t, 0, 1))/T.px, 0, 1)*(T.t > .12))[:, None]; l = s.escurece(T, (v-.06-.40*(z-.5))*13, (.62, .60, .72)); b = T.n@BR; s.clareia(T, np.maximum(.52+.34*z-b, abs(T.t-.42-.10*z)-.13)*16, .42, l, s.luz(T))
    def m_osso(s, T, g, t):
        """raiz mais escura com beira irregular, um veio e um brilho comprido"""
        L = T.ext[1]; k = tri(T.s*4); l = None
        if L > 24: T.tinta('E9C79C', (T.t-.16-.07*k)*L); T.tinta('CFA071', (T.t-.07-.04*k)*L)
        l = s.escurece(T, (T.n@LZ+.02)*13, (.86, .72, .62), claro=(.88, .76, .66)); s.clareia(T, np.maximum((.86-T.n@BR)*13, (abs(T.t-.45)-.30)*L), .9, l, (255, 255, 250))
    def m_pedra(s, T, g, t):
        """cada bloco com o seu tom, faces duras, rachadura fina e lascas claras; sem brilho"""
        c = T.P.mean(0); n = T.n; r = np.random.RandomState(int(abs(c@[3, 5, 7])*10) % 9999); T.c *= 1+.08*(r.rand()*2-1); l = s.escurece(T, (n@LZ-.02)*13, (.62, .60, .74)); s.clareia(T, (.62-n@BR)*26, .50, l, (138, 134, 196))
        k = np.argmax(np.ptp(T.P, axis=0)); u = np.linalg.svd(T.P-c, full_matrices=False)[2]; x, y = (T.P-c)@u[0], (T.P-c)@u[1]; h, w = np.ptp(x)/2, np.ptp(y)/2
        if r.rand() < .62:                               # uma rachadura em ziguezague que entra pela beira
            g_ = np.array([(1.05, -.5), (.62, -.12), (.40, -.30), (.05, .10), (-.18, -.04)])*[h, w]*[r.choice([-1, 1]), r.choice([-1, 1])]; e = np.full(len(x), 1e9); Q = np.stack([x, y], 1)
            for i in range(4): a, b = g_[i], g_[i+1]; z = np.clip(((Q-a)@(b-a))/((b-a)@(b-a)), 0, 1); e = np.minimum(e, np.linalg.norm(Q-a-z[:, None]*(b-a), axis=1)-1.7*(1-(i+z)/4.3))
            s.clareia(T, e-1.1, .35, l, (170, 166, 220)); T.tinta('1B192E', e)
    def m_membrana(s, T, g, t):
        """pele fina: nervuras escuras e beira solta mais clara"""
        verm = (T.c[:, 1] < 110) & (T.c[:, 0] > 150); u, v = g['u'], g['v']; s.clareia(T, (.80+.05*np.sin(v*40)-u)*2*g['h'], .34, verm*1., (255, 150, 110))
        for v0 in (.14, .30, .46, .64, .80): T.tinta('A81820', (abs(v-v0-.05*u**2)-.006*(1.2-u))*g['L']-.35, verm*(u < .93)*1.)
        s.escurece(T, (T.n@LZ+2)*13, (.80, .66, .66))
    def m_metal(s, T, g, t):
        """cobre e outros metais de cor: como o ouro, com a luz na propria cor e filete na quina"""
        l = s.escurece(T, (T.n@LZ+.04)*13, (.62, .52, .56), claro=(.72, .60, .60)); H = s.luz(T); q = onda(T.P, 1.7); b = T.n@BR; s.clareia(T, (T.n[:, 2]+.66)*13, .22, 1-l, H); s.clareia(T, (.86+.08*q-b)*13, .75, l*(q < .4), H*.4+[153, 146, 132]); d = s.beira_(T)
        if d is not None: s.clareia(T, abs(d-1.6)-.7, .5, l, H)
    def m_laca(s, T, g, t):
        """placa esmaltada, escama, joia: sombra limpa e um brilho branco pequeno"""
        l = s.escurece(T, (T.n@LZ+.06)*13); H = s.luz(T); s.clareia(T, (.91+.05*onda(T.P, 1.6)-T.n@BR)*16, .70, l, H*.4+153); d = s.beira_(T)
        if d is not None: s.clareia(T, abs(d-1.5)-.6, .45, l, H)
    def m_la(s, T, g, t):
        """la: sem brilho, sombra em gominhos redondos"""
        z = np.maximum.reduce([np.sin(T.P@a) for a in ([.42, .1, .3], [-.3, .12, .42], [.1, .4, -.25])]); d = (T.n@LZ-.02-.15*(z-.5))*13; s.escurece(T, d, claro=(.90, .80, .74)); s.clareia(T, (.70+.2*z-T.n@BR)*13, .55, s.base_(T), (255, 252, 246))
    def m_folha(s, T, g, t):
        """folha: metade na sombra da nervura do meio e nervuras finas"""
        base = s.base_(T); l = s.escurece(T, (T.n@LZ+.22)*13, claro=(.80, .78, .74))
        if g is not None: s.escurece_so(T, np.maximum(.5-g['u'], .02-g['v'])*2*g['h'], .86, base); s.clareia(T, np.maximum(abs(g['u']-.27)-.075*np.clip(1-g['v'], 0, 1), abs(g['v']-.46)-.30)*2*g['h'], .30, l*base, s.luz(T))
    def m_seda(s, T, g, t):
        """asa fina: mais clara numa faixa atravessada, sem brilho branco"""
        l = s.escurece(T, (T.n@LZ+.5)*13, sol=True); s.clareia(T, (abs(T.t-.42-.06*np.sin(T.s*11))-.09)*T.ext[1], .22, l, s.luz(T)); s.clareia(T, (abs(T.t-.60-.06*np.sin(T.s*11))-.018)*T.ext[1], .22, l, s.luz(T))
    def m_cera(s, T, g, t):
        """cera: sombra rosada e macia em dois passos, borda de baixo acesa e gota de brilho"""
        v = T.n@LZ+.07*onda(T.P, 1.4); s.escurece_so(T, (v-.22)*9, .95, 1.); l = s.escurece(T, (v+.10)*9, claro=(.83, .76, .82)); s.clareia(T, (T.n[:, 2]+.60)*9, .35, 1-l, (255, 206, 150)); s.clareia(T, (.92+.05*onda(T.P, 2.2)-T.n@BR)*16, .9, l, (255, 255, 252))
    def escurece_so(s, T, d, k, onde): a = np.clip(.5-d/T.px, 0, 1)*onde; T.c *= 1-a[:, None]*(1-np.asarray(k, float))
    def vincos(s, T, A, L, r, onde=1.):
        for pts in L:
            C = linha(pts, 22); k = r*np.interp(np.linspace(0, 1, 22), [0, .33, .66, 1], (.05, 1., .75, .05)); d = np.full(len(A), 1e9); [np.minimum(d, np.linalg.norm(A-p, axis=1)-q, out=d) for p, q in zip(C, k)]; s.escurece_so(T, d, getattr(s, 'VINCO', .72), onde)
    def m_calca(s, T, g, t):
        """perna da calca: vincos na coxa, no joelho e atras dele"""
        b = s.base_(T); a, y = s.na_perna(T); A = np.stack([a*.62, y], 1); s.vincos(T, A, ([(-52, 640), (-30, 662), (-8, 668)], [(50, 652), (30, 676), (10, 680)], [(-60, 676), (-40, 692), (-22, 694)], [(8, 560), (16, 600), (12, 640)], [(58, 700), (44, 712), (32, 712)], [(-20, 548), (-28, 590), (-24, 622)]), 3.6, b); A = np.stack([(180-abs(a))*.62, y], 1); s.vincos(T, A, ([(-4, 700), (16, 708), (36, 696)], [(-4, 726), (18, 730), (40, 716)], [(-4, 520), (10, 540), (30, 548)]), 3.6, b); s.m_tecido(T, g, t)
    def m_manga(s, T, g, t):
        b = s.base_(T); k, a = s.no_braco(T); A = np.stack([a*.5, k*105], 1); s.vincos(T, A, ([(-40, 60), (-16, 72), (6, 70)], [(44, 66), (24, 80), (2, 84)], [(-44, 88), (-20, 96), (0, 92)], [(-36, 122), (-14, 128), (8, 124)]), 3.3, b); s.m_tecido(T, g, t)
    def m_tronco(s, T, g, t):
        b = s.base_(T); A, fr = s.tronco(T); Q = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.vincos(T, Q, ([(62, 404), (46, 416), (34, 414)], [(60, 424), (46, 436), (32, 436)], [(62, 330), (50, 344), (38, 346)]), 3.2, b*(T.n[:, 1] < -.45)); s.m_tecido(T, g, t)
    def m_liso(s, T, g, t): s.escurece(T, (T.n@LZ+.30)*13, claro=(.86, .72, .52))
    def m_pele(s, T, g, t):
        """pele a mostra: a mesma sombra chapada do rosto"""
        so = np.array(rgb(s.C['pele'][1]), float); a = np.clip(.5-(T.n@LZ+.16)*13/T.px, 0, 1); a = np.maximum(a, np.clip((s.mapa.sombra(T.P, T.n)-.3)*2.5, 0, 1)) if getattr(s, 'mapa', None) else a; T.c += (so-T.c)*a[:, None]
    def m_capa(s, T, g, t):
        """tecido de capa que da a volta: pesponto so na barra"""
        s.m_tecido(T, dict(g, d=g['fim']) if g is not None else None, t)
    def m_trico(s, T, g, t):
        """malha de la em canelado: riscos finos ao comprido, sombra macia"""
        k = max(round(T.ext[0]/8.), 3); z = tri(T.s*k); s.escurece_so(T, (z-.17)*T.ext[0]/k/2, (.90, .80, .62), 1.); s.escurece(T, (T.n@LZ+.12-.10*z)*13, (.70, .66, .74), claro=(.86, .74, .62))
    def m_gema(s, T, g, t): s.escurece(T, T.t*0+9., (.6, .6, .7)); s.clareia(T, abs(tri(T.s*2)-0)*T.ext[0]/4-1.1, .75, 1., (196, 194, 246))
def tuple_hex(c): return '%02X%02X%02X' % tuple(int(np.clip(x, 0, 255)) for x in c)
def rebites(p, nu, nv, onde, tipo, r=3., n=7):
    """rebites em cima de uma placa: onde = [(u, v)] de 0 a 1"""
    G_ = p.V.reshape(nv+2, nu+2, 3)[1:-1, 1:-1]; W = np.array(p.W, dtype=object).reshape(nv+2, nu+2)[1:-1, 1:-1]; c = G_.reshape(-1, 3).mean(0); o = []
    for i, (u, v) in enumerate(onde):
        a, b = u*(nu-1), v*(nv-1); j, k = min(int(a), nu-2), min(int(b), nv-2); a, b = a-j, b-k; q = G_[k:k+2, j:j+2]; P = (q[0, 0]*(1-a)+q[0, 1]*a)*(1-b)+(q[1, 0]*(1-a)+q[1, 1]*a)*b; N = norma(np.cross(q[0, 1]-q[0, 0], q[1, 0]-q[0, 0])); N = N*(1 if N@s_fora(p, P) > 0 else -1); o.append(torno(f'{p.nome}_r{i}', tipo, P, N, UP if abs(N[2]) < .8 else FR, [(-1.5, r), (r*.45, r*.92), (r*.95, r*.3)], W[k, j], n, dens=2.4))
    return o
def s_fora(p, P):
    """para que lado olha a face de cima da placa perto de P"""
    f = min(p.F, key=lambda f: ((p.V[f].mean(0)-P)**2).sum()); return np.cross(p.V[f[1]]-p.V[f[0]], p.V[f[2]]-p.V[f[0]])
def com_mapa(f, muda=lambda L, M, P: L):
    """embrulha a funcao de uma peca: troca os tipos, acrescenta relevo e faz o mapa de sombra"""
    def g(M, P): L = muda(f(M, P), M, P); P.mapa = Mapa(L); return L
    return g
