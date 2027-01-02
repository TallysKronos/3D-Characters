"""Exemplos de transporte em cinco temas: porto, bosque, feira, gelo e astral. Cada tema traz os cascos e as pecas que combinam.
 python receitas_transporte.py [tema]     monta os transportes de cada tema: _prova/transporte_<tema>.jpg"""
from receitas_marco import *; from transporte import *
# ---- pinceis do transporte
lados = lambda *f: J(P('esquerda', *f), P('direita', *f))                                                            # os dois lados do casco com o mesmo desenho
def renda(v, c, n=8, alt=.05, sobe=True, tinta=5):
    """beirada de onda macia, sem bico: seno puro em vez de dente"""
    def f(p): L = [(x, v+np.sin(x*2*np.pi*n)*alt/2) for x in np.linspace(-.1, 1.1, 24*n+1)]; y = -.2 if sobe else 1.2; p.forma([*L, (1.1, y), (-.1, y)], c, 0); tinta and p.traco(L, 'tinta', tinta)
    return f
def costado(a, linha, faixa=None, n=4, alt=.26, junta_=9):
    """casco de tabuas corridas: a = cor, linha = emenda, faixa = cor da beirada"""
    return lambda p: (p.fundo(a), [p.traco([(-.1, y), (1.1, y)], linha, 5) for y in np.linspace(alt, 1, n+1)[1:-1]], [p.traco([((i+.5*(j % 2)+.3)/junta_, y0), ((i+.5*(j % 2)+.3)/junta_, y1)], linha, 4) for j, (y0, y1) in enumerate(zip(np.linspace(alt, 1, n+1)[:-1], np.linspace(alt, 1, n+1)[1:])) for i in range(junta_)], faixa and p.faixa(-.2, alt, faixa, 5))
def trama(a, b, n=9, m=26):
    """palha trancada, para cesto e banco"""
    return lambda p: (p.fundo(a), [p.forma([((i+.5*(j % 2)+.08)/m, (j+.16)/n), ((i+.5*(j % 2)+.50)/m, (j+.10)/n), ((i+.5*(j % 2)+.92)/m, (j+.16)/n), ((i+.5*(j % 2)+.92)/m, (j+.84)/n), ((i+.5*(j % 2)+.50)/m, (j+.90)/n), ((i+.5*(j % 2)+.08)/m, (j+.84)/n)], b, 0) for j in range(n) for i in range(-1, m)])
tabuado = lambda a, l, n=6: lambda p: (p.fundo(a), ripas(l, n, 4)(p), [p.traco([(i/n, y), ((i+1)/n, y)], l, 4) for i in range(n) for y in (((i*.37) % .5)+.12, ((i*.37) % .5)+.58)])
def almofadinha(fundo, simb, c, pontos=None): return lambda p: (p.fundo(fundo), pontos and [p.simb('disco', (i+.5*(j % 2)+.25)/6, (j+.5)/6, .016, pontos, 0) for i in range(6) for j in range(6)], p.simb(simb, .5, .5, .15, c, 5))
def vela_(fundo, simb, c, faixas=None, y=.5, sz=.13, forro=None):
    """pano da vela: cor, faixas deitadas e o simbolo do tema"""
    return P('pano', F(fundo), *([lambda p: [renda(v, (faixas, fundo)[i % 2], 4, .025, False, 0)(p) for i, v in enumerate((.74, .82, .90, .97))]] if faixas else []), *([Fx(-.1, .10, forro)] if forro else []), S(simb, .5, y, sz, c, 6))
gomos = lambda n, a, b, *f: P('pano', F(a), listras(b, n), *f)                                                       # balao: n = metade dos gomos (balao 6, balao-gota 4, balao-flor 3)
ponta = lambda a, c, y=.24: lambda p: (p.fundo(a), p.faixa(-.1, y, c, 5))
pluma = lambda a, b, c: lambda p: (p.fundo(a), p.faixa(-.1, .30, b, 0), [p.traco(curva([(.5, y+.14), (.5+k*.24, y+.05), (.5+k*.55, y-.12)], 10), c, 5) for y in np.linspace(.0, 1, 9) for k in (-1, 1)], p.traco([(.5, -.1), (.5, 1.1)], c, 9))
def raio_(a, b, c, n=8): return lambda p: (p.fundo(a), [p.forma([(.5, .5), *[(.5+np.cos(g)*.7, .5+np.sin(g)*.7) for g in (i*2*np.pi/n, (i+.5)*2*np.pi/n)]], b, 4) for i in range(n)], p.simb('disco', .5, .5, .17, c, 5))
aneis_ = lambda a, b: lambda p: (p.fundo(a), [p.simb('disco', .5, .5, r, (b, a)[i % 2], 4) for i, r in enumerate((.44, .36, .28, .20, .12, .06))])
def tema_(t, cores, pecas):
    """pecas = {'casco bote': pintura, 'motor roda': (pintura, cores proprias), ...}; cada uma vira uma receita"""
    o = []
    for k, v in pecas.items(): b, f = k.split(); pi, co, ex = (*(v if isinstance(v, tuple) else (v,)), None, None)[:3]; o.append(lambda b=b, f=f, pi=pi, co=co, ex=ex, t=t: BASES[b][0](f'{t}-{f}', co or cores, f, pi, **(ex or {})))
    return o
def porto():
    br, az, am, md = '#fff6e6', '#2f7fb0', '#ffc24a', '#a8713f'; tab = P('chao', tabuado('#dba86c', '#a8713f')); C = f'{br} #e8c590 {am} {md}'
    return tema_('porto', C, {
        'casco barco': J(lados(costado(br, '#d9c6a4', az, 5, .30, 12), lambda p: p.repete('disco', .15, .012, am, 14, 3)), tab, P('cabine', F('#fff6e6'), Fx(.80, 1.1, az), renda(.15, az, 10, .05)), P('teto', telhas('#e5604d', '#c94a3c', 16, 5))),
        'casco bote': J(lados(costado('#e5604d', '#b8443a', br, 3, .28, 8)), tab), 'casco jangada': J(P('cabine', F('#dba86c'), casca('#a8713f', 11, 4)), P('chao', trama('#f0d79a', '#dcb465', 12, 12))),
        'assento banco': J(P('estofo', listras(br, 5)), P('encosto', F(az), S('estrela', .5, .46, .15, am))), 'assento tabua': P('estofo', F('#dba86c'), veio('#a8713f', 7)),
        'motor remo': (J(P('corpo', Fx(.30, .40, '#e5604d')), P('pa', ponta(br, '#e5604d', .34))), f'#dba86c #fff6e6 #e5604d {md}'), 'motor leme': P('pa', F('#e5604d'), Fx(.60, 1.1, br)), 'motor timao': (P('corpo', veio('#7a4f2c', 6)), f'#a8713f #e8c590 {am} #7a4f2c'),
        'adorno vela-cheia': vela_(br, 'estrela', '#e5604d', '#8fc7e6', .42, .11), 'adorno vela-ponta': vela_(br, 'sol', am, '#e5604d', .70, .075), 'adorno ancora': (None, f'#8f97a8 #8f97a8 {am} #5f6a80'), 'adorno boia': (None, '#fff6e6 #e5604d #e5604d #a8713f'), 'adorno lanterna': (None, f'{br} {az} #ffe08a #3f5a78'), 'adorno carga': J(P('corpo', F('#dba86c'), veio('#a8713f', 6))),
        'proa grifim': (P('base', veio('#7a4f2c', 10)), '#dba05a #a8713f #ffc24a #8a5632')})
def bosque():
    C = '#a87a50 #c9a77a #ffc94f #6f4a30'; folha_ = lambda a, b: lambda p: (p.fundo(a), [p.traco(curva([((i+.5)/11, 1.1), ((i+.3)/11, .5), ((i-.1)/11, -.1)], 10), b, 5) for i in range(13)]); rel = P('chao', F('#8fbf55'), tufos('#a5d468', 40, .05), manchas('#ffe27a', 10, .02, 3, 'estrela'))
    return tema_('bosque', C, {
        'casco folha': (J(lados(folha_('#7fb54c', '#5a8f38')), rel), '#a5d468 #b9dc78 #ffc94f #5a8f38'), 'casco carroca': J(lados(costado('#a87a50', '#6f4a30', None, 4, .02, 6), renda(.24, '#7fae4a', 7, .14)), P('chao', F('#e9bd55'), palha())), 'casco jangada': J(P('cabine', F('#8d6242'), casca('#5f4029', 11, 5), manchas('#7fb54c', 10, .04)), rel),
        'assento almofada': (P('estofo', almofadinha('#6f9f45', 'folha', '#fff3d6', '#8fbf55')), '#6f9f45 #5a8f38 #ffc94f #6f4a30'), 'assento tabua': P('estofo', F('#c98f55'), veio('#8a5f38', 7)), 'assento bicho': J(P('corpo', trama('#d9a765', '#b98243', 6, 30)), P('estofo', almofadinha('#a5d468', 'pata', '#fff3d6'))),
        'motor roda-cheia': J(P('corpo', casca('#5f4029', 20, 4)), P('face', aneis_('#e7c48d', '#d2a468'))), 'motor remo': (J(P('corpo', casca('#6f4a30', 5, 3)), P('pa', F('#8fbf55'), nervura('#5a8f38'))), '#a87a50 #8fbf55 #ffc94f #6f4a30'), 'motor leme': P('pa', F('#8fbf55'), nervura('#5a8f38')),
        'adorno vela-folha': (J(P('pano', F('#a5d468'), nervura('#6a9a3c', 7, 7)), P('corpo', casca('#5f4029', 7, 4))), '#a5d468 #7fb54c #ffc94f #6f4a30'), 'adorno toldo': J(P('pano', F('#8fbf55'), listras('#a5d468', 7)), P('corpo', casca('#5f4029', 5, 3))), 'adorno lanterna-gancho': (P('corpo', casca('#4a3222', 6, 3)), '#a87a50 #7fae4a #ffe27a #6f4a30'), 'adorno carga': J(P('corpo', F('#c98f55'), veio('#8a5f38', 5))),
        'proa lupisco': (P('base', casca('#4a3222', 14, 4), renda(.30, '#7fae4a', 8, .16)), '#c9a070 #6f4a30 #ffc94f #6f4a30', dict(tam=.55))})
def feira():
    vm, am, cr, az, md = '#e5604d', '#ffc83d', '#fff3d6', '#3aa6a0', '#8a4f38'; C = f'{cr} #f0d9a8 {vm} {md}'; roda_ = lambda c: P('corpo', Fx(.30, .70, c))
    return tema_('feira', C, {
        'casco bonde': J(lados(F(vm), Fx(.0, .16, cr), Fx(.80, 1.1, am), lambda p: p.repete('estrela', .48, .022, am, 9, 4)), P('chao', tabuado('#dba86c', '#a8713f')), P('teto', F(cr), Fx(.55, .70, az), Fx(.86, 1.1, vm))), 'casco carruagem': (J(P('cabine', F('#f2a03c'), lambda p: [p.beira(2, am, 'reto'), [p.traco(curva([((i+.5)/12, -.1), ((i+.5)/12+.006, .5), ((i+.5)/12, 1.1)], 8), '#c9702a', 8) for i in range(12)]], renda(.15, '#5fa35a', 12, .07)), P('teto', F('#5fa35a'), nervura('#3f7f45', 1, 1), lambda p: [p.traco([((i+.5)/12, -.1), ((i+.5)/12, 1.1)], '#3f7f45', 7) for i in range(12)]), P('chao', F(vm), manchas(am, 14, .04, 3, 'estrela'))), f'#f2a03c #ffd98a {am} {md}'),
        'casco cesto': J(P('cabine', trama('#e0ad62', '#c08a42', 9, 30)), P('chao', tabuado('#dba86c', '#a8713f'))),
        'assento banco': J(P('estofo', listras(cr, 5)), P('encosto', F(am), S('coracao', .5, .46, .15, vm))), 'assento sofa': (J(P('estofo', almofadinha(vm, 'estrela', am, '#f2897a')), P('encosto', F(vm), *[S('losango', x, y, .05, '#c9493f', 0) for x in (.2, .4, .6, .8) for y in (.3, .6)]), P('corpo', F('#c9493f'), Fx(.80, 1.1, am))), f'{vm} #c9493f {am} {md}'), 'assento bicho': J(P('corpo', trama('#e0ad62', '#c08a42', 6, 30)), P('estofo', almofadinha(az, 'pata', cr))),
        'assento tabua': P('estofo', listras(cr, 5)),
        'motor roda-flor': (roda_(cr), f'{vm} {am} {az} {md}'), 'motor trilho': (J(P('corpo', F('#8f97a8'), Fx(.40, .60, '#c3c6d4')), P('face', raio_(vm, am, cr))), f'#8f97a8 {am} {cr} {md}'), 'motor catavento': P('pa', lambda p: (p.fundo(vm), p.faixa(-.1, .42, am, 5))), 'motor timao': (None, f'{am} {cr} {vm} {md}'), 'motor helice': P('pa', ponta(cr, vm)),
        'adorno balao': gomos(6, vm, am, renda(.15, az, 12, .05), Fx(.84, 1.1, az), lambda p: p.repete('estrela', .46, .030, cr, 12, 5)), 'adorno balao-flor': (gomos(3, '#ff9fb4', cr, renda(.24, vm, 6, .09), lambda p: p.repete('coracao', .55, .035, vm, 6, 5)), f'#ff9fb4 {cr} {am} {md}'), 'adorno toldo': P('pano', F(cr), listras(vm, 8)), 'adorno flamula': (P('detalhe', F(az), S('estrela', .24, .5, .10, am, 4), Fx(.86, 1.1, am)), f'{cr} {am} {az} {md}'), 'adorno lanterna': (None, f'{cr} {vm} #ffe08a {md}'), 'adorno carga': (P('corpo', F('#dba86c'), veio('#a8713f', 6)), f'{az} {vm} {am} {md}'),
        'proa rabbito': (P('base', Rp('estrela', .55, .018, vm, 10)), f'{am} {cr} {vm} #c98b3c')})
def gelo_():
    C = '#eefaff #9fbfe2 #7fe3f5 #5f78b0'
    return tema_('gelo', C, {
        'casco treno': (J(lados(F('#5f78b0'), renda(.28, '#ffffff', 7, .13), lambda p: p.repete('brilho', .60, .030, '#c2eefc', 7, 4)), P('chao', F('#dbeaf7'), manchas('#ffffff', 14, .07))), '#5f78b0 #b9d3ee #ffcf5a #4f4038'), 'casco canoa': J(lados(costado('#c6e4f5', '#8fb8dc', '#ffffff', 3, .24, 7), lambda p: p.repete('brilho', .12, .016, '#5f9fe0', 10, 3)), P('chao', F('#9fbfe2'))),
        'assento sofa': (J(P('estofo', almofadinha('#e9eef8', 'brilho', '#5f9fe0', '#ffffff')), P('encosto', F('#e9eef8'), *[S('brilho', x, y, .05, '#a9c6ec', 0) for x in (.25, .5, .75) for y in (.32, .64)]), P('corpo', F('#a8745a'), Fx(.78, 1.1, '#7d5344'))), '#f7fcff #a8745a #ffcf5a #5b4038'), 'assento almofada': (P('estofo', almofadinha('#5f86d0', 'brilho', '#eefaff', '#7fa6e0')), '#5f86d0 #9fbfe2 #ffcf5a #5f78b0'),
        'motor remo': (P('pa', ponta('#dff3fb', '#7fb4ea', .34)), '#a8745a #dff3fb #ffcf5a #5b4038'), 'adorno lanterna': (None, '#eefaff #9fbfe2 #c2f4ff #5f78b0'), 'adorno lanterna-gancho': (P('corpo', F('#5f78b0')), '#eefaff #9fbfe2 #ffe08a #5f78b0'), 'adorno balao-gota': gomos(4, '#eefaff', '#8fc4ee', renda(.20, '#5f86d0', 8, .06), Fx(.86, 1.1, '#5f86d0'), lambda p: p.repete('brilho', .52, .045, '#ffffff', 8, 5)), 'adorno carga': (P('corpo', F('#a8745a'), veio('#7d5344', 6)), '#dbeaf7 #5f86d0 #ffcf5a #7d5344'),
        'casco cesto': (J(P('cabine', trama('#b4cde6', '#8fb0d6', 9, 30), renda(.18, '#ffffff', 10, .08)), P('chao', F('#dbeaf7'))), C),
        'proa dober': (P('base', renda(.35, '#ffffff', 8, .16)), '#cfe6f5 #9fbfe2 #7fe3f5 #5f78b0')})
def astral():
    C = '#e9e0ff #b9a2e8 #ffd66b #54428f'; ceu = lambda c='#3f3278', e='#ffe9a8', n=26: lambda p: (p.fundo(c), manchas(e, n, .010, 6, 'estrela')(p))
    return tema_('astral', C, {
        'casco nave': (J(lados(F('#5d4d9e'), renda(.68, '#3f3278', 4, .12, False, 0), Fx(-.1, .14, '#ffd66b'), lambda p: (p.repete('estrela', .36, .018, '#ffe9a8', 11, 0), p.repete('disco', .80, .006, '#ffe9a8', 17, 0))), P('teto', F('#cbbcf2'), lambda p: [p.faixa(y, y+.025, c, 0) for y, c in ((.10, '#ffd66b'), (.16, '#8a76c8'), (.84, '#8a76c8'), (.90, '#ffd66b'))]), P('chao', F('#8a76c8'), listras('#9a86d6', 6))), '#8a76c8 #b9a2e8 #ffd66b #54428f'), 'casco barco': J(lados(F('#6f5bb5'), renda(.72, '#3f3278', 5, .12, False, 0), Fx(-.1, .20, '#ffd66b'), lambda p: p.repete('lua', .44, .020, '#ffe9a8', 9, 0)), P('chao', tabuado('#b9a2e8', '#8a76c8')), P('cabine', F('#e9e0ff'), Fx(.82, 1.1, '#5d4d9e'), Rp('estrela', .30, .020, '#ffd66b', 9)), P('teto', telhas('#5d4d9e', '#4a3b86', 16, 5))),
        'assento piloto': J(P('estofo', almofadinha('#5d4d9e', 'estrela', '#ffd66b')), P('encosto', F('#5d4d9e'), S('lua', .5, .45, .12, '#ffd66b'), Fx(.84, 1.1, '#3f3278'))), 'assento concha': J(P('encosto', F('#f1eaff'), lambda p: [p.traco([(.5, 1.0), (.5+np.sin(g)*.6, .95-np.cos(g)*1.0)], '#b9a2e8', 7) for g in np.linspace(-1.1, 1.1, 8)]), P('estofo', almofadinha('#ffe9a8', 'lua', '#8a76c8')), P('corpo', F('#b9a2e8'))), 'assento banco': J(P('estofo', F('#8a76c8'), manchas('#ffe9a8', 14, .02, 3, 'estrela')), P('encosto', F('#5d4d9e'), S('lua', .5, .46, .14, '#ffd66b'))),
        'motor helice': P('pa', ponta('#e9e0ff', '#ffd66b')), 'motor timao': (None, '#ffd66b #b9a2e8 #e9e0ff #54428f'), 'motor leme': P('pa', F('#5d4d9e'), S('lua', .5, .5, .16, '#ffd66b')), 'motor asa-direita': P('pa', pluma('#e9e0ff', '#b9a2e8', '#8a76c8')), 'motor asa-esquerda': P('pa', pluma('#e9e0ff', '#b9a2e8', '#8a76c8')),
        'adorno balao-comprido': (P('pano', F('#5d4d9e'), renda(.15, '#ffd66b', 6, .05), renda(.86, '#3f3278', 6, .05, False), manchas('#ffe9a8', 30, .008, 6, 'estrela'), lambda p: p.repete('lua', .46, .045, '#ffd66b', 4, 5)), '#5d4d9e #b9a2e8 #ffd66b #54428f'), 'adorno balao': (gomos(6, '#3f3278', '#5d4d9e', renda(.16, '#ffd66b', 12, .05), Fx(.84, 1.1, '#ffd66b'), lambda p: p.repete('lua', .46, .034, '#ffe9a8', 12, 4)), '#3f3278 #5d4d9e #ffd66b #54428f'), 'adorno vela-cheia': vela_('#3f3278', 'lua', '#ffd66b', '#5d4d9e', .42, .12), 'adorno lanterna': (None, '#e9e0ff #b9a2e8 #ffe9a8 #54428f'), 'adorno flamula': (P('detalhe', F('#5d4d9e'), S('lua', .24, .5, .10, '#ffd66b', 4)), C),
        'proa najarcal_bebe': (P('base', Rp('estrela', .55, .016, '#ffd66b', 12)), '#e8c36a #b9a2e8 #ffd66b #54428f')})
TEMAS = dict(porto=porto, bosque=bosque, feira=feira, gelo=gelo_, astral=astral)
def todas(): return [r for f in TEMAS.values() for r in f()]
# ---- transportes montados: (casco, {encaixe: peca}, x, y, giro, z); z = None boia na agua
LAGO = dict(bosque=((0, -2.8), (4.9, 2.6), '#7fc8dc #5f9fc0'), gelo=((3.2, 1.9), (2.5, 1.7), '#8fd0f0 #6fa9dc'))           # meio, raios e cor da agua
CENA = dict(
    porto=('#7fd0e6 #4fa9c9', [('barco', dict(mastro='vela-cheia', timao='timao', leme='leme', proa='grifim', ancora='ancora', assento1='banco', lanterna='lanterna'), -2.6, 2.0, 52, None), ('bote', dict(mastro='vela-ponta', remo1='remo', remo2='remo', leme='leme', assento1='tabua', assento2='tabua'), 3.9, .6, 58, None), ('jangada', dict(assento1='banco', carga='carga', lanterna='lanterna', remo1='remo'), .6, -3.9, 62, None)]),
    bosque=('#a9cf7c #6b5138', [('carroca', dict(roda='roda-cheia', assento1='tabua', carga='carga', toldo='toldo', puxa='dober'), -.6, 3.2, 62, 0), ('folha', dict(mastro='vela-folha', remo1='remo', remo2='remo', assento1='tabua', assento2='tabua', proa='lupisco'), 2.5, -2.6, 64, None), ('jangada', dict(mastro='vela-folha', assento1='bicho', leme='leme', lanterna='lanterna-gancho'), -2.2, -3.0, 64, None)]),
    feira=('#e9dcb8 #b39f7c', [('bonde', dict(roda='trilho', assento='banco', timao='timao', flamula='flamula', lanterna='lanterna', proa='rabbito'), 3.2, 2.0, 56, 0), ('carruagem', dict(roda='roda-flor', assento1='sofa', assento2='tabua', lanterna='lanterna', puxa='dober'), .6, -3.0, 62, 0), ('cesto', dict(balao='balao', assento1='bicho', helice='helice'), -3.9, 2.6, 30, .6)]),
    gelo=('#edf4fb #a9bcd4', [('treno', dict(assento1='sofa', carga='carga', lanterna='lanterna', proa=None, puxa='dober'), -.6, -1.6, 60, 0), ('canoa', dict(assento1='almofada', assento2='almofada', remo1='remo', remo2='remo', lanterna='lanterna'), 3.2, 1.9, 64, None), ('cesto', dict(balao='balao-gota'), -3.2, 2.9, 30, .5)]),
    astral=('#8f86c4 #4b4a80', [('nave', dict(balao='balao-comprido', asa_direita='asa-direita', asa_esquerda='asa-esquerda', helice='helice', timao='timao', assento1='piloto', assento2='piloto', lanterna='lanterna'), 2.4, 1.8, 54, .9), ('barco', dict(mastro='vela-cheia', timao='timao', leme='leme', proa='najarcal_bebe', assento1='banco', lanterna='lanterna'), -2.2, -1.4, 56, .6)]))
def cena_(t):
    from criatura import Criatura; ch, V = CENA[t]; T = {}; [T.__setitem__((o.tipo, o.nome[len(t)+1:]), o) for r in TEMAS[t]() for o in [r()]]; por = {f: o for (b, f), o in T.items()}
    M_ = [(solto(ch, lambda s: s.gira_([(-.35, 6.9), (-.02, 7.1), (0, 7.0), (0, .01)], 56, None, 'a')), 0, 0, 0)]
    if t in LAGO: (cx, cy), (rx, ry), cl = LAGO[t]; q = solto(cl, lambda s: s.gira_([(-.02, .99), (.012, 1.), (.014, .005)], 48, None, 'a', onda=lambda g: .07*np.sin(3*g)+.04*np.sin(5*g+1))); [p.update(V=p['V']*[rx, ry, 1]) for p in q.P]; M_.append((q, cx, cy, 0, .02))
    for f, L, x, y, g, z in V:
        c = T['casco', f]; z = -c.E['agua'][2] if z is None else z; Q = []
        for e in c.E:
            n = L.get(e, L.get(e.rstrip('0123456789')))
            if n == 'dober' and e == 'puxa': Q.append((Criatura('dober'), e))
            elif n:
                o = por[n]
                if f == 'canoa' and o.tipo == 'assento':                                                             # a canoa e estreita
                    if not hasattr(o, 'curto'): o.curto = True; [p.update(V=p['V']*.7) for p in o.P]
                Q.append((o, e))
        M_ += monta_(c, Q, x, y, g, z)
    if t == 'astral': M_.append((Criatura('rabbito'), 3.9, -4.0, 30))
    cena(M_, 0, 24, 1800, 1150, arq=f'{AQ}/_prova/transporte_{t}.jpg'); return t
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: print('temas:', *ex.map(cena_, sys.argv[1:] or list(CENA)))
