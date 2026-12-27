"""Camera fotografica da prancha refs/rastreador_camera.webp: so o modelo, de pe e apontada para a frente, com o centro do corpo na origem.
Unidades da oficina (1 = 10 cm): x = esquerda de quem segura, y = para tras, z = para cima. O punho fica na direita de quem segura (x negativo). Sem marca.
uso: python camera_modelo.py saida.glb   -> a camera sozinha, para ver"""
import sys, os, math, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(AQ, '..', 'leve', 'acessorios'))
from oficina import Peca, v3, un, sen, cos
CORES = dict(preto='3D3E45', preto2='2C2D33', claro='585A63', lente='35363C', risco='28292E', turquesa='2FCFC9', vermelho='DB3F2E', vidro='2C5349', vidro2='4B7F6D', brilho='D9F2E4', tela='454B56', alca='2F3036', fivela='1F2025')
OLHO = v3(0, .47, .43)            # centro da ocular: vai no olho
ILHO = .73, -.02, .24             # argola da alca (x para os dois lados)
DISPARO = v3(-.55, -.34, .43)     # botao do disparador
EIXO = -.02                       # altura do eixo da lente
FRENTE = -1.74                    # boca da lente
LENTE = ((-.22, .37), (-.34, .37), (-.36, .345), (-.52, .355), (-.54, .385), (-.60, .385), (-1.02, .400), (-1.04, .412), (-1.21, .418), (-1.23, .425), (-1.66, .435), (FRENTE, .415))      # (y, raio)
CORPO = [(-.69, -.36), (-.62, -.42), (.62, -.42), (.69, -.36), (.69, .27), (.58, .36), (-.58, .36), (-.69, .27)]
PUNHO = [(-.70, -.10), (-.72, -.36), (-.64, -.49), (-.46, -.49), (-.36, -.38), (-.36, -.10)]       # (x, y)
def tons(p, i0=0):                # o tom de cada face fica preso na camera, em qualquer inclinacao
    for i in range(i0, len(p.F)):
        P, c, pn, t = p.F[i]
        if t is None and not pn: n = un(sum(np.cross(P[k]-P[0], P[k+1]-P[0]) for k in range(1, len(P)-1))); p.F[i] = (P, c, pn, 2 if n[2] < -.55 else 1 if n[2] < -.12 or n[1] > .35 and n[2] < .5 or abs(n[0]) > .72 and n[2] < .4 else 0)
def prisma(p, cont, a, b, cor, eixo, ch=.05, tampa=None):      # contorno 2D extrudado de a ate b, com quina chanfrada; eixo 'y' (contorno em x, z) ou 'z' (em x, y)
    C = np.array(cont, float); m = C.mean(0); poe = (lambda q, t: [v3(x, t, z) for x, z in q]) if eixo == 'y' else (lambda q, t: [v3(x, y, t) for x, y in q]); e = m+(C-m)*(1-ch/np.abs(C-m).max(0)); s = 1 if b > a else -1; an = [poe(e, a), poe(C, a+s*ch), poe(C, b-s*ch), poe(e, b)]; p.malha(an, cor); d = v3(0, s, 0) if eixo == 'y' else v3(0, 0, s); p.face(an[0], cor, ('v', -d)); (tampa or (lambda f: p.face(f, cor, ('v', d))))(an[-1])
def disco(p, c, r, h, cor, topo, n=10, eixo='z', ch=.02):
    c = v3(*c); q = lambda r, t: [c+(v3(r*cos(360*k/n), r*sen(360*k/n), t) if eixo == 'z' else v3(r*cos(360*k/n), t, r*sen(360*k/n))) for k in range(n)]; p.malha([q(r, 0), q(r, h-ch), q(r-ch, h)], cor); p.face(q(r-ch, h), topo, ('v', (0, 0, 1) if eixo == 'z' else (0, h, 0)))
def monta(nome='camera_rastreador', osso='chest'):
    p = Peca(nome, osso, CORES); p.area = (-.72, .72, -.47, .60)
    # costas: tela, botoes e disco, pintados (x cresce para a esquerda de quem segura)
    p.poli([(-.8, -.6), (.8, -.6), (.8, .7), (-.8, .7)], 'preto2', False); R = lambda a, b, c, d, cor: p.poli([(a, c), (b, c), (b, d), (a, d)], cor, False); R(-.27, .47, -.31, .24, 'fivela'); R(-.235, .435, -.275, .205, 'tela')
    for x, z, r in [(.575, y, .038) for y in (.17, .03, -.11, -.25)]+[(-.36, .17, .05), (-.36, -.27, .036), (-.50, -.27, .036)]: p.elip(x, z, r+.018, r+.018, 'fivela', False); p.elip(x, z, r, r, 'claro', False)
    p.elip(-.42, -.05, .12, .12, 'fivela', False); p.elip(-.42, -.05, .095, .095, 'claro', False); p.elip(-.42, -.05, .045, .045, 'fivela', False)
    prisma(p, CORPO, -.24, .25, 'preto', 'y', .05, lambda f: p.face(f, 'preto', ('v', (0, 1, 0)), True))
    # punho, com o topo inclinado, o filete vermelho e o disparador
    def anel(z, k=1., dy=0., inc=0.): c = np.mean(PUNHO, 0); return [v3(c[0]+(x-c[0])*k, c[1]+(y-c[1])*k+dy, z+inc*(y+.10)) for x, y in PUNHO]
    A = [anel(-.42, .92), anel(-.37), anel(.17), anel(.215), anel(.30, 1., 0, .14), anel(.39, .88, .02, .16)]; p.malha(A, lambda b, k: 'vermelho' if b == 2 and k in (1, 2, 3) else 'preto'); p.face(A[0], 'preto', ('v', (0, 0, -1))); p.face(A[-1], 'preto2', ('v', (0, 0, 1))); disco(p, DISPARO-[0, 0, .085], .085, .085, 'claro', 'claro', 8)
    # visor: corcova, sapata e ocular
    L = lambda y, w0, w1, z1: [v3(-w0, y, .34), v3(-w1, y, z1), v3(w1, y, z1), v3(w0, y, .34)]; A = [L(-.40, .27, .19, .47), L(-.30, .35, .21, .60), L(.10, .36, .22, .63), L(.30, .33, .22, .58)]; p.malha(A, lambda b, k: 'claro' if k == 1 and b == 0 else 'preto', volta=False, dentro=(0, 0, .3)); p.face(A[0], 'preto', ('v', (0, -1, 0))); p.face(A[-1], 'preto2', ('v', (0, 1, 0)))
    prisma(p, [(-.11, -.12), (.11, -.12), (.11, .10), (-.11, .10)], .61, .685, 'claro', 'z', .015)
    q = lambda k, y: [v3(x*k, y, .43+z*k) for x, z in ((-.20, -.09), (-.15, -.14), (.15, -.14), (.20, -.09), (.20, .09), (.15, .14), (-.15, .14), (-.20, .09))]; p.malha([q(1, .22), q(1, .43), q(.92, OLHO[1])], 'preto2'); p.malha([q(.92, OLHO[1]), q(.66, OLHO[1]), q(.60, .40)], ['fivela', 'fivela'], dentro=(0, 0, .43), vira=False); p.face(q(.60, .40), 'vidro', ('v', (0, 1, 0)))
    p.F[-1:] = [(P, 'vidro2' if i else 'vidro', None, 0) for i, (P, *_) in enumerate(p.F[-1:])]
    disco(p, (.48, .0, .33), .155, .10, 'preto2', 'claro', 10); disco(p, (-.50, .06, .35), .085, .07, 'preto2', 'claro', 8)
    # lente
    n = 20; an = lambda y, r: [v3(r*sen(360*(k+.5)/n), y, EIXO+r*cos(360*(k+.5)/n)) for k in range(n)]; A = [an(*z) for z in LENTE]
    def cor(b, k): return 'turquesa' if 7 <= b < 8 else ('risco' if k % 2 else 'lente') if b == 5 else 'risco' if b in (1, 3, 6, 8) else 'claro' if b in (2, 9) and k in (16, 17) else 'preto' if b in (0, 2) else 'lente'
    p.malha(A, cor, dentro=None)
    B = [an(FRENTE, .415), an(FRENTE, .365), an(FRENTE+.17, .325)]; i0 = len(p.F); p.malha(B, ['claro', 'fivela'], dentro=(0, FRENTE-1, EIXO), vira=True)
    G = [an(FRENTE+.17, .325), an(FRENTE+.14, .245), an(FRENTE+.12, .15), [v3(0, FRENTE+.115, EIXO)]]
    for (a, b), c in zip(zip(G, G[1:]), ('risco', 'vidro', 'vidro2')):
        for k in range(n): l = (k+1) % n; p.face([a[k], a[l], b[0]] if len(b) == 1 else [a[k], a[l], b[l], b[k]], c, ('v', (0, -1, 0)), tom=0)
    p.face([v3(-.10+.075*cos(t), FRENTE+.095, EIXO+.13+.09*sen(t)) for t in range(0, 360, 45)], 'brilho', ('v', (0, -1, 0)), tom=0); p.face([v3(.12+.04*cos(t), FRENTE+.095, EIXO-.12+.035*sen(t)) for t in range(0, 360, 60)], 'vidro2', ('v', (0, -1, 0)), tom=0)
    for g in (1, -1): x, y, z = ILHO; p.corda([v3(g*.67, y, z-.02), v3(g*(x+.03), y, z)], .045, 'claro', 4)
    tons(p); return p
def fundo(q):                     # quanto cada ponto (na unidade daqui) esta dentro da camera: corpo, punho, lente e visor
    q = np.asarray(q, float); x, y, z = np.moveaxis(q, -1, 0); cx = lambda a, b: np.minimum.reduce([np.minimum(x-a[0], b[0]-x), np.minimum(y-a[1], b[1]-y), np.minimum(z-a[2], b[2]-z)]); r = np.hypot(x, z-EIXO); return np.maximum.reduce([cx((-.69, -.24, -.42), (.69, .25, .36)), cx((-.71, -.49, -.42), (-.37, 0, .36)), cx((-.28, -.35, .3), (.30, .25, .60)), np.minimum(np.minimum(np.interp(-y, [-a for a, _ in LENTE], [b for _, b in LENTE])-r, y-FRENTE), -y), np.full(x.shape, -9.)])
if __name__ == '__main__': print(monta().grava(sys.argv[1], v3(0, 0, 0)), 'triangulos')
