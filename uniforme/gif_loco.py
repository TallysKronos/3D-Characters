"""GIF em sequencia continua de andar, correr, frear e pular, como no jogo: python gif_loco.py pasta_dos_quadros   (depois do filme.py com passo 1 e giro 60, nos tres corpos) -> provas/anim_locomocao.gif"""
import sys, glob; from PIL import Image, ImageDraw
S = sys.argv[1]; N = ('masculino', 'feminino', 'robusto'); Q = []
SEQ = (('parado_correr', 1), ('correr', 4), ('frear', 1), ('parado_andar', 1), ('andar', 2), ('andar_correr', 1), ('correr', 3), ('correr_andar', 1), ('andar', 1), ('andar_parado', 1), ('pular', 1), ('cair', 1), ('aterrissar', 1))
for c, r in SEQ:
    F = [sorted(glob.glob(f'{S}/{n}_{c}_60_[0-9][0-9][0-9].png')) for n in N]; F = [f if c in ('andar', 'correr', 'cair') else f[:-1] for f in F]
    for i in list(range(min(map(len, F))))*r:
        o = Image.new('RGB', (900, 300)); [o.paste(Image.open(f[i]).convert('RGB'), (300*k, 0)) for k, f in enumerate(F)]; ImageDraw.Draw(o).text((8, 8), c, fill='black'); Q.append(o)
p = Q[len(Q)//3].quantize(96); Q = [q.quantize(palette=p, dither=0) for q in Q]; Q[0].save('provas/anim_locomocao.gif', save_all=True, append_images=Q[1:], duration=[(30, 30, 40)[i % 3] for i in range(len(Q))], loop=0, optimize=True); print(len(Q), 'quadros')
