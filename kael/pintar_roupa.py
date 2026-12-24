# textura unica da roupa do Kael (kael/camadas/roupa.png). As contas de posicao sao as mesmas de kael/roupa.py. uso: python kael/pintar_roupa.py
from PIL import Image, ImageDraw; import numpy as np, math
SS = 2; W, H = 2048, 1536
AZUL, AZUL_E, CREME, PRETO, PRETO_C, CALCA, CALCA_E, FAIXA, BOTA, LIN = '#41598F', '#2F4272', '#FBEFDD', '#36363C', '#26262B', '#667389', '#4B5670', '#35353B', '#40424F', '#191A28'
im = Image.new('RGB', (W*SS, H*SS), AZUL); d = ImageDraw.Draw(im)
def curva(P, n=40):
    P = np.array(P, float); E = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(len(P)-1):
        a, b, c, e = E[i:i+4]
        for t in np.linspace(0, 1, n): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-3*c+e-a)*t**3))
    return np.array(o)
def traco(P, larg, cor=LIN, afina=True):
    P = np.array(P, float); P = curva(P, max(8, int(np.linalg.norm(np.diff(P, axis=0), axis=1).max()*3))); n = len(P)
    for i, (x, y) in enumerate(P):
        r = larg*SS*(math.sin(math.pi*min(1, max(0, i/(n-1))))**.55 if afina else 1)/2
        if r > .3: d.ellipse([x*SS-r, y*SS-r, x*SS+r, y*SS+r], fill=cor)
pol = lambda P, cor: d.polygon([(x*SS, y*SS) for x, y in P], fill=cor); ret = lambda a, b, c, e, cor: d.rectangle([a*SS, b*SS, c*SS, e*SS], fill=cor)
def dobra(P, larg, cor): c = curva(P); t = np.linspace(0, 1, len(c)); g = np.gradient(c, axis=0); g /= np.linalg.norm(g, axis=1, keepdims=True); n = np.c_[-g[:, 1], g[:, 0]]*(larg*np.sin(np.pi*t)**.8)[:, None]; pol(np.vstack([c, (c+n)[::-1]]), cor)       # sombra em forma de folha
F = lambda x, y: ((x+160)*2, (y-280)*2); C = lambda x, y: (640+(x+160)*2, (y-280)*2); M = lambda x, a: (1290+(x-100)*1.7, a*400); T = lambda x, y: (1290+(x+140)*1.3, 420+(y-300)*1.05)
P_ = lambda s, k, y: ((60 if s > 0 else 580)+k*20, 900+(y-640)*.85); Z = lambda k, y: (1060+k*20, 900+(y-640)*.85); B = lambda k, r: (1060+k*26, 1040+r*24)
EDGE = [(326,40),(347,46),(367,50),(400,56),(440,60),(500,62),(560,66),(620,78),(710,105)]
# jaqueta: barra creme na abertura, costuras e dobras
for s in (1, -1):
    pol([F(s*x, y) for y, x in EDGE]+[F(s*(x+8), y) for y, x in EDGE[::-1]], CREME); pol([F(s*x, y) for y, x in EDGE]+[F(s*(x-14), y) for y, x in EDGE[::-1]], CREME); traco([F(s*(x+8), y) for y, x in EDGE], 2.4, LIN, False)
    traco([F(s*96, 398), F(s*84, 438), F(s*74, 484)], 2., '#93A3C8'); traco([F(s*74, 394), F(s*88, 388), F(s*104, 392)], 2., AZUL_E)
    dobra([F(s*98, 520), F(s*90, 548), F(s*86, 590)], s*9, AZUL_E); dobra([F(s*112, 440), F(s*100, 462), F(s*95, 492)], s*8, AZUL_E)
    dobra([C(s*98, 512), C(s*90, 545), C(s*82, 588)], s*9, AZUL_E)
dobra([C(72, 470), C(44, 540), C(-30, 604)], 15, AZUL_E); traco([C(-150, 344), C(0, 338), C(150, 344)], 1.4, AZUL_E, False)
for q in (F, C): traco([q(-160, 698), q(0, 698), q(160, 698)], 1.8, AZUL_E, False)
# manga: faixa creme por fora (a = .25), punho dobrado com barra creme
ret(1290, M(0, .195)[1], M(466, 0)[0], M(0, .305)[1], CREME)
for a in (.195, .305): traco([M(100, a), M(280, a), M(466, a)], 2.6, LIN, False)
ret(M(466.5, 0)[0], 0, M(530, 0)[0], 400, AZUL); ret(M(493, 0)[0], 0, M(530, 0)[0], 400, CREME); traco([M(493, 0), M(493, .5), M(493, 1)], 2.4, LIN, False); traco([M(466.5, 0), M(466.5, .5), M(466.5, 1)], 2.6, LIN, False)
for a, x0, x1, da, l in ((.02,300,362,.09,13),(.55,306,356,-.08,12),(.72,318,366,.06,12),(.88,296,340,.05,9),(.45,410,452,.05,9),(.95,404,446,-.05,9),(.7,140,196,.05,11)): dobra([M(x0, a), M((x0+x1)/2, a+da*.7), M(x1, a+da)], l, AZUL_E)
# camiseta
ret(1284, 412, 1664, 872, PRETO)
for P, l in (([(40,470),(10,520),(-52,552)], 13), ([(66,560),(30,600),(-30,640)], 12), ([(-60,600),(-30,622),(20,630)], 9), ([(-50,430),(-30,470),(-34,520)], 7), ([(70,640),(40,664),(-10,676)], 9)): dobra([T(*p) for p in P], l, PRETO_C)
traco([T(-140, 318), T(0, 318), T(140, 318)], 1.2, PRETO_C, False)
# calca: cada perna desenrolada (k: 0 frente, 6 lado de fora, 12 costas, 18 por dentro)
ret(0, 885, 1050, 1536, CALCA); ret(1050, 885, 1720, 1020, CALCA)
for s in (1, -1):
    traco([P_(s, 0, 790), P_(s, .3, 950), P_(s, .2, 1130)], 1.8, CALCA_E); traco([P_(s, 12, 800), P_(s, 12, 1000), P_(s, 12, 1300)], 1.6, CALCA_E, False)
    for k, y, dk, dy, l in ((2,1000,3,26,10),(21,1012,-3,22,9),(10,990,3.5,24,10),(14,1030,-3.4,20,9),(3,1262,3,22,9),(20.5,1286,-3,16,8),(11,1272,3.4,20,9),(7,1296,2.6,12,7),(16,1250,2.4,18,7),(20,812,3,40,8)): dobra([P_(s, k, y), P_(s, k+dk*.5, y+dy*.35), P_(s, k+dk, y+dy)], l, CALCA_E)
a, b = P_(1, -2.4, 858), P_(1, 22.4, 884); ret(*a, *b, FAIXA)
for y in (858, 884): traco([P_(1, -2.4, y), P_(1, 10, y), P_(1, 22.4, y)], 2.4, LIN, False)       # faixa so na coxa esquerda
traco([Z(0, 640), Z(0, 700), Z(0, 752)], 2.4, LIN, False); traco([Z(32, 640), Z(32, 700), Z(32, 752)], 2.4, LIN, False); traco([Z(16, 640), Z(16, 752)], 2.2, LIN, False); traco([Z(1.8, 640), Z(1.8, 700), Z(1.2, 728), Z(0, 738)], 2.)
for s in (1, -1): traco([Z(16+s*(16-4.5), 660), Z(16+s*(16-6), 690), Z(16+s*(16-7.6), 716)], 2.4, LIN, False); dobra([Z(16+s*2, 748), Z(16+s*3.4, 744), Z(16+s*5, 736)], 5, CALCA_E)
# bota: k 0 frente, 6 fora, 12 costas, 18 dentro
ret(1050, 1026, 1720, 1420, BOTA); traco([B(-.8, 10.4), B(2, 10.55), B(4, 11.1), B(6.2, 12.6)], 2.4); traco([B(24.8, 10.4), B(22, 10.55), B(20, 11.1), B(17.8, 12.6)], 2.4)
for k in (4, 20): s = 1 if k == 4 else -1; traco([B(k, 1.5), B(k, 5), B(k-s*.3, 8), B(k-s*.6, 10.9)], 4.6, LIN, False); traco([B(k, 1.5), B(k, 5), B(k-s*.3, 8), B(k-s*.6, 10.9)], 2.4, '#8C93AC', False)
traco([B(9, 7.4), B(12, 6.7), B(15, 7.4)], 2.2)
# fita: metade azul, metade creme, ponta creme
ret(1730, 885, 1860, 1500, AZUL); ret(1790, 885, 1860, 1500, CREME); ret(1730, 1452, 1860, 1500, CREME); traco([(1790, 885), (1790, 1100), (1790, 1452)], 3, LIN, False); traco([(1730, 1452), (1760, 1452), (1790, 1452)], 3, LIN, False)
# amostras: 0 azul, 1 creme, 2 forro da jaqueta, 3 preto, 4 dourado, 5 cinza, 6 cristal claro, 7 cristal medio, 8 cristal escuro, 9 sola, 10 dourado escuro, 11 preto claro
for i, c in enumerate((AZUL, CREME, '#525F7C', '#2C2C32', '#CDA566', '#8D93A3', '#A9EEF2', '#5CD0DC', '#35A9BE', CREME, '#A07A41', '#45454E')): ret(1690+(i % 4)*84, 430+(i//4)*84, 1690+(i % 4)*84+82, 430+(i//4)*84+82, c)
im.resize((W, H), Image.LANCZOS).save('kael/camadas/roupa.png', optimize=True)
