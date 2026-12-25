"""Le os desenhos de bento/refs e grava a arte do rosto (bento/camadas/*.png), os contornos das bocas (bocas.json) e as curvas do olho (medidas.json).
Quadro de 1254 px, igual ao da personagem B; so a metade esquerda do desenho (olho direito dele) e usada, o modelo espelha. uso: python bento/medir_rosto.py
So a frente e o perfil sao desenhos proprios dele. Olhos e boca ficaram no mesmo lugar dos do Kael, entao olhos fechados e bocas usam a prancha do Kael."""
from PIL import Image, ImageDraw, ImageFilter; import numpy as np, json, os
K = 2; N = 1254*K; R = 'bento/refs/'; D = 'bento/camadas/'; os.makedirs(D, exist_ok=True)
Q = .965         # os desenhos sairam 3,5% maiores que o quadro da B: reduz em volta do alto da cabeca, e o queixo volta para y = 1034
def quadro(n, k): return np.asarray(Image.open(next(p for p in (f'{R}{n}.png', f'kael/refs/{n}.png') if os.path.exists(p))).convert('RGB').transform((1254*k, 1254*k), Image.AFFINE, (1/Q/k, 0, 626.5*(1-1/Q), 0, 1/Q/k, 29*(1-1/Q)), Image.BICUBIC, fillcolor=(255, 255, 255))).astype(float)
le1 = lambda n: quadro(n, 1); le2 = lambda n: quadro(n, K)
A = le2('frente'); yy, xx = np.mgrid[0:N, 0:N]/K; PELE = np.median(A[600:760, 1000:1400].reshape(-1, 3), 0); I = lambda x, p: np.interp(x, [q[0] for q in p], [q[1] for q in p])
def poli(P, blur=1.): im = Image.new('L', (N, N)); ImageDraw.Draw(im).polygon([(x*K, y*K) for x, y in P], fill=255); return np.asarray(im.filter(ImageFilter.GaussianBlur(blur))).astype(float)/255
def salva(n, cor, al): o = np.zeros((N, N, 4)); o[..., :3] = cor; o[..., 3] = np.clip(al, 0, 1)*255; Image.fromarray(o.astype('uint8'), 'RGBA').save(f'{D}{n}.png', optimize=True)
def tinta(a, piso=14):                   # separa o traco da pele: cor propria + transparencia
    al = np.clip((np.abs(a-PELE).max(2)-piso)/45, 0, 1); return np.clip(np.where(al[..., None] > 0, (a-PELE*(1-al[..., None]))/np.maximum(al[..., None], .02), PELE), 0, 255), al
def so_o_maior(al):          # guarda so a maior mancha ligada (sem restos do cilio)
    m = al > .02; rot = np.zeros(m.shape, 'i4'); mel, nm = 0, 0; k = 0
    for y0, x0 in zip(*np.where(m[::6, ::6])):
        y0, x0 = y0*6, x0*6
        if rot[y0, x0]: continue
        k += 1; rot[y0, x0] = k; fila = [(y0, x0)]; n = 0
        while fila:
            y, x = fila.pop(); n += 1
            for q in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                if m[q] and not rot[q]: rot[q] = k; fila.append(q)
        if n > nm: mel, nm = k, n
    return al*(rot == mel)
caixa = lambda x0, x1, y0, y1: (xx > x0)*(xx < x1)*(yy > y0)*(yy < y1)
escuro = lambda a, l=190: np.clip((l-a.max(2))/90, 0, 1)
# ---------- olho aberto: borda de baixo do cilio e borda de baixo do branco, lidas em frente.png
CIMA = [(322,584),(328,564),(336,553),(344,547),(352,543),(360,539),(368,536),(376,534),(384,533),(392,532),(408,532),(424,534),(440,537),(456,542),(472,550),(480,554),(488,559),(496,564),(504,570),(512,578),(520,587),(527,598)]
BAIXO = [(322,584),(328,604),(336,623),(344,640),(352,658),(360,672),(368,684),(376,693),(384,700),(392,706),(400,710),(416,717),(432,720),(448,722),(464,722),(480,720),(496,715),(504,710),(512,701),(518,688),(523,662),(527,598)]
c, _ = tinta(A)
cx, cy, rx, ry = 467, 632, 38.5, 89; d = np.hypot((xx-cx)/rx, (yy-cy)/ry); salva('cilio_sup', [43, 24, 22], so_o_maior(escuro(A)*caixa(290, 545, 505, 672)*((yy < I(xx, CIMA)+3)+(xx < 372) > 0)))
cor = A.copy(); alto = yy < I(xx, CIMA)+7
cor[alto] = [92, 46, 28]; cor[(np.hypot((xx-478.5)/9.5, (yy-581)/16) < 1) & alto] = [255, 255, 255]; cor[d > .90] = [43, 24, 22]; salva('iris', cor, (1-d)*34+.5)
s = np.clip((I(xx, CIMA)+13-yy)*.9+.5, 0, 1)[..., None]; salva('esclera', np.array([246, 239, 226.])*(1-s)+np.array([222, 213, 201.])*s, poli([(x, y-4) for x, y in CIMA]+BAIXO[::-1]))
al = tinta(A)[1]; salva('sobrancelha', [62, 34, 36], so_o_maior(al*caixa(246, 566, 430, 536)*(yy < I(xx, [(246,502),(400,496),(468,512),(514,533),(566,548)])))); salva('nariz', c, al*caixa(608, 642, 736, 794))
vazia = np.zeros((N, N)); salva('cilio_inf', [0, 0, 0], vazia); salva('boca_fechada', [0, 0, 0], vazia)        # a ficha dele nao tem cilio de baixo nem sombra sob o labio
im = Image.new('L', (N, N)); dr = ImageDraw.Draw(im); t = np.linspace(0, 1, 300)       # dobra curta sobre o canto de dentro: esta na ficha, nao na frente
for u in t: x, y, r = 452+80*u, 512+7*u+25*u*u, 2.6*np.sin(np.pi*u)**.6; dr.ellipse([x*K-r, y*K-r, x*K+r, y*K+r], fill=255)
salva('dobra', [178, 122, 98], np.asarray(im)/255)
im = Image.new('L', (N, N)); dr = ImageDraw.Draw(im)       # risco do queixo, com a papada embaixo
for u in np.linspace(-1, 1, 500): x, y, r = 626.5+66*u, 1040-15*u*u, 2.5*(1-u*u)**.6; dr.ellipse([x*K-r*K, y*K-r*K, x*K+r*K, y*K+r*K], fill=255)
salva('papada', [96, 48, 34], np.asarray(im)/255)
# ---------- olho fechado
F = le2('olhos_fechados'); reg = caixa(308, 546, 628, 712)
f_ = escuro(F)*reg; salva('cilio_fechado', [43, 24, 22], f_); cf, af = tinta(F); salva('dobra_fechada', cf, af*caixa(330, 530, 575, 622))
def centro(a, x0, x1): o = []; [o.append((x, float((a[:, x*K]*yy[:, 0]).sum()/a[:, x*K].sum()))) for x in range(x0, x1, 8) if a[:, x*K].sum() > 3]; return o
FECHO = centro(f_, 312, 544); VINCO = centro(af*caixa(330, 530, 575, 622), 334, 528)
print('PELE', PELE, 'FECHO', [(x, round(y)) for x, y in FECHO[::4]], 'VINCO', [(x, round(y)) for x, y in VINCO[::4]])
json.dump(dict(CIMA=CIMA, BAIXO=BAIXO, FECHO=FECHO, VINCO=VINCO, CAVB=(100, 898, 82), ARCO=(426, 118), SOBR=(258, 296), PISCA=535, PISCA_X=(326, .84), QUADRO=dict(Esclera=(318, 532, 520, 730), Iris=(424, 510, 538, 725), Palpebra=(322, 527), Cilio_Sup=(292, 544, 506, 670), Dobra=(446, 538, 502, 552), Dobra_Fechada=(330, 530, 575, 622), Cilio_Fechado=(310, 544, 628, 712), Sobrancelha=(246, 566, 430, 536), Nariz=(604, 650, 734, 796))), open(D+'medidas.json', 'w'))
# ---------- bocas
M = 36
def reamostra(p, n=M+1): p = np.array(p, float); e = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = np.linspace(0, e[-1], n); return np.c_[np.interp(t, e, p[:, 0]), np.interp(t, e, p[:, 1])]
def suaviza(p, k=2):
    for _ in range(k): p[1:-1] = (p[:-2]+2*p[1:-1]+p[2:])/4
    return p
def simetrica(U, L): f = lambda c: (c+np.c_[1253-c[::-1, 0], c[::-1, 1]])/2; return f(U), f(L)
def mancha(m):                           # mancha ligada mais alta que cruza o centro: a de baixo e a sombra do queixo
    viz = np.zeros_like(m); o = np.zeros_like(m)
    for y, x in zip(*np.where(m)):
        if viz[y, x]: continue
        fila, il = [(y, x)], []; viz[y, x] = 1
        while fila:
            a, b = fila.pop(); il.append((a, b))
            for p in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                if m[p] and not viz[p]: viz[p] = 1; fila.append(p)
        if len(il) > 300 and any(b == 626 for _, b in il): o[tuple(np.array(il).T)] = 1; return o
    raise SystemExit('boca nao encontrada')
def aberta(n):
    a = le1(n); m = np.abs(a-PELE).max(2) > 45; m[:800] = 0; m[1012:] = 0; m[:, :470] = 0; m[:, 784:] = 0; m = mancha(m); xs = np.where(m.any(0))[0]; top = [np.where(m[:, x])[0][0] for x in xs]; bot = [np.where(m[:, x])[0][-1] for x in xs]
    e, g = (xs[0]+1.5, (top[0]+bot[0])/2), (xs[-1]-1.5, (top[-1]+bot[-1])/2)
    return simetrica(suaviza(reamostra([e]+[(x, y+2) for x, y in zip(xs[2:-2], top[2:-2])]+[g])), suaviza(reamostra([e]+[(x, y-2) for x, y in zip(xs[2:-2], bot[2:-2])]+[g])))
def linha(n):
    a = le1(n); e = np.clip(190-a.max(2), 0, None); e[:812] = 0; e[915:] = 0; e[:, :490] = 0; e[:, 764:] = 0; p = [(x, (e[:, x]*np.arange(1254)).sum()/e[:, x].sum()) for x in range(490, 764) if e[:, x].sum() > 45]
    p = suaviza(reamostra(p), 3); return simetrica(p, p.copy())
out = {'fechada': linha('frente'), **{k: aberta('boca_'+k) for k in 'aiueo'}, **{k: linha(k) for k in ('sorriso', 'raiva', 'tristeza')}, 'alegria': aberta('alegria')}
for k, (u, l) in out.items(): print(k, 'x %.0f-%.0f' % (min(u[:, 0].min(), l[:, 0].min()), max(u[:, 0].max(), l[:, 0].max())), 'topo %.0f fundo %.0f canto %.0f' % (u[:, 1].min(), l[:, 1].max(), u[0, 1]))
json.dump({k: [u.tolist(), l.tolist()] for k, (u, l) in out.items()}, open(D+'bocas.json', 'w'))
a = le1('boca_a'); U, L = out['a']; H, W = 128, 256; t = np.linspace(0, M, W); im = np.zeros((H, W, 3)); ii = np.arange(M+1)       # interior desenrolado, a partir da boca A
for r in range(H):
    s = .05+.90*r/(H-1); P = np.c_[np.interp(t, ii, U[:, 0])*(1-s)+np.interp(t, ii, L[:, 0])*s, np.interp(t, ii, U[:, 1])*(1-s)+np.interp(t, ii, L[:, 1])*s]; P[:, 0] = 626.5+(P[:, 0]-626.5)*.93
    q = np.clip(P.round().astype(int), 0, 1253); im[r] = a[q[:, 1], q[:, 0]]
Image.fromarray(im.astype('uint8')).save(D+'boca_dentro.png')
# ---------- orelha: mesmos tracos da personagem B (na frente os desenhos coincidem), no tom de pele dele
hx = lambda h: np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float); a = np.asarray(Image.open('refs/arte_orelha.png').convert('RGBA')).astype(float).copy(); p, s, P, S = map(hx, ('FFD1B8', 'F0967A', 'FEC9A4', 'D8926E'))
t = np.clip(((a[..., :3]-p)@(s-p))/((s-p)@(s-p)), 0, 1.1)[..., None]; r = np.linalg.norm(a[..., :3]-(p+t*(s-p)), axis=2); a[..., :3] = np.where((r < 40)[..., None], P+t*(S-P), a[..., :3]); Image.fromarray(a.clip(0, 255).astype('u1')).save(R+'arte_orelha.png', optimize=True)
v = Image.new('RGB', (2000, 700), tuple(int(x) for x in PELE))
for i, g in enumerate((('esclera', 'iris', 'cilio_sup', 'dobra', 'sobrancelha'), ('cilio_fechado', 'dobra_fechada'))):
    for n in g: im = Image.open(f'{D}{n}.png').crop((480, 840, 1160, 1480)).resize((744, 700)); v.paste(im, (i*700, 0), im)
v.save(D+'_previa.png')
