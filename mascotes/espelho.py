"""Espelho que mostra o proprio mon. Pintado na textura (vale em qualquer programa) e ao vivo no visualizador (filtro.html).
Uso: m.placa(osso, pontos, vidro(m, base), ...) ; m.espelho = dict(...) ; reflete(m)   -> exemplo em dex/033_cavaleiro_do_retrato.py
m.espelho: peca (indice da placa em m.pecas), fora (comeco do nome dos ossos que nao aparecem no reflexo), osso (quem a camera segue),
           centro (ponto do corpo no meio do vidro), alto (altura do corpo que cabe no vidro), giro (graus)"""
from types import SimpleNamespace
import numpy as np
import foto
FUNDO = np.array((92, 98, 112))
def vidro(m, r):
    """Pintor do vidro: fundo em dois tons, reflexo e dois riscos de brilho na diagonal."""
    def f(t):
        t.cor(r, luz=.45 + .25 * (t.u + t.v < 1)); im = getattr(m, 'reflexo', None)
        if im is not None:
            h, w = t.u.shape; a = im[np.clip((t.v * (im.shape[0] - 1)).astype(int), 0, None), np.clip((t.u * (im.shape[1] - 1)).astype(int), 0, None)]
            k = (a != FUNDO).any(2); t.img[k] = (a[k] * .84 + np.array((216, 236, 228)) * .16).astype(np.uint8)
        s = t.u * .65 + t.v; t.cor(r, (abs(s - .53) < .016) | (abs(s - 1.12) < .022) | (abs(s - 1.18) < .007), luz=.98); return t.img
    return f
def reflete(m):
    """Fotografa o mon de frente, sem o espelho, e guarda a imagem invertida para o vidro."""
    e = m.espelho; T = m.textura(); P, U, J, F = m.malha(); fora = [i for i, o in enumerate(m.ossos) if o[0].startswith(e['fora'])]
    F = F[~np.isin(J[F[:, 0]], fora)]; q = m.pecas[e['peca']]['q']; la, al = np.ptp(q, axis=0); L = 420; esc = L / e['alto']
    X = P - np.array(e['centro']); im = foto.desenha(SimpleNamespace(tex=T, atlas=m.atlas, dados=dict(U=U, F=F)), X, e['giro'], L, esc, 0., 0.)
    k = round(L * la / al / 2); m.reflexo = im[:, L // 2 - k:L // 2 + k][:, ::-1]
def dados(m):
    """O que o visualizador ou o motor precisa: retangulo do vidro na textura (0..1) e a camera do reflexo."""
    e = m.espelho; x, y, w, h = m.rects[e['peca']]; a, b = m.atlas; q = np.ptp(m.pecas[e['peca']]['q'], axis=0); n = [o[0] for o in m.ossos]
    return dict(uv=[(x + .5) / a, (y + .5) / b, (w - 1) / a, (h - 1) / b], fora=[i for i, o in enumerate(n) if o.startswith(e['fora'])], osso=n.index(e['osso']), centro=[float(v) for v in np.array(e['centro']) - (0, 0, m.dz)], alto=e['alto'], larg=float(e['alto'] * q[0] / q[1]), giro=float(np.radians(e['giro'])))
