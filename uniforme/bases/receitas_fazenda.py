"""Exemplos da fazenda em cinco temas: pomar, bosque, lagoa, neve e luar. conjunto(...) faz as pecas de um tema inteiro.
 python receitas_fazenda.py [tema]     monta uma fazendinha de cada tema: _prova/fazenda_<tema>.jpg"""
from fazenda import *; from receitas_itens import P, S, B, Fx, Rp, J
from receitas_natureza import manchas, tufos, casca, nervura; from receitas_cenario import F, ripas, listras
def um(base, nome, cores, forma, pinta=None, enfeita=None): return lambda: base(nome, cores, forma, pinta, enfeita)
# ---- pinceis da fazenda
palha = lambda c='#d9a441', c2='#fbe3a0': lambda p: (tufos(c, 46, .05, 3)(p), tufos(c2, 26, .04, 8)(p))
gelo = lambda c='#a9c6e0', n=6, m=12: lambda p: [(p.traco([(-.1, j/n), (1.1, j/n)], c, 5), [p.traco([((i+.5*(j % 2))/m, j/n), ((i+.5*(j % 2))/m, (j+1)/n)], c, 5) for i in range(m+1)]) for j in range(1, n)]
def onda_(c='#ffffff', n=3): return lambda p: [p.traco([(.5+np.cos(a)*r, .5+np.sin(a)*r) for a in np.linspace(g, g+1.5, 12)], c, 7) for r, g in [(.12+.11*i, i*1.9+k*np.pi) for i in range(n) for k in (0, 1)]]
almofadado = lambda nome, c='creme', fio='b': lambda p: (p.simb('disco', .5, .5, .47, fio, 0), p.simb('disco', .5, .5, .43, 'c', 0), [p.simb(nome, .5+.27*np.cos(a), .5+.27*np.sin(a), .07, c, 0) for a in np.arange(6)*np.pi/3+.3], p.simb(nome, .5, .5, .10, c, 0))
comida = lambda c: lambda p: (p.fundo(c), manchas('b', 20, .05)(p), manchas('creme', 14, .025, 9)(p))
veio = lambda c, n=12: lambda p: (ripas(c, n, 3)(p), casca(c, n, 3)(p))
emblema = lambda nome, r=.17, c='c': lambda o: o.placa(SIMB[nome]*r, .035, .02, .015, cor=c, onde=np.array(o.E['porta'])+[0, -.07, .10], passo=.2)
# ---- trato: a cor do detalhe muda com o uso: agua, comida ou tecido
TRATO = BASES['trato'][1].split(); DIA = 'comedouro comedouro-cheio bebedouro bebedouro-cheio almofada cesto cama bola arranhador plaquinha'.split()
def tratos(tema, a, b, d, simb, agua='#4fb6ea', racao='#c9793a', pano='#e5604d', formas=DIA, corpo=None):
    """a = louca ou tecido claro, b = segunda, d = madeira. simb = desenho do tema, na louca, na almofada e na placa"""
    def r(f):
        q = f.replace('-cheio', ''); seca = f in ('bebedouro', 'comedouro'); c = agua if q == 'bebedouro' else racao if q in ('comedouro', 'cocho') else '#e9bd55' if q in ('manjedoura', 'fardo') else pano; ca = {'fardo': '#eecb6b', 'cocho': d, 'plaquinha': '#f2dcae', 'plaquinha-ovo': '#f6ead0', 'argola': pano, 'cama': d, 'cesto': '#d9a765'}.get(q, a); cb = {'cesto': '#a8763f', 'fardo': '#c99a3a'}.get(q, b)
        topo = F(ca) if seca else onda_() if q == 'bebedouro' else comida(c) if q in ('comedouro', 'cocho') else (lambda p: (palha()(p))) if q == 'manjedoura' else (lambda p: (p.fundo('#eecb6b'), [p.traco([(.5+np.cos(x)*.44*x/25, .5+np.sin(x)*.44*x/25) for x in np.linspace(0, 25, 120)], '#c08f35', 6)])) if q == 'fardo' else almofadado(simb)
        faixa = {'comedouro': J(P('corpo', Fx(.84, .95, 'b'), Rp('pata', .66, .034, 'b', 7))), 'bebedouro': P('corpo', Fx(.10, .18, 'b'), Rp(simb, .30, .022, 'b', 10), Fx(.86, .96, 'b')), 'cocho': P('corpo', veio('b', 8)), 'fardo': P('corpo', casca('#c99a3a', 22, 4)), 'almofada': P('corpo', listras('b', 16)), 'cesto': P('corpo', *[lambda p, j=j, i=i: p.simb('disco', (i+.5*(j % 2))/18, .08+j*.17, .024, 'b', 3, 0, .55) for j in range(6) for i in range(19)]), 'bola': P('corpo', listras('b', 4)), 'corda': P('corpo', listras('#e8d9b8', 3)), 'arranhador': P('corpo', Fx(.30, .62, 'b')), 'argola': P('corpo', *[lambda p, i=i: p.faixa(i/8, (i+.5)/8, 'creme', 0) for i in range(8)]), 'tunel': P('corpo', *[lambda p, i=i: p.faixa(i/8, (i+.5)/8, 'b', 0) for i in range(8)]), 'gangorra': P('corpo', listras('b', 6))}.get(q, lambda o: None)
        frente = {'plaquinha': (F(ca), lambda p: p.simb(simb, .17, .5, .07, 'c', 5), lambda p: [p.traco([(.32, y), (.84, y+.01)], '#c9a86c', 5) for y in (.42, .60)]), 'plaquinha-ovo': (F(ca), manchas('b', 12, .045), lambda p: p.simb(simb, .5, .42, .07, 'c', 5), lambda p: p.traco([(.36, .66), (.64, .66)], '#b08a55', 6)), 'gangorra': (F('a'), *[lambda p, x=x: p.simb('pata', x, .5, .05, 'b', 3, 90) for x in (.14, .34, .66, .86)]), 'cama': (F(ca), veio('tinta', 5))}.get(q, (F(ca),))
        return um(trato, f'{tema}-{f}', f'{ca} {cb} {c} {d}', f, J(P('topo', topo), faixa, P('frente', *frente), P('poste', casca('tinta', 7, 3)) if q not in ('bebedouro',) else P('poste', Fx(.45, .55, 'b'))), (lambda o: o.placa(SIMB[simb]*.14, .04, .02, .015, cor='creme', onde=(0, .81, .88), passo=.2)) if q == 'cama' else None)
    return [r(f) for f in formas]
def cercas(tema, a, b, c, d, formas, pinta): return [um(cercado, f'{tema}-{f}', f'{a} {b} {c} {d}', f, J(P('poste', casca('tinta', 6, 3)), pinta)) for f in formas]
def todas():
    N, H = (lambda *a: um(ninho, *a)), (lambda *a: um(casinha, *a))
    return [
    # ---- pomar: madeira mel, telha vermelha e macieira
    N('pomar-galho', '#a06d3f #7a4f2c #e8bf5e #c28d55', 'galho', J(P('borda', casca('#5d3a20', 14, 4)), P('cama', palha()))),
    N('pomar-palha', '#eac468 #c9963c #fbe49c #a8763f', 'palha', J(P('borda', lambda p: [p.traco([(i/30, -.1), (i/30+.05, 1.1)], '#b8832f', 5) for i in range(-2, 31)]), P('cama', palha('#cf9c3a', '#fff0bd')))),
    N('pomar-flor', '#ffc2d4 #e57a9c #fff0b8 #6fae4e', 'flor', J(P('folha', B(.55, '#ff9dbb', 'onda', 2, .10), *[lambda p, x=x: p.traco([(.5, 1.05), (x, .30)], '#e57a9c', 5) for x in (.25, .5, .75)]), P('cama', F('#ffe38a'), manchas('#f0b03e', 30, .035)), P('base', listras('#4e8a3a', 8)))),
    H('pomar-chale', '#f6e3bd #c98f55 #f6c445 #8a5632', 'chale', J(P('frente', veio('#d2b27c', 9)), P('lado', ripas('#d2b27c', 9, 4), Fx(.86, 1.1, '#c98f55')), P('telhado', F('#d9503f'), lambda p: [p.beira(y, ('#c23f35', '#e0604a')[i % 2], 'arco', 12, .09, fase=.5*(i % 2)) for i, y in enumerate(np.linspace(.12, .88, 6))]), P('chao', palha())), emblema('coracao')),
    H('pomar-redonda', '#f7ead0 #d8a13f #e5604d #8a5632', 'redonda', J(P('lado', B(.72, '#b9a58c', 'onda', 10, .05), *[S('disco', x, .85+.05*(i % 2), .025, '#93806c', 4) for i, x in enumerate(np.arange(16)/16+.03)]), P('telhado', F('#e3b04b'), tufos('#b9822d', 60, .03, 3), B(.84, '#c9963c', 'dente', 30, .08)), P('chao', F('#f3cf74'), palha())), emblema('sol', .15)),
    H('pomar-abobora', '#f08a32 #c2571c #ffd65a #5d8a3c', 'abobora', J(P('lado', ripas('#c9621f', 10, 9), manchas('#ffae55', 20, .012)), P('base', casca('#3f6328', 7, 4)), P('telhado', F('#6fae4e'), nervura('#4a7f35')), P('chao', palha()))),
    *tratos('pomar', '#fff6e2', '#e5604d', '#a8713f', 'coracao', formas=TRATO),
    *cercas('pomar', '#fff8ea', '#e5604d', '#e5604d', '#a8713f', ['estaca', 'portao', 'portao-aberto', 'poste'], P('frente', casca('#d8c6a2', 30, 3), *[S('coracao', .145+.1415*i, .36, .013, 'c', 3) for i in range(6)])),
    # ---- bosque: cogumelo, musgo e tronco
    N('bosque-folha', '#8fce5a #5a9a3e #d9f0a0 #7a5236', 'folha', J(P('folha', nervura('#5a9a3e', 5, 6)), P('cama', F('#b9dc78'), tufos('#7db04a', 40, .05)))),
    N('bosque-toco', '#9a6f4c #6b4a32 #a5c95c #7a5236', 'toco', J(P('borda', lambda p: p.faixa(-.1, .30, '#e2bd86', 0), lambda p: [p.traco([(-.1, y), (1.1, y)], '#b98a55', 4) for y in (.08, .16, .24)], B(.34, '#9a6f4c', 'onda', 9, .03), casca('#5a3c28', 18, 5), B(.88, '#6fa544', 'onda', 10, .08)), P('cama', F('#9cc45a'), tufos('#6fa03c', 44, .05)), P('base', casca('#4a3222', 6, 5)))),
    H('bosque-cogumelo', '#fbeed3 #d6453f #fff6e4 #a8763f', 'cogumelo', J(P('lado', B(.80, '#cfe0a0', 'onda', 10, .07), manchas('#ecd9b0', 14, .016)), P('telhado', F('#d6453f'), B(.93, '#f7dcc0', 'onda', 14, .03)), P('chao', F('#c9a06a'), tufos('#a87f4b', 30, .05)))),
    H('bosque-toca', '#7fb54c #5f8a3c #ffcf5a #8a7f78', 'toca', J(P('lado', F('#a0744c'), B(.70, '#7fb54c', 'onda', 11, .09, True), tufos('#a5d468', 40, .014, 5), *[S('disco', (i*.618) % 1, .80+.13*((i*.37) % 1), .010, '#c79a6c', 3) for i in range(16)]), P('telhado', F('#a5d468')), P('base', manchas('#a59a92', 8, .08)), P('chao', F('#c9a06a'))), emblema('folha', .15)),
    H('bosque-tronco', '#8d6242 #5f4029 #e7c48d #8d6242', 'tronco', J(P('lado', casca('#5f4029', 26, 6), B(.0, '#7fb54c', 'onda', 4, .1, True), manchas('#7fb54c', 14, .035)), P('frente', F('#e7c48d'), lambda p: [p.traco([(-.1, y), (1.1, y)], '#b98a55', 4) for y in (.25, .5, .75)]), P('telhado', F('#8fce5a')), P('base', casca('#5f4029', 7, 5)))),
    *tratos('bosque', '#e9dcc0', '#7fae4a', '#7a5236', 'folha', racao='#a8553f', pano='#6f9f45'),
    *cercas('bosque', '#a87a50', '#7fb54c', '#ffcf5a', '#6f4a30', ['tora', 'vime', 'portao', 'portao-aberto', 'poste'], J(P('frente', casca('#6f4a30', 14, 5)), P('topo', tufos('#a5d468', 30, .05)))),
    # ---- lagoa: concha, coral e areia
    N('lagoa-concha', '#ffd0c2 #e58f86 #fff7e6 #e5776e', 'concha', J(P('borda', *[lambda p, a=a: p.faixa(a, a+.08, '#f7a99c', 0) for a in (.10, .34, .58, .82)]), P('cama', F('#9fe3e0'), onda_()))),
    N('lagoa-pedra', '#b7c4c6 #8c9ba3 #f3dfae #6f8790', 'pedra', J(P('borda', manchas('#dbe5e3', 16, .05), B(.70, '#7fb8a8', 'onda', 7, .08)), P('cama', F('#f3dfae'), manchas('#dcbf80', 34, .018), manchas('#ffffff', 8, .03, 3, 'estrela')))),
    H('lagoa-redonda', '#fff3dc #e0a860 #ff8f7d #2f9aa5', 'redonda', J(P('lado', B(.66, '#7fd3d2', 'onda', 9, .07), B(.84, '#48b0b8', 'onda', 9, .07)), P('telhado', F('#48b0b8'), lambda p: [p.beira(y, ('#3a9ba6', '#5fc4c6')[i % 2], 'arco', 16, .09, fase=.5*(i % 2)) for i, y in enumerate(np.linspace(.14, .88, 6))]), P('chao', F('#f3dfae'), manchas('#dcbf80', 20, .03))), emblema('estrela', .16)),
    H('lagoa-tenda', '#fff6e6 #ff8f7d #ff8f7d #b98a55', 'tenda', J(P('lado', listras('#ff8f7d', 10), B(.90, '#48b0b8', 'onda', 12, .05)), P('chao', F('#f3dfae'))), emblema('estrela', .14, '#48b0b8')),
    *tratos('lagoa', '#fff6ea', '#48b0b8', '#c79a62', 'estrela', agua='#45c3dd', racao='#f0876a', pano='#ff8f7d'),
    *cercas('lagoa', '#e9cf9a', '#ff8f7d', '#48b0b8', '#c79a62', ['corda', 'portao', 'portao-aberto', 'poste'], J(P('frente', casca('#c79a62', 24, 3)), P('topo', F('#48b0b8'), Fx(.0, .35, '#fff6ea')))),
    # ---- neve: gelo, pedra clara e la
    N('neve-cristal', '#a6e2fa #7fa6d8 #f4fbff #6a86c0', 'cristal', J(P('borda', B(.52, '#dff7ff', 'dente', 6, .16, True), *[lambda p, i=i: p.traco([(i/6, .1), (i/6, 1.1)], '#6fb4e0', 6) for i in range(7)]), P('cama', manchas('#cfe6f5', 20, .06), manchas('#a6e2fa', 8, .04, 3, 'brilho')))),
    H('neve-toca', '#f2faff #a9cbe6 #ffcf5a #8aa6cc', 'toca', J(P('lado', gelo()), P('telhado', F('#ffffff')), P('base', B(.5, '#ffffff', 'onda', 5, .1, True)), P('chao', F('#e59a7a'), almofadado('brilho'))), emblema('brilho', .17)),
    H('neve-chale', '#a8745a #6f4a3e #ffcf5a #5b4038', 'chale', J(P('frente', veio('#7d5344', 9)), P('lado', ripas('#7d5344', 9, 4)), P('telhado', F('#5f7fb8'), *[B(y, c, 'arco', 12, .09) for y, c in ((.55, '#5272aa'), (.75, '#6a8ac4'), (.92, '#5272aa'))], lambda p: p.beira(.52, '#ffffff', 'onda', 8, .14, True)), P('chao', F('#e59a7a'))), emblema('brilho', .17)),
    *tratos('neve', '#f2faff', '#6f9fe0', '#7d5a4c', 'brilho', agua='#8fdcff', racao='#b5654a', pano='#5f86d0'),
    *cercas('neve', '#c6d3e2', '#e5f2fb', '#ffcf5a', '#7f8fb0', ['pedra', 'portao', 'portao-aberto', 'poste'], P('frente', manchas('#aebdd2', 14, .03), B(.36, '#ffffff', 'onda', 8, .08, True))),
    # ---- luar: nuvem, noite e dourado
    N('luar-nuvem', '#f1eaff #c9b8ee #ffe08a #8a76c8', 'nuvem', J(P('borda', B(.66, '#d6c8f5', 'onda', 7, .09)), P('cama', F('#8a76c8'), manchas('#ffe08a', 12, .035, 6, 'estrela'), S('lua', .5, .5, .15, '#ffe08a', 0)))),
    N('luar-suspenso', '#b9a2e8 #7a63b8 #ffd66b #54428f', 'suspenso', J(P('borda', *[lambda p, i=i: p.traco([(i/24, -.1), (i/24+.06, 1.1)], '#8f78cc', 5) for i in range(-2, 25)], Rp('estrela', .62, .02, '#ffd66b', 9)), P('cama', F('#f1eaff'), manchas('#d6c8f5', 18, .06)), P('base', casca('#3f3170', 7, 5)))),
    N('luar-flor', '#c6a6f5 #8a63cf #ffe08a #4f8f8a', 'flor', J(P('folha', B(.50, '#a27fe0', 'onda', 2, .10), *[lambda p, x=x: p.traco([(.5, 1.05), (x, .30)], '#8a63cf', 5) for x in (.25, .5, .75)]), P('cama', F('#fff0b8'), manchas('#ffd66b', 26, .035)), P('base', listras('#3a716d', 8)))),
    H('luar-tenda', '#5b4a9c #3f3170 #ffd66b #b98a55', 'tenda', J(P('lado', manchas('#ffe9a8', 34, .010, 6, 'estrela'), B(.84, '#7a63b8', 'dente', 14, .10), Rp('lua', .93, .016, '#ffd66b', 10)), P('chao', F('#b9a2e8'), almofadado('lua', '#ffe08a'))), emblema('lua', .16)),
    H('luar-cogumelo', '#e9e0ff #6f52b8 #9ff0e8 #54428f', 'cogumelo', J(P('lado', B(.80, '#b9a2e8', 'onda', 10, .07)), P('telhado', F('#6f52b8'), B(.93, '#c9b8ee', 'onda', 14, .03)), P('chao', F('#b9a2e8')))),
    *tratos('luar', '#f1eaff', '#8a76c8', '#54428f', 'lua', agua='#7fc8ff', racao='#e0a050', pano='#6f5bb5'),
    *cercas('luar', '#d9ccf7', '#6b8f9c', '#ffd66b', '#54428f', ['sebe', 'portao', 'portao-aberto', 'poste'], J(P('topo', tufos('#8fb5b8', 40, .05), tufos('#4f707f', 24, .05, 9)), P('frente', casca('#a796d6', 24, 3)))),
    ]
# ---- fazendinhas montadas: (peca, x, y, giro, altura)
CENA = dict(pomar=('estaca', ('chale', 'abobora'), ('galho', 'flor'), '#a9cf7c #8a6a4c', 'dober', 'rabbito'), bosque=('vime', ('cogumelo', 'tronco'), ('folha', 'toco'), '#8fb968 #6b5138', 'dober', 'rabbito'), lagoa=('corda', ('redonda', 'tenda'), ('concha', 'pedra'), '#f0dcae #c9a873', 'dober', 'rabbito'), neve=('pedra', ('chale', 'toca'), ('cristal',), '#edf4fb #a9bcd4', 'dober', 'rabbito'), luar=('sebe', ('tenda', 'cogumelo'), ('nuvem', 'suspenso'), '#7d86b8 #4b4a80', 'dober', 'rabbito'))
def solto(cores, f): s = Manso('x', 'x', cores); s.E = {}; f(s); return s
def cena_(t):
    from criatura import Criatura; L, (c1, c2), N, ch, x1, x2 = CENA[t]; T = {(o.tipo, o.nome): o for r in todas() for o in [r()] if o.nome.startswith(t+'-')}; q = lambda b, f: T[b, f'{t}-{f}']; cer = q('cercado', L); pos = q('cercado', 'poste')
    chao = solto(ch, lambda s: s.gira_([(-.35, 6.4), (-.02, 6.6), (0, 6.5), (0, .01)], 48, None, 'a')); ovo = solto(f'{"#fff3dc #e5604d" if t in ("pomar", "bosque") else "#e9f6ff #6f7fd0"}', lambda s: (s.corpo([(0, .08), (.05, .19), (.18, .27), (.36, .25), (.55, .15), (.66, .01)], 14, None, liso=True, cor='a'), [s.ovo(.055, 8, None, (np.sin(g)*r, -np.cos(g)*r, z), (1, 1, 1), 5, 'b') for g, r, z in ((0, .25, .22), (1.2, .23, .38), (-1, .23, .36), (.3, .17, .50), (2.4, .25, .25))]))
    M = [(chao, 0, 0, 0), *[(cer, -3+2*i, 4.2, 0) for i in range(4)], (pos, 4, 4.2, 0), *[(cer, -4, 3.2-2*i, 90) for i in range(2)], (q('cercado', 'portao-aberto'), -4, -.8, 90), (q('casinha', c1), -1.9, 2.0, 12), (q('casinha', c2), 1.7, 2.3, -6)]
    for n, (x, y) in zip(N, ((4.1, .9), (3.3, -2.5))): o = q('ninho', n); M += [(o, x, y, -10), (ovo, x, y, 0, o.E['ovo'][2]-.02)]
    Q = [('comedouro-cheio', -2.3, -1.5, 0), ('bebedouro-cheio', -.6, -1.4, 0), ('almofada', 1.2, -.3, 0), ('plaquinha', -3.1, .2, 15), ('bola', -.9, -3.2, 0), ('arranhador', 2.0, -4.7, 0), ('cesto', -2.9, -3.7, 10)]
    if t == 'pomar': Q = Q[:5]+[('cocho-cheio', .9, -4.4, 0), ('fardo', -4.2, -3.2, 30), ('argola', -1.9, -4.6, 15)]
    if t == 'neve': Q += [('cama', 3.5, -2.4, 0)]
    M += [(q('trato', f), *p) for f, *p in Q]+[(Criatura(x1), .45, -2.6, 30), (Criatura(x2), 1.2, -.3, 10, .30)]; cena(M, 22, 34, 1700, 1050, arq=f'{AQ}/_prova/fazenda_{t}.jpg'); return t
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: print('fazendas:', *ex.map(cena_, sys.argv[1:] or list(CENA)))
