"""GIF dos tres com capa e chapeu: python gif_capa.py pasta_dos_quadros   (quadros do filme.py com passo 2, giros 35,150, a partir dos GLB de veste.py)"""
import sys, glob; from PIL import Image, ImageDraw
S = sys.argv[1]; Q = []
for c, v in (('espera', 1), ('andar', 3), ('correr', 4), ('captura', 1), ('carinho_joelho', 1)):
    F = {(n, a): sorted(glob.glob(f'{S}/{n}_{c}_{a}_[0-9][0-9][0-9].png')) for n in ('masculino', 'feminino', 'robusto') for a in (35, 150)}; k = min(map(len, F.values()))
    for i in list(range(k))*v: o = Image.new('RGB', (780, 536), (30, 30, 38)); [o.paste(Image.open(f[i]).convert('RGB'), (('masculino', 'feminino', 'robusto').index(n)*260, (a == 150)*260)) for (n, a), f in F.items()]; ImageDraw.Draw(o).text((8, 523), c, fill='white'); Q.append(o)
p = Q[len(Q)//3].quantize(96); Q = [q.quantize(palette=p, dither=0) for q in Q]; Q[0].save('provas/anim_capa.gif', save_all=True, append_images=Q[1:], duration=67, loop=0, optimize=True); print(len(Q))
