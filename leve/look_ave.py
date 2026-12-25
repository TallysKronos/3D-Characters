# Fantasia de ave e planta (prancha da pessoa dona do projeto), nos quatro corpos. Corte feminino: saia de petalas e meia alta. Masculino: bombacha com barra de petalas, calca comprida e cinto
# Variantes: capuz (com folhas no alto) e mascara (bico)
# ---------- roupa
if FEM: corpo.data.materials[4]['claro'], corpo.data.materials[4]['escuro'] = '34345C', '26264A'; PERNAS = [([2, 3, 5], 0, 1.0), ([4, 7, 10, 14, 18], 4, 1.05)]
# ---------- pecas
cores(creme='FBEDE0', creme2='E6D2C6', forro='6E5F78', verde='7DB548', verde2='4F8F3C', verde3='3A6E33', rosa='DD6484', rosa2='B94A6C', claro='FBB6C2', marinho='34345C', amarelo='F3BE4A', cinza='6A6780', branco='FFFFFF', folha='98C74E')
if PERS == 'rubi': PAL['claro'] = (PAL['claro'][0], 'FF9678'); PAL['mecha'] = PAL['claro']        # o coral do cabelo dela divide a vaga com o detalhe do laco
RU = PERS == 'rubi'; X = lambda x: x*K_; EX = lambda y: np.array([0, 0, pz(y)]); rd = math.radians; pts_ = []
for s_ in (1, -1): m_ = lambda l: [(s_*x, z) for x, z in l]; pts_ += [('poli', m_([(.36, 1.34), (.94, 1.60), (1.00, 1.42), (.84, 1.27), (.58, 1.24)]), 'cinza'), ('poli', m_([(.56, 1.37), (.84, 1.49), (.84, 1.38), (.70, 1.31)]), 'branco'), ('poli', m_([(.22, 1.40), (.62, 1.72), (1.02, 1.74), (.94, 1.58), (.36, 1.33)]), 'rosa')]
painel('capuz', (-1.5, 1.5, .9, 2.1), 'creme', pts_, vale=lambda n, p: n[1] < -.12 and p[2] > 1.0)
abre('Roupa'); CT = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]; C7 = [0, 3, 6, 10, 13, 16, 20]; xb, cy_, cf_, rb_ = AB(178); dx_, dr_ = xb-178, rb_-31; r4 = AB(470)[3]-18; cy4, cf4 = AB(470)[1:3]
if not GRANDE: cy_, cf_, cy4, cf4 = 344, -2, 344, -2
kx, kf, kb = MD(400)[1]/109, MD(400)[2]/88, MD(400)[3]/-56
to = [anel('tronco', t, CT, d, (0, -u, 0)) for t, d, u in ((299, 5, 0), (336, 6, 6), (368, 7, 0), (400, 6, 0), (458, 7, 0), (534, 8, 0), (574, 6, 0), (578, 11, 0), (618, 11, 0), (640, 4, 0)) if not (RU and t in (368, 534))]; malha(to, ['creme']*(len(to)-4)+['marinho' if FEM else 'rosa']*3)
qd = [anel('tronco', t, CT, d, (0, 14*(t == 754), 0)) for t, d in ((640, 3), (696, 4 if FEM else 12), (754, 2 if FEM else 8))]; malha(qd, 'marinho' if FEM else 'rosa')
for l in range(2):
    A8 = [0, 3, 5, 8, 10, 13, 15, 18]; p_ = f'braco{l}'; sg = 1 if l == 0 else -1
    ma = [anel(p_, t, A8, d, (sg*dx, 0, 0)) for t, d, dx in ((112, 6, -14), (260, 11, 0), (380, 34*DB, 0), (440, 38*DB, 0), (484, 6, 0)) if not (RU and t == 260)]; malha(ma, 'creme'); face(copia(ma[0]), 'creme', ('v', (-sg, 0, 0)))
    wm = perto(pc_(sg*470, cy4, 0), p_)
    for k in range(4 if RU else 5): a = rd(90+(90 if RU else 72)*k); u = lambda r, x: pc_(sg*(x+dx_*.7), cy4-(r+r4)*math.sin(a), (r+r4)*math.cos(a)+cf4); folha(u(20, 476), u(46, 548), 17*K_, u(1, 0)-u(0, 0), 'verde', wm, pos=.5, verso='verde2')
    if FEM: malha([anel(f'perna{l}', t, C7, d) for t, d in ((757, 1), (800, 14 if RU else 6), (868, 16 if RU else 8))], 'marinho')
    else:                       # bombacha ate o joelho, barra de petalas e calca por baixo
        malha([anel(f'perna{l}', t, C7, d*(.75 if GRANDE else 1)) for t, d in ((757, 1), (800, 24), (880, 34), (950, 30), (985, 8))], ['rosa', 'rosa', 'rosa', 'rosa2']); malha([anel(f'perna{l}', t, C7, d) for t, d in ((962, 3), (1118, 4), (1330, 3))], 'marinho')
        for k in range(5): a = rd(36+72*k); yk = -(C3[[i for i in RP[l][7] if i >= 0]][:, 2].mean()+1.05)/K_+254; ck, lk, fk, tk = PB(l, yk); u = lambda e, d_: np.array([ck+(lk+e*K_)*math.sin(a), (fk+tk)/2-((tk-fk)/2+e*K_)*math.cos(a), pz(yk+d_)]); folha(u(8, -20), u(30, 66), (lk+.1)*.62, u(9, 0)-u(0, 0), 'rosa', perto(u(0, 0), f'perna{l}'), pos=.5, alto=.12, verso='rosa2', raiz=.5)
    # capa sobre o braco: folhas deitadas na manga, que descem junto quando o braco baixa
    for a, x0, x1, r0, cr, lg in ((90, 78, 250, 42, 'verde', 62), (38, 84, 236, 42, 'verde', 58), (142, 84, 236, 42, 'verde', 58), (64, 100, 292, 34, 'verde2', 60), (116, 100, 292, 34, 'verde2', 60), (8, 96, 262, 36, 'verde2', 56), (172, 96, 262, 36, 'verde2', 56)):
        a = rd(a); u = lambda r, x: pc_(sg*(x+dx_), cy_-(r+dr_)*math.sin(a), (r+dr_)*math.cos(a)+cf_); folha(u(r0, x0), u(r0+22, x1), (lg+dr_*.9)*K_, u(1, 0)-u(0, 0), cr, lambda p, l=l: perto(p, f'braco{l}'), pos=.5, verso='verde3')
    pp = C3[[i for r in RP[l][20:] for i in r if i >= 0]]; cx = (pp[:, 0].min()+pp[:, 0].max())/2/K_; ke = max(1, *[(PB(l, 254-(C3[:, 2].min()+h_*K_+1.05)/K_)[1]/K_+9)/33 for h_ in (112, 184)]) if GRANDE else 1; kd_ = 1+(ke-1)*.45; ZG = C3[:, 2].min(); sx_ = PB(l, 254-(C3[:, 2].min()+184*K_+1.05)/K_)[0]/K_-cx if GRANDE else 0; no = lambda x, h, f: np.array([(cx+x+(sx_ if h > 100 else 0))*K_, -f*K_, ZG+h*K_]); pw = f'perna{l}'
    sh = []
    for h, w_, f0, f1 in ((0, 33, -46, 40), (30, 34, -46, 52), (112, 29, -42, 24), (184, 33, -46, 26)): kh = kd_ if h < 100 else ke; sh.append(livre_([no(w_*kh*math.sin(t), h, (f0+f1)/2+(f1-f0)/2*kh*math.cos(t)) for t in [2*math.pi*(k+.5)/(7 if RU else 8) for k in range(7 if RU else 8)]], pw))
    malha(sh, 'amarelo'); face(sh[0], 'amarelo', ('v', (0, 0, -1)))
    for dx in (-1, 0, 1):
        tb = [livre_([no(dx*x*kd_+(r*kd_*math.sin(t)), h+r*.95*math.cos(t), f*kd_) for t in [2*math.pi*k/(4 if RU else 5) for k in range(4 if RU else 5)]], pw) for x, h, f, r in ((16, 34, 24, 21), (32, 30, 80, 21), (40, 19, 118, 15))]; malha(tb+[livre_([no(dx*47*kd_, 3, 162*kd_)], pw)], ['amarelo', 'amarelo', 'marinho'], tom=lambda b, k: int(k in (2,)))
    for k in range(5 if RU else 6): a = rd(30+(72 if RU else 60)*k); u = lambda r, h: no(r*ke*math.sin(a), h, -10+r*ke*1.08*math.cos(a)); folha(u(32, 168), u(56, 246), 21*ke*K_, u(1, 0)-u(0, 0), 'verde', perto(no(0, 200, -10), pw), pos=.45, verso='verde2')
    pino(no(sg*41*ke, 172, 0), .15, .30, (0, 0, -1), 'rosa', perto(no(0, 190, -10), pw), 5, .20)
# frente e costas da capa
wt = lambda p: .5*perto(p, 'tronco')+.5*osso(chest=1)
for a, y1, cr, lg, rx in ((22, 520, 'verde2', 46, 1.), (-22, 520, 'verde2', 46, 1.), (180, 530, 'verde2', 58, 1.), (148, 520, 'verde2', 46, 1.), (-148, 520, 'verde2', 46, 1.), (42, 466, 'verde', 50, 1.12), (-42, 466, 'verde', 50, 1.12), (158, 462, 'verde', 50, 1.12), (-158, 462, 'verde', 50, 1.12), (118, 456, 'verde', 44, 1.12), (-118, 456, 'verde', 44, 1.12)):
    s, c = math.sin(rd(a)), math.cos(rd(a)); fz = 1.18*kf if c > 0 else .86*kb; folha(pc_(62*s*rx*kx, 322, 60*c*rx*fz), pc_(112*s*rx*kx, y1, 98*c*rx*fz), lg*1.25*kx*K_, (s, -c, .25), cr, wt, pos=.52, alto=.14, verso='verde3', raiz=.4)
# gola em pontas
NG = 20 if RU else 15; kg = 1+(MD(286)[1]/34-1)*.6 if GRANDE else 1; gi = livre_([pc_(56*kg*math.sin(rd(NG*k)), 276, 52*kg*math.cos(rd(NG*k))) for k in range(360//NG)], osso(chest=1)); go = livre_([pc_((118 if k % 2 else 88)*kg*math.sin(rd(NG*k)), 356 if k % 2 else 322, (98 if k % 2 else 78)*kg*math.cos(rd(NG*k))*(1.05 if abs(k*NG-180) > 90 else .92)) for k in range(360//NG)], osso(chest=1)); malha([gi, go], 'creme', dentro_=pc_(0, 420, 0), tom=lambda b, k: k % 2)
pino(pc_(0, 346, 104*kg), .19, .60, (0, -.1, -1), 'rosa', osso(chest=1), 5, .30)
# saia de petalas
hq, fq, bq = MD(754)[1]+14, MD(754)[2]+(34 if RU else 14), -MD(696)[3]+(60 if RU else 14); y0, w0, ff, bb = medida(612); e0 = 40 if GRANDE else 8; lp = max(1, hq/(w0+70))
if not FEM: malha([anel('tronco', t, CT, d) for t, d in ((590, 5), (592, 16), (626, 16), (628, 5))], 'verde2', tom=lambda b, k: 1 if b == 2 else 0); pino(pc_(0, MD(609)[0], MD(609)[2]+15), .22, .10, (0, -1, 0), 'rosa', osso(hips=1), 6, .02)
for cam, (n, of, y1, cr, r1) in enumerate(((6, 30, 862, 'rosa2', 44), (6, 0, 822, 'rosa', 52)) if FEM else ()):
    for k in range(n):
        a = of+360*k/n; s, c = math.sin(rd(a)), math.cos(rd(a)); u = lambda y, e: pc_((w0+e)*s, y, ((ff if c > 0 else -bb)+e)*c) if y < 700 else pc_(max(w0+e, hq+26*(lp > 1))*s, y, max((ff if c > 0 else -bb)+e, fq if c > 0 else bq)*c); wv = lambda p: .45*osso(hips=1)+.55*perto(p, 'corpo'); folha(u(606, e0+3*cam), u(y1, r1+26), 78*lp*K_, (s, -c, .2), cr, wv, pos=.6, alto=.12, verso='rosa2', raiz=.62)
yl = MD(612)[0]-612; bl = min(0, MD(700)[3]+84) if GRANDE else 0
q, an = cauda('fita_laco', [(0, y+yl, f+bl) for y, f in ((604, -62), (700, -124), (800, -150), (890, -160), (990 if FEM else 940, -158))], [10, 32, 42, 40, 0], 4, 'rosa', achata=.18, tom=0); pino(pc_(0, 604+yl, -70+bl), .16, .12, (0, 1, 0), 'rosa', osso(hips=1), 6, .10)
folha(q[2]+[0, .17, -.1], q[3]+[0, .17, -.62], .22, (0, 1, 0), 'claro', elo('fita_laco', 'hips', .7), pos=.5, alto=.05)
if VAR == 'capuz':
    an = capuz([(1.02, .98, 1.44, .16, -1.18, -.70, -.62), (1.26, 1.14, 1.68, .18, -1.32, -.60, -.66), (1.46, 1.62, 1.76, .22, -.62, .00, -.25), (1.52, 1.72, 1.76, .24, .35, .62, .40), (1.10, 1.30, 1.60, .24, 1.22, 1.28, .95)], 'creme', 'forro', (0, 1.58, .30), 'capuz')
    for sg in (1, -1):
        for b, p in (((1.40, .10, .35), (1.98, .55, -.35)), ((1.36, .25, -.25), (1.80, .60, -1.05)), ((1.05, .95, .15), (1.42, 1.62, -.55)), ((.55, 1.25, -.35), (.62, 1.75, -1.15))): folha((sg*b[0], b[1], b[2]), (sg*p[0], p[1], p[2]), .42, (sg*b[0], b[1], .5), 'creme', None, pos=.3, verso='creme2')
    folha((0, .05, 1.88), (1.15, .30, 3.35), .30, (.55, -.8, 0), 'folha', None, pos=.6, alto=.3, verso='verde'); folha((.08, .10, 1.88), (1.55, .20, 2.55), .24, (.3, -.8, .5), 'folha', None, pos=.6, alto=.3, verso='verde')
else:
    abre('Mascara'); AZ_ = [-62, -38, -16, 0, 16, 38, 62]; pr = lambda a, z, d: livre_([no_rosto(a, z, d)], None)[0]
    L_ = [[pr(a, -.24-.0022*abs(a), .03+(.05 if a == 0 else 0)) for a in AZ_], [pr(a, -.50-.0016*abs(a), .06+(.26 if a == 0 else .05 if abs(a) < 20 else 0)) for a in AZ_], [pr(a, -.78+.0010*abs(a), .05) if a else livre_([no_rosto(0, -.80, .30)-[0, 0, .14]], None)[0] for a in AZ_], [pr(a, -.92+.0040*abs(a), .0) for a in AZ_]]
    malha(L_, 'cinza', volta=False, dentro_=np.array([0, .2, -.6]), tom=lambda b, k: 2 if b == 2 else int(k in (0, 1, 5, 4) and k % 2 == 1))
    for sg in (1, -1):
        for z0, x1, z1 in ((-.42, 1.38, -.16), (-.52, 1.44, -.42), (-.60, 1.32, -.66)): b = no_rosto(sg*56, z0, .05); folha(b, (sg*x1, b[1]+.42, z1), .11, (sg*.6, -.8, .1), 'creme', None, pos=.5, verso='creme2')
if PERS == 'rubi': SOBRE = [(262, 84), (292, 108), (322, 132), (352, 158), (382, 166)]; exec(ler('leve/rubi_cabelo.py'))
fecha('C9BCD0')
