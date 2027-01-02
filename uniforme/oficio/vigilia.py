"""Caderno do Vigilia (V001 a V400): python vigilia.py v001 -> vigilia/vigilia_v001.glb, .png, _vistas.jpg e .json
Partes que se mexem saem como nos separados, com a origem no eixo."""
import json, os, sys, numpy as np
import malha; from malha import *; from estacoes import Obra; from insumos import tora, seixo, rng
from kit import vrm, fonte; from PIL import ImageDraw
class Movel(Obra):
    def __init__(s, n, **k): super().__init__(n, **k); s.nos = {'corpo': (0, (0, 0, 0))}; s.marcas = {}
    def no(s, nome, eixo, pai='corpo'): s.nos[nome] = (len(s.P), eixo, pai)
    def marca(s, **k): s.marcas.update(k); return s
    def grava_nos(s, arq):
        m = s.m if hasattr(s, 'm') else s.monta(); E_ = vrm.EIX; g = vrm.Glb(); G = g.G; L = list(s.nos.items()); ini = [v[0] for _, v in L]+[10**9]; TP = m['TP'].reshape(len(m['T']), -1)[:, 0]
        G.update(images=[dict(name=s.nome, mimeType='image/png', bufferView=g.vista(s.png()))], textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], extensionsUsed=['KHR_materials_unlit'], materials=[dict(name=s.nome, pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0., roughnessFactor=.9), extensions=dict(KHR_materials_unlit={}))]); G['meshes'], G['nodes'] = [], []
        for k, (n, v) in enumerate(L):
            q = (TP >= ini[k]) & (TP < ini[k+1]); u, inv = np.unique(np.c_[m['T'][q].reshape(-1), np.round(m['TU'][q].reshape(-1, 2), 6)], axis=0, return_inverse=True); i = u[:, 0].astype(int); V = (m['V'][i]-np.array(v[1]))@E_.T; N = m['N'][i]@E_.T
            G['meshes'].append(dict(name=n, primitives=[dict(attributes=dict(POSITION=g.dado(V.astype('<f4'), 'VEC3', True, 34962), NORMAL=g.dado(N.astype('<f4'), 'VEC3', False, 34962), TEXCOORD_0=g.dado(np.stack([u[:, 1], 1-u[:, 2]], 1).astype('<f4'), 'VEC2', False, 34962)), indices=g.dado(inv.reshape(-1).astype('<u2'), 'SCALAR', False, 34963), material=0)]))
            p0 = np.array(s.nos[v[2]][1] if len(v) > 2 else (0, 0, 0), float); G['nodes'].append(dict(name=n, mesh=k, translation=[float(x) for x in (np.array(v[1], float)-p0)@E_.T]))
        nn = [n for n, _ in L]
        for k, (n, v) in enumerate(L):
            if len(v) > 2: G['nodes'][nn.index(v[2])].setdefault('children', []).append(k)
        for n, p in s.marcas.items(): G['nodes'].append(dict(name=n, translation=[float(x) for x in np.array(p, float)@E_.T])); G['nodes'][0].setdefault('children', []).append(len(G['nodes'])-1)
        G['scenes'] = [dict(nodes=[0])]; g.grava(arq)
def toro(o, a, b, r, anel=True):
    """tora leve: 10 lados e um anel no corte"""
    a, b = np.array(a, float), np.array(b, float); d = un(b-a); o.cano([a, (a+b)/2, b], [r*1.04, r*.97, r], 'casca', 10, 4)
    for p, k in ((a, -1), (b, 1)): o.vira([(0, r*.9), (r*.06, r*.84), (r*.06, 0)], p, 'clara', 10, d*k); anel and o.aro(p+d*k*r*.07, r*.48, r*.05, 'madeira', d*k, 10, 3)
def v001(n='vigilia_v001'):
    """Bancada primitiva: tampo rustico com morsa de pedra a esquerda. So madeira, pedra e fibra; sem metal."""
    o = Movel(n, gira=-24, alto=20); H = .90; x = np.linspace(-.80, .80, 25)
    for y0, y1, s, c in ((-.37, -.005, 1, 'clara'), (.005, .36, 2, '#cf9a5c:veio')):
        b = lambda a: [(q, a+.016*np.sin(q*5.1+s)+.009*np.sin(q*11+s*2)) for q in x]; A = np.array([b(y0)[i] if 0 else (x[i], b(y0)[i][1] if y0 < -.1 else y0, 0) for i in range(25)]); B = np.array([(x[i], b(y1)[i][1] if y1 > .1 else y1, 0) for i in range(25)])
        P = [(A, H-.085, .02), (A, H-.10, .05), (B, H-.10, -.05), (B, H-.085, -.02), (B, H-.018, 0), (B, H, -.016), (A, H, .016), (A, H-.018, 0)]; o.grade(np.array([[np.array([q[0]*(1+.008*np.sin(s*3)), q[1]+d, z]) for q in C] for C, z, d in P]+[[np.array([q[0]*(1+.008*np.sin(s*3)), q[1]+.02, H-.085]) for q in A]]).transpose(1, 0, 2)[:, ::-1], cor=c, fecha=True, tampas=True); o.P[-1]['fe'] = False
    for k in (-1, 1):
        for j in (-1, 1): toro(o, (k*.70, j*.27, .014), (k*.60, j*.22, H-.09), .060, False)
        toro(o, (k*.685, -.36, .235), (k*.685, .36, .235), .036); toro(o, (k*.635, -.33, .745), (k*.635, .33, .745), .040); [o.corda((k*.680, j*.262, .235), .060, .085, 'corda', (-k*.1, -j*.05, 1), 3, cr=8) for j in (-1, 1)]; [o.corda((k*.622, j*.232, .745), .060, .07, 'corda', (-k*.1, -j*.05, 1), 2, cr=8) for j in (-1, 1)]
    [o.bloco((1.50, .125, .032), (0, y, .262), c, .012, gira(0, 0, a)) for y, c, a in ((-.17, 'madeira', .6), (-.02, 'clara', -.8), (.13, 'madeira', .5))]
    [seixo(o, p, r, c, i+2, 14, 8, .14) for i, (p, r, c) in enumerate((((.34, -.06, .372), (.14, .12, .085), 'pedra'), ((.52, .05, .355), (.10, .10, .068), 'pedra3'), ((.42, -.02, .475), (.085, .08, .055), 'pedra2')))]; [toro(o, (-.48, y, z), (.06, y+.015, z), .052) for y, z in ((-.13, .345), (-.015, .345), (.10, .345), (-.07, .438), (.045, .438))]; 
    # mandibula fixa e calco
    bx = -.50; o.bloco((.38, .20, .21), (bx, -.120, H-.004), 'pedra2', .045, seg=2); o.bloco((.34, .05, .06), (bx, -.197, H+.140), 'pedra3', .014)
    o.bloco((.36, .34, .05), (bx, -.235, H-.155), 'escura', .015)
    o.bloco((.12, .022, .23), (bx+.01, -.233, H+.09), 'clara', .006, gira(0, 8, 0))
    # malho, formao de pedra e cavacos
    R = gira(0, 0, 28); q = Peca('m'); q.cano([(0, 0, 0), (.30, 0, 0)], [.016, .020], 'madeira', 9, 5); seixo(q, (.30, 0, .0), (.055, .095, .050), 'pedra', 9, 14, 8, .10); q.corda((.30, 0, 0), .050, .05, 'corda', (1, 0, 0), 3, cr=14) if 0 else [q.cano([(.30+a*.035, -b*.052, -.046), (.30, 0, .056), (.30-a*.035, b*.052, -.046)], .0085, 'corda', 6, 9) for a in (-1, 1) for b in (1,)]; o.junta(q, (.14, -.20, H+.062), R, 1.32)
    o.cano([(-.16, .17, H+.016), (.06, .20, H+.016)], .014, 'escura', 8, 3); o.chapa([(0, -.022), (.085, -.016), (.098, .0), (.085, .016), (0, .022)], (.055, .199, H+.016), 'pedra3', .010, .008, (0, 0, 1), lado=(0, 1, 0))
    [o.cano([(a+np.cos(t)*r, b+np.sin(t)*r, H+.012+.004*t) for t in np.linspace(0, 4.6, 10)], [.002, .007, .002], 'massa', 5, 10, chato=.4) for a, b, r in ((-.24, -.25, .026), (-.13, -.13, .020), (.02, -.29, .023))]
    o.cano([(.60, -.293, .74), (.64, -.325, .66), (.615, -.31, .58)], [.010, .016, .004], 'azul', 6, 8, chato=.35); o.cano([(.60, -.293, .74), (.57, -.32, .65), (.585, -.31, .60)], [.010, .016, .004], 'azul', 6, 8, chato=.35); o.aro((.622, -.232, .745), .068, .012, 'azul', (-.1, .05, 1), 18)
    o.no('morsa_movel', (bx, -.265, H+.09)); o.bloco((.38, .115, .215), (bx, -.315, H-.012), 'pedra', .045, seg=2); o.bloco((.34, .030, .06), (bx, -.259, H+.140), 'pedra3', .010)
    o.no('morsa_cabo', (bx, -.37, H+.085), 'morsa_movel'); e = np.array([bx, -.37, H+.085]); o.cano([e+[0, .012, 0], e+[0, -.10, 0]], .034, 'madeira', 12, 4); [o.aro(e+[0, -y, 0], .034, .007, 'escura', F_, 14, 5) for y in (.018, .036, .054)]; o.cano([e+[-.15, -.078, -.085], e+[.15, -.078, .085]], .017, 'clara', 9, 4); [o.massa(e+[k*.153, -.078, k*.087], .028, 'escura', 9, 6) for k in (-1, 1)]; return o
F_ = (0, -1, 0)
FICHA = dict(v001=dict(id='V001', nome='Bancada primitiva', nivel=1, grupo='Produção', receita='6× Madeira · 4× Pedra', origem='centro do chão, frente livre', tampo_m=.90, colisor_proposto=dict(caixa=[1.60, .90, .74], centro=[0, .45, 0]), espaco_livre_na_frente_m=.8, partes={'morsa_movel': 'desliza até 0,06 m para a frente (−z)', 'morsa_cabo': 'gira no eixo z; filho da morsa_movel'}, falta='testar no jogo: escala ao lado do tamer, colisor e uso da estação'))
TODAS = dict(v001=v001)
def lotes():
    import vigilia_lote1, vigilia_lote2, vigilia_lote3, vigilia_lote4, vigilia_lote5, vigilia_lote6, vigilia_lote7, vigilia_lote8, vigilia_lote9, vigilia_lote10; [(TODAS.update(A.TODAS), FICHA.update(A.FICHA)) for A in (vigilia_lote1, vigilia_lote2, vigilia_lote3, vigilia_lote4, vigilia_lote5, vigilia_lote6, vigilia_lote7, vigilia_lote8, vigilia_lote9, vigilia_lote10)]; return TODAS
def vistas(f, arq):
    """6 vistas em cor e em argila, e a leitura a 64 px sobre azul-escuro"""
    V6 = (('frente', 0), ('3/4 esquerdo', -40), ('perfil esquerdo', -90), ('costas', 180), ('perfil direito', 90), ('3/4 direito', 40)); L = 330; im = Image.new('RGB', (6*L, 2*L+190), (223, 230, 239)); d = ImageDraw.Draw(im); o = f(); o.monta(); G = quadro('#bfb3a8'); antes = malha.quadro; malha.quadro = lambda c: G; g = f(); g.monta(); malha.quadro = antes
    for j, p in enumerate((o, g)):
        for i, (t, a) in enumerate(V6): q = p.icone(L-20, a, 12); im.paste(q, (i*L+10, j*L+6), q); j or d.text((i*L+L/2, 2*L+12), t, font=fonte(18), fill='#24304a', anchor='mt')
    d.rectangle((0, 2*L+44, 6*L, 2*L+190), fill='#101c38'); x = 30
    for k in (64, 128): q = o.icone(k); im.paste(q, (x, 2*L+52+(128-k)//2), q); d.text((x+k+12, 2*L+108), f'{k} px', font=fonte(18), fill='#dfe6ef', anchor='lm'); x += k+120
    im.save(arq, quality=93); return o
def um(k):
    TODAS or lotes(); k in TODAS or lotes(); b = f'{malha.AQ}/vigilia/vigilia_{k}'; o = vistas(TODAS[k], b+'_vistas.jpg'); [p.grava_nos(b+x+'.glb') for x, p in getattr(o, 'par', {'': o}).items()]; o.icone(512, arq=b+'.png'); V = o.m['V']
    F = dict(FICHA[k], arquivo=f'vigilia_{k}.glb', editavel=f'vigilia_{k}.blend', triangulos=len(o.m['T']), tamanho_m=[round(float(x), 3) for x in np.ptp(V, axis=0)[[0, 2, 1]]], base=round(float(V[:, 2].min()), 4)); o.marcas and F.update(marcas={n: [round(float(x), 4) for x in np.array(p, float)@vrm.EIX.T] for n, p in o.marcas.items()}); import vigilia_fichas; vigilia_fichas.completa(k, F); json.dump(F, open(b+'.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); return k, F['triangulos'], F['tamanho_m'], F['base']
if __name__ == '__main__':
    sys.modules['vigilia'] = sys.modules['__main__']; lotes(); os.makedirs(f'{malha.AQ}/vigilia', exist_ok=True); from concurrent.futures import ProcessPoolExecutor; import vigilia as W
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(W.um, sys.argv[1:] or list(TODAS)): print(*r)
