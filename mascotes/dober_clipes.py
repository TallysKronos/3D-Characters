"""Os seis movimentos do Dober novo: dobermann leve, trote de mola e bote com as duas patas. Motor: fera.py. Distancias em metros, giros em graus.
`python dober_clipes.py` refaz so os movimentos em segundos, com o corpo guardado pela ultima geracao de dober_vivo.py."""
import os, sys, pickle
import numpy as np
from fera import *
import fera
AQUI = os.path.dirname(os.path.abspath(__file__)); PASTA = os.path.join(AQUI, 'ferramentas', '_saida', 'dober'); GUARDA = os.path.join(PASTA, 'corpo.pkl')
TRO = dict(bE=0, bD=.5, E=.5, D=0); lados = lambda o, v: {o + '_E': v, o + '_D': (v[0], -v[1], -v[2])}
def guarda(m):
    """Congela malha, pesos e textura para ajustar movimento sem refazer o corpo."""
    T = m.textura(); M = m.malha(); d = dict(T=T, M=M, livres=m.livres, J4=m.J4, W4=m.W4, escala=m.escala, rects=m.rects, ossos=list(m.ossos), pecas=[{k: v for k, v in q.items() if k not in ('pinta', 'pele')} for q in m.pecas]); m.textura = lambda: T; m.malha = lambda: tuple(x.copy() for x in M); os.makedirs(PASTA, exist_ok=True); pickle.dump(d, open(GUARDA, 'wb'))
def corpo():
    from lowpoly import Mascote
    d = pickle.load(open(GUARDA, 'rb')); m = Mascote('Dober', (1024, 1024), 16000, min_tri=300); m.ossos, m.pecas, m.livres, m.J4, m.W4, m.escala, m.rects, m.tex = d['ossos'], d['pecas'], d['livres'], d['J4'], d['W4'], d['escala'], d['rects'], d['T']; m.pele = True; m.max_cores = 6000; m.textura = lambda: d['T']; m.malha = lambda: tuple(x.copy() for x in d['M']); return m
def K_(y=0., z=0., x=0., q=(0, 0, 0), ci=(0, 0, 0), lo=(0, 0, 0), pe=(0, 0, 0), pn=(0, 0, 0), cb=(0, 0, 0), ou=0., ca=(0, 0, 0), eE=(0, 0, 0), eD=(0, 0, 0)):
    """y, z, x do corpo; quadril, cintura, lombo, peito, pescoco, cabeca, orelha, cauda. x positivo = nariz para baixo; y positivo = vira para a esquerda dele."""
    return {'pos': (x, y, z), 'quadril': q, 'cintura': ci, 'lombo': lo, 'peito': pe, 'pescoco': pn, 'cabeca': cb, 'cauda': ca, 'cauda2': tuple(.7 * np.array(ca)), 'cauda3': tuple(.5 * np.array(ca)), 'escapula_E': eE, 'escapula_D': eD, **lados('orelha', (ou, 0, 0))}
def anima(m):
    fera.DOBRA.update({'@b': (34, 170), '@': (44, 156)}); fera.LIM.update(quadril=(60, 40, 40), pescoco=(98, 40, 16), cabeca=(68, 40, 20))
    M = Fera(m, est=0., esc=10., piso=('cauda', 'pescoco'), leve=('dedo', 'orelha', 'cauda', 'fita', 'cabeca', 'pescoco'), molas={'orelha': (3.4, .30, 9), 'cauda2': (1.9, .30, 14), 'cauda3': (1.8, .28, 16), 'fita2': (1.7, .24, 22), 'fita3': (1.5, .22, 26)}); L, so = M.L, M.soma; z0_ = (0., 0., 0.)
    CH = dict(bE=(0, -.05), bD=(0, .05), E=(0, .06), D=(0, -.03)); ST = {**M.no, **{'@' + k: (0, 0, v[1] / L, 0, 1) for k, v in CH.items()}}
    # espera: o ar enche o peito, a cabeca vigia de um lado ao outro
    esp = lambda t: so(ST, K_(-.022 + .007 * S(t, 2), .005 * S(t, 1, .1), .009 * S(t, 1, .1), (.4 * S(t, 2, -.03), 0, .5 * S(t, 1, .1)), (0, 0, 0), (-.7 * S(t, 2, -.02), 0, 0), (-1.2 * S(t, 2), 0, 0), (1.5 * S(t, 2, -.10), 4 * S(t, 1, .05), 0), (.8 * S(t, 2, -.16), 4 * S(t, 1, .02), 1.4 * S(t, 1, .1)), 2 * S(t, 2, -.2), (2 * S(t, 2, -.1), 9 * S(t, 1, -.1), 0)))
    Z = esp(0); z0 = {k: v for k, v in Z.items() if k[0] != '@'}
    # trote: diagonais, corpo em mola, cabeca quase parada
    def pT(t):
        P = M.ciclo(t, TRO, 1.10, .34, .52, 0, 24, 30, centro=.0)
        for k in 'ED': a = P['@' + k]; P['@' + k] = (a[0], a[1], a[2] + .16, a[3], 1)
        return P
    cT = M.reage(pT, -.035, (.016, .014), .010, (5., 6.), (2.2, 2.6), (3.5, .10), 1.8)
    andar = lambda t: so(so(so(M.no, pT(t)), K_(0, .02, 0, (1, 0, 0), pe=(1.5, 0, 0), pn=(7, 0, 0), cb=(-6, 0, 0), ca=(-5, 0, 0))), cT(t))
    r0 = lambda q: (0., 0., 0.); f_ = lambda k, dz=0., dx=0.: (dx, CH[k][1] + dz)
    # bote: recolhe nos jarretes, a garupa dispara, as duas patas cravam e a cabeca chega depois; volta em passos curtos
    pf = lambda d: [(13 + d, .02, .38, .10, 36), (15.2 + d, .03, .64, .26, 30), (17.4 + d, .04, .60, .50, -6), (19.6 + d, .02, .30, .66, -26)]; pt = lambda d: [(16 + d, .02, .20, -.30, 52), (19.5 + d, .03, .30, .02, 34)]
    ataque = M.garras(M.preso('ataque', 40, M.cadeia(40, z0, [(0, {}), (5, K_(-.08, -.08, 0, (2, 0, 0), (2, 0, 0), (2, 0, 0), (4, 0, 0), (7, 0, 0), (-6, 0, 0), 10, (-6, 0, 0))), (10, K_(-.20, -.17, 0, (-3, 0, 0), (4, 0, 0), (5, 0, 0), (8, 0, 0), (12, 0, 0), (-12, 0, 0), 18, (-14, 0, 0))),
        (15, K_(.10, .10, 0, (-22, 0, 0), (-4, 0, 0), (-5, 0, 0), (-5, 0, 0), (6, 0, 0), (12, 0, 0), 22, (16, 0, 0))), (18, K_(.12, .30, 0, (-10, 2, 0), (-3, 1, 0), (-3, 1, 0), (-4, 2, 0), (2, -2, 0), (4, 0, 0), 24, (10, 0, 0))), (21.5, K_(-.12, .46, 0, (9, 2, 0), (4, 0, 0), (4, 0, 0), (7, 1, 0), (8, 0, 0), (-8, 0, 0), 16, (-14, 0, 0))), (25, K_(-.17, .42, 0, (3, 0, 0), (4, 0, 0), (4, 0, 0), (7, 0, 0), (13, 0, 0), (0, 0, 0), 4, (-4, 0, 0))), (31, K_(-.07, .22, .01, (1, 0, 0), (1, 0, 0), (1, 0, 0), (3, 0, 0), (4, 0, 0), (-3, 0, 0), 2, (4, 0, 0))), (40, {})]), r0,
        {'bE': [(10.4, 21, f_('bE', .62), 0, pf(0)), (26, 31, f_('bE', .26), 0, .08), (34, 38.6, f_('bE'), 0, .06)], 'bD': [(11, 21.6, f_('bD', .52), 0, pf(.5)), (29, 34.5, f_('bD'), 0, .09)], 'E': [(14.2, 23.2, f_('E', .40), 0, pt(0)), (27.5, 33, f_('E'), 0, .08)], 'D': [(14.6, 24, f_('D', .44), 0, pt(.5)), (31, 36.5, f_('D'), 0, .08)]}, CH), 40, {k: [(0, 0), (12, 0), (18, 1), (22, .6), (27, 0), (40, 0)] for k in ('bE', 'bD')})
    # pancada: entra pela cabeca e desce pela coluna; uma pata de tras abre para segurar
    dano = M.preso('dano', 26, M.cadeia(26, z0, [(0, {}), (2.6, K_(-.05, -.10, -.02, (-3, 2, 2), (-1, 3, 0), (0, 3, 0), (-3, 6, 3), (-16, 10, 5), (-13, 12, 8), 26, (-16, 14, 0))), (8, K_(-.15, -.07, .02, (4, -1, -1), (2, -1, 0), (3, -2, 0), (6, -3, -1), (14, -5, -2), (8, -6, -4), 8, (10, -10, 0))), (15, K_(-.06, -.03, -.01, (1, 0, 0), (1, 0, 0), (1, 0, 0), (3, 0, 0), (5, 3, 0), (-3, 4, 1), 3, (2, 5, 0))), (26, {})], M.PANCADA), r0, {'E': [(3.5, 8, f_('E', -.14, .03), 0, .06), (16, 22, f_('E'), 0, .06)], 'bD': [(6, 10.5, f_('bD', -.08), 0, .05), (18.5, 24, f_('bD'), 0, .06)]}, CH)
    # vitoria: ergue o peito sobre as patas de tras e balanca as da frente, como na folha de movimento
    def vit(t):
        h = lambda d=0.: sv(.5 - .5 * np.cos(2 * np.pi * (t - d))); g = max(0., np.sin(2 * np.pi * (t + .02))) ** 2 * (t < .5) * (t < .25) + 0.; a = sv(t / .16) * sv((.32 - t) / .16); b = sv((t - .72) / .12) * sv((1 - t) / .16); w = S(t, 4) * h()
        P = so(esp(t), K_(-.07 * a - .05 * b + .05 * h(.03), -.12 * h(.02), .012 * w, (-30 * h(), 0, 1.5 * w), (-3 * h(.01), 0, 0), (-4 * h(.02), 0, 0), (-7 * h(.03) + 4 * a, 0, -1.5 * w), (10 * h(.05), 3 * S(t, 2) * h(), 0), (17 * h(.07) - 6 * a, 0, 4 * S(t, 2, .05) * h()), 12 * h(.1), (12 * h(.04), 20 * S(t, 4, -.05), 0)))
        for k, f, d in (('bE', 1., 0.), ('bD', -1., .02)): u = h(d); P = so(P, {'@' + k: (0, (1.06 + .13 * f * S(t, 4)) * u, (.52 + .10 * f * S(t, 4, .06)) * u, 62 * u, 1)})
        return P
    # queda: as patas da frente cedem, o peito encosta, a garupa vem depois e a cabeca pousa entre as patas
    fim = K_(-.585, -.04, .01, (1, 2, 3), (1, 1, 1), (1, 1, 0), (3, 3, 1), (76, 10, 3), (-52, 8, 9), -16, (14, 12, 0)); mais = lambda A, B: {o: tuple(np.array(A[o]) + np.array(B[o])) for o in A}
    base = M.cadeia(60, z0, [(0, {}), (3.5, K_(-.07, -.08, -.02, (-4, 3, 3), (-1, 2, 0), (-1, 2, 0), (-3, 5, 3), (-16, 9, 5), (-12, 10, 6), 26, (-18, 10, 0))), (11, K_(-.26, -.03, .02, (10, 0, -2), (2, 0, 0), (3, 0, 0), (6, 0, 0), (8, -3, 0), (8, -4, 0), 8, (-4, -4, 0))), (18, K_(-.44, -.03, .02, (9, 1, 2), (1, 0, 0), (1, 0, 0), (1, 2, 1), (16, 4, 2), (0, 4, 3), 10, (6, 4, 0))), (24, mais(fim, K_(.0, pn=(-26, 0, 0), cb=(12, 0, 0)))), (28, mais(fim, K_(.012, pn=(-7, 0, 0), cb=(6, 0, 0)))), (33, fim), (42, mais(fim, K_(.004, pe=(-1.2, 0, 0)))), (53, fim), (60, fim)], dict(cabeca=1.4, pescoco=.8))
    dz_ = {'bE': (.03, .44), 'bD': (.03, .50), 'E': (.07, .36), 'D': (.07, .29)}; cai = M.preso('queda', 60, base, r0, {'bE': [(4.5, 11, dz_['bE'], 0, .05)], 'bD': [(6, 13, dz_['bD'], 0, .05)], 'E': [(8, 16, dz_['E'], 0, .05)], 'D': [(9, 17, dz_['D'], 0, .05)]}, CH)
    def queda(t):
        """Deitada, a pata inteira encosta: punho e jarrete descem ate o chao."""
        P = cai(t); q = t * 60
        for k, a, b, g in (('bE', 10, 20, -72), ('bD', 11.5, 21.5, -72), ('E', 6, 17, -88), ('D', 7, 18, -88)): v = P['@' + k]; P['@' + k] = (*v[:3], v[3] + g * sv((q - a) / (b - a)), 1)
        return P
    M.fica = ('queda',); M.anda('andar', .84, 1.10, .52, TRO)
    M.faz(dict(espera=2.8, andar=.84, ataque=40 / 30, dano=26 / 30, vitoria=2.2, queda=2.), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vit, queda=queda); m.fera = M
def afago(p):
    """Acrescenta o clipe carinho no proprio arquivo e devolve onde a mao pousa (vai para carinho.json quando o modelo for trocado)."""
    os.environ['PARA'] = os.path.dirname(p); import carinho; return carinho.um((p, True))[1]
if __name__ == '__main__':
    m = corpo(); anima(m); p = os.path.join(PASTA, 'dober_novo.glb'); ok = m.salva(p)
    if ok: import json; r = afago(p); json.dump(r, open(os.path.join(PASTA, 'carinho_dober.json'), 'w'), indent=1); print('carinho:', [(e['tamanho'], e['modo'], e['osso'], round(e['altura'], 2), round(1000 * e['entra']), round(1000 * e['sobe']), round(1000 * e['desce'])) for e in r['tamanhos']])
    sys.exit(0 if ok else 1)
