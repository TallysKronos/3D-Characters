"""Roupa do caderno do Vigilia, niveis 1 a 5: conjunto do Cadete (V007, V015, V023, V031, V039) e Elmo da Margem (V040), nos tres corpos.
Usa a base bases/vestuario.py sem mexer nela; aqui entram so as formas novas: luvas, capuz de dobra, joelho remendado, cordoes e o elmo.
 python vigilia_roupa.py [lote2 | lote3 | lote4 | lote5 | lote6 | lote7 | lote8 | lote9 | lote10] [corpo] [foto]   -> vigilia/vigilia_vNNN.glb (masculino), _feminino.glb, _robusto.glb, .png, .json e _vistas.jpg"""
import sys, os, json, pickle, shutil, tempfile; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQ, '..', 'bases'), AQ]
import vestuario as V
from vestuario import *
OF, CORPOS = os.path.dirname(os.path.abspath(__file__)), ('masculino', 'feminino', 'robusto'); V.ROUPAS = (*V.ROUPAS, 'luvas'); V.SOME['luvas'] = ('mao', 'punho'); V.ESC['luvas'] = ['Maos', 'Punhos']
OSSO = '#efe2c0'
def presilha(s, f, a, l, r, W, cor=None):
    """presilha de osso: pino com duas pontas redondas, atravessado na placa. f(angulo) -> ponto"""
    t = s.tubo([f(a+l*x) for x in (-1.14, -1.08, -.84, -.66, .66, .84, 1.08, 1.14)], [r*k for k in (.5, 1.6, 1.6, .9, .9, 1.6, 1.6, .5)], 6, cor=cor or OSSO); t['W'] = W(t['V'])
def laco(s, f, W, r, cor='c', m=22):
    """no de vinculo: oito deitado, um fio passando sobre o outro. f(u, v, afastamento), u e v de -1 a 1"""
    t = np.linspace(0, 2*np.pi, m+1)[:-1]; fio(s, [f(np.sin(x), np.sin(2*x), r*(.9+.8*np.cos(x))) for x in t], r, cor, W, volta=True)
def fio(s, P, r, cor, W, m=None, volta=False): t = s.tubo(P, r, 5, cor=cor, **(dict(m=m) if m else {}), volta=volta); t['W'] = W(t['V']) if callable(W) else [dict(W) for _ in t['V']]; return t
def capuz(s, f):
    n0 = len(s.P); V._chapeu(s, 'capuz'); [p.update(liso=True) for p in s.P[n0:] if p['area']]; M = s.M; [p['V'].__setitem__((slice(None), 1), p['V'][:, 1]-24*np.exp(-(p['V'][:, 0]/52)**4)*(p['V'][:, 1] < M.yy(M.D['ym']))*np.clip((p['V'][:, 2].max()+4-p['V'][:, 2])/12, .0, 1)) for p in s.P[n0:] if p['area'] == 'faixa']; q = [p for p in s.P[n0:] if p['V'][:, 2].max() < s.sola-M.yt+12 and p['area'] is None]; [p['V'].__setitem__((slice(None), 1), p['V'][:, 1]-24*np.exp(-(p['V'][:, 0]/52)**4)*(p['V'][:, 1] < M.yy(M.D['ym']))) for p in q];   # folga para os oculos do casaco
    _, fe, th = casca(M, 'x'); a = np.linspace(-62, 62, 17); q = lambda x: 1-abs(x)/62
    topo = lambda x: 1-.40*q(x)**1.1; cheio = lambda x, k: fe(x, 1-(1-topo(x))*k, 27+4*q(x)-6*k)                                           # dobra: triangulo virado para tras, na testa
    for d, cor in ((1.6, 'b'), (-1.6, 'd')):
        A = np.array([[fe(x, 1-(1-topo(x))*k, 27+4*q(x)-6*k+d) for x in a] for k in np.linspace(0, 1, 5)]); p = s.grade(A, None, cor, liso=True, volta=False); n = np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]]); fo = (n*(p['V'][p['T']].mean(1)-A.mean((0, 1))*[0, 0, 1])).sum() > 0
        if fo != (d > 0): p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
        p['W'] = [CAB]*len(p['V'])
    fio(s, [cheio(x, 1) for x in a], 2.6, 'c', CAB); fio(s, [cheio(x, 0) for x in a], 5.2, 'b', CAB); b = fe(0, .80, 30); t = s.torno([(-3, 11), (2, 11), (5, 7), (6, 0)], 10, b, (0, -1, .35), cor='#c9955a'); t['W'] = [CAB]*len(t['V'])
def elmo(s, f):
    pat, vig, ser, el, rec, lu, im, ve, kr = [f == x for x in ('patrulha', 'vigia', 'serra', 'elo', 'recife', 'lua', 'imperial', 'veu', 'kronasta')]; kb, kd = ('d', 'b') if ser or el or rec or lu or im or ve or kr else ('d', 'noite') if pat or vig else ('b', 'd')
    s.cabelo = 'sob'; g = np.radians; P3 = lambda a, r, z: np.array([np.sin(g(a))*r, .06-np.cos(g(a))*r*1.05, z]); A = np.arange(-180, 180, 7.5)
    def faz(o):
        o.copa([(.40, 1.45), (.75, 1.53), (1.05, 1.54), (1.40, 1.46), (1.74, 1.24), (2.02, .84), (2.18, .42), (2.22, .001)]); [o.cano([P3(x, r+.015, z) for z, r in ((.62, 1.50), (1.05, 1.54), (1.40, 1.46), (1.74, 1.24), (2.02, .84), (2.18, .42))]+[(0, .06, 2.24)], .050, 7, None, 12, 'd') for x in (-45, 45, -135, 135)]
        o.copa([(.34, 1.47), (.38, 1.56), (.60, 1.60), (.66, 1.53)], 32, None, kd, fundo=False); o.aba_(lambda a, t: P3(a, 1.55+.17*t, .42+.03*t+.24*t**2.2), 40, .07, cor='d' if rec else 'a', baixo=kd)                        # borda elevada
        W_ = [P3(a, 1.735, .675+(0 if pat or vig or ser or el or rec or lu or im or ve or kr else .060)*np.sin(g(a*12))) for a in np.linspace(-180, 180, 97)]; o.tubo(W_, .046, 6, cor=kb, lado=(0, 0, 1))                                                                            # bainha de cobre ondulada
        bi = lambda a: max(0, 1-abs(a)/66); vi = (lambda a, k, e=0.: P3(a, 1.63+e+.16*np.sin(np.pi*k*.6)-.02*k, .86+k*(.30+.95*min(1, abs(a)/30)*(1-.55*max(0, (abs(a)-30)/36))))) if pat else (lambda a, k, e=0.: P3(a, 1.63+e+.16*np.sin(np.pi*k*.6)-.02*k, .86+k*(.42+.62*bi(a)**.7))); vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.34+.34*np.cos(g(a*1.36))+.62*max(0, 1-abs(a)/17)**1.3))) if vig else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.36+.98*max(w*(1-abs(a-c)/25) for c, w in ((-42, .58), (0, 1.), (42, .58), (200, 0)) if abs(a-c) < 25 or c == 200)))) if ser else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.40+.66*np.exp(-(a/25)**2)+.20*np.exp(-((abs(a)-54)/13)**2)))) if el else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.24*np.sin(np.pi*k*.6)-.02*k, .84+k*(.34+.86*np.cos(g(a*1.16))**1.3-.13*(1-abs(np.sin(g(a*7.5+90))))))) if rec else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.26+.20*np.cos(g(a*1.3))))) if lu else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.40+.76*max(0, 1-abs(a)/42)+.12*max(0, (abs(a)-48)/18)))) if im else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.30+1.06*max(0, 1-abs(a)/66)**1.9))) if ve else vi; vi = (lambda a, k, e=0.: P3(a, 1.63+e+.20*np.sin(np.pi*k*.6)-.02*k, .84+k*(.34+max(0, *[w*(1-abs(a-c)/15) for c, w in ((0, .96), (-29, .64), (29, .64), (-55, .40), (55, .40))])))) if kr else vi; aa = np.linspace(-66, 66, 35 if rec else 45 if kr else 23)                                                        # viseira erguida, com frestas
        for e, cor in ((.05, 'a'), (-.03, kd)):
            p = o.grade(np.array([[vi(a, k, e) for a in aa] for k in np.linspace(0, 1, 7)]), 'aba' if pat and e > 0 else None, None if pat and e > 0 else cor, liso=True, volta=False); n = np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])[:, 1].sum()
            if (n < 0) != (e > 0): p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
        o.tubo([vi(a, 1) for a in aa]+[vi(a, 0) for a in aa[::-1]]+[vi(aa[0], 1)], .050, 6, cor=kb, lado=(0, -1, 0)); pat or vig or ser or el or rec or lu or im or ve or kr or [o.tubo([vi(k*a, .50+.02*abs(i), .075) for a in np.linspace(8, 40, 7)], .042, 6, cor='noite', lado=(0, 0, 1)) for k in (-1, 1) for i in (0,)]; pat or vig or ser or el or rec or lu or im or ve or kr or [o.tubo([vi(k*a, .30, .07) for a in np.linspace(12, 32, 5)], .030, 6, cor='noite', lado=(0, 0, 1)) for k in (-1, 1)]
        for k in (-1, 1):                                                                                                                                                                                         # protetor de orelha
            pr = lambda u, v, e: P3(k*(92+30*u*(1-.55*v**2)), 1.50+e-.06*v+.05*np.cos(u*1.5), .46-1.02*v)
            for e, cor in ((.045, 'c' if pat else 'b' if vig else 'a'), (-.03, kd)):
                p = o.grade(np.array([[pr(u, v, e) for u in np.linspace(-1, 1, 7)] for v in np.linspace(0, 1, 6)]), None, cor, liso=True, volta=False); n = (np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])[:, 0]*k).sum()
                if (n > 0) != (e > 0): p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
            o.tubo([pr(-1, v, 0) for v in np.linspace(0, 1, 6)]+[pr(u, 1, 0) for u in np.linspace(-.6, 1, 5)]+[pr(1, v, 0) for v in np.linspace(1, 0, 6)[1:]], .038, 6, cor=kb, lado=(k, 0, 0)); o.torno([(-.02, .13), (.05, .12), (.08, .07), (.09, 0)], 10, pr(0, .52, .03), P3(k*92, 1, 0)-[0, .06, 0], cor=kb)
        for k in (-1, 1): ser or o.torno([(-.02, .18), (.10, .18), (.16, .12), (.17, 0)], 12, P3(k*68, 1.60, 1.02), P3(k*68, 1, 0)-[0, .06, 0], cor=kb)
        o.torno([(-.02, .20), (.06, .18), (.13, .09), (.15, 0)], 12, (0, .06, 2.20), (0, 0, 1), cor='d' if vig or ser or el or rec or lu or im or ve or kr else '#d98250')
        if vig:                                                                                                                                                                                                   # cristal de vigia e raios
            c = vi(0, .52, .05); o.torno([(-.03, .30), (.05, .30), (.09, .235), (.09, 0)], 6, c, (0, -1, 0), cor='d'); o.torno([(.07, .225), (.17, .15), (.24, 0)], 6, c, (0, -1, 0), cor='c'); [o.tubo([vi(k*a, h+.0035*(a-12), .07) for a in np.linspace(14, l, 6)], .034, 5, cor='d', lado=(0, 0, 1)) for k in (-1, 1) for h, l in ((.34, 46), (.60, 40))]
            for k in (-1, 1): q = P3(k*68, 1.60, 1.02); o.torno([(.15, .11), (.21, .07), (.24, 0)], 6, q, P3(k*68, 1, 0)-[0, .06, 0], cor='c')
        if el:                                                                                                                                                                                                    # no de vinculo e fio azul trancado
            t = np.linspace(0, 2*np.pi, 27)[:-1]; o.tubo([P3(21*np.sin(x), 1.875+.045*np.cos(x), 1.27+.125*np.sin(2*x)) for x in t], .052, 6, cor='c', lado=(0, -1, 0), volta=True); [o.tubo([vi(k*a, .50+k2*.13*np.sin((a-21)*.20), .075+.02*k2) for a in np.linspace(21, 62, 9)], .030, 5, cor='d', lado=(0, 0, 1)) for k in (-1, 1) for k2 in (-1, 1)]
            for k in (-1, 1): o.torno([(.15, .11), (.21, .07), (.24, 0)], 8, P3(k*68, 1.60, 1.02), P3(k*68, 1, 0)-[0, .06, 0], cor='c')
        if rec:                                                                                                                                                                                                   # leque de concha, perola e galhos de coral
            [o.tubo([vi(a*(.35+.65*k), k, .05) for k in np.linspace(.08, .97, 5)], .034, 5, cor='c', lado=(0, -1, 0)) for a in (-48, -24, 0, 24, 48)]; o.torno([(-.03, .25), (.04, .25), (.09, .19), (.09, 0)], 12, vi(0, .10, .05), (0, -1, 0), cor='d'); q = vi(0, .10, .05); o.torno([(.06, .17), (.15, .15), (.21, .08), (.23, 0)], 12, q, (0, -1, 0), cor='#ffffff')
            for k in (-1, 1):
                B = [P3(k*a, q, z) for a, q, z in ((74, 1.66, .78), (78, 1.78, 1.12), (82, 1.80, 1.50), (86, 1.70, 1.86))]; o.tubo(B, [.125, .115, .095, .075], 8, cor='d', m=9); o.tubo([B[3], B[3]+np.array([0, 0, .02])], .080, 8, cor='d'); [o.tubo([P3(k*a0, q0, z0), P3(k*(a0+da), q0+.10, z0+.17), P3(k*(a0+da*1.2), q0+.10, z0+.34)], [.085, .075, .060], 7, cor='d', m=5) for a0, q0, z0, da in ((79, 1.79, 1.20, 13), (82, 1.80, 1.46, -12))]
        if lu:                                                                                                                                                                                                    # crescente prateado e fitas de seda
            t = np.linspace(-np.pi*1.17, np.pi*.17, 21); c = np.array([0, -1.80, 1.80]); o.tubo([c+[np.cos(x)*.50, .10*np.sin(x)+.06, np.sin(x)*.50] for x in t], [.006, .08, .140, .170, .140, .08, .006], 8, cor='d', lado=(0, -1, 0)); o.torno([(.06, .0), (.10, .13), (.17, .13), (.21, .08), (.23, 0)], 8, c+[0, .0, -.52], (0, -1, 0), cor='c')
            for k in (-1, 1): o.torno([(.15, .11), (.21, .07), (.24, 0)], 8, P3(k*68, 1.60, 1.02), P3(k*68, 1, 0)-[0, .06, 0], cor='c'); [o.tubo([P3(k*a, q, z) for a, q, z in ((150-d, 1.58, .62), (146-d, 1.74, .30), (150-d, 1.70, -.14), (143-d, 1.80, l))], [.07, .14, .17, .15], 7, cor=cc, m=9, chato=.3, lado=P3(k*(148-d), 1, 0)-[0, .06, 0]) for d, l, cc in ((0, -.66, 'a'), (13, -.44, 'c'))]
        if im:                                                                                                                                                                                                    # duas divisas na viseira, crista tripla e divisas na orelha
            al = lambda a: .40+.76*max(0, 1-abs(a)/42); [o.tubo([vi(a, (z0+.30*abs(a)/20)/al(a), .085) for a in (-20, -10, 0, 10, 20)], [.045, .070, .078, .070, .045], 6, cor='d', lado=(0, -1, 0)) for z0 in (.26, .55)]
            [o.tubo([P3(k*92, 1.545, .28-.25*i)+np.array([0, y, -.5*(.17-abs(y))]) for y in (-.17, 0, .17)], .034, 5, cor='d', lado=(k, 0, 0)) for k in (-1, 1) for i in range(2)]
            cs = lambda u, e, x=0.: np.array([x, .06+1.05*(1.52+e)*np.sin(g(u))*.98, .62+(1.62+e)*np.cos(g(u))]); us = np.linspace(-52, 84, 13); sn = np.sin(np.linspace(.12, np.pi-.06, 13))
            for k in (-1, 1): p = o.grade(np.array([[cs(u, h*q-.10*(1-h*3), k*w) for u, q in zip(us, sn)] for h, w in ((.0, .15), (.22, .12), (.40, .05))]), None, 'a', liso=True, volta=False); n = (np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])[:, 0]*k).sum(); p.update(T=p['T'][:, ::-1], U=p['U'][:, ::-1]) if n < 0 else None
            o.tubo([cs(u, .41*q) for u, q in zip(us, sn)], .062, 6, cor='d', lado=(1, 0, 0)); [o.tubo([cs(u, .05, k*.17) for u in us], .036, 5, cor='d', lado=(1, 0, 0)) for k in (-1, 1)]
        if kr:                                                                                                                                                                                                    # estrela de nucleo azul e raios de prata nas temporas
            astro_(o, lambda u, v, e: vi(u*13.5, .47+v*.36, .06+e), 1.28, .56, .17, 'c'); G_ = lambda a, q, z: P3(a, q, z)
            for k in (-1, 1):
                q = P3(k*68, 1.60, 1.02)
                for dz, da, l in ((.62, 10, .78), (.28, 22, .66), (-.02, 28, .50)): e_ = P3(k*(68+da), 1.60+.34*l, 1.02+dz*1.25); o.tubo([q, (q*.45+e_*.55), e_], [.100, .085, .003], 4, cor='a', m=5, chato=.55, lado=P3(k*80, 1, 0)-[0, .06, 0]); o.tubo([q*.8+e_*.2+(P3(k*80, .07, 0)-[0, .06, 0]), q*.3+e_*.7+(P3(k*80, .05, 0)-[0, .06, 0])], [.030, .006], 5, cor='d', m=4)
                o.torno([(-.02, .21), (.13, .20), (.18, .14), (.18, 0)], 10, q, P3(k*68, 1, 0)-[0, .06, 0], cor='d'); o.torno([(.17, .13), (.25, .08), (.28, 0)], 6, q, P3(k*68, 1, 0)-[0, .06, 0], cor='c')
        if ve:                                                                                                                                                                                                    # lascas de vidro para tras, cristal comprido e veu de seda
            c = vi(0, .48, .05); d_ = un(vi(0, .9, .05)-vi(0, .2, .05)); [o.grade(np.array([[c+d_*b*h+np.array([a*w, -y, 0]) for a, b in ((0, 1), (1, .1), (0, -1), (-1, .1), (0, 1))] for h, w, y in Q]), None, k_, liso=False, volta=False, **{}) for Q, k_ in ((((.52, .23, -.02), (.50, .22, .06), (.38, .16, .09)), 'd'), (((.38, .16, .08), (.20, .08, .19), (.001, .001, .21)), 'c'))]
            for k in (-1, 1):
                [o.tubo([vi(k*a, h, .075) for a, h in L], [.016, .036, .030, .010], 5, cor='c', lado=(0, 0, 1)) for L in (((12, .42), (26, .50), (42, .50), (58, .46)), ((10, .24), (26, .26), (42, .24), (54, .22)))]
                for a0, a1, z0, z1, r_, q1 in ((70, 128, .84, 1.62, .20, 2.05), (78, 126, .66, 1.18, .15, 2.02)): o.tubo([P3(k*(a0+(a1-a0)*t), 1.62+(q1-1.62)*t+.10*np.sin(np.pi*t), z0+(z1-z0)*t**1.5) for t in np.linspace(0, 1, 6)], [r_*.8, r_, r_*.9, r_*.62, r_*.30, .004], 5, cor='a', m=9, chato=.55, lado=P3(k*100, 1, 0)-[0, .06, 0]); o.tubo([P3(k*(a0+(a1-a0)*t), 1.62+(q1-1.62)*t+.10*np.sin(np.pi*t)+r_*.52*(1-t)**.5, z0+(z1-z0)*t**1.5) for t in np.linspace(.12, .92, 6)], [.010, .034, .026, .006], 5, cor='c')
                o.torno([(.15, .11), (.21, .07), (.24, 0)], 4, P3(k*68, 1.60, 1.02), P3(k*68, 1, 0)-[0, .06, 0], cor='c')
            av = np.linspace(118, 242, 21); fv = lambda a, v, e: P3(a, 1.60+e+.16*v+.055*v*np.cos(g(a*16)), .56-v*(1.02+.16*np.cos(g((a-180)*2.9))))
            for e, cor in ((.028, 'b'), (-.028, 'b')): p = o.grade(np.array([[fv(a, v, e) for a in av] for v in np.linspace(0, 1, 5)]), None, cor, liso=True, volta=False); n = np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])[:, 1].sum(); p.update(T=p['T'][:, ::-1], U=p['U'][:, ::-1]) if (n > 0) != (e > 0) else None
            o.tubo([fv(av[0], v, 0) for v in np.linspace(0, 1, 5)]+[fv(a, 1, 0) for a in av[1:]]+[fv(av[-1], v, 0) for v in np.linspace(1, 0, 5)[1:]], .040, 5, cor='d', lado=(0, 1, 0))
        if ser:                                                                                                                                                                                                   # presas e presilhas de osso
            for k in (-1, 1):
                o.tubo([P3(k*a, q, z) for a, q, z in ((70, 1.66, .74), (73, 1.82, 1.00), (78, 1.92, 1.38), (84, 1.86, 1.78), (88, 1.72, 2.04))], [.19, .18, .14, .08, .004], 8, cor=OSSO, m=11); o.tubo([P3(k*69.4, 1.655, .70), P3(k*70.5, 1.70, .82)], .215, 9, cor='d'); o.tubo([P3(k*26, q, z) for q, z in ((1.56, .36), (1.73, .46), (1.79, .66), (1.70, .80))], [.05, .075, .075, .05], 7, cor=OSSO, m=8)
            vi_ = lambda a, k: vi(a, k, .065); o.tubo([vi_(a, k) for a, k in ((-34, .40), (-20, .60), (0, .66), (20, .60), (34, .40))], .034, 5, cor='d', lado=(0, 0, 1)); o.torno([(-.03, .22), (.05, .22), (.10, .14), (.11, 0)], 3, vi_(0, .36), (0, -1, 0), cor=OSSO, g0=180)
        if pat:                                                                                                                                                                                                   # losango no V da viseira
            c = vi(0, .5, .05); o.torno([(-.03, .20), (.05, .20), (.10, .13), (.11, 0)], 4, c, (0, -1, 0), cor='d'); o.torno([(.09, .13), (.15, .08), (.17, 0)], 4, c, (0, -1, 0), cor='c')
        if pat:                                                                                                                                                                                                   # crista da Patrulha
            cr = lambda u, e, k=0.: np.array([k, .06+1.05*(1.52+e)*np.sin(g(u))*.98, .62+(1.62+e)*np.cos(g(u))]); us = np.linspace(-58, 72, 14)
            for k in (-1, 1): p = o.grade(np.array([[cr(u, e*np.sin(np.pi*min(1, (i+.6)/13.2))**.5, k*w) for i, u in enumerate(us)] for e, w in ((-.10, .13), (.14, .10), (.30, .03))]), None, 'c', liso=True, volta=False); n = (np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])[:, 0]*k).sum(); p.update(T=p['T'][:, ::-1], U=p['U'][:, ::-1]) if n < 0 else None
            o.tubo([cr(u, .30*np.sin(np.pi*min(1, (i+.6)/13.2))**.5) for i, u in enumerate(us)], .050, 6, cor=kb, lado=(1, 0, 0))
    s.cab(faz)
def perna_t(s, y, a, e): return s.M.perna(y, a, e)
def calca(s, f):
    V._baixo(s, 'calca'); M = s.M; j = M.org['joelheira'].V; y0, y1 = s.sola-j[:, 2].max()-2, s.sola-j[:, 2].min()+4; n0 = len(s.P); a = np.linspace(-44, 44, 9); c = lambda u, v: 1-.10*(abs(u) > .99)*(abs(v) > .99); ym = (y0+y1)/2; h = (y1-y0)/2
    f_ = lambda u, v, e: M.perna(ym+h*v*(1-.05*u*u), 44*u*(1-.06*v*v), e); us, vs = np.linspace(-1, 1, 9), np.linspace(-1, 1, 7)
    for e, cor, ar in ((6.5, None, 'saia'), (1., 'noite', None)):
        A = np.array([[f_(u, v, e-1.6*max(abs(u), abs(v))**6) for u in us] for v in vs]); p = s.grade(A, ar, cor, liso=True, volta=False); n = np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])[:, 1].sum()
        if (n < 0) != (e > 2): p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
        p['W'] = s.w_perna_(p['V'])
    b = [f_(u, -1, 4.) for u in us]+[f_(1, v, 4.) for v in vs[1:]]+[f_(u, 1, 4.) for u in us[::-1][1:]]+[f_(-1, v, 4.) for v in vs[::-1][1:-1]]; fio(s, b+b[:1], 2.4, 'd', s.w_perna_)
    for u, v, du, dv in [(x, k, 0, .17) for x in (-.66, -.22, .22, .66) for k in (-1, 1)]+[(k, x, .17, 0) for x in (-.5, 0, .5) for k in (-1, 1)]: fio(s, [f_(u-du, v-dv, 3.2), f_(u, v, 8.), f_(u+du, v+dv, 3.2)], 1.9, 'c', s.w_perna_, 4)
    s.par(n0)
def bota(s, f):
    V._pes(s, 'bota'); M = s.M; bo = M.org['bota'].V; bt, bb = bo[:, 2].max(), bo[:, 2].min(); n0 = len(s.P); W = lambda Q: M.w_perna(Q); p = lambda k, a, e: M.perna(s.sola-(bb+(bt-bb)*k), a, e); ks = np.linspace(.93, .56, 5)
    lg = np.array([[p(k, a, 2.6+1.2*(abs(a) < 20)) for a in np.linspace(-26, 26, 5)] for k in np.linspace(.97, .52, 6)]); q = s.grade(lg, None, 'b', liso=True, volta=False); n = np.cross(q['V'][q['T'][:, 1]]-q['V'][q['T'][:, 0]], q['V'][q['T'][:, 2]]-q['V'][q['T'][:, 0]])[:, 1].sum(); q['W'] = W(q['V'])
    if n > 0: q['T'], q['U'] = q['T'][:, ::-1], q['U'][:, ::-1]
    for i, k in enumerate(ks):
        for g_ in (-1, 1):
            t = s.torno([(-2, 4.4), (1.4, 4.4), (2, 2.4)], 8, p(k, g_*30, 3.2), p(k, g_*30, 9)-p(k, g_*30, 3), cor='#c9955a'); t['W'] = W(t['V'])
            if i < 4: fio(s, [p(k, g_*30, 5), p((k+ks[i+1])/2, 0, 7.5+1.6*(g_ > 0)), p(ks[i+1], -g_*30, 5)], 2.3, 'c', W, 7)
    for g_ in (-1, 1): c = p(.95, 0, 8); l = p(.95, g_*34, 12); d = p(.84, g_*26, 14); fio(s, [c, (c+l)/2+[0, -3, 7], l, (c+l)/2+[0, -4, -5], c], 2.3, 'c', W, 11); fio(s, [c, (c+d)/2+[0, -3, 0], d], 2.1, 'c', W, 5)
    t = s.bola(p(.95, 0, 8), 4.6, 'c', 8); q = s.P[-1]; q['W'] = W(q['V']); s.par(n0)
def luvas(s, f):
    M = s.M; n0 = len(s.P); m = M.org['mao']; s.veste(infla(m, .6, 'x'), cor='a'); s.veste(infla(M.org['punho'], 1.4, 'x'), cor='d'); pu, mo, om = [M.p(k) for k in ('RightLowerArm', 'RightHand', 'RightUpperArm')]; ei = un(mo-pu); dn = un(np.cross(ei, [0, 1., 0])); dn = dn if dn[0] > 0 else -dn; V_ = m.V; F = [list(x) for x in m.F]; t = (V_-mo)@ei; L = t.max()
    ce = np.array([V_[x].mean(0) for x in F]); N = np.array([un(np.cross(V_[x[1]]-V_[x[0]], V_[x[2]]-V_[x[0]])) for x in F]); sg = 1 if np.einsum('ij,ij->i', N, ce-V_.mean(0)).sum() > 0 else -1; tc = (ce-mo)@ei; ok = (N@dn*sg > .30) & (tc > -.05*L) & (tc < .60*L)
    import copy; q = copy.deepcopy(infla(m, 2.6, 'x')); q.F = [x for x, k in zip(m.F, ok) if k]; q.uvde = None; s.PALMA = len(q.F); q.F and s.veste(q, cor='d')                                                  # palma de couro
    s.volta_(lambda a, v, e: M.braco(.70+.30*v, a, e), np.arange(-180, 180, 30.), np.linspace(0, 1, 5), None, M.w_braco, lambda a, v: 8.5+6*(1-v)**2, 1., beiras=(3.4, 2.8), cor='a'); b = lambda v, a, e: M.braco(.70+.30*v, a, e)
    s.volta_(lambda a, v, e: b(.52+.30*v, a, e), np.arange(-180, 180, 30.), [0., .5, 1.], None, M.w_braco, 11.5, 6., cor='d'); c = b(.67, 0, 11.5); t = s.torno([(-2, 9), (2, 9), (4, 6), (4.6, 0)], 10, c, b(.67, 0, 20)-c, cor='#c9955a'); t['W'] = M.w_braco(t['V'])
    for a in np.arange(-165, 180, 30.): fio(s, [b(.10, a, 13.4), b(.30, a, 12.)], 1.7, 'c', M.w_braco)
    s.par(n0)
def gibao(s, f):
    V._camisa(s, 'colete'); M = s.M; h = M.yb1-M.yt; T = s.T_; W = s.w_casaco; ys = [M.yt+h*k for k in (.16, .32, .48, .64, .80)]; p = lambda y, a, e=11.: T(y, a, e)
    for i, y in enumerate(ys):
        for g_ in (-1, 1):
            c = p(y, g_*21, 10); t = s.torno([(-2, 4.6*M.g), (1.6, 4.6*M.g), (2.4, 2.6*M.g)], 8, c, p(y, g_*21, 20)-c, cor='#c9955a'); t['W'] = W(t['V'])
            if i < 4: fio(s, [p(y, g_*21, 12), p((y+ys[i+1])/2, 0, 12.5+2*(g_ > 0)), p(ys[i+1], -g_*21, 12)], 2.6*M.g, 'c', W, 8)
    fio(s, [p(ys[-1], a, 12.5) for a in (-21, 0, 21)], 2.6*M.g, 'c', W, 6); c = p(ys[0], 0, 14)
    fio(s, [p(ys[0], a, 12+3*(a == 0)) for a in (-21, 0, 21)], 2.6*M.g, 'c', W, 6)
    for g_ in (-1, 1): l = p(ys[0]-2, g_*17, 19); d = p(ys[1]+6, g_*9, 17); fio(s, [c, (c+l)/2+[0, -2, 9], l, (c+l)/2+[0, -3, -7], c], 2.5*M.g, 'c', W, 11); fio(s, [c, (c+d)/2+[g_*2, -2, 0], d], 2.3*M.g, 'c', W, 5)
    s.bola(c, 5.*M.g, 'c', 8); q = s.P[-1]; q['W'] = W(q['V']); M_ = M.yb1+2; s.volta_(lambda a, v, e: T(M_-9+16*v, a, e), VOLTA, [0., .5, 1.], None, W, 11.5, 6., cor='d'); c = T(M_-1, 0, 12); t = s.torno([(-2, 11), (2, 11), (4, 8), (4.5, 0)], 4, c, (0, -1, 0), cor='#c9955a'); t['W'] = W(t['V'])
def dois(s, f, us, vs, area, W, cor=None, e=1.6, forro='noite', fora=None):
    """placa de duas faces sobre o corpo: f(u, v, afastamento)"""
    for d, ar, co in ((e, area, cor), (-e, None, forro)):
        A = np.array([[f(u, v, d) for u in us] for v in vs]); p = s.grade(A, ar, co, liso=True, volta=False, **(dict(u=(us-us[0])/(us[-1]-us[0]), v=vs) if ar else {})); D = np.array([f(us[len(us)//2], .5, 9.)-f(us[len(us)//2], .5, 0.)]) if fora is None else np.array([fora]); n = (np.cross(p['V'][p['T'][:, 1]]-p['V'][p['T'][:, 0]], p['V'][p['T'][:, 2]]-p['V'][p['T'][:, 0]])@D[0]).sum()
        if (n > 0) != (d > 0): p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
        p['W'] = W(p['V'])
def astro_(s, f, R, r, h, nucleo='c', W=None, n=5, c1='#ffffff', c2='#a9c4ff'):
    """estrela lapidada deitada no corpo. f(u, v, afastamento)"""
    a = np.pi/2+np.arange(2*n+1)*np.pi/n; q = np.where(np.arange(2*n+1) % 2, r, R); P = [f(np.cos(x)*k, np.sin(x)*k, 0.) for x, k in zip(a, q)]; c = f(0., 0., h); d = un(f(0., 0., 1.)-f(0., 0., 0.))
    [malha_(s, [[c, c], [P[i], P[i+1]]], (c1, c2)[i % 2], lambda C: 0*C+d, W) for i in range(2*n)]; b = np.arange(7)*np.pi/3; malha_(s, [[f(np.cos(x)*r*.62, np.sin(x)*r*.62, h*.58) for x in b], [f(np.cos(x)*r*.42, np.sin(x)*r*.42, h*1.25) for x in b], [f(0., 0., h*1.42)]*7], nucleo, lambda C: 0*C+d, W)
def bainha(f):
    """corte da borda: Margem ondula, Patrulha abre em V na frente, Vigia fica reta"""
    if f.startswith('patrulha'): return lambda a, n, am: am*2.6*max(0, 1-abs((a+180) % 360-180)/52)
    if f.startswith('serra'): return lambda a, n, am: am*1.5*(1-4*abs((a*n/360) % 1-.5))*-1      # picos da Serra
    if f == 'recife': return lambda a, n, am: am*1.25*(1-2*abs(np.sin(np.radians(a*n/2))))      # gomos de concha
    if f == 'lua': return lambda a, n, am: am*1.5*np.cos(np.radians(a*2))      # bainha de seda, duas ondas largas
    if f.startswith('elo'): return lambda a, n, am: am*1.3*np.cos(np.radians(a*3))      # onda larga
    if f == 'kronasta': return lambda a, n, am: -am*1.9*max(0, 1-abs((a+30) % 60-30)/20)*(abs((a+180) % 360-180) < 85)      # tres pontas de estrela na frente
    if f == 'veu': return lambda a, n, am: -am*2.3*max(0, 1-abs((a+180) % 360-180)/62)**1.5      # ponta de vidro para cima, na frente
    if f == 'imperial': return lambda a, n, am: 0.      # bainha reta, quem desenha e a divisa
    return (lambda a, n, am: 0.) if f.startswith('vigia') else onda
def onda(a, n=6, am=.03): return am*np.sin(np.radians(a*n))
def plastrao(s, f):
    """Margem: bainha ondulada. Patrulha: metal, recorte em V. Ombros livres, cinto e duas abas"""
    pat, vig, ser, el, rec, lu, im, ve, kr = [f == x for x in ('patrulha', 'vigia', 'serra', 'elo', 'recife', 'lua', 'imperial', 'veu', 'kronasta')]; V._camisa(s, 'regata'); M = s.M; T = s.T_; g = M.g; W = s.w_casaco; yt, y1 = M.yt, M.yb1; h = y1-yt; on = 0 if pat else .018; onda_ = bainha(f)
    alto = (lambda a: .10+.20*max(0, 1-abs(a)/34)+.30*np.clip((abs(a)-44)/26, 0, 1)) if pat else (lambda a: .17+.06*np.cos(np.radians(a*4))*(abs(a) < 45)+.27*np.clip((abs(a)-46)/26, 0, 1)+onda(a, 9, .010)); alto = (lambda a: .15-.05*max(0, 1-abs(a)/20)+.28*np.clip((abs(a)-42)/28, 0, 1)) if vig else alto; alto = (lambda a: .11+.11*min(1, abs(a)/30)+.24*np.clip((abs(a)-44)/26, 0, 1)) if ser else alto; alto = (lambda a: .10+.13*min(1, abs(a)/38)**1.6+.26*np.clip((abs(a)-44)/26, 0, 1)) if el else alto; alto = (lambda a: .135+.055*abs(np.sin(np.radians(a*6)))*(abs(a) < 46)+.27*np.clip((abs(a)-46)/26, 0, 1)) if rec else alto; alto = (lambda a: .12+.13*np.cos(np.radians(min(abs(a), 50)*1.8))+.29*np.clip((abs(a)-44)/28, 0, 1)) if lu else alto; alto = (lambda a: .09+.10*min(1, abs(a)/34)+.27*np.clip((abs(a)-44)/24, 0, 1)) if im else alto; alto = (lambda a: .25-.15*max(0, 1-abs(a)/30)**1.4+.24*np.clip((abs(a)-46)/26, 0, 1)) if ve else alto; alto = (lambda a: .20-.13*max(0, 1-abs(a)/15)-.05*max(0, 1-abs(abs(a)-34)/12)+.24*np.clip((abs(a)-46)/26, 0, 1)) if kr else alto; us = np.linspace(-84, 84, 19); vs = np.linspace(0, 1, 6); q = lambda a: np.exp(-(a/13)**2)
    for lado in (0, 180):                                                                                     # peito e costas
        fp = lambda a, v, e: T(yt+h*(alto(a)*(1-v)+.90*v), a+lado, 9+e+(4.5*q(a)*np.sin(np.pi*min(1, v*1.1)) if not lado else 0)); dois(s, fp, us, vs, 'saia', W); b = [fp(a, 0, 1.) for a in us]+[fp(us[-1], v, 1.) for v in vs[1:]]+[fp(a, 1, 1.) for a in us[::-1][1:]]+[fp(us[0], v, 1.) for v in vs[::-1][1:]]; fio(s, b, 3.0*g, 'd', W, 32)
        for k in (-1, 1): V._correia(s, [fp(k*44, .04, 2.), T(yt+5, k*52+lado*(1-2*(k > 0))*0+lado, 8)+[0, 0, 2], T(yt+3, (k*70+lado), 7)+[0, 0, 3]], 7*g, 6, 1.8, 'b')
    n0 = len(s.P)
    pico = lambda a: max(0, 1-abs(a)/22, .62*(1-abs(abs(a)-36)/18))
    for v in ((.30, .55) if pat else (.52, .66) if vig else (.62,) if ser else (.64, .641) if el else (.54, .74) if rec else (.64, .74) if lu else (.60, .76) if im else (.70, .84) if ve else () if kr else (.42, .68)): fr = lambda a, e: T(yt+h*(v+(-.20*(abs(a)/58) if im else -.17*max(0, 1-abs(a)/58)**1.7 if ve else .10*(1-abs(a)/60) if pat else -.12*(abs(a)/60)**1.5 if vig or lu else -.15*pico(a) if ser else .042*np.sin(np.radians(a*9))*(1 if v == .64 else -1) if el else .050*abs(np.sin(np.radians(a*6+(90 if v > .6 else 0)))) if rec else onda(a, 8, .018))), a, 9+e+4.5*q(a)); fio(s, [fr(a, 2.6) for a in np.linspace(-58, 58, 21)], (4.6 if im else 2.4)*g, 'd', W, 17)
    if ser: [presilha(s, lambda a, y=y: T(yt+h*y, a, 15.5+4.5*q(a)), 0, 13, 3.6*g, W) for y in (.24, .36, .78)]
    if kr:
        st = lambda u, v, e: T(yt+h*.46-v*23*g, u*23*57.3/max(60., 105*g), 11+e+4.5*q(u*14)); [fio(s, [T(yt+h*(.46+(b_-.46)*t), a_*t, 11.6+4.5*q(a_*t)) for t in np.linspace(.42, 1, 7)], [3.4*g, 2.6*g, .8*g], 'd', W, 9) for a_, b_ in ((-54, .40), (54, .40), (-50, .74), (50, .74), (-20, .88), (20, .88))]; astro_(s, st, 1.12, .50, 9, 'c', W)
    c = T(yt+h*(.44 if pat else .33 if vig else .405 if lu else .36 if im else .40 if ve else .30), 0, 17); lu and cresc(s, lambda u, v, e: T(yt+h*(.41-.135*v), u*27, 15+4.5*q(u*27)), 6.6*g, W); G_ = 1.35 if vig else .74 if lu else 1.; el and laco(s, lambda u, v, e: T(yt+h*(.37+.085*v), u*25, 13+e+4.5*q(u*25)), W, 3.3*g); ser or el or kr or [s.torno([(z, r*G_) for z, r in p_], 4 if pat or ve else 6 if vig else 8 if im else 14, c, (0, -1, 0), cor=k_) for p_, k_ in (([(-2, 13*g), (2, 13*g), (4, 9*g)], 'd'), ([(3.5, 8.5*g), (6, 6*g), (7+4*vig, 0)], 'c'))]; ser or el or kr or [p.update(W=W(p['V'])) for p in s.P[-2:]]
    s.volta_(lambda a, v, e: T(y1-15+20*v, a, e), np.arange(-180, 180, 20.), [0., .5, 1.], None, W, 13., 7., beiras=(2., 2.), cor='b'); c = T(y1-5, 0, 15); t = s.torno([(-2, 15*g), (2, 15*g), (4, 11*g), (4.5, 0)], 4 if pat or ve else 5 if kr else 3 if ser else 12, c, (0, -1, 0), cor=OSSO if ser else 'c' if ve else 'd', g0=180 if ser else 0); t['W'] = W(t['V'])
    for k in (-1, 1):                                                                                         # duas abas na frente-lado
        cp = 96*g**.5; fa = lambda u, v, e: T(y1-2, k*46+u*31*(1+.10*v), 10+e+15*v)-np.array([0, 0, 1.])*cp*v*((1-.34*abs(u)) if pat else (1.12-.36*abs(u)) if im else (1.22-.62*abs(u)**1.2) if ve else (1.16-.50*abs(u)) if kr else (1-.22*u*u if vig else 1-.26*abs(u % 1-.5)*2 if ser else .90+.09*abs(np.sin(u*np.pi*1.5)) if rec else .66+.36*((u*k+1)/2)**.7 if lu else 1-.10*abs(u)**2+.045*np.sin(u*9))); uu, vv = np.linspace(-1, 1, 9), np.linspace(0, 1, 5); WS = lambda Q: w_saia(M, Q); dois(s, fa, uu, vv, 'faixa', WS); b = [fa(-1, v, 0) for v in vv]+[fa(u, 1, 0) for u in uu[1:]]+[fa(1, v, 0) for v in vv[::-1][1:]]; fio(s, b, 3.0*g, 'd', WS, 20)
        im and [fio(s, [fa(u*.66, v0-.16*abs(u), 3.) for u in np.linspace(-1, 1, 7)], 3.0*g, 'd', WS, 9) for v0 in (.56, .76)]
        kr and astro_(s, lambda u, v, e: fa(u*.50, .50-v*.24, 2.+e), 1., .44, 5, 'c', WS)
        im or kr or fio(s, [fa(u*.72, .70-.26*(1-abs(u))*(-1 if pat or ve else 0)+(0 if pat or ve else -.16*u*u if vig else .14*(1-abs(u % 1-.5)*2) if ser else .07*abs(np.sin(u*np.pi*1.5)) if rec else 0 if lu else .035*np.sin(u*7)), 3.) for u in np.linspace(-1, 1, 11)], 2.1*g, 'd', WS, 11); [(lambda t: t.update(W=WS(t['V'])))(s.torno([(-1, 5*g), (2, 4.5*g), (3.4, 0)], 8, fa(u, .14, 2.), fa(u, .14, 12)-fa(u, .14, 2), cor=OSSO if ser else 'd')) for u in (-.6, .6)]
def manoplas(s, f):
    """tres faixas articuladas no antebraco; punho e dedos em pecas separadas"""
    be = bainha(f); vig = f == 'vigia'; lv = 'c' if f == 'patrulha' else 'b'
    M = s.M; n0 = len(s.P); m = M.org['mao']; s.veste(infla(m, .6, 'x'), cor=lv); s.veste(infla(M.org['punho'], 1.4, 'x'), cor=lv); pu, mo = [M.p(k) for k in ('RightLowerArm', 'RightHand')]; ei = un(mo-pu); fo = un(np.cross(ei, [0, 1., 0])); fo = fo if fo[0] < 0 else -fo; V_ = m.V; F_ = [list(x) for x in m.F]
    ce = np.array([V_[x].mean(0) for x in F_]); N = np.array([un(np.cross(V_[x[1]]-V_[x[0]], V_[x[2]]-V_[x[0]])) for x in F_]); sg = 1 if np.einsum('ij,ij->i', N, ce-V_.mean(0)).sum() > 0 else -1; tt = (ce-mo)@ei; L = ((V_-mo)@ei).max(); import copy
    for a_, b_, cor, e in ((-.1, .46, 'a', 3.0), (.58, .84, 'a', 2.2)):                                       # dorso e dedos
        q = copy.deepcopy(infla(m, e, 'x')); q.F = [x for x, k in zip(m.F, (N@fo*sg > .30) & (tt > a_*L) & (tt < b_*L)) if k]; q.uvde = None; q.F and s.veste(q, cor=cor)
    b = lambda v, a, e: M.braco(.62+.38*v, a, e); AN = np.arange(-180, 180, 20.)
    for i, (v0, v1, e0, e1) in enumerate(((.0, .36, 15, 9.5), (.32, .68, 12.5, 8.), (.64, 1., 10.5, 7.5))):
        fb = lambda a, v, e: b(v0+(v1-v0)*v+be(a, 6, .022)*(1-v), a, e); s.volta_(fb, AN, np.linspace(0, 1, 4), 'manga', M.w_braco, lambda a, v: e0+(e1-e0)*v, 1., beiras=(2.0 if f == 'imperial' else 3.0, None)); c = b(v0+.17, 0, e0-.4); t = s.torno([(-2, 5.5), (2, 5), (3.6, 0)], 8, c, b(v0+.17, 0, 30)-c, cor='d') if f != 'imperial' or i == 2 else None; t and t.update(W=M.w_braco(t['V']))
        if f == 'elo' and i < 2: laco(s, lambda u, v, e: b(v0+.17+.075*v, u*30, e0+.2+e), M.w_braco, 2.1, m=18)
        if f == 'lua' and i < 2: cresc(s, lambda u, v, e: b(v0+.17-.085*v, u*(34-6*i), e0+.8), 3.1-.5*i, M.w_braco, m=13)
        if f == 'serra': presilha(s, lambda a: b(v0+.20, a, e0+1.2), 0, 20, 2.3, M.w_braco)
        if f == 'imperial' and i < 2: fio(s, [b(v0+.25-.15*abs(u), u*52, e0+1.2-3*.0) for u in np.linspace(-1, 1, 9)], 4.2-.4*i, 'd', M.w_braco, 11)
        if f == 'recife' and i == 0: [(lambda t: t.update(W=M.w_braco(t['V'])))(s.torno(p_, 10, b(v0+.19, 0, e0-.4), b(v0+.19, 0, 30)-b(v0+.19, 0, e0-.4), cor=k_)) for p_, k_ in (([(-2, 11), (2.5, 11), (4, 9)], 'd'), ([(3, 8), (7.5, 6.5), (10.5, 0)], '#ffffff'))]
        if f == 'veu' and i < 2: fio(s, [b(v0+.235-.10*max(0, 1-abs(u))**1.7, u*56, e0+.9) for u in np.linspace(-1, 1, 11)], [1.2, 2.6, 3.0, 2.6, 1.2], 'c', M.w_braco, 13)
        if f == 'kronasta' and i < 2: astro_(s, lambda u, v, e: b(v0+.165-v*(.118-.03*i), u*(36-7*i), e0+1.+e), 1., .44, 6, 'c', M.w_braco)
        if (vig or f == 'veu') and i == 0: [(lambda t: t.update(W=M.w_braco(t['V'])))(s.torno(p_, 4 if f == 'veu' else 6, b(v0+.17, 0, e0-.4), b(v0+.17, 0, 30)-b(v0+.17, 0, e0-.4), cor=k_)) for p_, k_ in (([(-2, 11), (2.5, 11), (4, 9)], 'd'), ([(3, 8.5), (7.5, 5.5), (10.5, 0)], 'c'))]
    s.par(n0)
def perneiras(s, f):
    """perneiras na coxa e na canela, faixa plana no quadril, joelho livre"""
    be = bainha(f); vig = f == 'vigia'; lv = 'c' if f == 'patrulha' else 'b'
    V._baixo(s, 'calca'); M = s.M; z = M.org['perna'].V[:, 2]; ya, yd = s.sola-z.max()+14, s.sola-z.min(); n0 = len(s.P); AN = np.arange(-180, 180, 20.); W = s.w_perna_; j = M.org['joelheira'].V; k0, k1 = (s.sola-j[:, 2].max()-ya)/(yd-ya), (s.sola-j[:, 2].min()-ya)/(yd-ya)
    for v0, v1, e0, e1, sg in ((.16, k0-.05, 9., 6.5, 1), (k1+.05, .93, 7.5, 6.5, -1)):
        fb = lambda a, v, e: M.perna(ya+(yd-ya)*(v0+(v1-v0)*v+be(a, 6, .012)*(v if sg > 0 else 1-v)), a, e); s.volta_(fb, AN, np.linspace(0, 1, 6), 'saia', W, lambda a, v: e0+(e1-e0)*v+1.5*np.exp(-(a/30)**2), 1., beiras=(2.8, 2.8))
        for v in ((.14,) if f in ('imperial', 'veu', 'kronasta') and sg > 0 else (.84,) if f in ('imperial', 'veu', 'kronasta') else (.58,) if f == 'elo' and sg > 0 else (.30, .70) if sg > 0 else (.5,)):
            vm = v0+(v1-v0)*v; s.volta_(lambda a, u, e: M.perna(ya+(yd-ya)*(vm-.012+.024*u), a, e), AN, [0., .5, 1.], None, W, e0+2.2, e0-2, cor='b'); c = M.perna(ya+(yd-ya)*vm, 270, e0+2.); t = s.torno([(-1.5, 6), (2, 5.6), (3, 0)], 8, c, M.perna(ya+(yd-ya)*vm, 270, e0+20)-c, cor='d'); t['W'] = W(t['V'])
            if f == 'elo' and v != .30: laco(s, lambda u, w, e: M.perna(ya+(yd-ya)*(vm+.022*w), u*27, e0+4.+e), W, 2.4, m=18)
            if f == 'lua' and v != .30: cresc(s, lambda u, w, e: M.perna(ya+(yd-ya)*(vm-.034*w), u*30, e0+4.6+1.5*np.exp(-(u*1.)**2)), 3.5, W, m=13)
            if f == 'serra': presilha(s, lambda a: M.perna(ya+(yd-ya)*vm, a, e0+4.2+1.5*np.exp(-(a/30)**2)), 0, 17, 2.7, W)
        pv = lambda u, v, e, w=52: M.perna(ya+(yd-ya)*(v0+(v1-v0)*v), u*w, e0-(e0-e1)*v+e+1.5*np.exp(-(u*w/30)**2))
        if f == 'imperial': [fio(s, [pv(u, q_-(.15 if sg > 0 else .11)*abs(u), 1.2) for u in np.linspace(-1, 1, 9)], [2.4, 3.8, 4.2, 3.8, 2.4], 'd', W, 11) for q_ in ((.50, .72) if sg > 0 else (.36, .54))]
        if f == 'veu': [fio(s, [pv(u, q_-.20*max(0, 1-abs(u))**1.7, .9, 58) for u in np.linspace(-1, 1, 11)], [1.2, 2.6, 3.0, 2.6, 1.2], 'c', W, 13) for q_ in ((.56, .78) if sg > 0 else (.62,))]
        if f == 'kronasta': hv = (v1-v0)*(yd-ya); astro_(s, lambda u, v, e: pv(u, (.60 if sg > 0 else .42)-v*(20 if sg > 0 else 15)/hv, 1.5+e, 31 if sg > 0 else 30), 1., .44, 7, 'c', W)
        if f == 'veu' and sg < 0: c = pv(0, .16, 0); d_ = pv(0, .16, 30)-c; [(lambda t: t.update(W=W(t['V'])))(s.torno(p_, 4, c, d_, cor=k_)) for p_, k_ in (([(-2, 11), (2.5, 11), (4, 9)], 'd'), ([(3, 8.5), (7, 5.5), (10, 0)], 'c'))]
        if vig and sg < 0: c = M.perna(ya+(yd-ya)*(v0+.18*(v1-v0)), 0, e0+.5); d_ = M.perna(ya+(yd-ya)*(v0+.18*(v1-v0)), 0, 30)-c; [(lambda t: t.update(W=W(t['V'])))(s.torno(p_, 6, c, d_, cor=k_)) for p_, k_ in (([(-2, 10.5), (2.5, 10.5), (4, 8.5)], 'd'), ([(3, 8), (7, 5.5), (10, 0)], 'c'))]
    y1 = M.yb1; P = [M.perna(ya+(yd-ya)*.17, a, 9.) for a in (270,)]; top = s.T_(y1+6, -84, 7.); V._correia(s, [top, (top+P[0])/2+np.array([-5, 0, 0]), P[0]], 9*M.g, 6, 2., 'b', W=lambda Q: w_saia(M, Q)); s.par(n0)
    s.volta_(lambda a, v, e: s.T_(y1-6+19*v, a, e), np.arange(-180, 180, 20.), [0., .5, 1.], None, lambda Q: w_saia(M, Q), 9., 3., beiras=(2., 2.), cor='b'); c = s.T_(y1+3, 0, 11); ser = f == 'serra'; t = s.torno([(-2, 11), (2, 11), (4, 8), (4.5, 0)], 3 if ser else 6 if vig else 4 if f == 'veu' else 12, c, (0, -1, 0), cor=OSSO if ser else 'c' if f == 'veu' else 'd', g0=180 if ser else 0); t['W'] = w_saia(M, t['V'])
    if vig: t = s.torno([(3.5, 7.5), (7, 5), (9.5, 0)], 6, c, (0, -1, 0), cor='c'); t['W'] = w_saia(M, t['V'])
def botam(s, f):
    """biqueira reforcada, tornozelo em aneis flexiveis, cano com bainha ondulada"""
    be = bainha(f); vig = f == 'vigia'; lv = 'c' if f == 'patrulha' else 'b'
    V._pes(s, 'bota'); M = s.M; bo = M.org['bota']; B = bo.V; bt, bb = B[:, 2].max(), B[:, 2].min(); n0 = len(s.P); WP = lambda Q: M.w_perna(Q); WF = lambda Q: [{'RightFoot': 1.}]*len(Q); AN = np.arange(-180, 180, 24.); y = lambda k: s.sola-(bb+(bt-bb)*k); import copy
    pf, pd = M.p('RightFoot'), M.p('RightToes'); d = un((pd-pf)*[1, 1, 0]); u = (B-pf)@d; F_ = [list(x) for x in bo.F]; ce = np.array([B[x].mean(0) for x in F_]); cu = (ce-pf)@d; q = copy.deepcopy(infla(bo, 2.6, 'x')); q.F = [x for x, k in zip(bo.F, (cu > u.max()*.50) & (ce[:, 2] < bb+(bt-bb)*.5)) if k]; q.uvde = None; ub = B[u > u.max()*.35]; q.F and s.veste(q, 'rosto', lambda Q: np.clip(np.stack([(Q[:, 0]-ub[:, 0].min())/np.ptp(ub[:, 0]), .1+.8*((Q@d)-(ub@d).min())/np.ptp(ub@d)], 1), 0, 1))
    for k, r, e in ((.44, 5.2, 1.5), (.50, 5.6, 2.), (.56, 5.2, 2.)): t = s.tubo([M.perna(y(k), a, e) for a in AN], r*M.g, 6, cor='b', volta=True, lado=(0, 0, 1)); t['W'] = WP(t['V'])
    fb = lambda a, v, e: M.perna(y(1.03-.41*v+be(a, 6, .025)*(1-v)), a, e); s.volta_(fb, np.arange(-180, 180, 20.), np.linspace(0, 1, 5), 'saia', WP, lambda a, v: 8.5-3*v+2.5*np.exp(-(a/28)**2)+((1-v)*(5+1.5*np.clip((abs(a)-70)/60, 0, 1)) if f != 'biqueira' else 0), 1., beiras=(3.4, 2.8))
    eb = 10.5 if f == 'biqueira' else 14.
    if f == 'imperial': [fio(s, [M.perna(y(k+.075*abs(u)), u*50, 14.6-9*(1.-k)) for u in np.linspace(-1, 1, 9)], [2.6, 4.0, 4.4, 4.0, 2.6], 'd', WP, 11) for k in (.79, .88)]
    if f == 'veu': [fio(s, [M.perna(y(k+.085*max(0, 1-abs(u))**1.7), u*56, 14.2-9*(1.-k)) for u in np.linspace(-1, 1, 11)], [1.2, 2.8, 3.2, 2.8, 1.2], 'c', WP, 13) for k in (.755,)]; c = M.perna(y(.93), 0, 13.); d_ = M.perna(y(.93), 0, 40)-c; [(lambda t: t.update(W=WP(t['V'])))(s.torno(p_, 4, c, d_, cor=k_)) for p_, k_ in (([(-2, 11), (2.5, 11), (4, 9)], 'd'), ([(3, 8.5), (7, 5.5), (10, 0)], 'c'))]
    if f in ('kronasta', 'veu'):                                                                           # friso na ponta do pe
        L_ = np.array([-d[1], d[0], 0]); c = pf+d*u.max()*.55; zb = bb+(bt-bb)*.022; Q_ = B[(B[:, 2] < bb+(bt-bb)*.2) & (u > 0)]; P_ = []
        for a in np.radians(np.linspace(-72, 72, 11)): h_ = d*np.cos(a)+L_*np.sin(a); x = Q_[((Q_-c)@h_).argmax()]; x = c+h_*((x-c)@h_)*(1. if abs(a) < .9 else .97)+h_*1.5; P_.append([x[0], x[1], zb])
        t = s.tubo(P_, [1.5*M.g]+[4.2*M.g]*9+[1.5*M.g], 6, cor='d', m=15, lado=(0, 0, 1)); t['W'] = WF(t['V'])
    if f == 'kronasta': astro_(s, lambda u, v, e: M.perna(y(.845+v*.115), u*32, 13.2+e), 1., .44, 7, 'c', WP)
    for k in ((.70,) if f in ('imperial', 'veu', 'kronasta') else (.82,)): s.volta_(lambda a, v, e: M.perna(y(k+.03-.06*v), a, e), AN, [0., .5, 1.], None, WP, eb, 5., cor='b'); c = M.perna(y(k), 270, eb); t = s.torno([(-1.5, 6.5), (2, 6), (3, 0)], 4, c, M.perna(y(k), 270, 30)-c, cor='d'); t['W'] = WP(t['V'])
    if f == 'lua': cresc(s, lambda u, v, e: M.perna(y(.82+.075*v), u*34, eb+3.5), 3.9, WP, m=13)
    if f == 'serra': presilha(s, lambda a: M.perna(y(.82), a, eb+2.5), 0, 21, 2.9, WP)
    if f == 'elo': laco(s, lambda u, v, e: M.perna(y(.82+.060*v), u*30, eb+1.5+e), WP, 2.6, m=18)
    if f == 'recife': c = M.perna(y(.82), 0, 14.); d_ = M.perna(y(.82), 0, 40)-c; [(lambda t: t.update(W=WP(t['V'])))(s.torno(p_, 10, c, d_, cor=k_)) for p_, k_ in (([(-2, 11), (2.5, 11), (4, 9)], 'd'), ([(3, 8), (7.5, 6.5), (10.5, 0)], '#ffffff'))]
    if vig: c = M.perna(y(.94), 0, 14.5); d_ = M.perna(y(.94), 0, 40)-c; [(lambda t: t.update(W=WP(t['V'])))(s.torno(p_, 6, c, d_, cor=k_)) for p_, k_ in (([(-2, 9.5), (2.5, 9.5), (4, 7.5)], 'd'), ([(3, 7), (6.5, 5), (9.5, 0)], 'c'))]
    s.par(n0)
# ---- Lua: crescente prateado em cada peca
def cresc(s, f, r, W, cor='d', m=17):
    """meia-lua deitada no corpo, pontas para cima. f(u, v, afastamento), u e v de -1 a 1"""
    return fio(s, [f(np.cos(x), np.sin(x), 0.) for x in np.linspace(-np.pi*1.14, np.pi*.14, m)], [r*k for k in (.06, .55, .92, 1.1, .92, .55, .06)], cor, W)
# ---- Corsario Carmesim: mascara de doberman, casaca de gala e capa que sai
MAR_, OUR_, AMB = '#fff0d8', '#f2ad2e', '#ffd23a'
def malha_(o, A, cor, fora, W=None):
    """grade lisa virada para fora(centros) -> vetores"""
    p = o.grade(np.array(A), None, cor, liso=True, volta=False); q = p['V'][p['T']]; n = np.cross(q[:, 1]-q[:, 0], q[:, 2]-q[:, 0])
    if (n*fora(q.mean(1))).sum() < 0: p['T'], p['U'] = p['T'][:, ::-1], p['U'][:, ::-1]
    if W: p['W'] = W(p['V'])
    return p
def mascara_c(s, f):
    s.cabelo = 'sob'; g = np.radians; P3 = lambda a, r, z: np.array([np.sin(g(a))*r, .06-np.cos(g(a))*r*1.05, z])
    def faz(o):
        o.copa([(.34, 1.47), (.75, 1.53), (1.05, 1.53), (1.40, 1.45), (1.74, 1.24), (2.02, .84), (2.18, .42), (2.22, .001)]); o.tubo([P3(a, 1.50, .35) for a in np.linspace(96, 264, 19)], .058, 6, cor='d', lado=(0, 0, 1)); o.tubo([P3(0, r+.02, z) for z, r in ((.80, 1.53), (1.05, 1.53), (1.40, 1.45), (1.74, 1.24), (2.02, .84), (2.19, .30))], [.03, .06, .07, .07, .06, .05], 6, cor='d')
        hem = lambda a: float(np.interp(abs(a), [0, 24, 38, 50, 60, 72, 84, 100], [-.28, -.28, -.40, -.70, -.98, -.62, -.18, .34])); S = lambda a, k, e=0.: (lambda z: P3(a, 1.57-.12*(.66-z)+e, z))(.66+(hem(a)-.66)*k); aa = np.linspace(-100, 100, 41); ks = np.linspace(0, 1, 6); ra = lambda C: C*[1, 1, 0]
        malha_(o, [[S(a, k) for a in aa] for k in ks], 'a', ra); malha_(o, [[S(a, k, -.06) for a in aa] for k in ks], 'noite', lambda C: -ra(C)); o.tubo([S(a, 1, -.02) for a in aa], .060, 6, cor='d', lado=(0, 0, 1)); to = lambda a: float(np.interp(abs(a), [0, 14, 34, 54, 74, 92, 100], [.44, .58, .88, 1.10, .96, .56, .36])); o.tubo([P3(a, 1.585-.06*max(0, to(a)-.8), to(a)) for a in aa], .046, 6, cor='d', lado=(0, 0, 1))
        for k in (-1, 1):                                                                                     # olhos ambar sob a sobrancelha de ouro
            zo = lambda a: .30+.0115*(a-27); ol = lambda u, v, e: P3(k*(28+15*u), 1.575+e, zo(28+15*u)+(.115*(1-u*u)**.7+.01)*(v*.9 if v > 0 else v)); us = np.linspace(-1, 1, 9); malha_(o, [[ol(u*1.13, v*1.35, .018) for u in us*.88] for v in (-1, 0, 1)], 'noite', ra); malha_(o, [[ol(u, v, .045) for u in us] for v in (-1, 0, 1)], AMB, ra); malha_(o, [[ol(u*.20-.05, v*.95, .062) for u in (-1, 0, 1)] for v in (-1, 0, 1)], '#6a1a2e', ra)
            o.tubo([P3(k*a, 1.60, z) for a, z in ((10, .22), (18, .36), (30, .53), (44, .70), (56, .80))], [.03, .075, .085, .065, .01], 7, cor='a', m=11); o.tubo([P3(k*a, 1.665, z) for a, z in ((12, .30), (20, .43), (32, .59), (45, .745), (57, .84))], [.008, .034, .038, .030, .006], 6, cor='d', m=11); o.tubo([S(k*a, q, .03) for a, q in ((44, .52), (56, .66), (66, .74), (76, .70))], [.006, .034, .034, .006], 6, cor='d', m=9)
            o.torno([(-.02, .19), (.06, .19), (.12, .13), (.13, 0)], 12, P3(k*86, 1.57, .62), P3(k*86, 1, 0)-[0, .06, 0], cor='d'); o.torno([(.10, .11), (.18, .07), (.21, 0)], 6, P3(k*86, 1.57, .62), P3(k*86, 1, 0)-[0, .06, 0], cor='#ff4f6a')
        # focinho: dorso escuro, faixa de marfim e ceu da boca
        Q = np.array([(-1.25, .74, .56, -.34), (-1.55, .66, .46, -.37), (-1.95, .55, .36, -.38), (-2.45, .47, .29, -.37), (-2.90, .42, .25, -.35), (-3.14, .34, .18, -.31), (-3.26, .14, .04, -.22)]); Q = np.array([curva(Q, 15)]).reshape(-1, 4); me = lambda q: q[3]+.46*(q[2]-q[3]); ph = np.linspace(0, np.pi, 11); eixo = lambda C: np.stack([C[:, 0], 0*C[:, 0], C[:, 2]+.10], 1)
        malha_(o, [[(q[1]*np.cos(x), q[0], me(q)+(q[2]-me(q))*np.sin(x)**.85) for x in ph] for q in Q], 'a', eixo); malha_(o, [[(x*q[1]*.95, q[0], q[3]) for x in (-1, 0, 1)] for q in Q], '#6a1a2e', lambda C: 0*C-[0, 0, 1.])
        for k in (-1, 1): malha_(o, [[(k*q[1]*w_, q[0], z) for w_, z in ((1.005, me(q)), (1.03, (me(q)+q[3])/2), (.95, q[3]))] for q in Q], MAR_, lambda C: 0*C+[k, 0, 0]); o.tubo([(k*q[1]*1.01, q[0], me(q)) for q in Q], .030, 5, cor='d', lado=(0, 0, 1)); o.chifre((k*.31, -2.93, -.28), (k*.05, -.06, -1), .48, .115, '#fffdf6', (0, .22, 0), 7, 7); o.chifre((k*.40, -2.50, -.33), (k*.05, 0, -1), .26, .085, '#fffdf6', (0, .2, 0), 6, 5)
        o.torno([(-.20, .12), (-.05, .25), (.07, .235), (.15, .13), (.17, 0)], 12, (0, -3.16, .15), (0, -1, .10), cor='noite', chato=.78); [o.bola((k*.10, -3.335, .13), .042, 'noite', 6) for k in (-1, 1)]; o.tubo([(0, q[0], q[2]+.012) for q in Q[2:-3]], [.006, .035, .030, .006], 5, cor='d')
        for k in (-1, 1):                                                                                     # orelhas altas: fora escuras, dentro marfim
            C = lambda t: np.array([k*(.66+.20*t+.06*np.sin(np.pi*t)), -.18+.16*t, 1.50+2.45*t]); w = lambda t: .47*max(0., 1-t)**.72*(.80+.55*t)+.004; X = np.array([.97, .0, -.16*k]); X = X@np.array([[np.cos(-k*.28), np.sin(-k*.28), 0], [-np.sin(-k*.28), np.cos(-k*.28), 0], [0, 0, 1]]); Y = un(np.cross([0, 0, 1.], X)); Y = Y if Y[1] > 0 else -Y; ts = np.linspace(0, 1, 9)
            malha_(o, [[C(t)+X*w(t)*np.cos(x)+Y*w(t)*.62*np.sin(x) for x in np.linspace(0, np.pi, 9)] for t in ts], 'a', lambda Ce, Y=Y: 0*Ce+Y); malha_(o, [[C(t)+X*w(t)*u+Y*w(t)*.22*(1-u*u) for u in (-1, -.5, 0, .5, 1)] for t in ts], MAR_, lambda Ce, Y=Y: 0*Ce-Y); [o.tubo([C(t)+X*w(t)*u for t in ts], [.055, .050, .020], 6, cor='d') for u in (-1, 1)]
        b = np.array([0, 1.30, 1.55]); d_ = un(np.array([0, 1., .55])); o.torno([(-.10, .34), (.10, .36), (.20, .30), (.22, .18)], 12, b, d_, cor='d')     # penacho carmesim
        for i, (x, z1, z2, L_, r_, c_) in enumerate(((-.95, 1.75, .55, 1.45, .25, '#8e1734'), (.85, 1.55, .40, 1.45, .25, '#8e1734'), (-.50, 2.25, 1.30, 1.95, .30, '#b3234a'), (.50, 2.10, 1.00, 1.90, .29, '#b3234a'), (0, 2.45, 1.55, 2.25, .32, '#b3234a'), (-.20, 1.40, -.55, 1.55, .31, '#b3234a'), (.25, 1.20, -.95, 1.35, .28, '#b3234a'), (-.70, .95, -.70, 1.15, .24, '#8e1734'))): r_ *= 1.38; o.tubo([b+d_*.10, b+[x*.35, L_*.34, (z1-.55)*.62], b+[x*.80, L_*.70, z1-.72], b+[x*1.10, L_*.98, (z1+z2)/2-.90], b+[x*1.25, L_*1.02, z2-1.55]], [.12, r_*.80, r_*1.08, r_*.86, .008], 7, cor={'#8e1734': 'c', '#b3234a': 'b'}.get(c_, c_), m=11, chato=.66, lado=(1, 0, 0))
    s.cab(faz)
def casaca(s, f):
    """casaca de gala cruzada: lapela de marfim, jabo, alamares, dragonas, faixa e duas abas ate o joelho"""
    go = V._gola; V._gola = lambda *a: None
    try: V._camisa(s, 'jaqueta')
    finally: V._gola = go
    M = s.M; T = s.T_; g = M.g; W = s.w_casaco; yt, y1 = M.yt, M.yb1; h = y1-yt; ym = M.yy(M.D['ym']); F_ = lambda a, v, e: T(yt+h*v, a, 10+e); PC = lambda Q: [{'Chest': .85, 'Neck': .15}]*len(Q); WS = lambda Q: w_saia(M, Q)
    def bot(p, d, r=5., W_=W): t = s.torno([(-1, r), (2, r*.92), (4, r*.5), (4.6, 0)], 8, p, d, cor='d'); t['W'] = W_(t['V'])
    pa = lambda u, v, e: F_(u*(36-8*v), .15+.80*v, 3+e); us, vs = np.linspace(-1, 1, 9), np.linspace(0, 1, 6); dois(s, pa, us, vs, None, W, 'a'); fio(s, [pa(-1, v, 1) for v in vs]+[pa(u, 1, 1) for u in us[1:]]+[pa(1, v, 1) for v in vs[::-1][1:]], 2.6*g, 'd', W, 22)
    for v in (.50, .63, .76):                                                                                 # alamares
        [fio(s, [F_(x*21, v+q+.045*(1-x*x), 7.5) for x in np.linspace(-1, 1, 7)], 2.1*g, 'd', W, 9) for q in (0, .030)]; [bot(F_(k*23, v+.008, 6), F_(k*23, v, 20)-F_(k*23, v, 6), 6.*g) for k in (-1, 1)]
    for k in (-1, 1):                                                                                         # lapelas
        la = lambda u, v, e: F_(k*(17-13*v+u*(2+34*(v/.42 if v < .42 else (1-v)/.58)**.85)), .035+.41*v, 9+e+3*u); uu, vv = np.linspace(0, 1, 4), np.array([0, .14, .28, .42, .6, .8, 1]); dois(s, la, uu, vv, None, W, MAR_, forro='d'); fio(s, [la(1, v, 0) for v in vv]+[la(0, v, 0) for v in vv[::-1][1:]], 2.5*g, 'd', W, 22)
    for i in (2, 1, 0):                                                                                       # jabo em tres babados
        ja = lambda u, v, e: F_(u*(5+(9.5+2.2*i)*v), .02+.115*i+(.185+.02*np.cos(u*9.4))*v, 17-2.4*i+e+(5*v*np.cos(u*9.4))+3*v); dois(s, ja, np.linspace(-1, 1, 13), np.linspace(0, 1, 4), None, W, '#fffdf6', forro=MAR_)
    c = F_(0, .035, 19); [(lambda t: t.update(W=W(t['V'])))(s.torno([(z*g, r*g) for z, r in p_], n_, c, (0, -1, 0), cor=k_)) for p_, k_, n_ in (([(-4, 12), (2, 12), (5, 8.5)], 'd', 12), ([(4, 8.5), (8, 6), (10.5, 0)], '#ff4f6a', 6))]
    aa = np.linspace(48, 312, 27); H = lambda a: (66-6*np.cos(np.radians(a*2)))*g**.5; B_ = lambda a: T(yt+5, a, 10)                       # gola alta aberta
    def go_(a, v, e): b = B_(a); r = (b-[0, ym, b[2]]); return b+r*(.03+.40*v**1.7)+un(r)*e+[0, 0, (H(a)*v-4)*(1-.12*(abs(a-180) > 110))]
    va = np.linspace(0, 1, 5); cen = lambda Q: Q-[0, ym, 0]; malha_(s, [[go_(a, v, 1.6) for a in aa] for v in va], 'a', lambda C: cen(C)*[1, 1, 0], PC); malha_(s, [[go_(a, v, -1.6) for a in aa] for v in va], 'c', lambda C: -cen(C)*[1, 1, 0], PC); fio(s, [go_(aa[0], v, 0) for v in va]+[go_(a, 1, 0) for a in aa[1:-1]]+[go_(aa[-1], v, 0) for v in va[::-1]], 3.2*g, 'd', PC)
    L = (s.sola-y1)*.43                                                                                       # duas abas longas, com fenda atras
    for k in (-1, 1):
        sa = lambda u, v, e: T(y1-6+L*v*(1+.075*np.cos(u*np.pi*2)+.05*(1-u)), k*((16+24*v**1.3)*(1-u)+(179-9*v**2)*u), 11+e+v*(6*np.cos(u*12.5)), .27); uu, vv = np.linspace(0, 1, 17), np.linspace(0, 1, 7); dois(s, sa, uu, vv, None, WS, 'a', forro='c'); fio(s, [sa(0, v, 0) for v in vv]+[sa(u, 1, 0) for u in uu[1:]]+[sa(1, v, 0) for v in vv[::-1][1:]], 3.3*g, 'd', WS, 26); fio(s, [sa(u, .90, 2.2) for u in np.linspace(.05, .95, 11)], 1.7*g, 'd', WS)
        [bot(sa(.085, v, 2), sa(.085, v, 20)-sa(.085, v, 2), 5.6*g, WS) for v in (.20, .38, .56)]
    s.volta_(lambda a, v, e: T(y1-21+28*v, a, e), np.arange(-180, 180, 20.), [0., .33, .66, 1.], None, W, 17., 9., beiras=(2.4, 2.4), cor='b'); [fio(s, [T(y1-21+28*v+2.5*np.sin(np.radians(a*3)), a, 17.5) for a in np.arange(-180, 180, 20.)], 1.5*g, 'c', W, volta=True) for v in (.34, .68)]
    for u0, L2, w0 in ((15, 92, 9), (5, 128, 10)):                                                                                        # ponta da faixa
        ta = lambda u, v, e: T(y1-2, u0+u*w0*(1+.45*v), 19+e+12*v+(2.5*np.cos(u*6)*v)+(4 if u0 < 9 else 0))-np.array([0, 0, 1.])*L2*g**.5*v*(1-.22*u); uu, vv = np.linspace(-1, 1, 7), np.linspace(0, 1, 5); dois(s, ta, uu, vv, None, WS, 'b', forro='c'); fio(s, [ta(-1, v, 0) for v in vv[2:]]+[ta(u, 1, 0) for u in uu[1:]]+[ta(1, v, 0) for v in vv[::-1][1:3]], 2.5*g, 'd', WS, 16)
    c = T(y1-7, 0, 21); [(lambda t: t.update(W=W(t['V'])))(s.torno([(z*g, r*g) for z, r in p_], n_, c, (0, -1, 0), cor=k_)) for p_, k_, n_ in (([(-4, 21), (3, 21), (6, 15)], 'd', 4), ([(5, 15), (6, 12)], MAR_, 4), ([(5.5, 10.5), (10, 7.5), (13, 0)], '#ff4f6a', 6))]
    n0 = len(s.P); a_, b_ = T(yt+5, -90, 12), M.braco(.03, 0, 16); ax = un(b_-a_); by = np.array([0, 1., 0]); nn = un(np.cross(ax, by)); nn = nn if nn[2] > 0 else -nn; c = (a_+b_)/2+ax*4; La, Lb = np.linalg.norm(b_-a_)/2+12*g, 31*g; W2 = lambda Q: [{'Chest': .35, 'RightShoulder': .45, 'RightUpperArm': .20}]*len(Q)
    dr = lambda t, r, e: c+ax*np.cos(t)*r*La+by*np.sin(t)*r*Lb+nn*(e+9*g*(1-r*r)-7*g*max(0, np.cos(t)*r)**2); tt = np.linspace(0, 2*np.pi, 21); malha_(s, [[dr(t, r, 2) for t in tt] for r in (.001, .45, .8, 1)], MAR_, lambda C: 0*C+nn, W2); malha_(s, [[dr(t, r, -5) for t in tt] for r in (.001, 1)], 'noite', lambda C: 0*C-nn, W2); fio(s, [dr(t, 1, -1.5) for t in tt[:-1]], 5.2*g, 'd', W2, volta=True); fio(s, [dr(t, .66, 3) for t in tt[:-1]], 2.0*g, 'd', W2, volta=True)
    for t in np.linspace(-1.95, 1.95, 12): p = dr(t, 1.02, -4); q = un(ax*np.cos(t)*[1, 1, 0]+by*np.sin(t)); fio(s, [p, p+q*4*g-[0, 0, 13*g], p+q*3*g-[0, 0, 27*g]], [5.4*g, 6.4*g, 5.2*g], 'd', W2)
    s.par(n0)
def capa_c(s, f):
    """capa vinho destacavel: peca a parte, presa por dois broches; barra cortada em asa de morcego e fitas de marfim"""
    M = s.M; T = s.T_; g = M.g; yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; ym = M.yy(M.D['ym']); PE = lambda Q: [{'Chest': 1.}]*len(Q); fo = 20; yf = s.sola-92
    wx = lambda y: np.interp(y, [yt, yt+40, yb, y1+120, yf], [56, 76, 98, 140, 186])*(g*.75+.25); base = lambda y: ym+float(M.tronco(min(y, yb), 180, 0)[1]-ym)+fo
    def cp(a, v, e): y = yt+6+(yf-yt-6)*v; w = max(float(wx(y)), abs(float(M.tronco(min(y, yb), 90, 0)[0]))*(.90+.25*v)); return np.array([a*w, max(base(y), base(yt+h*.5))+10+72*v**1.05+20*np.sin(np.pi*v)-22*abs(a)**2.4*(1-v*.3)+(4+15*v)*v**.5*np.cos(a*np.pi*5)+e, M.zy(y)+46*v**5*abs(np.sin(a*np.pi*2))**.8-16*v**4*abs(a)])
    def wc(Q): return [w_ for v, a, b in zip(Q, M.w_tronco(Q*[.4, 1, 1]), w_saia(M, Q*[.22, 1, 1])) for k in [float(np.clip((s.sola-v[2]-yb)/60, 0, 1))] for w_ in [{o: a.get(o, 0)*(1-k)+b.get(o, 0)*k*.75+(o == 'Hips')*k*.25 for o in {*a, *b, 'Hips'}}]]
    ss = np.linspace(-1, 1, 33); vs = np.r_[np.linspace(0, .8, 8), .88, .94, 1]; [malha_(s, [[cp(a, v, e) for a in ss] for v in vs], cor, lambda C, e=e: 0*C+[0, e, 0], wc) for e, cor in ((1.6, 'a'), (-1.6, 'c'))]; fio(s, [cp(-1, v, 0) for v in vs]+[cp(a, 1, 0) for a in ss[1:]]+[cp(1, v, 0) for v in vs[::-1][1:]], 4.2*g, 'd', wc); [fio(s, [cp(a, v, 3.) for v in np.linspace(.10, .93, 7)], [.6*g, 3.4*g, 4.6*g, .8*g], '#6b4a70', wc) for a in (-.8, -.4, 0, .4, .8)]; fio(s, [cp(a, 0, 0) for a in ss[::2]], 4.6*g, 'd', PE)
    for k in (-1, 1): p = T(yt+h*.13, k*50, 20); fio(s, [cp(k, .0, 0), T(yt+6, k*98, 24)+[0, 0, 8], T(yt+8, k*72, 22)+[0, 0, 3], p], 3.6*g, 'd', PE, 9); [(lambda t: t.update(W=PE(t['V'])))(s.torno([(z*g, r*g) for z, r in p_], 12, p, (k*.45, -1, .15), cor=k_)) for p_, k_ in (([(-4, 10), (2, 10), (5, 7)], 'd'), ([(4, 7), (7, 5), (9, 0)], '#ff4f6a'))]
    q = M.braco(.0, 0, 30)+[-14*g, 8, 10]; [(lambda t: t.update(W=PE(t['V'])))(s.torno([(-6*g, 4*g), (0, 7*g), (6*g, 4*g)], 7, q+np.array([np.cos(x), 0, np.sin(x)])*7*g, (0, -1, 0), cor='d')) for x in np.arange(5)*2*np.pi/5+.3]; fio(s, [T(yt+6, -98, 24)+[0, 0, 8], (T(yt+6, -98, 24)+q)/2+[0, 0, 14], q], 3.*g, 'd', PE, 6)
    for dz, L2, w0, y_ in ((34, 138, 15, 6), (-34, 122, 14, 16)):
        C = curva(np.array([q, q+[-L2*.34, y_*.5, dz*.75+12], q+[-L2*.72, y_, dz*.95+10], q+[-L2, y_*1.4, dz*.75-22]]), 15); t_ = np.linspace(0, 1, 15); D = un(np.gradient(C, axis=0)); N = np.stack([-D[:, 2], 0*t_, D[:, 0]], 1); w = (2.5+w0*np.sin(np.pi*np.clip(t_*.95, 0, 1))**.9)*g
        for i0, i1, cor in ((0, 9, MAR_), (9, 14, '#ff8a1f')): A = [[C[i]+N[i]*w[i]*u+[0, 3.5*np.cos(u*2+i*.6), 0] for u in (-1, -.33, .33, 1)] for i in range(i0, i1+1)]; [malha_(s, np.array(A)+[0, e, 0], cor, lambda Ce, e=e: 0*Ce+[0, e, 0], PE) for e in (-1.3, 1.3)]
def punhos_c(s, f):
    """luva ameixa com pontas de marfim, bracadeira de marfim facetada e punho rubro virado, com botoes"""
    M = s.M; n0 = len(s.P); m = M.org['mao']; s.veste(infla(m, .6, 'x'), cor='a'); s.veste(infla(M.org['punho'], 1.4, 'x'), cor='a'); pu, mo = [M.p(k) for k in ('RightLowerArm', 'RightHand')]; ei = un(mo-pu); fo = un(np.cross(ei, [0, 1., 0])); fo = fo if fo[0] < 0 else -fo; V_ = m.V; F_ = [list(x) for x in m.F]; W = M.w_braco
    ce = np.array([V_[x].mean(0) for x in F_]); N = np.array([un(np.cross(V_[x[1]]-V_[x[0]], V_[x[2]]-V_[x[0]])) for x in F_]); sg = 1 if np.einsum('ij,ij->i', N, ce-V_.mean(0)).sum() > 0 else -1; tt = (ce-mo)@ei; L = ((V_-mo)@ei).max(); import copy
    q = copy.deepcopy(infla(m, 2.4, 'x')); q.F = [x for x, k in zip(m.F, tt > .78*L) if k]; q.uvde = None; q.F and s.veste(q, cor=MAR_)
    q = copy.deepcopy(infla(m, 2.6, 'x')); q.F = [x for x, k in zip(m.F, (N@fo*sg > .30) & (tt > -.1*L) & (tt < .40*L)) if k]; q.uvde = None; q.F and s.veste(q, cor='b')
    b = lambda v, a, e: M.braco(.50+.50*v, a, e); AN = np.arange(-180, 180, 20.)
    s.volta_(lambda a, v, e: b(.58+.40*v, a, e), np.arange(-180, 180, 30.), np.linspace(0, 1, 4), None, W, lambda a, v: 13.5-3.5*v, 1., beiras=(None, 3.2), cor=MAR_); [fio(s, [b(.62+.36*v, a, 14.2-3.5*v) for v in (0, .5, 1)], 1.7, 'd', W, 4) for a in (-60, 0, 60, 120, 180, 240)]
    cu = lambda a, v, e: b(.06+.56*v-.05*np.cos(np.radians(a))*(1-v), a, e); s.volta_(cu, AN, np.linspace(0, 1, 5), None, W, lambda a, v: 25-8.5*v+3*(1-v)**2, 6., beiras=(4.6, 4.2), cor='b')
    for a0 in (-52, 52):
        for v in (.34, .66): c = cu(a0, v, 24.6-8.5*v); d = cu(a0, v, 60)-c; t = s.torno([(-2, 6), (2, 5.6), (4, 3.4), (4.8, 0)], 8, c, d, cor='d'); t['W'] = W(t['V'])
    fio(s, [cu(a, .5+.34*(1-abs(a)/24), 23.4-8.5*(.5+.34*(1-abs(a)/24))) for a in (-24, -12, 0, 12, 24)], 2.0, 'd', W, 7); s.par(n0)
def calca_c(s, f):
    """calca justa ameixa, faixa rubra e duas placas de marfim em cada quadril"""
    V._baixo(s, 'calca'); M = s.M; T = s.T_; g = M.g; y1 = M.yb1; W = lambda Q: w_saia(M, Q)
    s.volta_(lambda a, v, e: T(y1-8+24*v, a, e), np.arange(-180, 180, 20.), [0., .33, .66, 1.], None, W, 9., 3., beiras=(2.2, 2.2), cor='b'); [fio(s, [T(y1-8+24*v+2.2*np.sin(np.radians(a*3)), a, 9.6) for a in np.arange(-180, 180, 20.)], 1.4*g, 'c', W, volta=True) for v in (.34, .68)]
    for k in (-1, 1):
        for i, (y0, L, du, e0) in enumerate(((58, 62, 37, 21), (4, 66, 33, 25))):                              # a de baixo primeiro
            pl = lambda u, v, e: T(y1+y0+L*v*(1-.16*abs(u)**1.5)-10*(1-v)*(u*k > 0)*abs(u), k*68+u*du*(1+.10*v), e0+e+5*v+4.5*(1-abs(u)), .27); uu, vv = np.linspace(-1, 1, 7), np.linspace(0, 1, 5); dois(s, pl, uu, vv, None, W, MAR_, e=2.2, forro='c'); fio(s, [pl(u, 0, 0) for u in uu]+[pl(1, v, 0) for v in vv[1:]]+[pl(u, 1, 0) for u in uu[::-1][1:]]+[pl(-1, v, 0) for v in vv[::-1][1:-1]], 3.2*g, 'd', W, volta=True); fio(s, [pl(0, v, 2.6) for v in vv], 1.5*g, 'd', W)
        q = [T(y1+4, k*68, 11), T(y1+2, k*68, 24)+[0, 0, 4], T(y1+12, k*68, 30)]; V._correia(s, q, 9*g, 5, 2., 'b', W=W)
    c = T(y1+4, 0, 12); [(lambda t: t.update(W=W(t['V'])))(s.torno([(z*g, r_*g) for z, r_ in p_], n_, c, (0, -1, 0), cor=k_)) for p_, k_, n_ in (([(-3, 15), (3, 15), (5, 11)], 'd', 4), ([(4.5, 9), (8, 6), (10, 0)], '#ff4f6a', 6))]
def grevas_c(s, f):
    """bota ameixa aberta na frente, garras de marfim, canela com filete de ouro e joelheira em losango"""
    V._pes(s, 'bota'); M = s.M; B = M.org['bota'].V; bt, bb = B[:, 2].max(), B[:, 2].min(); n0 = len(s.P); W = lambda Q: M.w_perna(Q); WF = lambda Q: [{'RightFoot': .35, 'RightToes': .65}]*len(Q); AN = np.arange(-180, 180, 20.); y = lambda k: s.sola-(bb+(bt-bb)*k); p = lambda k, a, e: M.perna(y(k), a, e); V_ = lambda a, w=70: max(0, 1-abs((a+180) % 360-180)/w)
    s.volta_(lambda a, v, e: p(1.16-.64*v-.13*V_(a)*(1-v)-.07*V_(a)*v, a, e), AN, np.linspace(0, 1, 6), None, W, lambda a, v: 9.5-3.5*v+3*np.exp(-(a/26)**2), 1., beiras=(4.0, 4.0), cor='a')
    s.volta_(lambda a, v, e: p(1.085-.075*v-.13*V_(a), a, e), AN, [0., .5, 1.], None, W, lambda a, v: 11.5+3*np.exp(-(a/26)**2), 7., beiras=(None, 2.8), cor='b'); fio(s, [p(k, 0, 13.5) for k in np.linspace(.87, .47, 7)], [3.4, 4.2, 3.6], 'd', W)
    s.volta_(lambda a, v, e: p(.50-.10*v-.09*V_(a, 80), a, e), AN, [0., .5, 1.], None, W, lambda a, v: 13-3*v, 4., beiras=(3.4, None), cor='a')
    pf, pd = M.p('RightFoot'), M.p('RightToes'); Q_ = B[B[:, 2] < bb+(bt-bb)*.28][:, :2]; d = np.r_[np.linalg.svd(Q_-Q_.mean(0), full_matrices=False)[2][0], 0]; d = d if d@(pd-pf) > 0 else -d; l = np.cross([0, 0, 1.], d); u = (B-pf)@d; um = u.max(); cx = lambda u0: B[(abs(u-u0) < um*.12) & (B[:, 2] < bb+(bt-bb)*.45)]
    def sec(u0, t, e):                                                                                           # arco por cima do pe
        C = cx(u0); q = (C-pf)@l; m_, a_ = (q.max()+q.min())/2, np.ptp(q)/2+e; h_ = C[:, 2].max()-bb+e; return pf*[1, 1, 0]+d*u0+l*(m_+np.cos(t)*a_)+[0, 0, bb+2+np.sin(t)*h_]
    ts = np.linspace(0, np.pi, 13); fio(s, [sec(um*(.60-.10*np.sin(t)), t, 3.5) for t in ts], 4.6, 'd', WF); malha_(s, [[sec(um*(.60-.10*np.sin(t))+x*um, t, 3.-e) for t in ts] for x, e in ((0, 0), (.16, 1.), (.30, 2.5))], 'noite', lambda C: C-(pf*[1, 1, 0]+d*um*.6+[0, 0, bb]), WF)
    fio(s, [p(.36, 0, 12), sec(um*.24, np.pi/2, 5), sec(um*.52, np.pi/2, 5)], 3.4, 'd', lambda Q: [{'RightFoot': 1.}]*len(Q), 8)
    for j in (-1, 0, 1): q = sec(um*.80, np.pi/2-j*.95, 1.5); q = q*[1, 1, 0]+[0, 0, bb+13]; e = pf*[1, 1, 0]+d*um*(1.13-.05*abs(j))+l*((q-pf)@l)*1.10+[0, 0, bb+3]; fio(s, [q-d*6+[0, 0, 4], q+(e-q)*.5+[0, 0, 7], e], [11.5, 9.5, .8], MAR_, WF, 7)
    j = M.org['joelheira'].V; yj = s.sola-(j[:, 2].max()+j[:, 2].min())/2-2; H = np.ptp(j[:, 2])*.50; lo = lambda u, v, e: M.perna(yj+H*v, u*27, 8+e); WJ = s.w_perna_; R = lambda r_, e: [lo(r_*np.cos(t), r_*np.sin(t), e) for t in np.arange(0, 2*np.pi+.01, np.pi/4)]
    sq = lambda r_, e: [lo(*(np.array([np.cos(t), np.sin(t)])*r_/(abs(np.cos(t))+abs(np.sin(t)))), e) for t in np.arange(0, 2*np.pi+.01, np.pi/4)]; malha_(s, [sq(1., 2), sq(.80, 7), sq(.001, 12)], MAR_, lambda C: 0*C+[0, -1, 0], WJ); malha_(s, [sq(1., 1), sq(.001, 1)], 'c', lambda C: 0*C+[0, 1, 0], WJ); fio(s, sq(1., 3)[:-1], 3.6, 'd', WJ, volta=True); s.volta_(lambda a, v, e: M.perna(yj-5+10*v, a, e), AN, [0., .5, 1.], None, WJ, 6.5, 2., cor='a'); s.par(n0)
V.FORMAS['chapeu'] = (lambda s, f: dict(dobra=capuz, margem=elmo, patrulha=elmo, vigia=elmo, serra=elmo, elo=elmo, recife=elmo, lua=elmo, imperial=elmo, veu=elmo, kronasta=elmo, corsario=mascara_c).get(f, V._chapeu)(s, f), V.FORMAS['chapeu'][1]+' dobra margem patrulha vigia serra elo recife lua corsario imperial veu kronasta'); V.FORMAS['baixo'] = (lambda s, f: dict(remendo=calca, perneira=perneiras, patrulha=perneiras, vigia=perneiras, serra=perneiras, elo=perneiras, recife=perneiras, lua=perneiras, imperial=perneiras, veu=perneiras, kronasta=perneiras, corsario=calca_c).get(f, V._baixo)(s, f), V.FORMAS['baixo'][1]+' remendo perneira patrulha vigia serra elo recife lua corsario imperial veu kronasta')
V.FORMAS['pes'] = (lambda s, f: dict(cordao=bota, biqueira=botam, patrulha=botam, vigia=botam, serra=botam, elo=botam, recife=botam, lua=botam, imperial=botam, veu=botam, kronasta=botam, corsario=grevas_c).get(f, V._pes)(s, f), V.FORMAS['pes'][1]+' cordao biqueira patrulha vigia serra elo recife lua corsario imperial veu kronasta'); V.FORMAS['camisa'] = (lambda s, f: dict(gibao=gibao, plastrao=plastrao, patrulha=plastrao, vigia=plastrao, serra=plastrao, elo=plastrao, recife=plastrao, lua=plastrao, imperial=plastrao, veu=plastrao, kronasta=plastrao, corsario=casaca).get(f, V._camisa)(s, f), V.FORMAS['camisa'][1]+' gibao plastrao patrulha vigia serra elo recife lua corsario imperial veu kronasta'); V.FORMAS['luvas'] = (lambda s, f: dict(cadete=luvas, corsario=punhos_c).get(f, manoplas)(s, f), 'cadete margem patrulha vigia serra elo recife lua corsario imperial veu kronasta')
V.FORMAS['costas'] = (lambda s, f: dict(corsario=capa_c).get(f, V._costas)(s, f), V.FORMAS['costas'][1]+' corsario')
COST = '#2f62a8'
def pinta_c(o):
    pt = lambda p, y, n=22: [p.traco([(i/n+.006, y), (i/n+.55/n, y)], 'c', 3) for i in range(n)]                # ponto de costura
    o.pinta('tronco', lambda p: (p.fundo('a'), pt(p, .93), p.faixa(.02, .10, 'b'), [p.traco([(x, .1), (x, .92)], 'b', 4) for x in (.22, .78)], [(p.traco([(x-.055, .60), (x+.055, .60), (x+.055, .80), (x-.055, .80), (x-.055, .60)], 'c', 3)) for x in (.36, .64)])); o.pinta('copa', lambda p: (p.fundo('a'), p.traco([(.0, .04), (.0, .9)], 'b', 5), pt(p, .88, 26), p.traco([(.25, .1), (.25, .86)], 'b', 4), p.traco([(.75, .1), (.75, .86)], 'b', 4)))
    o.pinta('perna', lambda p: (p.fundo('#c9b283'), p.traco([(.25, .02), (.25, .98)], 'c', 3), p.traco([(.75, .02), (.75, .98)], 'c', 3), p.faixa(.90, 1, 'b'))); o.pinta('saia', lambda p: p.fundo('b')); o.pinta('pe', lambda p: (p.fundo('d'), p.faixa(.0, .10, 'a'), p.faixa(.80, .84, 'b'))); o.pinta('faixa', lambda p: (p.fundo('a'), p.faixa(.72, 1, 'b')))
cadete = roupa('cadete', f'#e0cb9c #b48a58 {COST} #74492c', chapeu='dobra', camisa='gibao', baixo='remendo', pes='cordao', luvas='cadete', pinta=pinta_c)
margem = roupa('margem', '#8f5836 #d98250 #d98250 #5c3420', chapeu='margem', pinta=lambda o: o.pinta('copa', lambda p: (p.fundo('a'), [p.traco([(i/24+.006, .80), (i/24+.022, .80)], '#c99a6a', 3) for i in range(24)])))
COBRE = '#d98250'
def pinta_m(o):
    pc = lambda p, y, n=26, c='#c99a6a': [p.traco([(i/n+.006, y), (i/n+.5/n, y)], c, 3) for i in range(n)]
    o.pinta('tronco', lambda p: (p.fundo('b'), p.faixa(.94, 1, 'd'))); o.pinta('saia', lambda p: (p.fundo('a'), pc(p, .08), pc(p, .92))); o.pinta('faixa', lambda p: (p.fundo('a'), pc(p, .88, 14))); o.pinta('manga', lambda p: (p.fundo('a'), pc(p, .80, 16))); o.pinta('perna', lambda p: (p.fundo('#4a3a3c'), p.traco([(.25, .02), (.25, .98)], 'b', 4), p.traco([(.75, .02), (.75, .98)], 'b', 4))); o.pinta('pe', lambda p: p.fundo('#6b4029')); o.pinta('rosto', lambda p: p.fundo('d'))
def pinta_p(o):
    br = lambda p: [p.traco([(x, y), (x+l, y)], '#d6dde8', 2) for x, y, l in [(.05+.13*i % .8, .12+.055*i % .8, .10+.03*(i % 3)) for i in range(15)]]                                    # escovado
    o.pinta('copa', lambda p: (p.fundo('a'), br(p), p.faixa(.90, 1, 'c'))); o.pinta('aba', lambda p: (p.fundo('a'), br(p))); o.pinta('tronco', lambda p: (p.fundo('c'), [p.traco([(x, .05), (x, .95)], 'b', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), br(p))); o.pinta('faixa', lambda p: (p.fundo('a'), br(p), p.faixa(.0, .16, 'c')))
margem2 = roupa('margem-conjunto', f'#8f5836 #5c3420 {COBRE} {COBRE}', camisa='plastrao', baixo='perneira', pes='biqueira', luvas='margem', pinta=pinta_m)
patrulha = roupa('patrulha', f'#a9b4c6 #2c4668 #2b7d94 {COBRE}', chapeu='patrulha', camisa='patrulha', pinta=pinta_p)
def pinta_p2(o):
    pinta_p(o); o.pinta('manga', lambda p: (p.fundo('a'), [p.traco([(x, y), (x+.10, y)], '#d6dde8', 2) for x, y in ((.1, .2), (.3, .45), (.55, .25), (.8, .5))], p.faixa(.86, 1, 'c'))); o.pinta('perna', lambda p: (p.fundo('#22344f'), p.traco([(.25, .02), (.25, .98)], 'c', 4), p.traco([(.75, .02), (.75, .98)], 'c', 4))); o.pinta('pe', lambda p: p.fundo('#26323f')); o.pinta('rosto', lambda p: p.fundo('a'))
def pinta_v(o):
    o.pinta('copa', lambda p: (p.fundo('a'), p.faixa(.88, 1, 'b'))); o.pinta('tronco', lambda p: (p.fundo('b'), [p.traco([(x, .05), (x, .95)], '#4c3f78', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), p.faixa(.86, 1, '#4a5168'))); o.pinta('faixa', lambda p: (p.fundo('a'), p.faixa(.0, .16, 'b'))); o.pinta('manga', lambda p: (p.fundo('a'), p.faixa(.84, 1, '#4a5168')))
patrulha2 = roupa('patrulha-conjunto', f'#a9b4c6 #2c4668 #2b7d94 {COBRE}', chapeu='patrulha', camisa='patrulha', baixo='patrulha', pes='patrulha', luvas='patrulha', pinta=pinta_p2)
vigia = roupa('vigia', '#5f6880 #372e5c #46d9ee #b7c2d6', chapeu='vigia', camisa='vigia', luvas='vigia', pinta=pinta_v)
def pinta_v2(o): pinta_v(o); o.pinta('perna', lambda p: (p.fundo('#2b2547'), p.traco([(.25, .02), (.25, .98)], '#5c4f94', 4), p.traco([(.75, .02), (.75, .98)], '#5c4f94', 4))); o.pinta('pe', lambda p: p.fundo('#332d4e')); o.pinta('rosto', lambda p: p.fundo('a'))
def pinta_s(o):
    pk = lambda p, y, h, c, n=7, e=3: p.traco([(i/(2*n), y-(h if i % 2 else 0)) for i in range(2*n+1)], c, e)                                                                              # picos gravados
    o.pinta('copa', lambda p: (p.fundo('a'), pk(p, .84, .12, '#dfe5ec', 10), p.faixa(.90, 1, 'c'))); o.pinta('tronco', lambda p: (p.fundo('b'), [p.traco([(x, .05), (x, .95)], '#8a5f45', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), p.faixa(.88, 1, 'c'))); o.pinta('faixa', lambda p: (p.fundo('a'), p.faixa(.0, .16, 'b'))); o.pinta('manga', lambda p: (p.fundo('a'), p.faixa(.84, 1, 'c'))); o.pinta('perna', lambda p: (p.fundo('#3b3230'), p.traco([(.25, .02), (.25, .98)], 'b', 4), p.traco([(.75, .02), (.75, .98)], 'b', 4))); o.pinta('pe', lambda p: p.fundo('#4a3327')); o.pinta('rosto', lambda p: p.fundo('a'))
vigia2 = roupa('vigia-conjunto', '#5f6880 #372e5c #46d9ee #b7c2d6', chapeu='vigia', camisa='vigia', baixo='vigia', pes='vigia', luvas='vigia', pinta=pinta_v2)
serra = roupa('serra', '#aeb6c0 #6a4531 #7d8794 #4c5564', chapeu='serra', camisa='serra', baixo='serra', luvas='serra', pinta=pinta_s)
def pinta_e(o):
    tr = lambda p, y, c, n=8, h=.035: [p.traco([(i/48, y+k*h*np.sin(i/48*np.pi*n)) for i in range(49)], c, 3) for k in (-1, 1)]                                                          # dois fios trancados
    o.pinta('copa', lambda p: (p.fundo('a'), tr(p, .84, 'd', 12), p.faixa(.93, 1, 'b'))); o.pinta('tronco', lambda p: (p.fundo('b'), [p.traco([(x, .05), (x, .95)], 'd', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), p.faixa(.90, 1, '#b4c3d8'))); o.pinta('faixa', lambda p: (p.fundo('a'), p.faixa(.0, .16, 'b'))); o.pinta('manga', lambda p: (p.fundo('a'), p.faixa(.84, 1, '#b4c3d8'))); o.pinta('perna', lambda p: (p.fundo('#22365e'), p.traco([(.25, .02), (.25, .98)], 'd', 4), p.traco([(.75, .02), (.75, .98)], 'd', 4))); o.pinta('pe', lambda p: p.fundo('#27406e')); o.pinta('rosto', lambda p: p.fundo('a'))
serra2 = roupa('serra-conjunto', '#aeb6c0 #6a4531 #7d8794 #4c5564', chapeu='serra', camisa='serra', baixo='serra', pes='serra', luvas='serra', pinta=pinta_s)
elo = roupa('elo', '#d3dce8 #27406e #5fe3f5 #3f7fe0', chapeu='elo', camisa='elo', baixo='elo', pes='elo', luvas='elo', pinta=pinta_e)
def pinta_r(o):
    es = lambda p, n, m, c='#9cc7d6', y0=0., y1=1.: [p.traco([((i+.5*(j % 2)+.5+.5*np.cos(x))/n, y0+(y1-y0)*(j+.15+.85*np.sin(x))/m) for x in np.linspace(0, np.pi, 9)], c, 3) for j in range(m) for i in range(-1, n)]      # escamas
    o.pinta('copa', lambda p: (p.fundo('a'), es(p, 18, 7), p.faixa(.93, 1, 'd'))); o.pinta('tronco', lambda p: (p.fundo('b'), [p.traco([(x, .05), (x, .95)], '#3f8ba0', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), es(p, 12, 7))); o.pinta('faixa', lambda p: (p.fundo('a'), es(p, 5, 5))); o.pinta('manga', lambda p: (p.fundo('a'), es(p, 10, 3))); o.pinta('perna', lambda p: (p.fundo('#1a4c60'), p.traco([(.25, .02), (.25, .98)], 'd', 4), p.traco([(.75, .02), (.75, .98)], 'd', 4))); o.pinta('pe', lambda p: p.fundo('#1f5f74')); o.pinta('rosto', lambda p: (p.fundo('a'), es(p, 5, 4)))
def pinta_l(o): o.pinta('copa', lambda p: (p.fundo('a'), [p.traco([(i/12+.02*np.sin(y*5+i), y) for y in np.linspace(.05, .88, 9)], ('#b79cf0', '#6f4fb8')[i % 2], 4) for i in range(12)], p.faixa(.92, 1, 'b')))
recife = roupa('recife', '#eef6f8 #1f5f74 #f6c3cf #f0786e', chapeu='recife', camisa='recife', baixo='recife', pes='recife', luvas='recife', pinta=pinta_r)
lua = roupa('lua', '#8f70d6 #3d2c72 #c9b8ff #dfe6f4', chapeu='lua', pinta=pinta_l)
def pinta_l2(o):
    pinta_l(o); se = lambda p, n, y1=.94: [p.traco([(i/n+.02*np.sin(y*5+i), y) for y in np.linspace(.03, y1, 9)], ('#b79cf0', '#6f4fb8')[i % 2], 4) for i in range(n)]; lu_ = lambda p, n, y: [p.traco([((i+.5)/n+.016*np.cos(x), y+.030*np.sin(x)) for x in np.linspace(-.35, np.pi+.35, 9)], 'd', 4) for i in range(n)]
    o.pinta('tronco', lambda p: (p.fundo('b'), [p.traco([(x, .05), (x, .95)], '#6f5bc0', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), se(p, 14))); o.pinta('faixa', lambda p: (p.fundo('a'), se(p, 6), p.faixa(0, .14, 'b'))); o.pinta('manga', lambda p: (p.fundo('a'), se(p, 10, .78), p.faixa(.84, 1, 'c'))); o.pinta('perna', lambda p: (p.fundo('#352665'), p.traco([(.25, .02), (.25, .98)], 'c', 4), p.traco([(.75, .02), (.75, .98)], 'c', 4))); o.pinta('pe', lambda p: p.fundo('#3d2c72')); o.pinta('rosto', lambda p: p.fundo('d'))
lua2 = roupa('lua-conjunto', '#8f70d6 #3d2c72 #c9b8ff #dfe6f4', chapeu='lua', camisa='lua', baixo='lua', pes='lua', luvas='lua', pinta=pinta_l2)
def pinta_x(o): o.pinta('copa', lambda p: p.fundo('a')); o.pinta('tronco', lambda p: p.fundo('a')); o.pinta('manga', lambda p: (p.fundo('b'), [p.traco([(x, .10), (x+.02, .5), (x, .84)], '#96203f', 4) for x in np.arange(.06, 1, .16)], p.faixa(.86, 1, 'd')))
corsario = roupa('corsario', f'#4a2e4c #b3234a #8e1734 {OUR_}', chapeu='corsario', camisa='corsario', costas='corsario', pinta=pinta_x)
def pinta_x2(o): pinta_x(o); o.pinta('perna', lambda p: (p.fundo('a'), [p.traco([(x, .02), (x, .98)], '#6b4a70', 4) for x in (.25, .75)])); o.pinta('pe', lambda p: p.fundo('a'))
corsario2 = roupa('corsario-conjunto', f'#4a2e4c #b3234a #8e1734 {OUR_}', chapeu='corsario', camisa='corsario', costas='corsario', baixo='corsario', pes='corsario', luvas='corsario', pinta=pinta_x2)
def pinta_g(o):
    ch = lambda p, y: [p.traco([(i/24, yy+(.05 if i % 2 else 0)) for i in range(25)], 'd', 4) for yy in (y,)]
    o.pinta('copa', lambda p: (p.fundo('a'), p.faixa(.92, 1, 'c'))); o.pinta('tronco', lambda p: (p.fundo('b'), [p.traco([(x, .05), (x, .95)], 'c', 4) for x in (.25, .75)])); o.pinta('saia', lambda p: (p.fundo('a'), p.faixa(.88, 1, 'c'))); o.pinta('faixa', lambda p: (p.fundo('a'), p.faixa(.0, .14, 'c'))); o.pinta('manga', lambda p: (p.fundo('a'), p.faixa(.84, 1, 'c')))
guarda = roupa('guarda', f'#c02a3c #33304a #7a1428 {OUR_}', chapeu='imperial', camisa='imperial', luvas='imperial', pinta=pinta_g)
def pinta_g2(o):
    pinta_g(o); o.pinta('perna', lambda p: (p.fundo('b'), p.traco([(.25, .02), (.25, .98)], 'd', 4), p.traco([(.75, .02), (.75, .98)], 'd', 4))); o.pinta('pe', lambda p: p.fundo('b')); o.pinta('rosto', lambda p: (p.fundo('a'), [p.traco([(.08, y-.20), (.5, y), (.92, y-.20)], 'd', 10) for y in (.66,)]))
guarda2 = roupa('guarda-conjunto', f'#c02a3c #33304a #7a1428 {OUR_}', chapeu='imperial', camisa='imperial', luvas='imperial', baixo='imperial', pes='imperial', pinta=pinta_g2)
def pinta_ve(o):
    fa = lambda p, n, c=('#5f4f96', '#4a3d78'), y1=1.: [p.traco([((i+.1*(j % 2))/n, y1*j/3), ((i+.62-.25*(j % 2))/n, y1*(j+1)/3)], c[(i+j) % 2], 4) for i in range(n) for j in range(3)]      # lascas do vidro
    se = lambda p, n, c: [p.traco([(i/n+.012*np.sin(y*6+i), y) for y in np.linspace(.03, .97, 9)], c, 4) for i in range(n)]                                                                # dobras da seda
    o.pinta('copa', lambda p: (p.fundo('a'), fa(p, 9), p.faixa(.93, 1, 'c'))); o.pinta('tronco', lambda p: (p.fundo('b'), se(p, 8, '#8f86c6'))); o.pinta('saia', lambda p: (p.fundo('a'), fa(p, 7))); o.pinta('faixa', lambda p: (p.fundo('a'), fa(p, 3))); o.pinta('manga', lambda p: (p.fundo('a'), fa(p, 5))); o.pinta('perna', lambda p: (p.fundo('b'), se(p, 6, '#8f86c6')))
veu = roupa('veu', '#2c2449 #b3abe0 #a463ff #e4e8f8', chapeu='veu', camisa='veu', baixo='veu', luvas='veu', pinta=pinta_ve)
def pinta_ve2(o): pinta_ve(o); o.pinta('pe', lambda p: p.fundo('#3a3068')); o.pinta('rosto', lambda p: (p.fundo('a'), [p.traco([(x, .05), (x+.12, .5), (x-.05, .95)], '#5f4f96', 6) for x in (.25, .6)], p.faixa(.90, 1, 'c')))
veu2 = roupa('veu-conjunto', '#2c2449 #b3abe0 #a463ff #e4e8f8', chapeu='veu', camisa='veu', baixo='veu', luvas='veu', pes='veu', pinta=pinta_ve2)
def pinta_k(o):
    fa = lambda p, n: [p.traco([((i+.5*(j % 2))/n, j/4), ((i+.5+.5*(j % 2))/n, (j+1)/4)], ('#a9b8de', '#f3f7ff')[(i+j) % 2], 4) for i in range(n) for j in range(4)]; es = lambda p, L, c='#dfeaff': [(p.traco([(x-.018, y), (x+.018, y)], c, 3), p.traco([(x, y-.03), (x, y+.03)], c, 3)) for x, y in L]      # facetas e estrelinhas
    o.pinta('copa', lambda p: (p.fundo('a'), fa(p, 10), p.faixa(.93, 1, 'b'))); o.pinta('tronco', lambda p: (p.fundo('b'), es(p, [(x, y) for i, x in enumerate(np.arange(.06, 1, .11)) for y in ((.22, .62), (.42, .84))[i % 2]]))); o.pinta('saia', lambda p: (p.fundo('a'), fa(p, 8))); o.pinta('faixa', lambda p: (p.fundo('a'), fa(p, 3))); o.pinta('manga', lambda p: (p.fundo('a'), fa(p, 6), p.faixa(.86, 1, 'b')))
    o.pinta('perna', lambda p: (p.fundo('b'), es(p, [(x, y) for i, x in enumerate(np.arange(.08, 1, .17)) for y in ((.34, .60), (.46, .74))[i % 2]]), p.traco([(.25, .02), (.25, .98)], 'd', 4), p.traco([(.75, .02), (.75, .98)], 'd', 4))); o.pinta('pe', lambda p: p.fundo('b')); o.pinta('rosto', lambda p: (p.fundo('a'), [p.traco([(.5, .95), (x, .05)], ('#a9b8de', '#f3f7ff')[i % 2], 6) for i, x in enumerate((.05, .35, .65, .95))], p.faixa(.90, 1, 'd')))
kronasta = roupa('kronasta', f'#cfd9f0 #2a3978 #3f9bff {OUR_}', chapeu='kronasta', camisa='kronasta', baixo='kronasta', luvas='kronasta', pes='kronasta', pinta=pinta_k)
CONJ = dict(cadete=cadete, margem=margem); CONJ.update({'margem-conjunto': margem2, 'patrulha': patrulha, 'patrulha-conjunto': patrulha2, 'vigia': vigia, 'vigia-conjunto': vigia2, 'serra': serra, 'serra-conjunto': serra2, 'elo': elo, 'recife': recife, 'lua': lua, 'lua-conjunto': lua2, 'corsario': corsario, 'corsario-conjunto': corsario2, 'guarda': guarda, 'guarda-conjunto': guarda2, 'veu': veu, 'veu-conjunto': veu2, 'kronasta': kronasta}); LOTE = {1: ('cadete', 'margem'), 2: ('margem-conjunto', 'patrulha'), 3: ('patrulha-conjunto', 'vigia'), 4: ('vigia-conjunto', 'serra'), 5: ('serra-conjunto', 'elo'), 6: ('recife', 'lua'), 7: ('lua-conjunto', 'corsario'), 8: ('corsario-conjunto', 'guarda'), 9: ('guarda-conjunto', 'veu'), 10: ('veu-conjunto', 'kronasta')}; EXTRA = dict(v278=('capa', 'costas'))      # parte que sai, em arquivo proprio
ITENS = dict(v007=('Capuz do Cadete', 1, cadete, 'chapeu'), v015=('Gibão do Cadete', 2, cadete, 'camisa'), v023=('Luvas do Cadete', 3, cadete, 'luvas'), v031=('Calças do Cadete', 4, cadete, 'baixo'), v039=('Botas do Cadete', 5, cadete, 'pes'), v040=('Elmo da Margem', 5, margem, 'chapeu'),
    v047=('Peitoral da Margem', 6, margem2, 'camisa'), v055=('Manoplas da Margem', 7, margem2, 'luvas'), v063=('Calças da Margem', 8, margem2, 'baixo'), v071=('Botas da Margem', 9, margem2, 'pes'), v078=('Elmo da Patrulha', 10, patrulha, 'chapeu'), v079=('Peitoral da Patrulha', 10, patrulha, 'camisa'),
    v086=('Manoplas da Patrulha', 11, patrulha2, 'luvas'), v093=('Calças da Patrulha', 12, patrulha2, 'baixo'), v101=('Botas da Patrulha', 13, patrulha2, 'pes'), v109=('Elmo do Vigia', 14, vigia, 'chapeu'), v118=('Peitoral do Vigia', 15, vigia, 'camisa'), v119=('Manoplas do Vigia', 15, vigia, 'luvas'),
    v125=('Calças do Vigia', 16, vigia2, 'baixo'), v134=('Botas do Vigia', 17, vigia2, 'pes'), v142=('Elmo da Serra', 18, serra, 'chapeu'), v150=('Peitoral da Serra', 19, serra, 'camisa'), v158=('Manoplas da Serra', 20, serra, 'luvas'), v159=('Calças da Serra', 20, serra, 'baixo'),
    v166=('Botas da Serra', 21, serra2, 'pes'), v174=('Elmo do Elo', 22, elo, 'chapeu'), v182=('Peitoral do Elo', 23, elo, 'camisa'), v190=('Manoplas do Elo', 24, elo, 'luvas'), v198=('Calças do Elo', 25, elo, 'baixo'), v199=('Botas do Elo', 25, elo, 'pes'),
    v206=('Elmo do Recife', 26, recife, 'chapeu'), v213=('Peitoral do Recife', 27, recife, 'camisa'), v221=('Manoplas do Recife', 28, recife, 'luvas'), v229=('Calças do Recife', 29, recife, 'baixo'), v237=('Botas do Recife', 30, recife, 'pes'), v238=('Elmo da Lua', 30, lua, 'chapeu'),
    v245=('Peitoral da Lua', 31, lua2, 'camisa'), v253=('Manoplas da Lua', 32, lua2, 'luvas'), v261=('Calças da Lua', 33, lua2, 'baixo'), v269=('Botas da Lua', 34, lua2, 'pes'), v277=('Elmo do Corsário Carmesim', 35, corsario, 'chapeu'), v278=('Casaca do Corsário Carmesim', 35, corsario, 'camisa'),
    v285=('Punhos do Corsário Carmesim', 36, corsario2, 'luvas'), v293=('Calças do Corsário Carmesim', 37, corsario2, 'baixo'), v301=('Grevas do Corsário Carmesim', 38, corsario2, 'pes'), v309=('Elmo da Guarda Imperial', 39, guarda, 'chapeu'), v317=('Peitoral da Guarda Imperial', 40, guarda, 'camisa'), v318=('Manoplas da Guarda Imperial', 40, guarda, 'luvas'),
    v325=('Calças da Guarda Imperial', 41, guarda2, 'baixo'), v333=('Botas da Guarda Imperial', 42, guarda2, 'pes'), v341=('Elmo do Véu', 43, veu, 'chapeu'), v349=('Peitoral do Véu', 44, veu, 'camisa'), v357=('Manoplas do Véu', 45, veu, 'luvas'), v358=('Calças do Véu', 45, veu, 'baixo'),
    v365=('Botas do Véu', 46, veu2, 'pes'), v374=('Elmo de Kronasta', 47, kronasta, 'chapeu'), v382=('Peitoral de Kronasta', 48, kronasta, 'camisa'), v390=('Manoplas de Kronasta', 49, kronasta, 'luvas'), v398=('Calças de Kronasta', 50, kronasta, 'baixo'), v399=('Botas de Kronasta', 50, kronasta, 'pes'))
def une(a, b):
    n = len(a['V']); return {k: (np.concatenate([v, b[k]+n]) if k == 'T' else v+b[k] if k == 'W' else np.concatenate([v, b[k]]) if isinstance(v, np.ndarray) and k in ('V', 'N', 'TU', 'C', 'TP', 'TM') else v) for k, v in a.items()}
PERTO = dict(chapeu=(820, .62), camisa=(560, .44), luvas=(455, .60), baixo=(330, .44), pes=(120, .86)); ONDE = dict(chapeu='cabeça', camisa='tronco', luvas='mãos e antebraços', baixo='quadril e pernas', pes='pés e canelas')
def corpo(a):
    n, grava, so = a; M = corpo_de(n); T = tempfile.mkdtemp(); V.AQ = T; r = {}
    sp = iu.spec_from_file_location('previa_v', f'{UN}/armaduras/previa.py'); pv = iu.module_from_spec(sp); sp.loader.exec_module(pv)
    for nome, f in CONJ.items():
        if nome != so: continue
        s = f(M); s.monta(); m0 = cabelo_(s, pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb'))); m1 = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); r[nome] = prova_(s, (0, 30, 150), 330, 620); grava and grava_(s)
        for k, (ti, nv, g, q) in ITENS.items():
            if g is not f: continue
            pc = s.parte(q); ex = EXTRA.get(k); pc = une(pc, s.parte(ex[1])) if ex else pc; cy, e = (440, .31) if ex else PERTO[q]; m = m0 if q == 'chapeu' else m1; c = np.array([(.5, .5, .5)]); J, tex = pv.junta(m, [dict(pc, tex=s.m['tex'])], set(V.SOME[q])); L = 300; cor_ = [raster.render(J, tex, x, 0, cy, e, L, L, contorno=1.2, fundo=(223, 230, 239)) for x in (0, 40, 90, 180, -90, -40)]; q_ = np.linspace(-1, 1, 256); g3 = np.broadcast_to(np.choose(np.digitize(q_, (-.25, .25, .75)), (118, 158, 190, 216))[None, :, None], (8, 256, 3)).astype(np.uint8); cinza = [g3]*len(tex); w_ = (J['N']@un(np.array([-.42, -.5, .76])))[J['T']]; tu = np.stack([(w_*.5+.5)*.99+.003, 0*w_+.5], -1)
            arg = [raster.render(dict(J, TU=tu), cinza, x, 0, cy, e, L, L, contorno=1.2, fundo=(223, 230, 239)) for x in (0, 40, 90, 180, -90, -40)]; r[k] = (np.concatenate(cor_, 1), np.concatenate(arg, 1), raster.render(J, tex, 25, 0, s.sola/2+15, 300/(s.sola+150), 200, 300, contorno=1.2, fundo=(223, 230, 239)), int(len(pc['T'])))
            if n == 'masculino':
                if q == 'luvas': kx = pc['V'][pc['T']].mean(1)[:, 0] > 0; pc = dict(pc, T=pc['T'][kx], TU=pc['TU'][kx])      # na miniatura, uma luva so
                u = np.unique(pc['T']); P = pc['V'][u]; z = (P[:, 2].max()+P[:, 2].min())/2; me = max(np.ptp(P[:, 2]), np.ptp(P[:, 0])*1.05, np.ptp(P[:, 1]))*1.16; K_ = 512/me; i0 = [raster.render(dict(pc, V=pc['V']-[P[:, 0].mean()*(q == 'luvas'), P[:, 1].mean()*(q == 'luvas'), 0], TM=np.zeros(len(pc['T']), int), CORM=J['CORM']), [s.m['tex']], 25, 0, z, K_, 512, 512, contorno=3, fundo=b).astype(int) for b in ((255, 0, 255), (0, 255, 0))]; al = 255-np.abs(i0[0]-i0[1]).max(2); rg = np.where(al[..., None] > 0, (i0[0]-np.array([255, 0, 255])*(1-al[..., None]/255))/np.maximum(al[..., None]/255, .004), 0); r[k+'i'] = np.dstack([rg.clip(0, 255), al]).astype(np.uint8)
            if grava: a_ = f'{T}/saida/roupa/{nome}/{n}/{q}.glb'; b_ = f'{OF}/vigilia/vigilia_{k}{"" if n == "masculino" else "_"+n}.glb'; shutil.copyfile(a_, b_); ex and shutil.copyfile(a_.replace(f'/{q}.glb', f'/{ex[1]}.glb'), b_.replace(f'_{k}', f'_{k}_{ex[0]}'))
    shutil.rmtree(T, ignore_errors=True); return n, r
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor; A = sys.argv[1:]; cs = [c for c in CORPOS if c in A] or list(CORPOS); gr = 'foto' not in A; lt = next((int(x[4:]) for x in A if x.startswith('lote')), 1); CJ = LOTE[lt]
    with ProcessPoolExecutor(6) as ex:
        R_ = {c: {} for c in cs}
        for c, r in ex.map(corpo, [(c, gr, w) for c in cs for w in CJ]): R_[c].update(r)
    Image.fromarray(np.concatenate([np.concatenate([R_[c][CJ[0]], R_[c][CJ[1]] if lt >= 2 else R_[c][CJ[1]][:, 330:660]], 1) for c in cs], 0)).save(f'{OF}/_prova/vigilia_roupa{"" if lt == 1 else lt}.jpg', quality=90); os.makedirs(f'{OF}/vigilia', exist_ok=True)
    for k, (ti, nv, g, q) in ITENS.items():
        if g not in [CONJ[w] for w in CJ]: continue
        c0 = cs[0]; a, b, _, _ = R_[c0][k]; im = Image.new('RGB', (a.shape[1], a.shape[0]*2+330), '#dfe6ef'); im.paste(Image.fromarray(a), (0, 0)); im.paste(Image.fromarray(b), (0, a.shape[0])); [im.paste(Image.fromarray(R_[c][k][2]), (i*210+10, a.shape[0]*2+15)) for i, c in enumerate(cs)]; d = ImageDraw.Draw(im); d.rectangle((660, a.shape[0]*2, im.width, im.height), fill='#101c38')
        if c0 == 'masculino':
            ic = Image.fromarray(R_[c0][k+'i'], 'RGBA'); ic.save(f'{OF}/vigilia/vigilia_{k}.png', optimize=True); x = 720
            for t in (64, 128): j = ic.resize((t, t), Image.LANCZOS); im.paste(j, (x, a.shape[0]*2+100), j); x += t+80
        im.save(f'{OF}/vigilia/vigilia_{k}_vistas.jpg', quality=92); tri = {c: R_[c][k][3] for c in cs}; print(k, ti, tri)
        if gr and len(cs) == 3: import_ = __import__('vigilia_fichas'); json.dump(import_.completa(k, dict(id=k.upper(), nome=ti, nivel=nv, grupo='Proteção', origem='esqueleto do personagem', encaixe=ONDE[q], arquivo={c: f'vigilia_{k}{"" if c == "masculino" else "_"+c}.glb' for c in CORPOS}, editavel=f'vigilia_{k}.blend', **(dict(capa_destacavel={c: f'vigilia_{k}_capa{"" if c == "masculino" else "_"+c}.glb' for c in CORPOS}) if k in EXTRA else {}), triangulos=tri, esconde_do_corpo=V.ESC[q], esqueleto='o mesmo do personagem, pesos já postos', colisor='nenhum: usa o do personagem', falta='ver em movimento dentro do jogo')), open(f'{OF}/vigilia/vigilia_{k}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
