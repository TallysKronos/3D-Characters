# roupa leve do Bento: aneis e colunas escolhidos de cada peca de bento/roupa.py. Executado por leve/montar.py
exec(ler('leve/roupa_kael.py').split("UVB = (1732")[0]); cor = lambda i: ((1836+(i % 2)*84+41)/2048, 1-(430+(i//2)*84+41)/1536); u_ = len(g['JQ'])-1; UVB = cor(1)
L = pc('camiseta')[0]; TS = {(r, c): L[r][c % 32] for r in range(len(L)) for c in range(24, 42)}; grade_livre(TS, [1, 3, 5, 8, 11, 13, 14, 16], [24, 27, 30, 34, 37, 40]); MX.update({TS[r, c]: P[TS[r, c]]*[.92, .90, 1] for r in (16,) for c in (24, 27, 30, 34, 37, 40)})
JR = [0, 1, 3, 5, 7, 10, 13, 16, 18, u_]; JC = [2, 5, 8, 11, 13, 16, 19, 21, 24, 27, 30]; grade_livre(mt, JR, JC, tira=lambda a, c: 3 <= a < 7 and (5 <= c < 11 or 21 <= c < 27))
for a, b in ((2, 5), (27, 30)): grade_livre(dn, JR, [a, b])
grade_livre(dn, [u_-4, u_], [5, 11, 16, 21, 27]); lados([mt[u_, c] for c in JC], [dn[u_, c] for c in JC])
for c in (2, 30): lados([mt[r, c] for r in JR], [dn[r, c] for r in JR])
for L in [L for L in pc('jaqueta') if len(L) > 10]: peca(L, [0, 1, 4, 6, 8, 12, 14, 18, 20], O8, 1.04, menos=(0,))
L = pc('capuz')[0]; HC = [0, 3, 5, 8, 10, 12]; HR = [0, 3, 7, 12, 16, 20, 25, 29, 32]; peca(L, HR, HC, 1.04, chapado=True); [(F.append([L[r][k] for k in HC]), U.append([cor(1)]*6)) for r in (0, 32)]
L = pc('calca'); peca(L[0], [0, 2, 4], [0, 3, 6, 10, 13, 16, 19, 22, 26, 29])
for q in [q for q in L if len(q) > 6]: peca(q, [0, 1, 4, 8, 11], [0, 3, 6, 10, 13, 16, 20], 1.02, menos=(0,))
_c = {}
for f, n in zip(g['RF'], g['RP']): _c.setdefault(n, []).append(f)
for s in ('esq', 'dir'):
    for n, nt, ny in (('bolso', 7, 4), ('aba', 7, 3)):          # bolsos: caixa de uma face larga dobrada ao meio
        f = _c['calca_%s_%s' % (n, s)]; b = min(min(q) for q in f); G = lambda i, j: b+(i*(nt+1)+j)*2; H = lambda i, j: b+(i*(nt+1)+j)*2+1; J = [0, 3, nt]; k7, k6 = cor(7), cor(6)
        for j, k in zip(J, J[1:]):
            F.append([G(0, j), G(0, k), G(ny, k), G(ny, j)]); U.append([k6]*4); F.append([G(ny, j), G(ny, k), H(ny, k), H(ny, j)]); U.append([k7]*4)
            if n == 'aba': F.append([G(0, j), G(0, k), H(0, k), H(0, j)]); U.append([k7]*4)
        for j in (0, nt): F.append([G(0, j), G(ny, j), H(ny, j), H(0, j)]); U.append([k7]*4)
    L = pc('meia_'+s)[0]; peca(L, [2, 5, 7], T8, 1.05)
    a = pilha(pc('bota_'+s)); peca(a, [0, 1, 3, 5, 6, 7, 8, 10], T8, 1.03, menos=(5, 6, 7, 8, 9, 10), tampa=True); so = pc('sola_'+s)[0]; C = [0, 3, 7, 11, 14, 17, 21, 25]; peca(so, [1, 3], C, 1.05, tampa=True); F.append([so[1][k] for k in C[::-1]]); U.append([cor(9)]*8)
L = pc('bolsa')[0]; C = [0, 2, 5, 9, 12, 14, 16, 19, 23, 26]; peca(L, [1, 3, 6], C); F.append([L[1][k] for k in C[::-1]]); U.append([cor(3)]*len(C))
f = _c['bolsa_aba']; b = min(min(q) for q in f); A = lambda i, j: b+i*15+j; B = lambda i, j: b+135+i*15+j
for i, k in ((0, 2), (2, 4), (4, 7), (7, 8)):
    for j, l in ((0, 1), (1, 7), (7, 13), (13, 14)): F.append([A(i, j), A(i, l), A(k, l), A(k, j)]); U.append([cor(1 if i == 7 or i > 1 and j in (0, 13) else 3)]*4)
bd = [(0, 0), (2, 0), (4, 0), (8, 0), (8, 7), (8, 14), (4, 14), (2, 14), (0, 14)]
for x, y in zip(bd, bd[1:]): F.append([A(*x), B(*x), B(*y), A(*y)]); U.append([cor(1)]*4)
for n, R in (('alca_frente', [0, 6, 12, 19, 26, 32, 39]), ('alca_costas', [0, 7, 14, 21, 25, 29, 33])): peca(pc(n)[0], R, [0, 2, 3, 5], tampa=n == 'alca_costas')
L = pc('alca_fivela')[0]; peca(L, [0, 1, 2], [0, 1, 2, 3])
