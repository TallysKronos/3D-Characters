"""Prancha de poses em cima, o 3D nos mesmos momentos embaixo:
python prancha.py saida.png 030_alvacordo ataque 0,.24,.40,.46,.62,.84 [prancha=dex/pranchas/030_ataque.png] [L=300] [giro=-90]
Os tempos vao de 0 a 1, um por pose. giro=-90: perfil olhando para a direita, como as pranchas."""
import importlib, os, sys
import numpy as np
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']

def fileira(nome, anim, tempos, L=300, giro=-90.):
    from foto import desenha
    m = importlib.import_module(nome).m; m.prepara(); ps = next(x[2] for x in m.anims if x[0] == anim); P = m.dados['P']; H = float(P[:, 1].max()); X = [m.pose_pontos(ps[round(t * (len(ps) - 1))]) for t in tempos]; R = max(1.60 * H, 2.08 * max(float(np.abs(x[:, 2 if abs(giro) == 90 else 0]).max()) for x in X)); f = Image.new('RGB', (len(tempos) * L, L)); d = ImageDraw.Draw(f)
    for c, t in enumerate(tempos): f.paste(Image.fromarray(desenha(m, m.pose_pontos(ps[round(t * (len(ps) - 1))]), giro, L, L / R, R * .42)), (c * L, 0)); d.text((c * L + 6, 6), f'{c + 1}  t={t:g}', fill='white')
    ch = L / 2 + R * .42 * L / R; d.line([(0, ch), (f.width, ch)], fill=(150, 150, 160), width=2); return f

if __name__ == '__main__':
    s, nome, anim, ts, *o = sys.argv[1:]; op = dict(x.split('=') for x in o); ts = [float(x) for x in ts.split(',')]
    b = fileira(nome, anim, ts, int(op.get('L', 300)), float(op.get('giro', -90))); p = Image.open(op.get('prancha', f'{AQUI}/dex/pranchas/{nome[:3]}_{anim}.png')).convert('RGB'); p = p.resize((b.width, p.height * b.width // p.width), Image.LANCZOS)
    f = Image.new('RGB', (b.width, p.height + b.height)); f.paste(p, (0, 0)); f.paste(b, (0, p.height)); f.save(s)
