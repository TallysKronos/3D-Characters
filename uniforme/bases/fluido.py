"""A versao final dos efeitos: as mesmas formas de efeito.py, lisas e em movimento. Aqui sai a malha; a borda que rasga e o miolo que corre sao do sombreador, em godot/efeito.gdshader.
 python fluido.py            grava tudo em saida/efeito: um .glb por forma, uma folha por elemento e efeitos.json
 python fluido.py video      grava tambem os videos de prova em _prova (precisa do Godot; GODOT=caminho do programa)
Uma malha serve para todos os elementos: o elemento e so a folha de pintura e o jeito de mexer (receitas_efeito.py)."""
from efeito import *; import json
CHAVES = [0, .07, .16, .28, .42, .55, .70, .85, 1.]       # instantes guardados no .glb; entre eles o jogo mistura
TIPO = dict(borda=0, rastro=1, nuvem=2, centro=3, solido=4, favo=5, faisca=6, escuro=7, fundo=8, limite=9, risco=10)
class Fluido(Golpe):
    """guarda as pecas com mais pontos e sem quina. Por ponto: lugar, rumo, u e v, (atraso, medida) e (ponta de tras, ponta da frente, tipo, semente)"""
    def __init__(s, *a): super().__init__(*a); s.F = []
    def _poe(s, V, N, UV, T, tipo, atraso=0., medida=0., r=0., g=0.): k = len(s.F); n = len(V); s.F.append((np.asarray(V, float), np.asarray(N, float), np.asarray(UV, float), np.asarray(T, int), np.broadcast_to([atraso, 0.], (n, 2))+np.c_[np.zeros(n), np.broadcast_to(medida, n)], np.broadcast_to([r, g, TIPO[tipo]/16, (k*.618+.11) % 1], (n, 4))))
    def _malha(s, A, N, u, v, *a, **k):
        m, n = A.shape[:2]; i = np.arange((m-1)*n).reshape(m-1, n)[:, :-1].ravel(); s._poe(A.reshape(-1, 3), N.reshape(-1, 3), np.stack(np.broadcast_arrays(np.asarray(u)[None], np.asarray(v)[:, None]), -1).reshape(-1, 2), np.r_[np.c_[i, i+n, i+n+1], np.c_[i, i+n+1, i+1]], *a, **k)
    def lingua(s, f, N, w, atraso=0., m=9, perfil=(.03, .6, 1, .7, .02), nucleo=.5, esp=.22, area='borda', meio='centro', janela=True):
        M = 44 if m > 20 else 30 if m > 8 else 20; x = np.linspace(0, 1, M); P = np.array([f(k) for k in x], float); D = un(np.gradient(P, axis=0)); n = np.array([N(k) for k in x], float); n = un(n-D*(n*D).sum(1)[:, None]); B = np.cross(D, n); W = w*1.35
        gota = len(perfil) > 3 and perfil[-2] > perfil[-3]; L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); alto = .16 if area == 'borda' else .5
        s._malha(np.stack([P-B*W, P+n*W*alto, P+B*W], 1), np.repeat(n[:, None], 3, 1), (0, .5, 1), x, area, atraso=atraso, medida=L/w, r=min(1., perfil[0]), g=(.75 if gota else min(.45, perfil[-1]))+0.)
    def _bola(s, r, p, achata, tipo, n=20, m=11, medida=None):
        a = np.linspace(0, np.pi, m); b = np.linspace(0, 2*np.pi, n+1); d = np.array([[(np.sin(i)*np.sin(j), -np.sin(i)*np.cos(j), np.cos(i)) for j in b] for i in a]); s._malha(np.asarray(p)+d*r*np.asarray(achata), d, np.linspace(0, 1, n+1), np.linspace(0, 1, m), tipo, medida=medida or .3)
    def massa(s, r, onde, achata=(1, 1, 1), area='copa', n=9, m=6, k=1, torto=.1, cor=None): s._bola(max(r, .004), onde, achata, 'centro' if area == 'centro' else 'escuro', 24, 13, .22)
    def nuvem(s, p, r, k, luz=None): s._bola(max(r, .004), p, (1, 1, 1), 'nuvem', medida=.40)
    def faisca(s, p, r, d=(0, 0, 1), area='faisca'): s._poe([p]*4, [un(np.asarray(d, float))]*4, [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2), (0, 2, 3)], 'faisca', medida=s.R0, r=0. if area == 'faisca' else 1.)
    def solta(s, L, r, longe=1.35, cai=0.):
        for i, p in enumerate(np.asarray(L, float)): q = lim(s.t*1.1-.05*(i % 4)); s._poe([p*mix(.35, longe, 1-(1-q)**2.2)-[0, 0, cai*q*q]]*4, [un(p+1e-3)]*4, [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2), (0, 2, 3)], 'faisca', atraso=.05*(i % 4), medida=r*(.8+.6*((i*.618) % 1)))
    R0 = .07
    def espinho(s, p, d, h, r, torce=0.):
        """ponta arredondada que nasce um pouco curva"""
        d = un(np.asarray(d, float)); l = un(np.cross(d, [.13, 1, .2])); k = np.cross(d, l); z = np.linspace(0, 1, 9); e = np.interp(z, [0, .10, .22, .45, .7, .9, 1], [.92, 1, .97, .70, .38, .12, .004]); a = np.linspace(0, 2*np.pi, 10); c = (l*.7+k*.3)*torce*h*.22; p = np.asarray(p, float); E = np.array([[l*np.cos(q)+k*np.sin(q) for q in a+torce*x] for x in z]); s._malha(p+d*h*z[:, None, None]+c*(z**2)[:, None, None]+E*r*e[:, None, None], E, a/(2*np.pi), z, 'solido', medida=r)
    def favo(s, p, n, r, e=.05, g0=0.):
        n = un(np.asarray(n, float)); l = un(np.cross(n, (0, 0, 1) if abs(n[2]) < .9 else (0, 1, 0))); k = np.cross(l, n); a = np.radians(np.arange(6)*60+(30 if abs(n[2]) < .9 and g0 else 0)+30); r = max(r, .004)*1.12; C = np.stack([np.cos(a), np.sin(a)], 1); s._poe(np.vstack([[p+n*r*.10], p+(l*C[:, :1]+k*C[:, 1:])*r]), np.tile(n, (7, 1)), np.vstack([[(.5, .5)], .5+C*.5]), [(0, i+1, (i+1) % 6+1) for i in range(6)], 'favo', r=(30 if abs(n[2]) < .9 and g0 else 0)/90)
def assa(forma):
    """junta as pecas de uma forma em todos os instantes"""
    Q = [golpe(forma, LISA, forma, fase=float(t), classe=Fluido).F for t in CHAVES]; b = np.cumsum([0]+[len(x[0]) for x in Q[0]]); j = lambda k, q=Q[0]: np.concatenate([x[k] for x in q]); T = np.concatenate([x[3]+o for x, o in zip(Q[0], b)]); return dict(V=[j(0, q) for q in Q], N=j(1), U=j(2), T=T, M=j(4), C=j(5))
def assa_aviso(forma):
    """a marca no chao nao precisa de instantes: o sombreador enche. medida = em que ponto do enchimento cada lugar acende"""
    s = Fluido('x', 'golpe', LISA); s.t = .5; B = .045; S = np.linspace(0, 1, 2)
    def chapa(A, tipo, e0=0., e1=1., R=None, z=.006, **k):
        A = np.asarray(A, float); A = np.concatenate([A, np.full((*A.shape[:2], 1), z)], 2); A = A if R is None else A@R; m, n = A.shape[:2]; s._malha(A, np.tile((0, 0, 1.), (m, n, 1)), np.linspace(0, 1, n), np.linspace(0, 1, m), tipo, medida=np.repeat(np.linspace(e0, e1, m), n), **k); x = s.F[-1]; tipo == 'fundo' and x[2].__setitem__(slice(None), .5+x[0][:, :2]/2)
    setor = lambda r0, r1, g0, g1, n=97: [[polar(g, r)[:2] for g in np.linspace(g0, g1, n)] for r in (r0, r1)]; reto = lambda x0, x1, y0, y1: [[(x0, y0), (x1, y0)], [(x0, y1), (x1, y1)]]; Z = lambda x: (0, 0, 1)
    def risco(f, w): s.lingua(lambda x: np.r_[f(x)[:2], .03], Z, w, m=9, area='rastro', meio=None); x = s.F[-1]; x[0][:, 2] = .03; x[5].flags.writeable or s.F.__setitem__(-1, (*x[:5], np.c_[np.full(len(x[0]), .05), np.full(len(x[0]), .05), np.full(len(x[0]), TIPO['risco']/16), x[5][:, 3]]))
    def seta(p, g, w, vira=1): R = roda((0, 0, 1), g).T; risco(lambda x: np.asarray(p, float)+np.array([(2*x-1)*w, vira*(abs(2*x-1)**1.3)*w*.8, 0])@R, w*.17)
    lado = lambda w, l, R=None, y0=0.: ([chapa(reto(*sorted((x, x-B*np.sign(x))), y0, -l), 'limite', R=R, z=.024) for x in (-w, w)], chapa(reto(-w, w, -l, -l+B), 'limite', R=R, z=.024))
    if forma in ('circulo', 'anel', 'abrigo'):
        r0 = .48 if forma == 'anel' else .001; chapa(setor(r0, 1, 0, 360), 'fundo'); forma != 'abrigo' and chapa(setor(1-B, 1, 0, 360), 'limite', z=.024)
        if forma == 'anel': chapa(setor(r0, r0+B, 0, 360), 'limite', z=.024); [risco(lambda x, g=g: polar(g+x*46, .74+.10*(x-.5)), .04) for g in range(0, 360, 60)]
        if forma == 'circulo': [risco(lambda x, g=g, r=r, l=l: polar(g+x*l, r+.06*x), w) for r, l, w, n in ((.72, 84, .045, 3), (.40, 100, .035, 3)) for g in np.arange(n)*360/n+r*90]
        if forma == 'abrigo': [chapa(setor(1-B*1.7, 1, g+4, g+41, 13), 'limite', z=.024) for g in range(0, 360, 45)]; [seta(polar(g, .40), g, .20, -1) for g in range(0, 360, 90)]; [s.lingua(lambda x, g=g: polar(g+2+41*x, .93-.10*np.sin(np.pi*x), .03+.42*np.sin(np.pi*x)**.8), lambda x, g=g: polar(g+2+41*x, 1, .2), .05, m=11, area='rastro', perfil=(.7, 1, .7)) for g in range(0, 360, 45)]; s.F[-8:] = [(*x[:5], np.c_[np.full((len(x[0]), 2), .7), np.full(len(x[0]), TIPO['risco']/16), x[5][:, 3]]) for x in s.F[-8:]]
    if forma == 'cone':
        a = 42; chapa(setor(.001, 1, -a, a, 31), 'fundo'); chapa(setor(1-B, 1, -a, a, 31), 'limite', z=.024)
        for k in (-1, 1): e = polar(a*k, 1)[:2]; n = np.array([-e[1], e[0]])*-k; chapa([[e*0, e*1], [e*.055+n*B, e*.995+n*B]], 'limite', z=.024)
        [seta(polar(0, r), 0, w) for r, w in ((.42, .13), (.66, .19), (.90, .24))]
    if forma == 'linha': chapa(reto(-.5, .5, 0, -3), 'fundo'); lado(.5, 3); chapa(reto(-.5, .5, 0, -B), 'limite', z=.024); [seta((0, -y, 0), 0, .24) for y in (.75, 1.5, 2.25, 2.85)]
    if forma == 'cruz':
        w = .24; chapa(reto(-w, w, w, -w), 'fundo', 0, 0)
        for g in range(0, 360, 90): R = roda((0, 0, 1), g).T; chapa(reto(-w, w, -w, -1), 'fundo', R=R); lado(w, 1, R, -w); seta(polar(g, .88), g, .13)
    b = np.cumsum([0]+[len(x[0]) for x in s.F]); j = lambda k: np.concatenate([x[k] for x in s.F]); return dict(V=[j(0)], N=j(1), U=j(2), T=np.concatenate([x[3]+o for x, o in zip(s.F, b)]), M=j(4), C=j(5))
PASTA = f'{AQ}/saida/efeito'
def grava(a):
    b, forma = a; m = (assa if b == 'golpe' else assa_aviso)(forma); E = vrm.EIX.T; V = [(v@E).astype('<f4') for v in m['V']]; g = vrm.Glb(); G = g.G; f = lambda x, t: g.dado(np.asarray(x).astype('<f4'), t, False, 34962); assert all(np.isfinite(v).all() for v in V) and len(V[0]) < 65536
    at = dict(POSITION=g.dado(V[0], 'VEC3', True, 34962), NORMAL=f(m['N']@E, 'VEC3'), TEXCOORD_0=f(m['U'], 'VEC2'), TEXCOORD_1=f(m['M'], 'VEC2'), COLOR_0=f(m['C'], 'VEC4')); p = dict(attributes=at, indices=g.dado(m['T'].reshape(-1).astype('<u2'), 'SCALAR', False, 34963), material=0)
    if len(V) > 1: p['targets'] = [dict(POSITION=g.dado(v-V[0], 'VEC3', True, 34962)) for v in V[1:]]
    G['materials'] = [dict(name=forma, doubleSided=True, pbrMetallicRoughness=dict(metallicFactor=0., roughnessFactor=1.))]; G['meshes'] = [dict(name=forma, primitives=[p], **(dict(weights=[0.]*(len(V)-1), extras=dict(targetNames=[f't{int(round(t*100)):03d}' for t in CHAVES[1:]])) if len(V) > 1 else {}))]; G['nodes'] = [dict(name=forma, mesh=0)]; G['scenes'] = [dict(nodes=[0])]
    os.makedirs(PASTA, exist_ok=True); q = f'{PASTA}/{forma}.glb'; g.grava(q); T = np.vstack(V); return forma, len(m['T']), len(V[0]), os.path.getsize(q)//1024
def folha(nome, cores, pinta, faisca):
    """a folha do elemento. A faisca sai recortada: fora do desenho e transparente"""
    s = Golpe(nome, 'efeito', cores); s.ESTICA = {}; [s.pinta(k, lambda q, c=c: q.fundo(c)) for k, c in dict(centro='a', borda='b', rastro='d', faisca='c').items()]; pinta(s); x, y, w, h = s.AREAS['faisca'][:4]; P = np.asarray(SIMB[faisca] if isinstance(faisca, str) else faisca, float); P = P/abs(P).max(); M = Image.new('L', (w*3, h*3), 0); d = ImageDraw.Draw(M); R = min(w, h)*3*.46; c = (w*1.5, h*1.5); d.polygon([(c[0]+a*R, c[1]-b*R) for a, b in P], fill=255); s.pinta('faisca', lambda q: q.simb(P*.55, .46, .54, .46*h/w, 'a', 0))
    f = f'{AQ}/pintadas/efeito_{nome}.png'; im = (Image.open(f).convert('RGB').resize((TAM, TAM)) if os.path.exists(f) else s.folha).convert('RGBA'); A = Image.new('L', (TAM, TAM), 255); A.paste(M.resize((w, h), Image.LANCZOS), (x, y)); im.putalpha(A); os.makedirs(PASTA, exist_ok=True); im.save(f'{PASTA}/folha_{nome}.png', optimize=True); return nome
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor; import receitas_efeito as Re
    L = [(b, x) for b, (_, fs) in BASES.items() for x in fs.split()]; E = Re.todas()
    with ProcessPoolExecutor(8) as ex: R = list(ex.map(grava, L))
    [folha(n, e['cores'], e['pinta'], e['faisca']) for n, e in E.items()]
    json.dump(dict(chaves=CHAVES, formas={x: dict(segundos=DURA[x][0]) if b == 'golpe' else dict(aviso=True) for b, x in L}, elementos={n: dict(cores=e['cores'].split(), golpes=e['golpes'], **e['jeito']) for n, e in E.items()}), open(f'{PASTA}/efeitos.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    guia(Golpe, f'{AQ}/mapas/golpe.png', 'golpe'); guia(Aviso, f'{AQ}/mapas/aviso.png', 'aviso'); [print(*r, 'KB') for r in R] if 'tudo' in sys.argv else print(len(R), 'formas; triangulos', min(r[1] for r in R), 'a', max(r[1] for r in R), '; KB', sum(r[3] for r in R), ';', len(E), 'elementos')
    if 'video' in sys.argv: Re.video(*[a for a in sys.argv[2:]])
