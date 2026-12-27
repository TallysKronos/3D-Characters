"""Gerador de mascotes de baixo poligono no estilo dos jogos 3D do fim dos anos 90.

Regras embutidas: pecas rigidas (uma por osso, encaixadas), textura pequena com a
luz ja pintada em degraus, metade espelhada, sem filtro e sem iluminacao em tempo real.
Eixos: Y para cima, +Z para a frente, +X e o lado esquerdo do mascote.
"""
import io, json, struct
import numpy as np
from PIL import Image

def V(*a): return np.array(a, float)
def uni(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)
def rampa(*hexs): return np.array([[int(h[i:i+2], 16) for i in (0, 2, 4)] for h in hexs], np.uint8)
ESP = V(-1, 1, 1)
LUZ = uni(V(0, .85, .5))


class Mascote:
    def __init__(s, nome, atlas=(256, 256), max_tri=1250, dz=0., min_tri=380):
        s.min_tri = min_tri; s.dz, s.no_eixo = dz, False                                     # dz: profundidade, na regua da prancha, que vira o eixo de giro
        s.nome, s.atlas, s.max_tri, s.ossos, s.pecas, s.anims = nome, V(*atlas).astype(int), max_tri, [], [], []
        s.pendura = []                                                  # ossos que ficam sempre a prumo (pratos, lanternas)

    # ---------- esqueleto
    def osso(s, nome, pai, pos, par=False):
        """par=True cria nome_E (+X) e nome_D (-X); o pai com par e achado sozinho."""
        nomes = [o[0] for o in s.ossos]
        for suf, e in ((('_E', V(1, 1, 1)), ('_D', ESP)) if par else (('', V(1, 1, 1)),)):
            p = None if pai is None else (pai + suf if pai + suf in nomes else pai)
            s.ossos.append((nome + suf, p, V(*pos) * e))

    # ---------- pecas
    def tubo(s, osso, aneis, pinta, n=8, frente=(0, 0, 1), par=False, dens=1., giro=0., tampa=True, livre=False, corte=None, tang=None):
        """aneis: [(x,y,z, meia_largura, meia_profundidade)]; raio 0 fecha em ponta.
        corte: direcao para fora em cada anel, para gomos de um toro."""
        A = np.array(aneis, float); C = A[:, :3]
        t = uni(np.gradient(C, axis=0) if tang is None else np.array(tang, float)); f = V(*frente)
        P = np.zeros((len(A), n + 1, 3)); th = np.linspace(0, 2 * np.pi, n + 1) + giro
        for i in range(len(A)):
            fr = uni(f - t[i] * (f @ t[i])); la = np.cross(t[i], fr)
            la = la if la[np.argmax(abs(la))] > 0 else -la
            if corte is not None: la = V(*corte[i])
            P[i] = C[i] + np.cos(th)[:, None] * A[i, 4] * fr + np.sin(th)[:, None] * A[i, 3] * la
        s.pecas.append(dict(osso=osso, P=P, n=n, pinta=pinta, par=par, dens=dens, tampa=tampa, livre=livre))

    def cone(s, osso, base, ponta, r, pinta, n=4, par=False, dens=1., frente=(0, 0, 1), achata=1., tampa=True, livre=False):
        s.tubo(osso, [(*base, r, r * achata), (*ponta, 0, 0)], pinta, n, frente, par, dens, tampa=tampa, livre=livre)

    def placa(s, osso, pts, pinta, verso=None, olha=(0, 0, 1), par=False, dens=1., livre=False):
        """Pano ou lamina: contorno 3D em leque a partir do primeiro ponto; verso tem pintura propria (forro)."""
        P = np.array(pts, float)
        for pinta_, o in ((pinta, V(*olha)), (verso, -V(*olha))):
            if pinta_ is None: continue
            c = P.mean(0); nn = np.linalg.svd(P - c)[2][2]; nn = nn if nn @ o > 0 else -nn
            alto = V(0, 1, 0) if abs(nn[1]) < .9 else V(0, 0, 1); lado = uni(np.cross(alto, nn)); alto = np.cross(nn, lado)
            q = np.c_[(P - c) @ lado, (P - c) @ alto]
            s.pecas.append(dict(osso=osso, placa=P, q=q, base=(c, lado, alto, nn), olha=o, pinta=pinta_, par=par, dens=dens, livre=livre))

    # ---------- textura
    def _medidas(s, q, esc):
        if 'placa' in q: return tuple(max(3, round(x * esc * q['dens'])) for x in np.ptp(q['q'], axis=0))
        if 'carta' in q: return tuple(max(4, round(x * esc * q['dens']) + 2) for x in np.ptp(q['q'].reshape(-1, 2), axis=0))
        P, h = q['P'], q['n'] // 2
        larg = np.linalg.norm(np.diff(P[:, :h + 1], axis=1), axis=2).sum(1).max()
        comp = np.linalg.norm(np.diff(P[:, :h + 1], axis=0), axis=2).sum(0).max()
        return max(3, round(larg * esc * q['dens'])), max(4, round(comp * esc * q['dens']))

    def _empacota(s, esc):
        T = [s._medidas(q, esc) for q in s.pecas]; x = y = alt = 0; R = {}
        for i in sorted(range(len(T)), key=lambda i: -T[i][1]):
            w, h = T[i]
            if x + w > s.atlas[0]: x, y, alt = 0, y + alt, 0
            if w > s.atlas[0] or y + h > s.atlas[1]: return None
            R[i] = (x, y, w, h); x += w; alt = max(alt, h)
        return R

    def textura(s):
        a, b = 10., 2000.
        for _ in range(30):
            m = (a + b) / 2
            if s._empacota(m): a = m
            else: b = m
        s.escala, s.rects = a, s._empacota(a); T = np.zeros((s.atlas[1], s.atlas[0], 3), np.uint8)
        Tinta.suave = getattr(s, 'suave', False)                                # pele continua: rampa em degrade e sombra de dobra (pele.py)
        for i, q in enumerate(s.pecas):
            x, y, w, h = s.rects[i]
            if 'carta' in q: import pele; T[y:y + h, x:x + w] = q['pinta'](s._dobra(pele.tinta_carta(s, q, w, h))); continue
            if 'placa' in q:
                Q, (c, la, al, nn) = q['q'], q['base']; lo, hi = Q.min(0), Q.max(0); uu, vv = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
                a = lo[0] + uu * (hi[0] - lo[0]); b = hi[1] - vv * (hi[1] - lo[1]); d = []
                for k in range(len(Q)):
                    e = uni(Q[(k + 1) % len(Q)] - Q[k]); d.append(abs((a - Q[k, 0]) * e[1] - (b - Q[k, 1]) * e[0]))
                t = Tinta(c + a[..., None] * la + b[..., None] * al, np.broadcast_to(nn, a.shape + (3,)), uu, vv); t.borda = d
                T[y:y + h, x:x + w] = q['pinta'](s._dobra(t)); continue
            P = q.get('P0', q['P'])[:, :q['n'] // 2 + 1]                         # P0: forma antes de proporcao(), onde a pintura foi pensada
            seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2).max(1))]; q['v'] = seg / seg[-1]
            u = np.linspace(0, 1, w); v = np.linspace(0, 1, h)
            k = np.clip(np.searchsorted(q['v'], v, 'right') - 1, 0, len(P) - 2); fv = ((v - q['v'][k]) / np.maximum(q['v'][k + 1] - q['v'][k], 1e-9))[:, None, None]
            cu = u * (P.shape[1] - 1); c = np.clip(cu.astype(int), 0, P.shape[1] - 2); fu = (cu - c)[None, :, None]
            g = lambda G, a, b: G[a][:, b]
            pos = (g(P, k, c) * (1 - fu) + g(P, k, c + 1) * fu) * (1 - fv) + (g(P, k + 1, c) * (1 - fu) + g(P, k + 1, c + 1) * fu) * fv
            eixo = (P[:, 0] + P[:, -1]) / 2; ex = eixo[k][:, None] * (1 - fv) + eixo[k + 1][:, None] * fv
            dv = np.gradient(pos, axis=0); du = np.gradient(pos, axis=1); nn = uni(np.cross(du, dv))
            nn *= np.sign((nn * (pos - ex)).sum(2, keepdims=True) + 1e-9)
            uu, vv = np.meshgrid(u, v)
            T[y:y + h, x:x + w] = q['pinta'](s._dobra(Tinta(pos, nn, uu, vv)))
        s.tex = T; Tinta.suave = False; return T

    def _dobra(s, t):
        """Sombra onde a peca encosta na pele ou a pele se dobra."""
        if getattr(s, 'pele', None) is None: t.oc = np.zeros(t.u.shape); return t
        f = t.p.reshape(-1, 3); t.oc = s.pele.sombra(f, t.n.reshape(-1, 3)).reshape(t.u.shape); t.luz = t.luz - (.20 * (t.oc > .50) if Tinta.chapada else .42 * t.oc); return t

    # ---------- malha
    def malha(s):
        Ps, Us, Js, Fs, Ls = [], [], [], [], []; k = 0; idx = {o[0]: i for i, o in enumerate(s.ossos)}
        pesos, tab = {}, [([i, 0, 0], [1., 0., 0.]) for i in range(len(s.ossos))]; outro = [idx.get(o[0][:-2] + '_D', i) if o[0].endswith('_E') else i for i, o in enumerate(s.ossos)]
        def peso(j, w):
            c = (*map(int, j), *map(float, w))
            if c not in pesos: pesos[c] = len(tab); tab.append((list(c[:3]), list(c[3:])))
            return pesos[c]
        def poe(P3, U3, j, livre=False, js=None):
            nonlocal k
            if np.linalg.norm(np.cross(P3[1] - P3[0], P3[2] - P3[0])) < 1e-9: return
            Ps.extend(P3); Us.extend(U3); Js.extend(js or [j] * 3); Ls.extend([livre] * 3); Fs.append((k, k + 1, k + 2)); k += 3
        for i, q in enumerate(s.pecas):
            x, y, w, h = s.rects[i]; livre = q['livre']
            if 'carta' in q:
                Q = q['q']; lo, hi = Q.reshape(-1, 2).min(0), Q.reshape(-1, 2).max(0); uv = (Q - lo) / np.maximum(hi - lo, 1e-9); uv[..., 1] = 1 - uv[..., 1]; uv = (uv * [w - 1, h - 1] + [x + .5, y + .5]) / s.atlas
                for A, a, j, w4 in zip(q['carta'], uv, q['J'], q['W']):
                    poe(A, a, 0, livre, [peso(b, c) for b, c in zip(j, w4)])
                    if q['par']: poe((A * ESP)[::-1], a[::-1], 0, False, [peso([outro[int(v)] for v in b], c) for b, c in zip(j, w4)][::-1])
                continue
            if 'placa' in q:
                A, Q = q['placa'], q['q']; uv = (Q - Q.min(0)) / np.ptp(Q, axis=0); uv[:, 1] = 1 - uv[:, 1]; uv = (uv * [w - 1, h - 1] + [x + .5, y + .5]) / s.atlas
                for suf, e in ((('_E', V(1, 1, 1)), ('_D', ESP)) if q['par'] else (('', V(1, 1, 1)),)):
                    j = idx[q['osso'] + suf] if q['osso'] + suf in idx else idx[q['osso']]
                    for r in range(1, len(A) - 1):
                        t = [0, r, r + 1]; nn = np.cross(A[r] - A[0], A[r + 1] - A[0])
                        if (nn @ q['base'][3] < 0) != (e[0] < 0): t = t[::-1]
                        poe(A[t] * e, uv[t], j, livre)
                continue
            n, P = q['n'], q['P']; hn = n // 2
            U = lambda r, c: V(x + .5 + (1 - abs(c - hn) / hn) * 0 + (c if c <= hn else n - c) / hn * (w - 1), y + .5 + q['v'][r] * (h - 1)) / s.atlas
            tri = []
            for r in range(len(P) - 1):
                for c in range(n):
                    a, b, d, e = (r, c), (r, c + 1), (r + 1, c + 1), (r + 1, c)
                    tri += [(a, b, e), (b, d, e)] if q.get('espelho') and c < hn else [(a, b, d), (a, d, e)]      # espelho: a diagonal de um lado e o reflexo da do outro
            for r in (0, len(P) - 1) * q['tampa']:                                   # tampa so a ponta aberta
                if np.linalg.norm(P[r, 0] - P[r, hn]) > 1e-6: tri += [((r, 0), (r, c), (r, c + 1)) for c in range(1, n - 1)]
            for suf, e in ((('_E', V(1, 1, 1)), ('_D', ESP)) if q['par'] else (('', V(1, 1, 1)),)):
                j = idx[q['osso'] + suf] if q['osso'] + suf in idx else idx[q['osso']]
                cen = P[:, :-1].mean((0, 1)); eixo = P[:, :-1].mean(1)
                if q.get('solido'):                                              # casca fechada: o lado de fora sai do volume, nao do eixo
                    vol = sum(float((P[a[0]] - cen) @ np.cross(P[a[1]] - cen, P[a[2]] - cen)) for a in tri)
                    for t in tri: o = 1 if (vol < 0) == (e[0] < 0) else -1; poe((np.array([P[a] for a in t]) * e)[::o], [U(*a) for a in t][::o], j, livre)
                    continue
                for t in tri:
                    A = np.array([P[a] for a in t]); m = A.mean(0); nn = np.cross(A[1] - A[0], A[2] - A[0]); rs = {a[0] for a in t}
                    ref = m - (eixo[list(rs)].mean(0) if len(rs) > 1 else cen); B = A * e; T2 = [U(*a) for a in t]
                    if (nn @ ref < 0) != (e[0] < 0): B, T2 = B[::-1], T2[::-1]
                    poe(B, T2, j, livre)
        # junta vertices iguais
        D = np.c_[np.array(Ps).round(5), np.array(Us).round(6), np.array(Js), np.array(Ls)]; u, inv = np.unique(D, axis=0, return_inverse=True)
        s.livres = u[:, 6] > 0; g = u[:, 5].astype(int); s.J4, s.W4 = np.array([t[0] for t in tab])[g], np.array([t[1] for t in tab])[g]; g = s.J4[np.arange(len(g)), s.W4.argmax(1)]
        return u[:, :3].astype('<f4'), u[:, 3:5].astype('<f4'), g, inv.ravel()[np.array(Fs)]

    # ---------- animacao
    def anim(s, nome, dur, pose, fps=24):
        """pose(f) -> {osso: (rx,ry,rz) em graus, 'pos': (x,_,z) do primeiro osso, 'salto': altura}, f de 0 a 1."""
        n = max(2, round(dur * fps) + 1); s.anims.append((nome, np.linspace(0, dur, n), [pose(f) for f in np.linspace(0, 1, n)]))

    # ---------- arquivo
    def prepara(s):
        T = s.textura(); P, U, J, F = s.malha(); P[:, 2] -= s.dz
        if not s.no_eixo: s.ossos = [(a, b, p - V(0, 0, s.dz)) for a, b, p in s.ossos]; s.no_eixo = True
        s.dados = dict(P=P, U=U, J=J, F=F); [f(s) for f in getattr(s, 'depois', [])]; s._assenta()
        if getattr(s, 'molas', None): import anima; anima.desencosta(s); anima.molas(s); s.molas = None
        [f(s) for f in getattr(s, 'depois', [])]                               # ajustes que dependem da pose final (cordas de marionete)
        return T, P, U, J, F

    def _extras(s):
        if not getattr(s, 'espelho', None): return {}
        import espelho; return dict(extras=dict(espelho=espelho.dados(s)))                # o motor acha o vidro por aqui

    def salva(s, caminho):
        T, P, U, J, F = s.prepara(); B = bytearray(); bv, ac = [], []
        def buf(b, alvo=None):
            while len(B) % 4: B.append(0)
            bv.append(dict(buffer=0, byteOffset=len(B), byteLength=len(b), **({'target': alvo} if alvo else {}))); B.extend(b); return len(bv) - 1
        def acc(a, tipo, ct, alvo=None, lim=False):
            d = dict(bufferView=buf(a.tobytes(), alvo), componentType=ct, count=len(a), type=tipo)
            if lim: d['min'], d['max'] = np.atleast_1d(a.min(0)).tolist(), np.atleast_1d(a.max(0)).tolist()
            ac.append(d); return len(ac) - 1
        j4 = np.zeros((len(P), 4), 'u1'); j4[:, :3] = np.where(s.W4 > 0, s.J4, 0); w4 = np.zeros((len(P), 4), '<f4'); w4[:, :3] = s.W4
        at = dict(POSITION=acc(P, 'VEC3', 5126, 34962, True), TEXCOORD_0=acc(U, 'VEC2', 5126, 34962), JOINTS_0=acc(j4, 'VEC4', 5121, 34962), WEIGHTS_0=acc(w4, 'VEC4', 5126, 34962))
        ind = acc(F.ravel().astype('<u2'), 'SCALAR', 5123, 34963)
        idx = {o[0]: i for i, o in enumerate(s.ossos)}; pos = {o[0]: o[2] for o in s.ossos}; N = []
        for nome, pai, p in s.ossos:
            f = [idx[o[0]] for o in s.ossos if o[1] == nome]
            N.append(dict(name=nome, translation=(p - (pos[pai] if pai else 0)).round(6).tolist(), **({'children': f} if f else {})))
        ib = np.tile(np.eye(4, dtype='<f4'), (len(N), 1, 1)); ib[:, 3, :3] = [-o[2] for o in s.ossos]
        nb = len(N); N += [dict(name=s.nome + '_malha', mesh=0, skin=0), dict(name=s.nome, children=[0, nb])]
        an = []
        for nome, t, poses in s.anims:
            sm, ch = [], []; tt = acc(t.astype('<f4'), 'SCALAR', 5126, None, True)
            for i, (o, _, p) in enumerate(s.ossos):
                q = np.array([quat(ps.get(o, (0, 0, 0))) for ps in poses], '<f4')
                for r in range(1, len(q)): q[r] *= -1 if q[r] @ q[r - 1] < 0 else 1
                sm.append(dict(input=tt, output=acc(q, 'VEC4', 5126))); ch.append(dict(sampler=len(sm) - 1, target=dict(node=i, path='rotation')))
            d = np.array([s.ossos[0][2] + V(*ps.get('pos', (0, 0, 0))) for ps in poses], '<f4')
            sm.append(dict(input=tt, output=acc(d, 'VEC3', 5126))); ch.append(dict(sampler=len(sm) - 1, target=dict(node=0, path='translation')))
            for i, (o, pai, p) in enumerate(s.ossos):                          # osso que desliza (pistao): '~osso' = quanto anda a partir do lugar, em metros
                if pai and any('~' + o in ps for _, _, Q in s.anims for ps in Q): sm.append(dict(input=tt, output=acc(np.array([p - pos[pai] + V(*ps.get('~' + o, (0, 0, 0))) for ps in poses], '<f4'), 'VEC3', 5126))); ch.append(dict(sampler=len(sm) - 1, target=dict(node=i, path='translation')))
            an.append(dict(name=nome, samplers=sm, channels=ch))
        o = io.BytesIO(); Image.fromarray(T).save(o, 'PNG', optimize=True); im = buf(o.getvalue())
        G = dict(asset=dict(version='2.0', generator='mascotes/lowpoly.py'), extensionsUsed=['KHR_materials_unlit'], scene=0, scenes=[dict(nodes=[nb + 1])], nodes=N,
                 meshes=[dict(name=s.nome, primitives=[dict(attributes=at, indices=ind, material=0)])], skins=[dict(joints=list(range(nb)), skeleton=0, inverseBindMatrices=acc(ib, 'MAT4', 5126))],
                 materials=[dict(name=s.nome, pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=1), extensions=dict(KHR_materials_unlit={}), **s._extras())],
                 textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9728, minFilter=9728, wrapS=33071, wrapT=33071)], images=[dict(name=s.nome, mimeType='image/png', bufferView=im)],
                 animations=an, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=0)])
        while len(B) % 4: B.append(0)
        G['buffers'][0]['byteLength'] = len(B); js = json.dumps(G, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
        open(caminho, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(js) + len(B), len(js), 0x4E4F534A) + js + struct.pack('<II', len(B), 0x004E4942) + B)
        Image.fromarray(T).save(caminho[:-4] + '_textura.png'); return s.confere()

    # ---------- conferencia
    def confere(s):
        P, J, F = (s.dados[k] for k in 'PJF'); erros = []; c = len(np.unique(s.tex.reshape(-1, 3), axis=0)); nt = len(F)
        if not s.min_tri <= nt <= s.max_tri: erros.append(f'triangulos fora da faixa do estilo: {nt}')
        if getattr(s, 'pele', None) is None and (J[F].min(1) != J[F].max(1)).any(): erros.append('triangulo ligando dois ossos')
        if c > getattr(s, 'max_cores', 128): erros.append(f'cores demais: {c}')
        sem = [o[0] for i, o in enumerate(s.ossos) if i and o[0] not in getattr(s, 'encaixes', ()) and not ((s.J4 == i) & (s.W4 > 0)).any()]      # encaixes: ossos sem malha, onde o jogo prende alguma coisa
        if sem: erros.append(f'ossos sem peca: {sem}')
        Z = P[~s.livres]
        if max(np.linalg.norm(Z[i:i + 500, None] - Z[None] * ESP, axis=2).min(1).max() for i in range(0, len(Z), 500)) > 1e-4: erros.append('malha assimetrica')
        chao = {}
        for nome, t, poses in s.anims: chao[nome] = round(min(float(s.pose_pontos(ps)[:, 1].min()) for ps in poses), 3)
        if min(chao.values()) < -.03: erros.append(f'atravessa o chao: {chao}')
        alt = float(np.ptp(P[:, 1]))
        print(f'{s.nome}: {nt} triangulos, {len(P)} vertices, {len(s.ossos)} ossos, {c} cores, textura {s.atlas[0]}x{s.atlas[1]}, {s.escala * alt:.0f} texels por altura, altura {alt:.2f}'); print('ponto mais baixo por animacao:', chao)
        print('ERROS:' if erros else 'APROVADO: 0 erros', *erros, sep='\n  ' if erros else ' '); return not erros

    def _assenta(s):
        """Em cada quadro o ponto mais baixo toca o chao; 'salto' levanta."""
        s.saltos = {}
        for _, _, poses in s.anims:
            for ps in poses:
                s.saltos[id(ps)] = float(np.max(ps.get('salto', 0))); s._prumo(ps); x, y, z = ps.get('pos', (0, 0, 0)); ps['pos'] = (x, 0, z); y = -float(s.pose_pontos(ps)[:, 1].min()); ps['pos'] = (x, y + float(np.max(ps.pop('salto', 0))), z)

    def _prumo(s, ps):
        """Desfaz a rotacao herdada dos ossos pendurados: o valor da pose vira o balanco no espaco do mundo."""
        G = {}
        for o, pai, _ in s.ossos:
            q = quat(ps.get(o, (0, 0, 0))); g = G[pai] if pai else (0, 0, 0, 1)
            if o in s.pendura: q = qmul((-g[0], -g[1], -g[2], g[3]), q); ps[o] = q
            G[o] = qmul(g, q)

    def pose_pontos(s, ps):
        M = {}; P, J = s.dados['P'], s.dados['J']; R = np.zeros_like(P); pos = {o[0]: o[2] for o in s.ossos}
        for i, (o, pai, p) in enumerate(s.ossos):
            r = matriz(ps.get(o, (0, 0, 0)))
            if pai: Rp, tp = M[pai]; M[o] = (Rp @ r, Rp @ (p - pos[pai] + V(*ps.get('~' + o, (0, 0, 0)))) + tp)
            else: M[o] = (r, p + V(*ps.get('pos', (0, 0, 0))))
            if getattr(s, 'pele', None) is None: m = J == i; R[m] = (P[m] - p) @ M[o][0].T + M[o][1]
        if getattr(s, 'pele', None) is not None:                                # todos os ossos de uma vez
            A = np.array([M[o][0] for o, _, _ in s.ossos]); b = np.array([M[o][1] - M[o][0] @ p for o, _, p in s.ossos])
            for c in range(3): j = s.J4[:, c]; R += ((A[j] @ P[..., None])[..., 0] + b[j]) * np.maximum(s.W4[:, c, None], 0)
        return R


def qmul(a, b):
    x, y, z, w = a; X, Y, Z, W = b
    return (w*X + x*W + y*Z - z*Y, w*Y - x*Z + y*W + z*X, w*Z + x*Y - y*X + z*W, w*W - x*X - y*Y - z*Z)
def vira(de, para):
    """Menor giro que leva uma direcao a outra."""
    a, b = uni(V(*de)), uni(V(*para)); q = np.r_[np.cross(a, b), 1 + a @ b]; return tuple(q / np.linalg.norm(q))
def chaves(*q):
    """Quadros-chave (tempo 0..1, pose), com chegada suave."""
    def f(t):
        i = max(0, min(len(q) - 2, sum(t >= k[0] for k in q) - 1)); (a, A), (b, B) = q[i], q[i + 1]; w = min(1, max(0, (t - a) / (b - a))); w = w * w * (3 - 2 * w); r = {}
        for o in A.keys() | B.keys():
            if o in ('pos', 'salto'): r[o] = np.array(A.get(o, np.zeros(3) if o == 'pos' else 0)) * (1 - w) + np.array(B.get(o, np.zeros(3) if o == 'pos' else 0)) * w; r[o] = tuple(r[o]) if o == 'pos' else float(r[o]); continue
            x, y = np.array(quat(A.get(o, (0, 0, 0)))), np.array(quat(B.get(o, (0, 0, 0)))); y = -y if x @ y < 0 else y; m = x * (1 - w) + y * w; r[o] = tuple(m / np.linalg.norm(m))
        return r
    return f
def quat(g):
    if len(g) == 4: return tuple(g)
    x, y, z = np.radians(g) / 2; sx, cx, sy, cy, sz, cz = np.sin(x), np.cos(x), np.sin(y), np.cos(y), np.sin(z), np.cos(z)
    return (cy * sx * cz + sy * cx * sz, sy * cx * cz - cy * sx * sz, cy * cx * sz - sy * sx * cz, cy * cx * cz + sy * sx * sz)   # Y*X*Z
def matriz(g):
    x, y, z, w = quat(g)
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])


class Tinta:
    """Uma peca sendo pintada: p = posicao 3D de cada texel, u = 0 frente .. 1 costas, v = 0 inicio .. 1 fim."""
    suave = False                                                       # True: degrade em vez de degraus
    chapada = False                                                     # True: cor sem a luz pintada, para o pos.py iluminar
    def __init__(t, p, n, u, v):
        t.p, t.n, t.u, t.v = p, n, u, v; t.x, t.y, t.z = p[..., 0], p[..., 1], p[..., 2]
        t.luz = np.full(u.shape, .64) if Tinta.chapada else .5 + .42 * (n @ LUZ); t.img = np.zeros(u.shape + (3,), np.uint8)
    def sombra(t, onde, quanto): t.luz = t.luz - quanto * onde; return t
    def cor(t, r, onde=None, luz=None):
        """Aplica uma rampa (escuro -> claro) em degraus duros."""
        L = t.luz if luz is None else np.broadcast_to(luz, t.u.shape)
        if t.suave and len(r) > 1:                                              # degrade em 28 passos, com a rampa inteira entre .12 e .92
            k = np.clip((np.floor(L * 28) / 28 - .12) / .80, 0, 1) * (len(r) - 1); a = np.minimum(k.astype(int), len(r) - 2); f = (k - a)[..., None]; c = np.round(r[a] * (1 - f) + r[a + 1] * f).astype(np.uint8)
        else: c = r[np.clip((L * len(r)).astype(int), 0, len(r) - 1)]
        m = np.ones(t.u.shape, bool) if onde is None else onde; t.img[m] = c[m]; return t
    def pelo(t, passo=(15, 11), forca=.17):
        """Tufos em V, poucos e desencontrados; nunca em fileira densa, que vira chuva de tracos."""
        h, w = t.u.shape; i, j = np.mgrid[:h, :w]; f = i // passo[1]; a = (j + f * 8 + (f * f * 3) % 5) % passo[0]; b = i % passo[1]
        t.luz = t.luz - forca * ((abs(abs(a - 4) + b - 5) < 1) & (b > 1) & (f % 3 + (j // passo[0]) % 2 != 1)); return t
    def plano(t, c, normal):
        """Coordenadas (lado, altura) num plano encostado no ponto c: serve para olho, marca, emblema."""
        nn = uni(V(*normal)); lado = uni(np.cross(V(0, 1, 0), nn)); alto = np.cross(nn, lado); d = t.p - V(*c)
        return d @ lado, d @ alto, (t.n @ nn) > 0
