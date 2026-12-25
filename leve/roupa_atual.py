# roupa de sempre em versao leve: aneis e colunas escolhidos de cada peca da receita original. Executado por leve/montar.py
roupa = D['Roupa']; P = pos(roupa); assert len(P) == len(g['RV']), (len(P), len(g['RV'])); UVF = {}
for f, u in zip(g['RF'], g['RUV']): UVF.setdefault(tuple(sorted(f)), {v: (a/2048, 1-b/(1536 if MENINO else 1024)) for v, (a, b) in zip(f, u)})
F, U, MX, PRONTAS = [], [], {}, set(); NR_ = np.zeros((len(P), 3)); np.add.at(NR_, np.array([l.vertex_index for l in roupa.data.loops]), np.array([c.vector[:] for c in roupa.data.corner_normals]))
def lado_certo(a, b):           # a peca inteira olha para o mesmo lado: decide a soma das faces, nao cada uma
    v = sum(np.cross(P[f[1]]-P[f[0]], P[f[2]]-P[f[0]])@NR_[f].sum(0) for f in a); PRONTAS.update(range(len(F), len(F)+len(a))); return (a, b) if v >= 0 else ([f[::-1] for f in a], [u[::-1] for u in b])
def peca(L, R, C, gordo=None, pula=None, tampa=False, menos=(), chapado=False):
    n = len(L[0]); cv = lambda r_, c_: (lambda q: [UVF[tuple(sorted(q))][i] for i in q])([L[r_][c_ % n], L[r_][(c_+1) % n], L[r_+1][(c_+1) % n], L[r_+1][c_ % n]])
    a, b = grade(lambda r_, c_: L[r_][c_], R, C, cel=(cv, n), pula=pula); a, b = lado_certo(a, b); F.extend(a); U.extend([[u[0]]*4 for u in b] if chapado else b)
    if gordo: MX.update(engorda(P, [[L[r_][c_] for c_ in C] for r_ in R if r_ not in menos], gordo))
    if tampa: F.append([L[R[-1]][c_] for c_ in C]); U.append([cv(R[-1]-1, c_)[3] for c_ in C])
aneis_ = lambda L, C, n, fixos=None: escolhe([np.array([[P[a[k]] for k in C] for a in L])], n, fixos and [fixos])[0]
pc = lambda n: [L for p, L in g['ANEIS'] if p == n]
def roupa_kaela():
    mt = g['mt']; TC = [0, 3, 5, 8, 11, 13, 16, 19, 21, 24, 27, 29]; Lm = [[mt.get((r_, c_)) for c_ in range(32)] for r_ in range(24)]; TL = aneis_(Lm, [0, 3, 13, 16, 19, 29], 11, [3, 5, 7, 16])
    peca(Lm, TL, TC, pula=lambda a, c_: 3 <= a < 7 and (5 <= c_ < 11 or 21 <= c_ < 27))
    for L in pc('moletom'): oi = [0, 2, 5, 8, 10, 12, 15, 18]; peca(L, aneis_(L, oi, 9), oi, 1.04, menos=(0,))
    L = pc('capuz')[0]; HC = [0, 3, 6, 10, 14, 17, 20, 23, 26, 30, 34, 37]; S = aneis_(L, HC, 6); peca(L, S, HC); print('MOLETOM', TL, 'CAPUZ', S)
    for s in ('esq', 'dir'):
        peca(pc('cordao_'+s)[0], [0, 3, 5, 6, 9], [0, 2, 4], 1.2); L = pc('ilhos_'+s)[0]; F.append([L[2][k] for k in range(0, 8, 2)]); U.append([UVF[tuple(sorted((L[1][0], L[1][1], L[2][1], L[2][0])))][L[2][0]]]*4)
        MX.update({L[2][k]: P[L[0][k]]*[1, 0, 1]+P[L[2][k]]*[0, 1, 0] for k in range(0, 8, 2)}); a, b = pc('bota_'+s); L = a+b[1:]; oi = list(range(0, 24, 3)); peca(L, aneis_(L, oi, 10), oi, 1.03, menos=range(11, 15))
        peca(pc('sola_'+s)[0], [1, 3], [0, 3, 7, 11, 14, 17, 21, 25], 1.06, tampa=True); so = pc('sola_'+s)[0]; F.append([so[1][k] for k in [0, 3, 7, 11, 14, 17, 21, 25][::-1]]); U.append([U[-1][0]]*8); peca(pc('alca_'+s)[0], [0, 3], [0, 1, 2, 3])
    L = pc('short'); peca(L[0], [1, 4], [0, 3, 6, 10, 13, 16, 19, 22, 26, 29])
    for q in (L[1], L[3]): peca(q, [0, 3, 4, 5], [0, 3, 6, 10, 13, 16, 20])
if MENINO: exec(ler('leve/roupa_'+PERS+'.py'))
else: roupa_kaela()
troca(roupa, F, U, mexe=MX, pronto=PRONTAS)

