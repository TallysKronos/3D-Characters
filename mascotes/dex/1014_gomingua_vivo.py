"""1014 Gomingua, crianca: cabeca de goma presa numa membrana esticada entre duas hastes de madeira com lacos. A boca ja nasce aberta e mostra a lingua. As estrelas sao brilhos pintados. Numero provisorio.
O volume mora em gomingua_corpo.py; cores, olho e pesos da familia em goma_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from goma_vivo import *
import gomingua_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Gomingua', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 474, 0), 0), ('cabeca', 'quadril', (0, 400, 60), 0), ('haste', 'quadril', (118, 330, 80), 1), ('laco', 'haste', (252, 98, 14), 1), ('li1', 'cabeca', (0, 376, 170), 0), ('li2', 'li1', (0, 410, 262), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def cara_(t):
    a, Y, z = P_(A, t); a = abs(a); t.cor(VL); t.cor(VLE, t.n[..., 1] < -.42); t.cor(BR, np.hypot(a / 54, (z - 128) / 44) < 1) if 0 else None; brilho(t, (0, .84), (.42, .12), 1); t.cor(BR, (np.hypot((a - 62) / 8, (Y - 224) / 6) < 1) & (z > 90)); t.cor(CO, (z > 0) & (np.hypot((a - 108) / 19, (Y - 364) / 13) < 1)); t.cor(BC, t.eh('boca')); t.cor(BCE, t.eh('boca') & (z < 182)); return t.img
def tenda_(t):
    """Verde com panos escuros entre as dobras, beira clara e brilhos em estrela."""
    a, Y, z = P_(A, t); a = abs(a); b = t.v; ang = np.degrees(np.arctan2(a - 252, z - 2)); t.cor(VL); onda = .06 * np.sin(4 * np.pi * t.u * 3); esc = (Y > 170) & (Y < 372 + 30 * np.sin(a / 40.)) & (np.hypot(a - 236, (z - 2) * .8) > 24 + .10 * (Y - 170)); esc &= (np.cos(np.radians(ang * 4 + 20)) < .45 - .5 * ((a < 120) & (z < 0))); t.cor(VLE, esc | (t.n[..., 1] < -.2)); beira = (Y > 446) & (Y < 453) & (np.sin(t.u * 9 * np.pi + 1) > -.5); t.cor(VLC, beira)
    zf = t.n[..., 2]; estrela(t, a, Y, (246, 296), 40, zf > .25); estrela(t, a, Y, (238, 280), 40, zf < -.25); estrela(t, z, Y, (-22, 296), 42, (t.n[..., 0] * np.sign(t.x + 1e-9) > .55) & (a > 270)); return t.img
FO = dict(tenda=u1('quadril', tenda_, 1.5), haste=u1('haste', vara_, .8), toco=u1('haste', vara_, .5), laco=u1('laco', laco_, .9), lacon=u1('laco', laco_, .5), lingua=(('li1', 'li2'), (.55,), lambda t: (lingua_(t), t.cor(LRE, (abs((t.u + .5) % 1 - .5) < .014) & (t.v > .1) & (t.v < .5)), t.img)[-1], 1.1))
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(cabeca=(cara_, 1.6)), FO)
def pano(a, Y, z): h = suave_((330 - Y) / 210) * suave_((abs(a) - 90) / 130); c = suave_(1.25 - np.sqrt((a / 175) ** 2 + ((z - 50) / 210) ** 2 + (np.maximum(Y - 290, 0) / 150) ** 2)) * (1 - h); return [h, c]
pesa(m, A, 'quadril', ('quadril', 'haste', 'cabeca'), pano); M = Maquina(m, {}); no = M.no
CB = lambda y=0, z=0, x=0, g=0, r=0: {**D_('cabeca', 0, y, z), 'cabeca': (x, g, r)}; HA = lambda x=0, z=0, y=0: par_('haste', x, y, z); L = lambda a=0, b=0, s=0., y=0: {'li1': (a, y, 0), 'li2': (b, y, 0), **D_('li2', 0, -.2 * s, s)}; LC = lambda z=0, x=0: par_('laco', x, 0, z)
esp = lambda t: {**no, **CB(.010 * S(t), .010 * S(t, 1, .2), 1.5 * S(t, 1, .1), 4 * S(t, 1, .3)), **HA(1.2 * S(t, 1, .15), 1.5 * S(t)), **LC(4 * S(t, 1, -.15)), 'li1': (-2 - 3 * S(t, 1, -.1), 4 * S(t, 1, .1), 0), 'li2': (-4 * S(t, 1, -.2), 4 * S(t), 0)}; Z = esp(0)
def andar(t):                                                              # as hastes servem de muleta: uma avanca, a goma desliza atras
    s = S(t); h = max(0., S(t, 2)); return {'salto': .035 * h, 'quadril': (2 + 3 * S(t, 2, .1), 6 * s, 3 * s), **CB(.025 * h, .05 * S(t, 2, .15), 3, -8 * s, -3 * s), 'haste_E': (11 * s, 0, 3 * h), 'haste_D': (-11 * s, 0, -3 * h), **LC(9 * S(t, 2, -.15)), **L(-8 * h, -10 * S(t, 2, -.1), 0, 6 * s)}
puxa = {'quadril': (-3, 0, 0), **CB(-.015, -.10, -9), **HA(11, 9), **LC(-12), **L(-6, 12, -.05)}; solta = {'pos': (0, 0, .10), 'quadril': (5, 0, 0), **CB(.04, .34, 7), **HA(-13, -6), **LC(18), **L(-34, 6, .20)}      # estilingue: recua a cabeca entre as hastes e dispara
ataque = cena((0, Z), (.30, puxa), (.42, {**puxa, **CB(-.02, -.12, -11), **HA(13, 11)}), (.55, solta, 'bate'), (.63, {**solta, **CB(.03, .26, 5), **HA(-4, 2), **L(-22, 14, .15)}), (.78, {**CB(-.01, -.03, -3), **HA(4, 2), **LC(-6), **L(-4, -6, .02)}), (1, Z))
susto = {'pos': (0, 0, -.08), 'quadril': (-5, 6, 4), **CB(-.03, -.07, -12, -8, 5), **HA(10, -5), **LC(16), **L(-24, -20)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {'pos': (0, 0, -.06), 'quadril': (3, -3, -3), **CB(-.02, .03, 7, 5, -4), **HA(-7, 4), **LC(-10), **L(-2, 4)}), (.66, {'pos': (0, 0, -.02), **CB(.01, 0, -2), **HA(3, 0), **LC(5)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .16 * h, 'quadril': (-3 * h, 0, 5 * S(t)), **CB(.07 * h - .03 * g, .02 * h, -8 * h + 4 * g, 0, 6 * S(t, 1, .1)), **HA(-4 * h, -10 * h + 9 * g), **LC(16 * S(t, 2, -.12)), **L(-26 * h, -14 * h, 0, 12 * S(t, 2, .2))}
fim = {**CB(-.03, .05, 13, 9, 7), 'haste_E': (17, 0, -13), 'haste_D': (-7, 0, 22), **LC(10), **L(-26, 8, .02, 8)}
queda = cena((0, Z), (.12, susto, 'bate'), (.34, {'quadril': (-2, 0, 3), **CB(.03, 0, -6, 0, -3), **HA(-6, -8), **LC(-12), **L(-14, -8)}), (.54, {**fim, **CB(-.045, .06, 16, 9, 8)}, 'cai'), (.66, {**fim, **CB(-.01, .04, 9, 8, 6)}, 'bate'), (.77, fim), (1, fim))
M.faz(dict(espera=2.6, andar=.9, ataque=1.2, dano=.8, vitoria=1.2, queda=1.8), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: firma as hastes, varre as migalhas com a lingua e relaxa a membrana. reacao (migalha distante): tensiona so o lado do alvo e inclina o rosto para medir o alcance
varre = lambda y, s=.05: {**CB(-.025, .05, 8, y * .45), **HA(-2, 5), **L(-10, 2, s, y)}
M.gesto('natural', 84, (8, {**CB(.015, -.02, -4), **HA(3, -4), **LC(6)}), (17, {**CB(-.015, .02, 5), **HA(-3, 6), **LC(-8), **L(-6, 0, .02)}), (30, varre(-26)), (47, varre(24, .07)), (50, varre(27, .07)), (53, varre(27, .06)), (62, {**varre(0, -.03), **CB(-.01, 0, 2)}), (71, {**CB(.022, -.02, -5), **HA(5, -6), **LC(9), **L(-6, -8, -.01)}), (78, {**CB(-.008, .01, 1), **HA(-1.5, 2), **LC(-4)}))
alvo = {**CB(.015, .05, 2, 20, 10), 'haste_E': (-7, 0, 11), **{'laco_E': (0, 0, -12)}, **L(-8, 0, .04, 10)}
M.gesto('reacao', 42, (4, {**CB(.02, -.01, -4, 13), **LC(6)}, 'bate'), (11, {**alvo, 'haste_E': (-4, 0, 7)}), (19, alvo), (25, {**alvo, **CB(.015, .07, 4, 22, -8)}), (33, {**CB(0, .02, 1, 8, 2), 'haste_E': (3, 0, -4), 'laco_E': (0, 0, 8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'gomingua', 64, 318, 50, 32, 17, dx=.012, fecha=8, z1=300)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(.60, 1.1, 1.1), folga=2))
