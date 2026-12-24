# recorta a presilha de gato de refs_b/cabelo_frente.png com um contorno escuro em volta -> camadas/gato.png
from PIL import Image, ImageFilter; import numpy as np
a = np.array(Image.open('refs_b/cabelo_frente.png').convert('RGB')).astype(int)[232:402, 886:1050]
g = a[..., 1] > a[..., 0]+25; f = np.array(Image.fromarray((g*255).astype('uint8')).filter(ImageFilter.MaxFilter(9))) > 0
c = np.where(g[..., None], a, [42, 19, 12]); o = np.dstack([c, f*255]).astype('uint8')
Image.fromarray(o, 'RGBA').resize((492, 510), Image.LANCZOS).save('camadas/gato.png')
