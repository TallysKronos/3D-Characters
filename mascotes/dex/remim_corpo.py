"""Volume do Remim (1063), medido em dex/pranchas/1063_3d.png: a = X - 368, Y da frente, chao 487; perfil: z = 353 - X, Y = Yp - 531."""
from vela import *
A = Argila(.0013, 487); g = A.g
BO = [(318, 35), (328, 34), (340, 31), (352, 27), (363, 21), (373, 13), (380, 6)]
for p_ in ('bola', 'bolad'): bolha(g, p_, 'corpo', (0, 335, 0), 155.5, 152, 159, 10, quad=2.); boca_d(g, p_, BO, 190, 92, 6.5)
A.um.update(bola=1, bolad=-1); A.k.update(bola=.0085, bolad=.0085); TRI = dict(bola=2600, bolad=2601)      # 2601: a mesma malha com outra chave, para o arquivo guardado nao trocar os lados
tronco(A, 'lingua', [(0, 392, 84, 14, 8), (0, 377, 100, 25, 11), (0, 369, 122, 25, 11), (0, 368, 140, 17, 9), (0, 370, 149, 8, 5), (0, 371, 152, .5, .5)], 12, False, 2)
ovo(A, 'esfera', (0, 179, 0), 26, 21, 26, 16, 8); pedra_(A, 'pedra', (0, 0), 15, 91, 172, 63, 12, 6)
R0, R1 = (124, 370, 20), (264, 398, -82); tronco(A, 'remo', [(*(V(*R0) + (V(*R1) - V(*R0)) * t), w, h) for t, w, h in ((0, 10, 12), (.12, 16, 21), (.32, 24, 32), (.56, 29, 39), (.76, 27, 38), (.91, 19, 28), (.98, 9, 13), (1., .4, .4))], 14, True, 2, (0, -1, 0))
if __name__ == '__main__': foto(A, TRI, 1063, .62)
