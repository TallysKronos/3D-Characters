"""Acessorios de corpo em pano: cachecol, capa, mochila, bolsa e asas. Seguem as medidas da roupa de cada tamer."""
from chapeus import *           # tecido, pompom, cinza...
PANOS = {}
def peca(mon):
    def d(f): PANOS[f.__name__] = ('acessorio', mon, f); return f
    return d
def costas(c, z, x=0., d=.0): return v3(x, max(c.raio((x+q, -.2, z+w), (0, 1, 0))-.2 for q in (-.25, 0, .25) for w in (-.3, 0, .3))+d, z)
def frente(c, x, z, d=.08, folga=(0,)): T = c.corpo[np.abs(c.corpo[:, :, 0]).max(1) < 2.6]; return v3(x, -max(c.raio((x+w, .2, z), (0, -1, 0), T) for w in folga)+.2-d, z)
def caminho_alca(c, g, x):
    zo = c.osso['leftUpperArm'][2]; za = c.osso['chest'][2]+.55; topo = max(c.raio((g*x, y, zo-1), (0, 0, 1)) for y in (-.2, 0, .2))+zo-1
    return [costas(c, zo-1.0, g*x*.75, .06), costas(c, zo-.25, g*x, .06), v3(g*x, .45, topo+.02), v3(g*x, -.15, topo+.06)]+[frente(c, g*(x+dx), z, .07) for dx, z in ((0, zo-.15), (.02, (zo+za)/2), (.12, za+.25))]+[c.volta(za-.10*i, g*w, .06, 2.3) for i, w in enumerate((66, 90, 114, 138))]+[costas(c, za-.45, g*.55, .06)], frente(c, g*(x+.02), (zo+za)/2, .16)
def alca_pano(p, c, cor, linha, x=.92):
    for g in (1, -1): cam, q = caminho_alca(c, g, x); p.pano(p.rolo(cam, .15, achata=.45), 4, 12, lambda S, T, X: cinza(p, (np.abs(np.abs(sn(360*S))-.80) < .07) & (T*60 % 1 < .6), linha, cor), (56, 300)); p.bola(q, .13, 'ouro', 6, 2, (1, .5, 1))
def grade(G, fecha=False):      # superficie macia por uma grade de pontos G[t][s]; as bordas sao prolongadas antes, para a conta ficar leve
    G = np.array(G, float); m, n = G.shape[0]-1, G.shape[1]-(0 if fecha else 1); G = np.concatenate([2*G[:1]-G[1:2], G, 2*G[-1:]-G[-2:-1]]); G = np.concatenate([G[:, -1:], G, G[:, :2]], 1) if fecha else np.concatenate([2*G[:, :1]-G[:, 1:2], G, 2*G[:, -1:]-G[:, -2:-1]], 1)
    def pes(x, n): x = np.clip(x, 0, 1)*n; i = np.minimum(x.astype(int), n-1); u = x-i; return i, (.5*(-u+2*u*u-u**3), .5*(2-5*u*u+3*u**3), .5*(u+4*u*u-3*u**3), .5*(-u*u+u**3))
    def f(S, T):
        S, T = np.broadcast_arrays(np.asarray(S, float), np.asarray(T, float)); j, B = pes(T, m); i, A = pes(S, n); return sum((a*b)[..., None]*G[j+k, i+l] for k, b in enumerate(B) for l, a in enumerate(A))
    return f
zig = lambda x: np.abs((x % 1)*2-1)
@peca('011 Jarabrasa')
def cachecol_jarabrasa(c):      # la grossa em volta do pescoco, com um no frouxo e duas pontas de tamanhos diferentes
    p = Pano('cachecol_jarabrasa', 'chest', dict(vermelho='DE2B38', escuro='A3182C', laranja='F7932B', creme='FBE0B8', folha='1F7D55')); z = c.osso['neck'][2]-.10; n = 16; az = [360*k/n for k in range(n)]; lim = lambda q, m: v3(max(-m, min(m, q[0])), q[1]-.08*(q[1] < 0), q[2])
    I = [c.sobe(lim(c.volta(z+.06-.10*cos(a), a, .06, 2.1, .1), .95), .10) for a in az]; O = [c.sobe(lim(c.volta(z-.62-.20*cos(a), a, .14, 2.1, .1), 1.55), .12) for a in az]
    for _ in range(4):          # na nuca, a volta passa por cima do capuz sem afundar no meio
        for A in (I, O):
            for k in (-2, -1, 1, 2, 0): A[k][1] = min(A[k][1], (A[k-1][1]+A[k+1][1])/2+.02)        # nao entra no decote
            for k in range(5, 12): A[k][2] = max(A[k][2], (A[k-1][2]+A[k+1][2])/2-.05)
    ci = grade([I, I, I], True); co = grade([O, O, O], True)
    def f(S, T):
        T = T % 1; a, b = ci(T, .5+0*T), co(T, .5+0*T); w = (b-a)/2; m = (a+b)/2; t = norm(ci((T+.004) % 1, .5+0*T)-ci((T-.004) % 1, .5+0*T)); nn = norm(np.cross(t, w)); nn = nn*np.where((nn[..., 2]+.6*(nn*norm(m*[1, 1, 0])).sum(-1)) < 0, -1, 1)[..., None]; F = 360*S
        torce = .055*np.sin(np.radians(3*F)+T*2*np.pi*4)+.03*np.sin(np.radians(2*F)-T*2*np.pi*7+1); return m+w*(1.04*cs(F))[..., None]+nn*((.23+torce)*np.sign(sn(F))*np.abs(sn(F))**.8+.13)[..., None]
    def cor(S, T, X): u = np.abs(((S*2) % 1)-.5)*2; k = (S*2 % 1)+.10*zig(T*16); m = cinza(p, (k > .42) & (k < .60), 'laranja', cinza(p, (k > .66) & (k < .72), 'creme', 'vermelho')); return m*(1-.10*((T*150+S*6) % 1 < .22))[..., None]
    p.pano(f, 8, 24, cor, (150, 860), vinco=3.2, vira=True)
    no = frente(c, .34, z-.72, .30, (-.2, 0, .2)); no[1] = min(no[1], f(np.array(.25), np.array(.03))[1]-.02)
    for dx, comp, larg, y0 in ((-.20, 1.45, .30, .0), (.16, 2.45, .36, -.05)):
        cam = [no+[0, y0+.05, .10]]
        for i in range(1, 6): q = frente(c, .34+dx*min(1, i*.5)+.07*math.sin(i*2.1), no[2]-comp*i/5, .16-y0, (-.25, 0, .25)); q[1] = min(q[1], cam[-1][1]+.10); cam.append(q)
        def pt(S, T, X, k=comp): zz = (T*k*1.7+.12*zig(S*3)) % 1; m = cinza(p, zz < .22, 'laranja', cinza(p, (zz > .30) & (zz < .37), 'creme', 'vermelho')); m = cinza(p, T > .90, 'laranja', m); return m*(1-.22*((T > .90) & (S*13 % 1 < .28))-.08*(T*k*30 % 1 < .22))[..., None]
        p.pano(p.petala(cam, (.16, larg*.85, larg, larg, larg*1.02, larg*1.08), (1, 0, .06), .30, .09), 4, 9, pt, (110, int(120*comp)), verso='escuro', fecha=False, vira=True)
    p.pano(lambda S, T: no+pilha(.30*sn(180*T)*cs(360*S)*1.1, -.02-.22*sn(180*T)*sn(360*S), -.27*cs(180*T))*(1+.09*np.sin(T*17+S*6))[..., None], 8, 4, lambda S, T, X: cinza(p, np.abs(T-.5) < .13, 'laranja', 'vermelho'), (130, 80), vira=True)
    b = no+[-.30, -.20, -.26]; p.guizo(b, .19); p.pano(p.petala([b+[-.04, .02, .14], b+[-.26, -.02, .14], b+[-.52, .02, -.02], b+[-.68, .06, -.26]], (.04, .16, .15, 0), (.3, 0, 1), .3, .06), 2, 4, lambda S, T, X: cinza(p, np.abs(S-.5) < .05, 'creme', 'folha'), (56, 90), verso='folha', fecha=False); return p
@peca('086 Dobracula')
def capa_dobracula(c):          # capa longa, ate perto do tornozelo: pano pesado que faz pregas, barra em bico de asa e gola mole
    p = Pano('capa_dobracula', 'chest', dict(noite='454060', vinho='9A2039', creme='F7E6CF', laranja='E98A2A')); zo = c.osso['leftUpperArm'][2]; zn = c.osso['neck'][2]; az = [62, 88, 112, 136, 158, 180, 202, 224, 248, 272, 298]; p.luz = LUZ_COSTAS; L = []; ant = None; zq, zb = zo-4.0, c.osso['leftFoot'][2]+.75
    for i, (z, d, lim) in enumerate(((zn-.12, .16, 1.3), (zo+.02, .16, 1.9), (zo-.6, .22, 1.9), (zo-1.5, .26, 1.9), (zo-2.7, .38, 2.6), (zq, .55, 3.3), *((zq+(zb-zq)*k/3, .55+.12*k, 3.3) for k in (1, 2, 3)))):
        l = []
        for k, a in enumerate(az):
            q = c.volta(z, a if i < 2 else 80+(a-62)*200/236 if i < 4 else 86+(a-62)*188/236, d, lim, .05)
            if i == 1: q[0] = max(-1.55, min(1.55, q[0])); q[2] = max(c.raio((q[0], y, zo-1), (0, 0, 1)) for y in (-.1, .1, .3))+zo-1+.09 if abs(q[0]) > .8 else q[2]
            if 100 < a < 260 and i < 5: q[1] = max(q[1], max(costas(c, q[2]+w, q[0], .16)[1] for w in (-.35, 0, .35)))
            if ant is not None and i > 1: q[1] = max(q[1], ant[k][1]*(1 if abs(180-a) < 60 or i > 5 else .6)+(.02 if i < 6 else .16*max(0, -cos(a)))); q[0] = np.sign(q[0])*max(abs(q[0]), abs(ant[k][0])*(1.02 if i < 6 else 1.05))
            if i == 1 and cos(a) < 0: q[1] = max(q[1], ant[k][1]+.02)
            l.append(q)
        if i == 0:              # a gola nasce de um oval liso, por fora da roupa
            R = np.array([np.hypot(q[0], q[1]-.05) for q in l]); A_ = max(abs(q[0]) for q in l); B_ = max(q[1] for q in l)-.05; r = np.array([1/math.hypot(sen(a)/A_, cos(a)/B_) for a in az]); r = r*min(1.12, (R/r)[2:-2].max()); l = [v3(r[k]*sen(a), .05-r[k]*cos(a), l[k][2]) for k, a in enumerate(az)]
        L.append(l); ant = l
    G = np.array(L[::-1]); h = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=-1).mean(1))]; b0 = grade(G); base = grade([b0(np.linspace(0, 1, 21), np.full(21, np.interp(t, h/h[-1], np.linspace(0, 1, len(G))))) for t in np.linspace(0, 1, 31)])      # t segue o comprimento do pano
    TS = (0, .06, .18, .32, .46, .60, .72, .83, .91, .97, 1); fora = lambda q: norm((q-[0, -.3, 0])*[1, 1, 0]); NP = 6.5
    def f(S, T, k=0.):          # t: 0 na barra, 1 no pescoco
        q = base(S, T); d = 1-T; pr = (1+np.sin(2*np.pi*NP*(S+.012*np.sin(T*5))-1))/2; q = q+fora(q)*((.30*pr**1.3+.05*np.sin(S*61+T*4))*(.75*np.clip(d*2.6, 0, 1)**.8+.55*d)-k)[..., None]; q[..., 2] += (1-T)**11*(.42*np.abs(np.sin(np.pi*5*S))**.9-.10); return q
    def cor(S, T, X): m = cinza(p, (T < .021) | (S < .016) | (S > .984), 'laranja', 'noite'); return cinza(p, (np.abs(T-.034) < .0035) & (S*70 % 1 < .6), 'creme', m)
    pa = np.meshgrid(np.linspace(0, 1, 21), TS); p.base = base; p.malhas = [(p.pano(f, 20, 10, cor, (508, 520), fecha=False, vinco=1.8, ts=TS), *pa)]; p.luz = LUZ; p.malhas.append((p.pano(lambda S, T: f(S, T, .11), 20, 10, lambda S, T, X: cinza(p, (T < .021) | (S < .016) | (S > .984), 'laranja', 'vinho'), (508, 520), fecha=False, vira=True, vinco=2.2, ts=TS), *pa))      # malhas e base: para os ossos do balanco
    g0 = grade([L[0], L[0], L[0]])
    def gola(S, T, k=0.): q = g0(S, .5+0*T); o = fora(q); x = np.abs(2*S-1); alt = .84+.34*np.exp(-((x-.80)/.14)**2)+.05*np.sin(S*23); return q+o*(.05+.06*T+.24*T**2.2+.04*np.sin(S*31)*T-k)[..., None]+pilha(0*T, 0*T, alt*(T-.18*T**3)-.05)
    p.pano(gola, 14, 3, lambda S, T, X: cinza(p, T > .91, 'laranja', 'noite'), (400, 80), fecha=False); p.pano(lambda S, T: gola(S, T, .09), 14, 3, lambda S, T, X: cinza(p, T > .91, 'laranja', cinza(p, (np.abs(T-.80) < .03) & (S*46 % 1 < .6), 'creme', 'vinho')), (400, 80), fecha=False, vira=True)
    b = [L[1][k]+[0, -.05, .02] for k in (0, -1)]; m = frente(c, 0, zo-.50, .16, (-.1, 0, .1)); p.pano(p.rolo([b[0], frente(c, .5, zo-.28, .13), m, frente(c, -.5, zo-.28, .13), b[1]], .055), 4, 10, lambda S, T, X: cinza(p, (T*26+S) % 1 < .3, 'laranja', 'ouro'), (24, 200)); [p.bola(q, .19, 'ouro', 7, 3) for q in b]; p.bola(m, .17, 'laranja', 4, 2, (1, .5, 1.3)); return p
@peca('237 Bobim')
def mochila_bobim(c):           # mochila de pelucia: saco que pesa embaixo, boca franzida, caracois bordados e orelhas moles
    p = Pano('mochila_bobim', 'chest', dict(azul='34379F', azul2='1F2175', creme='FBE9D2', magenta='D9337A', teal='43C9A8', rosa='F3A9B4')); zo = c.osso['leftUpperArm'][2]; m = costas(c, zo-1.20, 0, .80); alca_pano(p, c, 'azul2', 'teal'); p.luz = LUZ_COSTAS; PF = [(.02, -.96), (.66, -.96), (1.00, -.66), (1.05, -.10), (.90, .42), (.56, .78), (.02, .84)]
    def f(S, T): a = 360*S-180; q = suave(PF, T); r = q[..., 0]*(1+.035*np.sin(np.radians(7*a)+T*3)*np.clip(T*3-1.6, 0, 1)+.02*np.sin(np.radians(5*a)-T*9)*np.clip(T*5, 0, 1)*np.clip((1-T)*5, 0, 1)); return m+pilha(r*sn(a), -r*.80*cs(a), q[..., 1]-.10*np.clip(-cs(a), 0, 1)*(1-T))
    def cor(S, T, X):
        q = (X-m); zz = T+.05*zig(S*11); k = cinza(p, zz > .60, 'creme', 'azul'); k = cinza(p, (zz > .70) & (zz < .80), 'magenta', k); k = cinza(p, np.abs(T-.575) < .028, 'teal', k); k = cinza(p, (np.abs(T-.53) < .007) & (S*70 % 1 < .6), 'teal', k); k = cinza(p, (np.minimum(np.abs(S-.36), np.abs(S-.64)) < .004) & (T < .53), 'azul2', k)
        ro = np.hypot(q[..., 1]*1.05, q[..., 2]+.30); th = np.arctan2(q[..., 2]+.30, q[..., 1]*np.sign(q[..., 0]))/(2*np.pi); es = np.abs(((ro*4.4-th) % 1)-.5) < .23; return cinza(p, (np.abs(q[..., 0]) > .50) & (ro < .50) & es, 'creme', k)
    p.pano(f, 18, 9, cor, (620, 330)); topo = m+[0, .04, .80]
    p.pano(lambda S, T: topo+pilha((.14+.30*T)*cs(360*S)*(1+.16*np.sin(2*np.pi*7*S)*T), (.12+.24*T)*sn(360*S)*(1+.16*np.sin(2*np.pi*7*S)*T), -.04+.24*T), 14, 1, 'creme', (260, 40), verso='rosa', vira=True)
    p.pano(p.rolo([topo+[.20*cos(t), .17*sen(t), .04] for t in range(0, 360, 45)], .05, True), 4, 9, 'teal', (24, 120)); q = topo+[0, .22, .02]
    for g in (1, -1): p.pano(p.rolo([q, q+[g*.18, .10, .10], q+[g*.34, .10, -.02], q+[g*.20, .10, -.10], q+[g*.05, .06, -.02]], .035), 4, 6, 'teal', (24, 90)); p.pano(p.rolo([q, q+[g*.10, .16, -.20], q+[g*.16, .24, -.46]], .035), 4, 4, 'teal', (24, 60)); pompom(p, q+[g*.16, .25, -.52], .085, 'magenta', (32, 24))
    ore = lambda S, T, X: cinza(p, np.abs(2*S-1) > .72, 'azul', cinza(p, T > .74, 'magenta', cinza(p, (np.abs(np.abs(2*S-1)-.60) < .05) & (T*18 % 1 < .6), 'rosa', 'creme'))); L_ = (1, 0, 0); b = m+[.52, .0, .62]
    p.pano(p.petala([b, b+[.12, .02, .45], b+[.24, .10, .92], b+[.38, .26, 1.24]], (.13, .26, .27, .03), (1, .2, -.2), .4, .05), 3, 6, ore, (100, 170), verso='azul', fecha=False, vira=True); b = m+[-.52, .0, .62]
    p.pano(p.petala([b, b+[-.14, .02, .46], b+[-.38, .14, .78], b+[-.68, .30, .62], b+[-.84, .38, .18]], (.13, .26, .29, .24, .03), [(1, .2, .2), (1, .2, .25), (.7, .3, .7), (.2, .4, 1), (-.4, .5, .5)], .38, .05), 3, 8, ore, (100, 190), verso='azul', fecha=False, vira=True)
    q = m+[0, .80, -.62]; [p.pano(p.petala([q, q+[g*.20, .22, .06], q+[g*.40, .34, .30]], (.06, .13, .05), (.6, 0, 1) if g else (1, 0, 0), .3), 2, 3, k, (40, 60), verso=k, fecha=False) for g, k in ((-1, 'magenta'), (0, 'creme'), (1, 'magenta'))]; return p
@peca('471 Bolhote')
def bolsa_bolhote(c):           # trouxinha de pano com boca franzida, presa numa faixa
    p = Pano('bolsa_bolhote', 'hips', dict(roxo='7A2FA0', rosa='E0476F', rosa2='B52C58', creme='FBE3C0', teal='1F9DB5', gema='4FD3EE', iris='F8C433')); z = c.osso['hips'][2]+.10; cin = [c.volta(z+.10*cos(30*k), 30*k, .07, 2.6) for k in range(12)]; cg = grade([cin, cin, cin], True)
    def faixa(S, T): q = cg(T, .5+0*T); n = norm((q-[0, 0, 0])*[1, 1, 0]); return q+n*(.055*sn(360*S))[..., None]+pilha(0*S, 0*S, (.15+.02*np.sin(T*50))*cs(360*S))
    p.pano(faixa, 6, 22, lambda S, T, X: cinza(p, (np.abs(np.abs(cs(360*S))-.62) < .10) & (T*90 % 1 < .6), 'creme', 'roxo'), (56, 700)); a = -52 if c.nome == 'bento' else 52; q = c.volta(z-.50, a, .58, 2.6); u = v3(cos(a), sen(a), 0); fr = v3(sen(a), -cos(a), 0); K = lambda x, z_, d=0: q+u*x+fr*d+[0, 0, z_]
    PF = [(.02, -.62), (.44, -.60), (.68, -.34), (.68, .02), (.44, .34), (.17, .50), (.24, .64), (.37, .76)]
    def f(S, T): an = 360*S-180; w = suave(PF, T); r = w[..., 0]*(1+(.03+.16*np.exp(-((T-.80)/.16)**2))*np.sin(2*np.pi*9*S)+.02*np.sin(S*25+T*8)); return q+u*(r*sn(an))[..., None]+fr*(r*.86*cs(an))[..., None]+pilha(0*S, 0*S, w[..., 1])
    def cor(S, T, X):
        d = X-q; x = d@u; h = d[..., 2]; fe = d@fr > 0; k = cinza(p, h > .13-.10*zig(x*2.2+.5), 'rosa', 'roxo'); k = cinza(p, T > .93, 'creme', k); k = cinza(p, (np.abs(h-.13+.10*zig(x*2.2+.5)+.045) < .012) & (S*60 % 1 < .6), 'creme', k); k = cinza(p, ~fe & (np.abs(x) < .012) & (h < .4), 'rosa2', k)
        for g in (1, -1): e = np.abs(x-g*.24)/.12+np.abs(h+.13)/.14; k = cinza(p, fe & (e < 1.3), 'traco', k); k = cinza(p, fe & (e < 1), 'iris', k); k = cinza(p, fe & (e < .42), 'traco', k)
        return cinza(p, fe & (np.abs(h+.36-x*x*1.6) < .014) & (np.abs(x) < .13), 'creme', k)
    p.pano(f, 18, 9, cor, (560, 260), verso=None); p.pano(p.rolo([K(.20*cos(t), .50, .18*sen(t)) for t in range(0, 360, 45)], .055, True), 5, 9, lambda S, T, X: cinza(p, (T*18+S) % 1 < .4, 'ouro', 'creme'), (32, 160))
    p.pano(p.rolo([K(0, .50, -.10), K(0, .62, -.30), c.volta(z+.05, a, .12, 2.6)], .05), 4, 4, 'creme', (24, 60)); p.bola(K(0, .48, .24), .115, 'gema', 6, 3)
    for g in (1, -1): p.pano(p.rolo([K(g*.06, .48, .20), K(g*.26, .30, .50), K(g*.32, -.02, .70), K(g*.30, -.22, .72)], .032), 4, 5, 'creme', (24, 80)); pompom(p, K(g*.30, -.29, .73), .085, 'ouro', (32, 24))
    for x, h, w, d in ((.62, .34, .17, .12), (.10, .62, .18, .05), (-.52, .46, .17, .10)): p.pano(p.petala([K(0, .60), K(x*.35, .60+h*.75, d*.3), K(x*.8, .60+h, d), K(x*1.25, .60+h*.62, d*2)], (.06, w, w*.8, 0), u if abs(x) < .3 else u*.6+v3(0, 0, .8)*np.sign(-x), .35, .06), 2, 4, lambda S, T, X: cinza(p, np.abs(S-.5) < .05, 'creme', 'teal'), (56, 90), verso='teal', fecha=False, vira=True)
    return p
@peca('005 Flautrevo')
def asas_flautrevo(c):          # asas de pipa: pano estufado entre as varetas, com barra em ondas e remendos
    p = Pano('asas_flautrevo', 'chest', dict(roxo='8E2560', escuro='5E1842', creme='FBE3C6', rosa='D9568F', teal='14606E', bambu='DBA23A')); zo = c.osso['leftUpperArm'][2]; m = costas(c, zo-.75, 0, .22); alca_pano(p, c, 'escuro', 'rosa')
    p.luz = LUZ_COSTAS
    for g in (1, -1):
        G = v3(g, 1, 1); cima = [m+v3(*q)*G for q in ((.10, .06, .12), (.72, .28, .98), (1.50, .52, 1.42), (2.35, .74, 1.34), (3.05, .92, .86))]; baixo = [m+v3(*q)*G for q in ((.12, .12, -.50), (.62, .30, -1.38), (1.45, .52, -1.42), (2.30, .74, -.98), (3.02, .95, -.42))]
        def f(S, T, k=0.): a = suave(cima, S); b = suave(baixo, S); o = np.abs(np.sin(3*np.pi*S)); q = b+(a-b)*(T+.30*o*(1-T)**2)[..., None]; q[..., 1] += .24*o*np.sin(np.pi*np.clip(T*.92+.04, 0, 1))+.05*np.sin(T*14+S*9)*o*(1-T)+.10*(1-T)**2*np.sin(S*13)-k; return q
        def cor(S, T, X, vs=0): pn = np.minimum((S*3).astype(int), 2); on = .40+.07*np.sin(S*3*np.pi*2)+.03*np.sin(S*40); k = cinza(p, T < on, cinza(p, pn == 1, 'rosa', 'creme') if not vs else p.rgb('rosa'), 'roxo' if not vs else 'escuro'); k = cinza(p, (np.abs(T-on-.05) < .010) & (S*52 % 1 < .6), 'creme', k); k = cinza(p, T < .035, 'escuro', k); r = np.maximum(np.abs(S-.56)/.055, np.abs(T-.66)/.09); return cinza(p, r < 1, cinza(p, (r > .74) & ((S*90+T*60) % 1 < .5), 'escuro', 'rosa' if not vs else 'roxo'), k)
        p.pano(f, 12, 3, cor, (400, 230), fecha=False, vira=g > 0); p.luz = LUZ; p.pano(lambda S, T: f(S, T, .05), 12, 3, lambda S, T, X: cor(S, T, X, 1), (400, 230), fecha=False, vira=g < 0); p.luz = LUZ_COSTAS
        p.pano(p.rolo([q+[0, -.02, .02] for q in cima], (.085, .075, .07, .06, .05)), 4, 8, lambda S, T, X: cinza(p, T*14 % 1 < .12, 'escuro', 'bambu'), (32, 220))
        for s in (1/3, 2/3): p.pano(p.rolo([f(np.array(s), np.array(t))+[0, .03, 0] for t in (1., .66, .33, .02)], .035), 4, 3, 'bambu', (24, 60)); pompom(p, f(np.array(s), np.array(0.)), .075, 'ouro', (32, 24))
        pompom(p, cima[-1], .11, 'ouro', (32, 24))
    pompom(p, m+[0, .06, .05], .26, 'bambu'); q = m+[0, .14, -.10]; p.pano(p.petala([q, q+[.10, .12, -.50], q+[-.12, .16, -1.0], q+[.12, .10, -1.5], q+[-.02, .16, -1.95]], (.08, .19, .20, .17, .10), [(1, 0, 0), (1, .5, 0), (1, -.4, 0), (1, .5, 0), (1, 0, 0)], .3, .08), 2, 9, lambda S, T, X: cinza(p, T*5 % 1 < .22, 'creme', 'teal'), (64, 240), verso='teal', fecha=False, vira=True); p.guizo(q+[-.02, .16, -2.10], .18); return p
