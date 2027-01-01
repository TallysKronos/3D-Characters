"""Exemplos de cavernas e ruinas. familia(...) faz o conjunto inteiro de pecas com uma pintura so: troque nome, cores e desenhos.
 python receitas_masmorra.py            monta uma sala de cada tema: _prova/masmorra_<tema>.jpg"""
from masmorra import *; from receitas_itens import P, S, B, Fx, Rp, J
from receitas_natureza import fendas, manchas, tufos; from receitas_cenario import F, pedras, ladrilho, aneis, ripas, deitadas
GRUTA, RUINA, MEC = [BASES[k][1].split() for k in ('gruta', 'ruina', 'mecanismo')]
def familia(base, nome, cores, pinta, enfeita={}, formas=(), **k):
    """uma receita por forma. enfeita = {forma: funcao}. Forma com numero no fim (parede-2) sai com outro amassado"""
    def um(f): n = f[-1:].isdigit(); return lambda: base(f'{nome}-{f}', cores, f[:-2] if n else f, pinta, enfeita.get(f), **({} if base is mecanismo else dict(k=int(f[-1]) if n else 1)), **k)
    return [um(f) for f in formas]
# ---- enfeites que seguem a rocha
def rente(o, x, z, fora=.04):
    """ponto na frente da parede de rocha, na altura z"""
    V = np.vstack([p['V'] for p in o.P if p['area'] in ('parede', 'topo')]); V = V[V[:, 1] < .05]; d = np.hypot(V[:, 0]-x, V[:, 2]-z); i = d.argsort()[:4]; w = 1/(d[i]+.05); return np.array([x, (V[i, 1]*w).sum()/w.sum()-fora, z])
def raizes(*xs):
    def f(o):
        for i, x in enumerate(xs):
            fim = (.5, 1.2, .8, 1.5)[i % 4]; zs = np.linspace(2.62, fim, 7); o.tubo([rente(o, x+.10*np.sin(z*3+i*2), min(z, 2.55), .05)+[0, 0, .05*(z > 2.6)] for z in zs], [.075, .055, .035, .008], 6, cor='#7a5236', m=12)
            z = (fim+2.6)/2; a = rente(o, x+.10*np.sin(z*3+i*2), z, .05); b = rente(o, x+(.30 if i % 2 else -.30), z-.45, .05); o.tubo([a, (a+b)/2+[0, -.03, .05], b], [.035, .02, .005], 5, cor='#7a5236', m=6)
    return f
def cristais(*L, cor='c'): return lambda o: [o.torno([(0, r*.7), (h*.62, r), (h, .001)], 6, rente(o, x, z, -.05) if z > .3 else (x, -.62, 0), (dx, -.75 if z > .3 else -.25, .9), cor=cor) for x, z, h, r, dx in L]
def escora(o): [o.caixa((.20, .20, 2.44), (x, -.62, 0), cor='madeira', ch=.03) for x in (-.80, .80)]; o.caixa((2.0, .24, .20), (0, -.62, 2.40), cor='madeira', ch=.03); [o.viga((k*.80, -.62, 1.95), (k*.42, -.62, 2.42), .06, None, '#8a5a31', 4) for k in (-1, 1)]; o.bola((.55, -.62, 2.16), .09, 'c'); o.viga((.55, -.62, 2.22), (.55, -.62, 2.42), .015, None, 'noite', 4)
def trilho(o): [o.caixa((1.15, .16, .05), (0, y, PISO+.02), cor='madeira', ch=.01) for y in (-.8, -.4, 0, .4, .8)]; [o.caixa((.06, 2, .07), (x, 0, PISO+.06), cor='prata', ch=.01) for x in (-.38, .38)]
def lascas(o): [o.torno([(0, r*.7), (h*.6, r), (h, .001)], 6, (x, y, PISO-.02), (dx, -.2, .9), cor='c') for x, y, h, r, dx in ((.55, .50, .42, .08, .3), (.72, .38, .26, .06, .6), (-.62, -.48, .32, .07, -.4), (-.48, -.62, .18, .05, .2))]
def cogumelos(o): [(o.torno([(0, .035*t), (.16*t, .03*t)], 6, (x, y, PISO), cor='creme'), o.torno([(0, .03*t), (.01, .13*t), (.07*t, .10*t), (.11*t, .002)], 8, (x, y, PISO+.14*t), cor='c')) for x, y, t in ((.55, .45, 1.5), (.75, .30, 1.0), (-.60, -.50, 1.2), (-.42, -.62, .8))]
# ---- pinturas: valem para a familia inteira. Na rocha, desenho que repete usa numero par de vezes, para fechar na emenda
camada = lambda *L: [lambda p, y=y, c=c, i=i: p.beira(y, c, 'onda', 8, .05, tinta=0, fase=i*.5) for i, (y, c) in enumerate(L)]
RAIZES = J(P('parede', *camada((.34, '#8a6a4c'), (.60, '#75583f'), (.84, '#5f8a42')), fendas('#553d2c', 8, 4)), P('chao', tufos('#5d8a3c', 30, .045), manchas('#c9e07a', 8, .022)), P('teto', manchas('#57402f', 12, .06)), P('topo', tufos('#8fc45a', 22, .05)))
SAFIRA = J(P('parede', *camada((.30, '#4470c2'), (.55, '#3a5fae'), (.82, '#2f4d93')), *[lambda p, x=x, y=y: p.simb('brilho', x, y, .012, 'c', 0) for x, y in ((.08, .3), (.2, .7), (.34, .22), (.42, .62), (.58, .4), (.66, .78), (.8, .25), (.93, .6))]), P('chao', manchas('#a9c8ff', 12, .05), fendas('#4a69b0', 5, 4)), P('teto', manchas('#28407c', 10, .07)), P('topo', manchas('c', 9, .03, nome='brilho')))
ECO = J(P('parede', *camada((.28, '#7d6d88'), (.52, '#90809b'), (.78, '#6c5d78')), fendas('#4a3d56', 8, 4), *[lambda p, x=x: p.traco([(x, .10), (x+.02, .25), (x-.015, .40), (x+.03, .56)], 'c', 7) for x in (.17, .40, .65, .88)]), P('chao', F('#9a8a80'), manchas('#857568', 16, .05)), P('teto', manchas('#4a3d56', 12, .06)), P('topo', manchas('#8a7b95', 12, .05)))
CATACUMBA = J(P('frente', pedras('#8379a6', 4, 7, 3)), P('costas', pedras('#8379a6', 4, 7, 3)), P('topo', ladrilho('#8f86b0', 4), S('lua', .5, .5, .10, 'c', 4)), P('lado', pedras('a', 3, 3, 3)), P('coluna', ripas('#6a6090', 8, 4), Fx(.06, .16, 'c'), Fx(.84, .94, 'c')))
SOL = J(P('frente', pedras('#e6c68a', 4, 7, 3), Fx(.40, .54, 'c'), Rp('sol', .47, .030, 'creme', 8)), P('costas', pedras('#e6c68a', 4, 7, 3)), P('topo', ladrilho('#ecd3a0', 4), S('sol', .5, .5, .13, 'c', 4)), P('lado', pedras('a', 3, 3, 3)), P('coluna', ripas('#cfa868', 10, 4), Fx(.10, .22, 'c'), Rp('losango', .16, .030, 'creme', 8), Fx(.80, .90, 'd')))
def selo_(nome, c1, c2, c3): return lambda p: (aneis(c1, c2, c1)(p), [p.simb('losango', .5+.40*np.sin(a), .5-.40*np.cos(a), .035, c3, 4, np.degrees(-a)) for a in np.arange(12)*np.pi/6], p.simb(nome, .5, .5, .15, c3, 5))
MLUA = J(P('frente', F('a'), pedras('#7468a0', 3, 5, 3), S('lua', .5, .30, .10, 'c', 4), B(.90, 'b', 'dente', 8, .06)), P('disco', selo_('lua', '#4a3f78', '#6f63a0', 'c')), P('corpo', Fx(.06, .12, 'c'), ripas('#5f5490', 8, 4), Fx(.88, .94, 'c')), P('cristal', B(.55, '#c9fbff', 'dente', 6, .10, True)))
MSOL = J(P('frente', F('a'), pedras('#e2bd7c', 3, 5, 3), S('sol', .5, .30, .12, 'c', 4), B(.90, 'd', 'dente', 8, .06)), P('disco', selo_('sol', '#d99a3a', '#f4dca8', '#fff3c9')), P('corpo', Fx(.06, .14, 'd'), Fx(.16, .20, 'c'), Fx(.88, .94, 'd')), P('cristal', B(.55, '#ffe58a', 'chama', 7, .20, True)))
CR = '#9a7b5c #5f4836 #ffb05a #7fae55'; CS = '#5584d6 #2c4785 #a8f0ff #7fa6ea'; CE = '#8a7a94 #4f4260 #6fe6f0 #a597ae'; CC = '#978dba #6a6090 #ffd97a #4a3f6b'; CO = '#efd49c #c99a58 #e5803a #8f5a34'
def todas():
    return [
    *familia(gruta, 'raizes', CR, RAIZES, {'parede': raizes(-.55, .30), 'parede-2': raizes(.05, .62, -.62), 'boca': raizes(-.84, .84), 'chao-2': cogumelos}, [*GRUTA, 'parede-2', 'chao-2'], musgo=True),
    *familia(gruta, 'safira', CS, SAFIRA, {'parede': cristais((-.45, 0, .85, .13, -.35), (-.22, 0, .55, .10, .25), (.5, 1.5, .40, .08, .3)), 'parede-2': cristais((.50, 0, .70, .12, .3), (.72, 0, .45, .09, .5), (-.4, 1.25, .45, .09, -.3), (-.25, 1.45, .30, .06, .2)), 'chao-2': lascas}, [*GRUTA, 'parede-2', 'chao-2']),
    *familia(gruta, 'eco', CE, ECO, {'parede-2': escora, 'boca': lambda o: (o.caixa((1.75, .22, .20), (0, -.66, 2.12), cor='madeira', ch=.03), [o.caixa((.20, .20, 2.14), (x, -.66, 0), cor='madeira', ch=.03) for x in (-.76, .76)]), 'chao-2': trilho}, [*GRUTA, 'parede-2', 'chao-2']),
    *familia(ruina, 'catacumba', CC, CATACUMBA, {'nicho': lambda o: (o.bola((0, .0, .78), .15, 'creme', 9), [o.bola((x, -.13, .80), .035, 'noite', 6) for x in (-.06, .06)], o.caixa((.14, .12, .09), (0, -.06, .62), cor='creme', ch=.02)), 'parede': lambda o: o.placa(SIMB['lua']*.20, .05, .03, .02, cor='c', onde=(-.10, -.17, 2.05), passo=.2)}, RUINA),
    *familia(ruina, 'ruina-sol', CO, SOL, {'arco': lambda o: o.placa(SIMB['sol']*.20, .06, .03, .02, cor='c', onde=(0, -.26, 2.27), passo=.2), 'nicho': lambda o: (o.torno([(0, .09), (.10, .16), (.26, .13), (.32, .07), (.38, .09)], 10, (0, -.02, .62), cor='c'),)}, RUINA),
    *familia(mecanismo, 'mec-lua', '#8a7fb8 #6a6090 #7fe8f0 #c9b06a', MLUA, {}, MEC),
    *familia(mecanismo, 'mec-sol', '#efd49c #c99a58 #ff9a3a #8f5a34', MSOL, {'totem': lambda o: o.placa(SIMB['sol']*.17, .05, .03, .02, cor='c', onde=(0, -.10, 2.22), passo=.2)}, MEC),
    ]
# ---- salas montadas: (peca, x, y, giro, altura), em quadras de 2 m
def salas():
    from functools import lru_cache
    T = todas(); nomes = [f'{n}-{f}' for n, L in (('raizes', [*GRUTA, 'parede-2', 'chao-2']), ('safira', [*GRUTA, 'parede-2', 'chao-2']), ('eco', [*GRUTA, 'parede-2', 'chao-2']), ('catacumba', RUINA), ('ruina-sol', RUINA), ('mec-lua', MEC), ('mec-sol', MEC)) for f in L]; q = lru_cache(None)(lambda n: T[nomes.index(n)]())
    def caverna(t, m, *extra): g = lambda f: q(f'{t}-{f}'); return [*[(g('chao-2' if (x, y) in extra else 'chao'), x, y, 0 if (x, y) in extra else 90*((x+y)//2 % 4)) for x in (0, 2, 4, 6) for y in (0, -2, -4) if (x, y) != (2, -4)], (g('canto'), -1, 1, 0), (g('parede-2'), 2, 1, 0), (g('boca'), 4, 1, 0), (g('parede'), 6, 1, 0), (g('parede'), -1, -2, 90), (g('parede-2'), -1, -4, 90), (g('abismo'), 2, -3, 0), (g('abismo'), 1, -4, 90), (g('abismo'), 3, -4, -90), (g('ponte'), 2, -4, 0), (g('coluna'), 6.1, -3.9, 0), (g('rampa'), 8, -2, 0), *m]
    def ruinas(t, m): r = lambda f: q(f'{t}-{f}'); M = lambda f: q(f'{m}-{f}'); return [*[(r('chao-quebrado' if (x, y) == (4, -2) else 'chao'), x, y, 0) for x in (0, 2, 4, 6) for y in (0, -2, -4) if (x, y) != (2, -4)], (r('parede'), 0, 1, 0), (r('nicho'), 2, 1, 0), (r('arco'), 4, 1, 0), (M('porta'), 4, 1, 0), (r('parede'), 6, 1, 0), (r('parede'), -1, 0, 90), (r('caida'), -1, -2, 90), (r('canto'), -1, 1, 0), (r('canto'), 7, 1, 0), (r('abismo'), 2, -3, 0), (r('abismo'), 1, -4, 90), (r('abismo'), 3, -4, -90), (r('ponte'), 2, -4, 0), (r('coluna'), 5, -3.2, 0), (r('coluna-caida'), 0, -4, 0), (r('escada'), 8, -2, 0), (r('bloco'), 8, 0, 0), (M('altar'), 2, .1, 0, PISO), (M('selo'), 4, -.5, 0, PISO), (M('braseiro'), .1, .1, 0, PISO), (M('placa'), 6.1, -2.1, 0, PISO), (M('alavanca'), 6.3, -4, 0, PISO), (M('pedestal'), 0, -2, 0, PISO), (M('tocha'), 6.2, .84, 0, 1.55), (M('totem'), 8, .3, 0, PISO+1.3)]
    return dict(raizes=lambda: caverna('raizes', [(q('mec-lua-totem'), .2, -3.8, 0, PISO), (q('mec-lua-selo'), 4, -2, 0, PISO+.05)], (0, 0), (6, 0)), safira=lambda: caverna('safira', [(q('mec-lua-cristal'), 0, -.2, 0, PISO), (q('mec-lua-pedestal'), 4, -2, 0, PISO)], (6, 0), (0, -2)), eco=lambda: caverna('eco', [(q('mec-lua-cristal-partido'), .2, -.2, 0, PISO), (q('mec-sol-grade'), 4, 1, 0), (q('mec-sol-alavanca'), 2.3, -.4, 0, PISO)], (4, 0), (4, -2), (4, -4)), catacumba=lambda: ruinas('catacumba', 'mec-lua'), sol=lambda: ruinas('ruina-sol', 'mec-sol'))
def _sala(n): cena(salas()[n](), ang=24, alto=38, arq=f'{AQ}/_prova/masmorra_{n}.jpg'); return n
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: print('salas:', *ex.map(_sala, sys.argv[1:] or ['raizes', 'safira', 'eco', 'catacumba', 'sol']))
