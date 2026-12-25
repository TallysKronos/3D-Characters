"""Cores dominantes da arte de uma forma: python mascotes/cores.py 001 002 ...   (hexadecimal e % da area)"""
import glob, os, sys
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'refs', 'soulmons-501', 'Formas')
for n in sys.argv[1:]:
    p = glob.glob(f'{glob.escape(R)}/{n} -*')[0]; f = [x for x in (p + '/Arte HD.webp', p + '/SoulDex.png') if os.path.exists(x)][0]; a = np.asarray(Image.open(f).convert('RGBA')); c = a[a[..., 3] > 200][:, :3]; c = c[c.max(1) > 45]
    q = Image.fromarray(c[None]).quantize(18, Image.Quantize.MEDIANCUT, kmeans=6); k = np.bincount(np.asarray(q).ravel(), minlength=18); pal = np.array(q.getpalette()[:54]).reshape(-1, 3)
    print(os.path.basename(p), ' '.join(f'{"%02x%02x%02x" % tuple(pal[i])}:{100 * k[i] // len(c)}' for i in np.argsort(-k) if k[i]))
