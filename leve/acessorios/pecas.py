"""A colecao: 8 chapeus, 8 mascaras e 8 acessorios, cada um tirado da ficha de um soulmonster (mascotes/refs/soulmons-501)."""
from oficina import *
from chapeus import LISTA as CHAPEUS          # os chapeus sao de pano e moram em chapeus.py
from panos import PANOS, costas, frente       # cachecol, capa, mochila, bolsa e asas tambem sao de pano
LISTA = {**CHAPEUS, **PANOS}
def peca(tipo, mon):
    def d(f): LISTA[f.__name__] = (tipo, mon, f); return f
    return d
# ---------------------------------------------------------------- mascaras: rosto inteiro do soulmonster, desenhado na frente de um relevo dobrado
def relevo(p, cont, meio, prof=None, esq=None, fundo='traco'):   # cont: contorno da metade esquerda dela, de cima para baixo; meio: (x, z, quanto avanca)
    esq = esq or cont; c = cont+[(-x, z) for x, z in esq[::-1] if x > 1e-6]; B = prof or (lambda x, z: -1.30+.62*min(1.2, abs(x)/1.1)**1.6+.10*max(0, z-.8)); pts = [(x, z, B(x, z)) for x, z in c]+[(s*x, z, B(x, z)-d) for x, z, d in meio for s in ((1, -1) if x else (1,))]; Q = [v3(x, y, z) for x, z, y in pts]; p.area = (min(x for x, _ in c)-.05, max(x for x, _ in c)+.05, min(z for _, z in c)-.05, max(z for _, z in c)+.05)
    for t in delaunay([(q[0], q[2]) for q in Q]):
        m = sum(Q[i] for i in t)/3
        if dentro((m[0], m[2]), c): p.face([Q[i] for i in t], 'traco', ('v', (0, -1, 0)), True); p.face([Q[i]+[0, .07, 0] for i in t], fundo, ('v', (0, 1, 0)))
    P = [Q[i] for i in range(len(c))]; [p.face([P[i], P[i-1], P[i-1]+[0, .07, 0], P[i]+[0, .07, 0]], p.borda if hasattr(p, 'borda') else fundo, (0, P[i][1], 0)) for i in range(len(c))]; p.linha(c+[c[0]], .07, 'traco', False); p.cont = P; return B
def acha(p, x, z): r = [(np.linalg.norm(q-[x, q[1], z]), i) for i, q in enumerate(p.cont)]; return p.cont[min(r)[1]]
def pinta(p, base, cont): p.poli(cont+[(-x, z) for x, z in cont[::-1]], base, False)
@peca('mascara', '088 Dobrinco')
def mascara_dobrinco(c):
    p = Peca('mascara_dobrinco', 'head', dict(preto='3B3B47', preto2='2B2B36', creme='F8EBD6', laranja='EE8A24', iris='E98A1F', areia='E3CDAE')); C = [(0, .78), (.32, .86), (.62, 2.0), (1.05, .75), (1.22, 0), (.85, -.75), (0, -1.55)]; E = [(0, .78), (.32, .86), (.55, 1.55), (1.45, 1.10), (1.10, .72), (1.22, 0), (.85, -.75), (0, -1.55)]
    pinta(p, 'preto', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(0, .78), (.6, .3), (1.22, .3), (1.05, .8)], 'preto2'); p.poli([(.45, .95), (.64, 1.78), (.90, .85)], 'creme', False); p.poli([(-.45, .95), (-.56, 1.42), (-.98, .85)], 'creme', False); p.poli([(-.60, 1.50), (-1.42, 1.10), (-1.05, 1.0)], 'laranja', False); p.linha([(.60, 1.85), (.52, .95)], .05, 'laranja', False)
    p.poli([(0, .30), (.10, -.12), (.52, -.42), (1.18, -.18), (.85, -.75), (0, -1.55)], 'creme'); p.poli([(0, -.95), (.85, -.75), (0, -1.55)], 'areia'); p.olho(.52, .05, .19, .23, 'iris', .12); p.poli([(.36, .48), (.72, .55), (.60, .40)], 'laranja'); p.poli([(-.17, -.42), (.17, -.42), (0, -.66)], 'traco', False); p.linha([(0, -.66), (0, -.8), (.3, -.92)], .035); relevo(p, C, [(0, .30, .02), (0, -.45, .42), (0, -.90, .25), (.5, .1, .02), (.45, -.55, .10)], esq=E, fundo='preto2')
    q = p.cont; a = [i for i, x in enumerate(q) if x[2] < .01]; p.corda([q[i] for i in a], .06, 'laranja', 4); b = acha(p, 1.22, 0); p.bola(b, .13, 'ouro', 5, 3); [p.fita([b, b+[.25, .05, -.35-.1*g], b+[.42+.15*g, .15, -.95]], [.08, .22, .28], (1, 0, .3), ['creme', 'laranja'], 'laranja') for g in (0, 1)]; return p
@peca('mascara', '156 Pavioz')
def mascara_pavioz(c):
    p = Peca('mascara_pavioz', 'head', dict(vinho='A51F3C', roxo='4A2340', roxo2='35182F', creme='F4DFCB', areia='D9B9A6', iris='E8344A')); C = [(0, .42), (.38, .62), (1.50, 1.95), (1.28, .25), (.80, -.62), (0, -1.62)]; pinta(p, 'creme', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(0, -.1), (0, -1.7), (.80, -.62), (1.0, -.25)], 'areia'); p.poli([(0, -.15), (0, -1.7), (.50, -.75)], 'creme')
    p.poli([(0, .42), (.38, .62), (1.50, 1.95), (1.28, .25), (1.05, -.18), (.55, .0), (.20, .22), (0, -.05)], 'roxo'); p.poli([(.62, .72), (1.50, 1.95), (1.28, .25), (.9, .42)], 'vinho'); p.poli([(.38, .62), (1.5, 1.95), (.72, .82)], 'roxo2'); p.poli([(-.10, .30), (.10, .30), (.16, -.10), (0, -.45), (-.16, -.10)], 'creme', False); p.olho(.52, .02, .24, .13, 'iris', .30); p.linha([(.18, .02), (.85, .30)], .07, 'roxo2')
    relevo(p, C, [(0, .05, .28), (0, -.40, .35), (.50, .05, 0), (.45, -.55, .06)], fundo='roxo2'); b = acha(p, 0, -1.62)+[0, .03, 0]; p.bola(b, .13, 'vinho', 5, 3); [p.fita([b, b+[g*.18, 0, -.35], b+[g*.42, .05, -.75]], [.10, .20, .30], (1, 0, 0), 'vinho', 'vinho') for g in (1, -1)]; return p
@peca('mascara', '196 Sussurim')
def mascara_sussurim(c):
    p = Peca('mascara_sussurim', 'head', dict(magenta='B51F78', escuro='7E1459', creme='FBE8D4', rosa='E86AA8', iris='F6B21F', teal='1C6E86')); C = [(0, .72), (.38, .88), (.92, 1.95), (1.12, .72), (1.18, -.1), (.72, -.9), (0, -1.5)]; E = [(0, .72), (.38, .88), (.62, 1.05), (1.0, .95), (1.18, .5), (1.18, -.1), (.72, -.9), (0, -1.5)]; pinta(p, 'magenta', [(0, 3), (3, 3), (3, -3), (0, -3)])
    p.poli([(0, .15), (.45, .48), (.95, .40), (1.18, -.1), (.72, -.9), (0, -1.5)], 'creme'); p.poli([(.55, .98), (.90, 1.75), (1.0, .85)], 'creme', False); p.elip(0, .48, .13, .13, 'rosa', False); p.elip(.05, .52, .11, .11, 'magenta', False); p.olho(.50, -.02, .22, .27, 'iris'); p.poli([(-.06, -.42), (.06, -.42), (0, -.50)], 'escuro', False); p.elip(0, -.75, .09, .12, 'traco', False); p.elip(0, -.77, .055, .07, 'rosa', False)
    relevo(p, C, [(0, .15, .06), (0, -.42, .26), (.5, 0, .03), (.4, -.6, .10)], esq=E, fundo='escuro'); b = acha(p, -1.0, .95); p.corda([v3(-.75, b[1], .85), v3(-.95, b[1], 1.45), v3(-1.35, b[1], 1.68), v3(-1.72, b[1], 1.42), v3(-1.62, b[1], 1.05), v3(-1.38, b[1], 1.12)], [.30, .27, .23, .18, .12, .04], ['magenta', 'escuro'], 6)
    for g in (1, -1): a = v3(g*1.12, -.62, .25); t = a+[g*1.0, .25, .30]; p.corda([a, t], .055, 'ouro', 4); p.pano([a, t, t+[-g*.12, .05, -.75], a+[g*.55, .05, -.55], a+[g*.32, .02, -.85], a+[0, 0, -.5]], a+[g*.45, .05, -.15], 'creme', 'rosa', (0, -1, 0)); p.bola(t, .08, 'ouro', 5, 2)
    b = acha(p, 0, -1.5)+[0, .03, 0]; p.bola(b, .11, 'ouro', 5, 3); p.corda([b, b+[-.15, 0, -.25], b+[.05, 0, -.48]], [.09, .09, .06], 'teal', 5); p.guizo(b+[.08, 0, -.62], .16); return p
@peca('mascara', '154 Ossito')
def mascara_ossito(c):
    p = Peca('mascara_ossito', 'head', dict(osso='FBEBCB', sombra='E2C79C', laranja='F2A01E', iris='1FA59B', azul='4B5F86')); C = [(0, 1.12), (.50, 1.05), (.98, .70), (1.18, .15), (1.10, -.45), (.72, -1.05), (0, -1.38)]; pinta(p, 'osso', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(0, 1.2), (.16, 1.2), (.12, .30), (0, .22)], 'laranja'); p.poli([(.45, 1.15), (1.2, .6), (1.2, .42), (.62, .62), (.40, .80)], 'laranja'); p.poli([(1.18, .1), (.95, -.1), (.88, -.6), (1.1, -.5)], 'azul')
    p.olho(.56, .14, .23, .27, 'iris'); p.elip(.18, -.45, .06, .045, 'traco'); p.poli([(0, -.80), (.80, -.66), (.78, -1.05), (0, -1.4)], 'sombra'); p.linha([(0, -.80), (.42, -.84), (.90, -.62)], .05); [p.poli([(x, -.83), (x+.16, -.82), (x+.08, -1.0)], 'luz') for x in (.18, .46)]; relevo(p, C, [(0, .55, .06), (0, .05, .12), (0, -.42, .62), (0, -.80, .58), (.38, -.45, .45), (.40, -.82, .36), (.60, .12, .04), (0, -1.15, .30)], fundo='sombra')
    [p.corda([v3(x, y, z), v3(x, y-.02, z-.24)], [.09, 0], 'osso', 4) for g in (1, -1) for x, y, z in ((g*.36, -1.62, -.82),)]; [p.corda([v3(x*.95, -.62-.2*(x == 0), .98-.12*abs(x)), v3(x*1.1, -.50, 1.35-.12*abs(x))], [.17, 0], 'laranja', 4) for x in (-.6, 0, .6)]; return p
@peca('mascara', '163 Plumico')
def mascara_plumico(c):
    p = Peca('mascara_plumico', 'head', dict(roxo='4C2447', roxo2='371733', creme='F9EAD3', lilas='A2489C', iris='A53AA3', areia='E2C6B4')); C = [(0, 1.72), (.62, .82), (1.35, -.08), (.72, -.92), (0, -1.68)]; pinta(p, 'roxo2', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(0, 1.72), (1.35, -.08), (0, .2)], 'roxo'); p.poli([(0, -.3), (0, -1.68), (.62, -1.0)], 'roxo')
    p.poli([(0, .18), (.38, .52), (.88, .55), (1.02, .05), (.82, -.50), (.35, -.95), (0, -.72)], 'creme'); p.poli([(.82, -.50), (.35, -.95), (0, -.72), (.4, -.4)], 'areia'); p.poli([(0, .02), (.52, .24), (.98, .48), (.58, .42), (.2, .34)], 'roxo2'); p.olho(.52, .0, .25, .19, 'iris', .30); p.poli([(-.11, -.12), (.11, -.12), (0, -.52)], 'traco', False); relevo(p, C, [(0, .35, .06), (0, -.22, .42), (0, -.75, .12), (.52, .02, 0), (.45, .75, 0)], fundo='roxo2')
    for g in (1, -1): b = acha(p, g*1.35, -.08); p.bola(b, .13, 'lilas', 5, 3); p.pano([b, b+[g*.28, .05, -.55], b+[g*.10, .10, -1.35], b+[-g*.12, .05, -.55]], b+[g*.05, 0, -.6], 'creme', 'roxo', (0, -1, 0), cores=['roxo', 'lilas', 'creme', 'roxo'])
    return p
@peca('mascara', '309 Grifim')
def mascara_grifim(c):
    p = Peca('mascara_grifim', 'head', dict(creme='FDF0D3', azul='1F4DB8', azul2='16357F', areia='EBCB94', bambu='E0A24A', menta='7FD6BD', iris='2F7BE0')); C = [(0, .95), (.45, .95), (1.80, .78), (1.55, .28), (1.20, .05), (1.12, -.40), (.72, -.62), (.48, -1.05), (0, -1.40)]; pinta(p, 'creme', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(.42, .62), (1.80, .78), (1.50, .42), (.80, .36)], 'azul'); p.poli([(.85, .10), (1.55, .28), (1.20, .05), (1.0, -.12)], 'azul'); p.poli([(.0, -.7), (.72, -.62), (.48, -1.05), (0, -1.4)], 'areia'); [p.linha([(.25, -.45), q], .03, 'bambu') for q in ((1.12, -.40), (.72, -.62), (.48, -1.05))]
    p.olho(.50, .10, .20, .24, 'iris', .10); relevo(p, C, [(0, .4, .05), (0, -.1, .15), (.5, .1, .03), (.4, -.45, .10), (0, -.8, .06)], fundo='azul2'); b = v3(0, -1.42, -.12); p.malha([[b+[-.17, 0, 0], b+[0, -.12, .12], b+[.17, 0, 0], b+[0, .05, -.2]], [b+[0, -.42, -.30]]], 'azul2', dentro=b+[0, .1, 0]); p.corda([v3(1.55*sen(a), -.60-.45*(c.nome in ('bento', 'kael')), .55+1.05*cos(a)) for a in range(-80, 81, 20)], .085, 'bambu', 5)
    [p.bola(v3(g*1.52, -.60, .72), .15, 'menta', 6, 3) for g in (1, -1)]
    for t, w, co in (((.55, -.55, 2.15), .24, 'azul'), ((.25, -.75, 1.85), .24, 'creme'), ((-.12, -.9, 1.55), .2, 'azul')): b = v3(-.05, -1.15, .85); t = v3(*t)-[0, .55*(c.nome in ('bento', 'kael')), 0]; m = (b+t)/2; s = un(np.cross(t-b, [0, 1, 0]))*w; p.pano([b, m+s, t, m-s], m+[0, -.08, 0], co, 'azul2', (0, -1, 0))
    return p
@peca('mascara', '168 Rai')
def mascara_rai(c):
    p = Peca('mascara_rai', 'head', dict(branco='FFF6EC', sombra='E6D3CC', rosa='F08C97', vermelho='C9283C', iris='E2394A', preto='4A3438')); C = [(0, .82), (.38, .92), (.80, 1.80), (1.05, .72), (1.15, .15), (1.42, -.28), (1.05, -.38), (1.15, -.85), (.70, -.82), (.45, -1.20), (0, -1.45)]; pinta(p, 'branco', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(.52, .95), (.78, 1.62), (.92, .85)], 'rosa'); p.poli([(0, -.75), (.55, -.6), (1.15, -.85), (.45, -1.2), (0, -1.45)], 'sombra')
    [p.elip(.17*sen(72*i), .58+.17*cos(72*i), .095, .095, 'rosa', False) for i in range(5)]; p.elip(0, .58, .06, .06, 'vermelho', False); p.poli([(.78, .34), (.98, .52), (1.08, .22), (.92, .10)], 'rosa'); p.poli([(.72, -.22), (1.15, -.18), (.80, -.36)], 'rosa'); p.olho(.48, .06, .22, .15, 'iris', .28); p.linha([(.70, .02), (.92, .16)], .05, 'vermelho'); p.poli([(-.13, -.38), (.13, -.38), (0, -.55)], 'preto', False); p.linha([(0, -.55), (0, -.70), (.28, -.80), (.48, -.68)], .04)
    relevo(p, C, [(0, .3, .04), (0, -.42, .40), (0, -.75, .30), (.48, .06, .02), (.38, -.6, .22)], fundo='sombra'); [p.corda([v3(g*.27, -1.50, -.74), v3(g*.30, -1.50, -1.20)], [.09, 0], 'branco', 4) for g in (1, -1)]
    for g in (1, -1): b = acha(p, g*1.15, .15)+[0, .04, 0]; p.bola(b, .12, 'vermelho', 5, 3); p.guizo(b+[g*.06, -.02, -.30], .15)
    return p
@peca('mascara', '662 Guarisco')
def mascara_guarisco(c):
    p = Peca('mascara_guarisco', 'head', dict(laranja='F0701E', escuro='C9501A', creme='FCE6C4', pardo='4A2C34', vermelho='DE3A35', iris='B5581C')); C = [(0, .75), (.35, .88), (.78, 2.15), (1.05, .80), (1.12, .15), (1.52, -.35), (1.12, -.42), (1.20, -.88), (.75, -.80), (0, -1.58)]; pinta(p, 'laranja', [(0, 3), (3, 3), (3, -3), (0, -3)]); p.poli([(.55, 1.45), (.78, 2.15), (.95, 1.35)], 'pardo'); p.poli([(.48, .95), (.74, 1.75), (.92, .88)], 'creme'); p.poli([(0, .75), (.35, .88), (.2, .3), (0, .2)], 'escuro')
    p.poli([(0, .10), (.14, -.22), (.60, -.38), (1.52, -.35), (1.12, -.42), (1.20, -.88), (.75, -.80), (0, -1.58)], 'creme'); p.poli([(.62, .42), (.86, .52), (.74, .34)], 'creme'); p.olho(.50, .04, .21, .18, 'iris', .22); p.linha([(.70, .06), (1.0, .22)], .06, 'pardo'); p.poli([(-.15, -.50), (.15, -.50), (0, -.72)], 'pardo', False); p.linha([(0, -.72), (0, -.86), (.32, -.98)], .035); relevo(p, C, [(0, .30, .03), (0, -.52, .52), (0, -.95, .30), (.5, .05, .02), (.42, -.55, .14)], fundo='pardo')
    for g in (1, -1): t = acha(p, g*.78, 2.15); p.bola(t, .11, 'ouro', 5, 3); p.fita([t, t+[g*.38, .1, .12], t+[g*.62, .2, -.30], t+[g*1.0, .25, -.35]], [.08, .30, .32, .26], (0, .25, 1), ['vermelho', 'creme'], 'vermelho')
    return p
# ---------------------------------------------------------------- acessorios de corpo: seguem as medidas de cada tamer
def colar(c, z, d, n=12, incl=.0, yc=.12): return [c.volta(z-incl*cos(360*k/n), 360*k/n, d, 2.1, yc) for k in range(n)]
@peca('acessorio', '195 Solguarda')
def escudo_solguarda(c):
    p = Peca('escudo_solguarda', 'leftLowerArm', dict(amarelo='FBC13C', laranja='F07F1D', creme='FDEBB9', escuro='B9561A')); a, b = c.osso['leftLowerArm'], c.osso['leftHand']; m = a*.42+b*.58; h = max(c.raio(m+[x, y, 0], (0, 0, 1)) for x in (-.4, 0, .4) for y in (-.15, .15))+.12; o = m+[0, 0, h]; n = 16; R = lambda r, z, g=0: [o+[r*cos(360*k/n+g), r*sen(360*k/n+g), z] for k in range(n)]
    e = R(1.22, .10); i = R(.52, .26); p.malha([R(1.32, .06), e], 'escuro', dentro=o-[0, 0, 3]); p.malha([e, i], 'creme', dentro=o-[0, 0, 3]); f = R(.52, .275); g_ = R(1.12, .145); [p.face([f[k-1], f[(k+1) % n], g_[k]], 'laranja', ('v', (0, 0, 1)), tom=(k//2) % 2) for k in range(0, n, 2)]; p.malha([i, [o+[0, 0, .40]]], lambda b, k: 'laranja' if k % 2 else 'amarelo', dentro=o-[0, 0, 3]); p.malha([R(1.32, .06), [o]], 'escuro', dentro=o+[0, 0, 3]); p.anel(R(1.34, .07), .10, 'ouro', 5); p.bola(o+[0, 0, .40], .15, 'ouro', 6, 2)
    [p.bola(o+[1.34*cos(t), 1.34*sen(t), .07], .15, 'escuro', 5, 3) for t in (0, 90, 180, 270)]; [p.anel([m+[dx, (c.raio(m+[dx, 0, 0], (0, cos(t), sen(t)))+.05)*cos(t), (c.raio(m+[dx, 0, 0], (0, cos(t), sen(t)))+.05)*sen(t)] for t in range(0, 360, 45)], .07, 'escuro', 4) for dx in (-.45, .35)]; return p
@peca('acessorio', '128 Lunim')
def bracelete_lunim(c):
    p = Peca('bracelete_lunim', 'rightLowerArm', dict(azul='2552C4', cinza='4B5160', creme='F8EBD2', teal='1F8A7D', menta='7ED9B4', bambu='E2B261', iris='3FCF8E', fio='7FE3FF')); m = c.osso['rightHand']+[.42, 0, 0]; r = lambda x, t, d: m+[x, 0, 0]+v3(0, cos(t), sen(t))*(max(c.raio(m+[x, 0, 0], (0, cos(t), sen(t))), .24)+d); T = range(0, 360, 45); p.anel([r(-.17, t, .08) for t in T], .10, 'bambu', 5); p.anel([r(.20, t, .08) for t in T], .10, lambda i: 'teal' if i % 2 else 'menta', 5); p.malha([[r(-.17, t, .04) for t in T], [r(.20, t, .04) for t in T]], 'azul', dentro=m)
    o = r(0, 90, .20); K = lambda x, y, h=0: o+[x, y, h]          # cabeca de lobo em pipa, deitada sobre o pulso (o focinho aponta para a mao)
    top = [K(.42, 0), K(.30, -.55), K(-.05, -.62), K(-.62, 0), K(-.05, .62), K(.30, .55)]; ce = K(-.05, 0, .20); co = ['azul', 'teal', 'cinza', 'cinza', 'teal', 'azul']; [p.face([top[i], top[(i+1) % 6], ce], co[i], ('v', (0, 0, 1)), tom=0 if i < 3 else 1) for i in range(6)]; p.malha([top, [m]], 'cinza', dentro=o+[0, 0, 2]); p.face([K(-.62, 0, .01), K(-.18, -.20, .165), K(.02, 0, .22), K(-.18, .20, .165)], 'creme', ('v', (0, 0, 1)))
    for g in (1, -1): p.face([K(.02, g*.12, .20), K(-.12, g*.30, .145), K(.06, g*.34, .15)], 'iris', ('v', (0, 0, 1)), tom=0); p.corda([K(.22, g*.34, .05), K(.40, g*.42, .34)], [.15, 0], 'azul', 4)
    p.corda([o+[.10, .78*cos(t), .78*sen(t)*.55-.02] for t in range(0, 181, 30)], .055, 'bambu', 4)
    q = r(-.02, 270, .10); p.anel([q+[.17*cos(t), .0, .17*sen(t)-.14] for t in T], .06, 'fio', 4); p.bola(q+[0, 0, -.14], .12, 'fio', 6, 3); b = r(.20, 270, .12); p.corda([b, b+[.05, .02, -.22], b+[-.03, .0, -.42], b+[.04, 0, -.60]], [.07, .09, .08, .05], ['teal', 'menta'], 5); t = b+[.04, 0, -.60]; p.pano([t, t+[.16, 0, -.18], t+[0, 0, -.45], t+[-.16, 0, -.18]], t+[0, -.03, -.2], 'cinza', 'creme', (0, -1, 0)); return p
@peca('acessorio', '170 Raibroto')
def coleira_raibroto(c):
    p = Peca('coleira_raibroto', 'chest', dict(vermelho='C42A3B', escuro='8E1B2D', branco='FFF5EC', rosa='F19AA5', rosa2='E06F84')); z = c.osso['neck'][2]-.18; A = [v3(max(-1.15, min(1.15, q[0])), min(q[1], .75), q[2]) for q in colar(c, z, .16, 12, .30)]; A = [c.sobe(q, .06, .8) if q[1] < .5 else q for q in A]; p.anel(A, .13, lambda i: 'vermelho', 5, 1.); b = A[0]+[0, -.20, -.26]; b[1] = min(b[1], frente(c, 0, b[2], .28)[1]); p.guizo(b, .30); p.anel([b+[0, .12+.10*sen(t), .28+.10*cos(t)] for t in range(0, 360, 60)], .035, 'ouro', 4)
    for g in (1, -1):
        q = A[2 if g > 0 else 10]+[0, -.12, -.05]
        for i in range(3): e = frente(c, q[0]+g*.05*i, q[2]-.42*(i+1), .12); e[1] = min(e[1], q[1]+.05); m = (q+e)/2; p.bola(q, .06, 'escuro', 4, 2); p.pano([q, m+[.15, -.02, -.02], e, m+[-.15, -.02, -.02]], m+[0, -.08, 0], 'rosa' if i % 2 == 0 else 'rosa2', 'rosa2', (0, -1, 0)); q = e
    f = A[1]+[.02, -.18, .0]
    for i in range(5): u = v3(sen(72*i), -.15, cos(72*i))*.26; s = v3(cos(72*i), 0, -sen(72*i))*.12; p.pano([f, f+u*.65+s, f+u, f+u*.65-s], f+u*.6+[0, -.05, 0], 'branco', 'rosa', (0, -1, 0), cores=['branco', 'rosa', 'rosa', 'branco'])
    p.bola(f+[0, -.06, 0], .07, 'ouro', 5, 2); return p
