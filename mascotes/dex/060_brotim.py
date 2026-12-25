"""060 Brotim: casulo de folha com capuz, varetas amarradas e patinhas de gancho."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *

LIMA, VERDE, MATO, CREM = rampa('7ca01c', 'a3d42a', 'ccf13b', 'e8ff80'), rampa('2a7a34', '43a849', '6cc850'), rampa('03402a', '057d4d', '1a9a60'), rampa('c4a884', 'e5d0aa', 'fdf1d5', 'fffcf0')
VARA, RUBI, TINTA = rampa('b87820', 'f0a83c', 'fcc868', 'ffe8a8'), rampa('8c1c20', 'd03834', 'f06050'), rampa('100c14'); va, cr, lm, rb = liso(VARA, .10), liso(CREM, .08), liso(LIMA, .14), liso(RUBI, .1)
m = Mascote('Brotim', (512, 512), 2900)
m.osso('corpo', None, (0, .10, 0)); m.osso('broto', 'corpo', (0, .665, .050)); m.osso('folha', 'broto', (.02, .690, .050), True)
for i in range(3): m.osso(f'pata{i + 1}', 'corpo', ((.105, .085, .215), (.215, .100, .060), (.170, .095, -.150))[i], True)
def corpo(t):
    y, z, a = t.y, t.z, abs(t.x); t.cor(LIMA, luz=t.luz * .5 + .30); t.cor(VERDE, (y > .44 + .10 * z) & (z < .02), luz=t.luz * .5 + .28); w = y - .20 - .10 * np.sin(z * 9 + 1.); t.cor(MATO, (w < 0) & (z < .02), luz=t.luz * .5 + .32); t.cor(CREM, (y < .185 + .20 * (z - .05)) & (z > -.16 + .5 * (y - .06)), luz=t.luz * .4 + .46)
    x_, y_, f = t.plano((.295, .300, -.130), (.92, 0, -.40)); f &= t.x > 0; q = np.maximum(abs(x_ * .97 + y_ * .25), abs(-x_ * .25 + y_ * .97)); w = np.where(abs(x_ * .97 + y_ * .25) > abs(-x_ * .25 + y_ * .97), -x_ * .25 + y_ * .97, x_ * .97 + y_ * .25); t.cor(TINTA, f & (q < .072) & (q > .040) & (abs((w / .034 + .5) % 1 - .5) < .14), luz=0.); t.cor(TINTA, f & (q < .057), luz=0.); t.cor(CREM, f & (q < .051), luz=.72); return t.img
m.tubo('corpo', [(0, .672, .030, .040, .040), (0, .630, .010, .140, .140), (0, .540, -.015, .238, .245), (0, .420, -.020, .300, .310), (0, .300, -.020, .312, .325), (0, .190, -.015, .275, .295), (0, .100, -.010, .185, .210), (0, .060, -.005, .080, .100)], corpo, 16, dens=1.7)
# ---- capuz: sai do casulo, avanca em aba sobre a testa e vira para dentro
def capuz(t):
    VB = m.pecas[QC]['v'][2] + .004
    t.cor(LIMA, luz=t.luz * .40 + .42); t.cor(LIMA, (t.y < .40 + .5 * abs(t.x)) & (t.z < .30), luz=t.luz * .4 + .28); t.cor(MATO, t.v > VB, luz=.42 - .2 * (t.v > .75)); return t.img
B0 = [(0, .640, .100), (.130, .600, .080), (.250, .500, .050), (.312, .360, .040), (.292, .230, .070), (.190, .125, .130), (0, .090, .165)]; B1 = [(0, .590, .260), (.120, .555, .230), (.225, .465, .175), (.282, .345, .140), (.262, .230, .155), (.165, .150, .215), (0, .125, .250)]; B2 = [(0, .480, .390), (.090, .470, .365), (.175, .420, .305), (.232, .325, .240), (.212, .232, .235), (.130, .172, .270), (0, .150, .295)]
QC = len(m.pecas); molde(m, 'corpo', [B0, B1, B2, [tuple(V(*p) * V(.90, 1, 1) - V(0, (p[1] - .31) * .10, .10)) for p in B2], [(0, .30, .10)] * 7], capuz, 1.5); m.pecas[-1]['solido'] = True; friso(m, 'corpo', B2, .010, liso(LIMA, .24), True, 5)
def cara(t):
    a, y = abs(t.x), t.y; f = t.z > .2; t.cor(CREM, luz=t.luz * .3 + .56); t.cor(CREM, y > .372 - .6 * a * a, luz=.42); x, w = (a - .092) / .0225, (y - .283) / .037; o = f & ((x * x + w * w < 1) | poli(a, y, [(.092, .318), (.108, .312), (.118, .330), (.112, .296)])); t.cor(TINTA, o, luz=0.)
    t.cor(TINTA, f & (a < .024) & (abs(y - .246 + .012 * np.cos(np.pi * a / .048)) < .0035), luz=0.); return t.img
m.tubo('corpo', [(0, .425, .195, .070, .060), (0, .395, .195, .130, .110), (0, .335, .190, .185, .150), (0, .270, .190, .196, .160), (0, .215, .190, .165, .140), (0, .180, .190, .090, .080)], cara, 14, dens=1.9)
# ---- varetas e nos
T, K, B = (0, .672, .070), (.312, .480, .020), (0, .420, -.345); varal(m, 'corpo', [T, (.115, .632, .090), (.235, .560, .070), K], .0145, va, n=5); varal(m, 'corpo', [K, (.318, .355, .075), (.282, .225, .135)], .0145, va, n=5); varal(m, 'corpo', [K, (.270, .480, -.170), (.150, .450, -.290), B], .0145, va, n=5); varal(m, 'corpo', [(0, .672, .040), (0, .665, -.080), (0, .610, -.200), (0, .520, -.300), B], .0145, va, False, n=5)
bola(m, 'corpo', K, .036, lm, True, 7); bola(m, 'corpo', B, .036, lm, n=7); bola(m, 'broto', (0, .680, .055), .044, lm, n=8)
def fo(t): t.cor(LIMA, luz=.72 - .16 * (t.v > .75)); t.cor(MATO, t.c > .54 + .10 * np.sin(t.r * 6), luz=.50); t.cor(TINTA, (t.beira < .004) & (t.c < .995), luz=.2); return t.img
def fl(t): t.cor(LIMA, luz=.48); t.cor(MATO, t.c < .46 - .10 * np.sin(t.r * 6), luz=.50); t.cor(TINTA, (t.beira < .004) & (t.c < .995), luz=.2); return t.img
lamina(m, 'broto', [(0, .690, .050, .016), (.010, .760, .045, .058), (.026, .840, .030, .086), (.030, .900, .010, .076), (.010, .955, -.010, .040), (-.035, 1.0, -.030, .002)], .012, fo, (0, 0, 1), .016, False)
lamina(m, 'folha', [(.012, .690, .050, .014), (.080, .705, .062, .046), (.150, .755, .066, .064), (.215, .800, .058, .050), (.265, .812, .046, .026), (.318, .800, .030, .002)], .012, fl, (0, .3, 1), .014)
# ---- patinhas de gancho e cauda
for i, p in enumerate(((.105, .090, .215), (.215, .105, .060), (.170, .100, -.150))):
    p = V(*p); d = uni(p * V(1, 0, 1)); m.tubo(f'pata{i + 1}', [(*(p + V(0, .010, 0)), .026, .026), (*(p + d * .022 + V(0, -.030, 0)), .032, .031), (*(p + d * .018 + V(0, -.066, 0)), .025, .024), (*(p - d * .016 + V(0, -.084, 0)), .010, .010)], cr, 7, tuple(d), True)
u = rabiola(m, 'cauda', 'corpo', [(0, .245, -.330, .017), (0, .262, -.420, .017), (0, .245, -.500, .017), (0, .190, -.545, .016), (0, .130, -.540, .015)], liso(rampa('3c8c1c', '6cb81c', '9cd828', 'c8f048'), .08), (0, 1, 3), 6, 1.); bola(m, 'cauda1', (0, .245, -.340), .038, rb, n=7); bola(m, u, (0, .120, -.538), .030, rb, n=7)
lamina(m, u, [(0, .115, -.538, .012), (0, .080, -.530, .050), (0, .040, -.515, .056), (0, .012, -.480, .003)], .012, fo, (0, 0, -1), .012, False)
def vira_(x, z, s, a=0, b=0, f=0, br=0): return {'corpo': (x, 0, 0), 'pos': (0, 0, z - .27 * np.sin(np.radians(x))), 'salto': s, 'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0), 'cauda3': (b, 0, 0), 'broto': (br, 0, 0), **par('folha', 0, 0, f)}      # gira em volta da barriga
def cambalhota(Z):                                                         # as seis poses de dex/pranchas/060_ataque.png
    return cena((0, Z), (.16, vira_(10, -.03, 0, -12, -8, -14, -16)), (.27, vira_(14, -.05, 0, -16, -10, -20, -22)), (.35, vira_(60, .08, .26, 10, 8, 10, -10), 'bate'), (.43, vira_(180, .18, .40, 24, 14, 22, -14), 'reto'), (.51, vira_(300, .28, .20, 20, 12, 10, -10), 'reto'), (.57, vira_(376, .32, 0, 14, 10, -26, 28), 'cai'), (.65, vira_(380, .32, 0, 6, 4, -30, 34)),
                (.75, vira_(352, .24, .10, -58, -34, 14, -12), 'bate'), (.85, vira_(364, .12, 0, -10, -6, -8, 8), 'cai'), (1, {**Z, 'corpo': tuple(np.array(Z['corpo']) + (360, 0, 0))}))
def pulinhos(Z):                                                           # dex/pranchas/060_andar.png: corre com as patinhas, quica a cada passo
    def f(t):
        u = lambda d=0.: 2 * np.pi * (t + d); h = max(0., np.sin(u())); R = vira_(5 - 9 * np.cos(u(.05)), 0, .085 * h, 10 * np.cos(u(-.2)), 10 * np.cos(u(-.3)), 12 * np.cos(u(-.15)), 7 * np.cos(u(-.1)))
        for i in range(3):
            for l, s in (('E', 1), ('D', -1)): k = s * (-1) ** i; R[f'pata{i + 1}_{l}'] = (30 * k * np.cos(u(.1)) + 14 * h, 0, 0)
        return R
    return f
anima_voa(m, 0., golpe='giro', cenas=dict(ataque=cambalhota, andar=pulinhos), tempos=dict(ataque=1.5, andar=.55), mexe={'broto': (4, 0, 3), 'folha': (0, 0, 5)})
if __name__ == '__main__': salva(m, __file__)
