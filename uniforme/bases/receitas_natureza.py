"""Exemplos de natureza, por bioma. Copie a linha mais parecida e troque nome, cores e forma. k = outro amassado, tam = outro tamanho."""
from natureza import *; from receitas_itens import P, S, B, Fx, Rp, J
# ---- pinturas prontas
def tufos(c='b', n=34, r=.030, k=4, t=5):
    """tracinhos curvos de folhagem"""
    def f(p):
        R = np.random.default_rng(k); q = p.W/p.H
        for i in range(n):
            x, y = (i*.618+R.uniform(-.02, .02)) % 1, R.uniform(.12, .92); p.traco([(x+r*np.cos(a), y+r*q*.8*np.sin(a)) for a in np.linspace(.3, np.pi-.3, 6)], c, t)
    return f
manchas = lambda c='b', n=16, r=.05, k=6, nome='disco': lambda p: [p.simb(nome, (i*.618) % 1, .15+.72*((i*.414+k*.13) % 1), r*(.6+.4*((i*.732) % 1)), c, 0) for i in range(n)]
casca = lambda c='tinta', n=7, t=4: lambda p: [p.traco([(i/n+.018*np.sin(y*9+i*2), y) for y in np.linspace(a, b, 8)], c, t) for i in range(n) for a, b in (((i*.37) % .4, (i*.37) % .4+.5),)]
nervura = lambda c='b', n=5, t=5: lambda p: [p.traco([(.5, -.1), (.5, 1.1)], c, t+2)]+[p.traco([(.5, y), (.5+k*.45, y-.10)], c, t) for y in np.linspace(.2, .92, n) for k in (-1, 1)]
fendas = lambda c='tinta', n=6, t=4, k=2: lambda p: [p.traco([(x, y), (x+.02+d, y+.13), (x-.01+d, y+.24), (x+.03+d, y+.33)], c, t) for i in range(n) for x, y, d in (((i+.3)/n, .18+.3*((i*.414*k) % 1), .02*(-1)**i),)]
camadas = lambda *cs: lambda p: [B((i+1)/(len(cs)+1), c, 'onda', 4, .06)(p) for i, c in enumerate(cs)]
fruta = lambda n=9, c='c', r=.13, k=5: lambda o: espalha(o, n, lambda p, d: o.ovo(r, 7, None, p, cor=c, m=5), k)
flor = lambda n=12, c='c', r=.14, k=5: lambda o: espalha(o, n, lambda p, d: (o.gema(p, r, c, d, .35, 5), o.gema(p+d*r*.25, r*.4, 'ouro', d, .5, 5)), k, -.1)
folhudo = lambda c='b', e=None, **k: J(P('copa', tufos(c, **k)), P('casca', casca(e or 'tinta', t=3)))
CAMPO = '#7cc24e #4f9a3c #f0503c #8a5a3a'; BOSQUE = '#3f9a5a #26704a #ffd35a #5f4334'; LUA = '#6f62c4 #4a3f98 #ffe58a #3a3060'; ROSA = '#ffa9c8 #ef7fae #ffffff #8a5260'; NEVE = '#3f8a7a #2a6660 #f4fbff #5a4a52'; SECO = '#d9a441 #b57a2a #e5602f #6a4a3a'; VEU = '#4f4a66 #3a3550 #b06ae8 #3a3244'
def todas():
    return [
    # arvores
    lambda: arvore('macieira', CAMPO, 'redonda', folhudo(), fruta(11)),
    lambda: arvore('carvalho', BOSQUE, 'gigante', folhudo(n=50, r=.024), None, 1., 3),
    lambda: arvore('cerejeira', ROSA, 'nuvem', folhudo(), flor(14, '#fff0f6')),
    lambda: arvore('ipe-amarelo', '#ffcf3a #f0a81f #fff3b0 #7a5240', 'redonda', folhudo(), flor(12, '#fff3b0', .12), k=6),
    lambda: arvore('pinheiro', BOSQUE, 'cone', J(P('copa', B(.72, 'b', 'dente', 12, .10)), P('casca', casca()))),
    lambda: arvore('pinheiro-nevado', NEVE, 'cone', J(P('copa', F_('c'), B(.52, 'a', 'onda', 9, .12)), P('casca', casca()))),
    lambda: arvore('pinheiro-de-festa', BOSQUE, 'cone', P('copa', B(.72, 'b', 'dente', 12, .10)), J(fruta(0), lambda o: [o.ovo(.085, 7, None, (np.sin(a)*r, -np.cos(a)*r, z), cor=c, m=5) for z, r in ((.86, 1.0), (1.60, .84), (2.34, .64), (3.03, .42)) for a, c in zip(np.arange(5)*1.257+z, ('#f0503c', '#ffd35a', '#4cb8f0', '#ff8ac0', '#ffffff'))], lambda o: o.placa(SIMB['estrela']*.26+[0, 4.15], .06, .02, .01, [(0, 4.15, .08)], cor='ouro'))),
    lambda: arvore('salgueiro', '#8fcf7a #5fa85a #e9f7b0 #6a5040', 'chorao', J(folhudo(), P('folha', nervura()))),
    lambda: arvore('palmeira', '#56b84a #2f8a3f #8a5a31 #c08a55', 'palmeira', J(P('folha', nervura()), P('casca', *[Fx(y, y+.02, '#8a5a3a') for y in np.linspace(.1, .9, 8)]))),
    lambda: arvore('arvore-seca', '#8a7a6a #6a5a50 #c9a070 #7a6458', 'seca', P('casca', casca('#4f4038', 8, 5))),
    lambda: arvore('arvore-do-veu', VEU, 'seca', P('casca', casca('c', 5, 7)), lambda o: [o.gema(p, .09, 'c', (0, 0, 1), 1.5) for p in ((.85, -.1, 2.42), (-1.0, .1, 2.62), (1.35, -.15, 2.12), (-1.35, -.1, 2.22))]),
    lambda: arvore('arvore-da-lua', LUA, 'nuvem', J(P('copa', tufos(), manchas('c', 9, .020, nome='estrela')), P('casca', casca('#8f84d8', 5, 4))), lambda o: [(o.cano([(x, y, z), (x, y, z-.35)], .012, 4, None, 3, 'c'), o.gema((x, y, z-.45), .09, 'c')) for x, y, z in ((-1.25, -.2, 1.9), (1.3, -.1, 2.35), (.3, -.5, 2.9))]),
    lambda: arvore('arvore-de-cristal', '#8fe6f5 #4fb0e0 #ffffff #6a6fa8', 'cristal', P('copa', Fx(.62, .68, 'c'), *[lambda p, x=x: p.traco([(x, .1), (x, .6)], 'c', 6) for x in (.1, .43, .77)])),
    lambda: arvore('arvore-de-brasa', '#e5502f #b0301f #ffc24a #3a2a30', 'redonda', J(P('copa', tufos('c', 26)), P('casca', casca('#ff8a3a', 6, 6))), k=4),
    lambda: arvore('arvore-de-outono', SECO, 'redonda', J(P('copa', tufos(), manchas('c', 12, .03, nome='folha')), P('casca', casca())), k=8),
    lambda: arvore('bambu', '#7cc24e #4f9a3c #d8f0a0 #8fc455', 'bambu', P('folha', nervura(n=0))),
    lambda: arvore('toco', CAMPO, 'toco', J(P('corte', *[lambda p, r=r, c=c: p.simb('disco', .5, .5, r, c, 3) for r, c in ((.48, 'creme'), (.34, '#f0d3a0'), (.20, 'creme'), (.08, '#d9ae78'))]), P('casca', casca()))),
    lambda: arvore('tora-com-musgo', CAMPO, 'tora', J(P('corte', *[lambda p, r=r, c=c: p.simb('disco', .5, .5, r, c, 3) for r, c in ((.48, 'creme'), (.34, '#f0d3a0'), (.20, 'creme'))]), P('casca', casca())), lambda o: [o.ovo(r, 7, None, (x, -.03, .52), (1.3, .9, .35), 4, 'a') for r, x in ((.20, -.4), (.14, -.05), (.12, .7))]),
    # plantas
    lambda: planta('margarida', '#5fae4a #ffffff #ffc83a #5fae4a', 'flor', P('folha', nervura()), petalas=10),
    lambda: planta('flor-de-alma', '#3f9a8a #b9a4ff #fff3b0 #3f7a6a', 'flor', P('petala', B(.55, '#8a6cf0', 'onda', 2)), petalas=6, tam=1.2),
    lambda: planta('tulipa', '#5fae4a #ff6a8a #ffd35a #5fae4a', 'tulipa', P('petala', B(.30, '#ffc0cc', 'onda', 2, .08, True))),
    lambda: planta('girassol', '#5fae4a #ffc22e #7a4a2a #6aa84a', 'girassol', J(P('folha', nervura()), P('corpo', F_('#7a4a2a'), manchas('#a86a3a', 30, .018)))),
    lambda: planta('capim-alto', '#8fd05a #5fae4a #fff #5fae4a', 'capim', P('folha', B(.60, 'b', 'reto'))),
    lambda: planta('capim-seco', '#e8c96a #c99a3f #fff #c99a3f', 'capim', P('folha', B(.60, 'b', 'reto'))),
    lambda: planta('samambaia', '#4fb05a #2f8045 #fff #3a7a3f', 'samambaia', P('folha', nervura(n=8))),
    lambda: planta('arbusto', CAMPO, 'arbusto', P('corpo', tufos(n=24, r=.045))),
    lambda: planta('moita-de-amora', BOSQUE, 'arbusto', P('corpo', tufos(n=24, r=.045)), lambda o: espalha(o, 14, lambda p, d: o.ovo(.05, 6, None, p, cor='#8a3fc4', m=4)), k=4),
    lambda: planta('moita-florida', '#6fbf5a #4a983f #ff8ac0 #6a5040', 'arbusto', P('corpo', tufos(n=24, r=.045)), lambda o: espalha(o, 12, lambda p, d: o.gema(p, .07, 'c', d, .4, 5)), k=7),
    lambda: planta('cogumelo-vermelho', '#f0453a #ffffff #ffffff #fdf0dc', 'cogumelos', P('chapeu', *[S('disco', x, y, .035, 'c', 3) for i in range(7) for x, y in (((i+.3)/7, .55), ((i+.8)/7, .82))])),
    lambda: planta('cogumelo-da-lua', '#5fd8e8 #3a3f98 #e8ffff #b9b4f0', 'cogumelos', P('chapeu', B(.72, 'b', 'onda', 8, .08), *[S('estrela', (i+.5)/7, .55, .03, 'c', 0) for i in range(7)]), k=3),
    lambda: planta('vitoria-regia', '#5fbf5a #ff9ac4 #ffe58a #3f8a4a', 'vitoria', P('chapeu', lambda p: p.simb('disco', .5, .5, .47, '#3f9a4a', 4, 0, 1.) or p.simb('disco', .5, .5, .42, 'a', 0), lambda p: [p.traco([(.5, .5), (.5+.44*np.sin(a), .5-.44*np.cos(a))], '#3f9a4a', 5) for a in np.arange(12)*.5236+.26])),
    lambda: planta('cacto', '#5fb06a #3a8050 #ffd35a #5fb06a', 'cacto', J(P('petala', F_('#ff8ac0')), P('corpo', *[lambda p, i=i: p.traco([((i+.5)/10, -.1), ((i+.5)/10, 1.1)], 'b', 6) for i in range(10)]))),
    lambda: planta('trigo', '#f0c84a #d9a02f #f5cf5a #c9a23f', 'trigo'),
    lambda: planta('couve', '#7fc95a #b8e888 #fff #5f9a4a', 'couve', J(P('folha', nervura('#d8f5b0', 4)), P('corpo', F_('#b8e888'), tufos('a', 16, .06)))),
    lambda: planta('taboa', '#7cb84e #4f8a3c #8a5230 #7a9a4a', 'junco', P('corpo', F_('#8a5230'))),
    lambda: planta('cipo-florido', '#4fa84f #ff9ac4 #ffe58a #6a8a45', 'cipo', P('folha', nervura())),
    # rochas
    lambda: rocha('seixos-do-rio', '#a9b4c6 #7f8ca3 #c6d0dd #fff', 'seixos', P('lado', camadas('b')), topo=False),
    lambda: rocha('pedra-com-musgo', '#9a98a6 #77748a #7cc24e #fff', 'pedregulho', J(P('lado', fendas('b')), P('topo', tufos('#4f9a3c', 20, .05)))),
    lambda: rocha('pedra-nevada', '#8fa0bd #6c7ea0 #f6fbff #fff', 'pedregulho', P('lado', fendas('b')), k=5),
    lambda: rocha('laje-do-prado', '#b0a48f #8a7d6a #8fd05a #fff', 'laje', J(P('lado', fendas('b')), P('topo', tufos('#5fae4a', 22, .05)))),
    lambda: rocha('pilar-do-vento', '#d9b98a #b88f5f #f0dcb0 #fff', 'pilar', P('lado', camadas('b', '#e5c99a', 'b'))),
    lambda: rocha('arco-de-pedra', '#c98a63 #a0634a #e8b585 #fff', 'arco', P('lado', camadas('b', 'a', 'b'))),
    lambda: rocha('paredao-do-prado', '#a89a8a #857565 #7cc24e #fff', 'paredao', J(P('lado', fendas('b', 5, 5)), P('topo', tufos('#4f9a3c', 20, .05)))),
    lambda: rocha('paredao-nevado', '#8fa0bd #6c7ea0 #f6fbff #fff', 'paredao', P('lado', fendas('b', 5, 5)), k=5),
    lambda: rocha('basalto', '#4a4658 #35313f #6c6880 #fff', 'basalto', P('lado', fendas('b', 6, 4))),
    lambda: rocha('rocha-de-lava', '#3f353c #ff7a2e #ffb84a #fff', 'pedregulho', P('lado', fendas('b', 8, 12), fendas('c', 8, 4)), k=6, topo=False),
    lambda: rocha('estalagmites', '#9a8aa8 #7a6a8c #c9b8dc #fff', 'agulhas', P('lado', camadas('b', 'a', 'b'))),
    lambda: rocha('estalactites', '#9a8aa8 #7a6a8c #c9b8dc #fff', 'teto', P('lado', camadas('b', 'a', 'b'))),
    lambda: rocha('cristais-da-alma', '#6a6484 #b48aff #8a84a8 #fff', 'cristais', P('cristal', B(.35, '#e8d8ff', 'dente', 6, .1, True))),
    lambda: rocha('cristais-de-gelo', '#8fa0bd #a8ecff #f6fbff #fff', 'cristais', P('cristal', B(.35, '#ffffff', 'dente', 6, .1, True)), k=4),
    # mar
    lambda: mar('coral-rosa', '#ff7a9a #d94f78 #ffe0c0 #8a8fa8', 'galhada', P('corpo', manchas('#ffb0c0', 24, .012))),
    lambda: mar('coral-azul', '#4f9af0 #2f6cc4 #c8f5ff #7a84a8', 'galhada', k=4),
    lambda: mar('coral-leque', '#b06af0 #7a3fc4 #ffb8f0 #8a8fa8', 'leque', P('leque', lambda p: [p.traco([(.5, .98), (.5+.5*np.sin(a), .55-.5*np.cos(a))], 'b', 6) for a in np.linspace(-1.5, 1.5, 11)], lambda p: [p.traco([(.5+r*np.sin(a), .98-r*1.05*np.cos(a)) for a in np.linspace(-1.1, 1.1, 14)], 'b', 5) for r in (.3, .45, .6, .75, .9)])),
    lambda: mar('esponja-tubo', '#ffb84a #e0852f #fff0b0 #8a8fa8', 'tubos', P('corpo', manchas('b', 22, .014))),
    lambda: mar('coral-cerebro', '#8fe0a0 #4fae78 #fff #8a8fa8', 'cerebro', P('corpo', lambda p: [p.traco([(x, y+.035*np.sin(x*40+j*2)) for x in np.linspace(0, 1, 60)], 'b', 8) for j, y in enumerate(np.linspace(.15, .9, 7))])),
    lambda: mar('alga', '#3fae7a #26805a #fff #8a8fa8', 'alga', P('folha', lambda p: p.traco([(.5, -.1), (.5, 1.1)], 'b', 9))),
    lambda: mar('anemona', '#ff9a5a #ff6a8a #ffe08a #8a8fa8', 'anemona', P('corpo', casca('#d9602f', 10, 6))),
    lambda: mar('estrela-do-mar', '#ff8a4a #ffd08a #fff #8a8fa8', 'estrela', P('leque', *[S('disco', .5+r*np.cos(a), .5-r*np.sin(a), .03, 'b', 0) for r in (.12, .25, .38) for a in G(90, 162, 234, 306, 18)])),
    lambda: mar('concha-gigante', '#8ad0f0 #ffe4ee #ffffff #8a8fa8', 'concha', P('corpo', B(.45, '#4f9ad0', 'onda', 7, .08))),
    ]
F_ = lambda c: lambda p: p.fundo(c)
