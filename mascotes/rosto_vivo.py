"""Rosto vivo: o que um mon precisa para o `rosto.js` do jogo desenhar olho e boca a cada quadro.

    corte(...)          uma secao da cabeca (metade +X), com labio e ceu da boca
    pousa(m, pinta, x, y)  ponto da pele e direcao em que ela olha, para encostar o plano do olho
    grava(m, caminho, pinta, medidas, expressoes)   salva o GLB com a segunda textura, sem olho nem boca, e os dados em extras.rosto
O pintor da cabeca so desenha olho e linha da boca quando `rosto_vivo.LIMPA` e falso. Exemplo: dex/009_hiponilo_vivo.py.
"""
import io, json, struct
import numpy as np
from PIL import Image
from lowpoly import V, uni
LIMPA = False

def corte(z, topo, larg, alto, baixo, labio, ceu=None, n=(7, 5), e=.86, puxa=0.):
    """topo, alto e baixo: alturas do cocuruto, da parte mais larga e do labio (ou garganta). larg e labio: meias larguras. ceu: quanto o ceu da boca sobe acima do labio. puxa: avanco do meio da testa."""
    a = np.linspace(0, np.pi / 2, n[0]); b = np.linspace(0, np.pi / 2, n[1])[1:]; c = lambda f, t: np.clip(f(t), 0, 1) ** e
    P = [(larg * c(np.sin, t), alto + (topo - alto) * c(np.cos, t), z + puxa * np.cos(t)) for t in a] + [(labio + (larg - labio) * c(np.cos, t), alto - (alto - baixo) * c(np.sin, t), z) for t in b]
    return P + ([(labio * .90, baixo + ceu * .7, z), (labio * .60, baixo + ceu, z), (0, baixo + ceu * 1.1, z)] if ceu else [(labio * .66, baixo - .010, z), (labio * .33, baixo - .016, z), (0, baixo - .018, z)])

def peca(m, pinta): return next(i for i, q in enumerate(m.pecas) if q['pinta'] is pinta)

def pousa(m, pinta, x, y, r=.035):
    """Procura, na frente da cabeca, o ponto (x, y) da pele; a direcao e a media em volta (r), que e o plano do olho."""
    P = m.pecas[peca(m, pinta)]['P']; T = []
    for i in range(len(P) - 1):
        for k in range(P.shape[1] - 1): a, b, c, d = P[i, k], P[i, k + 1], P[i + 1, k + 1], P[i + 1, k]; T += [(a, b, c), (a, c, d)]
    T = np.array(T)
    def z(px, py):
        a, b, c = T[:, 0], T[:, 1], T[:, 2]; D = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); ok = abs(D) > 1e-9; D = np.where(ok, D, 1)
        u = ((px - a[:, 0]) * (c[:, 1] - a[:, 1]) - (py - a[:, 1]) * (c[:, 0] - a[:, 0])) / D; v = ((b[:, 0] - a[:, 0]) * (py - a[:, 1]) - (b[:, 1] - a[:, 1]) * (px - a[:, 0])) / D; d = ok & (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6)
        return (a[:, 2] + u * (b[:, 2] - a[:, 2]) + v * (c[:, 2] - a[:, 2]))[d].max() if d.any() else np.nan
    q = [(dx, dy) for dx in np.linspace(-r, r, 5) for dy in np.linspace(-r, r, 5) if dx * dx + dy * dy <= r * r * 1.05]; G = np.array([(x + dx, y + dy, z(x + dx, y + dy)) for dx, dy in q]); G = G[~np.isnan(G[:, 2])]; c = G.mean(0)
    n = np.linalg.svd(G - c)[2][2]; n = n if n[2] > 0 else -n; ol = V(x, y, z(x, y)); print('plano do olho: ponto', ol.round(4), 'frente', n.round(3), 'pele fora do plano ate %.3f' % abs((G - c) @ n).max()); return ol + n * ((c - ol) @ n), n

def medidas(nome, ponto, frente, k, boca=None, **mais):
    n = uni(V(*frente)); la = uni(V(n[2], 0, -n[0])); al = np.cross(n, la); al = al if al[1] > 0 else -al; f = lambda v: [round(float(x), 5) for x in v]
    return dict(nome=nome, olho=[f(ponto), f(n), f(la), f(al)], k=k, **({'boca': boca} if boca else {}), **mais)

def sangra(T, rects, n=4):
    """Estica a cor da borda de cada peca para o vao do atlas: o jogo suaviza a textura, e sem isso aparece um risco cinza nas emendas."""
    T = T.copy(); cheio = np.zeros(T.shape[:2], bool)
    for x, y, w, h in rects: cheio[y:y + h, x:x + w] = True
    for _ in range(n):
        for e in (0, 1):
            for d in (1, -1):
                v = np.roll(cheio, d, e); q = [slice(None)] * 2; q[e] = 0 if d > 0 else -1; v[tuple(q)] = False; pega = v & ~cheio; T[pega] = np.roll(T, d, e)[pega]; cheio |= pega
    return T

def grava(m, caminho, pinta, med, expressoes, folga=0, tudo=False):
    """folga: pontos a mais em volta do retangulo; use 2 quando a textura normal traz o olho pintado, senao ele aparece como um risco na emenda. tudo: o olho e a boca ficam em pecas diferentes, e o retangulo vira a textura inteira."""
    global LIMPA
    pura = m.textura
    def textura():
        T = pura(); m.tex = sangra(T, m.rects.values() if isinstance(m.rects, dict) else m.rects); return m.tex
    m.textura = textura
    LIMPA = False; ok = m.salva(caminho); i = 0 if tudo else peca(m, pinta); x, y, w, h = (0, 0, *m.atlas) if tudo else m.rects[i]; T = m.tex.copy()
    LIMPA = True; limpa = m.textura().copy(); LIMPA = False; m.tex = T; fora = np.ones(T.shape[:2], bool); fora[max(y - 4, 0):y + h + 4, max(x - 4, 0):x + w + 4] = False
    if (T[fora] != limpa[fora]).any(): print('ERRO: a textura limpa mudou fora da cabeca'); ok = False
    b = open(caminho, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); o = io.BytesIO(); Image.fromarray(limpa).save(o, 'PNG', optimize=True)
    while len(B) % 4: B.append(0)
    g['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=len(o.getvalue()))); B += o.getvalue(); g['images'].append(dict(name=m.nome + '_limpa', mimeType='image/png', bufferView=len(g['bufferViews']) - 1)); W, H = m.atlas
    while len(B) % 4: B.append(0)
    g['materials'][0].setdefault('extras', {})['rosto'] = dict(imagem=len(g['images']) - 1, retangulo=[float(v) for v in ((x - folga) / W, (y - folga) / H, (x + w + folga) / W, (y + h + folga) / H)], expressoes=expressoes, medidas=med)
    g['buffers'][0]['byteLength'] = len(B); j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    open(caminho, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + B); return ok

NEUTRO = dict(abre=.86, olharX=0, olharY=0, pupila=1, bravo=.3, baixo=0, arco=0, pisca=0, sorriso=.3, boca=0, corado=0, lagrima=0, orelhaD=0, orelhaE=0, inclina=0, tomba=0)

# ---------- ferramentas da receita: formas somadas, boca fechada em repouso e caras de partida
def massa(c, r, e=2.): return dict(c=c, r=r, e=e)                        # r: (lado, para cima, para baixo, para a frente, para tras); e > 2 fica mais quadrado (so para massa no eixo)

class Cranio:
    """Cabeca feita de formas somadas numa pele so. eixo: altura do focinho; labio: altura em que a boca abre; zboca: onde a boca comeca, atras."""
    def __init__(s, massas, eixo, labio, zboca, ceu=.030, solda=9, n=11):
        s.M, s.eixo, s.labio, s.zboca, s.ceu, s.p, s.n = massas, eixo, labio, zboca, ceu, solda, n; Z = np.linspace(zboca, s.ponta() - 1e-4, 300); baixo = np.array([s.fatia(z)[-1, 1] for z in Z]); f = np.where(baixo < labio - .003)[0]; s.zl = Z[f[-1]]; s.u = (n - .85) / (n + 2)
    def ponta(s): return max(q['c'][2] + q['r'][3] for q in s.M)
    def raio(s, z, a):
        dx, dy = np.sin(a), np.cos(a); R = []
        for q in s.M:
            (cx, cy, cz), (rx, ru, rb, rf, rt), e = q['c'], q['r'], q['e']; k = 1 - abs((z - cz) / (rf if z > cz else rt)) ** e
            if k <= 0: continue
            k = k ** (1 / e)
            if cx == 0 and cy == s.eixo: R.append((abs(dx / (rx * k)) ** e + abs(dy / (np.where(dy > 0, ru, rb) * k)) ** e) ** (-1 / e)); continue
            ox, oy, ux, uy = -cx / (rx * k), (s.eixo - cy) / (ru * k), dx / (rx * k), dy / (ru * k); A, B, C = ux * ux + uy * uy, ox * ux + oy * uy, ox * ox + oy * oy - 1; d = B * B - A * C; R.append(np.where(d > 0, np.maximum((-B + np.sqrt(np.maximum(d, 0))) / A, 0), 0))
        return sum(np.maximum(x, 1e-6) ** s.p for x in R) ** (1 / s.p) if R else np.full(np.shape(a), 1e-5)
    def fatia(s, z): a = np.linspace(0, np.pi, 400); r = s.raio(z, a); return np.c_[r * np.sin(a), s.eixo + r * np.cos(a)]
    @staticmethod
    def passo(P, n): l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, l[-1], n); return np.c_[np.interp(t, l, P[:, 0]), np.interp(t, l, P[:, 1])]
    def cima(s, z):
        P = s.fatia(z)
        if z < s.zboca or z > s.zl: return [(*q, z) for q in s.passo(P, s.n + 3)]
        k = np.argmax((P[:, 1] <= s.labio) & (np.arange(400) > 100)); P = P[:k + 1]; P[-1, 1] = s.labio; w = P[-1, 0]; c = s.ceu * np.clip((s.zl - .003 - z) / .03, 0, 1); return [(*q, z) for q in s.passo(P, s.n)] + [(w * .88, s.labio + c * .6, z), (w * .55, s.labio + c, z), (0, s.labio + c * 1.1, z)]
    def baixo(s, z, fundo=.020):
        P = s.fatia(z); k = np.argmax((P[:, 1] <= s.labio - .001) & (np.arange(400) > 100)); Q = P[k:] if P[-1, 1] < s.labio - .006 else np.array([(.015, s.labio - .001), (0, s.labio - .005)]); w = Q[0, 0]; f = s.labio - fundo * np.clip((s.zl - .002 - z) / .03, 0, 1); f = max(f, Q[-1, 1] + .008) if P[-1, 1] < s.labio - .010 else s.labio - .002
        return [(0, f, z), (w * .5, f, z), (w * .84, f + (s.labio - f) * .3, z), (w * .92, s.labio, z)] + [(x * .985, y, z) for x, y in s.passo(Q, 7)]
    def molda(s, m, molde, pinta, zs, dens=1.7, nariz=None):
        zp = s.ponta(); d = zp - s.zl; Z = [z for z in zs if z < s.zl - .014] + [s.zl - .010, s.zl - .0005, s.zl + .06 * d] + [s.zl + f * d for f in (.35, .65, .86, .96)]; molde(m, 'cabeca', [s.cima(z) for z in Z] + [[(0, nariz or s.eixo, zp)] * (s.n + 3)], pinta, dens); m.pecas[-1]['solido'] = True
    def mandibula(s, m, molde, pinta, zs, dens=1.3, fundo=.020):
        molde(m, 'queixo', [s.baixo(z, fundo) for z in zs if z < s.zl - .012] + [s.baixo(s.zl - .009, fundo), s.baixo(s.zl - .003, fundo), [(0, s.labio - .003, s.zl)] * 11], pinta, dens, tampa=True); m.pecas[-1]['solido'] = True
    def dentro(s, t): return (t.u > s.u) & (t.z > s.zboca) & (t.z < s.zl - .010)       # ceu da boca, na pintura da cabeca

def tons(refina, nome, r, esc=.55, luz=(22, 26, 24)):
    """Tres tons chapados (pele, sombra, brilho) a partir de uma rampa, iguais aos do corpo passado por refina.py."""
    a, b = np.asarray(refina.Cores(nome).par(np.asarray(r)), float); f = lambda c: np.clip(np.round(c), 0, 255).astype(np.uint8)[None]; return f(b), f(b * esc + a * (1 - esc)), f(b + V(*luz))

def fecha_boca(m, osso='queixo'):
    """O jogo abre a boca por cima da animacao: os clipes ficam com a mandibula parada, em repouso fechado."""
    for i, o in enumerate(m.ossos):
        if o[0] == osso: m.ossos[i] = type(o)(('queixo', *o[1:]))
    for q in m.pecas:
        if q['osso'] == osso: q['osso'] = 'queixo'
    for _, _, poses in m.anims:
        for p in poses: p.pop(osso, None)

def caras(neutro=None, **troca):
    """As 10 caras de partida, afinadas no Hiponilo; troca muda so o que for dito, por cara. O olhar do neutro (abre) escala as outras."""
    N = dict(NEUTRO, abre=1.95, bravo=.7, sorriso=.15, **{}) | (neutro or {}); k = N['abre'] / 1.95; b = N['boca']
    C = dict(neutro=N, feliz=dict(abre=0, arco=1, bravo=0, sorriso=1, boca=.45, corado=.6, orelhaD=8, orelhaE=8, inclina=-4, tomba=4), animado=dict(abre=2.1 * k, pupila=1.2, bravo=0, baixo=.12, sorriso=1, boca=1, corado=.4, orelhaD=10, orelhaE=10, inclina=-7),
        bravo=dict(abre=1.7 * k, bravo=1.25, baixo=.15, pupila=.8, sorriso=-.5, boca=.5, orelhaD=-16, orelhaE=-16, inclina=5), triste=dict(abre=1.8 * k, bravo=-.9, olharY=-.5, pupila=1.15, sorriso=-.45, boca=0, lagrima=1, orelhaD=-18, orelhaE=-18, inclina=8),
        assustado=dict(abre=2.3 * k, bravo=-.5, pupila=.6, sorriso=-.4, boca=.65, orelhaD=-22, orelhaE=-22, inclina=-6), desconfiado=dict(abre=.5, bravo=.45, baixo=.35, olharX=.6, sorriso=-.25, boca=0, orelhaD=6, orelhaE=-10, tomba=5),
        piscadinha=dict(abre=1.9 * k, bravo=0, pisca=1, arco=1, sorriso=1, boca=max(.25, b), corado=.3, orelhaE=10, tomba=-6), dormindo=dict(abre=0, arco=0, bravo=0, sorriso=.25, boca=0, orelhaD=-12, orelhaE=-12, inclina=12), ferido=dict(abre=.34, bravo=-.3, baixo=.3, sorriso=-.7, boca=.45, orelhaD=-20, orelhaE=-20, inclina=6, tomba=6))
    for n, d in troca.items(): C[n] = C[n] | d
    return C

def separa_forro(m, d=.002):
    """O jogo desenha os dois lados de cada face: pano e forro no mesmo plano brigam, e o forro cobre o desenho da frente. Afasta um do outro."""
    k = 0
    for a, b in zip(m.pecas, m.pecas[1:]):
        if 'placa' in a and 'placa' in b and a['osso'] == b['osso'] and a['placa'].shape == b['placa'].shape and np.allclose(a['placa'], b['placa']) and a['base'][3] @ b['base'][3] < 0:
            for q in (a, b): q['placa'] = q['placa'] + q['base'][3] * d
            k += 1
    return k

def margem(m, n=2):
    """Deixa n pontos de folga em volta de cada peca no atlas (sangra preenche): sem isso a cor da peca vizinha vaza e risca o meio do rosto."""
    med, pac = m._medidas, m._empacota; m._medidas = lambda q, e: tuple(x + 2 * n for x in med(q, e))
    def empacota(e): R = pac(e); return R and {i: (x + n, y + n, w - 2 * n, h - 2 * n) for i, (x, y, w, h) in R.items()}
    m._empacota = empacota

def avesso(Mascote, d=.005):
    """Pano com forro: o jogo desenha os dois lados de cada folha, e frente e avesso no mesmo lugar brigam. Aqui o avesso recua d. Chamar antes de carregar o corpo."""
    p0 = Mascote.placa
    def placa(s, osso, pts, pinta, verso=None, olha=(0, 0, 1), *a, **k):
        p0(s, osso, pts, pinta, None, olha, *a, **k)
        if verso is not None: P = np.array(pts, float); n = np.linalg.svd(P - P.mean(0))[2][2]; n = n if n @ V(*olha) > 0 else -n; p0(s, osso, P - n * d, verso, None, tuple(-V(*olha)), *a, **k)
    Mascote.placa = placa

def casca(m, osso, linhas, pinta, dens=.6):
    """Folhas sem espessura rentes a pele (metade +X, espelhada): nao ganham contorno. Boa para a mandibula de cara redonda, que escorrega para baixo e destapa a boca pintada."""
    for A, B in zip(linhas, linhas[1:]):
        for i in range(len(A) - 1): m.placa(osso, [A[i], A[i + 1], B[i + 1], B[i]], pinta, par=True, dens=dens)
