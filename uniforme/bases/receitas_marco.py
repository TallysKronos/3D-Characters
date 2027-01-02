"""Exemplos de marcos, letreiros e portais em cinco temas: praca, bosque, mare, gelo e astral.
 python receitas_marco.py [tema]     monta uma pracinha de cada tema: _prova/marco_<tema>.jpg"""
from receitas_fazenda import *; from marco import *
E_ = lambda base, nome, cores, bicho, pinta=None, pose=None, tam=1.6, enfeita=None: lambda: estatua(nome, cores, bicho, pinta, enfeita, base, pose, tam)
# ---- pinceis dos marcos
def veia(c='#ffffff', n=7, t=4, k=3):
    """veios finos e soltos, como os do marmore"""
    def f(p):
        R = np.random.default_rng(k)
        for i in range(n): x, y = (i+R.random())/n, R.random()*.5; P_ = [(x, y)]; [P_.append((P_[-1][0]+R.uniform(-.02, .045), P_[-1][1]+.10)) for _ in range(5)]; p.traco(curva(np.array(P_), 24), c, t)
    return f
def braco_(p, cx, cy, g, r0, r1, volta, larg, c, W=1.):
    """um braco de redemoinho: nasce fino, engorda e some"""
    q = np.linspace(0, 1, 40); a = np.radians(g)+q*volta; r = r0+(r1-r0)*q**1.15; w = larg*np.sin(np.pi*np.clip(q*.92+.04, 0, 1))**.8*(.35+q); k = p.W/p.H*W
    p.forma([(cx+np.cos(x)*(s+d), cy+np.sin(x)*(s+d)*k) for L, s_ in ((range(40), 1), (range(39, -1, -1), -1)) for i in L for x, s, d in ((a[i], r[i], s_*w[i]),)], c, 0)
def redemoinho(a, b, c, luz='#ffffff', simb='brilho', cy=.5):
    """o veu do portal: tres voltas de luz que se abrem do meio; a = fundo, b e c = voltas"""
    def f(p):
        p.fundo(a); [braco_(p, .5, cy, g, .05, .78, 3.9, .085, b) for g in (0, 72, 144, 216, 288)]; [braco_(p, .5, cy, g+30, .04, .70, 3.7, .040, c) for g in (0, 72, 144, 216, 288)]; [braco_(p, .5, cy, g+52, .10, .60, 2.6, .012, luz) for g in (0, 120, 240)]
        p.simb('disco', .5, cy, .12, c, 0); p.simb('disco', .5, cy, .075, luz, 0); [p.simb(simb, .5+np.cos(g)*r, cy+np.sin(g)*r*p.W/p.H, s, luz, 0) for g, r, s in ((.5, .26, .030), (1.9, .36, .022), (3.0, .24, .020), (3.9, .40, .030), (5.2, .31, .024), (5.9, .44, .018))]
    return f
def selo(simb, a, b, c, n=8):
    """o desenho do chao: aneis, pontas e o simbolo do tema"""
    def f(p):
        P_ = lambda g, r: (.5+np.cos(np.radians(g))*r, .5+np.sin(np.radians(g))*r); p.fundo(a); p.simb('disco', .5, .5, .47, b, 5); p.simb('disco', .5, .5, .40, a, 5); [p.simb('losango', *P_(i*360/n, .435), .030, c, 3, 90-i*360/n) for i in range(n)]
        p.simb(SIMB['sol'] if n == 8 else 'estrela', .5, .5, .36, b, 5); p.simb('disco', .5, .5, .20, a, 5); p.simb(simb, .5, .5, .13, c, 5)
    return f
def mostrador(a='#fff8e6', c='c'):
    return lambda p: (p.fundo(c), p.simb('disco', .5, .5, .43, a, 5), [p.simb('disco', .5+np.cos(i*np.pi/6)*.34, .5+np.sin(i*np.pi/6)*.34, .034 if i % 3 == 0 else .016, 'tinta', 0) for i in range(12)])
def dizeres(simb, a, t='#8a7452', c='c', y=(.60, .74)):
    """placa sem palavra: o simbolo e riscos no lugar do texto, que e do jogo"""
    return lambda p: (p.fundo(a), p.simb(simb, .5, .5-.20*(len(y) > 0), .105, c, 4), [p.traco([(.5-w, q), (.5+w, q)], t, 7) for q, w in zip(y, (.26, .17, .22))])
telhas = lambda a, b, n=10, k=5: lambda p: (p.fundo(a), [p.beira(y, (b, a)[i % 2], 'arco', n, .11, fase=.5*(i % 2)) for i, y in enumerate(np.linspace(.20, .88, k))])
runas = lambda c, ys, n=3, nome='losango', sz=.05: lambda p: [p.repete(nome, y, sz, c, n, 3, fase=0) for y in ys]          # com n = 4, uma por face, a da frente no meio
aneis = lambda c, ys, h=.02, t=4: lambda p: [p.faixa(y-h, y+h, c, t) for y in ys]
def cola(arq):
    """poe uma imagem pronta na area (o mapa de verdade do jogo, por exemplo): P('mapa', cola('mapa.png'))"""
    return lambda p: p.im.paste(Image.open(arq).convert('RGB').resize(p.im.size, Image.LANCZOS))
# ---- mapa: terra inventada, so para mostrar a pintura. g = semente; cada numero da outra ilha
_casa = np.array([(-.7, -.8), (-.7, .1), (-1, .1), (0, 1), (1, .1), (.7, .1), (.7, -.8)]); _monte = np.vstack([curva([(-1, -.7), (-.45, .25), (0, .9), (.40, .30), (1, -.7)], 22)]); _neve = np.vstack([curva([(-.42, .30), (0, .9), (.38, .34)], 12), [(.16, .18), (0, .36), (-.18, .16)]])
def mapa(mar, terra, praia, mata, traco='#7a5236', g=1, onda='#ffffff', casa='#e5604d', moldura=None, junto=False):
    """junto = as ilhas mais perto do meio, para o quadro redondo e o de folha, que cortam os cantos"""
    def f(p):
        R = np.random.default_rng(g); k = p.W/p.H/p.e; p.fundo(mar); T = np.arange(64)*2*np.pi/64
        def ilha(r): h = R.uniform(0, 6.28, 6); q = 1+sum(a*np.cos(n*T+h[i]) for i, (n, a) in enumerate(((2, .16), (3, .11), (4, .07), (5, .05), (7, .035), (9, .02)))); return np.stack([np.cos(T)*q*1.15, np.sin(T)*q*.92], 1)
        for i in range(26): x, y = (i*.618+.07) % 1, .06+.88*((i*.414+g*.17) % 1); p.traco([(x+u*.034, y-np.sin(u*np.pi)*.014) for u in np.linspace(-1, 1, 14)], onda, 4)
        I = [(.37+R.uniform(-.02, .02), .52, .205), (.82, .24+R.uniform(-.02, .03), .080), (.80, .78, .070), (.085, .13+R.uniform(0, .03), .036)]; I = [(.39, .53, .165), (.72, .32, .060), (.69, .76, .052), (.46, .16, .026)] if junto else I; C_ = [ilha(r) for *_, r in I]
        [p.simb(c*1.0, x, y, r+.022, praia, 0) for c, (x, y, r) in zip(C_, I)]; [p.simb(c, x, y, r, terra, 0) for c, (x, y, r) in zip(C_, I)]; [p.traco([(x+c[j % 64][0]*(r+.022), y-c[j % 64][1]*(r+.022)*k) for j in range(66)], traco, 4) for c, (x, y, r) in zip(C_, I)]
        x, y, r = I[0]; [p.simb(ilha(1), x+a, y+b*k, s, mata, 0) for a, b, s in ((-.10, .05, .065), (.09, -.07, .055), (.03, .09, .045))]; rio = curva(np.array([(x+.01, y-.04*k), (x-.03, y+.02*k), (x+.02, y+.07*k), (x-.01, y+.13*k), (x+.02, y+.25*k)]), 30); p.traco(rio, mar, 11)
        [(p.simb(_monte, x+a, y+b*k, s, 'prata', 4), p.simb(_neve, x+a, y+b*k, s, '#ffffff', 2)) for a, b, s in ((-.045, -.105, .036), (.045, -.100, .034), (0, -.08, .048))]
        [(p.traco([(x+a, y+b*k), (x+a, y+(b+.022)*k)], traco, 5), p.simb('gota', x+a, y+(b-.010)*k, .026, mata, 2)) for a, b in ((-.13, .03), (-.10, .055), (-.07, .03), (-.11, .09), (.10, .04), (.13, .06), (.09, .09))]
        V = [(x-.14, y-.05*k), (x+.13, y-.03*k), (x+.05, y+.12*k), (I[1][0], I[1][1]), (I[2][0], I[2][1])]; [p.simb('disco', *(np.array(A)*(1-t)+np.array(B_)*t+[0, -.03*np.sin(t*np.pi)*k]), .0055, traco, 0) for A, B_ in ((V[0], V[1]), (V[1], V[3]), (V[1], V[2]), (V[2], V[4])) for t in np.linspace(.12, .88, 11)]
        [p.simb(_casa, *v, .024 if i else .030, casa, 4) for i, v in enumerate(V)]; p.simb('brilho', .83 if junto else .91, .52, .060, traco, 0); p.simb('brilho', .83 if junto else .91, .52, .036, '#fff3d0', 0, 45); p.simb('disco', .83 if junto else .91, .52, .012, casa, 2)
        moldura and [p.traco([(a, b), (1-a, b), (1-a, 1-b), (a, 1-b), (a, b)], moldura, t) for a, b, t in ((.022, .033, 9), (.038, .057, 4))]
    return f
# ---- lojas: cada uma e um desenho que se entende sem ler
_lado = lambda P_: np.vstack([P_, (np.array(P_)*[-1, 1])[::-1]])
LOJA = dict(frasco=np.vstack([[(-.30, 1), (.30, 1), (.22, .78), (.22, .35)], curva([(.22, .35), (.70, -.20), (.58, -.82), (0, -.98), (-.58, -.82), (-.70, -.20), (-.22, .35)], 34), [(-.22, .78)]]), espada=_lado([(0, 1), (.20, .70), (.17, -.28), (.56, -.24), (.56, -.46), (.13, -.50), (.13, -.84), (.20, -1), (0, -1)]), pao=suave(np.array([(-.95, -.10), (-.80, .42), (0, .62), (.80, .42), (.95, -.10), (.72, -.50), (0, -.56), (-.72, -.50)]), 44), peixe=np.vstack([curva([(.95, 0), (.45, .46), (-.15, .40), (-.55, .06)], 20), [(-1, .50), (-.84, 0), (-1, -.50)], curva([(-.55, -.06), (-.15, -.40), (.45, -.46), (.95, 0)], 20)]), caneca=suave(np.array([(-.62, .62), (0, .56), (.50, .62), (.46, -.20), (.34, -.74), (-.06, -.82), (-.46, -.74), (-.58, -.20)]), 40), ovo=suave(np.array([(0, 1), (-.52, .40), (-.70, -.25), (-.44, -.82), (0, -.98), (.44, -.82), (.70, -.25), (.52, .40)]), 40), martelo=np.array([(-.80, .88), (.52, .88), (.86, .60), (.52, .38), (.16, .38), (.14, -1), (-.14, -1), (-.16, .38), (-.80, .38)]), camisa=_lado([(.28, .80), (.60, .72), (1, .18), (.68, -.06), (.54, .14), (.56, -.84), (0, -.90)]))
def loja(q, fundo=None, c='c', c2='creme', x=.5, y=.5, sz=.17):
    def f(p):
        if fundo: p.fundo(fundo)
        k = p.W/p.H/p.e; Q = lambda L: [(x+a*sz, y-b*sz*k) for a, b in L]
        if q == 'caneca': p.simb(regular(24)*[.34, .36], x+.54*sz, y-.04*sz*k, sz, c, 5); p.simb(regular(24)*[.17, .19], x+.54*sz, y-.04*sz*k, sz, fundo or 'a', 4)
        if q == 'pata': [p.simb(regular(24)*r*[1, e]+[a, b], x, y, sz, c, 5) for a, b, r, e in ((0, -.36, .56, .86), (-.74, .20, .24, 1.2), (-.27, .64, .25, 1.2), (.27, .64, .25, 1.2), (.74, .20, .24, 1.2))]; return      # a do kit entorta em area que estica
        p.simb(LOJA.get(q, q), x, y, sz, c, 6)
        if q == 'olho': p.simb('disco', x, y, sz*.40, 'tinta', 0); p.simb('disco', x, y, sz*.27, c2, 0); p.simb('disco', x+.1*sz, y-.1*sz*k, sz*.09, '#ffffff', 0)
        if q == 'frasco': p.simb(curva([(-.62, -.22), (-.25, -.12), (.2, -.30), (.62, -.20), (.50, -.76), (0, -.88), (-.50, -.76), (-.62, -.22)], 40), x, y, sz, c2, 0); [p.simb('disco', x+a*sz, y-b*sz*k, r*sz, '#ffffff', 0) for a, b, r in ((-.2, -.45, .10), (.18, -.60, .07), (.22, -.35, .05))]; p.traco(Q([(-.30, .84), (.30, .84)]), 'tinta', 5)
        if q == 'espada': p.traco(Q([(0, .80), (0, -.22)]), c2, 6); p.forma(Q([(.56, -.24), (.56, -.46), (-.56, -.46), (-.56, -.24)]), c2, 5)
        if q == 'pao': [p.traco(Q(curva([(a-.12, .34), (a+.04, .10), (a+.02, -.16)], 8)), c2, 11) for a in (-.45, 0, .45)]
        if q == 'peixe': p.simb('disco', x+.58*sz, y-.10*sz*k, .09*sz, 'tinta', 0); p.traco(Q(curva([(.30, .36), (.18, 0), (.30, -.36)], 10)), 'tinta', 5); [p.traco(Q(curva([(a, .16), (a-.10, 0), (a, -.16)], 8)), c2, 6) for a in (.02, -.22)]
        if q == 'caneca': p.simb(regular(24)*[.52, .16], x-.05*sz, y-.60*sz*k, sz, c2, 5); [p.traco(Q(curva([(a, .86), (a+.10, 1.02), (a-.04, 1.18), (a+.06, 1.34)], 12)), 'tinta', 5) for a in (-.30, .16)]
        if q == 'ovo': [p.simb('disco', x+a*sz, y-b*sz*k, r*sz, c2, 0) for a, b, r in ((-.28, .10, .17), (.24, .36, .12), (.28, -.30, .20), (-.20, -.52, .13), (-.02, .66, .08))]
        if q == 'martelo': p.forma(Q([(.16, .30), (.14, -1), (-.14, -1), (-.16, .30)]), c2, 5)
        if q == 'camisa': p.traco(Q(curva([(-.28, .78), (0, .46), (.28, .78)], 12)), c2, 11); p.simb('coracao', x, y+.10*sz*k, .18*sz, c2, 0)
    return f
def orla(forma, c, m=.86, t=8, larg=(1, 1)):
    """um fio de cor que acompanha o contorno da placa"""
    C = np.asarray(MOLDES[forma]())*larg; h = np.ptp(C, axis=0)/2; o_ = (C.max(0)+C.min(0))/2; q = max(h[0], h[1]*1.75)*1.01; C = (C-o_)*m/q/2; return lambda p: p.traco([(.5+a, .5-b*p.W/p.H) for a, b in np.vstack([C, C[:2]])], c, t)
def placa_(tema, forma, q, cores, fundo, c, c2, poste=None, fio='d', **k):
    """letreiro inteiro numa linha: q = desenho da loja; fundo, c e c2 = cores da placa"""
    sz = k.get('sz', dict(fachada=.105, cavalete=.115, setas=.060, gota=.135, folha=.14, nuvem=.145).get(forma, .17)); y = k.get('y', dict(gota=.58, cavalete=.36, escudo=.47, redondo=.5, tabua=.5).get(forma, .5)); f = [F(fundo)]
    if forma in MOLDES: f.append(orla(forma, fio))
    if forma == 'poste': f.append(orla('tabua', fio, larg=(1.05, 1.15)))
    if forma == 'fachada': f += [lambda p: [p.traco(curva([(.5+s*.16, .56), (.5+s*.24, .47), (.5+s*.32, .56), (.5+s*.40, .49)], 24), fio, 9) for s in (-1, 1)], lambda p: [p.simb('losango', .5+s*.43, .55, .020, c, 4) for s in (-1, 1)]]; y = k.get('y', .50)
    if forma == 'cavalete': f.append(lambda p: [p.traco([(.5-w, v), (.5+w, v)], c2, 8) for v, w in ((.64, .12), (.73, .09), (.82, .11))])
    if forma == 'setas': f = [F(fundo), lambda p: p.traco([(.30, .5), (.66, .5)], fio, 9)]; x = .20
    f.append(loja(q, None, c, c2, x=.20 if forma == 'setas' else .5, y=y, sz=sz))
    extra = []
    if forma == 'bandeirola': extra = [P('pano', F(fundo), Fx(.0, .10, c2), loja(q, None, c, c2, y=.46, sz=.24), B(.80, c2, 'onda', 4, .06))]
    if forma == 'lanterna': extra = [P('pano', F(fundo), Fx(-.1, .12, c2), Fx(.88, 1.1, c2), *[loja(q, None, c, c2, x=v, y=.5, sz=.085) for v in (.25, .5, .75)])]
    return um(letreiro, f'{tema}-{forma}-{q}', cores, forma, J(P('placa', *f), P('poste', *(poste or [casca('tinta', 5, 3)])), *extra))
def totem(tema, cores, forma, corpo, chao, luz=('#ffffff', 'c'), asa=None): return [um(viagem, f'{tema}-{f}', cores, f, J(P('corpo', *corpo), P('selo', *([chao] if callable(chao) else chao)), P('luz', F(luz[1]), B(.58, luz[0], 'onda', 4, .30), manchas(luz[0], 10, .025, 4)), P('asa', *(asa or [F('b')])))) for f in (forma, forma+'-aceso')]
def passagem(tema, cores, forma, moldura, veu, base=None, apagado=False): return [um(portal, f'{tema}-{f}', cores, f, J(P('moldura', *moldura), P('veu', veu), P('base', *(base or [F('b')])))) for f in ((forma, forma+'-apagado') if apagado else (forma,))]
# ---- cores e acabamentos de cada tema
PRACA, BOSQUE, MARE, GELO, ASTRAL = '#f3ead8 #d9c7a8 #2fa39a #c98b3c', '#c9a77a #8a9a62 #ffc94f #6f4a30', '#fff4e2 #5fc0c4 #ff8266 #b98a55', '#e4f3fc #9fbfe2 #7fe3f5 #5f78b0', '#cbbcf2 #5d4d9e #ffd66b #3f3278'
def todas():
    M, Q = (lambda *a: um(monumento, *a)), (lambda *a: um(quadro, *a)); tij = lambda c, n=5, m=10: gelo(c, n, m); musgo = lambda y=.72, n=9: (B(y, '#7fae4a', 'onda', n, .12), tufos('#a5d468', 30, .016, 5))
    pl = lambda s, a='#fff3d6', c='c': P('letra', dizeres(s, a, c=c, y=(.72, .84)))
    return [
    # ---- praca: pedra clara, bronze e verde-agua
    E_('quadrada', 'praca-dober', '#e9dfcb #d9c7a8 #2fa39a #c98b3c', 'dober', J(P('base', tij('#b9a27e', 4, 16), Fx(.74, .92, 'c')), P('topo', F('#e9dfcb')), pl('pata')), ('vitoria', .6)),
    E_('redonda', 'praca-rabbito', '#d99a4a #e9dfcb #2fa39a #8a5632', 'rabbito', J(P('base', veia('#c9b694', 10), Rp('estrela', .50, .018, 'ouro', 14)), P('topo', F('#f3ead8')), pl('coracao')), ('vitoria', .3)),
    E_('degraus', 'praca-capibaluarte', '#8fb5a4 #e9dfcb #c98b3c #6f8f80', 'capibaluarte', J(P('base', Rp('losango', .5, .016, 'c', 22)), P('topo', selo('coroa', '#e9dfcb', '#d9c7a8', '#c98b3c')))),
    M('praca-relogio', PRACA, 'relogio', J(P('corpo', veia('#d9c7a8', 12), Fx(.88, .95, 'c')), P('face', mostrador('#fff8e6', 'd')), P('topo', telhas('#2fa39a', '#25867f', 16)), P('frente', dizeres('sol', '#fff3d6')))),
    M('praca-obelisco', '#f3ead8 #d9c7a8 #e0a63c #c98b3c', 'obelisco', J(P('corpo', veia('#d9c7a8', 10), runas('#2fa39a', (.30, .42, .54), 4, 'losango', .016)), P('frente', dizeres('coroa', '#fff3d6')))),
    M('praca-memorial', '#f3ead8 #d9c7a8 #e5604d #5fa35a', 'memorial', J(P('corpo', veia('#d9c7a8', 9)), P('frente', dizeres('coracao', '#fff8e6', y=(.56, .70, .84))), P('face', F('#2fa39a'), S('estrela', .5, .5, .34, '#ffd66b')))),
    *passagem('praca', PRACA, 'arco', [tij('#cdb994', 16, 4), aneis('c', (.22, .78), .012)], redemoinho('#1f8f8c', '#37b8ac', '#8ce6cf'), [tij('#b9a27e', 3, 12)], True),
    placa_('praca', 'redondo', 'pao', '#f3ead8 #d9c7a8 #e5604d #8a5632', '#fff3d6', '#d9913f', '#8a4f24'), placa_('praca', 'escudo', 'espada', '#f3ead8 #d9c7a8 #e5604d #5a4638', '#c9493f', '#e6e9f2', '#ffcb52', fio='#ffcb52'), placa_('praca', 'fachada', 'frasco', '#f3ead8 #d9c7a8 #ffcf5a #8a5632', '#2fa39a', '#eafcf6', '#ff7fa0', fio='#8ce6cf'), placa_('praca', 'tabua', 'martelo', '#f3ead8 #d9c7a8 #e5604d #8a5632', '#f0dcb4', '#8f97a8', '#a8713f'), placa_('praca', 'bandeirola', 'pata', '#f3ead8 #d9c7a8 #e0a63c #8a5632', '#2fa39a', '#fff3d6', '#ffcb52'), placa_('praca', 'setas', 'sol', '#f3ead8 #d9c7a8 #2fa39a #8a5632', '#fff3d6', '#e0a63c', 'd', fio='#8a7452'),
    *totem('praca', PRACA, 'coluna', [veia('#d9c7a8', 9), Fx(.20, .26, 'c')], selo('seta', '#f3ead8', '#2fa39a', '#ffcb52'), ('#e6fff8', '#45cdb8')),
    Q('praca-moldura', '#fff3d6 #d9c7a8 #e0a63c #8a5632', 'moldura', J(P('mapa', mapa('#8fd6dc', '#b9d98a', '#f6e3b0', '#6fae5a', g=1)), P('moldura', veio('tinta', 5)))),
    Q('praca-cavalete', '#fff3d6 #d9c7a8 #e0a63c #a8713f', 'cavalete', P('mapa', mapa('#8fd6dc', '#b9d98a', '#f6e3b0', '#6fae5a', g=5))),
    # ---- bosque: tronco, musgo e vaga-lume
    E_('rocha', 'bosque-gravurso', '#a9a894 #8b8f80 #ffc94f #6f4a30', 'gravurso_crianca', J(P('base', manchas('#a3a796', 14, .03), B(.42, '#7fae4a', 'onda', 8, .14, True)), P('topo', F('#8fbf55'), tufos('#a5d468', 30, .05))), ('ataque', .35)),
    E_('flor', 'bosque-brotim', '#b98a5a #7fae4a #ffc94f #6f4a30', 'brotim', J(P('base', listras('#6a9a3c', 12)), P('topo', F('#ffe38a'), manchas('#f0b03e', 30, .035)))),
    E_('redonda', 'bosque-lupisco', '#9aa58c #8a6242 #ffc94f #6f4a30', 'lupisco', J(P('base', casca('#5f4029', 26, 5), *musgo(.80, 12)), P('topo', F('#e7c48d'), lambda p: [p.simb('disco', .5, .5, r, c, 4) for r, c in ((.44, '#d9b078'), (.32, '#e7c48d'), (.20, '#d9b078'), (.09, '#e7c48d'))]), pl('folha', '#f2dcae'))),
    M('bosque-circulo', '#a9ac9c #8fb968 #ffc94f #6f4a30', 'circulo', J(P('corpo', manchas('#bfc2b2', 12, .035), S('folha', .5, .58, .030, '#dff08a', 4), B(.84, '#7fae4a', 'onda', 7, .10)), P('topo', F('#8fbf55')), P('face', selo('folha', '#c9b98e', '#8a9a62', '#ffc94f')))),
    M('bosque-sino', '#e0a63c #8b8f80 #ffc94f #7a5236', 'sino', J(P('corpo', B(.74, '#c9852e', 'onda', 10, .06), Rp('folha', .50, .030, '#fff0b0', 8)), P('topo', F('#7fae4a')))),
    *passagem('bosque', '#a87a50 #7fb54c #ffe27a #6f4a30', 'raizes', [casca('#6f4a30', 9, 5), manchas('#8fbf55', 16, .07)], redemoinho('#2f7d4f', '#57ad5b', '#b9e072', '#fbffd0', 'folha'), None, True),
    placa_('bosque', 'folha', 'frasco', '#c9a77a #8a9a62 #ffc94f #6f4a30', '#a5d468', '#f2ffe0', '#e5604d', fio='#6a9a3c'), placa_('bosque', 'tabua', 'caneca', '#c9a77a #8a9a62 #ffc94f #6f4a30', '#e7c48d', '#b5723c', '#fff3d6', fio='#a8713f'), placa_('bosque', 'poste', 'pata', '#c9a77a #8a9a62 #ffc94f #6f4a30', '#f2dcae', '#6a9a3c', 'd', fio='#a8713f', sz=.15), placa_('bosque', 'cavalete', 'ovo', '#c9a77a #8a9a62 #ffc94f #6f4a30', '#4f6b45', '#fff3d6', '#ffc94f'),
    *totem('bosque', '#b08a5c #8fb968 #ffe27a #6a8f45', 'broto', [casca('#7a5236', 12, 4), *musgo(.84, 6)], selo('folha', '#a9cf7c', '#6a9a3c', '#ffe27a'), ('#fffbd0', '#ffd24f'), [F('b')]),
    Q('bosque-folha', '#d9e6a0 #8a9a62 #ffc94f #6f4a30', 'folha', J(P('mapa', mapa('#b9d6a0', '#e3dba0', '#f5efc8', '#6f9f45', g=2, onda='#e2f0cf', junto=True)), P('moldura', casca('tinta', 7, 3)))),
    Q('bosque-mesa', '#f2dcae #8a9a62 #ffc94f #7a5236', 'mesa', J(P('mapa', mapa('#b9d6a0', '#e3dba0', '#f5efc8', '#6f9f45', g=7, onda='#e2f0cf')), P('moldura', casca('tinta', 9, 3)))),
    # ---- mare: madeira clara, coral e agua
    E_('rocha', 'mare-grifim', '#7fc4c0 #b9ab98 #ff8266 #b98a55', 'grifim', J(P('base', manchas('#d2c6b4', 14, .03), B(.66, '#5fc0c4', 'onda', 9, .10)), P('topo', F('#f3dfae'), manchas('#dcbf80', 24, .025)))),
    E_('degraus', 'mare-caravelume', '#e9d3b4 #fff4e2 #ff8266 #b98a55', 'caravelume', J(P('base', F('#5fc0c4'), B(.5, '#48a9b0', 'onda', 20, .22)), P('topo', F('#8fe0de'), onda_()))),
    E_('flor', 'mare-corolho', '#f2a892 #ff8266 #5fc0c4 #b98a55', 'corolho', J(P('base', listras('#f2694e', 10)), P('topo', F('#ffe6d2'), onda_('#ffb9a2')))),
    M('mare-farol', '#fff4e2 #c9b594 #ffe27a #2f7f95', 'farol', J(P('corpo', aneis('#ff6f56', (.34, .60, .86), .065)), P('topo', telhas('#ff6f56', '#e0553f', 14)))),
    M('mare-arco', '#fff4e2 #c9b594 #ff8266 #2f9aa5', 'arco', J(P('corpo', aneis('#5fc0c4', (.30, .70), .03), runas('#ff8266', (.38, .62), 4, 'estrela', .018)), P('frente', F('#2f9aa5'), S(LOJA['peixe'], .5, .5, .20, '#fff4e2')))),
    *passagem('mare', '#fff4e2 #5fc0c4 #ffe9a0 #ff8266', 'anel', [lambda p: [p.beira(y, ('#9fe3e0', '#fff4e2')[i % 2], 'onda', 2, .025) for i, y in enumerate(np.linspace(.06, .94, 12))]], redemoinho('#1f7fa8', '#35a9c9', '#8fe6ea', '#ffffff', 'gota')),
    placa_('mare', 'gota', 'peixe', '#fff4e2 #5fc0c4 #ff8266 #b98a55', '#5fc0c4', '#fff4e2', '#ff8266', fio='#2f8f9a'), placa_('mare', 'nuvem', 'camisa', '#fff4e2 #5fc0c4 #ff8266 #b98a55', '#fff4e2', '#ff8266', '#ffffff', fio='#5fc0c4'), placa_('mare', 'lanterna', 'estrela', '#fff4e2 #5fc0c4 #ff8266 #b98a55', '#ffe9c0', '#ff8266', '#5fc0c4'), placa_('mare', 'cavalete', 'peixe', '#fff4e2 #5fc0c4 #ff8266 #b98a55', '#2f7f95', '#fff4e2', '#ffd08a'),
    *totem('mare', '#fff4e2 #5fc0c4 #9ff0ec #b98a55', 'sino', [aneis('#ff8266', (.16, .84), .02), casca('#e3cda4', 8, 3)], selo('estrela', '#f3dfae', '#5fc0c4', '#ff8266'), ('#f0ffff', '#4fc8e0')),
    Q('mare-pergaminho', '#f6e6c0 #e3cda4 #ff8266 #2f7f95', 'pergaminho', J(P('mapa', mapa('#f6e6c0', '#e9cf94', '#fff6dc', '#b9a25c', '#8a5a36', g=3, onda='#d9b97e', casa='#e5604d', moldura='#8a5a36')), P('moldura', casca('tinta', 6, 3)))),
    Q('mare-redondo', '#fff4e2 #5fc0c4 #ff8266 #b98a55', 'redondo', J(P('mapa', mapa('#6fcbd6', '#f0d79a', '#fff3cf', '#7fb86a', g=4, junto=True)), P('moldura', *[lambda p, i=i: p.faixa(i/12, (i+.5)/12, '#fff4e2', 0) for i in range(12)]))),
    # ---- gelo: neve, cristal e azul fundo
    E_('quadrada', 'gelo-cervarco', '#cfe6f5 #9fbfe2 #7fe3f5 #5f78b0', 'cervarco', J(P('base', tij('#86a8d0', 4, 14), B(.30, '#ffffff', 'onda', 12, .16, True)), P('topo', F('#f7fcff')), pl('brilho', '#eefaff', '#5f9fe0'))),
    E_('rocha', 'gelo-barrancor', '#b4c6e0 #9db2cf #7fe3f5 #5f78b0', 'barrancor', J(P('base', manchas('#b9cbe2', 12, .03), B(.46, '#ffffff', 'onda', 8, .16, True)), P('topo', F('#f7fcff')))),
    E_('redonda', 'gelo-dobrim', '#dff3fb #9fbfe2 #7fe3f5 #5f78b0', 'dobrim', J(P('base', Rp('brilho', .50, .022, '#eefaff', 12), B(.22, '#ffffff', 'onda', 12, .12, True)), P('topo', F('#f7fcff')), pl('pata', '#eefaff', '#5f9fe0')), ('vitoria', .5)),
    M('gelo-obelisco', '#d3ecfa #9fbfe2 #7fe3f5 #5f78b0', 'obelisco', J(P('corpo', B(.16, '#ffffff', 'dente', 12, .14, True), runas('#5f9fe0', (.40, .54, .68), 4, 'brilho', .022)), P('frente', dizeres('brilho', '#eefaff', '#86a8d0', '#5f9fe0')))),
    M('gelo-relogio', '#dcebf7 #9fbfe2 #ffcf5a #5f78b0', 'relogio', J(P('corpo', tij('#b4cde6', 9, 12)), P('face', mostrador('#f7fcff', '#5f78b0')), P('topo', telhas('#5f78b0', '#52699e', 14), B(.42, '#ffffff', 'onda', 10, .16, True)), P('frente', dizeres('brilho', '#eefaff', '#86a8d0', '#5f9fe0')))),
    *passagem('gelo', '#d3ecfa #7fa6d8 #a8f4ff #5f78b0', 'cristal', [F('#d3ecfa'), manchas('#ffffff', 14, .07)], redemoinho('#4f7fcf', '#74aae8', '#c2eefc'), None),
    *passagem('gelo', '#e4f3fc #9fbfe2 #a8f4ff #6a86c0', 'espelho', [aneis('#9fd0ee', np.linspace(.08, .92, 8), .014, 0)], redemoinho('#5f8fd8', '#8fbcf0', '#dff8ff'), None, True),
    placa_('gelo', 'escudo', 'martelo', '#e4f3fc #9fbfe2 #7fe3f5 #5f78b0', '#eefaff', '#5f78b0', '#c98b5a', fio='#7fa6d8'), placa_('gelo', 'redondo', 'caneca', '#e4f3fc #9fbfe2 #7fe3f5 #5b4038', '#a8745a', '#fff3e0', '#7d4a34', fio='#e9cba8'), placa_('gelo', 'fachada', 'brilho', '#e4f3fc #9fbfe2 #ffcf5a #5f78b0', '#eefaff', '#5fb4ea', 'b', fio='#7fa6d8'),
    *totem('gelo', '#d3ecfa #9fbfe2 #a8f4ff #5f78b0', 'pedra', [B(.20, '#ffffff', 'onda', 8, .14, True)], selo('brilho', '#eefaff', '#7fa6d8', '#ffffff'), ('#ffffff', '#6fd8f2'), [F('#f7fcff')]),
    Q('gelo-mesa', '#eefaff #9fbfe2 #ffcf5a #5f78b0', 'mesa', J(P('mapa', mapa('#8fb8e6', '#f2faff', '#d3ecfa', '#a9cbe6', '#4f6596', g=6, casa='#5f78b0')), P('moldura', tij('#4f6596', 3, 6)))),
    # ---- astral: noite, lua e dourado
    E_('degraus', 'astral-anubitie', '#e8c36a #5d4d9e #ffd66b #3f3278', 'anubitie', J(P('base', F('#3f3278'), Rp('lua', .5, .020, 'c', 14)), P('topo', selo('olho', '#cbbcf2', '#5d4d9e', '#ffd66b')))),
    E_('redonda', 'astral-najarcal', '#b9a8e6 #5d4d9e #ffd66b #3f3278', 'najarcal_bebe', J(P('base', manchas('#ffe9a8', 26, .008, 6, 'estrela'), B(.80, '#3f3278', 'onda', 14, .08)), P('topo', F('#cbbcf2')), pl('lua', '#3f3278'))),
    E_('flor', 'astral-tiquim', '#f0dcae #8a6fd0 #ffd66b #3f3278', 'tiquim', J(P('base', listras('#7558bd', 12)), P('topo', F('#ffe9a8'), manchas('#ffd66b', 24, .035)))),
    M('astral-globo', '#4f6fc0 #5d4d9e #ffd66b #e0a63c', 'globo', P('corpo', *[S(suave(np.array([(-.9, .2), (-.3, .7), (.5, .5), (.9, -.1), (.2, -.3), (-.1, -.8), (-.5, -.3)])*[1, k], 30), x, y, s, '#8fd6a0', 4) for x, y, s, k in ((.14, .42, .10, 1), (.44, .55, .11, -1), (.70, .36, .09, 1), (.90, .64, .08, -1))])),
    M('astral-sino', '#ffd66b #5d4d9e #fff0b8 #3f3278', 'sino', J(P('corpo', B(.76, '#e0a63c', 'onda', 10, .06), Rp('estrela', .50, .030, '#fff8dc', 8)), P('topo', F('#8a6fd0')))),
    *passagem('astral', '#f1eaff #5d4d9e #ffd66b #8a76c8', 'lua', [manchas('#ffd66b', 14, .05, 3, 'estrela'), aneis('#cbbcf2', (.14, .86), .03)], redemoinho('#2e2566', '#5d4d9e', '#a68ce8', '#ffe9a8', 'estrela'), [B(.5, '#3f3278', 'onda', 10, .12)], True),
    *passagem('astral', '#f1eaff #c9b8ee #ffd66b #8a76c8', 'nuvem', [B(.62, '#d6c8f5', 'onda', 4, .05)], redemoinho('#6a4fc0', '#9a7fe6', '#dccbff', '#fff6cf', 'estrela'), None),
    placa_('astral', 'nuvem', 'lua', '#f1eaff #5d4d9e #ffd66b #8a76c8', '#3f3278', '#ffd66b', '#fff0b8', fio='#8a76c8'), placa_('astral', 'bandeirola', 'olho', '#f1eaff #5d4d9e #ffd66b #8a76c8', '#5d4d9e', '#ffd66b', '#cbbcf2'), placa_('astral', 'lanterna', 'lua', '#f1eaff #5d4d9e #ffd66b #8a76c8', '#ffe9a8', '#5d4d9e', '#8a76c8'), placa_('astral', 'poste', 'ovo', '#f1eaff #5d4d9e #ffd66b #54428f', '#fff6df', '#8a6fd0', '#ffd66b', fio='#cbbcf2', sz=.15),
    *totem('astral', '#8a76c8 #5d4d9e #ffd66b #3f3278', 'pena', [F('#ffd66b')], selo('lua', '#cbbcf2', '#5d4d9e', '#ffd66b'), ('#fffbe0', '#ffd66b'), [F('#cbbcf2'), lambda p: [p.traco(curva([(.5, y+.10), (.5+k*.24, y+.02), (.5+k*.50, y-.13)], 10), '#8a76c8', 6) for y in np.linspace(.10, 1, 10) for k in (-1, 1)], lambda p: p.traco([(.5, -.1), (.5, 1.1)], '#ffd66b', 12)]),
    Q('astral-redondo', '#3f3278 #5d4d9e #ffd66b #8a76c8', 'redondo', J(P('mapa', mapa('#3f3278', '#8a76c8', '#cbbcf2', '#6a57b0', '#241c52', g=8, onda='#8f80d0', casa='#ffd66b', junto=True)), P('moldura', manchas('#ffd66b', 20, .010, 3, 'estrela')))),
    Q('astral-pergaminho', '#efe6ff #cbbcf2 #ffd66b #5d4d9e', 'pergaminho', J(P('mapa', mapa('#efe6ff', '#c9b8ee', '#ffffff', '#9a86d6', '#54428f', g=9, onda='#c0aeea', casa='#ffb93c', moldura='#54428f')), P('moldura', manchas('#ffd66b', 12, .012, 3, 'estrela')))),
    ]
# ---- pracinhas montadas: estatua, monumento, portal, letreiros, totem, quadro, chao, bichos
CENA = dict(praca=('praca-dober', 'praca-relogio', 'praca-arco', ('setas', 'sol'), 'praca-coluna-aceso', 'praca-cavalete', '#dccfb4 #b39f7c', 'rabbito', 'dober'), bosque=('bosque-gravurso', 'bosque-sino', 'bosque-raizes', ('poste', 'pata'), 'bosque-broto-aceso', 'bosque-mesa', '#8fb968 #6b5138', 'brotim', 'rabbito'), mare=('mare-grifim', 'mare-farol', 'mare-anel', ('cavalete', 'peixe'), 'mare-sino-aceso', None, '#f0dcae #c9a873', 'corolho', 'rabbito'), gelo=('gelo-dobrim', 'gelo-relogio', 'gelo-cristal', None, 'gelo-pedra-aceso', 'gelo-mesa', '#edf4fb #a9bcd4', 'cervarco', 'rabbito'), astral=('astral-najarcal', 'astral-globo', 'astral-lua', ('poste', 'ovo'), 'astral-pena-aceso', None, '#8f86c4 #4b4a80', 'tiquim', 'dober'))
def cena_(t):
    from criatura import Criatura; from escultura import quem; E, Mo, Po, Le, Vi, Qu, ch, x1, x2 = CENA[t]; T = {}
    for r in todas():
        if any(isinstance(c.cell_contents, str) and c.cell_contents.startswith(t+'-') for c in r.__closure__): o = r(); T[o.tipo, o.nome] = o       # so as pecas deste tema
    chao = solto(ch, lambda s: s.gira_([(-.35, 6.4), (-.02, 6.6), (0, 6.5), (0, .01)], 48, None, 'a')); M_ = [(chao, 0, 0, 0), (T['portal', Po], -.3, 3.4, 0), (T['monumento', Mo], 3.7, 2.2, -12), (T['estatua', E], -3.8, 1.5, 16), (T['viagem', Vi], 2.5, -1.7, 0), (Criatura(quem(x1)), -.9, -2.6, 20), (Criatura(quem(x2)), .5, .6, 25)]
    if Le: M_.append((T['letreiro', f'{t}-{Le[0]}-{Le[1]}'], 4.9, -.4, -14))
    if Qu: M_.append((T['quadro', Qu], -3.4, -2.3, 22))
    cena(M_, 18, 26, 1700, 1050, arq=f'{AQ}/_prova/marco_{t}.jpg'); return t
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: print('pracas:', *ex.map(cena_, sys.argv[1:] or list(CENA)))
