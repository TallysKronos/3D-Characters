"""Idle e walk proprios de cada NPC. uso: python npcs/passos.py nome [nome ...]
Acrescenta os clipes 'idle' e 'walk' a npcs/animados/<nome>.glb (rode leve/animar.py antes); rodar de novo troca os dois sem mexer nos outros. Os gestos saem da linha ANIMACAO da ficha de cada NPC, sem o objeto na mao.
Os dois repetem sem emenda. extras do walk: velocidade = m/s que casa com o passo; pisa = instante em que cada pe toca o chao.
Medidas: maos a partir do meio dos ombros, em bracos (x para fora do corpo, y para cima, -z para a frente); quadril e pes em pernas; giros em graus (para a esquerda, para a frente, inclina para a direita)."""
import sys, os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); NOMES = sys.argv[1:]
if len(NOMES) != 1: sys.exit(max([subprocess.run([sys.executable, __file__, n]).returncode for n in NOMES] or [1]))
NOME_ = NOMES[0]; GLB = os.path.join(AQUI, 'animados', NOME_+'.glb'); sys.argv = ['animar', GLB, GLB]
FONTE = open(os.path.join(AQUI, '..', 'leve', 'animar.py'), encoding='utf8').read(); corta = lambda a, b: FONTE[FONTE.index(a):FONTE.index(b)]
exec(FONTE[:FONTE.index('BX = next(')]); exec(corta('# ---------- tempo', '# -- escalar e rolar'))
if 'passos' in G.get('extras', {}):                    # tira o idle e o walk da vez anterior
    a_, b_, c_ = G['extras']['passos']; del G['accessors'][a_:], G['bufferViews'][b_:], BIN[c_:]; G['animations'] = [a for a in G['animations'] if a['name'] not in ('idle', 'walk')]
G.setdefault('extras', {})['passos'] = [len(G['accessors']), len(G['bufferViews']), len(BIN)]; ANTES = G['animations']

# ---------- o corpo por fora: onde a mao encosta
TR = de(*[k for k in ('hips', 'spine', 'chest', 'upperChest', 'leftShoulder', 'rightShoulder', 'leftUpperLeg', 'rightUpperLeg') if k in HB]); VT = VP[TR]-PEITO; CB = VP[de('head')]
def perto(y, *cond): return VT[(np.abs(VT[:, 1]-y*AR) < .045*ESC) & np.logical_and.reduce(cond)] if cond else VT[np.abs(VT[:, 1]-y*AR) < .045*ESC]
def frente(x, y): p = perto(y, np.abs(np.abs(VT[:, 0])-abs(x)*AR) < .06*ESC); return p[:, 2].min()/AR if len(p) else -.2
def costas(x, y): p = perto(y, np.abs(np.abs(VT[:, 0])-abs(x)*AR) < .06*ESC); return p[:, 2].max()/AR if len(p) else .2
def lado(y): p = perto(y, np.abs(VT[:, 2]) < .09*ESC); return np.abs(p[:, 0]).max()/AR
_c = CB[(np.abs(CB[:, 0]) < .03) & (CB[:, 2] < P0['head'][2]-.05*ESC)]; QX = (v3(0, _c[:, 1].min(), _c[:, 2].min())-PEITO)/AR      # queixo
_o = CB[(np.abs(CB[:, 1]-(QX[1]*AR+PEITO[1]+.085*ESC)) < .03) & (np.abs(CB[:, 2]-P0['head'][2]) < .05)]; OR = v3(np.abs(_o[:, 0]).max(), QX[1]*AR+.085*ESC, P0['head'][2]-PEITO[2])/AR
CIN = (P0['spine'][1]-PEITO[1])/AR; GR_ = .035*ESC/AR                                # altura da cintura; folga da palma
BASE.update(aponta_e=0., aponta_d=0.)                  # 1 = indicador esticado e os outros dedos fechados
def mao(k, p, md, mn, co=(.5, -.3, 1), dedos=18, abre=0., aponta=0.): e = v3(-1 if k == 'e' else 1, 1, 1); return {'mp_'+k: tuple(v3(*p)*e), 'md_'+k: tuple(v3(*md)*e), 'mn_'+k: tuple(v3(*mn)*e), 'co_'+k: tuple(v3(*co)*e), 'dedos_'+k: float(dedos), 'abre_'+k: float(abre), 'aponta_'+k: float(aponta)}
def solta(k, g=0., fora=0., curto=0., dedos=18):       # braco caido, g graus para a frente e 'fora' graus para longe do corpo
    s = -1 if k == 'e' else 1; o = v3(s*KS, 0, 0); R = rx(g)@rz(s*fora); Q = rx(g*1.25)@rz(s*fora); return {'mp_'+k: tuple(o+R@(v3(*BASE['mp_'+k])-o)*(1-curto)), 'md_'+k: tuple(Q@v3(*BASE['md_'+k])), 'mn_'+k: tuple(Q@v3(*BASE['mn_'+k])), 'co_'+k: BASE['co_'+k], 'dedos_'+k: float(dedos), 'abre_'+k: 0., 'aponta_'+k: 0.}
def quadril(k, y=0.): return mao(k, (lado(CIN+y)+.09, CIN+y+.02, -.02), (-.55, -.45, -.62), (-1, -.1, .75), (1, 0, .35), 62)
def atras(k, x=.12, y=-.08, d=0., co=(1, -.1, .55)): return mao(k, (x, CIN+y, costas(x, CIN+y)+GR_+.03+d), (-.85, -.35, .05), (0, 0, 1), co, 34)
def cinto(k, x=.17, y=-.06, d=0., dedos=26): return mao(k, (x, CIN+y, frente(x*.6, CIN+y)-GR_-.03-d), (-.88, -.42, -.06), (0, -.1, 1), (1, -.25, .25), dedos)
def peito(k, x=.24, y=-.36): return mao(k, (x, y, frente(x*.5, y)-GR_-.03), (-.92, .30, -.05), (0, 0, 1), (.9, -.7, .1), 12)
def palma(k, x=0., y=-.50, z=-.66, dedos=6): return mao(k, (KS+x, y, z), (.05, .12, -1), (-.25, 1, .1), (.6, -1, .3), dedos, 5)
def queixo(k): return mao(k, (.10, QX[1]-.20, QX[2]-GR_-.02), (-.32, .92, .06), (0, .1, 1), (.55, -1, -.1), 52)
def ouvido(k, d=.10): return mao(k, (OR[0]+d, OR[1]-.31, OR[2]-.05), (-.12, .97, .08), (-1, 0, 0), (1, -.6, -.1), 16)
def apoio(l, a=1., abre=.05, gira_=16):                # peso numa perna; a outra descansa aberta
    s = -1 if l == 'e' else 1; o = 'd' if l == 'e' else 'e'; return {'quad': (s*.050*a, -.014*a, .004), 'rq': (0, 0, -s*3.2*a), 'tr': (0, 0, s*5.*a), 'pe_'+o: (-s*abre, 0, -.05*a), 'rp_'+o: (s*(7+gira_*a), 0, 0), 'jo_'+o: (-s*.35, 0, -1)}
def aberto(a=.05, g=10): return dict(pe_e=(-a, 0, 0), pe_d=(a, 0, 0), rp_e=(7+g, 0, 0), rp_d=(-7-g, 0, 0), jo_e=(-.3, 0, -1), jo_d=(.3, 0, -1), quad=(0, -.012, 0))
def bate(g): return tuple((CALC-rx(g)@CALC)/LP)        # calcanhar no chao, ponta do pe erguida g graus
def soma(q, **k): return P(q, **{c: tuple(np.array(q[c])+np.array(v)) for c, v in k.items()})
R_ = dict(mouthSmileLeft=.45, mouthSmileRight=.45); SER = dict(browDownLeft=.35, browDownRight=.35)

# ---------- idle: (segundos, pose) ...; a ultima pose e a primeira
def aquarintore():                                     # oferece a vez: abaixa a mao ate o competidor e espera a resposta
    a = P(N, **apoio('e'), **quadril('d'), **solta('e', 3), cab=(0, 0, -1)); b = P(a, **palma('e', .02, -.42, -.60), tr=(-7, 4, -3), cab=(4, 5, -5), face=R_); c = soma(P(b, **palma('e', .02, -.50, -.66)), cab=(3, 2, -3)); return [(0, a), (2.2, soma(a, cab=(-9, 0, 1))), (3.2, b), (3.8, c), (5.2, soma(c, cab=(0, 2, 0))), (6.4, a), (8, a)]
def vaelith():                                         # acompanha a ave no ceu, oferece o braco e o recolhe
    a = P(N, **apoio('d'), **quadril('e'), **solta('d', 2)); o = soma(a, tr=(8, -4, 0), cab=(24, -17, 3)); b = P(soma(a, tr=(-6, -4, 0)), **mao('d', (KS+.42, -.06, -.50), (-.75, .05, -.62), (0, -1, 0), (1, -.7, .3), 58), cab=(-20, -11, 0)); return [(0, a), (1.5, o), (2.5, soma(o, cab=(-16, -2, -2))), (3.5, b), (5.2, soma(b, mp_d=(0, .03, 0), cab=(-4, -4, 0))), (6.4, P(a, cab=(-10, 0, 0), face=R_)), (7.4, a), (8, a)]
def pyrak():                                           # maos na cintura e uma risada que sacode os ombros
    a = P(N, **aberto(.07, 14), **quadril('e'), **quadril('d'), tr=(0, -3, 0), cab=(0, -2, 0)); r = [(3.2+.17*i, soma(a, tr=(0, -5+(4 if i % 2 else -2), 0), quad=(0, -.007 if i % 2 else 0, 0), cab=(0, -9+(4 if i % 2 else 0), 3))) for i in range(9)]; return [(0, a), (1.4, soma(a, cab=(14, 2, 2), tr=(4, 0, 0))), (2.6, soma(a, cab=(-4, 3, 0), tr=(0, 4, 0)))]+r+[(5.4, soma(a, cab=(-8, 5, -2))), (6.6, a), (8, a)]
def kharven():                                         # imovel como pedra; passa a ponta do dedo pelo sulco
    a = P(N, **aberto(.06, 8), **cinto('d', .15, -.05, .05), **cinto('e', .15, -.09), cab=(0, 3, 0), face=SER); g = lambda x: P(a, **mao('d', (x, -.30, -.56), (-.30, .28, -1), (-.2, -1, -.3), (.9, -.8, .2), 30, aponta=1), cab=(-10 if x > .2 else 0, 9, 0), tr=(-6 if x > .2 else 2, 4, 0)); return [(0, a), (2.4, soma(a, cab=(16, -2, 0))), (3.6, soma(a, cab=(2, 0, 0))), (4.6, g(.36)), (6.4, g(.02)), (7.0, g(.0)), (8.2, a), (9, a)]
def sylvara():                                         # conta os passos no calcanhar, para e olha para o lado
    a = P(N, **aberto(.02, 6), **solta('e', 26, 4, .22, 48), **solta('d', 26, 4, .22, 48), tr=(0, 4, 0), cab=(0, 3, 0)); o = []
    for i in range(16):
        k, x = ('e', -1) if i // 2 % 2 == 0 else ('d', 1); g = 24 if i % 2 else 0; p = soma(a, quad=(-x*.022, -.018 if not i % 2 else -.004, 0), tr=(x*4, 0, 0)); p['rq'] = (0, 0, x*2.); p['pe_'+k] = tuple(v3(*p['pe_'+k])+(BOLA-rx(-g)@BOLA)/LP); p['rp_'+k] = (p['rp_'+k][0], g, 0); p['face'] = dict(fala_U=.25) if i % 4 == 1 else dict(fala_I=.25) if i % 4 == 3 else {}; o.append((.25*i, p))
    b = P(soma(a, tr=(10, -4, 0), quad=(-.02, 0, 0)), **quadril('d'), **solta('e', 8), cab=(34, 6, 5), face=dict(R_, browInnerUp=.5, eyeWideLeft=.3, eyeWideRight=.3)); return o+[(4.0, a), (4.5, b), (5.9, soma(b, cab=(3, 4, 2))), (6.6, a), (7, o[0][1])]
def iskarel():                                         # confere a contagem no queixo, guarda a mao e cumprimenta
    a = P(N, **apoio('e', .5), **cinto('e', .10, .06), **queixo('d'), cab=(0, 6, 3), face=SER); c = P(a, **peito('d', .22, -.38), **solta('e', 4), cab=(0, 2, 0), face=R_); return [(0, a), (1.3, soma(a, cab=(12, 0, 0))), (2.6, soma(a, cab=(-10, 2, 0))), (3.6, a), (4.8, c), (5.6, soma(c, tr=(0, 11, 0), cab=(0, 14, 0))), (6.5, c), (7.8, a), (8.5, a)]
def voltrix():                                         # mao no fone, cabeca e pe no compasso (120 por minuto)
    o = []; a = P(N, **apoio('e', .8, .06), **ouvido('d', .12), **solta('e', 14, 4, .12, 40), cab=(0, 2, 5), face=R_)
    for i in range(24):
        g = 16 if i % 2 else 0; v = (6 if i % 8 < 4 else -6); p = soma(a, cab=(v, 0 if i % 2 else 8, 0), quad=(0, 0 if i % 2 else -.012, 0), tr=(v*.5, 0 if i % 2 else 3, 0)); p['pe_d'] = tuple(v3(*p['pe_d'])+v3(*bate(g))); p['rp_d'] = (p['rp_d'][0], -g, 0)
        u = min(1, max(0, min(i-9, 21-i)/4)); u = u*u*(3-2*u); pa_ = palma('e', .04, -.44, -.62); p.update({c: tuple(np.array(p[c])*(1-u)+np.array(v)*u) if isinstance(v, tuple) else p[c]*(1-u)+v*u for c, v in pa_.items()})
        o.append((.25*i, p))
    return o+[(6, o[0][1])]
def nocthar():                                         # ajeita os oculos e indica o banco
    a = P(N, **apoio('d', .6), **cinto('e', .12, .03), **solta('d', 2), cab=(0, 1, 1)); b = P(a, **mao('d', (.20, QX[1]-.13, QX[2]-GR_-.09), (-.38, .9, .16), (-.4, 0, 1), (.8, -1, -.1), 30, aponta=1), cab=(0, 7, 0)); c = P(soma(a, tr=(-8, 7, 0)), **mao('d', (KS+.32, -.62, -.52), (.45, -.30, -.85), (-.85, .75, -.2), (.6, -1, .4), 6, 4), cab=(-14, 9, 3), face=R_); return [(0, a), (1.6, a), (2.5, b), (3.2, soma(b, mp_d=(0, .025, 0), cab=(0, -5, 0))), (4.3, a), (5.3, c), (6.5, soma(c, cab=(6, -4, 0))), (7.6, a), (8.5, a)]
def auralis():                                         # vira a folha pela ponta e mostra a segunda linha
    a = P(N, **apoio('e', .5), **cinto('e', .14, -.02), **cinto('d', .14, .02, .05), cab=(0, 0, 0)); f = palma('e', -.14, -.46, -.56); b = P(a, **f, **mao('d', (.20, -.40, -.68), (-.55, -.1, -.85), (-.2, -1, 0), (1, -.6, .2), 34), cab=(6, 13, 0)); c = P(b, **mao('d', (.36, -.30, -.60), (-.1, .25, -.95), (-.6, .8, 0), (1, -.6, .2), 26), cab=(-3, 11, 0)); d = P(b, **mao('d', (.12, -.44, -.62), (-.65, -.35, -.7), (0, -1, .2), (1, -.6, .2), 40), cab=(4, 14, 0)); return [(0, a), (1.5, soma(a, cab=(-8, 0, 0))), (2.6, b), (3.4, c), (4.2, d), (5.2, P(d, cab=(0, 0, 0), face=R_)), (6.4, a), (8, a)]
def nexaris():                                         # maos para tras, em guarda; curva-se e tira a mao do caminho do filhote
    a = P(N, **aberto(.045, 9), **atras('e', .10), **atras('d', .10, -.05, .06), tr=(0, -3, 0), face=SER); b = P(a, **palma('d', -.10, -.78, -.52), quad=(0, -.07, .05), rq=(0, 14, 0), tr=(0, 14, 0), cab=(-4, 24, 0), face=dict(browInnerUp=.4)); c = P(b, **solta('d', -4), cab=(0, 20, 0)); return [(0, a), (1.5, soma(a, cab=(18, 0, 0))), (3.0, soma(a, cab=(-18, 0, 0))), (4.0, a), (5.2, b), (6.0, b), (6.8, c), (8.0, a), (9, a)]
def luma():                                            # aponta a semente no chao, abre a palma e espera (sem fala: so as maos)
    a = P(N, **apoio('d', .7, .03), **cinto('e', .14, -.02, 0, 16), **cinto('d', .14, .03, .05, 16), cab=(0, 1, 3), face=R_); b = P(soma(a, tr=(-6, 8, 0)), **mao('d', (KS+.16, -.52, -.62), (.10, -.72, -.72), (-.8, -.5, .4), (1, -.5, .3), 8, aponta=1), **solta('e', 6), cab=(-10, 22, 0)); c = P(soma(a, tr=(0, 3, 0)), **palma('d', -.06, -.42, -.62, 2), **palma('e', -.06, -.46, -.60, 2), cab=(0, -2, -5), face=dict(R_, browInnerUp=.5)); return [(0, a), (1.2, a), (2.1, b), (3.0, soma(b, mp_d=(0, -.04, -.02))), (3.9, c), (5.6, soma(c, cab=(0, 2, 10))), (6.8, a), (8, a)]
def rui():                                             # conta os embrulhos duas vezes e esconde um atras das costas
    a = P(N, **apoio('d', .9), **quadril('e'), **solta('d', 6), cab=(0, 0, 2), face=R_); t = lambda x, d: P(soma(a, tr=(-x*5, 5, 0)), **mao('d', (KS+x*.20, -.24-d, -.70), (0, -.30, -1), (-.2, -1, .2), (.9, -.7, .3), 34, aponta=1), cab=(-x*9, 13, 0)); o = [(0, a), (1.0, a)]
    for v in range(2):
        for i, x in enumerate((-1, 0, 1)): o += [(1.7+v*1.2+i*.4, t(x, 0)), (1.86+v*1.2+i*.4, t(x, .07))]
    e = P(soma(a, tr=(5, -2, 0)), **atras('d', .14), cab=(20, -3, 6), face=dict(R_, browOuterUpLeft=.6, browOuterUpRight=.6)); return o+[(4.7, e), (6.2, soma(e, cab=(-30, 0, -8))), (7.2, a), (8, a)]
def locutor():                                         # abre os bracos para a plateia, afasta o microfone e escuta o sino
    a = P(N, **apoio('e', .8), **solta('e', 6, 6), **quadril('d'), cab=(0, -1, 0), face=R_); b = P(a, **mao('e', (KS+.62, -.18, -.38), (.75, .35, -.5), (-.1, .9, -.5), (.6, -1, .4), 4, 7), **mao('d', (KS+.62, -.18, -.38), (.75, .35, -.5), (-.1, .9, -.5), (.6, -1, .4), 4, 7), tr=(0, -6, 0), cab=(0, -7, 0), face=dict(mouthSmileLeft=.9, mouthSmileRight=.9)); c = P(soma(a, tr=(-6, 5, 0)), **ouvido('d', .16), **solta('e', 6, 6), cab=(12, 4, 9), face=dict(eyeBlinkLeft=.9, eyeBlinkRight=.9, mouthSmileLeft=.4, mouthSmileRight=.4)); return [(0, a), (1.0, a), (1.9, b), (3.0, soma(b, cab=(12, 0, 0), mp_e=(0, .05, 0), mp_d=(0, .05, 0))), (4.4, c), (6.0, soma(c, cab=(0, 1, 2))), (7.2, a), (8, a)]
def marta():                                           # confere os lugares com os olhos e guarda os canhotos no bolso
    a = P(N, **apoio('e', .6), **cinto('e', .15, 0), **cinto('d', .15, .04, .05), cab=(0, 1, 0)); b = P(soma(a, tr=(5, 0, 0)), cab=(26, 1, 2), face=dict(browInnerUp=.3)); y = CIN-.20; c = P(soma(a, tr=(-3, 2, 0)), **mao('d', (lado(y)*.82+.05, y+.12, frente(.30, y)-GR_-.02), (-.15, -.95, .15), (-.3, 0, 1), (1, 0, .5), 14), cab=(-14, 17, 0)); return [(0, a), (1.3, b), (2.4, b), (3.3, soma(b, cab=(-46, 0, -4), tr=(-10, 0, 0))), (4.3, soma(b, cab=(-46, 0, -4), tr=(-10, 0, 0))), (5.3, c), (5.7, soma(c, mp_d=(0, -.05, 0))), (6.1, c), (7.2, P(a, face=R_)), (8, a)]
def filha():                                           # balanca o corpo, sobe na ponta dos pes e se abaixa para ver a linha da agua
    a = P(N, **aberto(.0, 2), **solta('e', 6, 10), **solta('d', 6, 10), face=R_); g = 26; ps = tuple((BOLA-rx(-g)@BOLA)/LP); s = P(a, quad=(0, ps[1]*.85, 0), pe_e=ps, pe_d=ps, rp_e=(9, g, 0), rp_d=(-9, g, 0), cab=(0, -8, 0), **solta('e', -8, 22), **solta('d', -8, 22)); v = lambda x: soma(a, rq=(x*9, 0, 0), tr=(x*16, 0, 0), cab=(x*10, -2, x*5)); b = P(a, quad=(0, -.24, .10), rq=(0, 22, 0), tr=(0, 16, 0), cab=(-3, 14, 9), **palma('e', 0, -.62, -.52, 30), **palma('d', 0, -.62, -.52, 30), face=dict(browInnerUp=.4)); return [(0, a), (.6, v(1)), (1.2, v(-1)), (1.8, v(1)), (2.4, a), (2.9, s), (3.5, s), (4.0, a), (4.8, b), (6.0, soma(b, cab=(5, 0, -16))), (6.9, a), (7.5, a)]

# ---------- walk: ta = quadros por ciclo (dois passos), pa = passo em pernas, bal = balanco do quadril, gin = ginga, sobe = altura do quique, larg = pes afastados, pon = ponta para fora, inc = tronco para a frente, tor = giro do peito, br = braco (frente, tras), fora, curto = cotovelo dobrado, fixo = maos que nao balancam
A_ = dict(ta=28, pa=.60, bal=.020, gin=1., sobe=.019, larg=0., pon=4, inc=3.5, tor=13, br=(26, 19), fora=0, curto=.03, dedos=24, cab=(0, 1, 0), fixo={}, face={}, du=.62)
WALK = dict(
    aquarintore=dict(ta=30, bal=.026, gin=1.2, larg=.012, br=(24, 20), dedos=30),
    vaelith=dict(ta=32, pa=.66, inc=1, br=(22, 20), curto=.02, cab=(0, -4, 0), gin=.9),
    pyrak=dict(ta=32, pa=.60, bal=.036, gin=1.5, sobe=.020, larg=.045, pon=12, inc=0, tor=17, br=(28, 20), fora=7, curto=.08, dedos=52, cab=(0, -3, 0)),
    kharven=dict(ta=36, pa=.60, bal=.034, gin=.8, sobe=.017, larg=.040, pon=9, inc=5, tor=9, br=(15, 12), fora=6, dedos=58, cab=(0, 5, 0), face=SER),
    sylvara=dict(ta=22, pa=.66, bal=.014, sobe=.020, inc=7, tor=17, br=(38, 34), curto=.20, dedos=50, du=.58, cab=(0, 2, 0)),
    iskarel=dict(ta=36, pa=.50, bal=.012, gin=.5, sobe=.014, inc=2, tor=5, br=(10, 8), fixo=dict(e=lambda: cinto('e', .12, .02)), cab=(0, 4, 0)),
    voltrix=dict(ta=30, pa=.62, bal=.034, gin=2., sobe=.026, larg=.015, pon=10, inc=-1, tor=20, br=(30, 26), curto=.12, dedos=42, cab=(0, 0, 0), face=R_, ritmo=5),
    nocthar=dict(ta=32, pa=.62, bal=.012, gin=.7, sobe=.017, larg=-.012, pon=6, inc=0, tor=7, br=(18, 14), fixo=dict(e=lambda: cinto('e', .12, .03))),
    auralis=dict(ta=30, pa=.60, bal=.026, gin=1.5, sobe=.017, larg=-.022, inc=-1, tor=9, br=(18, 16), cab=(0, -2, 0)),
    nexaris=dict(ta=32, pa=.62, bal=.014, gin=.6, sobe=.018, inc=-1, tor=5, pon=7, fixo=dict(e=lambda: atras('e', .10), d=lambda: atras('d', .10, -.05, .06)), cab=(0, 0, 0), face=SER),
    luma=dict(ta=26, pa=.62, bal=.020, gin=1.3, sobe=.026, inc=1, tor=14, br=(26, 26), fora=9, dedos=10, cab=(0, -3, 0), face=R_, ritmo=2),
    rui=dict(ta=26, pa=.64, bal=.026, gin=1.5, sobe=.021, pon=8, inc=1, tor=17, br=(32, 26), curto=.12, dedos=46, face=R_),
    locutor=dict(ta=30, pa=.62, bal=.028, gin=1.7, sobe=.020, inc=-3, tor=18, br=(34, 26), fora=12, curto=.06, dedos=12, cab=(0, -4, 0), face=R_),
    marta=dict(ta=30, pa=.54, bal=.018, sobe=.015, inc=3, tor=8, br=(16, 14), fixo=dict(d=lambda: cinto('d', .15, .04))),
    filha=dict(ta=20, pa=.62, bal=.022, gin=1.4, sobe=.040, inc=2, tor=18, br=(34, 32), fora=16, dedos=10, cab=(0, -5, 0), face=R_, ritmo=3, du=.56))
E_ = {**A_, 'ritmo': 0, **WALK[NOME_]}; TA, PA, DU = E_['ta'], E_['pa'], E_['du']
def anda(baixa=0.):
    o = []; e = E_; fx = {k: f() for k, f in e['fixo'].items()}
    for i in range(TA+1):
        f = (i % TA)/TA; ap = cs_(f-.31); at = cs_(2*(f-.16)); q = P(N, quad=(-e['bal']*ap, -.004-baixa-e['sobe']*(1+cs_(2*(f-.06))), 0), rq=(-6*cs_(f), 2, 2.6*e['gin']*ap), tr=(e['tor']*cs_(f), e['inc']+1.2*cs_(2*(f-.10)), -3.6*e['gin']*ap), cab=(e['cab'][0]+1.5*cs_(f), e['cab'][1]+1.2*at+e['ritmo']*at, e['cab'][2]+(.8+.4*e['ritmo'])*ap), face=e['face'])
        for k, d, s in (('e', 0., -1), ('d', .5, 1)):
            z, g = pe_andando((f+d) % 1); q['pe_'+k] = tuple(z/LP+v3(s*(e['larg']-.012), 0, 0)); q['rp_'+k] = (-s*e['pon'], g, 0); a = -cs_(f+d-.03); a_ = -cs_(f+d-.09)
            q.update(fx[k] if k in fx else solta(k, 4+(e['br'][0] if a > 0 else e['br'][1])*a, e['fora'], e['curto']*(1+.6*a_), e['dedos']))
        o.append(q)
    return np.arange(TA+1)/FPS, o

# ---------- acabamento: respiracao, piscadas, balanco do cabelo e perna que alcanca o chao
CAUDAS = [i for i, n in enumerate(NOME) if n.lower().startswith('cabelo_')]; _res = resolve
def resolve(q):
    l, *r = _res(q); l.update(q.get('cad', {}))
    for o, k, s in (('left', 'e', 1), ('right', 'd', -1)):
        a = q['aponta_'+k]
        if a > 0:
            for n_, d in enumerate(('Index', 'Middle', 'Ring', 'Little')):
                c = q['dedos_'+k]*(1-a)+(84 if n_ else 3)*a
                for j, m in (('Proximal', 1), ('Intermediate', 1.05), ('Distal', .75)): l[HB[o+d+j]] = rz(s*c*m*(1+.04*n_))
            h = max(0, q['dedos_'+k]*(1-a)+76*a-14)*.62
            for j, m in (('Proximal', .5), ('Intermediate', .8), ('Distal', .9)): l[HB[o+'Thumb'+j]] = ry(s*h*m)@rz(s*h*.5*m)
    return (l, *r)
def balanca(x, qs, ciclico=True):                      # cada elo da cauda atrasa em relacao ao anterior e responde ao giro da cabeca e ao passo
    n = len(qs)-1; dt = x[1]-x[0]
    if not CAUDAS: return
    W_ = [_res(q)[3]['head'] for q in qs]; H_ = [_res(q)[1] for q in qs]; yaw = np.array([math.degrees(math.atan2(w[0, 2], w[2, 2])) for w in W_]); rol = np.array([math.degrees(math.asin(np.clip(w[1, 0], -1, 1))) for w in W_]); arf = np.array([math.degrees(math.asin(np.clip(w[2, 1], -1, 1))) for w in W_]); alt = np.array([h[1] for h in H_])/LP*400
    def mola(a, f0=1.5, z=.32):                        # mola amortecida; roda o ciclo ate estabilizar
        p, v, o = a[0], 0., []; w = TAU*f0; m = 4
        for i in range(n*6):
            for _ in range(m): v += ((a[i % n]-p)*w*w-2*z*w*v)*dt/m; p += v*dt/m
            o.append(p)
        o = o[-n:]; return np.array([o[-1]]+o[:-1]+[o[-1]])
    for c in CAUDAS:
        j = int(NOME[c].rsplit('_', 1)[1]); f0 = 1.7/(1+.22*j); g = .42; dy, dr, da, dv = ((mola(a, f0)-a)*g for a in (yaw, rol, arf, alt))
        for i, q in enumerate(qs): q.setdefault('cad', {})[c] = rz(float(np.clip(dr[i]+dy[i]*.6, -16, 16)))@rx(float(np.clip(da[i]+dv[i], -14, 14)))
def arco(ks):                                          # mao que vai de cima para baixo (ou volta) passa pela frente, sem virar de repente
    o = [ks[0]]
    for (ta, a), (tb, b) in zip(ks, ks[1:]):
        m = None
        for k in 'ed':
            u, v = un(v3(*a['md_'+k])), un(v3(*b['md_'+k]))
            if u@v < -.35: m = m or {c: a[c] if c == 'face' else tuple((np.array(a[c])+np.array(b[c]))/2) if isinstance(a[c], tuple) else (a[c]+b[c])/2 for c in BASE}; m['md_'+k] = tuple(un(un(u+v+v3(0, 0, -.9)))); n = un(un(v3(*a['mn_'+k]))+un(v3(*b['mn_'+k]))+v3(-1e-3 if k == 'd' else 1e-3, 0, 0)); m['mn_'+k] = tuple(n)
        if m: o.append(((ta+tb)/2, m))
        o.append((tb, b))
    return o
def idle():
    x, o = quadros(arco(globals()[NOME_]())); T = x[-1]; nr = max(1, round(T/3.4)); pi = [.9+k*T/max(1, round(T/2.9)) for k in range(max(1, round(T/2.9)))]
    for t, q in zip(x, o):
        r = (1-cs_(nr*t/T))/2; b = pisca(t, *pi); q['tr'] = (q['tr'][0], q['tr'][1]-2.*r, q['tr'][2]+.5*sn_(t/T)); q['cab'] = (q['cab'][0], q['cab'][1]+1.2*r, q['cab'][2]); q['quad'] = (q['quad'][0], q['quad'][1]-.004*r, q['quad'][2]); q['face'] = dict(q['face'], eyeBlinkLeft=max(b, q['face'].get('eyeBlinkLeft', 0)), eyeBlinkRight=max(b, q['face'].get('eyeBlinkRight', 0)))
        for k in 'ed': m = q['mp_'+k]; q['mp_'+k] = (m[0], m[1]+.006*r, m[2])
    d = 0.
    while solta_pe(o) > .0015 and d < .08: d += .004; [q.__setitem__('quad', (q['quad'][0], q['quad'][1]-.004, q['quad'][2])) for q in o]
    for q in o:                                        # na ponta do pe, a sola curva nao pode furar o chao
        V = pele(*resolve(q)[:2])
        for l, k in (('left', 'e'), ('right', 'd')):
            y = V[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]; q['pe_'+k] = (p[0], p[1]-min(0, y)/LP, p[2])
    return x, o
ID = idle(); BX = next((b for b in np.arange(0, .09, .006) if solta_pe(anda(b)[1]) < .0015), .09); WK = assenta(anda(BX)); VEL = PA*LP/(DU*TA/FPS); balanca(*ID); balanca(*WK)
CLIPES = dict(idle=(ID, dict(repete=True)), walk=(WK, dict(repete=True, velocidade=round(float(VEL), 3), pisa=dict(esquerdo=0., direito=round(TA/FPS/2, 3)))))
_w = corta('# ---------- escrita', 'sen = pele('); assert _w.count("G['animations'] = []") == 1 and _w.count('| set(CAD))') == 1
exec(_w.replace("G['animations'] = []", "G['animations'] = list(ANTES)").replace('| set(CAD))', '| set(CAD) | set(CAUDAS))'))

# ---------- conferencia
for n_, (x_, qs_) in (('idle', ID), ('walk', WK)):
    R = [resolve(q) for q in qs_]; V_ = [pele(*r[:2]) for r in R]; so = [v[de(l+'Foot', l+'Toes')][:, 1].min()*1000 for v in V_ for l in ('left', 'right')]; gi = np.array([math.degrees(math.acos(np.clip((np.trace(a[3][l].T@b[3][l])-1)/2, -1, 1))) for l in ('leftHand', 'rightHand') for a, b in zip(R, R[1:])]); al = max(1000*np.linalg.norm(r[2][l+'Hand']-(r[2]['chest']+r[3]['chest']@(PEITO-P0['chest'])+r[3]['chest']@v3(*q['mp_'+k])*AR)) for r, q in zip(R, qs_) for l, k in (('left', 'e'), ('right', 'd')))
    print('%-12s %-4s %.2fs  pe fora %.1f mm  sola %.1f a %.1f mm  emenda %.2f mm  mao nao alcanca %.0f mm  mao gira ate %.0f graus/quadro (%.1fs)%s' % (NOME_, n_, x_[-1], solta_pe(qs_)*1000, min(so), max(so), np.abs(V_[0]-V_[-1]).max()*1000, al, gi.max(), x_[int(gi.argmax()) % (len(x_)-1)], '  %.2f m/s' % VEL if n_ == 'walk' else ''))
