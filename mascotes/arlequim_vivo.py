"""Pintura da familia do Duplarcano (1083 a 1086): creme, ameixa, vermelho de guizo, ouro e roxo de sombra. O movimento mora em sombra.py."""
from concha_vivo import *
from sombra import Regente, ossos_corda
AM_, AME, AMF, AMC, RG, RGE, SO_, SOE, SOL, RX_, RXE, LU, LUE, CO1, CO1E, NG, NGE = map(c1, ('8a3a5c', '602541', '45182f', 'a2405f', 'f03a4a', 'a81f30', '4d394c', '3d2c3e', 'ffffff', 'a062bc', '74418f', 'ffffff', 'c9c4d2', '96573a', '6b3a26', '32192f', '241026'))
CR_, CRE_ = map(c1, ('ffebcd', 'e0bb8e')); CR2, AM2, RG2, SO2, RX2, NG2, OU2 = (CR_, CRE_), (AM_, AME), (RG, RGE), (SO_, SOE), (RX_, RXE), (NG, NGE), (OR_, ORE_)
creme_a, ameixa_, verm_a, sombra_, luva_, couro_, noite_ = liso(CR_, CRE_, -.38), liso(AM_, AME, -.25), liso(RG, RGE, -.30), liso(SO_, SOE, -.55), liso(LU, LUE, -.30), liso(CO1, CO1E, -.25), liso(NG, NGE, -.45)
def guizo_v(c, r):
    """Guizo vermelho: sombra embaixo e um brilho, pela medida da bola (c, r no desenho)."""
    def f(t): a, Y, z = P_(A_[0], t); x, y, w = (a - c[0]) / r, (Y - c[1]) / r, (z - c[2]) / r; t.cor(RG); t.cor(RGE, y > .30 + .18 * x * x); q = uni(V(-.28, -.62, .74)); t.cor(BRA, np.hypot((x - q[0]) / 1.2, y - q[1]) + 9 * (w < 0) < .23); return t.img
    return f
def pata_c(c, Y0, Y1):
    """Pata creme com sombra embaixo e dois riscos de dedo."""
    def f(t): a, Y, z = P_(A_[0], t); x = abs(a) - c[0]; creme_a(t); t.cor(CRE_, Y > Y1 - (Y1 - Y0) * .30 - x * x * .004); w = c[2] * .30; t.cor(TT, (z > c[1]) & (abs(abs(x) - w - .06 * (Y1 - Y)) < 1.8) & (Y > Y0 + (Y1 - Y0) * .52) & (Y < Y1 - 4)); return t.img
    return f
A_ = [None]      # o volume da vez
