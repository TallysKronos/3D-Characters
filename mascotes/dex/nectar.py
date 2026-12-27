"""Kit da familia da Luarosa (1033 a 1036), fauna do planeta Rosalua: petala gorda em camadas, fita de duas faces que termina em caracol, vidro torneado e chapeu de flor. a = lado, Y para baixo, z para a frente. Medidas em pontos da prancha (1536 x 1024)."""
from orvalho import *
FORMA = ((0, .55, .6), (.22, .84, .9), (.5, 1., 1.), (.74, .97, 1.), (.88, .80, .9), (.96, .52, .66), (.995, .20, .3), (1., .02, .03))
def petala_c(A, tag, C, w, e, fora, par=True, n=10, forma=FORMA):
    """Petala gorda de ponta redonda: C = caminho da raiz a ponta, w = meia largura, e = meia grossura, fora = para onde olha. Na pintura t.u = 0 no meio da face de fora e t.v corre da raiz a ponta."""
    P = entre(C, 48); tronco(A, tag, [(*P[int(round(s * 48))], w * k, e * h) for s, k, h in forma], n, par, 1, tuple(V(*fora)))
def saia(A, tag, perfil, L, c=(0, 0), r=(1., 1.), e=20., n=10, forma=FORMA):
    """Camada de petalas em volta do eixo. perfil = [(raio, Y)]; L = [(graus, meia largura, desce, escala do raio)] com 0 = frente e 180 = costas; as do meio saem com o nome tag + 'm'."""
    for g, w, d, k in L:
        q = np.radians(g); s, z = np.sin(q), np.cos(q); m = min(abs(s), 1) < .01; C = [(s * R * k * r[0], Y + d * i / (len(perfil) - 1), c[1] + z * R * k * r[1]) for i, (R, Y) in enumerate(perfil)]; petala_c(A, tag + 'm' * int(m), C, w, e, (s, -.55, z), not m, n, forma)
def fita(A, tag, L, n=10, liso=3, par=True, quina=.72, z=(0, 0, 1)):
    """Fita gorda de duas faces: L = [(a, Y, z, meia grossura no plano do desenho, meia fundura)]. Na pintura t.u < .5 e a face de fora (roxa) e t.u > .5 a de dentro (rosa); as quinas ficam na frente e atras."""
    C = curva(L, liso); X = C[:, :3]; r = np.maximum(C[:, 3:], .3); t = UN(np.gradient(X, axis=0)); G = []; b0 = V(*z)
    w = np.linspace(0, 2 * np.pi, n + 1)
    for x, d, (hp, hz) in zip(X, t, r): b = uni(b0 - d * (b0 @ d)); o = np.cross(b, d); G.append(x - np.outer(np.sin(w) * hp, o) * 1. + np.outer(np.sign(np.cos(w)) * abs(np.cos(w)) ** quina * hz, b))
    A.em(tag); A.grade(np.array(G), par); return np.array(G)
def bojo(A, tag, c, P, n=24, r2=1.): torno(A, tag, (c[0], 0, c[1]), P, BX, n, False, r2)      # vidro torneado inteiro (sem espelho): P = [(Y, raio)]
def cuia(A, tag, c, r, P, n=32, par=False, onda=None, frente=0.):
    """Tigela oval: P = [(fracao do raio, Y)]; onda(graus) multiplica o raio; frente = quanto o fundo sobe na testa, para nao tapar o rosto."""
    w = np.linspace(0, 2 * np.pi, n + 1); k = np.array([onda(np.degrees(x)) if onda else 1. for x in w]); A.em(tag); A.grade(np.array([np.stack([c[0] + np.sin(w) * r[0] * q * (1 + (k - 1) * min(1, q)), Y - frente * np.exp(-((np.degrees(w) + 180) % 360 - 180) ** 2 / 2600) * np.clip((Y - P[0][1] - 40) / 30, 0, 1), c[1] + np.cos(w) * r[1] * q * (1 + (k - 1) * min(1, q))], 1) for q, Y in P]), par)
def I2(x, P): return I(x, [q[0] for q in P], [q[1] for q in P])
