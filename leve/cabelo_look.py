# cabelo de cada personagem conforme o que ela veste na cabeca: as mesmas regras valem para todas as fantasias
CAPUZ, CHAPEU, FEM = VAR == 'capuz', VAR == 'chapeu', not MENINO
if PERS == 'kaela':
    if CAPUZ: SOMEM = {'Cabelo_Marinho': {4, 5, 6, 8, 13, 14, 15, 16, 17, 18, 19, 20}}; APERTO = ((0, .20, .20), (1.22, 1.55, 1.22), -.9)
    if CHAPEU: SOMEM = {'Cabelo_Marinho': {3, 4, 5, 18, 19}}; APERTO = ((0, .05, .35), (1.28, 1.28, 1.02), .70)
elif PERS == 'kael':
    if CAPUZ: SOMEM = {'Cabelo_Azul': {0, 1, 2, 3, 4, 12, 13, 14, 15, 16}, 'Cabelo_Raspado': {0, 1, 2, 3, 4, 6, 7, 8, 9, 10}}; APERTO = ((0, .25, .25), (1.22, 1.75, 1.22), .1)
    if CHAPEU: APERTO = ((0, .05, .35), (1.27, 1.30, 1.0), .72)
elif PERS == 'bento':
    if CAPUZ: CACHOS = lambda p: p[1] < -.35 and p[2] < (1.25 if LOOK == 'vermelho' else 1.0) and abs(p[0]) < .80; APERTO = ((0, .2, .25), (1.24, 1.55, 1.22), .1)
    if CHAPEU: CACHOS = lambda p: p[2] < (.98 if p[1] < -.6 and abs(p[0]) < .7 else .82); APERTO = ((0, .05, .35), (1.24, 1.24, 1.0), .55)
elif PERS == 'rubi':            # ficam a franja, a coroa e as temporas da Kaela; o resto vem de rubi_cabelo.py
    SOMEM = {'Cabelo_Marinho': {6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25} | ({4, 5} if CAPUZ else {3, 4, 5} if CHAPEU else set()), 'Cabelo_Menta': set(range(8))}
    for n_ in ('Cabelo_Marinho', 'Cabelo_Menta', 'Casco', 'Touca', 'Forro'):      # cabelo mais cheio que o da Kaela
        if n_ in D and not CAPUZ: Q_ = pos(D[n_]); c_ = np.array([0, .1, .25]); t_ = np.clip((1.15-Q_[:, 2])/1.2, 0, 1); Q_ = c_+(Q_-c_)*np.stack([1.09+.17*t_, 1.05+.08*t_, 1.03+0*t_], 1); D[n_].data.vertices.foreach_set('co', Q_.astype('f4').ravel()); D[n_].data.update()
    if CAPUZ: APERTO = ((0, .20, .20), (1.22, 1.55, 1.22), -.9)
    if CHAPEU: APERTO = ((0, .05, .35), (1.28, 1.28, 1.02), .70)
def novo_mat(claro, escuro, nome):      # material liso do corpo (luva, meia) com outra cor
    m = corpo.data.materials[2 if MENINO else 4].copy(); m.name = nome; m['claro'], m['escuro'] = claro, escuro; corpo.data.materials.append(m); return len(corpo.data.materials)-1
