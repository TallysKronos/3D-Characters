"""Set Conde da Ultima Hora, pela prancha refs/mage-10/02-*: chapeu de aba torta com duas asas de morcego, gola de pelo lilas, relogio de bolso com corda de lacos, capa preta de forro roxo, casaco de ampulheta e botas de bico."""
from mage import *
COR = dict(pano=('37273E', '1F1424', '624E67'), elmo=('37273E', '1F1424', '624E67'), roxo=('8E1499', '5A0862', 'C24ACB'), prata=('C5B8C6', '8C7E92', 'FFFFFF'), pelo=('F1E6F5', 'C4AEDA', 'FFFFFF'), lilas=('D8C6EC', 'A992C8', 'F4EAFF'), ouro=('DDB24A', '98701E', 'FFEDB0'), marfim=('FFF6E4', 'D9C7A8', 'FFFFFF'), verm=('F0463C', 'A01C1C', 'FF9A8A'), gola=('37273E', '1F1424', '624E67'), sola=('37273E', '1F1424', '624E67'), noite=('1F1424', '140C18', '37273E'))
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.tira(T, B, [(26, 300), (20, 350), (0, 396)], 1.7, 'prata', fr); s.tira(T, B, [(10, 330), (6, 356), (0, 372)], 1.2, 'prata', fr); s.risco(T, B[:, 0]-34, 'pano', 0, .8, fr); s.risco(T, A[:, 0], 'pano', 0, .8, fr*(A[:, 1] > 396))
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); s.risco(T, (np.mod(a+15, 30)-15)*.6, 'pano', 0, .7)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, Y-.52*L+abs(X)*.5, 'prata', 1.8); s.risco(T, X, 'prata', 1.6, .9, (Y < .40*L)*1.)
    def p_braco(s, T): s.mat(T, 'pano', -.2); k, a = s.no_braco(T); s.risco(T, (np.mod(a+20, 40)-20)*.5, 'pano', 0, .8)
MATERIAIS = ('capuz:tecido copa:tecido aba:tecido asa:seda tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido capa:capa murca:tecido laco:seda pelo:laca mao:couro cano:couro pe:couro bico:couro', 'ouro:ouro prata:metal marfim:laca roxo:seda pelo:laca lilas:couro noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 14, 30, 46, 60, 80, 110, 150, 180], [e-46*k, e-50*k, e-52*k, e-50*k, e-46*k, e-40*k, e-34*k, e-26*k, e-24*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=30, feminino=14, robusto=24)[M.n], 0., 40)
def capacete(M, P):
    q = Topo(M); f = q.f; L = capacho(M, P, _B(M), None)[0] if False else []; S = Cupula(M, [(-126, 1, 1, 1), (-122, 30, 32, 34), (-110, 50, 52, 54), (-92, 58, 61, 64), (-66, 62, 65, 70), (-44, 64, 66, 73)]); L = []
    casca_c(M, P, L, 'copa', S, -125, lambda a: -44, lambda T, a, dy, fa: (P.mat(T, 'pano', -.2), P.risco(T, (dy+88-10*np.sin(G(a*3)))*1., 'prata', 1.6)), 'noite', 32, 8)
    # aba torta: alta do lado direito da pessoa, baixa do lado esquerdo
    ei = np.arange(360); bx = curva([0, 45, 90, 135, 180, 225, 270, 315, 360], [94, 122, 168, 158, 136, 146, 152, 124, 94]); by = curva([0, 45, 90, 135, 180, 225, 270, 315, 360], [-56, -36, 24, -10, -52, -94, -104, -94, -56])
    fo = lambda a: q(np.sin(G(a % 360))*float(bx(a % 360)), float(by(a % 360)), -np.cos(G(a % 360))*float(bx(a % 360))*.80*f+4*f); de = lambda a: S(a, -50, 1)
    aba_c(M, P, L, 'aba', de, fo, lambda T, g: P.mat(T, 'pano', -.6), 'roxo', 'prata', 4.6, 49, 7, lambda a: 14*f)
    aba_c(M, P, L, 'abb', lambda a: S(a, -76, 1), lambda a: q(np.sin(G(a % 360))*(74+22*np.sin(G(a*2+30))**2), -96-14*np.sin(G(a+180))+16*np.cos(G(a)), -np.cos(G(a % 360))*92*f+6*f), lambda T, g: P.mat(T, 'pano', -.6), 'pano', 'prata', 3.4, 41, 4, lambda a: 6*f)
    # duas asas de morcego
    for i, (A, B, dd) in enumerate((([(62, -88, -44), (100, -118, -36), (124, -148, -22), (116, -180, -10), (80, -196, 0), (12, -222, 12), (-62, -242, 20)], [(56, -100), (86, -126), (92, -150), (66, -152), (40, -172), (0, -200), (-62, -242)], 0), ([(48, -84, -52), (64, -114, -48), (68, -136, -40), (32, -160, -30), (-14, -186, -20), (-90, -214, -8), (-166, -240, 2)], [(40, -96), (50, -118), (46, -134), (8, -132), (-60, -150), (-104, -192), (-166, -240)], 0))):
        A = np.array(A, float); C = np.array([q(x, y, d*f) for x, y, d in A]); B3 = np.array([q(x, y, d*f+4*f) for (x, y), d in zip(B, A[:, 2])]); n = 17; CC = linha(C, n); BB = np.stack([np.interp(np.linspace(0, 6, n), range(7), B3[:, j]) for j in range(3)], 1); L += tela(P, f'asa{i}', [CC*(1-v)+BB*v+np.array([0, 5*f*np.sin(np.pi*v), 0]) for v in np.linspace(0, 1, 6)], H1, lambda T, g: (P.mat(T, 'roxo', -.24), T.tinta(P.C['roxo'][1], abs(np.mod(g['u']*3+.4*g['v'], 1)-.5)*g['h']*.5-1.), T.tinta(TINTA, g['d']-1.2)), None, 1.6, [0, -1, .2])
        L.append(cano(f'vara{i}', 'prata', linha(C, 20), 5.2*f, 5.2*f, FR, 8, H1, 1.5)); L += [bola(f'junta{i}{j}', 'prata', C[j], 7.6*f, H1, 9) for j in (2, 3 if i == 0 else 4, 4 if i == 0 else 2)]; d = norma(C[-1]-C[-2]); L.append(chifre(f'pt{i}', 'prata', [C[-1]-d*6*f, C[-1]+d*4*f, C[-1]+d*20*f], 7.4*f, H1, (.7, 1., .75, .04), 7, 8))
    # cabeca de ave na raiz das asas: folhas de prata e pretas e o olho vermelho
    lv = lambda x, y, d: q(60+(x-60)*1.25, -62+(y+50)*1.2, (d-32)*f)      # a cabeca de ave assenta por cima da aba
    for i, (C, w, c) in enumerate((([(58, -58, -50), (46, -74, -58), (36, -92, -54), (24, -104, -44)], 22, 'prata'), ([(62, -60, -48), (66, -90, -54), (60, -116, -50), (52, -132, -44)], 22, 'pelo'), ([(70, -58, -44), (86, -84, -46), (94, -106, -40), (100, -122, -32)], 22, 'prata'), ([(74, -52, -38), (98, -72, -36), (112, -84, -30), (128, -88, -22)], 22, 'pelo'), ([(56, -48, -56), (62, -72, -66), (70, -92, -62), (76, -112, -52)], 34, 'pano'), ([(64, -44, -52), (82, -62, -58), (98, -74, -50), (108, -92, -40)], 30, 'pano'), ([(50, -50, -58), (46, -66, -68), (44, -84, -64), (38, -100, -54)], 26, 'pano'))): L += petala(P, f'folha{i}', [lv(x, y, d) for x, y, d in C], w*1.3*f, [.3, -1, .3], H1, liso(P, c), (.6, 1., .9, .55, .04), .3, 7, 5)
    L.append(ovo('ave', 'pano', lv(62, -50, -58), 21*f, 17*f, 15*f, H1, 12)); L.append(chifre('ave_b', 'prata', [lv(56, -48, -68), lv(48, -42, -78), lv(38, -33, -80)], 9*f, H1, (1., .7, .04), 7, 8)); L.append(ovo('ave_o', 'verm', lv(68, -53, -72), 5*f, 4*f, 3.4*f, H1, 8))
    # tufos lilases ao lado do rosto e a peca de prata da bochecha
    for i, (C, w) in enumerate((([(52, -34, -16), (66, -40, -10), (78, -44, 0), (92, -56, 10)], 22), ([(54, -18, -14), (68, -18, -8), (80, -16, 2), (94, -20, 12)], 24), ([(54, -2, -12), (66, 6, -6), (76, 14, 4), (90, 16, 14)], 22), ([(52, 14, -10), (60, 26, -4), (68, 34, 6), (80, 40, 14)], 18))): dois(M, L, petala(P, f'pelo{i}', [q(x, y, d*f) for x, y, d in C], w*f, [.3, -1, .2], H1, liso(P, 'pelo'), (.7, 1., .9, .55, .04), .28, 6, 5))
    L += chapa('face', 'prata', lambda y, a, z: q.sup(a, y, z), cheio([(62, -40), (78, -40), (86, -14), (82, 14), (70, 34), (58, 44), (62, 20), (68, -4)], 2), 6., H1, 1., 1.9, None, 1.8*f, fr=np.array([1, -.4, 0])); return L
def laco_c(P, L, nome, c, fr, r, W, up=UP):
    """laco de fita: dois elos cheios e o no"""
    q, f, _, _ = plano(c, fr, up)
    for s in (1, -1): L.append(aneis(f'{nome}{s}', 'roxo', [[q(s*x*r, np.cos(G(a))*h*r, np.sin(G(a))*z*r+z0*r) for a in range(0, 360, 45)] for x, h, z, z0 in ((.08, .16, .14, .1), (.40, .34, .24, .16), (.86, .60, .26, .10), (1.04, .52, .10, .0))], W, 1.8))
    L.append(ovo(nome+'n', 'prata', q(0, 0, r*.14), r*.20, r*.20, r*.24, W, 8))
def peitoral(M, P):
    L = [p for p in tronco_(M, P, (14, 30, 12.)) if p.nome != 'beira_gola']; R = P.R; r = R.r; T3 = no_tronco(P); wo = w_ombro(M); pr = liso(P, 'pelo'); sj = capa_base(M, P, lambda a: 356, lambda a: .85, 10.)
    # capa comprida, preta por fora e roxa por dentro
    bx = zigue([(-1, 912), (-.84, 846), (-.62, 880), (-.40, 832), (-.16, 868), (.10, 830), (.36, 872), (.62, 836), (.84, 868), (1, 912)]); lg = lambda g: np.minimum(g['fim'], g['lado'])
    q_, sc = capa_longa(M, P, 'capa', bx, lambda T, g: (bordo(P, 'pano', 'prata', 7., None, lg)(T, g), T.tinta(P.C['pano'][1], np.maximum(abs(np.mod(g['u']*7+.25, 1)-.5)*70-11, 9-lg(g)))), 'roxo', larg=((300, 62), (340, 100), (430, 146), (560, 192), (720, 224), (900, 226)), prof=((300, 12), (360, 28), (460, 66), (560, 94), (700, 106), (900, 120)), frente=((300, 34), (360, 40), (460, 62), (620, 96), (900, 124)), nu=35, nv=13, amp=11., ondas=4.); L += q_
    # murca preta e a segunda volta roxa que cruza o peito
    y1 = curva([0, 40, 80, 120, 180], [396, 398, 392, 380, 372]); y2 = curva([0, 40, 80, 120, 180], [352, 366, 366, 356, 350]); fi = lambda c, w: (lambda T, g: (P.mat(T, c, -.24), T.tinta(P.C[c][1], abs(np.mod(g['u']*9, 1)-.5)*26-1.6), P.forma(T, g['fim']-w, 'prata')))
    L += manto(M, P, 'murca_b', 'murca_b', 0, 360, lambda a: float(y1(a if a <= 180 else 360-a)), wo, fi('roxo', 5.5), 'roxo', nu=41, nv=8, larg=lambda a: .62, e0=8., fora=9)[0]; L += manto(M, P, 'murca', 'murca', 0, 360, lambda a: float(y2(a if a <= 180 else 360-a)), wo, fi('pano', 5.5), 'noite', nu=41, nv=7, larg=lambda a: .82, e0=11., fora=14)[0]
    # gola de pelo
    for i, (a, v, w) in enumerate(((2, 1.2, 38), (16, 1.16, 40), (32, 1.14, 44), (56, 1.22, 48), (82, 1.36, 50), (108, 1.34, 50), (134, 1.30, 48), (160, 1.40, 48))): par(L, pena_ombro(P, sj, f'pelo_a{i}', -a, .20, v*(1.12 if a < 60 else .9), w*.88, 15, 30, wo, pr, da=-8, sobe=8))
    for i, (a, v, w) in enumerate(((20, .86, 40), (44, .92, 44), (70, 1.02, 46), (96, 1.04, 46), (122, 1.0, 46), (148, 1.0, 44), (174, 1.04, 44))): par(L, pena_ombro(P, sj, f'pelo_b{i}', -a, .06, v*.88, w, 20, 42, wo, pr, da=-8, sobe=24))
    for i, (a, h, u) in enumerate(((40, 20, 32), (66, 28, 42), (94, 32, 46), (122, 30, 42), (152, 28, 36))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'pelo_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.5*r, b0+d*u*.75*r+UP*h*.95*r, b0+d*u*1.25*r+UP*h*1.05*r], 42*r, UP*.7-d*.6, wo, pr, (.8, 1., .95, .6, .04), .22, 6, 5))
    # relogio de bolso
    c = T3(54, 316, 44); q, fr, up, la = plano(c, norma([.22, -1, .12]), UP); L.append(torno('rel_o', 'ouro', c, fr, UP, [(-6*r, 24*r), (3*r, 27*r), (8*r, 26*r), (9*r, 21.5*r), (6*r, 21*r)], CH, 24, tampa=False))
    def rel(T, g):
        v = T.P-c; x, y = v@la/r, v@up/r; h = np.hypot(x, y); P.mat(T, 'marfim', -.5); X = np.stack([x, y], 1); a = np.degrees(np.arctan2(x, y)); T.tinta(TINTA, np.maximum(np.maximum(16.-h, h-19.4), abs(np.mod(a+15, 30)-15)*h/57-.9)); T.tinta(TINTA, dseg(X, np.array([(0, 0), (-7, 7)]))-1.2); T.tinta(TINTA, dseg(X, np.array([(0, 0), (11, 8)]))-1.); T.tinta(P.C['ouro'][0], h-2.4)
    ponto(P, 'rel_f', rel); L.append(torno('rel_f', 'rel_f', c, fr, UP, [(3*r, 22*r), (6.6*r, 21*r), (7*r, 10*r), (7*r, .6)], CH, 24, dens=2.6)); L += [torno('rel_c', 'ouro', q(0, 30*r, 1), up, fr, [(-5*r, 5*r), (2*r, 6*r), (3*r, 8*r), (8*r, 7*r), (11*r, 3*r)], CH, 10)]
    # corda com tres lacos, pela beira esquerda da capa
    C = linha([q(6*r, -22*r, -4), T3(98, 372, 26)+np.array([0, 20, 0])*r, sc(1., .20, 9)+np.array([9, -13, 0])*r, sc(1., .34, 9)+np.array([9, -13, 0])*r, sc(1., .47, 9)+np.array([9, -13, 0])*r, sc(1., .60, 9)+np.array([9, -13, 0])*r], 40); bz = np.array([sc(.95, v, 0) for v in np.linspace(0, .8, 33)]); bw = w_capa(M, 420, 560)(bz); WC = lambda V: [dict(bw[int(abs(bz[:, 2]-v[2]).argmin())]) for v in V]; L.append(tranca('corda', 'prata', C, 6.6*r, WC, 13, 1.6, 6)); L += borla('corda_b', 'prata', C[-1], 5.6*r, 20*r, WC)
    for i, j in enumerate((11, 22, 33)): n = norma(np.array([.35, -.9, .1])); laco_c(P, L, f'laco{i}', C[j]+n*7*r, n, 26*r, WC(C[j:j+1])[0], UP+np.array([.1, 0, 0]))
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); WF = w_frente(M, 60); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 14, 10), (600, 36, 22), (740, 62, 38), (880, 86, 56)])
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, pt, nu=7, nv=9, tr='noite', w=W: par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e, w, pt, nu, nv, tras=tr))
        lb = lambda g, d=(not ft): np.minimum(((g['u'] if d else 1-g['u']))*2*g['h'], g['fim'])
        # camada de baixo: retalhos roxos e pretos
        for i, (a0, a1, a2, y1, c) in enumerate(((0, 26, 10, 832 if ft else 700, 'roxo'), (18, 46, 34, 876 if ft else 720, 'pano' if ft else 'roxo'), (40, 72, 58, 800, 'roxo'), (62, 96, 82, 868, 'roxo'))): par(L, gomo(M, P, S, f'saia_r{i}{f}', *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), 470, y1, -1-i % 2, i % 2, W, pregas(P, c, 2), 6, 9, 'roxo', .52))
        # casaco: abas com vivo de prata
        pn('saia_a', [(7, 458), (13, 560), (18, 660), (25, 742)], [(60, 458), (58, 560), (50, 660), (26, 742)], 6, bordo(P, 'pano', 'prata', 4.6, None, lambda g: g['d']), 8, 9, 'roxo'); pn('saia_b', [(46, 456), (54, 560), (62, 660), (74, 748)], [(96, 456), (96, 560), (94, 660), (76, 748)], 9, bordo(P, 'pano', 'prata', 4.6, None, lb), 8, 9, 'roxo'); pn('saia_c', [(5, 456), (18, 510), (44, 570), (72, 622)], [(95, 456), (96, 510), (96, 570), (94, 626)], 13, bordo(P, 'pano', 'prata', 4.4, None, lb), 8, 7)
    # pregas roxas do meio, atras do casaco
    for z, fn, w in ((0, 'f', WF), (180, 't', W)): L += painel(M, P, S, f'saia_m{fn}', [(z-15, 470), (z-18, 600), (z-20, 704), (z-12, 720), (z-.5, 748)], [(z+15, 470), (z+18, 600), (z+20, 704), (z+12, 720), (z+.5, 748)], 3, w, pregas(P, 'roxo', 6), 9, 9, tras='roxo')
    L += painel(M, P, S, 'saia_v', [(-13, 456), (-13, 490), (-.5, 530)], [(13, 456), (13, 490), (.5, 530)], 14, WF, bordo(P, 'pano', 'prata', 4.2), 6, 6); cx = [bola('bot_v', 'prata', S(500, 0, 17*r), 5.4*r, WF, 9)]
    for s in (1, -1): cx += [bola(f'bot{s}{y}', 'prata', S(y, s*a, 12*r), 5.6*r, WF, 9) for y, a in ((560, 19), (600, 21))]+[bola(f'botc{s}', 'prata', S(446, s*34, 14*r), 6.6*r, HP, 9)]
    L += cx; C = np.array([S(447, a, 8*r) for a in np.arange(0, 360, 12)]); L.append(aro('cinto', 'pano', C, 13*r, 4.6*r, UP, W, 8)); [L.append(aro(f'cinto{j}', 'prata', np.array([S(447+j*12, a, 10*r) for a in np.arange(0, 360, 12)]), 2.4*r, 3*r, UP, W, 6)) for j in (1, -1)]
    # ampulheta
    c = S(454, 0, 18*r); L += [torno('amp_v', 'marfim', c, UP, FR, [(-20*r, 13*r), (-13*r, 12.5*r), (-3*r, 3.4*r), (3*r, 3.4*r), (13*r, 12.5*r), (20*r, 13*r)], HP, 14), torno('amp_a', 'roxo', c, UP, FR, [(-19*r, 14*r), (-14*r, 13.4*r), (-8*r, 6*r), (-7*r, 1)], HP, 14), torno('amp_c', 'roxo', c, UP, FR, [(4*r, 2), (5*r, 5.6*r), (11*r, 12*r), (11.4*r, 1)], HP, 14)]+[torno(f'amp_{j}', 'ouro', c+UP*j*22*r, UP, FR, [(-3.6*r, 15*r), (-2.4*r, 18*r), (2.4*r, 18*r), (3.6*r, 15*r)], HP, 14) for j in (1, -1)]+[fio_(f'amp_h{s}', 'ouro', [c+np.array([s*16*r, 0, z*r]) for z in (-22, 0, 22)], 2.6*r, HP) for s in (1, -1)]
    return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'lilas', 'braco', .08, 6., 4.4); X = []; par(L, l.aro('boca', 'prata', .10, 7*g, 6*g, 5.)); par(L, l.aro('meio', 'prata', .60, 6*g, 5.6*g, 4.6)); par(L, l.aro_m('punho', 'prata', -3, 8*g, 6*g, 4.6)); [par(X, bola(f'bot{i}', 'prata', l.pt(k, 40, 7*g), 5*g, l.W, 8)) for i, k in enumerate((.34,))]; return L+X
def botas(M, P):
    dy = lambda a: 22*max(np.cos(G(a)), 0)**4-4*max(-np.cos(G(a)), 0); b, L, y0, yn = bota_(M, P, 834, 'sola', 1.6, 17, ((0, 9.), (.35, 5.), (1., 4.2)), dy, bico=10); r = P.R.r; par(L, b.aro('boca', 'prata', y0, 6.4*r, 5*r, 9*r, dy)); par(L, b.aro('torn', 'prata', yn-6*r, 6*r, 5*r, 5.6*r, lambda a: 16*np.cos(G(a))**3))
    w0 = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; A = [[b.pt(np.sin(G(a))*w*r, b.f+p*r, b.so-8*r-max(np.cos(G(a)), -.02)*h*r) for a in np.arange(0, 360, 24)] for p, w, h in ((56, 33, 44), (34, 33, 38), (10, 27, 27), (-12, 16, 17), (-28, 6, 9), (-34, 1.5, 4))]; par(L, aneis('bico', 'pano', A, w0, 1.8)); X = np.array([b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-34, 60, 12), (-33, 44, 30), (-18, 30, 42), (0, 14, 32), (18, 30, 42), (33, 44, 30), (34, 60, 12))]); par(L, corda_('bico_f', 'prata', X, 3.8*r, w0, 15, 7)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
