"""Pintura, olho e movimento da familia do Magnolito (1037 a 1040): pedra roxa em cinco tons chapados por face, com filete claro na quina; diapasao de ouro, anel de menta e olho de menta que o jogo abre e fecha.
A pedra se move em blocos inteiros: nenhuma face dobra. O diapasao tem osso proprio e vibra (vibra())."""
from nectar_vivo import *
PEDRA = [c1(x) for x in ('ac66d4', '8547aa', '6b378f', '4e2674', '3a1b5c')]; NOITE = [c1(x) for x in ('43306e', '362560', '2b1c4d', '24173f', '1f1336')]; GEMA = [c1(x) for x in ('ecc9ff', 'd08cff', 'b45ff5', '9743e0', '7a30c0')]
ME, MEE, OR_, ORE, ORC, ORF = map(c1, ('8ff0c8', '4fb893', 'fdbf2b', 'd98d12', 'ffe88c', 'b56c08'))
MENTA = ((186, 246, 214), (168, 238, 202), (30, 18, 48))
def tom(n, L=(-.20, .93, .31)): q = n @ uni(V(*L)); return 0 if q > .80 else 1 if q > .27 else 2 if q > -.02 else 3 if q > -.52 else 4
def dedo_(n, cores, K, fio=1.5):
    """Dedo do punho: o vao entre um e outro e um risco escuro."""
    k = tom(n)
    def f(t): b = np.min(np.stack(t.borda), 0) if len(t.borda) else np.full(t.u.shape, 9.); t.cor(cores[k]); t.cor(PEDRA[4], b < 2.2 * K); return t.img
    return f
def face_(n, cores, K, fio=1.5):
    """Uma cor por face e o filete claro na quina das faces que olham para cima."""
    k = tom(n)
    def f(t): t.cor(cores[k]); t.cor(cores[max(k - 1, 0)], (np.min(np.stack(t.borda), 0) < fio * K) & (k < 4)); return t.img
    return f
def pedras(m, A, onde, cores={}, dens=.8, fio=1.5):
    """Leva as pedras do volume para o mon. onde[tag] = osso; cores[tag] = paleta ou f(indice da face) -> paleta."""
    for tag, L, par in A.R:
        for i, X, n in L: c = cores.get(tag, PEDRA); c = c(i) if callable(c) else c; m.placa(onde[tag], X, (dedo_ if tag == 'dedo' else face_)(n, c, A.U, fio), olha=tuple(n), par=par, dens=dens, livre=not par)
def barra_(cores, brilho=()):
    """Barra chanfrada: cores = um tom por lado da secao; brilho = faixas claras (v0, v1) na face da frente."""
    def f(t):
        k = np.clip((t.u * 8).astype(int), 0, 7)
        for i, c in enumerate(cores): t.cor(c, k == i)
        for a, b in brilho: t.cor(ORC, (abs(k - 3.5) == 3.5) & (t.v > a) & (t.v < b))
        return t.img
    return f
ouro_f = barra_((OR_, ORC, ORE, ORE, ORE, ORE, OR_, ORC), ((.12, .19), (.80, .90))); ouro_c = barra_((OR_, ORC, ORE, ORE, ORE, ORE, ORE, ORC)); viga_ = barra_((PEDRA[1], PEDRA[0], PEDRA[0], PEDRA[1], PEDRA[2], PEDRA[4], PEDRA[4], PEDRA[2]))
menta_ = liso(ME, MEE, -.35); esfera_ = lambda t: (t.cor(PEDRA[2]), t.cor(PEDRA[3], t.n[..., 1] < .05), t.cor(PEDRA[4], t.n[..., 1] < -.55), t.cor(PEDRA[0], t.n @ uni(V(-.35, .72, .60)) > .955), t.img)[-1]
def olho_r(m, A, nome, osso, P, n, L, H, giro=0, **k): return olho_p(m, nome, osso, V(*A.p(*P)), uni(V(n[0], -n[1], n[2])), L * A.U, H * A.U, giro, cor='a9f0cc', volta='2b1c4d', iris=MENTA, brilho=False, **k)
def caras_r(brabo=0., abre=2.3, pup=.34): return caras_p(brabo, abre, pup, -.45)
class Rocha(Caranguejo):
    """Quadrupede de pedra. pn[k] = (quadril, [segmentos], pe, [quanto desliza]): os segmentos se afastam por igual quando o braco estica, presos pelo magnetismo."""
    def pe(s, k, x=0, y=0, z=0, g=0): return {'@' + k: (x, y, z, g, 1)}
    def estica(s, k, seg, fr):
        for l in ('_E', '_D'): s.pn[k + l] = ('coxa' + k + l, [x + l for x in seg], 'pe' + k + l, fr)
def FK(x=0, y=0, z=0): return {'fork': (x, y, z)}
def vibra(t, a=0., b=1., n=9, forca=2.2):
    """Zumbido do diapasao entre a e b: balanco curto que morre."""
    q = np.clip((t - a) / (b - a), 0, 1); return FK(0, 0, forca * np.sin(2 * np.pi * n * q) * np.sin(np.pi * q) ** .5 * (1 - .6 * q))
