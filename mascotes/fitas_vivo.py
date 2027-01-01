"""Pintura da familia do Velarco (1087 a 1090): verde-agua, vermelho e creme em fitas de ponta em forquilha. O movimento mora em abraco.py."""
from arlequim_vivo import *
from abraco import Fiteiro, Dragao, Guardiao, Rolinho, ossos_fita
from fita import veste, pisada
from seda import em
TA, TAE, TJ, TJE, TV, TVE, TVL, VB, VBE, VJ, VJE, VV, VVE, CB1, CB1E, CJ1, CJ1E, CV1, CV1E, CZ, CZE = map(c1, ('4bd2b9', '1d8a83', '30bfad', '128080', '0b6a66', '05484c', '2fae9e', 'ff6673', 'd8455a', 'fb4d5e', 'bd2c49', 'f4204a', 'b30b34', 'ffefca', 'd9bf98', 'ffe9be', 'd2b08d', 'fdecce', 'd3b78f', '8a8a90', '5f6068'))
TA2, TJ2, TV2, VB2, VJ2, VV2, CB2, CJ2, CV2 = (TA, TAE), (TJ, TJE), (TV, TVE), (VB, VBE), (VJ, VJE), (VV, VVE), (CB1, CB1E), (CJ1, CJ1E), (CV1, CV1E)
AMF = ((255, 226, 84), (246, 178, 22), (112, 58, 8))
def tom(c, k=.45):
    def f(t): duo(t, t.v > -1, c, t.n @ SD > k); return t.img
    return f
def pano_(A, tag, C, P, v1, h, picos=1, raiz=None, avesso=None, faixa=None, k=.50):
    """Fita: C = pano, P = ponta vermelha a partir de v1 com `picos` bicos de altura h; raiz = (cor, ate onde, bico); avesso = cor do lado de dentro; faixa = (cor, largura -1..1) de um lado do pano."""
    sg = A.fora[tag]
    def f(t):
        x = np.cos(2 * np.pi * t.u); fora = sg * np.sin(2 * np.pi * t.u) > -.04; b = t.n @ SD > k; duo(t, t.v > -1, C, b); z = 1 - abs(x) if picos == 1 else 1 - abs(((x + 1) / 2 * picos) % 1 - .5) * 2
        if faixa: duo(t, fora & (x * np.sign(faixa[1]) > abs(faixa[1])), faixa[0], b)
        if avesso: duo(t, ~fora, avesso, b)
        if raiz: duo(t, t.v < raiz[1] + raiz[2] * (1 - abs(x)), raiz[0], b)
        duo(t, t.v > v1 - h * z, P, b); return t.img
    return f
def seta_f(C, P, T):
    """Flecha: miolo creme, beira vermelha de um lado e verde do outro."""
    def f(t): q = np.sin(2 * np.pi * t.u); b = t.n @ SD > .5; duo(t, t.v > -1, C, b); duo(t, (q > .30 - .35 * t.v) | (t.v > .72), P, b); duo(t, q < -.62, T, b); return t.img
    return f
def vai_(C, V, de=.18, ate=.80, w=.5):
    """Lamina com um V de outra cor no meio."""
    def f(t): q = abs(np.sin(2 * np.pi * t.u)); b = t.n @ SD > .5; duo(t, t.v > -1, C, b); duo(t, (t.v > de + .22 * (1 - q)) & (t.v < ate) & (q < w), V, b); return t.img
    return f
