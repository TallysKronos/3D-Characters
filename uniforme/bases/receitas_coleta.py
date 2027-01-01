"""Exemplos de coleta e das classes. Copie a linha mais parecida e troque nome, cores e forma."""
from coleta import *; from kit import _esp; from receitas_itens import P, S, B, Fx, Rp, J, fios, favos; from receitas_natureza import F_, tufos, casca, fendas, nervura, manchas, fruta; from receitas_cenario import ladrilho, aneis, ripas, deitadas
def veios(nome, cores, forma, *f, k=2): return [lambda e=e: veio(nome, cores, forma, e, J(*f), None, k) for e in ('cheio', 'meio', 'vazio')]
barriga = lambda c='c', w=.17, t=4: lambda p: [p.forma([(x0, -.1)]+[(x0+k*w*np.interp(y, [0, .2, .6, 1], [.7, 1, .9, .3]), y) for y in np.linspace(-.02, 1.02, 12)]+[(x0, 1.1)], c, t) for x0, k in ((-.02, 1), (1.02, -1))]     # barriga clara nas duas beiradas
dois = lambda nome, y, sz, c, dx=.22, t=4, g=0: lambda p: [p.simb(nome, .5+k*dx, y, sz, c, t, g*k) for k in (-1, 1)]                                                        # o mesmo desenho nos dois lados do peixe
raias = lambda c='b', n=6, t=5: lambda p: [p.traco([(-.1, y), (.5, y+.03), (1.1, y)], c, t) for y in np.linspace(.12, .9, n)]
escamas = lambda c='b', t=3: lambda p: [p.traco([(x+.045*np.cos(a), y+.03*np.sin(a)) for a in np.linspace(.2, 2.9, 6)], c, t) for j, y in enumerate(np.linspace(.32, .82, 9)) for i in range(7) for x in (.2+(i+(j % 2)*.5)*.09,)]
nad = P('barbatana', raias('tinta', 7, 3))
trama = lambda c='b': P('corpo', *[lambda p, j=j: [p.forma([((i+(j % 2)*.5)/14, j/7+.01), ((i+(j % 2)*.5+.9)/14, j/7+.01), ((i+(j % 2)*.5+.9)/14, (j+.85)/7), ((i+(j % 2)*.5)/14, (j+.85)/7)], c, 3) for i in range(-1, 14)] for j in range(7)])
def todas():
    return [
    # veios: cheio, meio e vazio
    *veios('minerio-de-ferro', '#8d8a9c #d98a5f #fff #6c6a78', 'minerio', P('lado', fendas('d')), P('rico', S('brilho', .25, .5, .05, '#ffd0a8', 0))),
    *veios('minerio-de-ouro', '#7a6a60 #ffc22e #fff #5a4c46', 'minerio', P('lado', fendas('d')), P('rico', S('brilho', .25, .5, .05, '#fff3b0', 0)), k=5),
    *veios('veio-de-alma', '#5f5880 #7fe8f0 #fff #453f66', 'cristal', P('lado', fendas('d')), P('rico', B(.35, '#e0fdff', 'dente', 6, .1, True)), k=3),
    *veios('arvore-de-corte', '#9a6a42 #6fbf4a #fff #7a5236', 'madeira', P('lado', casca('d', 8, 5)), P('rico', tufos('#4a983f', 24, .045)), P('corte', F_('#f6dcae'), aneis('#f6dcae', '#e5bd82', '#f6dcae', '#d9a868'))),
    *veios('pe-de-framboesa', '#4f9a4a #f0456a #fff #6a5040', 'arbusto', P('lado', tufos('#37783a', 24, .035)), P('rico', favos('#ff8aa4', .07))),
    *veios('canteiro-de-nabo', '#8a5f42 #f4e8f4 #c46ae0 #6a4632', 'horta', P('lado', B(.55, '#70492f', 'onda', 7, .1)), P('rico', B(.45, '#d98af0', 'onda', 4, .1, True)), P('folha', nervura('#3f8a3a'))),
    # peixes e bichos da agua
    lambda: peixe('lambari', '#a9c4dc #f0a04a #f4f8ff #fff', 'comum', J(P('corpo', barriga(), escamas('#7f9ab8'), dois('disco', .24, .05, '#f0705a', .2)), nad)),
    lambda: peixe('dourado', '#ffc23a #e5702a #fff0c0 #fff', 'comum', J(P('corpo', barriga(), escamas('#d98f1f')), nad), tam=1.3),
    lambda: peixe('carpa-da-lua', '#f6f4ff #b9a4ff #ffffff #fff', 'comum', J(P('corpo', S('disco', .5, .30, .17, '#6f5cc4'), S('disco', .42, .68, .13, '#6f5cc4'), S('lua', .5, .30, .07, '#ffe58a', 0)), nad), tam=1.1),
    lambda: peixe('baiacu', '#ffd35a #f09a3a #fffbe8 #fff', 'redondo', J(P('corpo', barriga('c', .22), dois('disco', .45, .035, '#c97a2a', .13), dois('disco', .62, .03, '#c97a2a', .2), dois('disco', .7, .035, '#c97a2a', .08)), nad)),
    lambda: peixe('peixe-lanterna', '#3f4a8a #6a78c4 #ff9a8a #fff', 'redondo', J(P('corpo', barriga('#5f6cb0', .2)), nad), lambda o: (o.cano([(-.05, 0, .13), (-.12, 0, .21), (-.20, 0, .20)], .007, 5, None, 7, 'b'), o.ovo(.030, 8, None, (-.215, 0, .18), cor='#fff08a', m=6))),
    lambda: peixe('acara-bandeira', '#f4f0dc #ffb83a #fff #fff', 'alto', J(P('corpo', *[Fx(a, a+.10, '#3a3650') for a in (.16, .42, .70)]), nad)),
    lambda: peixe('enguia-eletrica', '#3f6ab0 #ffd83d #ffe98a #fff', 'comprido', P('corpo', barriga('c', .18), *[dois('raio', y, .05, '#ffd83d', .18) for y in (.25, .42, .59, .76)])),
    lambda: peixe('bagre', '#8a7a68 #6a5a4c #f0e0c4 #5a4a3f', 'bagre', J(P('corpo', barriga(), manchas('#6a5a4c', 14, .025)), nad)),
    lambda: peixe('arraia-pintada', '#4f8ab8 #2f5a86 #fff #fff', 'arraia', P('corpo', *[S('disco', .5+x, y, .035, '#c8ecff', 4) for x, y in ((-.18, .42), (.18, .42), (-.30, .55), (.30, .55), (-.12, .62), (.12, .62), (0, .48))])),
    lambda: peixe('espadim', '#3f6fd0 #2a4a9a #c9d4e8 #fff', 'espada', J(P('corpo', barriga('#e4ecfa', .24), *[dois('disco', y, .018, '#8ab4ff', .16, 0) for y in (.3, .42, .54, .66)]), nad), tam=1.4),
    lambda: peixe('caranguejo', '#f0603a #c43f28 #ffd08a #d94f30', 'caranguejo', P('corpo', B(.66, '#ffc49a', 'onda', 8, .08), *[S('disco', x, .25, .02, '#ffc49a', 3) for x in (.1, .35, .6, .85)])),
    lambda: peixe('lula', '#ff9ab0 #e5708f #fff #fff', 'lula', J(P('corpo', manchas('#e5708f', 18, .022)), nad)),
    lambda: peixe('cavalo-marinho', '#ffb03a #f07a3a #fff0c0 #fff', 'cavalinho', J(P('corpo', *[Fx(y, y+.006, '#d9802a') for y in np.linspace(.25, .92, 14)]), nad)),
    # pratos prontos
    lambda: prato('sopa-de-abobora', '#4f8fc4 #fff #ff9a3a #fff', 'tigela', J(P('louca', B(.55, '#f4f8ff', 'onda', 10, .2)), P('dentro', S('disco', .5, .5, .40, '#ffb45a', 0), S('folha', .42, .45, .09, 'folhagem', 4, 30), S('folha', .60, .58, .07, 'folhagem', 4, -40)))),
    lambda: prato('moqueca', '#8a4a34 #fff #f0803a #6a3526', 'panela', P('dentro', S('disco', .5, .5, .41, '#f79a4a', 0), *[S('disco', x, y, .09, c, 4) for x, y, c in ((.32, .38, '#fff0dc'), (.64, .34, '#f0453a'), (.55, .66, '#fff0dc'), (.28, .64, '#6fbf4a'))])),
    lambda: prato('frango-assado', '#fdf4e3 #d9853a #8fd05a #fff', 'assado', J(P('comida', B(.35, '#f0a85a', 'onda', 6, .12, True)), P('louca', Fx(.1, .3, '#4f8fc4')))),
    lambda: prato('peixe-grelhado', '#fdf4e3 #e0a060 #ffe58a #fff', 'peixe', J(P('comida', *[lambda p, y=y: p.traco([(-.1, y), (1.1, y)], '#8a5230', 9) for y in (.4, .55, .7)]), P('dentro', F_('#fdf4e3')), P('louca', Fx(.1, .3, '#f0705a')))),
    lambda: prato('torta-de-framboesa', '#b9c4d6 #e8b064 #fff #fff', 'torta', P('comida', *[lambda p, i=i: p.forma([((i+.25)/10, .25), ((i+.75)/10, .25), ((i+.65)/10, .62), ((i+.35)/10, .62)], '#e5405f', 4) for i in range(10)])),
    lambda: prato('ovo-na-frigideira', '#4a4656 #fff #3a3644 #8a5a3a', 'frigideira', P('dentro', lambda p: p.forma(_esp([(.25, .35), (.5, .22), (.76, .36), (.72, .62), (.52, .76), (.27, .64)], 30), '#ffffff', 5), S('disco', .5, .48, .12, '#ffc22e', 4))),
    lambda: prato('chocolate-quente', '#e5506a #fff #7a4630 #c43f58', 'caneca', J(P('louca', S('coracao', .0, .5, .10, 'creme'), S('coracao', 1., .5, .10, 'creme')), P('dentro', *[S('disco', x, y, .11, '#fff6ea', 4) for x, y in ((.36, .42), (.62, .40), (.5, .64))]))),
    lambda: prato('sorvete-de-alma', '#d8f4ff #c9a4ff #ff5a7a #fff', 'tacinha', P('comida', B(.45, '#8fe0f0', 'onda', 4, .14))),
    lambda: prato('marmita-do-tamer', '#fff #ffffff #ff6a5a #c43f3a', 'marmita', P('comida', B(.62, '#3a4a3f', 'reto'))),
    lambda: prato('salada', '#fdf4e3 #fff #8fd05a #fff', 'prato', J(P('dentro', tufos('#4f9a3c', 20, .06), *[S('disco', x, y, .09, '#f0453a', 4) for x, y in ((.35, .4), (.65, .45), (.48, .70))]), P('louca', Fx(.1, .3, '#6fbf4a')))),
    # reliquias: inteira e quebrada
    *[lambda e=e: reliquia('vaso-antigo', '#d9855a #3f3a4a #ffd35a #b5623f', 'vaso', e, P('corpo', Fx(.18, .24), Fx(.40, .66, '#f4dcb0'), lambda p: p.repete('sol', .53, .045, 'b', 7), Fx(.80, .86))) for e in ('inteira', 'quebrada')],
    *[lambda e=e: reliquia('tabuleta', '#b9a98a #8a7a5f #7fe8f0 #fff', 'tabuleta', e, P('face', S('sol', .5, .24, .11, '#5a4c3a', 0), *[S(n, x, y, .05, '#5a4c3a', 0) for y, l in ((.48, ('lua', 'gota', 'estrela')), (.63, ('folha', 'losango', 'chama')), (.78, ('raio', 'pata', 'disco'))) for x, n in zip((.3, .5, .7), l)])) for e in ('inteira', 'quebrada')],
    *[lambda e=e: reliquia('mascara-ritual', '#4fae9a #2f6f6a #ffc22e #fff', 'mascara', e, P('face', B(.28, 'c', 'dente', 7, .1, True), *[S('folha', .5+k*.18, .45, .09, '#2a2433', 5, 90) for k in (-1, 1)], Fx(.68, .74, '#2a2433'), S('losango', .5, .30, .06, '#e5502f'))) for e in ('inteira', 'quebrada')],
    *[lambda e=e: reliquia('disco-do-eco', '#8f86b8 #6a6094 #7fe8f0 #fff', 'disco', e, P('face', aneis('#8f86b8', '#7568a4', '#8f86b8', '#7568a4', '#7fe8f0'))) for e in ('inteira', 'quebrada')],
    *[lambda e=e: reliquia('guardiao-de-pedra', '#a9b4a0 #7f8c78 #7fe8f0 #77836f', 'estatueta', e, P('corpo', fendas('b', 6, 4))) for e in ('inteira', 'quebrada')],
    lambda: reliquia('fossil-espiral', '#f0e0c0 #a08a72 #fff #c9b08a', 'fossil', pinta=P('pedra', fendas('#7a6754', 6, 4))),
    lambda: reliquia('pegada-de-pedra', '#c9b08a #b59c7c #fff #7a6450', 'pegada', pinta=P('pedra', fendas('#8f785c', 6, 4))),
    # apetrechos das classes
    lambda: apetrecho('vara-de-bambu', '#d9b45a #f0453a #7a4f38 #fff', 'vara', P('cabo', *[Fx(y, y+.006, '#8a6a2a') for y in np.linspace(.1, .9, 8)])),
    lambda: apetrecho('boia', '#f0453a #fff #ffffff #ffd35a', 'boia', P('corpo', B(.5, 'creme', 'reto'))),
    lambda: apetrecho('isca', '#5fd0a0 #fff #ff8a3a #fff', 'isca', P('corpo', *[Fx(y, y+.06, '#2f8a6a') for y in (.45, .62, .79)])),
    lambda: apetrecho('rede', '#b5793f #fff #fff #7a4f38', 'rede', P('corpo', F_('#e4f2f5'), lambda p: [p.traco(q, '#6a9ab0', 5) for i in range(-5, 15) for q in ([(i/14, 0), (i/14+.36, 1)], [(i/14+.36, 0), (i/14, 1)])])),
    lambda: apetrecho('balde-de-pesca', '#5fa8e0 #a8e3ff #fff #3b6fa8', 'balde', P('corpo', Fx(.28, .36, '#3b6fa8'), Fx(.74, .82, '#3b6fa8'))),
    lambda: apetrecho('cesto-de-colheita', '#d9a860 #c08a48 #fff #a8743c', 'cesto', trama('#e8bf7a')),
    lambda: apetrecho('sonda', '#6a7290 #ffb83a #e5502f #fff', 'sonda', P('pano', F_('#2f3a5a'), aneis('#ffb83a', '#2f3a5a', '#4f6a8a'), lambda p: p.traco([(.5, .5), (.72, .30)], '#7fe8f0', 9))),
    lambda: apetrecho('pincel-de-escavacao', '#c98a4f #fff #fff #fff', 'pincel', P('corpo', F_('#f4e4c4'), ripas('#c9ae84', 14, 4))),
    lambda: apetrecho('escova-de-trato', '#8a5fc4 #b48aff #fdf4e3 #fff', 'escova', P('pano', S('pata', .5, .5, .24, 'creme'))),
    lambda: apetrecho('mamadeira', '#fffaf0 #fff #fff #7fd0f0', 'mamadeira', P('corpo', *[S('pata', x, .58, .13, '#7fd0f0') for x in (.0, .5, 1.)], *[lambda p, y=y: p.traco([(.20, y), (.28, y)], 'tinta', 5) for y in (.3, .45, .6, .75)])),
    lambda: apetrecho('cobertor', '#ffb9cc #ff9ab8 #fff #fff', 'cobertor', P('pano', ladrilho('#ffd8e2', 6), S('coracao', .5, .5, .15, '#f0507a'))),
    lambda: apetrecho('faca-de-cozinha', '#7a4f38 #fff #fff #fff', 'faca', P('cabo', *[S('disco', .5, y, .07, 'ouro', 4) for y in (.3, .7)])),
    lambda: apetrecho('colher-de-pau', '#d9a866 #b9844a #fff #fff', 'colher'),
    ]
