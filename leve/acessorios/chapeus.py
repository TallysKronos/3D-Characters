"""Os oito chapeus de pano, cada um tirado da ficha de um soulmonster."""
from tecido import *
LISTA = {}
def peca(mon):
    def d(f): LISTA[f.__name__] = ('chapeu', mon, f); return f
    return d
AR = (-1.6, 1.6, .2, 2.4); cinza = lambda p, m, a, b: np.where(np.asarray(m)[..., None], p.rgb(a) if isinstance(a, str) else a, p.rgb(b) if isinstance(b, str) else b)
amassa = lambda f1, f2, amp=.018: (lambda a, t: amp*(np.sin(np.radians(5*a)+f1+3*t)+.7*np.sin(np.radians(8*a)+f2-5*t))*np.clip(t*5, 0, 1)*np.clip((1-t)*4, 0, 1))
def barra(p, r, z, g, cor, ns=6, nt=22, achata=1.5, frente=.10, tras=.12, tam=(64, 640), gordo=lambda S, T: 1.):      # barra dobrada, macia
    cam = [v3(r*sen(a), .06-r*1.03*cos(a), z+(frente if cos(a) > 0 else tras)*cos(a)) for a in range(-180, 180, 24)]; f0 = p.rolo(cam, g, True, gordo); f = lambda S, T: f0(S, T)*[1, 1, 1]
    def e(S, T): q = f(S, T); c = p.rolo_c(T, cam); return np.stack([q[..., 0], q[..., 1], c+(q[..., 2]-c)*achata], -1)
    p.rolo_c = lambda T, cam: suave((cam[-3:]+cam+cam[:4]), (3+np.asarray(T)*len(cam))/(len(cam)+6))[..., 2]; p.pano(e, ns, nt, cor, tam)
def pompom(p, c, r, cor, tam=(96, 64)): c = np.array(c, float); p.pano(lambda S, T: c+pilha(*(r*np.maximum(sn(180*T), 1e-3)*q for q in (cs(360*S), sn(360*S))), -r*cs(180*T))*(1+.05*np.sin(S*44)*np.sin(T*19))[..., None], *((7, 4) if r > .12 else (5, 3)), cor, tam)
@peca('027 Nozinho')
def gorro_nozinho(c):           # gorro de trico frouxo: a corda enrolada vira trama, e a sobra cai para tras
    p = Pano('gorro_nozinho', 'head', dict(a='EDB04A', b='F8D489', e='C98528', azul='54CFE0', remendo='F3C79B'), AR); p.poli([(-.50, .98), (.52, .94), (.60, 1.20), (.30, 1.48), (-.38, 1.42)], 'e', False); p.poli([(-.44, 1.0), (.46, .97), (.53, 1.19), (.27, 1.41), (-.33, 1.36)], 'azul', False); p.olho(.21, 1.18, .07, .11, 'traco'); p.linha([(-.09, 1.04), (0, 1.0), (.09, 1.04)], .03, esp=False); p.poli([(-1.06, 1.28), (-.76, 1.20), (-.68, 1.48), (-.98, 1.56)], 'remendo', False); [p.linha([(-1.06+.3*k, 1.28-.08*k), (-1.03+.3*k, 1.36-.08*k)], .03, 'e', False) for k in (0, .33, .66, 1)]
    tr = lambda a, t: ((a/360*12+t*3.2) % 1); on = lambda a, t: .035*np.sin(2*np.pi*tr(a, t))*np.clip((1-t)*4, 0, 1)+amassa(1, 2, .02)(a, t)
    p.pano(p.copa([(1.36, .66), (1.50, .95), (1.55, 1.32, 0, .04), (1.36, 1.80, .02, .18), (.86, 2.18, .05, .46), (.02, 2.22, .06, .78)], on), 22, 7, lambda S, T, X: cinza(p, tr(360*S-180, T) < .5, 'b', 'a')*(1-.16*(tr(360*S-180, T)*2 % 1 < .10))[..., None], (640, 260), True); p.casco = len(p.F)
    barra(p, 1.44, .74, .17, lambda S, T, X: cinza(p, (T*44) % 1 < .26, 'e', 'b'))
    for g in (1, -1): b = v3(g*.24, .34, 2.20); p.pano(p.rolo([b, b+[g*.28, -.05, .42], b+[g*.78, 0, .52], b+[g*1.02, .08, .12], b+[g*.80, .08, -.16], b+[g*.35, .04, -.06]], .15, True), 5, 12, lambda S, T, X: cinza(p, (T*9+S) % 1 < .5, 'b', 'a'), (48, 200))
    pompom(p, (.02, .32, 2.24), .22, 'b'); return p
@peca('060 Brotim')
def capuz_brotim(c):            # chapeu de pano com a aba feita de folhas
    p = Pano('capuz_brotim', 'head', dict(claro='A6DC32', verde='6DBB2E', escuro='1F8A46', creme='F6EBCB', bambu='D9A94A', coral='E4614E'), AR); p.poli([(-.56, .72), (.56, .72), (.66, 1.02), (.42, 1.36), (0, 1.48), (-.42, 1.36), (-.66, 1.02)], 'escuro', False); p.poli([(-.49, .72), (.49, .72), (.57, 1.0), (.36, 1.27), (0, 1.37), (-.36, 1.27), (-.57, 1.0)], 'creme', False); p.elip(.21, 1.06, .05, .10, 'traco'); p.linha([(-.09, .92), (0, .88), (.09, .92)], .03, esp=False)
    gomo = lambda a: np.abs(((a+30) % 60)-30)/30
    def cor(S, T, X): a = 360*S-180; m = cinza(p, (((a+30)//60) % 2 == 0), 'claro', 'verde'); m = cinza(p, gomo(a) > .955, 'escuro', m); return cinza(p, (np.abs(gomo(a)-.88) < .02) & (T*16 % 1 < .6), 'creme', m)
    p.pano(p.copa([(1.40, .66), (1.47, .95), (1.42, 1.35), (1.20, 1.72, 0, .06), (.72, 2.00, 0, .16), (.02, 2.10, 0, .24)], lambda a, t: amassa(.5, 3)(a, t)-.03*np.clip(gomo(a)*4-3, 0, 1)*np.clip((1-t)*3, 0, 1)), 20, 6, cor, (640, 230), True); p.casco = len(p.F)
    fo = lambda a: np.abs(((a+22.5) % 45)-22.5)/22.5; ab = p.aba(1.38, 2.02, .74, .52, lambda a: .14*sn(3*a+40)+.07*cs(5*a), raio=lambda a: 1-.18*fo(a)**2)
    p.pano(ab, 24, 2, lambda S, T, X: cinza(p, fo(360*S-180) > .93, 'escuro', cinza(p, (fo(360*S-180) < .05) & (T < .8), 'verde', cinza(p, np.abs(T-.88) < .035, 'verde', 'claro'))), (640, 90), verso='escuro', vira=True)
    for a, l, h, w in ((70, 1.15, .42, .40), (-78, 1.10, .30, .40), (8, .30, 1.10, .30)):
        u = v3(sen(a), -cos(a)*.6, 0); b = v3(0, .28, 2.06); L = v3(cos(a), sen(a)*.6, 0) if a != 8 else v3(1, 0, 0); p.pano(p.petala([b, b+u*l*.35+[0, 0, h*.85], b+u*l*.75+[0, 0, h], b+u*l*1.1+[0, 0, h*.62 if a != 8 else h*1.5]], (.07, w, w*.85, 0), L, .35, .05), 2, 5, lambda S, T, X: cinza(p, np.abs(S-.5) < .035, 'verde', cinza(p, S < .5, 'claro', 'verde')), (72, 130), verso='escuro', fecha=False, vira=a != 8)
    pompom(p, (0, .28, 2.08), .15, 'bambu', (48, 40)); return p
@peca('115 Infusim')
def xicara_infusim(c):          # xicara de pelucia: copa fofa, calda que escorre, pires mole
    p = Pano('xicara_infusim', 'head', dict(creme='FFF4DC', coral='F2797A', teal='12908F', teal2='0B6F75', bambu='D9A94A', rosa='F9B3A8'), AR); p.elip(.34, 1.16, .075, .14, 'teal2'); p.elip(.36, 1.21, .025, .045, 'luz'); p.elip(0, .98, .075, .085, 'traco', False); p.elip(0, .965, .05, .05, 'coral', False); [p.poli([(x, z), (x+.09, z), (x+.09, z+.09), (x, z+.09)], 'rosa') for x, z in ((.70, .96), (.79, 1.05), (.70, 1.14))]
    calda = lambda a: .60-.10*np.sin(np.radians(7*a)+.6)-.05*np.sin(np.radians(4*a)+2)
    def cor(S, T, X): a = 360*S-180; m = cinza(p, T > calda(a), 'coral', 'creme'); return cinza(p, np.abs(T-calda(a)-.045) < .012, 'rosa', m)
    p.pano(p.copa([(1.36, .66), (1.52, .92), (1.55, 1.30), (1.40, 1.68), (.95, 1.95, .02, .08), (.30, 2.12, .02, .12), (.02, 2.12, .02, .12)], lambda a, t: amassa(2, 1, .014)(a, t)+.03*np.clip((t-calda(a))*14, 0, 1)*np.clip((1-t)*5, 0, 1)), 22, 7, cor, (640, 280), True); p.casco = len(p.F)
    p.pano(p.aba(1.36, 2.05, .74, .74, lambda a: .16*sn(4*a+30)+.06*sn(7*a)), 24, 2, lambda S, T, X: cinza(p, T > .84, 'coral', cinza(p, costura(360*S-180, T, .72, 70, .03), 'creme', 'teal')), (640, 90), verso='teal2', vira=True)
    p.pano(p.rolo([(.02, .16, 2.02), (-.05, .14, 2.40), (-.38, .10, 2.68), (-.62, .05, 2.52), (-.60, .0, 2.24), (-.40, .0, 2.22)], (.42, .33, .27, .21, .15, .0)), 7, 11, lambda S, T, X: cinza(p, (T*5+S) % 1 < .14, 'rosa', 'coral'), (72, 200)); p.pano(p.rolo([(-1.40, .06, 1.62), (-1.82, .06, 1.70), (-2.0, .06, 1.34), (-1.80, .06, 1.02), (-1.42, .06, .98)], (.14, .17, .18, .17, .14)), 6, 9, lambda S, T, X: cinza(p, np.abs(S-.25) < .03, 'teal2', 'teal'), (56, 180))
    p.pano(p.rolo([(1.05, .0, 1.84), (1.60, -.05, 2.02), (1.98, -.10, 1.70)], .04), 4, 5, 'bambu', (24, 60)); p.pano(p.petala([(1.98, -.10, 1.74), (2.02, -.14, 1.52), (1.99, -.12, 1.26), (2.02, -.10, 1.12)], (.05, .22, .22, .16), (.75, .66, 0), .2, .08), 2, 4, lambda S, T, X: cinza(p, np.abs(T-.5) < .13, 'rosa', 'coral'), (64, 90), verso='creme', fecha=False, vira=True); return p
@peca('362 Pirilo')
def carapuca_pirilo(c):         # chapeu pontudo de feltro, murcho, com a ponta caida
    p = Pano('carapuca_pirilo', 'head', dict(vermelho='CF3F3C', escuro='9C2B31', creme='F6E3C4', preto='3A2426', verde='8FD45C', rosa='E4584E'), AR); p.olho(.36, .93, .17, .11, 'verde', .25); p.linha([(-.16, .80), (0, .76), (.16, .80)], .03, 'creme', False)
    f0 = p.rolo([(0, .06, .66), (0, .06, 1.10), (.02, .12, 1.62), (.02, .26, 2.12), (-.12, .42, 2.52), (-.46, .52, 2.70), (-.84, .52, 2.50), (-1.02, .50, 2.12)], (1.40, 1.36, 1.10, .76, .50, .33, .20, .05), False, lambda S, T: 1+(.075*np.sin(T*34+1.6*np.sin(2*np.pi*S))+.03*np.sin(2*np.pi*S*5+T*9))*np.clip((T-.16)*6, 0, 1)*np.clip((1-T)*5, 0, 1))
    f = lambda S, T: f0(S-.25, T)+pilha(0*S, 0*S, (1-T)**6*.10*np.sin(2*np.pi*(S-.0)-np.pi/2)*0)
    def cor(S, T, X): fx = (S*6+.5+T*.9) % 1; m = cinza(p, fx < .34, 'creme', 'vermelho'); m = cinza(p, (np.abs(fx-.40) < .018) & (T*46 % 1 < .6), 'creme', m); return cinza(p, T < .135, 'preto', cinza(p, T < .15, 'ouro', m))
    p.pano(f, 18, 15, cor, (560, 420), True); p.casco = len(p.F); p.pano(p.aba(1.36, 2.12, .74, .60, lambda a: .15*sn(3*a+70)+.06*sn(5*a+20), frente=.0, tras=.0), 24, 2, lambda S, T, X: cinza(p, T > .88, 'creme', cinza(p, costura(360*S-180, T, .78, 70, .03), 'creme', 'vermelho')), (640, 90), verso='escuro', vira=True)
    pompom(p, (-1.04, .50, 1.98), .20, 'creme', (64, 48)); return p
@peca('001 Carcara')
def bone_carcara(c):            # bone de lona frouxo, com penas de pano que caem dos lados
    p = Pano('bone_carcara', 'head', dict(laranja='EE7421', vinho='8E3B2E', creme='FCE8BE', bambu='8A4B2A', bico='F8B62D', iris='D9731F', claro='F9A24B'), AR); p.poli([(0, .60), (1.10, .5), (1.38, .98), (.95, 1.10), (.55, 1.36), (0, 1.14)], 'creme'); p.poli([(0, 1.17), (.55, 1.39), (.95, 1.13), (1.36, 1.02), (1.42, 1.22), (.9, 1.42), (.5, 1.66), (0, 1.44)], 'vinho'); p.olho(.42, 1.04, .14, .17, 'iris', .2)
    gomo = lambda a: np.abs((a % 60)-30)/30
    def cor(S, T, X): a = 360*S-180; m = cinza(p, (a//60) % 2 == 0, 'laranja', 'claro'); m = cinza(p, gomo(a) > .96, 'bambu', m); m = cinza(p, (np.abs(gomo(a)-.89) < .02) & (T*16 % 1 < .6), 'creme', m); return cinza(p, T < .07, 'bambu', m)
    p.pano(p.copa([(1.40, .66), (1.48, .95), (1.45, 1.35, 0, .04), (1.18, 1.76, 0, .12), (.66, 2.10, 0, .24), (.02, 2.34, 0, .34)], lambda a, t: amassa(4, 2, .02)(a, t)-.025*np.clip(gomo(a)*5-4, 0, 1)*np.clip((1-t)*3, 0, 1)), 20, 7, cor, (640, 250), True); p.casco = len(p.F)
    def bico(S, T): a = 116*S-58; r = 1.42+(.92*cs(a*1.35)**.8)*T; return pilha(r*sn(a)*(1-.10*T), .06-r*1.03*cs(a), .72+.10*cs(a)+.05*T-.30*T*T-.34*T*(a/58)**2+.02*np.sin(a/9)*T)
    p.pano(bico, 10, 3, lambda S, T, X: cinza(p, (np.abs(T-.80) < .02) | (np.abs(T-.60) < .02), 'laranja', 'bico'), (260, 100), verso='bambu', fecha=False, vira=True)
    pompom(p, (0, .40, 2.36), .13, 'bambu', (48, 40))
    for g in (1, -1):
        for i, (l, h, w) in enumerate(((1.05, .10, .24), (.95, -.38, .24), (.70, -.80, .22))): b = v3(g*1.36, .22+.10*i, .98-.13*i); k = ('laranja', 'claro', 'creme')[i]; p.pano(p.petala([b, b+[g*l*.40, .10, h*.25+.16], b+[g*l*.80, .22, h*.65+.06], b+[g*l, .30, h-.20]], (.10, w, w*.85, 0), (0, -.35, 1), .35*g, .05), 2, 4, lambda S, T, X, k=k: cinza(p, T > .68, 'vinho', cinza(p, np.abs(S-.5) < .04, 'bambu', k)), (72, 110), verso='vinho', fecha=False, vira=g > 0)
        r = v3(g*.25, 1.50, .62); p.pano(p.rolo([r, r+[g*.06, .16, -.35], r+[g*.02, .06, -.85]], .05), 4, 4, 'laranja', (24, 60)); q = r+[g*.02, .06, -.80]; p.pano(p.rolo([q, q+[0, .02, -.12], q+[g*.03, .03, -.45]], (.06, .13, .19)), 6, 3, lambda S, T, X: cinza(p, T < .25, 'bambu', cinza(p, (S*9) % 1 < .25, 'vinho', 'laranja')), (48, 60))
    return p
@peca('229 Yaguim')
def touca_yaguim(c):            # touca com abas nas orelhas, cordoes e orelhas de pelucia
    p = Pano('touca_yaguim', 'head', dict(ouro2='F6A329', claro='FBC55C', creme='FBE9C8', pardo='6B3A26', rosa='E9A08A', verde='2F7D46', vermelho='D8403B', iris='F6C433'), AR); p.elip(0, .92, .42, .20, 'creme', False); p.olho(.42, 1.18, .16, .14, 'iris', .15); p.poli([(-.11, 1.06), (.11, 1.06), (0, .95)], 'vermelho', False); p.linha([(-.14, .86), (0, .92), (.14, .86)], .03, esp=False)
    R = [(a, t) for t, d in ((.30, 0), (.52, 22), (.74, 0)) for a in range(-157+d, 180, 45) if not (abs(a) < 45 and t < .6)]
    def cor(S, T, X):
        a = 360*S-180; m = np.broadcast_to(p.rgb('ouro2'), X.shape)
        for a0, t0 in R: x = ((a-a0+180) % 360-180)/(11/(1.12-t0)**.8); y = (T-t0)/.075; d = np.maximum(np.abs(x+.25*y), np.abs(y-.2*x)); m = cinza(p, (d < 1) & ((d > .52) | (np.abs(x-y*.6) < .0)), 'pardo', cinza(p, d < .52, 'claro', m))
        return m
    p.pano(p.copa([(1.38, .66), (1.48, .95), (1.45, 1.35), (1.24, 1.76, 0, .05), (.78, 2.08, 0, .12), (.02, 2.20, 0, .18)], amassa(3, 5, .016)), 20, 7, cor, (640, 260), True); p.casco = len(p.F); barra(p, 1.42, .72, .12, lambda S, T, X: cinza(p, (T*60+S*2) % 1 < .16, 'claro', 'creme'), achata=1.3)
    for g in (1, -1):
        p.pano(p.petala([(g*1.42, .10, .80), (g*1.54, .10, .42), (g*1.50, .10, .05), (g*1.40, .10, -.24)], (.50, .50, .36, .06), (0, 1, 0), .16), 4, 4, lambda S, T, X: cinza(p, np.maximum(np.abs(2*S-1), T) > .86, 'creme', cinza(p, np.hypot((S-.5)*2.6, (T-.45)*2.6) < .30, 'claro', cinza(p, np.hypot((S-.5)*2.6, (T-.45)*2.6) < .55, 'pardo', 'ouro2'))), (120, 120), verso='creme', fecha=False, vira=g > 0)
        q = v3(g*1.40, .10, -.20); p.pano(p.rolo([q, q+[g*.05, -.05, -.35], q+[-g*.02, -.10, -.72]], .05), 4, 5, lambda S, T, X, g=g: cinza(p, (T*8+S) % 1 < .5, 'verde' if g > 0 else 'vermelho', 'creme'), (24, 80)); pompom(p, q+[-g*.02, -.10, -.80], .15, 'verde' if g > 0 else 'vermelho', (48, 40))
        b = v3(g*.88, .06, 1.72); o = v3(g*.30, 0, .30)
        def ore(S, T, b=b, o=o, g=g): r = .40*sn(90*T)**.7*(1+.04*np.sin(S*31)); an = 360*S; return b+o+pilha(r*cs(an), -.13*(1-T**2)*0+.10-.22*np.abs(sn(180*T))**1.0+.10*(1-T), r*sn(an)*.95)
        p.pano(ore, 10, 3, lambda S, T, X: cinza(p, T < .62, 'rosa', 'pardo'), (120, 70), vira=True, vinco=99); p.pano(lambda S, T, b=b, o=o: b+o*(1-.45*(1-T)[..., None])+pilha(.40*sn(90*T)**.7*cs(360*S), .10+.28*(1-T), .38*sn(90*T)**.7*sn(360*S)), 10, 2, 'ouro2', (120, 50))
    return p
@peca('265 Cavalume')
def abobora_cavalume(c):        # boina de abobora: gomos estofados que tombam para um lado
    p = Pano('abobora_cavalume', 'head', dict(laranja='EF7A22', escuro='CF5B16', roxo='5E2F56', verde='4E7D34', folha='7FAE3E', iris='F8C433', creme='FBE3B4'), AR); p.poli([(.10, 1.04), (.38, 1.28), (.95, 1.44), (.82, 1.08), (.52, .87), (.20, .88)], 'roxo'); p.olho(.47, 1.09, .15, .13, 'iris', .2); p.poli([(0, 1.66), (.12, 1.50), (0, 1.32), (-.12, 1.50)], 'ouro', False); p.poli([(-.14, .84), (.14, .84), (0, .74)], 'creme', False)
    G = 9; go = lambda a: np.abs(np.sin(np.radians(a*G/2)+np.pi/2)); on = lambda a, t: -.15*(1-go(a))**2*np.clip(t*4, 0, 1)*np.clip((1-t)*2.2+.25, 0, 1)+amassa(1, 4, .008)(a, t)
    p.pano(p.copa([(1.36, .66), (1.66, .86), (1.86, 1.22, .04, .05), (1.62, 1.62, .12, .12), (.95, 1.90, .22, .20), (.10, 1.82, .28, .24)], on), 27, 6, lambda S, T, X: cinza(p, go(360*S-180) < .10, 'escuro', 'laranja'), (700, 260), True, vinco=3.4); p.casco = len(p.F); barra(p, 1.38, .70, .11, lambda S, T, X: cinza(p, (T*50) % 1 < .25, 'escuro', 'roxo'), achata=1.4)
    p.pano(p.rolo([(.28, .28, 1.70), (.28, .28, 1.95), (.34, .24, 2.12), (.60, .20, 2.18), (.72, .16, 1.98)], (.34, .19, .16, .14, .02)), 6, 7, lambda S, T, X: cinza(p, (S*4+T) % 1 < .2, 'folha', 'verde'), (64, 140))
    for a, l in ((95, .95), (-60, 1.05), (200, .8)): u = v3(sen(a), -cos(a), 0); b = v3(.28, .28, 1.88); p.pano(p.petala([b, b+u*l*.4+[0, 0, .20], b+u*l*.8+[0, 0, .10], b+u*l*1.15+[0, 0, -.22]], (.08, .36, .30, 0), (cos(a), sen(a), 0), .3, .06), 2, 4, lambda S, T, X: cinza(p, np.abs(S-.5) < .04, 'verde', 'folha'), (64, 100), verso='verde', fecha=False, vira=True)
    p.pano(p.rolo([(-.02, .1, 1.92), (-.45, -.35, 2.02), (-.75, -.40, 1.78), (-.62, -.52, 1.60), (-.52, -.45, 1.74)], (.035, .035, .03, .03, .01)), 4, 9, 'folha', (24, 120)); return p
@peca('028 Rabbito')
def orelhas_rabbito(c):         # faixa de lenco com orelhas de pano: uma em pe, a outra dobrada
    p = Pano('orelhas_rabbito', 'head', dict(teal='17869A', teal2='0E6377', creme='FBE9CB', bambu='D28F2E', laco='F2B33D', remendo='F5D49B'), AR); T_ = c.cab; an = list(range(-90, 91, 18)); h = np.array([max(c.raio((0, y, .30), (sen(a), 0, cos(a)), T_) for y in (0, .15, .30)) for a in an]); h = np.clip(h, 1.2, 1.85); h = np.convolve(np.r_[h[0], h, h[-1]], [.25, .5, .25], 'valid'); arco = [v3(sen(a)*(r+.06), .15, .30+cos(a)*(r+.06)) for a, r in zip(an, h)]
    topo = lambda g, k: suave(arco, .5+g*k)
    def faixa(S, T): q = suave(arco, T); n = norm(q-[0, .15, .30]); x = 2*S-1; return q+pilha(0*x, x*(.15+.12*sn(180*T)), 0*x)+n*(.07*(1-x*x)+.02*np.sin(x*7+T*20))[..., None]
    p.pano(faixa, 3, 14, lambda S, T, X: cinza(p, np.abs(np.abs(2*S-1)-.80) < .06, 'creme', cinza(p, ((T*26) % 1-.5)**2+((S*3) % 1-.5)**2*.6 < .035, 'laco', 'teal')), (72, 420), verso='teal2', fecha=False); p.casco = len(p.F)
    ore = lambda S, T, X: cinza(p, np.abs(2*S-1) > .80, 'teal2', cinza(p, (np.abs(np.abs(2*S-1)-.72) < .03) & (T*22 % 1 < .6), 'bambu', cinza(p, np.abs(2*S-1) > .60, 'teal', 'creme')))
    b = topo(1, .115); p.pano(p.petala([b+[0, 0, -.06], b+[.16, .02, .62], b+[.42, .08, 1.28], b+[.62, .02, 1.86], b+[.84, -.10, 2.10]], (.17, .36, .43, .30, .02), (1, .12, -.18), .38, .04), 4, 8, ore, (140, 330), verso='teal', fecha=False)
    b = topo(-1, .115); p.pano(p.petala([b+[0, 0, -.06], b+[-.18, .04, .60], b+[-.46, .0, 1.12], b+[-.82, -.22, 1.12], b+[-1.08, -.36, .68], b+[-1.16, -.38, .22]], (.17, .36, .42, .40, .30, .02), [(1, .12, .15), (1, .12, .15), (.85, .3, .5), (.35, .55, .85), (-.35, .85, .25), (-.35, .85, .1)], .34, .04), 4, 10, ore, (140, 330), verso='teal', fecha=False)
    q = topo(1, .30); n = un(q-[0, .15, .30]); q = q+n*.10; L = un(np.cross(n, [0, 1, 0]))
    for g in (1, -1): d = un(v3(0, -.55, 0)*g+L*g*.75-v3(0, .35, 0)); p.pano(p.petala([q, q+d*.22+n*.16, q+d*.46+n*.14, q+d*.58], (.07, .20, .24, .20), np.cross(n, d), .5, .06), 2, 3, lambda S, T, X: cinza(p, np.abs(S-.5) < .05, 'bambu', 'laco'), (64, 72), verso='bambu', fecha=False, vira=True); e = un(d*.4-v3(0, .15, .9)); p.pano(p.petala([q, q+e*.35+n*.10, q+e*.72+n*.04], (.06, .12, .17), np.cross(n, e), .3, .08), 2, 3, 'laco', (48, 72), verso='bambu', fecha=False, vira=True)
    pompom(p, q+n*.06, .10, 'bambu', (40, 32)); return p
