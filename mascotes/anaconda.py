"""A linha da Anaconda do retrato (032 a 034): cores, cabeca de serpente e pele de ovais com vareta."""
from voo import *
VERDE, CR, OURO, VINHO, TINTA = rampa('14281c', '1f3c2a', '294c34', '386448'), rampa('b89c74', 'e4cc9c', 'fcefce', 'fff8e4'), rampa('a8741c', 'e4ac40', 'f8c85c', 'fce08c'), rampa('4c1020', '701c34', '902c48', 'b04860'), rampa('0c1810')
def cabeca(m):
    """Cabeca em losango deitado, desenhada com o centro em (0, .80, .02); use aumenta() para mudar tamanho e lugar."""
    def cara(t):
        a, y, z = abs(t.x), t.y, t.z; t.cor(CR, luz=t.luz * .4 + .50); corte = np.where(a < .12, .828 + .52 * a, .890 - .12 * (a - .12)); t.cor(VERDE, y > np.where(z > -.02, corte, .872), luz=t.luz * .6 + .28)
        d = np.hypot(t.x / .092, (z - .075) / .072); t.cor(OURO, (y > .925) & (abs(d - 1) < .13), luz=.62); t.cor(VERDE, (((a - .142) / .030) ** 2 + ((y - .822) / .025) ** 2 < 1) & (z > -.03), luz=.45)
        olhar(t, (.082, .846, .185), (.46, -.05, .88), .042, .028, (rampa('b87c18'), rampa('fcc848')), bravo=.42, cilio=.5, branco=False, palpebra=.62, pupila=.16, alta=5.); t.cor(TINTA, (z > .1) & (a < .020) & (abs(y - .776 - .35 * a) < .0032), luz=0.); return t.img
    molde(m, 'cabeca', [
        [(0, 1.004, 0)] * 6, [(0, .998, .050), (.045, .998, .035), (.055, .998, .0), (.045, .998, -.040), (.025, .998, -.055), (0, .998, -.060)], [(0, .960, .150), (.085, .960, .118), (.145, .955, .0), (.115, .955, -.090), (.060, .955, -.130), (0, .955, -.145)],
        [(0, .888, .215), (.110, .886, .168), (.225, .876, .010), (.170, .876, -.110), (.090, .876, -.160), (0, .876, -.175)], [(0, .806, .218), (.078, .808, .172), (.145, .806, .020), (.112, .806, -.080), (.060, .806, -.110), (0, .806, -.120)], [(0, .748, .150), (.034, .750, .130), (.050, .752, .020), (.040, .752, -.030), (.020, .752, -.050), (0, .752, -.055)]], cara, 1.6)
def pele(ovais, nos, larg=.085, alto=.17):
    def f(t):
        t.cor(VERDE, luz=t.luz * .6 + .26); t.cor(CR, t.u < .34, luz=t.luz * .3 + .60); t.cor(OURO, (t.u > .32) & (t.u < .42), luz=.62); t.cor(OURO, (t.u > .28) & (t.u < .46) & (abs(((t.s * nos) % 1) - .5) < .06), luz=.85)
        for s0 in ovais: d = np.hypot((t.s - s0) / larg, (t.u - .74) / alto); t.cor(CR, abs(d - .86) < .15, luz=.80)
        return t.img
    return f
v = liso(VINHO, .05)
