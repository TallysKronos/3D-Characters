"""Exemplos de paredes, bancadas, treino e cena. Copie a linha mais parecida, troque nome, cores e forma."""
from cenario import *; from receitas_itens import P, S, B, Fx, Rp, J, linhas
# ---- texturas prontas: entram em qualquer area. Tudo que repete fecha certo na emenda de 2 m
F = lambda c: lambda p: p.fundo(c)
def tijolo(c='b', n=5, m=12, falha=.22, t=3):
    """tijolos aparentes so em alguns pontos, com falha = quanto aparece (1 = parede toda)"""
    def f(p):
        R = np.random.default_rng(7).random((m, n, 2))
        for j in range(m):
            for i in range(-1, n+1):
                if R[j, i % n, 0] < falha: x = (i+(j % 2)*.5)/n; p.forma([(x+.008, j/m+.008), (x+1/n-.008, j/m+.008), (x+1/n-.008, (j+1)/m-.008), (x+.008, (j+1)/m-.008)], c if R[j, i % n, 1] < .7 else 'c', t)
    return f
def pedras(c='b', n=4, m=7, t=4):
    """pedras encaixadas, cada fileira com largura diferente"""
    def f(p):
        R = np.random.default_rng(3)
        for j in range(m):
            xs = (np.arange(n+1)+(j % 2)*.5+np.r_[0, R.uniform(-.16, .16, n-1), 0])/n; d = .012
            for a, b in zip(xs, xs[1:]):
                k = 'a' if R.random() < .7 else c
                for o in (0, -1): p.forma([(a+o+d*1.8, j/m+d), (b+o-d*1.8, j/m+d), (b+o-d, j/m+d*2), (b+o-d, (j+1)/m-d*2), (b+o-d*1.8, (j+1)/m-d), (a+o+d*1.8, (j+1)/m-d), (a+o+d, (j+1)/m-d*2), (a+o+d, j/m+d*2)], k, t)
    return f
ripas = lambda c='tinta', n=6, w=4: lambda p: [p.traco([(i/n, -.1), (i/n, 1.1)], c, w) for i in range(n+1)]
deitadas = lambda c='tinta', n=5, w=4: lambda p: [p.traco([(-.1, i/n), (1.1, i/n)], c, w) for i in range(1, n)]
listras = lambda c='b', n=4: lambda p: [p.forma([(i/n, -.1), ((i+.5)/n, -.1), ((i+.5)/n, 1.1), (i/n, 1.1)], c, 3) for i in range(n)]
telhas = lambda c='b', n=7, m=6: lambda p: [p.forma([(x+.5/n*np.cos(a)+.5/n, j/m+.9/m+.45/m*np.sin(a)) for a in np.linspace(0, np.pi, 7)]+[(x, j/m), (x+1/n, j/m)], ('a', c)[(i % n*2+j) % 3 == 0], 4) for j in range(m-1, -1, -1) for i in range(-1, n+1) for x in [(i+(j % 2)*.5)/n]]
ladrilho = lambda c='b', n=4: lambda p: [p.forma([(i/n, j/n), ((i+1)/n, j/n), ((i+1)/n, (j+1)/n), (i/n, (j+1)/n)], ('a', c)[(i+j) % 2], 3) for i in range(n) for j in range(n)]
painel = lambda c='b', d=.10, t=5: lambda p: p.forma([(d, d), (1-d, d), (1-d, 1-d), (d, 1-d)], c, t)
portas = lambda c='b', n=2: lambda p: [p.forma([(i/n+.05, .12), ((i+1)/n-.05, .12), ((i+1)/n-.05, .90), (i/n+.05, .90)], c, 4) for i in range(n)]
aneis = lambda *cs: lambda p: [p.simb('disco', .5, .5, .49-.49*i/len(cs), c, 4) for i, c in enumerate(cs)]
saia = lambda c='b', y=.62: lambda p: p.faixa(y, 1.1, c)
flores = lambda o, cs, y=-.12, z=.36, n=7, larg=1.3: [(o.leque((x, y+.08*(i % 2), z), [-45, -5, 40], .20, .07, 'folhagem', forma='folha'), o.gema((x, y+.08*(i % 2)-.02, z+.24), .065, cs[i % len(cs)], (0, -.7, 1), .6, 7)) for i, x in enumerate(np.linspace(-larg/2, larg/2, n))]
VILA = '#f6e6c4 #d98a5f #c46f4a #8a5a3a'; FORJA = '#8d8a96 #6c6a78 #e5602f #4a3a3f'; MATA = '#e6eecb #7fae55 #f4d35e #6b4a34'; MAR = '#e4f2f5 #7cc0d8 #ffffff #3f6f96'; NOITE = '#5b4f8f #43397a #ffe08a #2b2450'
def casa(n, cores, *f, **k): return [lambda x=x: parede(f'{n}-{x}', cores, x, J(P('frente', *f), P('costas', saia('b')), P('porta', ripas(n=4), S(k.get('simb', 'sol'), .5, .25, .15, 'c')), P('viga', S('losango', .5, .5, .03, 'c', 3))), viga=k.get('viga', True)) for x in k.get('formas', ('lisa', 'porta', 'janela'))]
def todas():
    return [
    *casa('vila', VILA, tijolo('b', falha=.16)), *casa('vila', VILA, tijolo('b', falha=.16), formas=('empena',)),
    *casa('forja', FORJA, pedras('b'), formas=('lisa', 'arco'), simb='chama'),
    *casa('mata', MATA, saia('b', .66), ripas('#5f8a3d', 8, 4), Fx(.64, .68, 'd'), formas=('porta', 'janela'), simb='folha'),
    *casa('porto', MAR, deitadas('b', 9, 5), formas=('lisa', 'janela'), simb='gota'),
    *casa('ruina', NOITE, pedras('b', 4, 7), formas=('quebrada', 'arco'), simb='lua'),
    lambda: parede('treino-meia', '#d9a066 #b57a45 #e5392f #7a4f38', 'meia', P('frente', ripas(n=8), Fx(.34, .46, 'c'))),
    lambda: estrutura('pilar-da-vila', VILA, 'pilar', P('poste', tijolo('b', 2, 12, .5))),
    lambda: estrutura('coluna-do-sol', '#f3ead6 #e0c48a #fbb22c', 'coluna', P('poste', ripas('#c9b288', 10, 5), Fx(.44, .54, 'c'))),
    lambda: estrutura('cerca-branca', '#ffffff #e5dccb #7cbf3b #d9cdb8', 'cerca'),
    lambda: estrutura('piso-de-ladrilho', '#f3e3c3 #d98a5f #c46f4a', 'piso', P('topo', ladrilho('b'))),
    lambda: estrutura('piso-de-tabua', '#c98f58 #9a6a3f', 'piso', P('topo', deitadas('#7a4f38', 6, 5))),
    lambda: estrutura('escada-de-pedra', '#b9b6c4 #8d8a9c #6c6a78', 'escada', P('lado', pedras('a', 4, 4))),
    lambda: estrutura('telhado-da-vila', '#d9603f #b84a33 #e88a5f #8a5a3a', 'telhado', P('topo', telhas('b'))),
    lambda: estrutura('ponte', '#c98f58 #e5392f #fbb22c #7a4f38', 'ponte'),
    lambda: estrutura('portal-da-arena', '#e5392f #3a3244 #fbb22c #7a1f2b', 'portal', P('frente', F('c'), S('pata', .5, .5, .20, 'd'))),
    lambda: estrutura('arena-de-treino', '#f0d9a6 #8d8a96 #e5392f #c9a56a', 'palco', J(P('topo', aneis('c', 'a'), S('pata', .5, .5, .13, 'd', 4)), P('lado', ripas('tinta', 12, 4)))),
    # bancadas
    lambda: bancada('forja', FORJA, 'bigorna', 'tronco', J(P('aparelho', F('#a9afc2')), P('frente', F('#a86d3f'), ripas('#7a4f38', 9, 5)), P('tampo', F('#d9a066'), aneis('#d9a066', '#c08850', '#d9a066')))),
    lambda: bancada('fornalha', FORJA, 'forno', 'pedra', J(P('aparelho', F('a'), pedras('b', 7, 4)), P('frente', pedras('b', 5, 3)), P('lado', pedras('b', 3, 3)), P('tampo', F('b'))), tam=(1.5, 1.25, .5)),
    lambda: bancada('carpintaria', '#d9a066 #b57a45 #3b7dd8 #8a5a3a', 'morsa', 'pernas', J(P('tampo', deitadas('#8a5a31', 4)), P('fundo', F('a'), ripas('#8a5a31', 6), *[S(SIMB['cruz']*[.5, 1], x, .30, .05, 'prata', 4) for x in (.25, .45, .65)])), painel=True),
    lambda: bancada('teares', '#fdf0d8 #e86a9a #5fd0f0 #8a5a3a', 'tear', 'pernas', P('fundo', F('b'), Fx(.15, .30, 'c'), Rp('losango', .52, .07, 'creme', 6), Fx(.74, .88, 'c'))),
    lambda: bancada('cozinha', '#e5504a #fdf0d8 #fbb22c #8a5a3a', 'fogao', 'armario', J(P('frente', portas('b'), *[S('disco', x, .5, .022, 'c', 3) for x in (.42, .58)]), P('lado', painel('b')), P('tampo', F('creme'), ladrilho('#f0dcb8', 6)), P('aparelho', F('#4cc3e8'), Fx(.45, .60, 'creme')), P('fundo', F('creme'), ladrilho('#9ad8e8', 8))), painel=True),
    lambda: bancada('alquimia', '#8a4fc4 #7fe3d8 #ffd83d #4a3a6b', 'alquimia', 'armario', J(P('frente', portas('#6f3aa8'), *[S('lua', x, .5, .05, 'c') for x in (.25, .75)]), P('lado', painel('#6f3aa8')), P('tampo', F('#5f4a8a')), P('aparelho', F('vidro'), B(.45, '#e86aa0')))),
    lambda: bancada('caldeirao', '#7a6a8f #5a4a6f #8ff05a #4a3a5f', 'caldeirao', 'tronco', J(P('aparelho', F('#4a4658'), S('folha', .5, .5, .05, 'c')), P('frente', F('#8a6a4a'), ripas('#5f4632', 9, 5)), P('tampo', F('#c9a070'))), tam=(1, 1, .5)),
    lambda: bancada('incubadora', '#7fd0f0 #ffffff #ffb9a0 #3b6fa8', 'incubadora', 'armario', J(P('frente', portas('#a8e3f7', 3), S('coracao', .5, .5, .05, 'c')), P('lado', painel('#a8e3f7')), P('tampo', F('#e4f6ff')), P('aparelho', F('#fbb22c'), Rp('disco', .5, .012, 'creme', 12)))),
    lambda: bancada('runas', NOITE, 'runas', 'pedra', J(P('frente', *[S(k, x, .5, .06, 'c') for k, x in (('lua', .2), ('estrela', .5), ('sol', .8))]), P('tampo', F('b'), S('disco', .5, .5, .25, 'a'), S('estrela', .5, .5, .20, 'c')), P('aparelho', F('#8f7fd0')))),
    lambda: bancada('atelie', '#fdf0d8 #3b7dd8 #e5392f #8a5a3a', 'mapa', 'pernas', P('aparelho', F('#f6e3bd'), B(.66, '#7cc0d8', 'onda', 3, .25), lambda p: p.traco([(.2, .3), (.35, .45), (.52, .32), (.70, .48)], 'c', 7), S('cruz', .74, .46, .025, 'c', 0, 45), S('brilho', .88, .25, .05, 'd', 3))),
    # treino
    lambda: treino('boneco', '#e8c98a #d9a066 #e5392f #8a5a3a', 'boneco', J(P('corpo', lambda p: [p.traco([(-.1, y), (1.1, y)], '#b98a4b', 5) for y in (.25, .5, .75)]), P('alvo', aneis('creme', 'c', 'creme', 'c'))), lambda o: o.leque((0, .0, 1.56), [-50, -15, 20, 55], .20, .08, 'b', forma='folha')),
    lambda: treino('alvo', '#ffffff #e5392f #3b7dd8 #8a5a3a', 'alvo', J(P('alvo', aneis('creme', '#3b7dd8', 'creme', '#e5392f', '#fbb22c')), P('base', F('#d9a066'))), lambda o: [(o.viga((x, -.08, z), (x+.05, -.62, z+.06), .014, None, 'madeira', 5), o.leque((x+.05, -.58, z+.06), [0, 120, 240], .07, .05, 'b')) for x, z in ((.06, 1.13), (-.20, .94))]),
    lambda: treino('saco', '#c9473f #fdf0d8 #fbb22c #5a4a5f', 'saco', P('corpo', Fx(.12, .20, 'b'), Fx(.80, .88, 'b'), S('pata', .5, .5, .09, 'b'))),
    lambda: treino('tronco', '#c98f58 #e5392f #fbb22c #7a4f38', 'tronco', P('corpo', Fx(.10, .18, 'b'), Fx(.52, .60, 'b'), lambda p: [p.traco([(x, .2), (x+.02, .5)], '#9a6a3f', 4) for x in (.1, .35, .62, .85)])),
    lambda: treino('barreira', '#ffffff #e5392f #fbb22c #3b5fa8', 'barreira', P('corpo', *[Fx(y, y+.10, 'b') for y in np.arange(0, 1, .2)])),
    lambda: treino('argola', '#fbb22c #e5392f #ffffff #3b5fa8', 'argola', P('corpo', *[Fx(y, y+.125, 'b') for y in np.arange(0, 1, .25)])),
    lambda: treino('trave', '#d9a066 #e5392f #ffffff #3b5fa8', 'trave', P('corpo', *[lambda p, x=x: p.forma([(x, -.1), (x+.06, -.1), (x+.06, 1.1), (x, 1.1)], 'b', 4) for x in (.0, .47, .94)])),
    lambda: treino('pesos', '#4a4658 #e5392f #fbb22c #7a4f38', 'pesos', P('corpo', Fx(.42, .58, 'c'))),
    lambda: treino('cones', '#ff8a3d #e5602f #ffffff', 'cones', P('corpo', Fx(.36, .56, 'c'))),
    lambda: treino('gongo', '#fbb22c #d98a1f #e5392f #7a2f2b', 'gongo', J(P('alvo', aneis('a', 'b', 'a'), S('sol', .5, .5, .20, 'c')), P('base', F('b')))),
    lambda: treino('tatame', '#8fc47a #3f7a4f #ffffff', 'tatame', P('alvo', painel('#a8d98f', .08), S('pata', .5, .53, .18, 'c'))),
    lambda: treino('rampa', '#d9a066 #8a5a3a #ffffff', 'rampa', P('alvo', deitadas('#8a5a31', 6), *[S('seta', .5, y, .13, 'c') for y in (.30, .68)])),
    # feira, praca e acampamento
    lambda: cena('barraca-de-frutas', '#e5392f #fdf0d8 #fbb22c #a86d3f', 'barraca', J(P('pano', listras('b', 4)), P('frente', F('d'), ripas('#7a4f38', 8))), lambda o: [o.ovo(.085, 8, None, (x, y, .99+.02*(i % 2)), (1, 1, .95), 6, c) for i, (x, y, c) in enumerate([(x, y, c) for c, x0 in (('a', -.72), ('c', -.05), ('folhagem', .62)) for x, y in ((x0-.10, -.28), (x0+.10, -.28), (x0, -.10))])]),
    lambda: cena('tenda', '#3b9a8f #2a6f6b #ffd45e #8a5a3a', 'tenda', P('pano', B(.80, 'c', 'dente', 7, .12), S('sol', .5, .42, .11, 'c'))),
    lambda: cena('bandeira-da-vila', '#3b5fa8 #24407a #fbb22c #8a5a3a', 'bandeira', J(P('pano', Fx(-.1, .24, 'b'), S('pata', .5, .47, .12, 'c'), B(.70, 'c', 'dente', 7, .07)), P('corpo', F('#b9b6c4')))),
    lambda: cena('poco', '#b9b6c4 #8d8a9c #d9603f #8a5a3a', 'poco', J(P('corpo', pedras('b', 9, 3)), P('pano', F('#d9603f'), telhas('c', 8, 4)))),
    lambda: cena('fogueira', '#ff7a2e #ffb13d #fff0b0 #7a4f38', 'fogueira', P('corpo', F('#8d8a96'))),
    lambda: cena('lampiao-de-rua', '#8d8a96 #3a3244 #ffe08a #3a3244', 'poste'),
    lambda: cena('fonte', '#d6dbe8 #b0b8cf #6fd0f0', 'fonte', P('corpo', pedras('b', 10, 2))),
    lambda: cena('mural', '#e5602f #b84a33 #fdf3dc #8a5a3a', 'mural', J(P('pano', telhas('b', 9, 3)), P('frente', F('#c98f58'), *[lambda p, q=q: (p.forma([(q[0], q[1]), (q[0]+.2, q[1]), (q[0]+.2, q[1]+.36), (q[0], q[1]+.36)], 'c', 4), p.simb('disco', q[0]+.1, q[1]+.03, .014, '#e5392f', 2), p.simb(q[2], q[0]+.1, q[1]+.19, .05, q[3], 3)) for q in ((.10, .14, 'pata', '#3b7dd8'), (.40, .30, 'estrela', 'ouro'), (.70, .12, 'folha', '#4fae4a'))]))),
    lambda: cena('canteiro', '#ff8ab0 #ffd45e #ffffff #a86d3f', 'canteiro', P('frente', F('d'), deitadas('#7a4f38', 3)), lambda o: flores(o, 'abc')),
    lambda: cena('carroca', '#c98f58 #e5392f #fbb22c #a86d3f', 'carroca', P('frente', F('d'), deitadas('#7a4f38', 3), S('estrela', .5, .5, .07, 'c')), lambda o: [o.ovo(.15, 7, None, (x, y, 1.05), (1.1, 1, .8), 5, c) for x, y, c in ((-.45, .0, 'c'), (-.12, -.1, 'folhagem'), (.18, .1, 'c'), (.48, -.02, 'b'))]),
    ]
