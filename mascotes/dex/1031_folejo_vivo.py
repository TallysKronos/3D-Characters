"""1031 Folejo, jovem: sapo magro de pe, com bochechas em fole amarradas com laco e pernas em sanfona que esticam de repente. Gargalhada aberta e olhos fechados de rir. Numero provisorio.
O volume mora em folejo_corpo.py; cores, olho e movimento da familia em fole_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fole_vivo import *
import folejo_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); Z_ = mc.Z_; J = [(38, 196, -4), (92, 224, -26), (142, 251, -56)]
m = Mascote('Folejo', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 262, 0), p(0, 226, 2), p(0, 168, 10), *(p(*q) for q in J), p(*Z_[0]), p(*Z_[1]), p(*Z_[5]))
SF = lambda h: tuple(mc.CF + mc.EF * h)
for n_, pai, c, d in (('fole', 'cabeca', SF(34), 1), ('folp', 'fole', SF(80), 1), ('laco', 'folp', mc.NF, 1), ('ziga', 'canela', Z_[2], 1), ('zigb', 'ziga', Z_[3], 1), ('zigc', 'zigb', Z_[4], 1)): m.osso(n_, pai, p(*c), True)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'braco': return 'mao' if nome != 'braco' else 'braco' if a < 90 else 'antebraco' if a < 130 else 'mao'
    if parte == 'perna': return {'zig0': 'coxa', 'zig1': 'canela', 'zig2': 'ziga', 'zig3': 'zigb', 'zig4': 'zigc'}.get(nome, 'pe')
    return 'tronco'
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.42) & (Y > 200) | (z < 0) & (Y > 268)); f = (z > 4) & (t.n[..., 2] > .05); c = f & (poli(b, Y, [(-1, 151), (17, 146), (31, 156), (38, 182), (22, 197), (-1, 200)]) | (np.hypot(b / 43, (Y - 244) / 46) < 1)); t.cor(CM, c); t.cor(CME, c & ((Y > 258 + .012 * b ** 2) | (Y > 181 + .10 * b) & (Y < 199)))
    U_ = lambda e: f & (z > 62) & poli(b, Y, [(-1, 74 - e), (29 + e, 74 - e), (31.5 + e, 80), (30 + e, 100), (25 + e, 122), (16 + e, 139 + e * .6), (7, 146 + e), (-1, 147 + e)]); t.cor(LIN, U_(3.2)); t.cor(BO, U_(1.2)); k = t.eh('boca'); t.cor(BO, k); t.cor(BOE, k & (z < 60) & (Y < 104)); return t.img
def braco_(t): a, Y, z = P_(A, t); t.cor(RX); t.cor(RXE, t.n[..., 1] < -.30); cor2(t, PT, PTE, (abs(a) > 126 + 3 * np.sin(z * .5)), -.38); return t.img
def perna_(t): a, Y, z = P_(A, t); t.cor(PT); t.cor(PTE, t.n[..., 1] < -.30); q = (t.eh('zig0') & (abs(a) < 90 + .25 * (Y - 290))) | (t.eh('zig4', 'pe') & (Y > 440) & (Y < 468)); cor2(t, RX, RXE, q, -.30); d = t.eh('dedo', 'pe') & (Y > 468); t.cor(PTE, d & (t.oc > .55)); t.cor(RSL, d & (t.oc > .80)); return t.img
FO = dict(lingua=u1('cabeca', liso(LI_, c1('d04a58'), -.35), 1.), sanfona=(('cabeca', 'fole', 'folp'), (.30, .68), sanfona_((.30, .455, .60, .735)), 1.1), laco=u1('laco', ouro_s, 1.), lacon=u1('laco', ouro_s, .9))
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, 1.7), braco=(braco_, 1.), perna=(perna_, 1.)), FO)
pesap(m, A, PL, 'corpo', ('tronco', 'cabeca', 'quadril'), lambda a, Y, z: (lambda c, q: [c, q])(suave_((192 - Y) / 44), suave_((Y - 226) / 44)))
d_ = lambda a, b: tuple(uni(V(*p(*b)) - V(*p(*a)))); REP = (d_(J[0], J[1]), d_(J[1], J[2])); ar = lambda c, f: dict(dois(m, c, f)); LA = lambda x=0, y=0, z=0: par_('laco', x, y, z)
def golpe(Z, pn):                                                          # encolhe as pernas em sanfona, estica de uma vez e bate com os dois foles
    arma = {**dois(m, (.55, -.55, -.62), (.40, -.55, -.72)), **pes((.10, 0, .05, 0), (.10, 0, -.10, 0)), 'baixa': .50, 'leva': -.02, 'quadril': (8, 0, 0), 'tronco': (10, 0, 0), 'cabeca': (-6, 0, 0)}
    bate = {**dois(m, (.80, .30, .50), (.55, .35, .76)), **pes((.08, 0, .34, 0), (.08, 0, -.22, 16)), 'baixa': -.10, 'leva': .12, 'quadril': (5, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (6, 0, 0), **LA(0, -30, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .56}), (.50, bate, 'bate'), (.60, {**bate, 'baixa': .02, 'cabeca': (12, 0, 0), **LA(0, 14, 0)}), (.72, {**bate, 'baixa': .16, 'leva': .08, 'tronco': (4, 0, 0)}), (.87, {**Z, 'baixa': .02, **pes((.02, .06, .10, 0), (0, 0, -.04, 0))}), (1, Z))
anima_bipede(m, REP, queda='joelho', passo=22, mexe={'laco': (5, 6, 5), 'fole': (0, 0, 2), 'folp': (0, 0, 3)}, cenas=dict(ataque=golpe), troca=dict(andar=lambda f: {'baixa': .12 + .13 * S(f, 2, .15)}, vitoria=lambda f: {**dois(m, (.80, .52 + .16 * S(f, 2, -.1), .10), (.62, .74 + .12 * S(f, 2, -.2), .16)), 'baixa': .16 - .24 * S(f, 2, -.10)}), tempos=dict(espera=2.4, andar=.95, ataque=1.3, vitoria=1.5))
# natural: encolhe as pernas puxando ar, cresce de repente e volta amortecendo. reacao (batida): marca o contratempo com os calcanhares e um fole so
puxa = {**ar((.62, -.72, -.30), (.52, -.74, -.42)), 'baixa': .42, 'tronco': (7, 0, 0), 'cabeca': (5, 0, 0)}; cresce = {**ar((.86, .34, .10), (.72, .60, .20)), 'baixa': -.20, 'tronco': (-5, 0, 0), 'cabeca': (-9, 0, 0), **LA(0, 0, 14)}
def gesto_b(nome, quadros, *cenas):
    """Gesto com os pes presos: a pose passa pela mesma cinematica da base, e a espera continua por baixo."""
    from anima import Pernas
    pn = Pernas(m); P0 = next(a[2] for a in m.anims if a[0] == 'espera'); n = len(P0) - 1; k = max(1, round(quadros / n)); so = {o: v for o, v in P0[0].items() if o.split('_')[0] not in ('coxa', 'canela', 'pe')}; base = {**so, **pes(), 'baixa': .015}; base.pop('pos', None); D = cena((0, base), *[(c[0] / quadros, {**base, **c[1]}, *c[2:]) for c in cenas], (1, base)); nm = [o[0] for o in m.ossos]
    def f(t): r = dict(D(t)); r['baixa'] = r.get('baixa', .015) - .012 * S((t * k) % 1); return {o: v for o, v in pn.resolve(r).items() if o in nm or o in ('pos', 'salto')}
    m.anim(nome, quadros / 24, f); m.gestos = {**getattr(m, 'gestos', {}), nome: k}
    if len(m.gestos) == 1:
        from manta_vivo import _emenda
        def uma(m):                                                        # uma vez so: a perna em sanfona vem logo depois
            if not getattr(m, 'zigue_ok', False): _emenda(m)
        m.depois = [*getattr(m, 'depois', []), uma]
gesto_b('natural', 96, (8, {**puxa, 'baixa': .16, 'tronco': (2, 0, 0)}), (19, {**puxa, 'baixa': .34}), (36, puxa), (46, {**puxa, 'baixa': .47, 'cabeca': (7, 0, 0)}), (54, cresce, 'bate'), (57, {**cresce, 'baixa': -.17}), (60, {**cresce, 'baixa': -.21}), (68, {**ar((.80, -.40, -.10), (.70, -.35, .0)), 'baixa': .24, 'tronco': (4, 0, 0), 'cabeca': (6, 0, 0)}), (76, {**ar((.84, -.20, -.05), (.72, -.10, .05)), 'baixa': -.08, 'tronco': (-2, 0, 0), 'cabeca': (-3, 0, 0)}), (84, {'baixa': .10, 'tronco': (1.5, 0, 0)}), (90, {'baixa': -.02}))
toque = lambda e, b=.16: {**pes(*(((0, .045, .02, -13), (0, 0, 0, 0)) if e > 0 else ((0, 0, 0, 0), (0, .045, .02, -13)))), 'baixa': b, 'quadril': (0, 0, -4 * e), 'tronco': (0, 6 * e, 5 * e), 'cabeca': (-4, -6 * e, 7 * e), **ar((.84, -.30, .05), (.55, .25, .55))}; bate_ = lambda e: {**toque(e), **pes(), 'baixa': .06}
gesto_b('reacao', 48, (4, {'cabeca': (-7, 0, 0), 'baixa': -.05}, 'bate'), (9, toque(1)), (13, bate_(1), 'cai'), (18, toque(-1)), (22, {**bate_(-1), 'baixa': -.02}, 'cai'), (28, toque(1, .20)), (32, bate_(1), 'cai'), (37, toque(-1, .12)), (41, {**bate_(-1), 'baixa': .03}, 'cai'))
EF = mc.EF * [1, -1, 1]; FL = [('fole', tuple(EF * .085), 0), ('folp', tuple(EF * .100), .015), ('laco', tuple(EF * .030), .03)]
infla(m, FL, espera=lambda t: (.22 * S(t), .22 * S(t, 1, -.1) + .129), andar=lambda t: (.45 * S(t, 2), .45 * S(t, 2, .5)), vitoria=lambda t: (.35 + .75 * S(t, 2, -.25), .35 + .75 * S(t, 2, -.25)), ataque=chaves((0, 0), (.26, -.85), (.40, -1.0), (.50, 1.7), (.62, 1.0), (.74, .2), (.88, -.1), (1, 0)), dano=chaves((0, 0), (.13, 1.), (.30, -.6), (.55, .25), (1, 0)), queda=chaves((0, 0), (.10, .8), (.30, -.3), (.50, -.8), (.64, -.4), (1, -.6)),
      natural=chaves((0, 0), (.10, .3), (.20, .8), (.38, 1.3), (.48, 1.45), (.565, -.85), (.63, -.7), (.71, .45), (.80, -.25), (.90, .1), (1, 0)), reacao=chaves((0, 0), (.09, .4), (.19, -.5, 0), (.27, 1.2, 0), (.38, -.4, .1), (.46, 1.4, 0), (.58, -.5, 0), (.67, 1.2, 0), (.78, -.3, .1), (.87, .5, 0), (1, 0)))
zigue(m, ('coxa', 'canela', 'ziga', 'zigb', 'zigc'))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'folejo', 54, 49, 27, 14, 2, z1=140, grosso=.052, solta=(1.15, .5, 1.), sobe=1.2)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.), folga=2))
