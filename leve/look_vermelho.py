# Fantasia vermelha de ferrao (prancha da pessoa dona do projeto), nos quatro corpos. Corte masculino: jaqueta reta, gomos na manga, calca. Feminino: jaqueta curta de aba, manga bufante e sino, saia em ziguezague, bota alta
# Variantes: capuz (com olhos bravos) e mascara (roxa, narizinho rosa)
# ---------- roupa
LUVA = (novo_mat('5B4872', '43355A', 'Malha_Luva'), novo_mat('F5E2BC', 'D9BE98', 'Malha_Garra'))
# ---------- pecas
cores(verm='CB4A55', vesc='9A3644', forro='6A2333', roxo='5B4872', roxo2='4A3A60', creme='F6E3BE', turq='63CFC4', branco='FFFDF6', iris='7A3B35', preto='2A1620', rosa='F2909C', sola='6B5A80')
X = lambda x: x*K_; Q = lambda l: [XX(x, t, 'kael') for x, t in l]; LB = lambda t: XX(1, t, 'kael')[0]/K_       # desenho feito no corpo do Kael
painel('peito', (X(-80*LB(480)), X(80*LB(480)), XX(0, 500, 'kael')[1], XX(0, 296, 'kael')[1]), 'verm', [('poli', Q([(-46, 290), (46, 290), (40, 500), (-40, 500)]), 'vesc'), ('poli', Q([(-42, 338), (0, 420), (42, 338), (0, 376)]), 'creme')])
ye = XX(0, 648 if MENINO else 566, 'kael')[1]; re_ = 56*(LB(640) if GRANDE else 1)
painel('macacao', (X(-110*LB(640)), X(110*LB(640)), XX(0, 754, 'kael')[1]-X(16), XX(0, 440, 'kael')[1]), 'roxo', [('poli', Q([(-30, 500), (0, 540), (30, 500), (0, 518)]), 'creme')]+[('linha', Q([(-110, t), (110, t)]), .02, 'preto') for t in (622, 664)]+[('elipse', 0, ye, X(re_ if MENINO else 40), X(80 if MENINO else 30), 'creme')], vale=lambda n, p: n[1] < -.45)
pts_ = []
for s_ in (1, -1):
    m_ = lambda l: [(s_*x, z) for x, z in l]; pts_ += [('poli', m_([(.30, 1.52), (.92, 1.86), (1.0, 1.62), (.92, 1.40), (.66, 1.30), (.40, 1.36)]), 'preto'), ('poli', m_([(.37, 1.50), (.86, 1.77), (.93, 1.62), (.86, 1.44), (.66, 1.36), (.44, 1.41)]), 'branco'), ('poli', m_([(.52, 1.575), (.74, 1.70), (.78, 1.56), (.73, 1.43), (.60, 1.42), (.53, 1.48)]), 'iris'), ('elipse', s_*.655, 1.53, .05, .075, 'preto')]
painel('capuz', (-1.7, 1.7, .9, 2.45), 'verm', [('poli', [(-.80, 2.26), (0, 1.42), (.80, 2.26), (0, 1.84)], 'creme')]+pts_, vale=lambda n, p: n[1] < -.12 and p[2] > 1.0)
ZG = C3[:, 2].min(); CXP = abs(np.mean([C3[i][0] for r in RP[0][22:] for i in r if i >= 0]))
painel('bota', (-.75, .75, ZG, ZG+1.5), 'verm', [('poli', [(-.42, ZG+1.02), (0, ZG+.42), (.42, ZG+1.02), (0, ZG+.74)], 'creme')], proj=lambda p: (abs(p[0])-CXP, p[2]), vale=lambda n, p: n[1] < -.35 and ZG+.32 < p[2] < ZG+1.15)
abre('Roupa'); CT = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]; C7 = [0, 3, 6, 10, 13, 16, 20]; A8 = [0, 3, 5, 8, 10, 13, 15, 18]
su = [anel('tronco', t, CT, d, (0, 14*(t == 754), 0)) for t, d in ((438, 4), (508, 4), (560, 4), (612, 4), (624, 11), (662, 12), (668, 6), (724, 9), (754, 11))]; malha(su, ['roxo']*3+['roxo2', 'roxo2', 'roxo2', 'roxo', 'roxo'], painel='macacao')
ja = [anel('tronco', t, CT, d, (0, -up, 0)) for t, d, up in (((299, 6, 0), (312, 9, 5), (336, 12, 12), (368, 14, 0), (400, 16, 0), (438, 20, 0), (490, 30, 0)) if MENINO else ((299, 6, 0), (312, 8, 5), (336, 10, 10), (368, 11, 0), (400, 11, 0), (446, 9, 0), (500, 30, 0)))]; malha(ja, 'verm', painel='peito'); ba = anel('tronco', 484, CT, 6); malha([copia(ja[-1]), ba], 'forro', dentro_=None, vira=False, tom=1)
if MENINO: MG = ((112, 14, -16), (135, 26, 0), (190, 30, 0), (222, 14, 0), (228, 15, 0), (262, 36, 0), (308, 32, 0), (334, 14, 0), (341, 16, 0), (380, 50, 0), (435, 46, 0), (476, 11, 0), (482, 18, 0), (512, 17, 0)); MC = ['verm', 'verm', 'verm', 'preto', 'verm', 'verm', 'verm', 'preto', 'verm', 'verm', 'verm', 'preto', 'verm']
else: MG = ((112, 14, -16), (138, 34, 0), (185, 40, 0), (232, 10, 0), (240, 11, 0), (320, 9, 0), (385, 13, 0), (468, 42, 0), (486, 44, 0)); MC = ['verm', 'verm', 'verm', 'preto', 'verm', 'verm', 'verm', 'creme']
for l in range(2):
    p_ = f'braco{l}'; sg = 1 if l == 0 else -1
    ma = [anel(p_, t, A8, d*DB, (sg*dx, 0, 0)) for t, d, dx in MG]; malha(ma, MC); face(copia(ma[-1]), 'forro', ('v', (sg, 0, 0))); face(copia(ma[0]), 'verm', ('v', (-sg, 0, 0)))
    if FEM: malha([anel(p_, t, A8, d) for t, d in ((400, 3), (516, 5))], 'roxo')          # punho da luva dentro da manga sino
    if MENINO: pe = [anel(f'perna{l}', t, C7, 1+(d-1)*DP) for t, d in ((757, 1), (795, 11), (850, 14), (930, 17), (995, 24), (1050, 11), (1130, 21), (1215, 27), (1300, 9))]
    else: pe = [anel(f'perna{l}', t, C7, d) for t, d in ((757, 1), (795, 5), (930, 5), (1030, 5), (1118, 4), (1235, 3)) if not (PERS == 'rubi' and t in (1030, 1118))]
    malha(pe, 'roxo')
    PF = [(0, 1.28, -.10, 1.08), (28, 1.28, -.10, 1.08), (28, 1.12, -.05, 1.02), (62, 1.08, -.05, .98), (100, .98, -.02, .74), (128, .98, .0, .56), (196, 1.12, -.10, .60), (198, 1.30, -.16, .66), (248, 1.30, -.18, .68)] if MENINO else [(0, 1.14, -.08, 1.06), (24, 1.14, -.08, 1.06), (24, 1.04, -.05, 1.02), (62, 1.02, -.04, .96), (104, .94, .0, .66), (134, .92, .0, .52), (300, 1.32, -.24, .56), (302, 1.46, -.32, .62), (338, 1.52, -.36, .66)]
    bo = bota(l, PF, ['sola', 'vesc', 'verm', 'verm', 'verm', 'verm', 'vesc', 'verm' if MENINO else 'creme'], 'roxo2', painel='bota'); face(copia(bo[-1]), 'forro', ('v', (0, 0, 1)))
if FEM:                         # saia: barra em ziguezague com a faixa creme do peito
    sw = lambda p: .5*osso(hips=1)+.5*perto(p, 'corpo'); hq = MD(754)[1]-MD(668)[1]; rx_ = 12 if PERS == 'rubi' else 0; AS = [360*k/(12 if PERS == 'rubi' else 16) for k in range(12 if PERS == 'rubi' else 16)]; zz = lambda k: 16 if k % 2 else -8
    sa = [livre_([vt(a, t, d, ds+(zz(k) if z else 0)) for k, a in enumerate(AS)], sw) for t, d, ds, z in ((606, 9+rx_*.6, 0, 0), (668, 22+hq*.3+rx_, 0, 0), (754, 40+rx_, 26, 1), (754, 46+rx_, 52, 1))]; malha(sa, ['verm', 'verm', 'creme'], dentro_=np.array([0, 0, pz(MD(700)[0])]), tom=lambda b, k: 1 if k % 2 else 0); forra([sa[0], sa[-1]], 'vesc', np.array([0, 0, pz(MD(700)[0])]))
n0, h0, f0, b0 = MD(299); toro(300, 3, h0+24, f0+15, b0*-1+26, 33 if MENINO else 28, 40 if MENINO else 34, 8 if PERS == 'rubi' else 10, 5 if PERS == 'rubi' else 6, 'verm', 9, osso(chest=1), tom=lambda b, k: [0, 1, 2, 2, 1, 0][k])
yc, _, _, bc = MD(640); yc -= 640; bc += 68          # a cauda nasce no mesmo ponto das costas em todos os corpos
q, an = cauda('cauda', [(0, y+yc, f+bc) for y, f in ((650, -52), (655, -100), (640, -150), (590, -186), (530, -188), (486, -160), (470, -128))], [23, 21, 19, 17, 15, 12, 9], 6, 'turq', tom=lambda b, k: b % 2)
w_ = elo('cauda', 'hips', 1.); po = q[-1]; dr = np.array([0, -.9, .1]); up = np.array([0, .1, 1.])
for nv in (up, -up, up*0+[1, 0, 0], up*0-[1, 0, 0]): folha(po-dr*.1, po+dr*.85, .42, nv, 'turq', w_, pos=.18, alto=.3)
if VAR == 'capuz':
    capuz([(1.00, 1.02, 1.45, .18, -1.20, -.72, -.60), (1.30, 1.22, 1.52, .22, -1.36, -.62, -.62), (1.62, 1.92, 1.6, .30, -.55, .02, -.25), (1.72, 2.02, 1.6, .32, .45, .75, .45), (1.25, 1.55, 1.35, .32, 1.42, 1.50, 1.1)], 'verm', 'forro', (0, 1.86, .40), 'capuz')
else:
    abre('Mascara'); AZ_ = [-80, -58, -36, -16, 0, 16, 36, 58, 80]; pr = lambda a, z, d: livre_([no_rosto(a, z, d)], None)[0]
    L_ = [[pr(a, -.27-.0014*abs(a), .085 if abs(a) < 70 else .02) for a in AZ_], [pr(a, -.58-.0010*abs(a), .07 if abs(a) < 70 else .02) for a in AZ_], [pr(a, -1.02+.0044*abs(a), (.12 if MENINO else .15) if abs(a) < 70 else .02) for a in AZ_], [pr(a, -1.13-(0 if MENINO else .05)+.0050*abs(a), (0 if MENINO else .06) if abs(a) < 30 else .05 if abs(a) < 70 else .02) for a in AZ_]]
    malha(L_, 'roxo', volta=False, dentro_=np.array([0, .2, -.6]), tom=lambda b, k: [0, 0, 1][b]); pino(no_rosto(0, -.27, .10), .10, .08, (0, -1, .1), 'rosa', None, 6, .06)
if PERS == 'rubi': SOBRE = [(262, 60), (292, 104), (322, 122), (352, 150)]; exec(ler('leve/rubi_cabelo.py'))
fecha('C4B6CE')
