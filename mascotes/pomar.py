"""Linha do Pomar: cores, folhas, asas, bico e patas das quatro seriemas."""
from corpos import *
PLUMA, FOLHA = rampa('9a8aa0', 'cbbabf', 'eadbd0', 'f7eee4'), rampa('2a5a3e', '3c7a48', '58a052', '7cbc6c')
BROTO, MILHO = rampa('56743a', '86a648', 'b2cf62', 'd2e48a'), rampa('c4975a', 'f0cd84', 'fae2a6')
FRUTA, VINHO = rampa('6a2648', '98345a', 'cf4f74', 'e67c94'), rampa('3e2446', '5c3560', '7a4a76')
BICO, PATA = rampa('242228', '3a373e', '535058', '6c6870'), rampa('a4682f', 'd69644', 'f2b556', 'ffd27e')
CARVAO, PENA, ARDOSIA = rampa('1b191f', '28262c', '34323a'), rampa('1e3450', '2c4a68', '3e6488'), rampa('262a3c', '383e54', '4c546e')
AMORA, ROSADO = (rampa('5a2040'), rampa('d46a94')), rampa('e8909a')

def folha(m, osso, pts, esp, normal, pinta, par=False, n=4, dens=1.):
    """Folha solida: pts (x, y, z, meia largura); esp = espessura em relacao a largura; normal = lado fino."""
    m.tubo(osso, [(*p[:3], p[3], p[3] * esp) for p in pts], pinta, n, normal, par, dens, tampa=False, livre=not par)
def crista(t): t.cor(FOLHA, luz=t.luz + .05); t.cor(MILHO, t.v + .12 * abs((t.u * 4) % 1 - .5) > .66, luz=t.luz + .25); return t.img
def ponta(base, fim, onde): return lambda t: (t.cor(base), t.cor(fim, t.v > onde), t.img)[2]
def graos(t, normal, itens, cor=MILHO):
    """itens: [(centro, giro em graus, meio comprimento, meia largura)]: sementes claras pintadas."""
    for c, g, a, b in itens: x, y, f = t.plano(c, normal); k, s = np.cos(np.radians(g)), np.sin(np.radians(g)); u, v = x * k + y * s, -x * s + y * k; t.cor(cor, f & (abs(v) < b * (1 - (u / a) ** 2)) & (abs(u) < a), luz=.62)
def tufos(m, osso, itens, par=True, r=.045, pinta=None, achata=.55):
    for a, b, *k in itens: m.cone(osso, a, b, k[0] if k else r, pinta or (lambda t: t.cor(PLUMA, luz=t.luz * .8 + .24).img), 4, par, frente=(0, .3, 1), achata=achata, tampa=False, livre=not par)
def bico(m, a, b, c, r):
    m.tubo('cabeca', [(*a, r, r), (*b, r * .75, r * .85), (*c, 0, 0)], lambda t: (t.cor(BICO, luz=t.luz + .1), t.cor(BICO, abs(t.u - .62) < .04, luz=.05), t.img)[2], 6, (0, 1, 0), tampa=False)
def rosto(t, c, normal, rx, ry, giro=.2, bravo=.5, iris=AMORA):
    """Mancha rosada subindo para tras, olho por cima."""
    a, b, f = t.plano(c, normal); k = np.clip((a + rx * 1.1) / (rx * 3.4), 0, 1); t.cor(ROSADO, f & (a > -rx * 1.1) & (a < rx * 2.4) & (abs(b - rx * 1.7 * k ** 1.5) < ry * 1.35 * np.sqrt(np.clip(1 - k, 0, 1)) + .002)); olho(t, c, normal, rx, ry, iris, bravo=bravo, giro=giro)
def pata(m, x, z, y, itens, r, cor=PATA, unha=BICO, corte=.68):
    """Pe de ave. itens: [(dx, dz)] de cada dedo a partir do tornozelo (x, y, z)."""
    for dx, dz in itens:
        a, b = V(x, y * .7, z), V(x + dx, r * .3, z + dz); k = a + (b - a) * corte; k[1] = r * 1.05
        m.tubo('pe', [(*a, r * 1.1, r * 1.1), (*k, r, r)], liso(cor), 4, (0, 1, 0), True, tampa=False); m.tubo('pe', [(*(k + (a - k) * .1), r * 1.02, r * 1.02), (*b, 0, 0)], liso(unha, .12), 4, (0, 1, 0), True, tampa=False)
