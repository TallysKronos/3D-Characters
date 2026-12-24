# textura unica da roupa (camadas/roupa.png). Paineis em px do corpo: frente e costas = projecao plana; manga e capuz = desenrolados.
from PIL import Image, ImageDraw; import numpy as np, math
SS = 2; W, H = 2048, 1024; im = Image.new('RGB', (W*SS, H*SS), '#FFEFD6'); d = ImageDraw.Draw(im)
CREME, SOM, MENTA, MENTA_E, LIN = '#FFEFD6', '#EBD3AE', '#97D9B0', '#6DBB92', '#5A3420'
def curva(P, n=40):
    P = np.array(P, float); E = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(len(P)-1):
        a, b, c, e = E[i:i+4]
        for t in np.linspace(0, 1, n): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-3*c+e-a)*t**3))
    return np.array(o)
def traco(P, larg, cor=LIN, afina=True):       # linha que afina nas pontas, como no desenho
    P = np.array(P, float); P = curva(P, max(8, int(np.linalg.norm(np.diff(P, axis=0), axis=1).max()*3))); n = len(P)
    for i, (x, y) in enumerate(P):
        t = i/(n-1); r = larg*SS*(math.sin(math.pi*min(1, max(0, t)))**.55 if afina else 1)/2
        if r > .3: d.ellipse([x*SS-r, y*SS-r, x*SS+r, y*SS+r], fill=cor)
F = lambda x, y: ((x+160)*2, (y-280)*2); C = lambda x, y: (640+(x+160)*2, (y-280)*2)       # frente, costas
M = lambda x, a: (1290+(x-100)*1.7, a*400)                    # manga: a = volta 0..1 (0 frente, .25 cima, .5 costas, .75 baixo)
K = lambda a, t: (1290+a*720, 420+t*300)                      # capuz: a = volta (0 frente, .5 costas), t = 0 gola .. 1 barra
pol = lambda P, cor: d.polygon([(x*SS, y*SS) for x, y in P], fill=cor)
for s in (1, -1):
    fora = curva([(s*60, 542), (s*74, 575), (s*92, 604), (s*114, 630)]); dentro = curva([(s*48, 542), (s*62, 580), (s*80, 611), (s*103, 639)])
    pol([F(*p) for p in fora]+[F(*p) for p in dentro[::-1]], MENTA); traco([F(*p) for p in fora[::39]], 3.4, LIN, False); traco([F(*p) for p in dentro[::39]], 3.4, LIN, False)
    traco([F(s*114, 630), F(s*108, 634), F(s*103, 639)], 3.4, LIN, False); traco([F(s*103, 639), F(s*100, 652), F(s*97, 668)], 3.4, LIN, False)
    for q in (F, C): traco([q(s*97, 428), q(s*92, 452), q(s*91, 480)], 3.); traco([q(s*74, 484), q(s*82, 498), q(s*93, 518)], 3.)
traco([F(-60, 542), F(0, 542), F(60, 542)], 3.6, LIN, False)
for q in (F, C):          # barra canelada
    traco([q(-160, 669), q(0, 669), q(160, 669)], 3.2, LIN, False)
    for x in range(-154, 160, 14): traco([q(x, 674), q(x, 688), q(x, 703)], 2.2, '#8A6548')
traco([M(150, 0), M(150, .5), M(150, 1)], 2.2, LIN, False)       # costura do ombro caido
for a in np.arange(0, 1, 1/14): traco([M(470, a+.02), M(490, a+.02), M(513, a+.02)], 2.4, '#8A6548')
for a, x0, da in ((.06,418,.03),(.2,432,-.02),(.33,410,.02),(.47,428,-.03),(.62,414,.03),(.76,404,.02),(.9,430,-.02)): traco([M(461, a), M((461+x0)/2, a+da), M(x0, a+da*2)], 2.6)
for a, x0, x1, da in ((.08,300,352,.07),(.55,290,340,-.06),(.8,310,360,.05)): traco([M(x0, a), M((x0+x1)/2, a+da*.7), M(x1, a+da)], 3.2)
# capuz: menta por dentro ate a borda, dobras nas costas
RIM = 5/13; pol([K(0, 0), K(1, 0), K(1, RIM), K(0, RIM)], MENTA); pol([K(0, 0), K(1, 0), K(1, .13), K(0, .13)], MENTA_E); traco([K(0, RIM), K(.5, RIM), K(1, RIM)], 2.4, LIN, False)
traco([K(.27, .55), K(.38, .60), K(.5, .70), K(.62, .60), K(.73, .55)], 2.6); traco([K(.33, .47), K(.42, .50), K(.52, .555)], 2.4); traco([K(.72, .66), K(.64, .73), K(.57, .81)], 2.4)
traco([K(0, .925), K(.25, .925), K(.5, .925), K(.75, .925), K(1, .925)], 2., LIN, False)
# bota desenrolada: k = 0 na frente
B = lambda k, r: (560+k/24*700, 885+r/14*130)
for q in (4, 7): traco([B(0, q), B(12, q), B(24, q)], 1.5, LIN, False)
for s, o in ((1, 0), (-1, 24)):
    traco([B(o, 11.35), B(o+s*2.5, 11.5), B(o+s*4.6, 12.1), B(o+s*6, 13)], 1.3, LIN, False); traco([B(o+s*4.4, 7), B(o+s*5, 8.6), B(o+s*5.6, 10), B(o+s*5, 11.9)], 2.4, LIN, False)
traco([B(12, 7), B(12, 10), B(12, 13.5)], 2.4, LIN, False)
# amostras de cor chapada, 90 px cada: 0 menta, 1 short, 2 barra do short, 3 bota, 4 sola, 5 menta escura
for i, c in enumerate((MENTA, '#403943', '#4B424C', CREME, '#CDB69D', MENTA_E)): d.rectangle([i*90*SS, 900*SS, (i*90+89)*SS, 1023*SS], fill=c)
im.resize((W, H), Image.LANCZOS).save('camadas/roupa.png')
for n, dx in (('conceitos/b_aconchego', 256), ('refs_b/roupa_lado', 258), ('refs_b/roupa_costas', 256)):       # desenhos no mesmo enquadramento do render
    q = Image.new('RGB', (1536, 1536), 'white'); q.paste(Image.open(n+'.png').convert('RGB'), (dx, -24)); q.save('refs_b/pad_'+n.split('_')[-1]+'.png')
