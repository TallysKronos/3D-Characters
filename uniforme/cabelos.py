"""Cabelos a mais dos tamers: opcoes que o jogador troca. O rosto, o corpo e o cabelo de sempre ficam como estao; aqui so muda o que nasce da cabeca.
Medido em refs/cabelos/repicado.png, passado para a escala da prancha pelos olhos e pelo queixo (2,89 px do desenho por px da prancha).
uso: python cabelos.py repicado [pasta]   -> _dados/masculino_repicado.pkl e saida/cabelos/*.png; com pasta, tambem a comparacao com o desenho
     python cabelos.py repicado anima     -> animados/cabelos/*.glb e saida/cabelos/*.vrm, com todos os clipes do tamer; _chapeu e a versao com o cabelo acomodado sob o chapeu"""
import sys, os, copy, pickle, numpy as np
from PIL import Image
import medidas, corpo, cabeca, cabelo, montagem, pintar, raster
from base import *
LISTA = dict(repicado='masculino', ondas='masculino')                      # nome do cabelo: corpo
CORES = dict(repicado=dict(cab='354B80', cab_s='1F2A58', cab_b='6E7CC4', cab2='1F2A58', cab2_s='182148'), ondas=dict(cab='354B80', cab_s='1F2A58', cab_b='6E7CC4', cab2='34363F', cab2_s='24262E'))
OLHO = dict(repicado=348, ondas=374)                     # altura dos olhos na folha refs/cabelos/<nome>.png
GARRA = [(0, .25), (.12, .75), (.28, 1), (.52, 1), (.68, .82), (.82, .50), (.92, .22), (1, 0)]      # mecha gorda que vira para fora e afina, como na argila
FINA = [(0, .25), (.12, .75), (.28, 1), (.48, .92), (.62, .70), (.76, .45), (.88, .22), (1, 0)]      # a mesma garra, mais aguda: para quem aparece de ponta nas diagonais de tras
CORTINA = [(0, .3), (.15, .88), (.5, 1), (.75, .72), (.9, .34), (1, 0)]
class Repicado(cabelo.Cabelo):
    def gomo(s, P, larg, esp, osso, n=14, lados=8, perfil=GARRA, vira=.62, cor='cabelo', preso=.35, forca=.8, osso2=None, fino=.55):
        """gomo: secao oval que acompanha a curva sem torcer (o quadro e transportado desde a raiz). vira: quanto a largura fica em pe na ponta, com a beira da frente para baixo (a garra aparece de todo lado). fino: espessura/largura na ponta"""
        C = linha(s.H(P), n); t = np.linspace(0, 1, n); T = norma(np.gradient(C, axis=0)); o = C[0]-s.c; O = [norma(o-(o@T[0])*T[0])]
        for i in range(1, n): v = O[-1]-(O[-1]@T[i])*T[i]; O.append(norma(v))
        O = np.array(O); L = np.cross(T, O); f = L*(1 if L[int(n*.35), 1] < 0 else -1); sg = 1 if (f[-1]*0+O[-1]*(1 if f[-1]@L[-1] > 0 else -1))[2] < 0 else -1; g = np.radians(90*vira*sg)*(suave(.22, .88, t) if perfil is not CORTINA else 0*t); O, L = O*np.cos(g)[:, None]-L*np.sin(g)[:, None], L*np.cos(g)[:, None]+O*np.sin(g)[:, None]
        pf = np.interp(t, *zip(*perfil)); w = larg*pf; h = np.minimum(esp*np.maximum(pf, 0)**.7, np.maximum(w*fino, esp*pf*.9))*(1-.38*suave(.38, .74, t)*(perfil is not CORTINA)); a = np.arange(lados)*2*np.pi/lados
        Q = np.array([c+l*(np.cos(a)*x)[:, None]+u*(np.sin(a)*y)[:, None] for c, l, u, x, y in zip(C, L, O, w, h)]); V, F, U = anel(Q); s.n += 1
        p = Peca(f'mecha{s.n}', 'cacho' if perfil is CORTINA and cor == 'cabelo' else cor, 'cabeca', V, F, U, 2.6, s.pesos(V, np.repeat(t, lados), osso, preso, forca, osso2)); p.cols = lados; p.lin = n; s.pecas.append(p); return p
    def masculino(s):
        # touca escura: fecha a testa por baixo da franja, a nuca e o vao atras da orelha
        E = s.env([(100, 30, 583, 655), (112, 40, 567, 668), (125, 46, 560, 676), (140, 49, 555, 682), (152, 50, 553.5, 684), (180, 51, 572, 685), (205, 52, 590, 683), (225, 50, 600, 676), (245, 42, 604, 665), (262, 30, 608, 656)])
        B = [(0, 150), (9, 146), (20, 150), (32, 147), (46, 153), (60, 160), (74, 180), (86, 198), (96, 208), (104, 228), (114, 246), (130, 252), (150, 259), (165, 261), (180, 262)]; B = [(-a, y) for a, y in B[:0:-1]]+B
        s.massa(E, 618, (0, 618, 98), 100, [(a, y, 'v') for a, y in B], (.10, .28, .48, .66, .85, 1), 'escuro', 'HairBack', forca=.10, dentro=24)
        # massa de cima: segura as raizes dos gomos
        E2 = s.env([(94, 12, 598, 634), (98, 26, 582, 650), (104, 38, 566, 666), (116, 46, 557, 679), (132, 50, 555, 687), (150, 51.5, 558, 691), (175, 52.5, 566, 691), (200, 52, 585, 687)])
        b = [(-180, 200), (-160, 202), (-140, 200), (-120, 200), (-100, 192), (-82, 184), (-64, 166), (-46, 138), (-28, 122), (-10, 117), (8, 117), (26, 119), (46, 134), (64, 164), (82, 184), (100, 192), (120, 200), (140, 200), (160, 202), (180, 200)]
        s.massa(E2, 614, (0, 614, 93), 93.5, [(g, y, 'v') for g, y in b], (.06, .16, .32, .55, .80, 1), 'lisa', 'HairTop', forca=0, dentro=5)
        M = s.gomo; HB, HT, HF = 'HairBack', 'HairTop', 'HairFringe'
        for g, o in ((1, 'HairSideLeft'), (-1, 'HairSideRight')):      # terceira altura e nuca, dos dois lados
            M([(g*28, 668, 200), (g*34, 676, 228), (g*44, 684, 246), (g*58, 692, 252), (g*70, 696, 247)], 13, 9, HB, 9, 6)
            M([(g*48, 648, 168), (g*56, 654, 198), (g*67, 666, 220), (g*81, 685, 229), (g*95, 703, 221)], 20, 12, o, 11, 7, FINA, osso2=o+'2')
            M([(g*26, 682, 170), (g*33, 694, 202), (g*40, 705, 222), (g*48, 717, 232), (g*57, 729, 227)], 18, 11, HB, 11, 7, FINA, osso2=HB+'2')
            M([(g*44, 640, 176), (g*53, 644, 202), (g*53, 648, 226), (g*42, 654, 252)], 14, 8, HB, 7, 6, CORTINA, cor='escuro')
            M([(g*13, 678, 200), (g*17, 684, 228), (g*18, 678, 248), (g*20, 668, 262)], 12, 6, HB, 8, 6, CORTINA)
        M([(0, 684, 170), (1, 695, 200), (2, 696, 225), (2, 688, 249)], 27, 8, HB, 9, 8, CORTINA)
        # segunda altura, atras
        for g in (1, -1): M([(g*18, 660, 112), (g*42, 688, 138), (g*54, 703, 168), (g*62, 716, 188), (g*69, 728, 196), (g*76, 739, 191)], 22, 13, HB, 14, 8, FINA, osso2=HB+'2')
        # costas: duas mechas em V
        M([(-12, 648, 98), (-29, 686, 126), (-36, 704, 165), (-30, 711, 190), (-21, 716, 210)], 16, 9, HB, 11, 8, CORTINA)
        M([(6, 640, 94), (10, 688, 122), (10, 708, 162), (7, 716, 190), (3, 722, 212)], 27, 11, HB, 11, 8, CORTINA)
        # lado esquerdo dele, de tras para a frente
        M([(16, 634, 104), (38, 658, 114), (52, 678, 138), (63, 696, 157), (75, 711, 161), (83, 723, 152)], 21, 13, 'HairSideLeft', 14, osso2='HairSideLeft2')
        M([(16, 608, 112), (40, 612, 115), (53, 632, 144), (67, 652, 168), (84, 670, 174), (96, 687, 163)], 22, 13, 'HairSideLeft', 14, osso2='HairSideLeft2')
        M([(24, 596, 108), (46, 577, 124), (53, 604, 160), (64, 628, 190), (81, 649, 200), (97, 668, 188)], 22, 13, 'HairSideLeft', 14, osso2='HairSideLeft2')
        M([(12, 606, 114), (30, 566, 107), (43, 550, 121), (50, 567, 148), (53, 594, 180), (47, 602, 203), (35, 594, 217)], 16, 8, HF, 16, 8, CORTINA, forca=.6)
        # lado direito dele: massa maior, tres pontas
        M([(10, 622, 104), (-22, 644, 97), (-46, 668, 112), (-62, 690, 130), (-76, 712, 135), (-89, 730, 124)], 22, 13, HT, 14, 8, FINA)
        M([(8, 604, 108), (-32, 612, 106), (-55, 632, 132), (-74, 658, 159), (-91, 684, 166), (-105, 704, 153)], 24, 14, 'HairSideRight', 14, osso2='HairSideRight2')
        M([(2, 590, 114), (-40, 582, 126), (-57, 607, 160), (-72, 634, 190), (-88, 658, 202), (-103, 680, 190)], 24, 14, 'HairSideRight', 14, osso2='HairSideRight2')
        M([(-10, 588, 114), (-28, 562, 113), (-42, 553, 128), (-51, 570, 152), (-53, 594, 183), (-47, 602, 204), (-34, 594, 217)], 15, 8, HF, 16, 8, CORTINA, forca=.6)
        # topo e franja grande, por cima de tudo
        M([(28, 610, 112), (22, 612, 100), (9, 628, 97), (0, 654, 101), (-2, 676, 113)], 18, 9, HT, 9, 8, CORTINA, forca=.4)
        M([(26, 590, 112), (12, 566, 101), (-10, 542, 114), (-21, 532, 142), (-18, 531, 166), (-1, 546, 188)], 19, 9, HF, 13, 8, CORTINA, forca=.7)
class Ondas(Repicado):
    """volume jogado para o lado direito dele, em rolos grossos com a ponta virada para cima; o lado esquerdo e a nuca raspados rente. Medido em refs/cabelos/ondas.png; o lado direito, que o desenho nao mostra, veio de ondas-argila.png"""
    def masculino(s):
        # raspado: rente ao cranio, encosta na pele na frente da orelha e na barra; nuca em dois bicos
        E = s.env([(108, 42, 580, 664), (125, 50, 575, 676), (145, 54.5, 575, 682), (165, 55, 575, 683), (185, 52.5, 575, 678), (205, 47.5, 575, 666), (222, 41, 575, 654), (236, 31, 575, 645), (249, 22, 575, 639)]); q = lambda a: min(a, 360-a); fim = curva([80, 88, 97, 106, 120, 150, 168, 180], [207, 199, 197, 222, 232, 249, 250, 250])
        def cola(a, y, t, P):
            k = max(suave(94, 79, q(a)), suave(.86, 1., t)*.8); xs = s.K.sup(q(a), np.interp(y, [r[0] for r in s.D['rosto']], range(s.K.nl)), -1.2); x, p, y = P; return np.array([x*(1-k)+np.sign(x)*abs(xs[0]-s.K.X0)*k, p*(1-k)+(xs[1]+s.D['sy'])*k, y])
        th = [80, 88, 97, 106, 116, 127, 139, 152, 161, 168, 174, 180]; th += [360-a for a in th[-2::-1]]
        s.massa(E, 617, (0, 612, 112), 112, [(a, float(fim(q(a))), 'v') for a in th], (.05, .16, .28, .40, .52, .64, .78, .89, 1), 'escuro', 'HairBack', forca=0, cola=cola)
        # massa azul por baixo dos rolos
        E2 = s.env([(82, 18, 590, 632), (92, 36, 579, 652), (105, 48, 569, 670), (120, 55, 560, 684), (140, 60, 556, 692), (165, 58, 558, 692), (190, 54, 566, 681), (200, 51, 572, 674)])
        b = [(-180, 193), (-165, 197), (-150, 198), (-130, 197), (-112, 194), (-94, 188), (-78, 178), (-60, 166), (-40, 152), (-22, 143), (-6, 141), (10, 141), (26, 142), (44, 140), (62, 139), (82, 138), (104, 140), (124, 146), (140, 158), (154, 172), (168, 185), (180, 193)]
        s.massa(E2, 614, (4, 608, 81), 82, [(g, y, 'v') for g, y in b], (.06, .16, .32, .55, .80, 1), 'lisa', 'HairTop', forca=0, dentro=8)
        M = lambda P, l, e, o, n=18, lados=8, perfil=ROLO, **k: s.gomo(P, l, e, o, n, lados, perfil, **dict(dict(vira=.3), **k)); HB, HT, HF, HR = 'HairBack', 'HairTop', 'HairFringe', 'HairSideRight'
        # costas: rolos que saem do redemoinho e varrem para o lado direito dele, de baixo para cima
        M([(46, 672, 134), (40, 682, 152), (25, 688, 173), (3, 684, 188), (-22, 674, 193)], 13, 8, HB, 11, 8, CORTINA, forca=.2)
        M([(46, 672, 130), (26, 688, 146), (7, 694, 167), (-17, 690, 183), (-45, 678, 187), (-68, 666, 189), (-82, 659, 186), (-91, 655, 175)], 17, 11, HB, osso2=HB+'2')
        M([(46, 668, 124), (16, 688, 124), (-12, 694, 140), (-40, 690, 159), (-66, 678, 165), (-83, 668, 158), (-92, 663, 146), (-93, 661, 132)], 19, 12, HB, 20, osso2=HB+'2')
        M([(44, 664, 114), (18, 680, 104), (-10, 685, 107), (-38, 683, 123), (-62, 676, 133), (-76, 671, 128), (-83, 668, 118), (-83, 667, 108)], 19, 12, HT, 20)
        M([(36, 652, 100), (12, 660, 89), (-14, 660, 88), (-38, 657, 98), (-54, 655, 102), (-64, 654, 97), (-67, 654, 86)], 16, 10, HT)
        # lado esquerdo: rolos rentes, da risca da testa ate o redemoinho
        M([(56, 642, 143), (59, 664, 149), (51, 680, 163), (34, 688, 180), (12, 686, 190)], 9, 7, HT, 11, 7, CORTINA, forca=0)
        M([(46, 602, 139), (60, 628, 134), (63, 656, 131), (55, 678, 138), (34, 692, 150)], 12, 8, HT, 12, 7, CORTINA, forca=0)
        M([(40, 592, 137), (54, 614, 122), (58, 641, 110), (52, 665, 112), (32, 684, 130)], 14, 9, HT, 12, 7, CORTINA, forca=0)
        M([(38, 676, 116), (46, 662, 101), (42, 648, 92), (35, 639, 88), (29, 633, 81)], 13, 8, HT, 12, 7, forca=.3)
        M([(38, 594, 136), (48, 608, 112), (42, 626, 93), (24, 634, 82), (0, 626, 78)], 14, 9, HT, 13, 7, CORTINA, forca=0)
        # lado direito, que a argila mostra: da franja para tras
        M([(-38, 578, 156), (-54, 596, 173), (-66, 618, 185), (-77, 638, 187), (-86, 650, 183), (-91, 655, 172)], 12, 9, HR, 16, osso2=HR+'2')
        M([(-14, 582, 112), (-42, 582, 130), (-62, 600, 150), (-76, 622, 161), (-86, 642, 159), (-93, 654, 150), (-95, 659, 137)], 19, 11, HR, 19, osso2=HR+'2')
        M([(-4, 600, 88), (-34, 602, 96), (-58, 614, 114), (-72, 630, 125), (-81, 642, 121), (-85, 647, 107)], 18, 10, HT, 18)
        # frente: as tres ondas, a de baixo primeiro
        M([(-26, 574, 146), (-46, 566, 162), (-62, 560, 175), (-76, 554, 182), (-86, 551, 182), (-92, 550, 175)], 14, 9, HR, 16, perfil=ONDA, osso2=HR+'2')
        M([(2, 578, 122), (-20, 560, 130), (-42, 548, 144), (-64, 542, 153), (-81, 540, 156), (-92, 539, 152), (-98, 538, 143)], 19, 12, HR, 20, perfil=ONDA, osso2=HR+'2')
        M([(28, 640, 92), (8, 612, 85), (-14, 588, 86), (-36, 568, 96), (-52, 555, 101), (-62, 549, 97), (-64, 547, 90), (-61, 546, 81)], 17, 11, HT, 20, perfil=ONDA)
        M([(38, 620, 114), (22, 590, 100), (-6, 563, 99), (-34, 546, 111), (-59, 540, 124), (-74, 539, 125), (-83, 539, 117), (-82, 538, 105)], 23, 13, HT, 22, perfil=ONDA)
        # franja: arco que sai da risca, passa por cima da testa e enrola a ponta sobre a sobrancelha
        M([(37, 588, 140), (34, 566, 121), (19, 547, 107), (-2, 535, 111), (-15, 531, 129), (-17, 535, 149), (-23, 543, 161), (-33, 550, 168)], 14, 9, HF, 20, vira=0, forca=.6)
ONDA = [(0, .6), (.12, .85), (.28, 1), (.62, 1), (.76, .92), (.87, .66), (.95, .32), (1, 0)]
ROLO = [(0, .6), (.12, .85), (.28, 1), (.55, 1), (.70, .84), (.82, .58), (.92, .28), (1, 0)]
def raspado(T, C):
    """couro raspado: cor chapada e duas riscas na tempora esquerda dele"""
    T.tinta(C['cab2'], T.t*0-9)
    for y in (158, 172): T.poli(T.L, [(596, y+2), (636, y-15), (636, y-9.5), (596, y+7.5)], C['pele'], T.n[:, 0] > .3)
    T.tinta(C['pele'], nuca(T), T.p > 612)
nuca = lambda T: np.interp(abs(T.x), [0, 9, 38, 60], [242, 248, 226, 214])-T.y       # < 0 abaixo dos dois bicos raspados
def couro(p_pele):
    """a pele da ficha, com a testa clara ate a linha do cabelo e a nuca em dois bicos"""
    def f(s, T): p_pele(s, T); x = abs(T.c-pintar.rgb(s.C['pele_s'])).max(1) < 40; T.c[x & (T.y < 164) & (T.y > 146) & (T.p < 604) & (T.n[:, 1] < .2)] = pintar.rgb(s.C['pele']); T.tinta(s.C['pele'], nuca(T), (T.p > 612) & (T.y < 256))
    return f
def fio(T, base, sombra, brilho, garra=True):
    """cor chapada, sombra no lado de baixo da mecha e brilho recortado; o traco vem do contorno do jogo"""
    T.tinta(base, T.t*0-9); T.tinta(sombra, (T.n@norma([-.18, -.10, .95])+(.42-.34*suave(.42, .70, T.t) if garra else .46 if garra is False else .14))*14)
    if brilho and garra is None: u = (T.t-.44)/.20; T.tinta(brilho, (abs(T.s-.24-.10*u)/.055-(1-u*u))*6, (T.y < 168) & (T.x.mean() < -8))
    elif brilho:
        for t, v, a, b in ((.33, .20, .13, .09), (.41, .29, .11, .07)): T.tinta(brilho, (abs(T.t-t-(T.s-v)*.6)/a+abs(T.s-v)/b-1)*8, (T.x < -22) & (T.y < 165))
def gera(q):
    n = LISTA[q]; D = copy.deepcopy(medidas.TODOS[n]); D['cor'].update(CORES[q]); c = corpo.Corpo(D); k = cabeca.Cabeca(c); globals()[q.capitalize()](k); m = montagem.monta(c.pecas)
    P = next(v for v in vars(pintar).values() if isinstance(v, type) and hasattr(v, 'fio')); P.p_cabelo = lambda s, T: fio(T, s.C['cab'], s.C['cab_s'], s.C['cab_b']); P.p_escuro = lambda s, T: T.tinta(s.C['cab2'], T.t*0-9); P.p_cacho = lambda s, T: fio(T, s.C['cab'], s.C['cab_s'], None, False); P.p_lisa = lambda s, T: T.tinta(s.C['cab'], T.t*0-9); pintar.casca = lambda pt, T, tipo: T.tinta(pt.C['cab' if tipo == 'lisa' else 'cab2'], T.t*0-9)
    if q == 'ondas': P.p_pele = couro(P.p_pele); P.p_cabelo = lambda s, T: fio(T, s.C['cab'], s.C['cab_s'], s.C['cab_b'], None); pintar.casca = lambda pt, T, tipo: raspado(T, pt.C) if tipo == 'escuro' else (T.tinta(pt.C['cab'], T.t*0-9), T.poli(T.L, [(540, 150), (540, 108), (566, 104), (578, 113), (586, 130), (588, 150)], pt.C['cab_s'], T.x > -30))
    I, ID = pintar.atlas(m, D, k); os.makedirs('saida/cabelos', exist_ok=True); png = {}
    for x in I: png[x] = f'{os.path.dirname(os.path.abspath(__file__))}/saida/cabelos/{n}_{q}_{x}.png'; Image.fromarray(I[x]).save(png[x], optimize=True)
    r = {x: m[x] for x in ('V', 'T', 'TU', 'TM', 'TP', 'N', 'C', 'W', 'morfs', 'dens')}; r.update(tipos=[p.tipo for p in c.pecas], nomes=[p.nome for p in c.pecas], J=c.J, tex=[I[x] for x in montagem.MATS], png=png, titulo=f'Uniforme {n}, cabelo {q}'); pickle.dump(r, open(f'_dados/{n}_{q}.pkl', 'wb'))
    cab = sum(p.tris() for p in c.pecas if p.tipo in ('cabelo', 'escuro', 'cacho', 'lisa')); print(n, q, 'triangulos', len(m['T']), 'do cabelo', cab); return r, D
def _foto(a): return Image.fromarray(raster.render(*a[0], **a[1]))
def compara(r, D, q, S, e=3):
    """em cima o desenho, embaixo o nosso, na mesma escala: frente, perfil, costas; e uma folha de voltas"""
    from concurrent.futures import ProcessPoolExecutor
    a = Image.open(f'refs/cabelos/{q}.png').convert('RGB'); k = 2.89; m = {x: r[x] for x in ('V', 'T', 'TU', 'TM', 'N', 'C')}; y0, y1 = (76 if q == 'repicado' else 62), 276; cz = D['sola']-(y0+y1)/2; h = (y1-y0)*e; w = 224*e; ct = dict(contorno=1.)
    vistas = ((368, 0, 1, -112, 0, 0.), (1102, 570, 1, 518, 90, 630.-D['sy']), (2183, 0, -1, -112, 180, 0.)); voltas = (30, 60, 120, 150, -30, -60, -90, -135)
    with ProcessPoolExecutor(4) as p: F = list(p.map(_foto, [((m, r['tex'], g, cen, cz, e, w, h), ct) for *_, g, cen in vistas]+[((m, r['tex'], g, 0, cz, 2.4 if q == 'repicado' else 2.2, 600, 480), ct) for g in voltas]))
    J = Image.new('RGB', (3*w, 2*h))
    for i, (cx, v0, sg, lo, g, cen) in enumerate(vistas): x0 = cx+(lo-v0)*k if sg > 0 else cx-(112-v0)*k; J.paste(a.transform((w, h), Image.AFFINE, (k/e, 0, x0, 0, k/e, OLHO[q]+(y0-197.2)*k), 3), (i*w, 0)); J.paste(F[i], (i*w, h))
    J.save(f'{S}/cmp.png'); J = Image.new('RGB', (2400, 960)); [J.paste(g, (600*(i % 4), 480*(i//4))) for i, g in enumerate(F[3:])]; J.save(f'{S}/voltas.png')
SOLTO = dict(ondas=dict(HairFringe=1.1, HairSideRight=1.5, HairBack=1.4, HairSideRight2=1.4, HairBack2=1.4, HairTop=1.2), repicado=dict(HairFringe=1.25, HairSideLeft=1.9, HairSideRight=1.9, HairBack=1.9, HairSideLeft2=1.7, HairSideRight2=1.7, HairBack2=1.7, HairTop=1.4))       # mechas mais compridas balancam mais que o topete curto de sempre
def raios(T, c, r, longe=False):
    """distancia de c, em cada rumo r, ate a malha T (a mais perto ou a mais longe); inf ou 0 onde nao bate"""
    a, u, v = T[:, 0]-c, T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]; o = np.full(len(r), 0. if longe else np.inf); w = np.cross(-a, u); vw = (v*w).sum(1)
    for i in range(0, len(r), 200):
        R = r[i:i+200]; h = np.cross(R[:, None], v[None]); q = (u*h).sum(2); q = np.where(abs(q) < 1e-9, 1e-9, q); x = (-a*h).sum(2)/q; y = R@w.T/q; t = vw/q; b = (x > -1e-5) & (y > -1e-5) & (x+y < 1+1e-5) & (t > 5); o[i:i+200] = np.where(b, t, 0).max(1) if longe else np.where(b, t, np.inf).min(1)
    return o
def camadas(m, V0, V1, firme=False):
    """chapeu e elmo apertam todas as mechas na mesma altura, e elas se misturam com o couro raspado. Aqui o conjunto aperta por igual em cada rumo: por fora fica onde a peca mandou (V1), por dentro as camadas guardam a ordem que tinham (V0); o raspado que aparece, sem mecha por cima, fica como a peca deixou. firme: onde uma mecha ainda passaria do limite, o rumo inteiro aperta junto (capuz e mascara), em vez de so ela"""
    c = np.array([0, 5., 812.]); tp = np.array([m['tipos'][k] for k in m['TP']]); hc = np.isin(tp, ('cabelo', 'escuro', 'cacho', 'lisa', 'trevo')); pl = tp == 'pele'; T = m['T']; h = np.unique(T[hc])
    na, ne = 120, 60; az = np.radians(np.arange(na)*3.); el = np.radians(np.arange(ne+1)*3.-90); A, B = np.meshgrid(az, el, indexing='ij'); r = np.stack([np.sin(A)*np.cos(B), -np.cos(A)*np.cos(B), np.sin(B)], -1).reshape(-1, 3); ra = lambda V, f: raios(V[T[f]], c, r, True).reshape(A.shape)
    p0, p1 = ra(V0, pl), ra(V1, pl); p0, p1 = np.where(p0 > 0, p0, 55.), np.where(p1 > 0, p1, 55.); l0, l1 = ra(V0, hc), ra(V1, hc)
    viz = lambda X, op: op(np.stack([np.roll(np.pad(X, ((0, 0), (1, 1)), 'edge'), (i, j), (0, 1))[:, 1:-1] for i in (-1, 0, 1) for j in (-1, 0, 1)]), 0)
    k = np.where(l0 > p0+.5, np.clip((l1-p1)/np.maximum(l0-p0, .5), .12, 1), 1.); k = viz(viz(k, np.min), np.mean)
    a, b = V0[h]-c, V1[h]-c; d0, d1 = np.linalg.norm(a, axis=1), np.linalg.norm(b, axis=1); u = b/np.maximum(d1, 1e-6)[:, None]; fa = np.degrees(np.arctan2(u[:, 0], -u[:, 1])) % 360/3; fe = np.clip((np.degrees(np.arcsin(np.clip(u[:, 2], -1, 1)))+90)/3, 0, ne-1e-6); i, j = fa.astype(int) % na, fe.astype(int); x, y = fa-fa.astype(int), fe-j; i2 = (i+1) % na
    bi = lambda X: X[i, j]*(1-x)*(1-y)+X[i2, j]*x*(1-y)+X[i, j+1]*(1-x)*y+X[i2, j+1]*x*y; K, A0, A1 = bi(k), bi(p0), bi(p1)
    for _ in range(3 if firme else 0):
        z = (d0-A0)*K; f = np.where((d0 > A0+.5) & (z > d1-A1+.1), np.clip((d1-A1)/np.maximum(z, .1), .1, 1), 1); F = np.ones_like(k); [np.minimum.at(F, (a_, b_), f) for a_, b_ in ((i, j), (i2, j), (i, j+1), (i2, j+1))]; k = np.maximum(k*viz(F, np.mean), .04); K = bi(k)
    novo = A1+np.where(d0 > A0, (d0-A0)*K, d0-A0); w = np.clip((.97-K)/.10, 0, 1); es = np.isin(h, np.unique(T[tp == 'escuro'])); w = w*np.where(es, bi(viz(1.*(ra(V0, hc & (tp != 'escuro')) > p0), np.min)), 1); V = np.array(V1, float); V[h] = c+u*(d1+(np.minimum(novo, d1)-d1)*w)[:, None]; return V
def em_camadas(q, f, firme=False):
    """f(m) aperta o cabelo; so os cabelos de EM_CAMADAS passam por camadas (o repicado ja foi aprovado como esta)"""
    def g(m): V0 = np.array(m['V'], float); f(m); m['V'] = camadas(m, V0, m['V'], firme)
    return g if q in EM_CAMADAS else f
EM_CAMADAS = ('ondas',)
def mais_solto(q, od, Q):
    """giros do cabelo aumentados, com teto suave"""
    Q = np.array(Q, float)
    for b, k in SOLTO[q].items(): j = od.index(b); v = Q[:, j]*np.where(Q[:, j, 3:] < 0, -1, 1); m = np.linalg.norm(v[:, :3], axis=1); an = 2*np.arctan2(m, v[:, 3]); a2 = .95*np.tanh(an*k/.95); Q[:, j] = np.c_[v[:, :3]/np.maximum(m, 1e-9)[:, None]*np.sin(a2/2)[:, None], np.cos(a2/2)]
    return Q
def anima(q):
    """os clipes sao os do tamer, um por um; so o balanco do cabelo aumenta"""
    import vrm, animar, acessorios
    n = LISTA[q]; fim = pickle.load(open(f'_dados/{n}_final.pkl', 'rb')); base = vrm.constroi(n)[1]['ordem']; os.makedirs('animados/cabelos', exist_ok=True)
    for nome, ajeita in ((f'{n}_{q}', None), (f'{n}_{q}_chapeu', em_camadas(q, acessorios.acomoda(n)))):
        ler = lambda: pickle.load(open(f'_dados/{n}_{q}.pkl', 'rb')); g, I = vrm.constroi(n, False, False, ajeita, ler()); G = g.G; od = I['ordem']; assert od == base; G['animations'] = []; no = next(i for i, x in enumerate(G['nodes']) if x['name'] == 'Rosto')
        for cl, (T, Q, H, W, ex) in fim.items():
            Q = mais_solto(q, od, Q)
            if cl in animar.LOCO: T, Q, H, W = animar.denso(T, Q, H, W, ex)
            sa, ca = [], []; tt = g.dado(T.astype('<f4'), 'SCALAR', True); t1 = g.dado(np.zeros(1, '<f4'), 'SCALAR', True)
            def trilha(j, cam, v, tipo):
                p = np.ptp(v, axis=0).max() < 1e-5; v = v[:1] if p else v; sa.append(dict(input=t1 if p else tt, output=g.dado(v.astype('<f4').reshape(-1) if tipo == 'SCALAR' else v.astype('<f4'), tipo), interpolation='LINEAR')); ca.append(dict(sampler=len(sa)-1, target=dict(node=j, path=cam)))
            for j, b in enumerate(od):
                if b in ('Root', 'Goggles', 'LeftEye', 'RightEye') and np.ptp(Q[:, j], axis=0).max() < 1e-6 and abs(Q[0, j, 3]) > 1-1e-9: continue
                trilha(j, 'rotation', Q[:, j], 'VEC4')
            trilha(I['ix']['Hips'], 'translation', H, 'VEC3'); trilha(no, 'weights', W, 'SCALAR'); G['animations'].append(dict(name=cl, samplers=sa, channels=ca, extras=ex))
        g.grava(f'animados/cabelos/{nome}.glb'); vrm.constroi(n, True, True, ajeita, ler())[0].grava(f'saida/cabelos/{nome}.vrm'); print(nome, len(fim), 'clipes', os.path.getsize(f'animados/cabelos/{nome}.glb')//1024, 'KB')
if __name__ == '__main__':
    if 'anima' in sys.argv: anima(sys.argv[1]); sys.exit()
    r, D = gera(sys.argv[1])
    if len(sys.argv) > 2: compara(r, D, sys.argv[1], sys.argv[2])
