# roupa leve do Kael: aneis e colunas escolhidos de cada peca de kael/roupa.py. Executado por leve/montar.py
mt, dn = g['mt'], g['dn']; O8 = [0, 2, 5, 8, 10, 12, 15, 18]; T8 = list(range(0, 24, 3)); pilha = lambda L: L[0]+[l[1] for l in L[1:]]
def grade_livre(M, R, C, cor=None, tira=None):         # M[r, c] sem volta; uv da celula original
    cv = lambda r, c: (lambda q: [UVF[tuple(sorted(q))][i] for i in q])((M[r, c], M[r, c+1], M[r+1, c+1], M[r+1, c]))
    f_, u_ = [], []
    for a, b in zip(R, R[1:]):
        for c, d in zip(C, C[1:]):
            if tira and tira(a, c): continue
            f_.append([M[a, c], M[a, d], M[b, d], M[b, c]]); u_.append([cv(a, c)[0], cv(a, d-1)[1], cv(b-1, d-1)[2], cv(b-1, c)[3]])
    f_, u_ = lado_certo(f_, u_); F.extend(f_); U.extend(u_)
def lados(A, B): F.extend([[A[k], A[k+1], B[k+1], B[k]] for k in range(len(A)-1)]); U.extend([[UVB]*4]*(len(A)-1))
UVB = (1732/2048, 1-471/1536); cor = lambda i: ((1690+(i % 4)*84+41)/2048, 1-(430+(i//4)*84+41)/1536); u_ = len(g['JQ'])-1
L = pc('camiseta')[0]; TS = {(r, c): L[r][c % 32] for r in range(len(L)) for c in range(25, 41)}; grade_livre(TS, [1, 3, 6, 9, 11, 13], [25, 28, 32, 36, 39]); MX.update({TS[r, c]: P[TS[r, c]]*[1.03, 1.06, 1] for r in (9, 11, 13) for c in (25, 28, 32, 36, 39)})
JR = [0, 1, 3, 5, 7, 9, 11, 14, u_]; JC = [2, 5, 8, 11, 13, 16, 19, 21, 24, 27, 30]; grade_livre(mt, JR, JC, tira=lambda a, c: 3 <= a < 7 and (5 <= c < 11 or 21 <= c < 27))
for a, b in ((2, 5), (27, 30)): grade_livre(dn, JR, [a, b])
grade_livre(dn, [u_-4, u_], [5, 11, 16, 21, 27]); UVB = cor(0); lados([mt[u_, c] for c in JC], [dn[u_, c] for c in JC]); UVB = cor(1)
for c in (2, 30): lados([mt[r, c] for r in JR], [dn[r, c] for r in JR])
for L in [L for L in pc('jaqueta') if len(L) > 10]: peca(L, aneis_(L, O8, 9, [18, 20, 21]), O8, 1.04, menos=(0,))
G = pilha(pc('gola')[:-1]); grade_livre({(r, c): G[r][c] for r in range(7) for c in range(29)}, [0, 2, 4, 6], [0, 4, 9, 14, 19, 24, 28])
for s in ('esq', 'dir'):
    L = pilha(pc('botao_'+s)); peca(L, [0, 2, 3], [0, 3, 6, 9, 12, 15], 1.05); F.append([L[3][k] for k in range(0, 18, 3)]); U.append([cor(5)]*6)
    L = pilha(pc('fone_'+s)); C = list(range(8)); peca(L, [1, 2, 4], C); L = pilha(pc('cristal_'+s)); peca(L, [0, 1], C); K = [x for x in g['RF'] if len(x) == 4 and L[1][0] in x and L[1][1] in x and not (L[0][0] in x)][0]; topo = [i for i in K if i not in (L[1][0], L[1][1])]; n0 = min(topo); T = [n0+k for k in range(8)]
    for k in range(8): q = [L[1][k], L[1][(k+1) % 8], T[(k+1) % 8], T[k]]; w = UVF[tuple(sorted(q))]; F.append(q); U.append([w[i] for i in q])
    F.append(T); U.append([cor(6)]*8)
    a = pilha(pc('bota_'+s)); peca(a, aneis_(a, T8, 8, [1, 9]), T8, 1.03, menos=range(9, 14)); so = pc('sola_'+s)[0]; C = [0, 3, 7, 11, 14, 17, 21, 25]; peca(so, [1, 3], C, 1.05, tampa=True); F.append([so[1][k] for k in C[::-1]]); U.append([cor(9)]*8)
    L = pc('fita_'+s)[0]; peca(L, [0, 3, 6, 9, 12], [0, 2, 3, 5], tampa=True)
L = pc('fone_arco')[0]; [peca(L, R, [0, 3, 5, 8]) for R in ([0, 7, 15], [28, 36, 43])]
L = pc('calca'); peca(L[0], [2, 3, 5], [0, 3, 6, 10, 13, 16, 19, 22, 26, 29])
for q in (L[1], L[2]): C = [0, 3, 6, 10, 13, 16, 20]; peca(q, [0]+[1+k for k in aneis_(q[1:], C, 11)], C, 1.02, menos=(0,))
