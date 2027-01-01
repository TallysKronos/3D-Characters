"""Itens de verdade do jogo, um por linha. Copie a linha mais parecida, troque nome, cores e forma."""
from itens import *
P = lambda area, *f: lambda o: o.pinta(area, lambda p: [x(p) for x in f])                      # P('corpo', S(...), B(...)): pinta uma area numa linha
S = lambda nome, x=.5, y=.5, sz=.1, c='c', t=5, g=0: lambda p: p.simb(nome, x, y, sz, c, t, g)
B = lambda y, c='b', forma='onda', n=5, alt=.1, sobe=False: lambda p: p.beira(y, c, forma, n, alt, sobe)
Fx = lambda a, b, c='b': lambda p: p.faixa(a, b, c)
Rp = lambda nome, y, sz, c='c', n=6: lambda p: p.repete(nome, y, sz, c, n)
def J(*f): return lambda o: [x(o) for x in f]                                                  # junta varias areas
barbas = lambda c='b', n=6: lambda p: [p.traco([(.5, y), (.5+k*.5, y-.16)], c, 4) for y in np.linspace(.2, .9, n) for k in (-1, 1)]
favos = lambda c='b', r=.13: lambda p: [p.forma([(.5+(i+(j % 2)*.5)*r*1.9+r*np.cos(a), .5+j*r*1.65+r*np.sin(a)) for a in G(30, 90, 150, 210, 270, 330)], c, 5) for i in range(-3, 3) for j in range(-3, 4)]
linhas = lambda c='b', y0=.22, n=5: lambda p: [p.traco([(.24, y), (.76-.1*(i % 2), y)], c, 7) for i, y in enumerate(np.linspace(y0, y0+.09*n, n))]
fios = lambda c='b', n=9: lambda p: [p.traco([(-.1, y), (.5, y+.05), (1.1, y)], c, 4) for y in np.linspace(.05, .95, n)]
def _itens():
    return [
    # nucleos dos nove elementos
    *[lambda a=a: nucleo('nucleo-'+a[0], a[1], a[2], P('alma', B(.66, 'b', a[4], 5, .14), S(a[3], sz=.085))) for a in (('fogo', '#f0503c #ffb13d #fff0b0 #5a2a33', 'orbe', 'chama', 'chama'), ('agua', '#3c96e8 #1f55b5 #d3f5ff #2b3a63', 'gota', 'gota', 'onda'), ('vento', '#9fe6cf #5bbfa8 #ffffff #3f6a6b', 'orbe', 'folha', 'onda'), ('eletrico', '#ffd83d #f39a1f #4a3a8c #4a3a6b', 'prisma', 'raio', 'dente'), ('terra', '#c98a4b #8a5a31 #ffe0a3 #5a4334', 'cubo', 'losango', 'reto'), ('gelo', '#c5f0ff #7cc4f0 #ffffff #4a6a94', 'prisma', 'brilho', 'dente'), ('natureza', '#7cc74a #3f8a3a #f4ffc0 #5a4334', 'orbe', 'folha', 'arco'), ('sombra', '#5b3f9e #33235f #e3b7ff #2b2140', 'cubo', 'lua', 'reto'), ('luz', '#fff0a8 #ffc94a #ffffff #b98a3a', 'orbe', 'sol', 'arco'))],
    # pedras e cristais
    lambda: pedra('lasca-runica', '#8fa3c8 #56699a #c8f6ff #3b4668', 'lasca', P('corpo', S('raio', .5, .5, .13, 'c'), S('losango', .46, .28, .05, 'c'))),
    lambda: pedra('carvao-vivo', '#3b3540 #ff7a2e #ffd257 #2a2430', 'bruto', P('corpo', lambda p: [p.traco(q, 'b', 16) for q in ([(.38, .3), (.46, .5), (.42, .7)], [(.46, .5), (.60, .45), (.66, .66)], [(.9, .3), (.95, .6)], [(.1, .5), (.2, .6)])], lambda p: p.traco([(.38, .3), (.46, .5), (.60, .45)], 'c', 6))),
    lambda: pedra('cristal-de-listra', '#bfeaff #4f86d9 #ffffff #6f86b5', 'cristal', P('corpo', Fx(.25, .34), Fx(.48, .57), Fx(.71, .80))),
    lambda: pedra('geodo-sonoro', '#8b7f93 #e9d3ff #b06ae8 #5d5468', 'geodo'),
    lambda: pedra('perola-de-assobio', '#eef3ff #a9d7ef #ffffff #8fb4d6', 'perola', P('corpo', B(.68, 'b', 'onda', 4, .1), S('disco', .42, .30, .035, 'c', 0))),
    lambda: pedra('quartzo-de-peito', '#ffc4dc #f07fb0 #ffffff #a86a8f', 'cacho'),
    lambda: pedra('peso-de-obsidiana', '#3a3450 #6c5fa0 #fbb22c #1f1a2e', 'lapidada', P('corpo', Fx(.30, .36, 'c'), Rp('losango', .55, .025, 'c', 8))),
    lambda: pedra('seixo-termico', '#a86a55 #ff9a4a #ffe08a #6b4038', 'seixo', P('corpo', S('chama', .5, .5, .075, 'b'), S('chama', .5, .56, .04, 'c', 0))),
    lambda: pedra('pedra-de-estalo', '#7fe3d8 #2f9ea0 #ffffff #47706f', 'cacho', P('corpo', B(.62, 'b', 'dente', 6, .2))),
    lambda: pedra('fragmento-de-alma', '#8ff0ff #4a8df0 #ffffff #4a5aa0', 'cristal', P('corpo', B(.55, 'b', 'chama', 6, .3), S('brilho', .5, .38, .07, 'c', 0)), lambda o: [o.gema(p, r, 'a', alto=1.6) for p, r in (((-.075, -.01, .15), .018), ((.10, 0, .06), .022))]),
    # penas, folhas, escamas e panos
    lambda: chapa('pluma-de-broto', '#a8dd6a #5a9e3a #f4ffc0 #5a4334', 'pena', P('face', barbas('b'))),
    lambda: chapa('pena-de-eco', '#f0574a #ffc247 #3b6fd8 #8c2f3a', 'pena', P('face', B(.62, 'b', 'reto'), B(.42, 'c', 'reto', sobe=True), barbas('d'))),
    lambda: chapa('pena-de-lamina', '#c9d3e6 #5f6f99 #ffffff #4b5578', 'pena', P('face', B(.34, 'b', 'dente', 3, .1, True))),
    lambda: chapa('folha-de-orvalho', '#62b84a #d9f59a #c8f2ff #33692f', 'folha', P('face', barbas('b', 5)), lambda o: o.bola((.035, -.022, .10), .016, 'c')),
    lambda: chapa('folha-de-cha-negro', '#4d3a5c #a884c9 #e8c9ff #2f2440', 'folha', P('face', barbas('b', 5))),
    lambda: chapa('escama-de-fornalha', '#d9402e #ffb03a #ffe08a #6b1f26', 'escama', P('face', B(.52, 'b', 'chama', 4, .2), S('chama', .5, .36, .13, 'c'))),
    lambda: chapa('escama-de-equinocio', '#fff0c0 #3d3470 #fbb22c #6a5aa8', 'escama', P('face', lambda p: p.forma([(.5, -.1), (1.1, -.1), (1.1, 1.1), (.5, 1.1)], 'b', 5), S('sol', .5, .48, .19, 'c'))),
    lambda: chapa('placa-de-basalto', '#5d6070 #3b3d4a #ff8a3d #2b2d38', 'tabua', P('face', lambda p: p.traco([(.25, .2), (.48, .42), (.40, .62), (.66, .9)], 'c', 12), lambda p: p.traco([(.48, .42), (.75, .34)], 'c', 9))),
    lambda: chapa('runa-de-gelo', '#a9dcf5 #5a9bd0 #ffffff #5f7fa8', 'tabua', P('face', S('brilho', .5, .50, .22, 'c'), B(.84, 'b', 'dente', 5, .1))),
    lambda: chapa('membrana-de-vela', '#f2a65a #b5573a #ffe3b0 #7a3a33', 'asa', P('face', lambda p: [p.traco([(.14, .10), q], 'b', 12) for q in ((.12, .96), (.38, .92), (.66, .82), (.86, .68), (.94, .36))])),
    lambda: chapa('retalho-de-vigilia', '#8c3f5f #f0b35a #ffe6b8 #5a2a45', 'retalho', P('face', lambda p: [p.forma([(x, -.1), (x+.10, -.1), (x+.10, 1.1), (x, 1.1)], 'b', 0) for x in (.22, .62)], lambda p: [p.traco([(x, .84), (x+.05, .84)], 'c', 9) for x in np.arange(.15, .9, .11)])),
    lambda: chapa('petala-da-contralua', '#d9c4ff #8a6fe0 #fff3b0 #5a4a9a', 'petala', P('face', B(.66, 'b', 'chama', 3, .3), S('lua', .5, .42, .12, 'c'))),
    # dentes, garras e ossos
    lambda: ponta('garra-de-vento', '#f3ead6 #6fc9b5 #ffffff #a8977a', 'garra', P('corpo', B(.72, 'b', 'chama', 3, .2))),
    lambda: ponta('espinho-de-geada', '#dff6ff #6aaee8 #ffffff #4f7fb5', 'espinho', P('corpo', B(.35, 'b', 'dente', 4, .12, True))),
    lambda: ponta('presa-de-lua-nova', '#f5edda #4a3f78 #ffe08a #2f2850', 'presa', J(P('corpo', B(.74, 'b', 'reto')), P('raiz', Rp('disco', .5, .05, 'c', 6)))),
    lambda: ponta('dente-de-riso', '#fff6e0 #e86a9a #ffd257 #b58a5a', 'dente', P('corpo', S('olho', .5, .33, .15, 'c'), S('disco', .5, .33, .06, 'tinta', 0))),
    lambda: ponta('chifre-de-alisio', '#e9f2ff #3f8fd9 #ffd257 #8fa6cc', 'chifre', P('corpo', *[Fx(y, y+.07) for y in (.22, .42, .62)])),
    lambda: ponta('osso-de-marfim', '#f6ebcf #d9c39a', 'osso'),
    lambda: ponta('molar-de-barro', '#d9a06a #8a5a3a #f6e3bd', 'molar', P('corpo', B(.42, 'b', 'onda', 5, .14, True))),
    # sementes, frutos e plantas
    lambda: fruto('bulbo-voltaico', '#ffd83d #4fae4a #6a4bd0 #b57a1f', 'bulbo', P('corpo', Rp('raio', .58, .05, 'c', 4))),
    lambda: fruto('semente-salgada', '#e88a4a #fdf0d8 #ffffff #8c4a2a', 'semente', P('corpo', B(.42, 'b', 'onda', 5, .12, True))),
    lambda: fruto('semente-arqueada', '#a8683a #f0c070 #5fae4a #6b3f26', 'noz', P('chapeu', lambda p: p.fundo('d'), Rp('losango', .5, .03, 'b', 10))),
    lambda: fruto('capulho-antigo', '#fdf8ee #e9dcc4 #8a5a3a #6b8a3a', 'capulho'),
    lambda: fruto('esporo-de-acucar', '#ffd9ec #ffffff #f07fb0 #fdf0e0', 'cogumelo', P('chapeu', Rp('disco', .40, .035, 'b', 7), Rp('disco', .78, .05, 'b', 6))),
    lambda: fruto('elo-de-broto', '#c98a4b #6cc04a #ffe08a #4f9a3a', 'broto', P('corpo', S('folha', .5, .5, .05, 'b'))),
    lambda: fruto('goma-de-luar', '#b9a7f2 #7cc9a8 #ffffff #6a5aa8', 'bagas', P('corpo', S('lua', .5, .5, .07, 'c', 3))),
    # conchas
    lambda: concha('concha-de-eco', '#ffb9a0 #fff0dc #e86a6a #c96a5a', 'leque', P('casca', Fx(.30, .42, 'b'), Fx(.58, .68, 'b'))),
    lambda: concha('espiral-de-concha', '#f6dcb0 #c98a5a #fff3df #8a5a3a', 'espiral', P('casca', lambda p: [p.traco([(-.1, y), (1.1, y)], 'b', 9) for y in np.linspace(.08, .92, 15)])),
    lambda: concha('apito-de-rio', '#7fd0e0 #f2f7ff #2f7fa8 #3f8fb0', 'torre', P('casca', lambda p: [p.forma([(x, -.1), (x+.12, -.1), (x+.12, 1.1), (x, 1.1)], 'b', 0) for x in (.1, .6)])),
    # papeis
    lambda: papel('pergaminho-de-retorno', '#f6e3bd #3b7dd8 #e5392f #c9a56a', 'rolo'),
    lambda: papel('pergaminho-de-sorte', '#e3f5cf #4fa04a #fbb22c #6f9a55', 'aberto', P('frente', S('estrela', .5, .36, .19, 'c'), linhas('d', .66, 3))),
    lambda: papel('pergaminho-de-protecao', '#dfe6ff #5a6fd0 #fbb22c #8090c8', 'aberto', P('frente', S(MOLDES['brasao'], .5, .40, .21, 'b'), S('cruz', .5, .40, .10, 'c'), linhas('d', .74, 2))),
    lambda: papel('carta-de-zelia', '#fdf0d8 #e5392f #e5392f #e3cfa6', 'carta'),
    lambda: papel('ficha-de-alistamento', '#fdf3dc #7a4f38 #e5392f #cbb58c', 'bilhete', P('frente', Fx(.0, .17, 'c'), S('estrela', .5, .30, .09, 'ouro'), linhas('d', .46, 4)), selo='b'),
    # comidas
    lambda: comida('pao-de-brasa', '#d98a3f #ffd98a #e5392f #8c4f26', 'pao'),
    lambda: comida('favo-lunar', '#ffc53d #f39a1f #fff3b0 #b56a1f', 'favo', P('topo', favos('b'))),
    lambda: comida('merenda-da-pedreira', '#8a5a3a #f6e3bd #e5392f #6b3f26', 'bolo', J(P('corpo', B(.72, 'creme', 'onda', 8, .2)), P('lado', lambda p: p.fundo('a'), Fx(.5, .7, 'creme'))), lambda o: [o.bola((np.cos(a)*.06, np.sin(a)*.06, .112), .017, 'c') for a in G(0, 72, 144, 216, 288)]),
    lambda: comida('racao-da-guarda', '#c9733f #7a4f38 #7cbf3b #8c4f2c', 'espeto', P('corpo', Fx(.42, .58, 'd'))),
    lambda: comida('nectar-lunar', '#a98cf5 #ffe08a #ffffff #6a4bd0', 'bala', P('corpo', S('lua', .5, .5, .07, 'c'))),
    lambda: comida('bolinho-de-amora', '#b04a8f #f6e3bd #ffffff #7a2f66', 'bolinho', J(P('corpo', lambda p: p.repete('disco', .35, .012, 'c', 7)), P('lado', lambda p: p.fundo('creme'), lambda p: [p.traco([(x, 0), (x, 1)], 'd', 5) for x in np.linspace(0, 1, 15)])), lambda o: o.bola((0, 0, .158), .022, 'd')),
    lambda: comida('rosca-de-mel', '#f0b35a #ffffff #e86a9a #b5722f', 'rosca', P('corpo', B(.42, 'c', 'onda', 9, .2, True))),
    # acessorios
    lambda: joia('pingente-de-contravento', '#7fd6c0 #3f8f86 #ffffff #b98a3a', 'pingente', 'gota'),
    lambda: joia('broche-de-sentinela', '#3b5fa8 #24407a #ffd257 #b98a3a', 'broche', 'brasao', P('face', S('olho', .5, .45, .30, 'creme')), gema='c'),
    lambda: joia('fivela-da-forja', '#8d93a8 #7a3a2c #ff7a2e #c3c6d4', 'fivela'),
    lambda: joia('sinete-da-travessia', '#fbb22c #7a4f38 #3c96e8 #b98a3a', 'anel'),
    lambda: joia('coracao-da-mata', '#4fae4a #33692f #ffe08a #6b4a3a', 'broche', 'coracao', P('face', barbas('b', 4))),
    lambda: joia('insignia-de-sol', '#ffcf4a #f0802e #ffffff #b98a3a', 'broche', 'sol', P('face', S('disco', .5, .5, .30, 'b')), gema='c'),
    lambda: joia('argola-de-penhor', '#c3c6d4 #8d93a8 #e5392f #6f7590', 'bracelete', pinta=P('aro', lambda p: p.fundo('a'), Rp('losango', .5, .016, 'b', 16))),
    # pecas
    lambda: peca('engrenagem-de-alvorada', '#ffc247 #f0802e #fff3b0 #b5722f', 'engrenagem', P('face', S('sol', .5, .52, .34, 'c'))),
    lambda: peca('valvula-carmim', '#c3c6d4 #8d93a8 #e5392f #8d93a8', 'valvula', P('aro', lambda p: p.fundo('c'))),
    lambda: peca('sino-do-vigia', '#fbb22c #7a4f38 #3b5fa8 #b98a3a', 'sino', P('corpo', Fx(.66, .78, 'c'))),
    lambda: peca('bussola-de-campo', '#fdf3dc #e5392f #3a3244 #b98a3a', 'bussola', P('face', *[S('losango', .5+np.sin(a)*.37, .5-np.cos(a)*.37, .05, 'c', 0) for a in G(0, 90, 180, 270)])),
    lambda: peca('lente-de-vigia', '#bfe9ee #7a4f38 #ffffff #b98a3a', 'lente', J(P('face', lambda p: p.traco([(.28, .46), (.46, .26)], 'c', 22)), P('corpo', lambda p: p.fundo('b')))),
    lambda: peca('chave-do-vertedouro', '#4f9ad0 #2f5f94 #ffffff #4f9ad0', 'chave', P('aro', lambda p: p.fundo('a'))),
    lambda: peca('mola-de-galho', '#b57a45 #7cbf3b', 'mola', None, lambda o: o.leque((.06, 0, .2), [20, 70], .06, .03, 'b', forma='folha')),
    lambda: peca('cravo-de-granito', '#8f93a3 #5d6070', 'cravo', P('aro', lambda p: p.fundo('b'))),
    lambda: peca('rebite-de-naufragio', '#8a9aa0 #4fae9a #c98a4b', 'rebite', P('aro', lambda p: p.fundo('c'), B(.70, 'b', 'onda', 6, .2))),
    # fios e panos
    lambda: fibra('fio-de-sincronia', '#5fd0f0 #2f86d6 #ffffff', 'novelo', P('corpo', fios('b'))),
    lambda: fibra('tufo-de-algodao', '#ffffff #e6ecf7 #f0a0c0', 'tufo'),
    lambda: fibra('tranca-de-palha', '#f0cf7a #d9a54a #e5392f', 'tranca'),
    lambda: fibra('bandagem-escrita', '#f3e6c8 #c9b288 #7a4f38', 'bandagem', P('corpo', lambda p: [p.repete(k, .5, .014, 'c', 9, 0, 0, f) for k, f in (('olho', .5), ('losango', .25))])),
    lambda: fibra('cordame-de-asa', '#c98a4b #8a5a31 #3b7dd8', 'meada'),
    ]
todas = _itens
