# Mulher nova: moletom vinho com capuz coral, jardineira marinho, botas creme e as duas trancas da ficha
# ---------- roupa
# ---------- pecas
cores(vinho='6E3156', vinho2='552344', coral='FF9678', coral2='E0775C', jeans='2F3560', jeans2='262A4E', ponto='8E95C4', creme='FBEFD4', creme2='E3D2B0', cabelo='7C2540', cabelo2='601B31', preto='1C1024')
X = lambda x: x*K_; EX = lambda y: np.array([0, 0, pz(y)]); mx = lambda l: [[(X(s_*x), pz(y)) for x, y in l] for s_ in (1, -1)]
it = [('poli', [(X(-92), pz(446)), (X(92), pz(446)), (X(112), pz(520)), (X(190), pz(600)), (X(320), pz(620)), (X(320), pz(800)), (X(-320), pz(800)), (X(-320), pz(620)), (X(-190), pz(600)), (X(-112), pz(520))], 'jeans')]
it += [('linha', [(X(x), pz(y)) for x, y in l], .025, 'ponto') for l in ([(-84, 454), (84, 454)], [(-50, 482), (50, 482), (50, 560), (36, 576), (-36, 576), (-50, 560), (-50, 482)], [(-50, 498), (50, 498)], [(0, 640), (0, 770)], [(12, 640), (12, 760)], [(-215, 632), (215, 632)], [(-215, 606), (215, 606)])]
for l in mx([(140, 640), (156, 692), (190, 722), (250, 736)]): it.append(('linha', l, .025, 'ponto'))
for l in mx([(56, 428), (92, 428), (92, 462), (56, 462)]): it += [('poli', l, 'creme'), ('linha', l+l[:1], .02, 'preto')]
painel('frente', (X(-290), X(290), pz(780), pz(296)), 'vinho', it, vale=lambda n, p: n[1] < -.30)
abre('Roupa'); CT = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]; C7 = [0, 3, 6, 10, 13, 16, 20]
to = [anel('tronco', t, CT, d, (0, u, 0)) for t, d, u in ((299, 7, 0), (312, 10, -4), (336, 13, -9), (368, 13, 0), (400, 12, 0), (446, 13, 0), (508, 12, 0), (560, 11, 0), (596, 12, 0), (602, 16, 0), (630, 16, 0), (634, 10, 0), (696, 7, 0), (754, -9, 14))]
malha(to, lambda b, k: 'jeans' if b >= 7 or b == 5 and 4 <= k <= 7 or b == 6 else 'vinho', painel='frente')
for i in range(-12, 0): A_['C'][i] = (A_['C'][i][0], A_['C'][i-12][1], A_['C'][i][2])      # a barra do quadril segue o tom da faixa de cima
for l in range(2):
    A8 = [0, 3, 5, 8, 10, 13, 15, 18]; p_ = f'braco{l}'; sg = 1 if l == 0 else -1
    ma = [anel(p_, t, A8, d, (sg*dx, 0, 0)) for t, d, dx in ((112, 10, -16), (150, 18, 0), (235, 21, 0), (322, 22, 0), (400, 38, 0), (455, 40, 0), (486, 8, 0), (490, 12, 0), (524, 12, 0))]; malha(ma, ['vinho']*6+['coral2', 'coral']); face(copia(ma[-1]), 'preto', ('v', (sg, 0, 0))); face(copia(ma[0]), 'vinho', ('v', (-sg, 0, 0)))
    pe = [anel(f'perna{l}', t, C7, d) for t, d in ((757, 1), (795, 10), (930, 14), (1010, 12), (1118, 20), (1235, 30), (1300, 32), (1326, 3))]; malha(pe, 'jeans')
    bo = bota(l, [(0, 1.18, -.12, 1.08), (34, 1.18, -.12, 1.08), (34, 1.06, -.06, 1.02), (72, 1.04, -.05, .98), (104, 1.0, -.02, .74), (128, 1.0, .0, .60), (132, 1.14, -.12, .66), (160, 1.18, -.14, .68), (162, 1.24, -.18, .72), (196, 1.24, -.18, .72)], ['creme2', 'creme2', 'creme', 'creme', 'creme', 'creme', 'creme', 'creme2', 'creme'], 'creme2'); face(copia(bo[-1]), 'preto', ('v', (0, 0, 1)))
    # alca da jardineira: sobe pela frente, passa o ombro e desce atras
    cf, cb_ = ([3, 5], [13, 11]) if l == 0 else ([29, 27], [19, 21]); al = [anel('tronco', t, c, d, (0, u, 0)) for t, c, d, u in ((450, cf, 20, 0), (400, cf, 20, 0), (368, cf, 20, 0), (336, cf, 20, -9), (312, cf, 16, -11), (312, cb_, 16, -11), (336, cb_, 20, -9), (368, cb_, 20, 0), (400, cb_, 20, 0), (446, cb_, 20, 0), (508, cb_, 19, 0))]; malha(al, 'jeans', volta=False, dentro_=EX(420), tom=1)
n0 = len(A_['V']); toro(300, 0, 96, 74, 72, 25, 32, [30*k for k in range(12)], 5, 'coral', 12, osso(chest=1), tom=lambda b, k: [0, 1, 2, 1, 0][k])
for i in range(n0, len(A_['V'])):
    if abs(A_['V'][i][0]) < .05 and A_['V'][i][1] < 0: A_['V'][i][2] -= .12       # decote em V
fc = medida(384)[3]; ca = [] # capuz caido: um pano cheio que contorna as costas e termina em U
for r_, y0, y1, b0, z_ in ((108, 288, 288, -84, .0), (134, 314, 330, fc-44, .55), (128, 338, 396, fc-46, .55), (108, 352, 440, fc-16, .60)):
    ca.append(livre_([pc_(r_*math.sin(t), y0+(y1-y0)*max(0, math.cos(t))**1.2, b0*(math.cos(t)*(1-z_)+z_*math.sqrt(max(0, math.cos(t)))) if abs(t) < 1.5 else 0) for t in [math.radians(-90+22.5*k) for k in range(9)]], osso(chest=1)))
malha(ca, 'coral', volta=False, dentro_=pc_(0, 370, 0), tom=lambda b, k: [0, 0, 1][b])
for sg in (1, -1): fr_ = medida(400)[2]; c_ = [livre_([pc_(sg*36+x, y, f+z) for x, z in ((-4, 0), (4, 0), (0, 6))], osso(chest=1)) for y, f in ((330, 92), (384, fr_+13), (478, medida(482)[2]+15))]; malha(c_, 'coral'); face(copia(c_[-1]), 'coral2', ('v', (0, 0, -1)))
exec(ler('leve/rubi_cabelo.py')); fecha('C8B8CC')
