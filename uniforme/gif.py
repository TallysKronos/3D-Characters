"""monta os GIFs das animacoes: python gif.py pasta_dos_quadros   (depois do filme.py com passo 2). Cada GIF: os tres lado a lado, frente em cima e costas embaixo"""
import sys, glob; from PIL import Image, ImageDraw
S = sys.argv[1]; N = ('masculino', 'feminino', 'robusto'); GR = dict(andar_correr=('espera', 'andar', 'correr'), acoes=('captura', 'evolucao', 'dano', 'dano_critico', 'levantar'), movimento=('pular', 'cair', 'aterrissar', 'rolar', 'escalar', 'subir_borda'), carinho=('carinho_baixo', 'carinho_joelho', 'carinho_joelho_alto', 'carinho_medio', 'carinho_alto', 'carinho_gigante'), montado=('montado', 'montado_andar', 'montado_correr'))
VOLTAS = dict(andar=3, correr=5, escalar=2, cair=1, montado_andar=2, montado_correr=3)
for g, cs in GR.items():
    Q = []
    for c in cs:
        F = {(n, a): sorted(glob.glob(f'{S}/{n}_{c}_{a}_[0-9][0-9][0-9].png')) for n in N for a in (35, 150)}; k = min(map(len, F.values()))
        for i in list(range(k))*VOLTAS.get(c, 1):
            o = Image.new('RGB', (780, 536), (30, 30, 38)); [o.paste(Image.open(F[n, a][i]).convert('RGB'), (x*260, y*260)) for x, n in enumerate(N) for y, a in enumerate((35, 150))]; ImageDraw.Draw(o).text((8, 523), c, fill='white'); Q.append(o)
    p = Q[len(Q)//3].quantize(96); Q = [q.quantize(palette=p, dither=0) for q in Q]; Q[0].save(f'provas/anim_{g}.gif', save_all=True, append_images=Q[1:], duration=67, loop=0, optimize=True); print(g, len(Q))
