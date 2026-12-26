"""Familia do Azulim (046, 048, 049, 050) com rosto vivo: cores chapadas, cabeca de garca com bico que abre e olho em folha para quem nao tem branco.
Uso: prepara(nome) antes de tudo; corpo(numero_nome, trocas) executa o script original com as cores novas; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); DEX = os.path.join(AQUI, 'dex'); sys.path[:0] = [AQUI, DEX]
import refina, rosto_vivo as rv
refina.liga('047_azulim', sem=('olho', 'cor'))
from lowpoly import Mascote, V, rampa, uni
rv.avesso(Mascote)
import azulao
from voo import *
from feras import *
def dois(r, sombra, cor): r[:] = [rampa(sombra)[0] if i < len(r) / 2 - .5 else rampa(cor)[0] for i in range(len(r))]; return r      # uma cor e uma sombra, no lugar da rampa
AZ, CRE, OURO, TEAL = dois(azulao.AZ, '1450c4', '1c6cf0'), dois(azulao.CRE, 'e8cdae', 'fdebd3'), dois(azulao.OURO, 'd88c1c', 'fcb82c'), dois(azulao.TEAL, '2c9c90', '4cc4ac'); dois(azulao.CORAL, 'd8604a', 'f48468'); dois(azulao.UNHA, '26263a', '42425a')
azulao.papel, azulao.azul = liso(CRE, .12), liso(AZ, .12); azulao.facetas = lambda r, *a: liso(r, .12)
c1 = lambda h: rampa(h); AZU, AZE, CR, CS, OU, OUE, BOCA, LING, TINTA = map(c1, ('1c6cf0', '1450c4', 'fdebd3', 'e8cdae', 'fcb82c', 'd88c1c', '9c2c34', 'f08c80', '10122a'))
def corpo(nome, trocas=(), **dados):
    src = open(f'{DEX}/{nome}.py', encoding='utf8').read()
    for a, b in trocas: assert src.count(a) == 1, (src.count(a), a[:70]); src = src.replace(a, b)
    base = types.ModuleType(nome[4:] + '_corpo'); base.__file__ = f'{DEX}/{nome}.py'; base.__dict__.update(dados); exec(compile(src, base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 12000; m.atlas = (1024, 1024); return base, m
def anel(z, topo, baixo, larg, meio, n=11, e=.90):
    """Metade +X de uma secao da cabeca, do alto do meio ate embaixo do meio."""
    a = np.linspace(0, np.pi, n); c = np.cos(a); return [(larg * abs(np.sin(x)) ** e, meio + ((topo - meio) if k > 0 else (meio - baixo)) * np.sign(k) * abs(k) ** e, z) for x, k in zip(a, c)]
def bicos(m, o, k, cima, baixo, junta):
    """Bico de cima na cabeca e de baixo no osso queixo. Aneis em (altura, z, meia largura, meia altura), medidos a partir do olho."""
    p = lambda q: (o[0], o[1] + q[0] * k, o[2] + q[1] * k, q[2] * k, q[3] * k); zb = o[2] + (cima[0][1] + .72 * (cima[-1][1] - cima[0][1])) * k
    m.tubo('cabeca', [p(q) for q in cima], lambda t: (t.cor(OU), t.cor(OUE, t.u > .60), t.cor(BOCA, (t.u > .74) & (t.z < zb)), t.img)[-1], 12, (0, 1, 0)); m.osso('queixo', 'cabeca', (o[0], o[1] + junta[0] * k, o[2] + junta[1] * k))
    m.tubo('queixo', [p(q) for q in baixo], lambda t: (t.cor(OUE), t.cor(LING, t.u < .28), t.img)[-1], 12, (0, 1, 0))
def pluma(m, osso, a, b, larg, par=True, curva=.25, cor=None):
    """Pena do penacho com volume: aparece de frente e de lado."""
    a, b = V(*a), V(*b); d = b - a; o = uni(np.cross(np.cross(d, V(0, 0, 1)) if abs(uni(d)[2]) < .95 else V(1, 0, 0), d)); o = o if o[1] > 0 else -o; L = np.linalg.norm(d); c = lambda k: a + d * k + o * L * curva * 4 * k * (1 - k) * .5
    m.tubo(osso, [(*c(k), larg * w, larg * w * .62) for k, w in ((0, .16), (.18, .32), (.40, .50), (.62, .40), (.82, .20))] + [(*c(1), 0, 0)], cor or (lambda t: (t.cor(AZU), t.cor(AZE, t.n[..., 1] < -.35), t.img)[-1]), 10, tuple(o), par, livre=not par)
def crista(m, o, pontas, larg, osso='crista', bol=.022, cor=None):
    bola(m, osso, o, bol, cor or liso(AZU), n=10); [pluma(m, osso, o, b, larg, p) for b, p in pontas]
azulao.crista = crista
def avesso(img):
    """Verso do pano: a mesma pintura, cada cor na propria sombra."""
    s = img.copy()
    for a, b in ((AZU, AZE), (CR, CS), (c1('4cc4ac'), c1('2c9c90')), (OU, OUE)): s[(img == a[0]).all(-1)] = b[0]
    return s
GAR = {}
def garca(m, osso, o, k=1., aberto=0.):
    """Cabeca de garca da ficha: cunha que afina ate o bico, touca azul com bico no meio da testa, faixa creme por cima do olho e penas em ponta atras."""
    GAR.update(o=o, k=k); L = lambda t: (abs(t.x) / k, (t.y - o[1]) / k, (t.z - o[2]) / k)
    def cara(t):
        a, y, z = L(t); t.cor(CR); t.cor(CS, (y < -.030 - .10 * z)); f = np.interp(z, [-.10, -.07, -.045, .02, .07, .10], [-.030, .004, .034, .042, .030, .008]); t.cor(AZU, y > f); t.cor(AZU, (z > .02) & (y > -.004) & (a < .011 + .22 * np.clip(y - .010, 0, 1))); t.cor(AZE, (y > f) & (z < -.070)); return t.img
    m.molde_garca = cara; s = lambda z, *q: [(o[0] + x * k, o[1] + y * k, o[2] + zz * k) for x, y, zz in anel(z, *q)]
    molde(m, osso, [[(o[0], o[1] + .010 * k, o[2] - .092 * k)] * 11, s(-.082, .036, -.014, .024, .010), s(-.055, .056, -.034, .043, .008), s(-.020, .068, -.046, .055, .006), s(.015, .069, -.049, .060, .004), s(.045, .060, -.046, .056, .002), s(.070, .044, -.038, .044, .000), s(.090, .027, -.028, .031, -.002), s(.102, .014, -.018, .018, -.003), [(o[0], o[1] - .003 * k, o[2] + .104 * k)] * 11], cara, 3.2)
    q = lambda *v: tuple(o[i] + v[i] * k for i in range(3))
    for a, b, c, r, cr in (((.020, .040, -.045), (.036, .050, -.095), (.044, .060, -.165), .020, AZU), ((.026, .012, -.045), (.046, .014, -.095), (.056, .018, -.170), .021, CR), ((.024, -.016, -.040), (.042, -.024, -.082), (.050, -.036, -.140), .018, CS)): mecha(m, osso, q(*a), q(*b), q(*c), r * k, lambda t, cr=cr: t.cor(cr).img, n=6)
azulao.garca = garca
def rosto_garca(m, nome, ko=.235, giro=8., x=.036, y=.010, norm=(.92, .7, 1.15), **c):
    o, k = GAR['o'], GAR['k']; bicos(m, o, k, [(.000, .078, .028, .023), (-.002, .110, .021, .018), (-.010, .150, .013, .012), (-.024, .190, .006, .006), (-.034, .212, 0, 0)], [(-.016, .070, .023, .011), (-.018, .105, .017, .010), (-.024, .145, .009, .006), (-.034, .178, 0, 0)], (-.010, .055)); rv.margem(m)
    ol, no = rv.pousa(m, m.molde_garca, x * k, o[1] + y * k, .013 * k); no = uni(no * V(*norm)); med = gira(rv.medidas(nome, ol, no, ko * k, iris=[[96, 232, 214], [28, 170, 164], [8, 84, 96]], longe=4.4), giro); return med
def gira(med, graus, fino=1.):
    g = np.radians(graus); la, al = map(np.array, med['olho'][2:]); la, al = la * np.cos(g) + al * np.sin(g), (al * np.cos(g) - la * np.sin(g)) * fino; med['olho'][2:] = [[round(float(x), 5) for x in v] for v in (la, al)]; return med
def grava(m, arq, pinta, med, caras): return 0 if rv.grava(m, os.path.splitext(os.path.abspath(arq))[0] + '.glb', pinta, med, caras, tudo=True) else 1
