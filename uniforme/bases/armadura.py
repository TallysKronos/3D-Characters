"""Base das armaduras: as cinco peças lisas nos três corpos, com uma folha só para o conjunto inteiro.
 armadura('nome', '#a #b #c #d', ombro='redondo', saia='abas', capa=False, pinta=f, enfeita=f)(M)   a = placas, b = tecido, c = detalhe, d = metal das beiras
 enfeita(o): o.em('ombro', lambda q: q.chifre((0, 0, 0), (-1, 0, .6), .14, .02))   em metros, a partir do encaixe; o que tem dois lados ja sai espelhado
 python armadura.py [nome ...] [corpo=masculino]   -> saida/armadura/<nome>/<corpo>/<peca>.glb e _prova/armaduras_<corpo>.jpg"""
import rapido                                            # antes de tudo
from kit import *
import json, pickle, types, importlib.util as iu, time
from forja import Molde, casca, infla, cabelo_sob, CABELO
from brasalvor import malha_tronco, w_saia, fora_de
from placas import w_ombro
K = vrm.K; PECAS = ('capacete', 'peitoral', 'calca', 'luvas', 'botas'); G_ = np.radians
ENCAIXES = dict(testa='meio da testa', topo='alto da cabeça', lado='lado da cabeça (2)', nuca='atrás da cabeça', peito='meio do peito', costas='entre os ombros', ombro='alto do ombro (2)', cinto='frente do cinto', quadril='lado do quadril (2)', rabo='atrás do cinto', joelho='joelho (2)', pulso='lado de fora do pulso (2)', canela='lado de fora da canela (2)', pe='peito do pé (2)')
troca = lambda o: o.replace('Right', '@').replace('Left', 'Right').replace('@', 'Left')
class Armadura(Base):
    AREAS = dict(tronco=(20, 20, 480, 200, 'TECIDO DO TRONCO', 'dá a volta|frente no meio'), couraca=(20, 235, 480, 250, 'COURAÇA', 'dá a volta: frente no meio,|costas nas pontas'), manga=(515, 20, 235, 200, 'MANGA', 'em cima: ombro|meio: lado de fora'), ombreira=(765, 20, 239, 200, 'OMBREIRA', 'em cima: alto|meio: lado de fora'), casco=(515, 235, 489, 250, 'CAPACETE', 'dá a volta: testa no meio,|nuca nas pontas'), bacia=(20, 500, 240, 110, 'QUADRIL', 'dá a volta'), aba=(20, 625, 240, 150, 'ABA DA SAIA', 'igual nas quatro'), joelheira=(20, 790, 240, 105, 'JOELHEIRA', ''),
                 perna=(275, 500, 225, 395, 'PERNA', 'em cima: coxa|meio: frente|as duas pernas'), bota=(515, 500, 235, 190, 'BOTA', 'meio: frente'), canela=(515, 705, 235, 190, 'CANELEIRA', 'meio: frente'), capa=(765, 500, 239, 250, 'CAPA', 'vista de trás'), pulso=(765, 765, 239, 130, 'BRAÇADEIRA', 'em cima: cotovelo|meio: lado de fora'))
    ESTICA = dict(tronco=.75, couraca=.74, casco=.9, perna=1.1, capa=2.1, aba=1.8, canela=.72, ombreira=.3, pulso=.73); LUZ, CORTE = un(np.array([-.42, -.14, .90])), -.27
    def __init__(s, M, nome, cores): super().__init__(nome, 'armadura', cores); s.M = M; s.qual = 'peitoral'; s.sola = M.D['sola']; s.E = {}
    def _(s, *a, **k): p = super()._(*a, **k); p['peca'] = s.qual; return p
    def veste(s, p, area=None, proj=None, cor=None, W=None):
        """peca do sistema antigo: fica a forma e o peso, e o lugar na folha passa a ser o do mapa"""
        U = None
        if area:
            uv = proj(p.V); U = []
            for f in p.F: q = uv[list(f)].copy(); q[:, 0] = np.where((np.ptp(q[:, 0]) > .5) & (q[:, 0] < .5), 1., q[:, 0]); U.append(q)
        return s._(p.V, p.F, U, area, cor, True, False, [dict(w) for w in (W or p.W)])
    def par(s, n0):                                       # espelha tudo o que entrou depois de n0
        for p in s.P[n0:]: s.P.append(dict(p, V=p['V']*[-1, 1, 1], T=p['T'][:, ::-1], U=p['U'][:, ::-1], W=[{troca(k): v for k, v in w.items()} for w in p['W']]))
    def volta_(s, f, angs, vs, area, W, e, e0=0., liso=True, beiras=(None, None), cor=None, vf=None):
        """casca que da a volta no corpo: f(angulo, v, afastamento); a beira dobra para dentro. beiras = (raio em cima, raio embaixo) do friso"""
        eu = e if callable(e) else (lambda a, v: e); A = np.array([[f(a, vs[0], e0) for a in angs]]+[[f(a, v, eu(a, v)) for a in angs] for v in vs]+[[f(a, vs[-1], e0) for a in angs]]); u = np.r_[angs, angs[0]+360]; u = (u-angs[0])/360; c = A.reshape(-1, 3).mean(0); n0 = len(s.P); q = s.grade(A, area, cor, u=u, v=np.r_[vs[0], vs, vs[-1]], fecha=True, liso=liso, volta=False); V, T = q['V'], q['T']; L = A[1:-1].mean(1); ln = V[T].mean(1); k = np.abs(ln[:, None, 2]-L[None, :, 2]).argmin(1); fo = np.einsum('ij,ij->i', np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]), ln-L[k]).sum() < 0
        if vf: q['U'][:, :, 1] = vf(V)[q['T']]                  # altura de verdade: o desenho nao entorta com o recorte
        if fo: q['T'], q['U'] = T[:, ::-1], q['U'][:, ::-1]
        q['W'] = W(V)
        for i, r in zip((1, -2), beiras):
            if r: t = s.tubo(A[i], r, 6, cor='d', volta=True, lado=(0, 0, 1)); t['W'] = W(t['V'])
        return q
    def em(s, onde, f):
        """prende pecas no encaixe, em metros"""
        p, W, qual, par = s.E[onde]; n0 = len(s.P); q0, s.qual = s.qual, qual; f(s); s.qual = q0
        for x in s.P[n0:]: x['V'] = x['V']/K+p; x['W'] = [dict(w) for w in W(x['V'])] if callable(W) else [dict(W) for _ in x['V']]
        par and s.par(n0); return s
    def parte(s, q):                                       # so uma das cinco pecas, no formato que o exportador espera
        m = s.m; k = np.isin(m['TP'], [i for i, p in enumerate(s.P) if p['peca'] == q]); T = m['T'][k]; u, inv = np.unique(T, return_inverse=True); return dict(V=m['V'][u], N=m['N'][u], T=inv.reshape(-1, 3), TU=m['TU'][k], W=[m['W'][i] for i in u], C=np.ones(len(u)), tex=m['tex'], TP=np.zeros(k.sum(), int), TM=np.zeros(k.sum(), int), nomes=[q], dens=dict(uniforme=1.))
def armadura(nome, cores, ombro='redondo', saia='abas', capa=False, elmo='liso', pinta=None, enfeita=None, peito='quilha', canela=True):
    def faz(M):
        s = Armadura(M, nome, cores); D = M.D; yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; g = M.g; lin = lambda V: s.sola-V[:, 2]; ym = M.yy(D['ym']); up = np.array([0, 0, 1.]); az = lambda x, y: np.degrees(np.arctan2(x, -y))
        # ---- peitoral
        pt = lambda V: np.stack([.5+az(V[:, 0], V[:, 1]-ym)/360, (lin(V)-yt)/(y1+18-yt)], 1); om, co, mp = [M.p(k) for k in ('RightUpperArm', 'RightLowerArm', 'RightHand')]; ei = un(mp-om)
        def pm(V): V = V*[1, 1, 1] if V[:, 0].mean() < 0 else V*[-1, 1, 1]; d = V-om; t = d@ei/np.linalg.norm(mp-om); r = d-np.outer(d@ei, ei); l = un(np.cross(ei, [0, 1., 0])); l = l if l[0] < 0 else -l; return np.stack([.5+np.degrees(np.arctan2(-r[:, 1], r@l))/360, t], 1)
        for p in malha_tronco(M): s.veste(p, *((None, None, 'noite') if p.nome == 'forro' else ('manga', pm) if p.nome.startswith('manga') else ('tronco', pt)))
        angs = np.arange(-180, 180, 12.); qk = lambda a: abs(a)/180; cima = lambda a: float(np.interp(abs(a), [0, 30, 52, 72, 108, 128, 150, 180], [.13, .08, .12, .44, .44, .12, .07, .07])); pe_ = lambda a: float(np.interp(abs(a), [0, 40, 90, 180], [1.05, .93, .90, .98])) if peito != 'curto' else float(np.interp(abs(a), [0, 40, 90, 180], [.62, .60, .62, .62]))
        ek = dict(quilha=lambda a, v: 5+6*np.exp(-(a/14)**2)*np.sin(np.pi*min(v*1.1, 1)), liso=lambda a, v: 5.5, curto=lambda a, v: 6., musculo=lambda a, v: 5+5*np.exp(-((abs(a)-28)/17)**2-((v-.28)/.2)**2))[peito]; fc = lambda a, v, e: M.tronco(yt+h*(cima(a)*(1-v)+pe_(a)*v), a, e); s.volta_(fc, angs, np.linspace(0, 1, 8), 'couraca', M.w_tronco, ek, .5, beiras=(3.4*g, 3.8*g), vf=lambda V: (lin(V)-yt-h*.07)/h)
        yc = yb+(y1-yb)*.5; s.volta_(lambda a, v, e: M.tronco(yb+(y1-yb)*v, a, e), angs, [0., .5, 1.], None, M.w_tronco, 4.5, 0., cor='c')
        nk = M.p('Neck'); gt = np.array([M.tronco(yt+3, a, -1)+(0, 0, 0) for a in angs]); tp = gt*[.80, .80, 1]+[0, nk[1]*.2, 11*g]; A = np.array([gt, gt*.4+tp*.6+[0, 0, 1], tp, tp*[.9, .9, 1]-[0, 0, 3]]); q = s.grade(A, None, 'b', fecha=True, volta=False); n_ = np.cross(q['V'][q['T'][:, 1]]-q['V'][q['T'][:, 0]], q['V'][q['T'][:, 2]]-q['V'][q['T'][:, 0]]); cc = q['V'][q['T']].mean(1); inv = (np.einsum('ij,ij->i', n_, cc*[1, 1, 0]) < 0)[:len(angs)*2].mean() > .5; q['T'], q['U'] = (q['T'][:, ::-1], q['U'][:, ::-1]) if inv else (q['T'], q['U']); q['W'] = [{'Chest': .82, 'Neck': .18}]*len(q['V']); t = s.tubo(tp, 3.2*g, 6, cor='d', volta=True, lado=(0, 0, 1)); t['W'] = [{'Chest': .82, 'Neck': .18}]*len(t['V'])
        WO = {'RightShoulder': .45, 'RightUpperArm': .55}; d = float(M.fm[4](0.)); nn = un(np.array([-.60, 0, .80])); de = np.array([-.80, 0, -.60]); fr = np.array([0, -1., 0]); c = om+de*{'robusto': 19}.get(M.n, 10)+nn*{'robusto': 24, 'feminino': 1}.get(M.n, 3); Ra, Rf, H = (45, d+22, 28) if M.n != 'robusto' else (64, d+25, 33); Ra -= 3*(M.n == 'feminino'); a_ = np.arange(-180, 180, 20.)
        if ombro:
            n0 = len(s.P); R = dict(redondo=(1., 1., 0), pontudo=(1.25, 1.05, .30), duplo=(1., 1., 0), quadrado=(1.1, 1.12, 0))[ombro]
            def cx(k, z, des=0., esc=1.): x = a_; b = 1+R[2]*np.exp(-(x/30)**2); w = (abs(np.cos(G_(x)))**4+abs(np.sin(G_(x)))**4)**-.25 if ombro == 'quadrado' else 1.; return c+(de*(np.cos(G_(x))*Ra*R[0]*b*w)[:, None]+fr*(np.sin(G_(x))*Rf*R[1]*w)[:, None])*k*esc+nn*(z-9*k*k*np.sin(G_(x))**2+R[2]*26*k**3*np.exp(-(x/34)**2))[:, None]+de*des
            for des, esc, z0, H_ in (((0, 1, 0, H), (15, 1.10, -11, H*.9)) if ombro == 'duplo' else ((0, 1, 0, H),)):
                A = np.array([cx(np.sin(G_(v)), z0+H_*np.cos(G_(v)), des, esc) for v in (3, 24, 44, 61, 77, 90)]+[cx(.90, z0-3, des, esc), cx(.6, z0+H_*.3, des, esc), cx(.05, z0+H_*.5, des, esc)]); q = s.grade(A, 'ombreira', fecha=True, liso=True, volta=True, v=np.r_[np.linspace(.02, 1, 6), 1, 1, 1]); q['W'] = [WO]*len(q['V']); t = s.tubo(cx(1., z0, des, esc), 5*g, 6, cor='d', volta=True, lado=nn); t['W'] = [WO]*len(t['V'])
            s.par(n0)
        if capa:
            ss = np.linspace(-1, 1, 13); vs = np.linspace(0, 1, 11); yf = s.sola-120; wx = lambda y: np.interp(y, [yt, yt+40, yb, y1+120, yf], [46, 66, 84, 118, 150])*(g*.75+.25); base = lambda y: M.yy(D['ym'])+float(M.tronco(min(y, yb), 180, 0)[1]-ym)
            def cp(a, v, e): y = yt+6+(yf-yt-6)*v; w = max(float(wx(y)), abs(float(M.tronco(min(y, yb), 90, 0)[0]))*(.80+.25*v)); return np.array([a*w, max(base(y), base(yt+h*.5))+10+72*v**1.05-20*abs(a)**2.4*(1-v*.3)+5*v*np.sin(a*np.pi*3.5)+e, M.zy(y-10*v*np.cos(a*np.pi*3.5)*v)])
            def wc(V): return [w_ for v, a, b in zip(V, M.w_tronco(V*[.4, 1, 1]), w_saia(M, V*[.22, 1, 1])) for k in [float(np.clip((s.sola-v[2]-yb)/60, 0, 1))] for w_ in [{o: a.get(o, 0)*(1-k)+b.get(o, 0)*k*.75+(o == 'Hips')*k*.25 for o in {*a, *b, 'Hips'}}]]
            for e, cor in ((1.6, None), (-1.6, 'c')): A = np.array([[cp(a, v, e) for a in ss] for v in vs]); q = s.grade(A, None if cor else 'capa', cor, liso=True, volta=False); nf = np.cross(q['V'][q['T'][:, 1]]-q['V'][q['T'][:, 0]], q['V'][q['T'][:, 2]]-q['V'][q['T'][:, 0]])[:, 1].sum(); q['T'], q['U'] = (q['T'][:, ::-1], q['U'][:, ::-1]) if (nf > 0) != (e > 0) else (q['T'], q['U']); q['W'] = wc(q['V'])
            n0 = len(s.P); t = s.torno([(-5, 7), (0, 10), (5, 7)], 8, (-46*g, base(yt+20)*.2+M.tronco(yt+14, -50, 6)[1], M.zy(yt+12)), (0, -1, 0), cor='d'); t['W'] = [{'Chest': 1.}]*len(t['V']); s.par(n0)
        # ---- capacete
        s.qual = 'capacete'; _, fe, th = casca(M, 'x'); vs = np.r_[.015, np.linspace(.12, 1, 11)]; cris = (lambda a, v: 8.5+(7*np.exp(-(a/9)**2)+7*np.exp(-((abs(a)-180)/9)**2))*(v < .97)) if elmo == 'vinco' else (lambda a, v: 8.5); A = np.array([[fe(a, v, cris(a, v)) for a in th] for v in vs]+[[fe(a, 1., 2.) for a in th], [fe(a, .8, 1.) for a in th]]); q = s.grade(A, 'casco', u=np.r_[.5+th/360, 1.], v=np.r_[vs, 1, 1], fecha=True, liso=True, volta=True); q['W'] = [{'Head': 1.}]*len(q['V']); t = s.tubo([fe(a, 1., 8.) for a in th], 4.2, 6, cor='d', volta=True, lado=(0, 0, 1)); t['W'] = [{'Head': 1.}]*len(t['V'])
        # ---- calca
        s.qual = 'calca'; bz = M.org['bacia'].V; s.veste(M.org['bacia'], 'bacia', lambda V: np.stack([.5+az(V[:, 0], V[:, 1]-bz[:, 1].mean())/360, (bz[:, 2].max()-V[:, 2])/np.ptp(bz[:, 2])], 1)); pv = M.org['perna'].V; zt, zb = pv[:, 2].max(), pv[:, 2].min()
        def pp(V, a=zt, b=zb): V = V if V[:, 0].mean() < 0 else V*[-1, 1, 1]; y = s.sola-V[:, 2]; o, i, f, t = [np.array([float(k(x)) for x in y]) for k in M.fp]; return np.stack([.5+az(V[:, 0]+(o+i)/2, V[:, 1]-np.array([M.yy(x) for x in (f+t)/2]))/360, (a-V[:, 2])/(a-b)], 1)
        s.veste(M.org['perna'], 'perna', pp); s.veste(M.org['perna_e'], 'perna', pp); jv = M.org['joelheira'].V; jm = jv.mean(0); n0 = len(s.P); jo = infla(M.org['joelheira'], 1.2, 'x'); s.veste(jo, 'joelheira', lambda V: np.stack([.5+(V[:, 0]-jm[0])/np.ptp(jv[:, 0])/1.3, (jv[:, 2].max()+5-V[:, 2])/(np.ptp(jv[:, 2])+10)], 1)); q = s.P[-1]; s.P.append(dict(q, T=q['T'][:, ::-1], U=q['U'][:, ::-1])); s.par(n0)
        W_ = lambda V: w_saia(M, V); cp_ = dict(abas=78, longa=130, curta=46).get(saia, 0)
        if saia:
            for a0, ab in ((0, 24), (180, 30), (78, 33), (-78, 33)):
                f = lambda u, v, e: M.tronco(y1-6, a0+(u-.5)*2*ab*(1+.12*v), e+5.5+(23+4*(a0 != 0))*v)-up*(cp_*v*(1-.16*abs(2*u-1)**2)); us, vs_ = np.linspace(0, 1, 7), np.linspace(0, 1, 6)
                for e, cor in ((2.2, None), (-1, 'noite')): A = np.array([[f(u, v, e) for u in us] for v in vs_]); q = s.grade(A, None if cor else 'aba', cor, liso=True, volta=False); nf = np.cross(q['V'][q['T'][:, 1]]-q['V'][q['T'][:, 0]], q['V'][q['T'][:, 2]]-q['V'][q['T'][:, 0]]).sum(0)@[np.sin(G_(a0)), -np.cos(G_(a0)), 0]; q['T'], q['U'] = (q['T'][:, ::-1], q['U'][:, ::-1]) if (nf < 0) != (e < 0) else (q['T'], q['U']); q['W'] = W_(q['V'])
                B = [f(u, v, .6) for u, v in [(0, v) for v in vs_]+[(u, 1) for u in us[1:]]+[(1, v) for v in vs_[::-1][1:]]]; t = s.tubo(B, 2.6, 5, cor='d'); t['W'] = W_(t['V'])
            s.volta_(lambda a, v, e: M.tronco(y1-9+13*v, a, e), angs, [0., .5, 1.], None, W_, 11., 5., cor='c')
        # ---- luvas
        s.qual = 'luvas'; n0 = len(s.P); s.veste(M.org['mao'], cor='b'); s.veste(M.org['punho'], cor='b'); s.volta_(lambda a, v, e: M.braco(.66+.33*v, a, e), np.arange(-180, 180, 30.), np.linspace(0, 1, 5), 'pulso', M.w_braco, lambda a, v: 7.5+5*(1-v)**2, 1., beiras=(3.2, 3.2)); s.par(n0)
        # ---- botas
        s.qual = 'botas'; n0 = len(s.P); bo = M.org['bota']; bt, bb = bo.V[:, 2].max(), bo.V[:, 2].min(); so = bo.V[bo.V[:, 2] > bt-30].mean(0); s.veste(bo, 'bota', lambda V: np.stack([.5+az(V[:, 0]-so[0], V[:, 1]-so[1])/360, (bt-V[:, 2])/(bt-bb)], 1)); s.veste(M.org['sola'], cor='noite')
        if canela: yj = s.sola-jv[:, 2].min(); ya, yd = yj-4, s.sola-M.p('RightFoot')[2]-38; s.volta_(lambda a, v, e: M.perna(ya+(yd-ya)*v, a, e), np.arange(-180, 180, 24.), np.linspace(0, 1, 6), 'canela', M.w_perna, lambda a, v: 8+5*np.exp(-(a/26)**2)*(1-v*.5)+3*(1-v), 2., beiras=(3.4, 3.4))
        pf, pd = M.p('RightFoot'), M.p('RightToes'); s.par(n0)
        # ---- encaixes: lugar, peso, peca, tem par
        cb = {'Head': 1.}; lb = lambda a, v, e=8.5: fe(a, v, e); tr = lambda y, a, e: M.tronco(y, a, e)
        s.E = dict(testa=(lb(0, .80), cb, 'capacete', 0), topo=(lb(0, .015), cb, 'capacete', 0), lado=(lb(-88, .48), cb, 'capacete', 1), nuca=(lb(180, .72), cb, 'capacete', 0), peito=(tr(yt+h*.36, 0, 12), {'Chest': 1.}, 'peitoral', 0), costas=(tr(yt+h*.25, 180, 7), {'Chest': 1.}, 'peitoral', 0), ombro=(c+nn*H+de*Ra*.25, WO, 'peitoral', 1), cinto=(tr(y1-2, 0, 15 if saia else 8), {'Hips': 1.}, 'calca' if saia else 'peitoral', 0), quadril=(tr(y1, -88, 14), {'Hips': 1.}, 'calca', 1), rabo=(tr(y1, 180, 14), {'Hips': 1.}, 'calca', 0), joelho=(jm+[0, -14*g, 0], {'RightLowerLeg': .5, 'RightUpperLeg': .5}, 'calca', 1), pulso=(M.braco(.74, 0, 11), {'RightLowerArm': 1.}, 'luvas', 1), canela=(M.perna(s.sola-jv[:, 2].min()+26, 270, 10), {'RightLowerLeg': 1.}, 'botas', 1), pe=(pf*.45+pd*.55+[0, 0, 22], {'RightFoot': 1.}, 'botas', 1))
        for k, c_ in dict(tronco='b', couraca='a', manga='b', ombreira='a', casco='a', bacia='b', aba='a', joelheira='a', perna='b', bota='b', canela='a', capa='c', pulso='a').items(): s.pinta(k, lambda q: q.fundo(c_))
        pinta and pinta(s); enfeita and enfeita(s); return s
    faz.nome = nome; return faz
# ---- gravar, com o exportador que ja existe
def exporta(o, M):
    sp = iu.spec_from_file_location('exp_arm_b', f'{UN}/armaduras/exporta.py'); X = iu.module_from_spec(sp); sp.loader.exec_module(X); X.MOLDES[M.n] = M; X.AQ = f'{AQ}'; im = io.BytesIO(); Image.fromarray(o.m['tex']).quantize(255, dither=0).save(im, 'PNG', optimize=True); png0 = X.png; X.png = lambda a: im.getvalue() if a is o.m['tex'] else png0(a)
    X.forja = lambda q, *a, **k: o.parte(q); S = types.SimpleNamespace(PECAS={q: (lambda M, P, q=q: q) for q in PECAS}, Pinta=lambda M: None, cabelo=lambda M, m: cab(M, m)); sys.modules['materiais'] = types.SimpleNamespace(set_=lambda *a: S)
    for q in PECAS: X.peca('armadura/'+o.nome, M.n, q)
def cab(M, m): r = cabelo_sob(M, m); return r if isinstance(r, tuple) else (r, m['W'])
def prova(o, M, ang=(25, 155), so=PECAS, W=330, H=640):
    sp = iu.spec_from_file_location('previa_arm', f'{UN}/armaduras/previa.py'); pv = iu.module_from_spec(sp); sp.loader.exec_module(pv); junta, ESCONDE = pv.junta, pv.ESCONDE
    m = pickle.load(open(f'{UN}/_dados/{M.n}.pkl', 'rb'))
    if 'capacete' in so: m['V'] = cab(M, m)[0]
    r, tex = junta(m, [dict(o.parte(q), tex=o.m['tex']) for q in so], {y for x in so for y in ESCONDE[x]}); return np.concatenate([raster.render(r, tex, a, 0, s_/2+15, H/(s_+150), W, H, contorno=1.2, fundo=(232, 236, 242)) for a in ang for s_ in [M.D['sola']]], 1)
def corpo_(a):
    n, nomes, grava, fat, de = a; t = time.time(); M = Molde(n); t1 = time.time(); R = __import__('receitas_'+de); o_ = []
    for f in R.todas()[fat[0]::fat[1]]:
        if nomes and f.nome not in nomes: continue
        o = f(M); o.monta(); o_.append((f.nome, prova(o, M), {q: int(sum(len(p['T']) for p in o.P if p['peca'] == q)) for q in PECAS})); grava and exporta(o, M)
    return n, o_, round(t1-t), round(time.time()-t1)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    A = sys.argv[1:]; cs = [a[6:] for a in A if a.startswith('corpo=')] or ['masculino', 'feminino', 'robusto']; no = [a for a in A if '=' not in a and a != 'rapido']; guia(Armadura, f'{AQ}/mapas/armadura.png', 'Armadura')
    de = next((a[3:] for a in A if a.startswith('de=')), 'armaduras'); P = 1 if no else 2; t0 = time.time()
    with ProcessPoolExecutor(6) as ex:
        R_ = list(ex.map(corpo_, [(c, no, 'rapido' not in A, (i, P), de) for c in cs for i in range(P)]))
        for j, n in enumerate(cs):
            r = R_[j*P:j*P+P]; L = [x[1][i] for i in range(max(len(x[1]) for x in r)) for x in r if i < len(x[1])]; t, u = r[0][2], max(x[3] for x in r)
            w, h = L[0][1].shape[1], L[0][1].shape[0]; co = min(3, len(L)); im = Image.new('RGB', (w*co, h*-(-len(L)//co)), '#e8ecf2'); d = ImageDraw.Draw(im)
            for i, (nm, f, tri) in enumerate(L): im.paste(Image.fromarray(f), (i % co*w, i//co*h)); d.text((i % co*w+w/2, i//co*h+h-4), nm, font=fonte(20), fill='#3b2140', anchor='mb')
            im.save(f'{AQ}/_prova/{de}_{n}.jpg', quality=91); print(n, 'corpo', t, 's, conjuntos', u, 's', L[0][2], 'total', round(time.time()-t0), 's')
