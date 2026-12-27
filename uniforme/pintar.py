"""Pinta os dois atlas. Cada ponto da textura sabe onde esta no corpo (em pixels da prancha), entao os desenhos usam as mesmas coordenadas da folha: bolso, ziper, divisa, costura, vinco.
Cor chapada + uma sombra de borda dura + tinta. Para trocar o tecido, mude 'verde', 'verde_s', 'calca' e 'calca_s' em medidas.py e rode de novo; mascara_*.png separa as areas."""
import numpy as np
from base import *
from medidas import *
from montagem import TAM, MATS
import raster
rgb = lambda h: np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float)
def dseg(P, pts, fecha=False):
    """distancia de cada ponto a uma linha quebrada"""
    pts = np.asarray(pts, float); pts = np.vstack([pts, pts[:1]]) if fecha else pts; d = np.full(len(P), 1e9)
    for a, b in zip(pts[:-1], pts[1:]): e = b-a; t = np.clip(((P-a)@e)/max(e@e, 1e-9), 0, 1); d = np.minimum(d, np.hypot(*(P-a-t[:, None]*e).T))
    return d
def dentro(P, pts):
    x, y = P.T; r = np.zeros(len(P), bool); n = len(pts)
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i+1) % n]
        if y1 != y2: r ^= ((y1 > y) != (y2 > y)) & (x < (x2-x1)*(y-y1)/(y2-y1)+x1)
    return r
sdf = lambda P, pts: np.where(dentro(P, pts), -1, 1)*dseg(P, pts, True)
class Tela:
    """texels de uma peca: x (relativo ao eixo), px (perfil), y (prancha), n normal, s/t = posicao em volta/ao longo da peca"""
    def __init__(s, D, P, N, L, px): s.D, s.n, s.px = D, N, px; s.x = P[:, 0]; s.p = P[:, 1]+D['sy']; s.y = D['sola']-P[:, 2]; s.s, s.t = L[:, 0], L[:, 1]; s.c = np.zeros((len(P), 3)); s.F = np.stack([s.x, s.y], 1); s.A = np.stack([abs(s.x), s.y], 1); s.L = np.stack([s.p, s.y], 1); s.frente = N[:, 1] < 0
    def tinta(s, cor, d, onde=None):
        """d < 0 pinta; a borda tem um texel de transicao"""
        a = np.clip(.5-np.asarray(d, float)/s.px, 0, 1); a = a if onde is None else a*onde; s.c += (rgb(cor)-s.c)*a[:, None]
    def linha(s, P, pts, w=1., cor=TINTA, onde=None, fecha=False): s.tinta(cor, dseg(P, pts, fecha)-w, onde)
    def poli(s, P, pts, cor, onde=None, ink=0): d = sdf(P, pts); s.tinta(cor, d, onde); ink and s.tinta(TINTA, abs(d)-ink, onde)
esp = lambda pts: [(-x, y) for x, y in pts]
DOBRAS = dict(   # vincos lidos na prancha de frente (x relativo ao eixo) e de costas
 masculino=dict(casaco=[[(-32,510),(-40,540),(-62,558),(-79,568),(-72,548),(-56,528)],[(47,464),(52,490),(57,528),(60,500),(56,476)],[(-53,398),(-46,405),(-54,412)],[(53,398),(44,404),(54,412)]], costas=[[(-24,392),(-6,403),(16,400),(30,392),(8,412),(-10,412)],[(-33,520),(-42,545),(-52,560),(-46,538)]], manga=[(-62,366),(-74,394),(-96,403),(-119,407),(-92,398),(-80,388),(-68,372)]),
 feminino=dict(casaco=[[(-12,476),(-22,505),(-42,532),(-70,541),(-48,520),(-32,500)],[(24,472),(40,498),(62,518),(84,528),(66,504),(44,484)],[(-53,392),(-48,398),(-53,404)]], costas=[[(-24,376),(0,386),(28,372),(14,394),(-6,392)],[(-20,470),(-32,510),(-50,552),(-40,505)],[(20,470),(32,510),(50,552),(40,505)]], manga=[(-59,334),(-80,352),(-111,378),(-86,364),(-66,350)]),
 robusto=dict(casaco=[[(-75,383),(-104,404),(-112,420),(-96,404)],[(78,384),(102,402),(110,414),(96,396)],[(-62,434),(-92,452),(-118,447),(-104,464),(-92,464),(-78,448)],[(93,445),(70,460),(40,468),(66,470),(98,458),(117,446)],[(112,494),(80,508),(60,522),(86,514)],[(-119,540),(-106,566),(-84,586),(-68,590),(-88,570),(-104,548)],[(107,527),(92,556),(70,574),(56,580),(84,576),(100,552)]], costas=[[(-32,330),(-40,360),(-52,384),(-46,352)],[(22,324),(30,350),(44,374),(38,344)],[(-60,424),(-20,436),(8,428),(-20,446),(-80,452)],[(50,520),(40,545),(30,556),(42,530)]], manga=[(-103,360),(-118,392),(-140,410),(-160,386),(-150,404),(-138,428),(-128,418),(-112,404)]))
CHEV = dict(masculino=((629,322),(649,338),(649,352),(629,338),(610,352),(610,338)), feminino=((616,301),(633,312),(633,330),(616,316),(600,330),(600,312)), robusto=((653,302),(681,316),(681,338),(653,320),(628,338),(628,316)))
CALCA = dict(masculino=([(50,570),(53,620),(56,672)],[(64,760),(66,790),(69,830)]), feminino=([(48,560),(48,660)],[(56,742),(60,830)]), robusto=([(80,615),(84,690)],[(90,782),(97,842)]))
class Pintor:
    def __init__(s, D, cab): s.D = D; s.C = D['cor']; s.cab = cab
    def __call__(s, tipo, T): getattr(s, 'p_'+tipo)(T)
    def verde(s, T): T.tinta(s.C['verde'], T.t*0-9); T.tinta(s.C['verde_s'], (T.n[:, 2]+.42)*14)
    def p_casaco(s, T):
        D, nm = s.D, s.D['nome']; s.verde(T); fr, co = T.frente, ~T.frente; vs = s.C['verde_s']; cy = D['cinto']['y']; cai = -D['cinto']['inc']*(1-np.sin(np.clip(-T.n[:, 1], -1, 1)*np.pi/2))/2; yy = T.y-cai
        for f in DOBRAS[nm]['casaco']: T.poli(T.F, f, vs, fr)
        for f in DOBRAS[nm]['costas']: T.poli(np.stack([-T.x, T.y], 1), f, vs, co)
        T.tinta(vs, np.where(yy < cy[0]+2, cy[0]-7-yy+2.5*np.sin(T.x*.06), 9)); T.tinta(vs, np.where(yy > cy[1]-3, yy-cy[1]-6, 9)); T.tinta(vs, yy-D['tronco'][1][0]-3.5)
        if nm == 'masculino': T.poli(T.A, [(12,300),(16,316),(28,322),(40,314),(44,300)], vs, fr)
        # bolsa projeta sombra na saia
        bx, by = D['bolsa']['c']; bw, bh = D['bolsa']['w'], D['bolsa']['h']; T.poli(T.F, [(bx-bw+4,by),(bx+bw-1,by),(bx+bw-3,by+bh+5),(bx+bw-10,by+bh+9),(bx-bw+8,by+bh+7)], vs, fr)
        # costuras
        ps = dict(masculino=[(35,376),(33,406),(35,434)], feminino=[(36,350),(32,385),(33,409)], robusto=None)[nm]
        if ps: T.linha(T.A, ps, .55, TINTA, fr)
        if nm == 'masculino':
            T.linha(T.A, [(0,330),(63,330)], .6, TINTA, co); T.linha(T.A, [(28,330),(30,380),(28,434)], .5, TINTA, co); T.linha(T.A, [(29,466),(36,520),(40,577)], .5, TINTA, co)
        if nm == 'feminino':
            T.linha(T.A, [(0,262),(0,575)], .55, TINTA, co); T.linha(T.A, [(40,290),(31,345),(33,408)], .5, TINTA, co); T.linha(T.A, [(26,440),(38,500),(52,565)], .5, TINTA, co)
        # bolsos do peito
        b = D['bolso']; (x0, x1), (y0, y1, y2) = b['x'], b['y']; cx, by_ = b['botao']; corpo = [(x0+1.5,y1),(x0+1,y2-3),(x0+3,y2),(x1-4,y2+.5),(x1-1.5,y2-3),(x1-1,y1)]; aba = [(x0,y0+2),(x0+2,y0),(cx,y0-.5),(x1-2,y0+2),(x1,y0+5),(x1,y1),(x1-2,y1+1),(cx,y1+3.5),(x0+2,y1),(x0,y1-1)]
        T.linha(T.A, corpo, .85, TINTA, fr, True); T.linha(T.A, [(cx,y1+3),(cx+.6,y2)], .5, TINTA, fr); T.poli(T.A, [(x0+2,y1),(x1-2,y1),(x1-2,y1+4.5),(cx,y1+7),(x0+2,y1+4)], vs, fr); T.poli(T.A, aba, s.C['verde'], fr, .9); T.linha(T.A, [(x0+2.5,y0+2.4),(cx,y0+1.6),(x1-3,y0+4)], .5, s.C['verde_b'], fr)
        r = np.hypot(T.A[:, 0]-cx, T.A[:, 1]-by_); T.tinta(TINTA, r-4.1, fr); T.tinta('F4F4F6', r-3.2, fr); T.tinta(METAL_S, np.maximum(r-3.2, 1.2-(T.y-by_)-.2*T.A[:, 0]*0), fr)
        # ziper e bordas da fenda
        y0, gd, ge = D['fenda']; ye = D['barra'][0]; k = np.clip((T.y-y0)/(ye-y0), 0, 1); w = 3.4 if nm != 'robusto' else 4.4; alto = T.y < y0; f0, f1 = D['fita']
        dd = np.where(T.x >= 0, T.x-ge*k-(w+(0 if f1 is None else (f1[1]-f1[0]-w)*k)), -T.x-gd*k-(w+(0 if f0 is None else (f0[0]-f0[1]-w)*k))); tem = np.where(alto | (T.x >= 0) | (f0 is not None), 1., 0.)*fr
        T.tinta(TINTA, dd-1.5, tem); T.tinta(FITA, dd, tem); T.tinta('C3C4CE', np.maximum(dd, dd*0+cy[0]-10-yy), tem*(yy < cy[0]+4)); T.tinta('C3C4CE', dd, tem*(yy > cy[1]-2)*(yy < cy[1]+6))
        if nm != 'masculino': T.tinta(s.C['calca_s'], np.where(T.x > 0, np.maximum(dd-1-5*k, -dd+1), 9)*np.where(k > .02, 1, 99), fr)
        T.tinta(TINTA, (1-T.t)*400-1.3)
    def p_forro(s, T): T.tinta(s.C['calca_s'], T.t*0-9); T.tinta(TINTA, T.t*300-3)
    def p_manga(s, T):
        D, nm = s.D, s.D['nome']; s.verde(T); vs = s.C['verde_s']; out = -T.n[:, 0]     # peca do lado direito: x negativo = fora
        T.tinta(vs, (out+.52)*14+np.sin(T.y*.07)*1.5, T.t > .12); T.poli(T.F, DOBRAS[nm]['manga'], vs, T.n[:, 1] < .1); T.poli(T.F, DOBRAS[nm]['manga'], vs, T.n[:, 1] >= .1)
        y1 = D['punho'][0][1]; T.tinta(vs, -(T.t-.955)*60)
        sh = 9 if nm == 'robusto' else 5; T.poli(T.L+[sh, 0], CHEV[nm], OURO, out > .05, .85); T.tinta(TINTA, T.t*190-1.1)
        c = D['juntas']['cotovelo']; T.linha(T.F, [(-c[0]-14,c[1]-6),(-c[0]-4,c[1]+2),(-c[0]+4,c[1]+3)], .5, TINTA, T.n[:, 1] < -.2)
    def p_punho(s, T): s.verde(T); T.tinta(s.C['verde_s'], (-T.n[:, 0]+.40)*14, T.t < .75); T.tinta(s.C['verde_s'], (.80-T.t)*50); T.tinta(TINTA, (T.t-.14)*30); T.tinta(s.C['verde_b'], abs(T.t-.235)*50-1.0, -T.n[:, 0] > -.1); T.tinta(TINTA, abs(T.t-.695)*50-.9)
    def p_cinto(s, T): T.tinta(PRETO, T.t*0-9); T.tinta(PRETO_S, (.74-T.t)*30); T.tinta(PRETO_B, abs(T.t-.27)*40-.7); T.tinta(TINTA, 18.6-abs(T.t-.5)*40)
    def p_calca(s, T): T.tinta(s.C['calca_s'], T.t*0-9)
    def p_perna(s, T):
        D = s.D; C = s.C; T.tinta(C['calca'], T.t*0-9); fr = T.frente; hem = D['barra'][0]; w = D['perna'][0][1]; T.tinta(C['calca_s'], T.y-hem-6-14*(1-np.clip(abs(T.x)/w, 0, 1))**.8*1.4); T.tinta(C['calca_s'], np.maximum((.55-T.n[:, 0])*16, T.y-hem-46+(.95-np.clip(T.n[:, 0], 0, 1))*60)); T.tinta(C['calca_s'], np.where(T.y > D['bota'][0][0]-8, D['bota'][0][0]-6-T.y, 9))
        for l in CALCA[D['nome']]: T.linha(T.A, l, .55, TINTA, fr); T.linha(T.A, l, .45, TINTA, ~fr)
        kx, ky = D['juntas']['joelho'][:2]; q = 1.35 if D['nome'] == 'robusto' else 1
        T.poli(T.A, [(kx-14*q,ky-2),(kx-2,ky+2),(kx+17*q,ky-8),(kx+4,ky+6),(kx-8*q,ky+4)], C['calca_s'], ~fr); T.linha(T.A, [(kx-15*q,ky-3),(kx-2,ky+1),(kx+18*q,ky-9)], .6, TINTA, ~fr)
    def p_joelheira(s, T): T.tinta('38363C', T.t*0-9); T.tinta('2A282F', (.55-T.t)*40+(T.s-.5)*4); T.tinta(TINTA, np.minimum(np.minimum(T.t, 1-T.t)*70, np.minimum(T.s, 1-T.s)*45)-2.6)
    def p_bota(s, T):
        D = s.D; T.tinta('37363B', T.t*0-9); T.tinta('252429', (.60-T.n[:, 0])*16); top = D['bota'][0][0]; a = D['bota'][-2][0]; cx = (D['bota'][-1][1]+D['bota'][-1][2])/2; T.tinta('5A5860', abs(T.y-top-3.2)-1.6, T.n[:, 0] < .55); T.tinta('252429', T.y-top+1.2); T.tinta(TINTA, abs(T.y-top)-.8)
        T.linha(T.F, [(-cx-14,a+8),(-cx-3,a+1),(-cx+9,a+5)], 1., '1D1C22', T.frente); y0 = D['pe'][2][0]; ff = D['pe'][3][2]; T.tinta('5F5D64', np.hypot((T.x+D['pex']+(16 if D['vira'] > 12 else 4))/19, (T.p-ff-15)/5.5)*8-8, (T.n[:, 2] > .3)*(T.y > a+20)); T.linha(T.L, [(D['bota'][0][3]+9,top+9),(D['bota'][0][3]+11,a-14)], .9, '56545C', -T.n[:, 0] > .5); T.tinta(TINTA, D['pe'][-1][0]-1.2-T.y)
    def p_sola(s, T): D = s.D; T.tinta('46454B', T.t*0-9); y = D['solado'][0]; T.tinta('2A292F', D['sola']-5-T.y); T.tinta('66646C', abs(T.y-y-2.4)-.8); T.tinta(TINTA, T.y-y-1.0)
    def pele(s, T): T.tinta(s.C['pele'], T.t*0-9)
    def p_mao(s, T):
        s.pele(T); h = s.D['mao']; d = norma([-h['dir'][0], h['dir'][1]]); a = (T.x+h['W'][0])*d[0]-(T.y-h['W'][1])*d[1]; T.tinta(s.C['pele_s'], a-2.5); T.tinta(s.C['pele_s'], (T.n[:, 2]+.80)*12, a > 3)
    def p_pelo(s, T): T.tinta(CREME, T.t*0-9); T.tinta(CREME_S, (T.n[:, 2]+.38+.13*np.sin(T.x*.42+T.p*.33))*12); T.tinta('B9A382', abs(np.sin(T.t*np.pi*13))*18-.9, (T.n[:, 2] < -.05))
    def p_faixa(s, T): T.tinta(s.C['calca_s'], T.t*0-9); T.tinta(TINTA, T.t*14-.9)
    def p_dragona(s, T): s.verde(T); T.tinta(s.C['verde_s'], (T.n[:, 2]-.12)*10); T.tinta(s.C['verde_b'], (.93-T.n[:, 2])*20, (T.t > .1)*(T.t < .9)); T.tinta(TINTA, abs(T.n[:, 2]+.12)*10-1.)
    def p_insignia(s, T): T.tinta(METAL, T.t*0-9); T.tinta(METAL_S, (T.n[:, 2]-.45)*12); T.tinta('F6F6FA', (.93-T.n[:, 2]+.25*T.n[:, 1])*20); T.tinta(TINTA, (T.t-.14)*12)
    def p_puxador(s, T): D = s.D; a, b, y0, y1 = D['puxador']; T.tinta(METAL, T.t*0-9); T.tinta(METAL_S, 1.6-T.x-b*.45); T.tinta('F6F6FA', abs(T.x+b*.5)-.7, T.y < y1-7); T.tinta(TINTA, np.hypot(T.x, (T.y-y1+7.5)*1.2)-2.1, T.frente); T.linha(T.F, [(-2,y0+2),(-1.6,y0+9),(0,y0+11),(1.6,y0+9),(2,y0+2)], .55, TINTA, T.frente)
    def p_bolsa(s, T): T.tinta(CINZA, T.t*0-9); T.tinta(CINZA_E, (.42-T.n[:, 0])*14); b = s.D['bolsa']; yb = b['c'][1]; T.tinta(CINZA_S, yb+b['h']-7-T.y); T.tinta(CINZA_S, T.y-yb-5); T.tinta(TINTA, abs(T.t-.055)*60-1.)
    def p_aba(s, T): T.tinta(CINZA, T.t*0-9); T.tinta(CINZA_E, (.76-T.n[:, 0])*14); T.tinta('A39D99', abs(T.t-.30)*60-1.2, T.n[:, 0] < .5); T.tinta(TINTA, np.minimum(np.minimum(T.s, 1-T.s)*62-1.2, (1-T.t)*62-7.5))
    def p_botao(s, T): T.tinta('F2F2F5', T.t*0-9); T.tinta(METAL_S, (T.n[:, 2]+.12)*9); T.tinta(TINTA, (T.t-.16)*9)
    def p_aro(s, T): T.tinta('26252B', T.t*0-9); T.tinta('55535C', (.72-T.n[:, 2])*9, T.t < .72); T.tinta(TINTA, (.86-T.t)*20)
    def p_tira(s, T): T.tinta('26252B', T.t*0-9); T.tinta('45434B', abs(T.t-.36)*20-.8)
    def p_lente(s, T):
        x, y = -T.x-25.5, T.y-297; T.tinta('49CAD8', T.t*0-9); T.tinta('1E93A6', 6-y-.35*x); T.tinta('8FE8EC', np.maximum(y+5+.25*x, -y-13)); P = np.stack([x, y], 1)
        for l in ([(0,-3),(-9,-9)], [(0,-3),(8,-11)], [(0,-3),(2,6)], [(2,6),(-3,13)], [(2,6),(10,8)]): T.linha(P, l, .45, 'D9FBFB')
        T.tinta(TINTA, (T.t-.05)*20)
    # ---------------- cabeca
    def p_pele(s, T):
        D, C, nm = s.D, s.C, s.D['nome']; s.pele(T); X = T.x-(D['cxh']-D['cx']); P = np.stack([X, T.y], 1); A = np.stack([abs(X), T.y], 1); R = D['rosto']; qx = R[17][0]; o = D['olho']; oc, oy = o['c']; fr = T.n[:, 1] < .2; lado = np.stack([T.p, T.y], 1)
        # sombra do queixo no pescoco
        jaw = np.interp(T.p, [R[17][1], R[18][1]+4, R[17][5], R[17][6]], [qx+1.5, qx-2, R[17][4]+1, R[17][7]-4]); atras = R[17][5]+13-(T.y-R[17][4])*.75; T.tinta(C['pele_s'], np.maximum(jaw-T.y, T.p-atras))
        # cabelo pintado no couro: nada de pele nas frestas
        if nm == 'masculino': hl = [(-1,0),(700,0),(700,250),(634,248),(626,228),(609,207),(609,192),(603,176),(605,168),(602,158),(597,150),(560,143),(500,150),(500,0)]; cc, ch = C['cab2'], None
        elif nm == 'feminino': hl = [(500,0),(700,0),(700,232),(626,232),(620,205),(605,186),(602,172),(594,158),(574,120),(500,116)]; cc = C['cab_s']
        else: hl = [(500,0),(700,0),(700,217),(673,216),(661,209),(653,200),(640,180),(628,182),(627,168),(622,158),(614,150),(615,139),(606,133),(500,130)]; cc = C['cab2']
        d = sdf(lado, hl); d = np.maximum(d, np.where(T.p > 640, abs(X)-np.interp(T.y, [150, 165, 217], [70, 57, 29]), -99)) if nm == 'robusto' else d; T.tinta(cc, d); 
        if nm == 'robusto': T.tinta(C['cab_s'], np.maximum(T.y-np.interp(T.p, [560,615,640,665,690], [134,139,144,158,190]), d)); T.tinta(C['cab2_s'], np.maximum(np.interp(T.p, [640,665,690], [150,162,196])+4-T.y+99*(T.p < 640), d)*0+9)
        T.tinta(TINTA, abs(d)-.7, (T.y > R[3][0]+6)*(abs(X) > 20)); T.tinta(C['pele_s'], np.maximum(-d, d-3.4), (T.y < R[6][0])*(T.p < R[4][5]))
        if nm == 'feminino': T.tinta(C['pele_s'], T.y-146-9*np.sin(X*.35), (X < 6)*fr*(T.p < 590))
        if nm == 'masculino': T.tinta(C['pele_s'], T.y-161+abs(X)*.09, fr*(T.p < 600))
        if nm == 'robusto': T.tinta(C['pele_s'], T.y-136, fr*(T.p < 604)); T.poli(P, [(-26,130),(-24,146),(-12,158),(2,161),(12,150),(4,154),(-4,150),(-8,136)], C['pele_s'], fr)
        # nariz e boca
        a, b = D['narizz']; x0 = -.8 if nm != 'robusto' else 0; T.linha(P, [(x0,a),(x0+.4,(a+b)/2),(x0+.2,b)], .75 if nm != 'robusto' else .95, C['pele_l'], fr)
        m, my, ar = D['boca']; q = np.linspace(-1, 1, 15)*m; T.linha(P, list(zip(q, s.cab.linhaboca(q))), .62 if nm != 'robusto' else .85, '6B3426' if nm != 'robusto' else '2B1512', fr)
        # palpebra: dobra e cilio de baixo
        q = np.linspace(-.62, .55, 9) if nm == 'robusto' else np.linspace(-.36, .32, 7); T.linha(A, [(oc+o['w']*u, oy-o['h']*(1.33-.30*u*u)) for u in q], .42, C['pele_l'], fr)
    def p_boca(s, T): T.tinta('7A2A2C', T.t*0-9); T.tinta('4A1519', (-T.n[:, 1]*0+T.p*0+1)*0+((s.D['sola']*0+T.p)-T.p.min()-7)*-1.)
    def p_dentes(s, T): T.tinta('FBFAF7', T.t*0-9); T.tinta('D9D3D6', (.18-T.t)*-0+(T.t-.22)*9)
    def p_lingua(s, T): T.tinta('E58E86', T.t*0-9); T.tinta('C86A66', (.62-T.t)*9)
    def p_branco(s, T): T.tinta('FFFFFF', T.t*0-9); o = s.D['olho']; T.tinta('CBCBDA', T.y-o['c'][1]+o['h']*.52-2.2*((abs(T.x-(s.D['cxh']-s.D['cx']))-o['c'][0])/o['w'])**2*-1)
    def p_iris(s, T):
        ir = s.D['iris']; C = s.C; xc = T.x-(s.D['cxh']-s.D['cx']); x = (xc-np.sign(xc.mean())*ir['c'][0])/ir['w']; y = (T.y-ir['c'][1])/ir['h']; r = np.hypot(x, y); k = ir['w']
        T.tinta(C['olho'], T.t*0-9); T.tinta(C['olho_c'], (.12-y+.25*x*x)*k); T.tinta(C['olho_e'], (y+.55-.25*x*x)*k); T.tinta(C['olho_e'], (np.hypot(x/.42, (y+.02)/.40)-1)*k*.4); T.tinta('17101A', (np.hypot(x/.30, (y+.02)/.30)-1)*k*.3); T.tinta(TINTA, (.86-r)*k); T.tinta('FFFFFF', (np.hypot((x+.32)/.34, (y+.50)/.21)-1)*k*.3); T.tinta('FFFFFF', (np.hypot((x-.38)/.16, (y-.42)/.09)-1)*k*.15)
    def p_tinta(s, T): T.tinta('17141C', T.t*0-9)
    def p_sobr(s, T): T.tinta(s.C['sobr'], T.t*0-9)
    def p_orelha(s, T):
        s.pele(T); E = np.array(s.D['orelha']); c = E.mean(0); P = T.L-c; k = (E[:, 1].max()-E[:, 1].min())/34; P = P/k; out = -T.n[:, 0]-T.n[:, 1]*.5 > .15; T.poli(P, [(-6,2),(-4,-9),(3,-12),(8,-8),(6,-3),(1,-6),(-1,0),(4,3),(2,8),(-5,9)], s.C['pele_s'], out); T.linha(P, [(-3,-5),(-1,-10),(4,-12),(8,-8),(8,-3)], .55, s.C['pele_l'], out); T.linha(P, [(-3,-4),(3,-2),(5,3),(1,8),(-5,9)], .55, s.C['pele_l'], out)
    # ---------------- cabelo
    def fio(s, T, base, sombra, brilho, F=False):
        """mecha: base, sombra na borda de baixo, brilho recortado na borda de cima, traco nas duas quinas"""
        T.tinta(base, T.t*0-9); lz = T.n@norma([-.25, -.06, .92]); T.tinta(sombra, (lz+.24+.30*(T.t-.5))*12); 
        if brilho: T.tinta(brilho, np.maximum((.86-T.n@norma([-.62, -.30, .72]))*26, (abs(T.t-.36)-.24)*30))
        q = np.minimum(abs(T.s-0), np.minimum(abs(T.s-.5), abs(T.s-1))); T.tinta(TINTA, q*46-(.5 if s.D['nome'] != 'feminino' else .25), T.t < .97)
        if s.D['nome'] != 'feminino': T.tinta(sombra, abs(T.s-.25-.06*np.sin(T.t*4))*46-.5-.6*(T.t-.4), (T.t > .42)*(T.t < .92))
    def p_cabelo(s, T):
        C = s.C; nm = s.D['nome']; s.fio(T, C['cab'], C['cab_s'], C['cab_b'] if nm == 'masculino' else None)
        if nm == 'feminino':
            y0 = 116+4*np.sin(T.p*.11+T.x*.07); T.tinta(C['cab_b'], np.hypot((np.mod(T.s*26+T.x*.02, 5.2)-2.2)/1.0, (T.y-y0)/(6.5+2.5*np.sin(T.x*.31)))*2-2, (T.s > .06)*(T.s < .44)*(T.t > .1)*(T.t < .6)); T.tinta(C['cab_b'], (.93-T.n@norma([-.60, -.15, .78]))*30, (T.y < 108)*(T.x < 6))
    def p_lisa(s, T):
        """ponta que nasce da massa: cor chapada, sombra so por baixo, sem traco no meio"""
        C = s.C; T.tinta(C['cab'], T.t*0-9); T.tinta(C['cab_s'], (T.n@norma([-.25, -.06, .92])+.30)*12)
        if s.D['nome'] == 'masculino': T.poli(T.F, CRESC, C['cab_b'], (T.n[:, 1] < -.1) & (T.p < 622))
    def p_escuro(s, T): s.fio(T, s.C['cab2'], s.C['cab2_s'], None)
    def p_cacho(s, T):
        C = s.C; T.tinta(C['cab'], T.t*0-9); T.tinta(C['cab_s'], (T.n[:, 2]+.02)*12)
        q = np.mod(T.t*1.7+T.s, 1.0); T.tinta(TINTA, abs(q-.5)*16-.6, (T.t > .45)*(T.s > .14)*(T.s < .56))
    def p_trevo(s, T): T.tinta(TREVO, T.t*0-9); T.tinta('6FC79C', (T.n[:, 2]+.05)*8)
SEMFIO = ('casca',)
CRESC = [(-49, 122), (-50, 106), (-44, 91), (-32, 78), (-17, 69), (-27, 85), (-36, 100), (-40, 114), (-38, 128), (-32, 142), (-43, 133)]
def local(p, F, B):
    """posicao em volta (s) e ao longo (t) da peca, a partir da grade de aneis"""
    return p.LOC[F]
def prepara(p):
    """para cada canto de face: (volta 0-1, comprimento 0-1). Usa a UV da propria peca, que ja e a grade desenrolada"""
    a = np.vstack(p.U); mn, mx = a.min(0), a.max(0); L = []
    g = getattr(p, 'gir', False)
    for u in p.U: q = (u-mn)/np.maximum(mx-mn, 1e-6); L.append(q[:, ::-1] if g else q)
    p.LOCU = L
def atlas(m, D, cab):
    pint = Pintor(D, cab); I = {k: np.zeros((TAM[k], TAM[k], 3), np.float32) for k in MATS}; OK = {k: np.zeros((TAM[k], TAM[k]), bool) for k in MATS}; ID = np.zeros((TAM['uniforme'],)*2, np.uint8); T, V, N, TU, TP = (m[k] for k in ('T', 'V', 'N', 'TU', 'TP'))
    for ip, p in enumerate(m['pecas']):
        if p.uvde is not None: continue
        mt = p.mat; t = TAM[mt]; k = np.nonzero(TP == ip)[0]; Q = np.stack([TU[k][:, :, 0]*t, (1-TU[k][:, :, 1])*t], 2); a = Q.reshape(-1, 2); loc = (Q-a.min(0))/np.maximum(a.max(0)-a.min(0), 1e-6); loc = loc[:, :, ::-1] if p.gir else loc
        ys, xs, P, NN, L = [], [], [], [], []
        def em(i, y, x, B): j = k[i]; ys.append(y); xs.append(x); P.append(B@V[T[j]]); NN.append(B@N[T[j]]); L.append(B@loc[i])
        raster.pinta(Q, t, t, em); 
        if not ys: continue
        y, x = np.concatenate(ys), np.concatenate(xs); px = 1/(p.dens*m['dens'][mt]); tl = Tela(D, np.vstack(P), norma(np.vstack(NN)), np.vstack(L), px); tipo = p.tipo
        if p.nome.startswith('casca'): casca(pint, tl, tipo)
        else: pint(tipo, tl)
        I[mt][y, x] = tl.c; OK[mt][y, x] = True
        if mt == 'uniforme': ID[y, x] = dict(casaco=1, manga=1, punho=1, dragona=1, calca=2, perna=2, forro=2, faixa=2).get(tipo, 3)
    for mt in MATS:                                      # sangra a cor para fora das areas: sem linha clara nas costuras
        im, ok = I[mt], OK[mt]
        for _ in range(6):
            for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): o2 = np.roll(ok, d, ax) & ~ok; im[o2] = np.roll(im, d, ax)[o2]; ok = ok | o2
        im[~ok] = im[ok].mean(0); I[mt] = np.clip(im, 0, 255).astype(np.uint8)
    return I, ID
def risco(T, P, pts, w, cor, onde):
    """traco que engrossa no meio e afina nas pontas"""
    pts = np.asarray(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; k = np.linspace(0, L[-1], 26); Q = np.stack([curva(L, pts[:, 0])(k), curva(L, pts[:, 1])(k)], 1); D = np.hypot(P[:, None, 0]-Q[None, :, 0], P[:, None, 1]-Q[None, :, 1]) if len(P)*26 < 4e7 else None
    if D is None: T.tinta(cor, dseg(P, Q)-w*.7, onde); return
    i = D.argmin(1); d = dseg(P, Q); T.tinta(cor, d-w*np.sin(np.pi*np.clip(i/25, .04, .96))**.6, onde)
def casca(pt, T, tipo):
    C = pt.C; nm = pt.D['nome']; b, so = (C['cab2'], C['cab2_s']) if tipo == 'escuro' else (C['cab'], C['cab_s']); T.tinta(b, T.t*0-9)
    if nm != 'feminino' and tipo != 'escuro': T.tinta(so, (T.n[:, 2]+(.22 if nm == 'robusto' else .40))*12)
    F, L, B = T.F, T.L, np.stack([-T.x, T.y], 1); n = T.n; fr, es, co = n[:, 1] < -.50, (n[:, 0] > .62) & (n[:, 1] > -.75), n[:, 1] > .45
    if tipo == 'escuro' and nm == 'masculino': T.tinta(so, 212+8*abs(np.mod(T.x*.055+.5, 2)-1)*2-T.y); risco(T, L, [(664, 150), (656, 158), (646, 163)], .6, TINTA, es); risco(T, L, [(664, 182), (654, 188), (642, 190)], .6, TINTA, es)
    if nm == 'masculino' and tipo != 'escuro':
        T.poli(F, [(2, 126), (16, 139), (32, 144), (50, 140), (62, 132), (66, 160), (34, 162), (20, 152)], so, fr); T.poli(F, [(-27, 128), (-20, 144), (-8, 156), (4, 166), (-14, 163), (-30, 152)], so, fr); T.poli(F, [(-60, 132), (-53, 150), (-40, 164), (-56, 160)], so, fr)
        T.poli(F, CRESC, C['cab_b'], n[:, 1] < -.1)
        for l in ([(-26, 124), (-21, 141), (-9, 154), (3, 163)], [(-2, 122), (7, 133), (20, 140), (34, 143)], [(12, 113), (28, 121), (46, 123), (58, 121)], [(-58, 130), (-52, 147), (-41, 161)]): risco(T, F, l, .75, TINTA, fr)
        T.poli(L, [(600, 119), (612, 129), (632, 133), (658, 128), (640, 146), (618, 143)], so, es); T.poli(L, [(586, 131), (600, 145), (627, 153), (606, 156), (592, 148)], so, es)
        for l in ([(599, 116), (611, 127), (631, 131), (656, 126)], [(585, 129), (599, 143), (625, 151)], [(571, 137), (578, 149), (588, 160)]): risco(T, L, l, .75, TINTA, es)
        T.poli(B, [(-20, 112), (6, 116), (36, 128), (10, 121)], so, co); T.poli(B, [(-30, 124), (-4, 136), (14, 150), (-6, 146), (-24, 134)], so, co); risco(T, B, [(-20, 111), (6, 115), (36, 127)], .75, TINTA, co); risco(T, B, [(-30, 122), (-6, 134), (12, 148)], .75, TINTA, co)
    if nm == 'feminino' and tipo != 'escuro':
        an = np.degrees(np.arctan2(T.x-4*(T.y < 110), 616-T.p)); ra = np.hypot(T.x, (T.p-616)); ab = abs(an)
        T.tinta(so, 206+5*np.sin(np.radians(an)*9)-T.y, ab > 95)
        for g, y0, y1, cv, w in ((168, 92, 200, 7, .75), (146, 118, 205, -5, .7), (127, 98, 205, 6, .75), (106, 126, 204, -4, .65), (-170, 128, 202, -6, .65), (-150, 96, 205, 6, .75), (-128, 122, 205, 6, .65), (-108, 94, 205, -6, .75), (-88, 118, 200, -5, .65), (-70, 92, 160, -4, .7), (86, 92, 150, 5, .7), (68, 88, 130, 4, .65)):
            k = np.clip((T.y-y0)/(y1-y0), 0, 1); c = g+cv*np.sin(np.pi*k); T.tinta(TINTA, abs((an-c+180) % 360-180)*np.pi/180*np.maximum(ra, 8)-w*(.35+.65*np.sin(np.pi*np.clip(k, .02, .98))), (T.y > y0) & (T.y < y1))
        for g, dy, h, l in ((152, 0, 7, 2.4), (146, 2, 6, 1.8), (141, -1, 5, 1.5), (134, 1, 4, 1.2), (-152, 0, 5, 1.6), (-146, 1, 7, 2.4), (-140, -1, 6, 1.8), (-133, 1, 4, 1.3), (100, -1, 6, 2.), (94, 0, 7, 2.2), (88, 2, 4, 1.3), (-96, 0, 6, 2.), (-90, 1, 7, 2.3), (-83, 0, 5, 1.5), (-76, 1, 4, 1.2)): T.tinta(C['cab_b'], (np.hypot(abs((an-g+180) % 360-180)*np.pi/180*np.maximum(ra, 8)/l, (T.y-108-dy)/h)-1)*l)
    if nm == 'robusto': T.tinta(so, 150+8*np.sin(T.x*.12)-T.y+(T.p-645)*.25)
