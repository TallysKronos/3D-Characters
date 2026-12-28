"""Teste de materiais no set Basalto: as mesmas pecas de basalto.py, com metal, tecido, couro, pelo, osso, pedra e membrana de materia.py."""
from materia import *; import basalto as B
COR = {**B.COR, 'dobra': ('262439',)*3, 'claro': ('4A4868',)*3}; cabelo = B.cabelo
class Pinta(Materia, B.Pinta):
    MAT = {'ouro': 'ouro', 'elmo': 'casco', 'chapa': 'chapa', 'grevas': 'cano', 'cano2': 'cano', 'escuro': 'couro', 'couro': 'couro', 'pelo': 'pelo', 'orelha': 'couro', 'dedo': 'couro', 'gola': 'pelo', 'creme': 'osso', 'pele_clara': 'tecido', 'osso': 'osso', 'rocha': 'pedra', 'memb*': 'membrana', 'aba_*': 'tecido', 'lasca_*': 'tecido', 'ponta_*': 'tecido', 'faceta': 'gema', 'no': 'tecido', 'sola': None, 'noite': None, 'lava': None}
    def __init__(s, M): super().__init__(M); s.C = COR; s.p_chapa = lambda T: s.mat(T, 'pano'); s.p_couro = s.p_chapa; s.p_orelha = lambda T: s.mat(T, 'pelo'); s.p_pele_clara = lambda T: s.mat(T, 'creme')
    def p_lava(s, T): T.tinta('F0620F', T.t*0-9); T.tinta('FFB52E', (.30-T.n@LZ)*13); T.tinta('FFE58A', (.86+.10*onda(T.P, 2.)-T.n@BR)*13)
    def p_rocha(s, T): super().p_rocha(T); T.tinta('45426A', T.t*0-9)
    def m_pedra(s, T, g, t):
        super().m_pedra(T, g, t); m = s.manopla; z = (T.P-m.j)@m.d/m.sc; d = abs(z-68.5)-9-1.5*onda(T.P, 3.); s.clareia(T, d+1, .26, 1., (240, 98, 15)); s.clareia(T, d+3.6, .30, 1., (255, 130, 30))
    def vinco(s, T, A, pts, r, onde=1.): s.listra(T, A, pts, r, 'dobra', onde*np.ones(len(A)), (.05, 1., .75, .05))
    def p_perna(s, T):
        super().p_perna(T); a, y = s.na_perna(T); A = np.stack([a*.62, y], 1)
        for p, r in (([(-52, 640), (-30, 662), (-8, 668)], 4), ([(50, 652), (30, 676), (10, 680)], 4), ([(-60, 676), (-40, 692), (-22, 694)], 3.4), ([(8, 560), (16, 600), (12, 640)], 3.2), ([(58, 700), (44, 712), (32, 712)], 3), ([(-20, 548), (-28, 590), (-24, 622)], 3)): s.vinco(T, A, p, r)
        B_ = np.stack([(180-abs(a))*.62, y], 1); [s.vinco(T, B_, p, r) for p, r in (([(-4, 700), (16, 708), (36, 696)], 3.6), ([(-4, 726), (18, 730), (40, 716)], 3.6), ([(-4, 520), (10, 540), (30, 548)], 3.6))]
        d = abs(abs(a)-90)*.62; T.tinta(COR['dobra'][0], d-.8); T.tinta(COR['claro'][0], abs(d-2.6)-.5, (np.mod(y, 6.5) < 4)*1.)
    def p_manga(s, T):
        super().p_manga(T); k, a = s.no_braco(T); A = np.stack([a*.5, k*105], 1); [s.vinco(T, A, p, r) for p, r in (([(-40, 60), (-16, 72), (6, 70)], 3.4), ([(44, 66), (24, 80), (2, 84)], 3.2), ([(-44, 88), (-20, 96), (0, 92)], 3.))]
    def p_teal(s, T):
        super().p_teal(T); A, fr = s.tronco(T); Q = np.stack([abs(A[:, 0]), A[:, 1]], 1); [s.vinco(T, Q, p, r, fr) for p, r in (([(62, 404), (46, 416), (34, 414)], 3.2), ([(60, 424), (46, 436), (32, 436)], 3.2))]; T.tinta(COR['claro'][0], abs(abs(A[:, 0])-0)-.0, 0*fr)
def tipos(L, regra):
    for p in L:
        for k, t in regra: 
            if p.nome.startswith(k) and not p.nome.startswith(k+'_v') and p.tipo not in ('ouro', 'noite'): p.tipo = t
    return L
def capacete(L, M, P): tipos(L, (('orelha_d', 'pele_clara'),)); return [setattr(p, 'tipo', 'orelha') or p if p.nome in ('orelha', 'orelha_e') else p for p in L]
def peitoral(L, M, P):
    tipos(L, (('drag', 'chapa'),))
    for i in (0, 1):
        for p in [p for p in L if p.nome == f'drag{i}']: par(L, rebites(p, 11, 4, [(u, .72) for u in (.2, .5, .8)], 'ouro', 3.2))
    return L
def calca(L, M, P):
    tipos(L, (('quadril', 'chapa'),)); p = next(p for p in L if p.nome == 'quadril'); par(L, rebites(p, 13, 4, [(.10, .20), (.10, .74), (.90, .20), (.90, .74), (.5, .20)], 'ouro', 3.2)); return L
def luvas(L, M, P): P.manopla = B.Manopla(M); return L
def botas(L, M, P): return L
TEX = dict(capacete=1024, calca=1024, luvas=1024, botas=1024)
PECAS = {k: com_mapa(B.PECAS[k], globals()[k]) for k in B.PECAS}
