"""GIF das fantasias em movimento: python gif_fantasias.py pasta_dos_quadros (filme.py com passo 2, giros 35,150, prefixo nome_look_variante)"""
import sys, glob; from PIL import Image, ImageDraw
S = sys.argv[1]; N = ('masculino', 'feminino', 'robusto'); V = ('vermelho_capuz', 'pirata_chapeu', 'ave_mascara'); Q = []; L = 170
for c, voltas in (('andar', 2), ('correr', 3), ('rolar', 1), ('pular', 1)):
    F = {(n, v, a): sorted(glob.glob(f'{S}/{n}_{v}_{c}_{a}_[0-9][0-9][0-9].png')) for n in N for v in V for a in (35, 150)}; k = min(map(len, F.values())); assert k, c
    for i in list(range(k))*voltas:
        o = Image.new('RGB', (L*6, L*3+16), (30, 30, 38)); [o.paste(Image.open(F[n, v, a][i]).convert('RGB').resize((L, L)), ((x*2+z)*L, y*L)) for x, n in enumerate(N) for y, v in enumerate(V) for z, a in enumerate((35, 150))]; ImageDraw.Draw(o).text((8, L*3+3), c, fill='white'); Q.append(o)
p = Q[len(Q)//3].quantize(128); Q = [q.quantize(palette=p, dither=0) for q in Q]; Q[0].save('provas/anim_fantasias.gif', save_all=True, append_images=Q[1:], duration=67, loop=0, optimize=True); print(len(Q), 'quadros'); Q[len(Q)*2//3].convert('RGB').save(S+'/amostra.png')
