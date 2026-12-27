"""Rasterizador de triangulos em numpy: serve para pintar a textura (no plano UV) e para a previa rapida, sem abrir o Blender."""
import numpy as np
def pinta(T, W, H, emite, prof=None):
    """T: (n,3,2|3) em pixels. Chama emite(tri, ys, xs, bari) para cada triangulo com os pixels cobertos (z-buffer opcional em prof)"""
    for i, t in enumerate(T):
        a, b, c = t[:, :2]; d = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d) < 1e-9: continue
        x0, x1 = max(int(np.floor(min(a[0], b[0], c[0])-.5)), 0), min(int(np.ceil(max(a[0], b[0], c[0])+.5)), W-1); y0, y1 = max(int(np.floor(min(a[1], b[1], c[1])-.5)), 0), min(int(np.ceil(max(a[1], b[1], c[1])+.5)), H-1)
        if x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1+1)+.5, np.arange(y0, y1+1)+.5)
        v = ((X-a[0])*(c[1]-a[1])-(Y-a[1])*(c[0]-a[0]))/d; w = ((b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]))/d; u = 1-v-w; m = (u >= -1e-6) & (v >= -1e-6) & (w >= -1e-6)
        if not m.any(): continue
        ys, xs = np.nonzero(m); B = np.stack([u[m], v[m], w[m]], 1); ys += y0; xs += x0
        if prof is not None:
            z = B@t[:, 2]; k = z < prof[ys, xs]
            if not k.any(): continue
            ys, xs, B = ys[k], xs[k], B[k]; prof[ys, xs] = z[k]
        emite(i, ys, xs, B)
def camera(V, ang, cx, cz, esc, W, H):
    """ortografica. ang 0 = frente, 90 = lado esquerdo da pessoa (como no perfil da prancha), 180 = costas"""
    a = np.radians(ang); x = V[:, 0]*np.cos(a)+V[:, 1]*np.sin(a); d = V[:, 1]*np.cos(a)-V[:, 0]*np.sin(a)
    return np.stack([W/2+(x-cx)*esc, H/2-(V[:, 2]-cz)*esc, d], 1)
def render(m, tex, ang, cx, cz, esc, W, H, contorno=1.3, fundo=(255, 255, 255), so_malha=False, V=None, ss=2):
    """m: malha montada (V,T,TU,TM,N). tex: lista de imagens. contorno em px da prancha (casca invertida, como o jogo faz)"""
    W *= ss; H *= ss; esc *= ss; V = m['V'] if V is None else V; img = np.empty((H, W, 3), np.uint8); img[:] = fundo; Z = np.full((H, W), 1e9); T = m['T']; N = m['N']
    def pj(V): return camera(V, ang, cx, cz, esc, W, H)
    if contorno:
        P = pj(V+N*contorno*m['C'][:, None])[T]; s = (P[:, 1, 0]-P[:, 0, 0])*(P[:, 2, 1]-P[:, 0, 1])-(P[:, 1, 1]-P[:, 0, 1])*(P[:, 2, 0]-P[:, 0, 0]); k = (s > 0) & (m['C'][T].min(1) > 0); P = P[k]; P[:, :, 2] += .3
        pinta(P, W, H, lambda i, y, x, B: img.__setitem__((y, x), (20, 19, 26)), Z)
    P = pj(V)[T]; s = (P[:, 1, 0]-P[:, 0, 0])*(P[:, 2, 1]-P[:, 0, 1])-(P[:, 1, 1]-P[:, 0, 1])*(P[:, 2, 0]-P[:, 0, 0]); I = np.nonzero(s < 0)[0]
    if so_malha:
        L = norma3(np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])); a = np.radians(ang); d = np.array([np.sin(a)*.8+np.cos(a)*-.4, -np.cos(a)*.8-np.sin(a)*.4, .55]); d /= np.linalg.norm(d); sh = np.clip(L@d, 0, 1)*.6+.38
    def em(j, y, x, B):
        i = I[j]
        if so_malha:
            c = np.full((len(y), 3), 225.)*sh[i]*np.array(m['CORM'][m['TM'][i]]); p = P[i]; e = [np.linalg.norm(p[k, :2]-p[(k+1) % 3, :2]) for k in range(3)]; ar = abs(s[i]); ds = np.stack([B[:, (k+2) % 3]*ar/max(e[k], 1e-6) for k in range(3)], 1); c[ds.min(1) < .75] = (30, 30, 45); img[y, x] = c; return
        t = tex[m['TM'][i]]; h, w = t.shape[:2]; uv = B@m['TU'][i]; img[y, x] = t[np.clip(((1-uv[:, 1])*h).astype(int), 0, h-1), np.clip((uv[:, 0]*w).astype(int), 0, w-1), :3]
    pinta(P[I], W, H, em, Z)
    return img.reshape(H//ss, ss, W//ss, ss, 3).mean((1, 3)).astype(np.uint8) if ss > 1 else img
norma3 = lambda v: v/np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9)
