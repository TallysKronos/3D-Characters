# Fantasia de pirata com cauda de dinossauro do mar (prancha da pessoa dona do projeto), nos quatro corpos. Corte feminino: casaco cinturado com duas abas longas. Masculino: casaco reto com cinto, dragonas e caudas atras, calca larga, bota de canhao virado
# Variantes: chapeu e mascara (mandibula com dentes)
# ---------- roupa
# ---------- pecas
cores(azul='3E7FC0', azul2='2F66A3', marinho='2B2B5C', creme='FBE8D3', coral='F4675F', camisa='EFF0E4', lilas='7F7CC0', lilas2='5F5C9E', preto='1B1838', onda='4A92CF')
Q = lambda l: [XX(x, y) for x, y in l]; sim = lambda l: [Q([(s_*x, y) for x, y in l]) for s_ in (1, -1)]; LG_ = XX(112, 640)[0] if GRANDE else 112*K_*(1 if FEM else 1.1); ym_ = XX(0, 424)[1]; em_ = XX(1, 424)[0]
it = [('poli', Q([(-48, 290), (48, 290), (38, 500), (36, 640), (-36, 640), (-38, 500)]), 'camisa')]+[('linha', Q([(-37, y), (37, y)]), .055, 'onda') for y in ((492, 540) if FEM else (476, 510, 544))]
it += [('poli', [(x*em_, ym_-(y-424)*em_) for x, y in ((-30, 446), (30, 446), (30, 438), (16, 436), (8, 424), (8, 412), (18, 410), (24, 418), (22, 402), (8, 396), (-6, 400), (-14, 418), (-22, 434), (-30, 438))], 'onda')]
for l in sim([(40, 300), (66, 318), (98, 362), (76, 384), (88, 396), (44, 486)] if FEM else [(40, 300), (70, 318), (92, 352), (74, 372), (80, 384), (40, 560)]): it += [('poli', l, 'marinho'), ('linha', l[1:], .062, 'creme')]
for l in sim([(47, 300), (39, 500), (37, 640)]): it += [('linha', l, .022, 'preto')]
if not FEM: it += [('elipse', *XX(s_*62, y), .05, .05, 'creme') for s_ in (1, -1) for y in (440, 490, 540)]
painel('tronco', (-LG_, LG_, XX(0, 640)[1], XX(0, 300)[1]), 'azul', it, vale=lambda n, p: n[1] < -.42)
abre('Roupa'); CT = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]; C7 = [0, 3, 6, 10, 13, 16, 20]; EX = lambda y: np.array([0, 0, XX(0, y)[1]])
go = [anel('tronco', t, CT, d, (0, -u, 0)) for t, d, u in ((286, 12, 6), (300, 8, 0))]; malha(go, 'marinho'); malha([copia(go[0]), anel('tronco', 296, CT, 2)], 'marinho', dentro_=None, tom=2)
to = [anel('tronco', t, CT, d, (0, -u, 0)) for t, d, u in ((299, 7, 0), (312, 7, 3), (336, 8, 7), (368, 9, 0), (400, 7, 0), (458, 7, 0), (534, 7, 0), (590, 7, 0), (640, 5, 0))]; malha(to, 'azul', painel='tronco')
CS = [4, 7, 10, 13, 16, 19, 22, 25, 28]; sa = [anel('tronco', t, CS, d) for t, d in (((560, 11), (586, 11), (676, 46 if PERS == 'rubi' else 32)) if FEM else ((574, 9), (604, 10), (690, 16), (754, 20)))]; malha(sa, ['azul2', 'azul'] if FEM else ['azul2', 'azul', 'azul'], volta=False, dentro_=EX(630), tri=True); forra([sa[1], sa[-1]], 'azul2', EX(630), False)
if not FEM:                     # cinto com fivela e dragonas
    malha([anel('tronco', t, CT, d) for t, d in ((560, 8), (562, 14), (598, 14), (600, 8))], 'coral', tom=lambda b, k: 1 if b == 2 else 0); yb_, _, fb, _ = MD(580)
    for m_, d_, c_ in ((26, 18, 'creme'), (15, 20, 'coral')): face(livre_([pc_(x, yb_+y, fb+d_) for x, y in ((-m_, -m_*.95), (m_, -m_*.95), (m_, m_*.95), (-m_, m_*.95))], 'tronco'), c_, ('v', (0, -1, 0)), 0 if c_ == 'creme' else 1)
    for l in range(2):
        xa, ya_, fa, ra = AB(142); sg = 1 if l == 0 else -1; wd = perto(pc_(sg*xa, ya_, fa), f'braco{l}'); pino(pc_(sg*(xa-6), ya_-ra-6, fa), ((ra+6)*K_, 30*K_), 13*K_, (0, 0, 1), 'creme', wd, 8); pino(pc_(sg*(xa-6), ya_-ra-10, fa), ((ra-6)*K_, 21*K_), 15*K_, (0, 0, 1), 'coral', wd, 6)
for l in range(2):
    A8 = [0, 3, 5, 8, 10, 13, 15, 18]; p_ = f'braco{l}'; sg = 1 if l == 0 else -1
    ma = [anel(p_, t, A8, d*DB, (sg*dx, 0, 0)) for t, d, dx in ((112, 6, -14), (150, 12, 0), (222, 9, 0), (300, 7, 0), (345, 11, 0), (430, 17, 0), (432, 30, 0), (452, 29, 0), (478, 27, 0), (500, 25, 0)) if not (PERS == 'rubi' and t == 300)]; malha(ma, ['azul']*(len(ma)-5)+['creme', 'azul', 'creme', 'coral']); face(copia(ma[-1]), 'preto', ('v', (sg, 0, 0))); face(copia(ma[0]), 'azul', ('v', (-sg, 0, 0)))
    pe = [anel(f'perna{l}', t, C7, 1+(d-1)*DP) for t, d in (((757, 1), (795, 9), (930, 17), (1010, 28), (1056, 32), (1085, 12), (1096, 3), (1230, 3)) if FEM else ((757, 1), (795, 12), (930, 20), (1056, 26), (1118, 26), (1195, 10), (1300, 2))) if not (PERS == 'rubi' and t == 795)]; malha(pe, 'marinho')
    bo = bota(l, [(0, 1.0, -.06, 1.04), (22, 1.0, -.06, 1.04), (44, 1.02, -.04, 1.02), (74, .98, -.02, .86), (112, .94, .0, .56), (180, 1.0, -.08, .50), (214, 1.08, -.12, .50), (252, 1.14, -.14, .50), (290, 1.22, -.18, .54)] if FEM else [(0, 1.16, -.10, 1.08), (26, 1.16, -.10, 1.08), (48, 1.12, -.06, 1.04), (78, 1.04, -.03, .86), (112, .98, .0, .56), (178, 1.10, -.08, .56), (180, 1.42, -.24, .70), (206, 1.46, -.26, .72), (250, 1.54, -.30, .76)], ['marinho', 'creme', 'azul', 'azul', 'azul', 'creme', 'coral', 'creme'], 'marinho'); face(copia(bo[-1]), 'preto', ('v', (0, 0, 1)))
    # aba comprida do casaco: um pano por lado, com ossos proprios
    nm = 'fita_aba_'+'ed'[l]; pt = []; cx = [3, 6, 9, 12] if FEM and l == 0 else [29, 26, 23, 20] if FEM else [8, 10, 12, 14] if l == 0 else [24, 22, 20, 18]; tp = [A_['V'][i] for i in anel('tronco', 592 if FEM else 748, cx, 5 if FEM else 9)]
    for u, ab, qy in ((0, 0, (0, 0, 0, 0)), (.45, 84, (150, 170, 190, 170)), (1., 158, (330, 420, 520, 400))) if FEM else ((0, 0, (0, 0, 0, 0)), (.45, 26, (90, 96, 102, 96)), (1., 44, (190, 214, 250, 200))): pt.append([p+np.array([p[0], p[1], 0])/np.linalg.norm(p[:2])*ab*K_-np.array([0, 0, dy*K_]) for p, dy in zip(tp, qy)])
    cp = [(np.array(pt[0][1])+pt[0][2])/2, None, None, (np.array(pt[2][1])+pt[2][2])/2]; cp[1] = cp[0]*2/3+cp[3]/3; cp[2] = cp[0]/3+cp[3]*2/3; CADEIA.append(dict(nome=nm, pai='hips', pontos=[[float(v) for v in p] for p in cp])); NB.extend(f'roupa_{nm}_{k}' for k in range(4)); alarga()
    ab_ = [livre_(l_, elo(nm, 'hips', u)) for l_, u in zip(pt, (0, .42, 1.))]; malha(ab_, 'lilas', volta=False, dentro_=EX(800), tom=lambda b, k: int(k == 0), tri=True); forra(ab_, 'lilas2', EX(800), False)
qd = [anel('tronco', t, CT, d, (0, 14*(t == 754), 0)) for t, d in ((640, 4), (696, 8), (754, 9))]; malha(qd, 'marinho')
angs = [24, 45, 66, 90, 114, 135, 156, 204, 225, 246, 270, 294, 315, 336]; h0, f0, b0 = MD(299)[1:]; toro(296, 4, h0+70, f0+53, 59-b0, 31, 36, angs, 5 if PERS == 'rubi' else 6, lambda b, k: 'creme' if b in (2, 3, 6, 9, 10, 13) else 'coral', 8, osso(chest=1), tom=lambda b, k: [0, 1, 2, 1, 0, 0][k] if PERS == 'rubi' else [0, 1, 2, 2, 1, 0][k])
yc, _, _, bc = MD(640); yc -= 640; bc += 73          # a cauda nasce no mesmo ponto das costas em todos os corpos
q, an = cauda('cauda', [(0, y+yc, f+bc) for y, f in ((640, -44), (730, -108), (818, -196), (862, -300), (838, -396), (770, -462))], [62, 66, 54, 40, 22, 0], 6, 'azul', achata=.8)
for i, h in ((1, 44), (2, 44), (3, 36)): d = q[i+1]-q[i-1]; d /= np.linalg.norm(d); nv = np.cross(d, [1., 0, 0]); nv *= -np.sign(nv[1]) if abs(nv[1]) > abs(nv[2]) else np.sign(nv[2]); nv = nv if nv[2] > 0 else -nv; pino(q[i]+nv*(62, 66, 54, 40)[i]*.72*K_, (.17, .36), h*1.5*K_, nv-d*-.35, 'coral', elo('cauda', 'hips', i/5))
if VAR == 'chapeu':
    abre('Touca_Fantasia'); xb, yb_, zb = [1.34, .74, .17], [-.40, -1.16, -1.32], [.66, .86, .94]; xt, yt, zt = [1.96, 1.02, .09], [-.05, -.17, -.07], [1.86, 1.66, 2.78]
    fr = lambda xs, ys, zs: [(-xs[i], ys[i], zs[i]) for i in (0, 1, 2)]+[(xs[i], ys[i], zs[i]) for i in (2, 1, 0)]; vo = lambda xs, ys, zs, yt_: fr(xs, ys, zs)+[(xs[i], yt_[i], zs[i]) for i in (0, 1, 2)]+[(-xs[i], yt_[i], zs[i]) for i in (2, 1, 0)]
    B0, B2 = (np.array(v, float) for v in (vo(xb, yb_, zb, [.45, 1.22, 1.36]), vo(xt, yt, zt, [.05, .17, .07]))); B1 = B0+(B2-B0)*.80; Bm = B0+(B2-B0)*.40; Bm[:, 1] *= 1.12
    if PERS == 'kael': B0[:, 2] -= .10; Bm[:, 2] -= .05          # a aba desce ate a franja dele
    an = [livre_(b, None) for b in (B0, Bm, B1, B2)]; fx = lambda b, k: 'coral' if k in (2, 8) else 'creme' if b == 2 else 'marinho'; malha(an, fx, dentro_=np.array([0, 0, 1.2]))
    t_ = copia(an[-1]); [face([t_[k], t_[k+1], t_[10-k], t_[11-k]], 'coral' if k == 2 else 'marinho', ('v', (0, 0, 1))) for k in range(5)]; malha([copia(an[0]), livre_([(0, .05, 1.0)], None)], 'preto', dentro_=np.array([0, 0, 3.]), tom=1)
    if 'Presilha' in D: pr_ = D['Presilha']; [setattr(v, 'co', v.co+Vector((.02, -.07, -.30))) for v in pr_.data.vertices]
else:
    cores(dente='FFFFFF'); abre('Mascara'); AZ_ = [-84, -60, -38, -17, 0, 17, 38, 60, 84]; pr = lambda a, z, d: livre_([no_rosto(a, z, d)], None)[0]; bz = lambda a: 1 if abs(a) < 75 else .3
    L_ = [[pr(a, -.49+.0024*abs(a), .02) for a in AZ_], [pr(a, -.51+.0024*abs(a), .13*bz(a)) for a in AZ_], [pr(a, -.86+.0050*abs(a), .15*bz(a)) for a in AZ_], [pr(a, -1.08+.0062*abs(a), -.10 if abs(a) < 30 else .02) for a in AZ_]]
    malha(L_, 'azul', volta=False, dentro_=np.array([0, .2, -.75]), tom=lambda b, k: [1, 0, 1][b])
    for a, h in ((14, .15), (46, .20)):
        for sg in (1, -1): pino(no_rosto(sg*a, -.52+.0024*a, .085), (.10, .06), h+.08, (0, 0, 1), 'dente', None, 4)
if PERS == 'rubi': SOBRE = [(240, 62), (262, 118), (292, 152), (322, 152)]; exec(ler('leve/rubi_cabelo.py'))
fecha('C2BCD8')
