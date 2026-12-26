"""027 Nozinho refeito do zero pela ficha: bola de corda trancada em tiras de verdade, rosto azul no vao entre elas, lacos no lugar das orelhas, maos de novelo e pes de rabiola desfiada; olho em bloco preto e boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .003). Na ficha o rosto fica um pouco para o lado; aqui fica no meio, porque o jogo espelha o olho. Do 027_nozinho.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from cenas import *
from medidas import *
from vivo import *
CO, COE, CL, CE_, AZ, AZE, RE, TINTA = map(c1, ('fbc868', 'e29a3c', 'fee3a2', 'b86c22', '62dce6', '36b2c4', 'f9c79c', '2a120c')); H = (0, 1, 0)
m = Mascote('Nozinho', (1024, 1024), 9000, min_tri=300)
bipede(m, (0, .38, 0), (0, .46, 0), (0, .575, 0), (.285, .480, .010), (.350, .430, .020), (.395, .385, .030), (.105, .320, .0), (.112, .235, 0), (.118, .185, 0))
m.osso('orelha', 'cabeca', (.150, .800, 0), True)
def corda(k=3., g=1., lim=-.45):
    """Corda chapada: tom claro em gomos torcidos e uma sombra por baixo."""
    def f(t): q = (t.v * k + t.u * g) % 1; t.cor(CO); t.cor(CL, q < .42); t.cor(COE, t.n[..., 1] < lim); return t.img
    return f
# ---- miolo azul e bola de tiras
C, D = V(0, .578, 0), V(.300, .268, .262)
def miolo(t):
    a, y = abs(t.x), t.y; t.cor(COE); f = (t.z > .06) & (y > .415) & (y < .70) & (a < .20); t.cor(AZ, f); t.cor(AZE, f & (y < .478 + .16 * a)); g = (a - .083) / .034
    t.cor(TINTA, f & (abs(g) < 1) & (abs(y - .640 - .016 * g) < .0085)); q = np.clip(a / .030, 0, 1); t.cor(TINTA, f & (a < .030) & (abs(y - .508 - .012 * q * q) < .0042 - .0012 * q)); return t.img
def anel(y): u = (y - C[1]) / D[1]; r = np.sqrt(max(0, 1 - u * u)); return [(D[0] * r * np.sin(g) if 0 < g < 3.14 else 0, y, D[2] * r * np.cos(g)) for g in np.linspace(0, np.pi, 13)]
molde(m, 'cabeca', [anel(C[1] + D[1] * np.sin(q)) for q in np.radians([89, 72, 55, 40, 27, 14, 0, -14, -27, -40, -55, -72, -89])], miolo, 2.2); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
def tira(n, d, w, sobe, esp=.030, passo=26, k=6., giro=0., osso='cabeca'):
    """Volta de corda em torno da bola: corte da bola pelo plano n.p = d; w = meia largura; sobe = camada."""
    n = uni(V(*n)); q = D * n; L = np.linalg.norm(q); u, h = q / L, d / L; r = np.sqrt(1 - h * h); e1 = uni(np.cross(u, V(.3, .2, .93))); e2 = np.cross(u, e1); th = np.radians(giro) + np.linspace(0, 2 * np.pi, passo + 1)
    X = np.array([(u * h + (e1 * np.cos(g) + e2 * np.sin(g)) * r) * D for g in th]); T = np.array([(-e1 * np.sin(g) + e2 * np.cos(g)) * D for g in th]); T = uni(T); Nn = uni(X / D ** 2); la = uni(np.cross(T, Nn))
    m.tubo(osso, [(*(C + x * (1 + sobe)), w, esp) for x in X], corda(k, .55, -.72), 8, tuple(n), livre=True, tampa=False, tang=T, corte=la, dens=1.1)
tira((-.62, -.55, -.56), .060, .078, .030); tira((.10, -.80, -.60), .105, .072, .036)
tira((.80, -.10, -.59), .070, .078, .042); tira((-.32, -.835, -.45), .054, .080, .056); tira((-.44, .81, -.38), .080, .084, .066); tira((.80, .50, -.33), .112, .078, .078)
# ---- remendo na tira de cima, do lado direito dela
def rem(t): x, y = (t.c - .5) * 2, (t.r - .5) * 2; b = np.maximum(abs(x), abs(y)); k = np.where(abs(x) > abs(y), y, x); t.cor(RE); t.cor(TINTA, (b > .62) & (abs((k * 1.5 + .5) % 1 - .5) < .15)); return t.img
rn = uni(V(-.60, .34, .72)); rc = rn / np.linalg.norm(rn / D); rn = uni(rc / D ** 2); la = uni(np.cross(H, rn)); al = np.cross(rn, la); cs, sn = np.cos(.45), np.sin(.45); REM = (rc, rn, la * cs + al * sn, al * cs - la * sn)
chapa(m, 'cabeca', [[C + rc * 1.066 + rn * .036 + REM[2] * .046 * i + REM[3] * .046 * j - rn * .010 * (i * i + j * j) * .5 for i in (-1, 0, 1)] for j in (1, 0, -1)], .012, rem, tuple(rn), False, 2.6)
# ---- lacos
c, w = V(.226, .872, .0), uni(V(.10, .05, 1)); u = uni(np.cross(H, w)); v = np.cross(w, u); th = np.linspace(0, 2 * np.pi, 15); DD = [u * np.sin(a) + v * np.cos(a) for a in th]
m.tubo('orelha', [(*(c + d * .087), .041, .044) for d in DD], corda(6, .7), 9, tuple(w), True, tampa=False, corte=DD, tang=[u * np.cos(a) - v * np.sin(a) for a in th], dens=1.2)
# ---- tronco escondido, bracos e maos de novelo
m.tubo('tronco', [(0, .60, 0, .10, .10), (0, .42, 0, .16, .15)], corda(), 6); m.tubo('quadril', [(0, .44, 0, .15, .14), (0, .335, 0, .15, .13)], corda(), 8)
m.tubo('braco', [(.250, .500, .005, .034, .034), (.300, .478, .010, .046, .046), (.330, .455, .014, .044, .044), (.350, .432, .018, .034, .034)], corda(2, .8), 9, par=True); m.tubo('antebraco', [(.335, .456, .014, .030, .030), (.358, .432, .020, .050, .050), (.382, .404, .026, .046, .046), (.394, .388, .028, .034, .034)], corda(2, .8), 9, par=True)
MC = V(.408, .335, .032); 
def novelo(t):
    """Mao de novelo: tres voltas pintadas, com risco so onde uma passa por cima da outra."""
    q = uni(np.stack([abs(t.x), t.y, t.z], -1) - MC); a, b, c = q @ uni(V(.55, .70, .45)), q @ uni(V(-.62, .55, .56)), q @ uni(V(.30, -.55, .78)); t.cor(CO); t.cor(CL, (a > .02) & (a < .40)); t.cor(COE, q[..., 1] < -.55); r = .035
    t.cor(CE_, abs(a - .42) < r); t.cor(CE_, (abs(a + .22) < r) & (b < .5)); t.cor(CE_, (abs(b - .45) < r) & (a < .42)); t.cor(CE_, (abs(c - .30) < r) & (a < -.22)); return t.img
elip(m, 'mao', MC, (.090, .088, .086), novelo, n=12, dens=1.6)
# ---- pernas, no e rabiola desfiada
m.tubo('coxa', [(.100, .350, 0, .038, .040), (.110, .225, 0, .036, .038)], corda(2, .8), 9, par=True)
m.tubo('canela', [(.114, .238, 0, .034, .036), (.114, .230, 0, .058, .058), (.115, .206, 0, .068, .068), (.116, .182, 0, .058, .058), (.117, .172, 0, .036, .038)], corda(1, 1.), 10, par=True)
for i, (dx, dz) in enumerate([(.058, .010), (.030, .052), (-.024, .056), (-.056, .012), (-.030, -.044), (.030, -.044)]):
    a, b = V(.117 + dx * .30, .188, dz * .30), V(.124 + dx * 1.15, .003 + .012 * (i % 2), dz * 1.15); lr = uni(np.cross(H, V(dx, 0, dz))); m.tubo('pe', [(*a, .018, .016), (*mix(a, b, .55), .026, .019), (*b, .031, .018)] if False else [(*a, .018, .016), (*(a + (b - a) * .55), .026, .019), (*b, .031, .018)], lambda t: (t.cor(CO), t.cor(CL, t.u < .3), t.cor(COE, (t.v < .25) | (t.n[..., 1] < -.6)), t.img)[-1], 5, tuple(uni(V(dx, 0, dz))), True, corte=[lr] * 3)
src = open(AQUI + '/027_nozinho.py', encoding='utf8').read(); exec(compile(src[src.index('anima_bipede(m, ('):src.index('if __name__')], 'anim', 'exec'), globals())
# ---- olho em bloco: folha rente ao rosto, toda preta; some para um arquinho quando fecha
rv.separa_forro(m); rv.margem(m); OL, NO = rv.pousa(m, miolo, .083, .562, .026); NO = uni(NO * V(.8, .5, 1)); KO = .86; MED = rv.medidas('nozinho', OL, NO, KO, iris=[[44, 20, 16], [34, 14, 10], [24, 10, 8]], longe=4.4); _, _, LA_, AL = map(np.array, MED['olho']); CE = V(*OL) + V(*NO) * .0040; MED['olho'][0] = [round(float(x), 5) for x in CE - KO * AL * .010]
def olho_(t): d = t.p - CE; x, y = d @ LA_, d @ AL; t.cor(rampa('70f2fc')); t.cor(TINTA, (abs(x) < .021) & (abs(y - .002 + 24 * x * x) < .0042)); return t.img
m.placa('cabeca', [CE + LA_ * .0255 * np.sin(g) + AL * .044 * np.cos(g) for g in np.linspace(0, 2 * np.pi, 13)[:-1]], olho_, olha=tuple(NO), par=True, dens=5.)
CARAS = rv.caras(dict(abre=2.0, bravo=0, boca=0), feliz=dict(arco=0), triste=dict(bravo=-.5), desconfiado=dict(abre=.8, olharX=0, baixo=0), dormindo=dict(arco=0), piscadinha=dict(arco=0), ferido=dict(abre=.8, baixo=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, olho_, MED, CARAS))
