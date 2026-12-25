# Bento: fantasia de tatu-bola, desenhada no estilo das pranchas do Kael e da Kaela. Variantes: capuz (casco em cintas) e mascara (focinho)
if VAR == 'capuz': CACHOS = lambda p: p[1] < -.35 and p[2] < 1.25; APERTO = ((0, .2, .25), (1.24, 1.75, 1.22), .1)
# ---------- roupa
corpo.data.materials[2]['claro'], corpo.data.materials[2]['escuro'] = '6E4B3C', '523528'; ga = corpo.data.materials[2].copy(); ga.name = 'Malha_Garra'; ga['claro'], ga['escuro'] = 'F8E6C4', 'DCC19A'; corpo.data.materials.append(ga); LUVA = (2, 6)
# ---------- pecas
cores(ocre='E0A046', casca='B56E34', forro='6B3A22', terra='6E4B3C', terra2='573A2F', creme='F8E6C4', verde='3F9C86', branco='FFFDF6', iris='4A6B3A', preto='2B1712', rosa='F0A08C', sola='7A5A4A')
X = lambda x: x*K_; y4, l4, f4, b4 = medida(438); y6, l6, f6, b6 = medida(612); y5, l5, f5, b5 = medida(508)
painel('peito', (X(-l5), X(l5), pz(y5+20), pz(290)), 'ocre', [('poli', [(X(-62), pz(285)), (X(62), pz(285)), (X(52), pz(y5+30)), (X(-52), pz(y5+30))], 'casca'), ('elipse', 0, pz(402), X(34), X(30), 'creme'), ('linha', [(X(-34), pz(402)), (X(34), pz(402))], .03, 'casca'), ('linha', [(X(-28), pz(418)), (X(28), pz(418))], .03, 'casca')])
painel('macacao', (X(-l6-20), X(l6+20), pz(800), pz(440)), 'terra', [('elipse', 0, pz(y6-8), X(l6*.60), X(118), 'creme')]+[('linha', [(X(-l6*.60*w_), pz(y6-8+dy)), (0, pz(y6+dy)), (X(l6*.60*w_), pz(y6-8+dy))], .022, 'ocre') for dy, w_ in ((-52, .86), (0, .97), (52, .86))], vale=lambda n, p: n[1] < -.40)
ZG = C3[:, 2].min(); CXP = abs(np.mean([C3[i][0] for r in RP[0][22:] for i in r if i >= 0])); painel('bota', (-.9, .9, ZG, ZG+1.5), 'ocre', [('poli', [(-.62, ZG+.98), (0, ZG+.62), (.62, ZG+.98), (.5, ZG+.36), (-.5, ZG+.36)], 'creme'), ('linha', [(-.6, ZG+.62), (0, ZG+.5), (.6, ZG+.62)], .03, 'casca')], proj=lambda p: (abs(p[0])-CXP, p[2]), vale=lambda n, p: n[1] < -.35 and ZG+.32 < p[2] < ZG+1.0)
pts_ = []
for s_ in (1, -1):
    m_ = lambda l: [(s_*x, z) for x, z in l]; pts_ += [('elipse', s_*.66, 1.58, .24, .21, 'preto'), ('elipse', s_*.66, 1.57, .19, .16, 'branco'), ('elipse', s_*.63, 1.57, .12, .14, 'iris'), ('elipse', s_*.63, 1.57, .07, .09, 'preto'), ('elipse', s_*.63+.04, 1.62, .03, .035, 'branco'), ('poli', m_([(.36, 1.72), (.70, 1.70), (.98, 1.60), (1.0, 1.9), (.36, 1.9)]), 'ocre'), ('linha', m_([(.42, 1.69), (.68, 1.70), (.94, 1.60)]), .035, 'preto')]
painel('capuz', (-1.8, 1.8, .9, 2.45), 'ocre', pts_+[('poli', [(-.30, 1.30), (.30, 1.30), (.20, 1.70), (0, 1.80), (-.20, 1.70)], 'creme')], vale=lambda n, p: n[1] < -.12 and p[2] > 1.0)
abre('Roupa'); CT = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]; C7 = [0, 3, 6, 10, 13, 16, 20]
su = [anel('tronco', t, CT, d, (0, 14*(t == 754), 0)) for t, d in ((438, 4), (486, 4), (534, 5), (586, 5), (640, 5), (696, 7), (754, 10))]; malha(su, 'terra', painel='macacao')
cb = lambda b, k: 'casca' if 3 <= k <= 8 and b in (2, 4, 6) else 'ocre'            # cintas do casco nas costas
ja = [anel('tronco', t, CT, d, (0, -up, 0)) for t, d, up in ((299, 6, 0), (312, 9, 5), (336, 13, 12), (368, 15, 0), (400, 14, 0), (418, 22, 0), (452, 16, 0), (494, 26, 0))]; malha(ja, cb, painel='peito'); ba = anel('tronco', 488, CT, 6); malha([copia(ja[-1]), ba], 'forro', tom=1)
for l in range(2):
    A8 = [0, 3, 5, 8, 10, 13, 15, 18]; p_ = f'braco{l}'; sg = 1 if l == 0 else -1
    ma = [anel(p_, t, A8, d, (sg*dx, 0, 0)) for t, d, dx in ((112, 12, -16), (140, 22, 0), (190, 24, 0), (222, 9, 0), (228, 10, 0), (262, 26, 0), (308, 22, 0), (334, 8, 0), (341, 9, 0), (380, 32, 0), (435, 28, 0), (476, 6, 0), (482, 13, 0), (512, 12, 0))]; malha(ma, ['ocre', 'ocre', 'ocre', 'preto', 'casca', 'casca', 'casca', 'preto', 'ocre', 'ocre', 'ocre', 'preto', 'verde']); face(copia(ma[-1]), 'forro', ('v', (sg, 0, 0))); face(copia(ma[0]), 'ocre', ('v', (-sg, 0, 0)))
    pe = [anel(f'perna{l}', t, C7, d) for t, d in ((757, 1), (795, 10), (850, 12), (930, 13), (1010, 14), (1056, 6), (1155, 12), (1235, 14), (1310, 4))]; malha(pe, 'terra')
    bo = bota(l, [(0, 1.16, -.10, 1.08), (28, 1.16, -.10, 1.08), (28, 1.04, -.05, 1.02), (66, 1.02, -.05, .98), (92, .94, -.02, .72), (112, .92, .0, .58), (150, 1.00, -.06, .60), (152, 1.20, -.20, .70), (196, 1.20, -.22, .72)], ['sola', 'casca', 'ocre', 'ocre', 'ocre', 'ocre', 'casca', 'verde'], 'terra2', painel='bota'); face(copia(bo[-1]), 'forro', ('v', (0, 0, 1)))
toro(303, 3, 94, 82, 84, 32, 40, 10, 6, 'verde', 9, osso(chest=1), tom=lambda b, k: [0, 1, 2, 2, 1, 0][k])
yb = medida(668)[0]; bb = medida(668)[3]; q, an = cauda('cauda', [(0, yb, bb+8), (0, yb+22, bb-46), (0, yb+26, bb-98), (0, yb+4, bb-146), (0, yb-36, bb-172), (0, yb-74, bb-176)], [40, 36, 31, 25, 18, 0], 6, lambda b, k: 'casca' if b % 2 else 'ocre')
if VAR == 'capuz':
    an = capuz([(1.12, 1.02, 1.50, .18, -1.22, -.72, -.62), (1.42, 1.22, 1.58, .22, -1.40, -.62, -.62), (1.74, 1.88, 1.66, .28, -.60, .00, -.25), (1.64, 1.80, 1.60, .30, -.05, .45, .20), (1.72, 1.84, 1.60, .30, .50, .85, .5), (1.52, 1.66, 1.45, .30, 1.05, 1.20, .85), (1.10, 1.30, 1.15, .30, 1.55, 1.58, 1.2)], ['ocre', 'ocre', 'casca', 'ocre', 'casca', 'ocre', 'casca'], 'forro', (0, 1.80, .35), 'capuz')
    for sg in (1, -1): folha((sg*.60, -.20, 1.80), (sg*.98, -.02, 3.02), .30, (0, -1, .15), 'ocre', None, pos=.55, alto=.05, verso='casca'); folha((sg*.65, -.30, 1.96), (sg*.94, -.15, 2.84), .17, (0, -1, .15), 'rosa', None, pos=.55, alto=.05)
else:
    abre('Mascara'); AZ_ = [-80, -58, -36, -16, 0, 16, 36, 58, 80]; pr = lambda a, z, d: livre_([no_rosto(a, z, d)], None)[0]
    L_ = [[pr(a, -.27-.0014*abs(a), .085 if abs(a) < 70 else .02) for a in AZ_], [pr(a, -.62-.0010*abs(a), (.09 if abs(a) > 20 else .20) if abs(a) < 70 else .02) for a in AZ_], [pr(a, -1.00+.0038*abs(a), .10 if abs(a) < 70 else .02) for a in AZ_], [pr(a, -1.22+.0056*abs(a), -.06 if abs(a) < 30 else .05 if abs(a) < 70 else .02) for a in AZ_]]
    malha(L_, lambda b, k: 'creme' if k in (3, 4) else 'ocre' if b != 1 else 'casca', volta=False, dentro_=np.array([0, .2, -.6]), tom=lambda b, k: [0, 0, 1][b]); pino(no_rosto(0, -.32, .12), (.13, .09), .09, (0, -1, .1), 'preto', None, 6, .06)
fecha('CDB8AE')
