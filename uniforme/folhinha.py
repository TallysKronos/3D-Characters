"""junta varias imagens: python folhinha.py saida.jpg colunas lado arquivos..."""
import sys
from PIL import Image, ImageDraw
import os
o, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]; W = Image.new('RGB', (w*c, w*((len(fs)+c-1)//c)), 'white')
for i, f in enumerate(fs): im = Image.open(f).convert('RGB').resize((w, w)); ImageDraw.Draw(im).text((4, 4), os.path.basename(f)[:-4], fill=(0, 0, 0)); W.paste(im, (i % c*w, i//c*w))
W.save(o, quality=90); print(o, len(fs))
