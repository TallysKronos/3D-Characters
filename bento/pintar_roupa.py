# textura unica da roupa do Bento (bento/camadas/roupa.png). As contas de posicao sao as mesmas de bento/roupa.py. uso: python bento/pintar_roupa.py
from PIL import Image, ImageDraw; import numpy as np, math
SS = 2; W, H = 2048, 1536
MOST, MOST_E, CREME, CREME_E, VERDE, VERDE_E, CARV, CARV_E, VERM, VERM_E, LIN = '#EEAC39', '#B47A24', '#F8E7CF', '#DCC4A6', '#3A4B3D', '#26332A', '#4D474E', '#353138', '#A53A36', '#7A2627', '#2A1C1E'
im = Image.new('RGB', (W*SS, H*SS), MOST); d = ImageDraw.Draw(im)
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
F = lambda x, y: (4+(x+235)*1.35, (y-285)*1.35); C = lambda x, y: (648+(x+235)*1.35, (y-285)*1.35); M = lambda x, a: (1300+(x-118)*1.9, a*400); T = lambda x, y: (1300+(x+205)*1.25, 420+(y-285)*1.2)
P_ = lambda s, k, y: ((60 if s > 0 else 600)+k*20, 680+(y-735)*1.2); Z = lambda k, y: (30+k*20, 1180+(y-735)*1.2); B = lambda k, r: (760+k*26, 1180+r*24)
EDGE = [(326,58),(336,64),(400,74),(464,86),(560,112),(642,134),(710,141),(780,143)]
# jaqueta: faixa creme na abertura e na barra, dobras
for s in (1, -1):
    pol([F(s*(x-18), y) for y, x in EDGE]+[F(s*(x+17), y) for y, x in EDGE[::-1]], CREME); traco([F(s*(x+17), y) for y, x in EDGE], 2.6, LIN, False)
    dobra([F(s*140, 440), F(s*132, 480), F(s*138, 530)], s*10, MOST_E); dobra([F(s*196, 560), F(s*176, 600), F(s*170, 650)], s*11, MOST_E); dobra([F(s*205, 690), F(s*188, 712), F(s*170, 722)], -s*8, MOST_E)
    dobra([C(s*150, 440), C(s*140, 490), C(s*148, 545)], s*10, MOST_E)
dobra([C(-40, 640), C(40, 622), C(120, 590)], 11, MOST_E); dobra([C(60, 728), C(-10, 716), C(-90, 728)], 9, MOST_E)
for q in (F, C): ret(q(-245, 750)[0], q(0, 750)[1], q(238, 750)[0], q(0, 785)[1], CREME); traco([q(-235, 750), q(0, 750), q(235, 750)], 2.6, LIN, False)
for s in (1, -1): traco([F(s*161, 750), F(s*161, 780)], 2.2, LIN, False)
# manga: punho creme largo; pregas do cotovelo
ret(M(367, 0)[0], 0, M(420, 0)[0], 404, CREME); traco([M(367, 0), M(367, .5), M(367, 1)], 2.8, LIN, False)
for a, x0, x1, da, l in ((.03,296,352,.10,14),(.30,300,346,-.08,12),(.55,290,356,.09,14),(.80,306,352,-.09,12),(.12,176,232,.07,13),(.62,180,226,-.06,12)): dobra([M(x0, a), M((x0+x1)/2, a+da*.7), M(x1, a+da)], l, MOST_E)
# camiseta: dobra embaixo do peito, sombra embaixo da barriga e barra
ret(1296, 412, 1822, 1024, VERDE)
for s in (1, -1): dobra([T(s*96, 478), T(s*62, 462), T(s*14, 468)], s*9, VERDE_E)
pol([T(-205, 640), T(-150, 690), T(-80, 716), T(0, 724), T(80, 716), T(150, 690), T(205, 640), T(205, 744), T(-205, 744)], VERDE_E); ret(1296, T(0, 742)[1], 1822, 1024, VERDE); traco([T(-205, 742), T(0, 742), T(205, 742)], 2.2, LIN, False); traco([T(-90, 322), T(-60, 338), T(0, 345), T(60, 338), T(90, 322)], 2., VERDE_E, False)
# bermuda: k 0 frente, 6 fora, 12 costas, 18 dentro
ret(0, 672, 1140, 1172, CARV); ret(0, 1172, 740, 1370, CARV)
for s in (1, -1):
    traco([P_(s, -6, 1086), P_(s, 9, 1086), P_(s, 24.5, 1086)], 2., CARV_E, False); traco([P_(s, 12, 870), P_(s, 12, 1000), P_(s, 12, 1110)], 1.8, CARV_E, False)
    for k, y, dk, dy, l in ((21.5,905,1.8,110,16),(20,880,2.6,70,12),(1,1010,-2.4,60,12),(15,900,-2,100,14),(13.4,1010,2.2,40,10)): dobra([P_(s, k % 24 if k < 23 else k, y), P_(s, k+dk*.5, y+dy*.45), P_(s, k+dk, y+dy)], l, CARV_E)
for k in (0, 16, 32): traco([Z(k, 735), Z(k, 800), Z(k, 868)], 2.4, LIN, False)
traco([Z(2.2, 735), Z(2.3, 790), Z(1.5, 818), Z(0, 830)], 2.2)
for s in (1, -1): dobra([Z(16+s*14.6, 838), Z(16+s*13.4, 822), Z(16+s*11.6, 812)], 8, CARV_E)
# tenis: biqueira, cadarcos, gola
ret(752, 1160, 1400, 1470, VERM); ret(752, 1160, 1400, B(0, 1)[1]+3, VERM_E)
pol([B(-6.5, 12.5), B(-5.6, 9.6), B(-3.6, 8), B(0, 7.4), B(3.6, 8), B(5.6, 9.6), B(6.5, 12.5)], CREME); pol([B(24-6.5, 12.5), B(24-5.6, 9.6), B(24-3.6, 8), B(24, 7.4), B(27.6, 8), B(29.6, 9.6)], CREME)
traco([B(0, 7.4), B(3.6, 8), B(5.6, 9.6), B(6.5, 12.5)], 2.8, LIN, False); traco([B(24, 7.4), B(20.4, 8), B(18.4, 9.6), B(17.5, 12.5)], 2.8, LIN, False)
for k0 in (0, 24):
    for r in (3.5, 4.7, 5.9): traco([B(k0-2.9, r+.35), B(k0, r), B(k0+2.9, r+.35)], 15, LIN, False); traco([B(k0-2.9, r+.35), B(k0, r), B(k0+2.9, r+.35)], 10, CREME, False)
ret(1400, 1160, 1500, 1470, MOST); traco([B(4, 3.2), B(7, 3.6), B(12, 2.6), B(17, 3.6), B(20, 3.2)], 2.2)
# amostras: 0 mostarda, 1 creme, 2 forro da jaqueta, 3 bolsa, 4 bolsa escura, 5 alca, 6 bermuda, 7 bermuda escura, 8 meia, 9 sola, 10 verde, 11 capuz por dentro
for i, c in enumerate((MOST, CREME, '#9E6822', '#6B4638', '#4E3128', '#6F4A3D', CARV, CARV_E, '#FAEEDC', CREME, VERDE, '#A8701F')): ret(1836+(i % 2)*84, 430+(i//2)*84, 1836+(i % 2)*84+82, 430+(i//2)*84+82, c)
im.resize((W, H), Image.LANCZOS).save('bento/camadas/roupa.png', optimize=True)
