"""Ataque básico (dois lados, 0,7 s) e segunda técnica (1,04 s) para todos os mons, por tipo de corpo.

    python tecnicas/rapidos.py <pasta 3d do jogo> <saída> [n processos] [modelo ...]

Lê o modelo do próprio jogo, usa o tipo de corpo já aprovado em relatorio.csv (ou tipo() de lote.py) e grava um JSON por modelo com
`basicoA`, `basicoB` e `golpe2`. Cada gesto são poucas chaves: tempo -1 é a saída, 0 o impacto, 1 o repouso. Corrigir pelo tipo, nunca mon por mon.
"""
import base64, glob
from lote import *
from lote import Mob
FPSR = 50.; CLIPES = dict(basicoA=(10, 36), basicoB=(10, 36), golpe2=(21, 53))      # (quadro do impacto, quadros)
S0 = dict(z=0, alto=0, pitch=0, yaw=0, roll=0, ar=0, tp=0, ty=0, cp=0, cy=0, boca=0, bE=0, bD=0, asa=0, cauda=0, peE=0, peD=0, emp=0, corpo=0, golpe=0)
def K(**k): return k
def gesto(b, tp, qual):
    """Chaves [(tempo, valores)], sinal do lado e direções de braço/pata usadas no gesto."""
    s = 1 if qual != 'basicoB' else -1; lado, outro = ('E', 'D') if s > 0 else ('D', 'E'); q = b.quad; arm = bool(b.bracos); pe = len(b.pes); asa = bool(b.asas); m = float(np.clip(1.2 - b.massa, .55, 1.1))
    P, Bl, Bo = 'pe' + lado, 'b' + lado, 'b' + outro
    if qual != 'golpe2':
        if tp in ('cacador', 'inseto') and pe >= 3:         # patada de lado, com o ombro entrando
            f = .7 if tp == 'inseto' else 1; return [(-.35, {'z': -.05, 'alto': -.10, 'pitch': -9*f, 'yaw': 15*s*f, 'roll': 5*s, 'cy': -12*s*f, 'cp': 4, P: 1, 'cauda': -.6*s}), (0, {'z': .09, 'alto': -.12, 'pitch': 7*f, 'yaw': -15*s*f, 'roll': -6*s, 'cy': 11*s*f, 'boca': .8, P: 2, 'cauda': .8*s}), (.22, {'z': .07, 'alto': -.10, 'pitch': 5*f, 'yaw': -18*s*f, 'cy': 9*s*f, 'boca': .3, P: 3, 'cauda': .5*s}), (.62, {'yaw': -3*s, 'cauda': -.2*s, P: 0})], s
        if tp in ('coice', 'pesado') and q or tp == 'inseto':  # testada que sobe em arco
            f = 1 if tp == 'coice' else .75; return [(-.38, {'z': -.08, 'alto': -.16, 'pitch': 5, 'yaw': 9*s*f, 'cp': 20*f, 'cy': 12*s, 'cauda': -.4*s}), (0, {'z': .13, 'alto': -.10, 'pitch': 4, 'yaw': -7*s*f, 'roll': -5*s, 'cp': 15*f, 'cy': -10*s, 'cauda': .5*s}), (.2, {'z': .10, 'alto': -.02, 'pitch': -7*f, 'yaw': -11*s*f, 'roll': -6*s, 'cp': -22*f, 'cy': -12*s, 'cauda': .7*s}), (.65, {'cp': 3, 'yaw': -2*s})], s
        if tp == 'guerreiro' and b.arma:                    # corte: a cintura leva os dois braços juntos
            return [(-.38, {'z': -.04, 'alto': -.12, 'pitch': -5, 'yaw': 20*s, 'ty': 30*s, 'tp': -9, 'cy': -36*s, 'golpe': .5}), (0, {'z': .08, 'alto': -.20, 'pitch': 7, 'yaw': -14*s, 'ty': -20*s, 'tp': 13, 'roll': -5*s, 'cy': 24*s, 'cp': -8, 'golpe': 1}), (.2, {'z': .07, 'alto': -.18, 'pitch': 6, 'yaw': -20*s, 'ty': -32*s, 'tp': 11, 'cy': 38*s, 'cp': -7, 'golpe': .9}), (.65, {'ty': -5*s, 'yaw': -3*s, 'cy': 6*s, 'golpe': .2})], s
        if tp in ('guerreiro', 'bruto', 'conjurador') and arm:  # soco, gancho pesado ou palma
            f = {'guerreiro': 1, 'bruto': 1.25, 'conjurador': .8}[tp]; dirs = {'bruto': (4, 5, 6)}.get(tp, (1, 2, 3)); return [(-.38, {'z': -.05, 'alto': -.14*f, 'pitch': -4, 'yaw': 15*s*f, 'ty': 22*s*f, 'cy': -28*s*f, Bl: dirs[0], Bo: 2, 'cauda': -.4*s}), (0, {'z': .10, 'alto': -.18*f, 'pitch': 8, 'yaw': -13*s*f, 'ty': -20*s*f, 'tp': 7, 'cy': 25*s*f, 'cp': -7, 'boca': .4, Bl: dirs[1], Bo: 1, 'cauda': .5*s}), (.2, {'z': .08, 'alto': -.15*f, 'pitch': 6, 'yaw': -16*s*f, 'ty': -24*s*f, 'tp': 6, 'cy': 30*s*f, Bl: dirs[2], Bo: 1, 'cauda': .4*s}), (.65, {'yaw': -2*s, 'ty': -4*s, 'cy': 5*s, Bl: 0, Bo: 0})], s
        if tp == 'acrobata' and pe >= 2:                    # chute alternado, braços de contrapeso
            return [(-.36, {'z': -.03, 'alto': -.18, 'pitch': 6, 'yaw': 22*s, 'ty': 12*s, 'cy': -25*s, P: 4, Bl: 2, Bo: 1, 'cauda': -.6*s}), (0, {'z': .08, 'alto': -.04, 'pitch': -15, 'yaw': -20*s, 'ty': -6*s, 'tp': 9, 'cy': 22*s, P: 5, Bl: 1, Bo: 2, 'cauda': .8*s}), (.2, {'z': .06, 'alto': -.06, 'pitch': -11, 'yaw': -25*s, 'ty': -8*s, 'tp': 8, 'cy': 25*s, P: 6, Bl: 1, Bo: 2, 'cauda': .5*s}), (.65, {'yaw': -4*s, P: 0, 'cy': 4*s, Bl: 0, Bo: 0})], s
        if tp == 'rapina':                                  # garras à frente e asas freando
            return [(-.4, {'alto': .10*m, 'ar': .7, 'z': -.05, 'pitch': 8, 'roll': 10*s, 'yaw': 10*s, 'asa': 1, 'cy': -8*s, 'cauda': -.3*s}), (0, {'alto': .13*m, 'ar': 1, 'z': .10, 'pitch': -17, 'roll': -9*s, 'yaw': -12*s, 'asa': -1, 'cp': 16, 'cy': 10*s, 'boca': .7, 'peE': 7, 'peD': 7, 'cauda': .5*s}), (.22, {'alto': .10*m, 'ar': .9, 'z': .06, 'pitch': -11, 'roll': -6*s, 'yaw': -9*s, 'asa': -.7, 'cp': 9, 'cy': 7*s, 'peE': 7, 'peD': 7}), (.68, {'alto': .01, 'ar': .2, 'asa': .25, 'peE': 0, 'peD': 0})], s
        if tp == 'nadador':                                 # chicote de cauda com o corpo entrando de lado
            return [(-.4, {'z': -.06, 'yaw': 26*s, 'roll': 12*s, 'pitch': -5, 'alto': .03, 'ar': 1, 'cauda': -1*s, 'corpo': -.5*s, 'cy': -14*s, 'asa': .5}), (0, {'z': .10, 'yaw': -26*s, 'roll': -16*s, 'pitch': 7, 'alto': .05, 'ar': 1, 'cauda': 1.2*s, 'corpo': .6*s, 'cy': 16*s, 'asa': -.6, 'boca': .6}), (.24, {'z': .07, 'yaw': -32*s, 'roll': -12*s, 'pitch': 5, 'alto': .03, 'ar': 1, 'cauda': .8*s, 'corpo': .3*s, 'cy': 18*s, 'asa': -.4}), (.68, {'yaw': -4*s, 'cauda': -.3*s, 'ar': .3})], s
        if tp == 'serpente':                                # recolhe em S e dá o bote
            return [(-.38, {'z': -.07, 'pitch': -8, 'yaw': 10*s, 'corpo': -1*s, 'cp': 8, 'cy': -6*s, 'boca': .3, 'cauda': -.5*s}), (0, {'z': .19, 'pitch': 14, 'yaw': -5*s, 'corpo': .35*s, 'cp': -9, 'cy': 4*s, 'boca': 1, 'cauda': .6*s}), (.2, {'z': .16, 'pitch': 11, 'yaw': -8*s, 'corpo': .45*s, 'cp': -4, 'boca': .1, 'cauda': .4*s}), (.66, {'corpo': -.12*s, 'pitch': -1})], s
        f = 1.15 if tp == 'quique' else 1                    # investida em pulinho (bebês, quem não tem membro)
        return [(-.45, {'z': -.06, 'alto': -.10*f, 'pitch': -9, 'yaw': 9*s, 'cp': -4, Bl: 1, Bo: 1}), (-.2, {'z': -.01, 'alto': .10*f, 'ar': 1, 'pitch': 5, 'yaw': 3*s, 'roll': 6*s, Bl: 1, Bo: 1}), (0, {'z': .12, 'alto': .07*f, 'ar': 1, 'pitch': 21*f, 'yaw': -6*s, 'roll': -5*s, 'cp': 5, 'boca': .5, Bl: 1, Bo: 1, 'cauda': .5*s}), (.3, {'z': .05, 'alto': -.06, 'pitch': 5, 'yaw': -4*s, Bl: 0, Bo: 0}), (.68, {'alto': .005, 'pitch': -1})], s
    # ---- segunda técnica: junta força, solta à frente e assenta
    if tp in ('coice', 'pesado', 'inseto') and q or tp == 'inseto' or tp == 'pesado':
        a = {'coice': 28, 'pesado': 20, 'inseto': 16}[tp]; return [(-.62, {'z': -.05, 'alto': -.15, 'pitch': 6, 'cp': 12, 'cauda': -.4}), (-.2, {'z': -.03, 'alto': .0, 'pitch': -a, 'emp': 1, 'cp': a*.6, 'boca': .3, 'cauda': .4, Bl: 8, Bo: 8}), (0, {'z': .07, 'alto': -.24, 'pitch': 9, 'emp': 0, 'cp': -7, 'boca': 1, 'cauda': -.5, Bl: 2, Bo: 2}), (.2, {'z': .04, 'alto': -.13, 'pitch': 6, 'cp': -9, 'boca': .8, 'cauda': -.2}), (.6, {'alto': -.02, 'cp': 2, Bl: 0, Bo: 0})], s
    if tp == 'cacador' or q and tp in ('guerreiro', 'bruto', 'conjurador', 'acrobata'):  # salto girando que termina de patas firmes
        return [(-.66, {'z': -.04, 'alto': -.17, 'pitch': 4, 'yaw': -14, 'cy': 14, 'cauda': -.7}), (-.38, {'alto': .20*m, 'ar': 1, 'pitch': -7, 'yaw': 120, 'roll': 9, 'cauda': -1, 'cy': 8}), (-.12, {'z': .03, 'alto': .13*m, 'ar': 1, 'pitch': 2, 'yaw': 318, 'roll': 5, 'cauda': -.8, 'cy': 6}), (0, {'z': .06, 'alto': -.15, 'ar': 0, 'pitch': 9, 'yaw': 360, 'cp': -9, 'boca': 1, 'cauda': .6}), (.2, {'z': .04, 'alto': -.13, 'pitch': 7, 'yaw': 360, 'cp': -8, 'boca': .8, 'cauda': .4}), (.6, {'alto': -.02, 'yaw': 360, 'cauda': -.1}), (1, {'yaw': 360})], s
    if tp == 'guerreiro':                                   # pirueta que solta o corte
        return [(-.66, {'alto': -.20, 'pitch': 3, 'yaw': -22, 'ty': -18, 'cy': 24, 'golpe': .3, 'bE': 9, 'bD': 9}), (-.36, {'alto': .10*m, 'ar': 1, 'pitch': 4, 'yaw': 105, 'ty': -12, 'cy': 12, 'golpe': .6, 'bE': 9, 'bD': 9}), (-.1, {'z': .04, 'alto': .06*m, 'ar': 1, 'pitch': 5, 'yaw': 305, 'ty': 0, 'golpe': .9, 'bE': 9, 'bD': 9}), (0, {'z': .07, 'alto': -.20, 'pitch': 8, 'yaw': 360, 'ty': 18, 'cy': -14, 'cp': -7, 'golpe': 1, 'bE': 2, 'bD': 2, 'boca': .5}), (.2, {'z': .06, 'alto': -.18, 'pitch': 7, 'yaw': 368, 'ty': 26, 'cy': -26, 'cp': -7, 'golpe': 1, 'bE': 2, 'bD': 2}), (.62, {'yaw': 361, 'ty': 4, 'cy': -4, 'golpe': .2, 'alto': -.03}), (1, {'yaw': 360})], s
    if tp == 'bruto':                                       # sobe com os dois braços e martela
        return [(-.62, {'z': -.03, 'alto': -.20, 'pitch': 7, 'tp': 8, 'bE': 1, 'bD': 1}), (-.24, {'alto': .13*m, 'ar': 1, 'pitch': -8, 'tp': -11, 'cp': 9, 'bE': 8, 'bD': 8, 'boca': .4}), (0, {'z': .07, 'alto': -.30, 'pitch': 11, 'tp': 16, 'cp': -16, 'bE': 6, 'bD': 6, 'boca': 1, 'cauda': .5}), (.22, {'z': .06, 'alto': -.27, 'pitch': 10, 'tp': 14, 'cp': -15, 'bE': 6, 'bD': 6, 'boca': .7}), (.62, {'alto': -.05, 'tp': 2, 'bE': 0, 'bD': 0})], s
    if tp == 'acrobata' and pe >= 2:                        # mortal para trás, o impacto sai dos pés
        return [(-.62, {'alto': -.26, 'pitch': 10, 'tp': 8, 'bE': 1, 'bD': 1}), (-.3, {'alto': .16, 'ar': 1, 'pitch': -22, 'bE': 8, 'bD': 8}), (0, {'z': .02, 'alto': .29, 'ar': 1, 'pitch': -128, 'bE': 9, 'bD': 9, 'peE': 8, 'peD': 8}), (.24, {'z': -.03, 'alto': .22, 'ar': 1, 'pitch': -262, 'bE': 9, 'bD': 9}), (.45, {'z': -.03, 'alto': -.20, 'pitch': -353, 'bE': 1, 'bD': 1}), (.75, {'alto': -.04, 'pitch': -360, 'bE': 0, 'bD': 0}), (1, {'pitch': -360})], s
    if tp == 'conjurador':                                  # sobe rodopiando e empurra com as palmas
        return [(-.7, {'alto': -.18, 'pitch': 5, 'yaw': -18, 'bE': 1, 'bD': 1}), (-.4, {'alto': .15, 'ar': 1, 'pitch': -4, 'yaw': 130, 'bE': 8, 'bD': 8}), (-.14, {'alto': .24, 'ar': 1, 'pitch': -7, 'yaw': 332, 'bE': 8, 'bD': 8}), (0, {'z': .05, 'alto': .23, 'ar': 1, 'pitch': 9, 'yaw': 360, 'cp': -8, 'bE': 2, 'bD': 2, 'boca': .5}), (.22, {'z': .01, 'alto': .17, 'ar': 1, 'pitch': 5, 'yaw': 360, 'cp': -5, 'bE': 2, 'bD': 2}), (.55, {'alto': -.10, 'pitch': 2, 'yaw': 360, 'bE': 0, 'bD': 0}), (1, {'yaw': 360})], s
    if tp == 'rapina':                                      # ganha altura e bate as asas para a frente
        return [(-.66, {'alto': -.08, 'pitch': 7, 'asa': .5}), (-.24, {'alto': .28*m, 'ar': 1, 'z': -.05, 'pitch': -20, 'asa': 1.25, 'cp': 13, 'cauda': -.4}), (0, {'alto': .27*m, 'ar': 1, 'z': .05, 'pitch': 11, 'asa': -1.3, 'cp': -7, 'boca': 1, 'cauda': .5}), (.2, {'alto': .24*m, 'ar': 1, 'z': -.02, 'pitch': 3, 'asa': -.9, 'cp': -3, 'boca': .5}), (.45, {'alto': .10*m, 'ar': 1, 'pitch': -4, 'asa': .5}), (.75, {'alto': -.03, 'ar': .1, 'asa': -.1})], s
    if tp in ('nadador', 'serpente'):                       # rodopio: a cauda chega por último e estala
        h = .16 if tp == 'nadador' else .02; return [(-.66, {'alto': 0, 'z': -.05, 'pitch': 7, 'yaw': -24, 'cauda': -.7, 'corpo': -.6, 'ar': .5}), (-.36, {'alto': h, 'ar': 1, 'pitch': -5, 'yaw': 110, 'roll': 10, 'cauda': -1.1, 'corpo': -.4, 'asa': .6}), (-.1, {'alto': h, 'ar': 1, 'yaw': 312, 'roll': 6, 'cauda': -1, 'corpo': -.2}), (0, {'z': .07, 'alto': h*.6, 'ar': 1, 'pitch': 12, 'yaw': 360, 'cauda': .5, 'corpo': .3, 'cp': -8, 'boca': 1, 'asa': -.7}), (.2, {'z': .05, 'alto': h*.4, 'ar': 1, 'pitch': 9, 'yaw': 368, 'cauda': 1, 'corpo': .4, 'cp': -6, 'boca': .8, 'asa': -.4}), (.62, {'yaw': 361, 'cauda': -.3, 'corpo': -.1, 'ar': .2}), (1, {'yaw': 360})], s
    if tp == 'travesso':                                    # cambalhota
        return [(-.66, {'alto': -.12, 'pitch': 9, 'bE': 1, 'bD': 1}), (-.42, {'alto': .22, 'ar': 1, 'pitch': 70, 'bE': 1, 'bD': 1}), (-.16, {'alto': .26, 'ar': 1, 'pitch': 262, 'bE': 1, 'bD': 1}), (0, {'z': .05, 'alto': -.08, 'pitch': 366, 'cp': -9, 'boca': 1, 'bE': 2, 'bD': 2, 'cauda': .5}), (.22, {'z': .03, 'alto': -.03, 'pitch': 364, 'cp': -7, 'boca': .5, 'bE': 2, 'bD': 2}), (.6, {'pitch': 359, 'bE': 0, 'bD': 0}), (1, {'pitch': 360})], s
    return [(-.62, {'alto': -.10, 'pitch': 5, 'yaw': -18, 'bE': 1, 'bD': 1}), (-.38, {'alto': .24, 'ar': 1, 'pitch': -6, 'yaw': 125, 'bE': 8, 'bD': 8}), (-.14, {'alto': .20, 'ar': 1, 'pitch': 3, 'yaw': 325, 'bE': 8, 'bD': 8}), (0, {'z': .05, 'alto': -.10, 'pitch': 11, 'yaw': 360, 'bE': 2, 'bD': 2, 'boca': 1}), (.22, {'z': .03, 'alto': .02, 'pitch': 4, 'yaw': 360, 'boca': .4, 'bE': 2, 'bD': 2}), (.55, {'alto': -.02, 'yaw': 360, 'bE': 0, 'bD': 0}), (1, {'yaw': 360})], s
# para onde o braço aponta (x é "para fora")
BRACO = {1: (.35, -.55, -.62), 2: (.06, .02, 1.), 3: (-.40, -.12, .85), 4: (.95, .10, -.45), 5: (-.05, .05, 1.), 6: (-.18, -.62, .72), 8: (.30, .95, .12), 9: (1., -.05, .15)}
# onde a pata ou o pé vai, em pernas, a partir do apoio (x para fora)
PATA = {1: (.38, 1.0, .10), 2: (-.24, .70, .95), 3: (-.55, .22, .70), 4: (.05, .42, -.25), 5: (-.05, .95, .95), 6: (-.35, .75, .70), 7: (0, .22, .75), 8: (0, 0, .2)}
def mistura(ch, chave, tabela, t):
    """Peso e direção num instante, para chaves que apontam para uma tabela."""
    d = [(k, v.get(chave, 0)) for k, v in ch]; i = max(0, min(len(d) - 2, np.searchsorted([x[0] for x in d], t, 'right') - 1)); (a, u), (c, w) = d[i], d[i + 1]; x = float(suave((t - a) / (c - a)))
    U, W_ = (V(*tabela[k]) if k else None for k in (u, w))
    if U is None and W_ is None: return 0., V(0, 0, 0)
    if U is None: return x, W_
    if W_ is None: return 1 - x, U
    return 1., U * (1 - x) + W_ * x
def leva(a, c, w):                                           # giro que leva a direção a até c, com peso w
    a, c = un(a), un(c); e = np.cross(a, c); n = np.linalg.norm(e); g = np.degrees(np.arctan2(n, a @ c)) * w
    if n < 1e-5: return np.eye(3)
    x, y, z = e / n; k = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); r = np.radians(g); return np.eye(3) + np.sin(r) * k + (1 - np.cos(r)) * k @ k
def anima(b, tp, qual):
    imp, n = CLIPES[qual]; ch, s = gesto(b, tp, qual); ch = [(-1, {})] + [c for c in ch if c[0] < 1] + [c for c in ch if c[0] >= 1] ; ch += [] if ch[-1][0] == 1 else [(1, {})]
    amp = dict(pesado=1.45, inseto=1.6, serpente=2.1, cacador=1.35, coice=1.35, nadador=1.25).get(tp, 1.3); G = ('z', 'cp', 'cy', 'tp', 'ty', 'cauda', 'corpo', 'boca') + (('pitch', 'yaw', 'roll') if qual != 'golpe2' else ())
    if qual == 'golpe2' and tp in ('pesado', 'coice', 'inseto'): G += ('pitch',)
    ch = [(t, {k: v * (amp if k in G else 1) for k, v in c.items()}) for t, c in ch]
    T = [(f - imp) / (imp if f < imp else n - 1 - imp) for f in range(n)]; C = {k: curva([(t, v.get(k, 0)) for t, v in ch]) for k in S0 if k not in ('bE', 'bD', 'peE', 'peD')}
    H, L = b.H, b.L; larg = float(np.clip(1.15 - .35 * b.massa, .7, 1.1)); at = b.at; Lg = [mat(q) for q in b.golpe(b.tc)] if at is not None else None
    tr, cb, qx = (b.ix.get(k, -1) for k in ('tronco', 'cabeca', 'queixo')); cad = lambda r: [k for k in range(b.n) if re.match(r, b.nj[k])]; caudas, corpos = cad('cauda|rabo|vibora|tail'), cad(r'corpo\d|pescoco')
    tras = [b.X0[(p['cad'] or (p['o'],))[0]] for p in b.pes if p['tras']]; anca = np.mean(tras, 0) if tras else b.meio
    prof = {k: sum(j in caudas for j in anc(b, k)) for k in caudas}; lift = np.zeros(n); piorpe = 0
    ES = [None] * 2
    for passada in range(4):
        Q, Pz, baixo = [], [], np.zeros(n); x, v = np.zeros((b.n, 3)), np.zeros((b.n, 3)); ant = None; hist = []; piorpe = 0
        for f, t in enumerate(T):
            c = {k: g(t) for k, g in C.items()}; LL = b.B.copy(); Rb = ry(c['yaw']) @ rx(c['pitch']) @ rz(c['roll']); pivo = b.meio * (1 - c['emp']) + anca * c['emp'] if c['emp'] > 0 else b.meio
            h = (c['alto'] * L if c['alto'] < 0 else c['alto'] * H * larg) + lift[f]; d = V(0, h, c['z'] * H * (float(np.clip(L / (.32 * H), .35, 1)) if b.pes else 1))
            if c['golpe'] > .01 and Lg is not None and b.arma:   # o golpe próprio de quem tem arma, nos braços
                u = at_t(b, qual, t); g = b.golpe(u)
                for k in range(b.n):
                    if b.nj[k].startswith(('braco', 'antebraco', 'mao', 'ombro')) and k not in b.pernas: LL[k] = meio(LL[k], mat(g[k]), c['golpe'])
            if tr >= 0 and tr != b.raiz: LL[tr] = ry(c['ty']) @ rx(c['tp']) @ LL[tr]
            if cb >= 0 and cb != b.raiz: LL[cb] = ry(c['cy']) @ rx(c['cp']) @ LL[cb]
            if qx >= 0 and Lg is not None and c['boca'] > 0: LL[qx] = meio(LL[qx], Lg[qx], min(1, c['boca']))
            for k in corpos: LL[k] = ry(17 * c['corpo'] * np.cos(b.prof[k] * 1.1)) @ rx((9 * c['cp'] / 10 if b.nj[k][0] == 'p' else 0)) @ LL[k]
            for k in caudas:
                p = prof[k]; w = C['cauda'](max(-1, t - .10 * p)) if t < 1 else 0; w *= float(suave((1 - t) / .25)); LL[k] = ry(np.clip(26 * w, -30, 30) / max(1, len(caudas) / 4) ** .5) @ LL[k]
            if not b.arma or tp not in ('guerreiro',):
                for k in b.bracos:
                    e = 1 if b.off[k][0] > 0 else -1; w, dr = mistura(ch, 'bE' if e > 0 else 'bD', BRACO, t)
                    if w > .01: dr = un(dr * [e, 1, 1]); W_, _ = None, None; LL[k] = leva(b.dir[k], dr, w * (.55 if b.arma else .92)) @ LL[k]
            for k in b.asas: e = 1 if b.off[k][0] > 0 else -1; LL[k] = ry(-e * 30 * min(0, c['asa']) * -1) @ rz(e * 44 * c['asa']) @ LL[k]
            # soltos atrasam e ondulam
            w = np.zeros(3)
            if ant is not None: q = quat(ant[0].T @ Rb); q = -q if q[3] < 0 else q; w = np.degrees(2 * q[:3])
            vl = Rb.T @ (d - ant[1]) / H if ant is not None else np.zeros(3); ant = (Rb, d); hist.append((np.clip(w, -30, 30), vl)); some = float(suave((1 - t) / .4))
            for k in np.nonzero(b.solto)[0]:
                wd, vd = hist[max(0, len(hist) - 1 - min(6, 1 + max(0, b.prof[k] - 1)))]; sv = np.linalg.norm(vd); ven = np.cross(b.dir[k], -vd / max(sv, 1e-6)) * min(1, sv / .035) * 18; alvo = np.clip((-wd * .8 + ven) * b.solto[k], -28, 28); v[k] += (alvo - x[k]) * .15 - v[k] * .48; x[k] += v[k]; LL[k] = eul(*(x[k] * some)) @ LL[k]
            W0 = Rb @ LL[b.raiz]; X0 = pivo + d + Rb @ (b.Bp[b.raiz] - pivo); W, X = b.fk(np.array([W0 if k == b.raiz else LL[k] for k in range(b.n)]), X0); solta = {}
            esc = lambda P: pivo + d + Rb @ (P - pivo)
            for P in b.pes:
                o = P['o']; e = 1 if P['x'] > 0 else -1; frente = b.quad and not P['tras']; vale = frente or not b.quad; w, dp = mistura(ch, 'peE' if e > 0 else 'peD', PATA, t) if vale else (0., None)
                if vale and w > 0 and len(b.pes) >= 5 and P['z'] < max(p_['z'] for p_ in b.pes) - .02 * H: w = 0.
                ar = max(c['ar'], c['emp'] if frente else 0); g0, g1 = b.X0[o], esc(b.X0[o]); O = meio(b.W0[o], Rb @ b.W0[o], ar) if ar > 0 else b.W0[o]; alvo = g0 * (1 - ar) + g1 * ar
                if ar > 0: alvo = alvo + (Rb @ V(0, (.22 * c['ar'] + (.30 if frente else 0) * c['emp']) * P['L'], (.28 * c['emp'] * P['L'] if frente else 0))) * ar
                if w > 0: alvo = alvo + Rb @ (V(e * dp[0], dp[1], dp[2]) * P['L']) * w; O = meio(O, Rb @ rx(-28 * w) @ b.W0[o], w)
                fundo = (alvo + O @ P['loc'])[1]; alvo = alvo + V(0, max(0, -fundo), 0)
                if P['cad']:
                    c1, c2 = P['cad']; pa = W[b.pai[c1]]; reta = un(b.X0[o] - b.X0[c1]); dob = b.X0[c2] - b.X0[c1]; dob = dob - reta * (reta @ dob); gg = un(dob) if np.linalg.norm(dob) > .07 * P['L'] else V(0, 0, (np.sign(dob[2]) if abs(dob[2]) > .02 * P['L'] else -1 if b.quad else 1) or 1)
                    r1, r2, falta = dois_ossos(X[c1], alvo, b.off[c2], b.off[o], pa @ b.W0[b.pai[c1]].T @ gg, gg); W[c1], W[c2], W[o] = r1, r2, O; X[c2] = X[c1] + r1 @ b.off[c2]; X[o] = X[c2] + r2 @ b.off[o]; LL[c1], LL[c2], LL[o] = pa.T @ r1, r1.T @ r2, r2.T @ O
                    if ar < .02 and w == 0: piorpe = max(piorpe, falta / P['L'] * 100)
                else: dd = alvo - X[o]; m_ = .7 * max(P['L'], .1 * H); dd *= min(1, m_ / max(1e-9, np.linalg.norm(dd))); X[o] = X[o] + dd; W[o] = O; LL[o] = W[b.pai[o]].T @ O; solta[o] = 1
            # espera nas pontas
            we = float(max(suave(1 - f / 2.), suave((f - (n - 5)) / 4))); LL[b.raiz] = W[b.raiz]; Xq = X[b.raiz]; tl = {o: W[b.pai[o]].T @ (X[o] - X[b.pai[o]]) for o in solta}
            if we: LL = np.array([meio(LL[k], b.B[k], we) for k in range(b.n)]); Xq = Xq * (1 - we) + b.Bp[b.raiz] * we; tl = {o: a * (1 - we) + b.off[o] * we for o, a in tl.items()}
            Q.append(LL.copy()); Pz.append((Xq, tl)); Wm, Xm = W, X; vs, Js, Ws, ds = b.V[::4], b.m.Jv[::4], b.m.W[::4], b.dom[::4]; yy = np.zeros(len(vs))
            for q in range(4): j = Js[:, q]; yy += Ws[:, q] * (np.einsum('ni,ni->n', Wm[j][:, 1, :], vs - b.ref[j]) + Xm[j][:, 1])
            fica = ~np.isin(ds, [P['o'] for P in b.pes] or [-1]); baixo[f] = min(0, np.percentile(yy[fica], .4) if fica.any() else 0)
        falta_ = np.maximum(0, -.010 * H + np.minimum(0, 0) - baixo); falta_[[0, -1]] = 0
        if falta_.max() < .004 * H: break
        g = np.array([falta_[max(0, i - 2):i + 3].max() for i in range(n)]); g = np.convolve(np.pad(g, 2, 'edge'), [.1, .22, .36, .22, .1], 'valid'); g[:3] *= [0, .4, .8]; g[-3:] *= [.8, .4, 0]; lift += g
    A = np.array([[quat(m) for m in X_] for X_ in Q])
    for k in range(b.n):
        for i in range(1, n): A[i, k] = -A[i, k] if A[i, k] @ A[i - 1, k] < 0 else A[i, k]
        for _ in range(40 if k != b.raiz else 0):               # nenhum tranco: espalha giro rápido pelos vizinhos
            g = np.degrees(2 * np.arccos(np.clip(np.abs((A[1:, k] * A[:-1, k]).sum(1)), 0, 1))); i = np.nonzero(g > 30)[0]
            if not len(i): break
            m = np.zeros(n); [m.__setitem__(slice(max(1, j - 1), min(n - 1, j + 3)), 1) for j in i]; q = A[:, k].copy(); q[1:-1] = .25 * A[:-2, k] + .5 * A[1:-1, k] + .25 * A[2:, k]; q /= np.linalg.norm(q, axis=1, keepdims=True); A[:, k] = A[:, k] * (1 - m[:, None]) + q * m[:, None]; A[:, k] /= np.linalg.norm(A[:, k], axis=1, keepdims=True)
    g = np.degrees(2 * np.arccos(np.clip(np.abs((A[1:] * A[:-1]).sum(2)), 0, 1))); return A, Pz, dict(tranco=float(np.delete(g, b.raiz, 1).max()) if b.n > 1 else 0, raiz=float(g[:, b.raiz].max()), pe=piorpe, fundo=float(baixo.min() / H * 100))
def anc(b, k):
    r = []
    while b.pai[k] >= 0: k = b.pai[k]; r.append(k)
    return r
def at_t(b, qual, t): i0 = max(0, b.tc - 24); return i0 + (b.tc - i0) * float(np.clip(t + 1, 0, 1)) if t <= 0 else b.tc + (46 - b.tc) * float(np.clip(t * .8, 0, 1))
def poda(y, tol):
    """Só as chaves que fazem falta: o resto volta por interpolação dentro da tolerância."""
    n = len(y); fica = {0, n - 1}; pilha = [(0, n - 1)]
    while pilha:
        a, c = pilha.pop()
        if c - a < 2: continue
        u = np.arange(a + 1, c)[:, None]; r = y[a] + (y[c] - y[a]) * (u - a) / (c - a); e = np.abs(r / (np.maximum(np.linalg.norm(r, axis=1, keepdims=True), 1e-6) if y.shape[1] == 4 else 1) - y[a + 1:c]).max(1); i = int(e.argmax())
        if e[i] > tol: i += a + 1; fica.add(i); pilha += [(a, i), (i, c)]
    return sorted(fica) if len(fica) > 2 or np.abs(y[0] - y[-1]).max() > tol else [0]
b64 = lambda a: base64.b64encode(a.tobytes()).decode()
def faz(a):
    modelo, arq, tp, est, saida = a
    try:
        b = Mob(modelo, arq); tp = tp or tipo(b, modelo.split('/')[-1], est); out = dict(modelo=modelo, tipo=tp, clipes={}); med = {}
        for q, (imp, n) in CLIPES.items():
            A, Pz, m = anima(b, tp, q); os_ = []
            for k in range(b.n): i = poda(A[:, k], .0022); os_.append([b.nj[k], 'q', b64(np.array(i, 'u1')), b64(np.round(A[i, k] * 32767).astype('<i2'))])
            for nome, y in [(b.nj[b.raiz], np.array([p[0] for p in Pz]))] + [(b.nj[o], np.array([p[1][o] for p in Pz])) for o in Pz[0][1]]: i = poda(y, .0012); os_.append([nome, 'p', b64(np.array(i, 'u1')), b64(np.round(y[i] * 4096).astype('<i2'))])
            out['clipes'][q] = dict(fps=FPSR, n=n, impacto=imp / FPSR, ossos=os_); med[q] = m
        json.dump(out, open(os.path.join(saida, modelo.replace('/', '_') + '.json'), 'w', encoding='utf8'), separators=(',', ':')); return modelo, tp, med
    except Exception as e:
        import traceback; return modelo, '?', repr(e)[:90] + ' | ' + traceback.format_exc().splitlines()[-3].strip()[:120]
if __name__ == '__main__':
    import multiprocessing as mp, time, collections
    jogo, saida = sys.argv[1:3]; np_ = int(sys.argv[3]) if len(sys.argv) > 3 else 3; so = sys.argv[4:]; os.makedirs(saida, exist_ok=True); L = json.load(open(os.path.join(AQUI, 'elenco_jogo.json'), encoding='utf8')); t = time.time()
    L = [(m, os.path.join(jogo, m + '.glb'), tp, est, saida) for m, tp, est in L if not so or m in so]
    with mp.Pool(np_) as p: R = p.map(faz, L, chunksize=4)
    bons = [r for r in R if r[1] != '?']; [print('ERRO', r[0], r[2]) for r in R if r[1] == '?']; print(len(bons), 'de', len(R), 'em', round(time.time() - t), 's', dict(collections.Counter(r[1] for r in bons)))
    for q in CLIPES:
        for k in ('tranco', 'raiz', 'pe', 'fundo'): v = sorted(((r[2][q][k], r[0]) for r in bons), key=lambda x: -abs(x[0])); print(q, k, round(float(np.median([x[0] for x in v])), 1), [(round(x[0], 1), x[1]) for x in v[:4]])
