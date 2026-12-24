"""Le os contornos das bocas desenhadas em refs/ e grava camadas/bocas.json + camadas/boca_dentro.png (interior em coordenadas t,s)."""
from PIL import Image; import numpy as np, json, os, sys
PELE = np.array([254, 209, 184.]); M = 36; X0, X1, Y0, Y1 = 530, 724, 785, 950
le = lambda n: np.array(Image.open(f'refs/{n}.png').convert('RGB').resize((1254, 1254), Image.LANCZOS)).astype(float)
def reamostra(p, n=M+1):
    p = np.array(p, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = np.linspace(0, d[-1], n); return np.c_[np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])]
def suaviza(p, k=2):
    for _ in range(k): p[1:-1] = (p[:-2]+2*p[1:-1]+p[2:])/4
    return p
def simetrica(U, L):        # personagem simetrica em repouso
    f = lambda c: (c+np.c_[1253-c[::-1, 0], c[::-1, 1]])/2
    return f(U), f(L)
def fim(ys, falha):                # fim da primeira mancha da coluna; ignora falhas de poucos px (borda dos dentes) mas nao o risco do labio
    q = np.where(np.diff(ys) > falha)[0]; return int(ys[q[0]] if len(q) else ys[-1])
def aberta(n, corte=45, falha=5):
    a = le(n); m = np.abs(a-PELE).max(2) > corte; m[:Y0] = 0; m[Y1:] = 0; m[:, :X0] = 0; m[:, X1:] = 0
    esc = (a.sum(2) < 330) & m          # descarta riscos soltos: cresce a partir do centro da mancha
    yy, xx = np.where(m); cx, cy = 626, int(np.median(yy)); viz = np.zeros_like(m); fila = [(y, x) for y, x in zip(yy, xx) if abs(x-cx) < 6 and y < yy.min()+14]
    while fila:
        y, x = fila.pop()
        if viz[y, x] or not m[y, x]: continue
        viz[y, x] = 1; fila += [(y+1, x), (y-1, x), (y, x+1), (y, x-1)]
    cols = [x for x in range(X0, X1) if viz[:, x].any()]; top = [np.where(viz[:, x])[0][0] for x in cols]; bot = [fim(np.where(viz[:, x])[0], falha) for x in cols]
    e = (cols[0]+1.5, (top[0]+bot[0])/2); d = (cols[-1]-1.5, (top[-1]+bot[-1])/2)
    U = reamostra([e]+[(x, y+2) for x, y in zip(cols[2:-2], top[2:-2])]+[d]); L = reamostra([e]+[(x, y-2) for x, y in zip(cols[2:-2], bot[2:-2])]+[d])
    return simetrica(suaviza(U), suaviza(L))
def linha(n):               # boca fechada: centro do traco por coluna
    a = le(n); esc = np.clip(200-a[..., 0], 0, None); esc[:825] = 0; esc[862:] = 0; esc[:, :570] = 0; esc[:, 684:] = 0
    cols = [x for x in range(570, 684) if esc[:, x].sum() > 30]; p = [(x, (esc[:, x]*np.arange(1254)).sum()/esc[:, x].sum()) for x in cols]
    p = suaviza(reamostra(p), 3); return simetrica(p, p.copy())
out = {'fechada': linha('frente')}
for k in 'aiueo':
    if os.path.exists(f'refs/boca_{k}.png'): out[k] = aberta('boca_'+k, *((60, 12) if k == 'i' else ()))      # no I ha sombra rosada colada no labio
for k in ('sorriso', 'raiva', 'tristeza'):
    if os.path.exists(f'refs/{k}.png'): out[k] = linha(k)
ALT = {'a': 90, 'e': 60, 'o': 50, 'u': 18, 'i': 4}; ruim = [k for k, h in ALT.items() if k in out and np.median(out[k][1][12:25, 1]-out[k][0][12:25, 1]) < h]; print({k: round(float(np.median(out[k][1][12:25, 1]-out[k][0][12:25, 1]))) for k in ALT}); assert not ruim, f'contorno de boca mal lido: {ruim}'
json.dump({k: [u.tolist(), l.tolist()] for k, (u, l) in out.items()}, open('camadas/bocas.json', 'w'))
# interior (dentes, fundo, lingua) desenrolado em t,s a partir da boca A
a = le('boca_a'); U, L = out['a']; H, W = 128, 256; t = np.linspace(0, M, W); im = np.zeros((H, W, 3)); ii = np.arange(M+1)
for r in range(H):
    s = .05+.90*r/(H-1); P = np.c_[np.interp(t, ii, U[:, 0])*(1-s)+np.interp(t, ii, L[:, 0])*s, np.interp(t, ii, U[:, 1])*(1-s)+np.interp(t, ii, L[:, 1])*s]
    P[:, 0] = 626.5+(P[:, 0]-626.5)*.93; q = np.clip(P.round().astype(int), 0, 1253); im[r] = a[q[:, 1], q[:, 0]]
Image.fromarray(im.astype('uint8')).save('camadas/boca_dentro.png')
for k, (u, l) in out.items(): print(k, 'x %.0f-%.0f' % (min(u[:, 0].min(), l[:, 0].min()), max(u[:, 0].max(), l[:, 0].max())), 'topo %.0f fundo %.0f canto %.0f' % (u[:, 1].min(), l[:, 1].max(), u[0, 1]))
