"""Regua sobre a prancha: python npcs/regua.py nome saida.png x0 y0 x1 y1 [escala] [passo] [x0 y0 x1 y1 ...mais recortes]. Numeros em pixels da prancha."""
import sys, os
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__))
def corta(nome, r, k, passo):
    x0, y0, x1, y1 = r; im = Image.open(f'{AQUI}/refs/{nome}.png').convert('RGB').crop(r).resize((int((x1-x0)*k), int((y1-y0)*k)), 3); d = ImageDraw.Draw(im)
    for x in range((x0//passo+1)*passo, x1, passo): d.line([((x-x0)*k, 0), ((x-x0)*k, im.height)], fill=(255, 0, 0) if x % (passo*5) == 0 else (255, 150, 150)); d.text(((x-x0)*k+2, 1), str(x), fill=(200, 0, 0))
    for y in range((y0//passo+1)*passo, y1, passo): d.line([(0, (y-y0)*k), (im.width, (y-y0)*k)], fill=(0, 0, 255) if y % (passo*5) == 0 else (150, 180, 255)); d.text((2, (y-y0)*k), str(y), fill=(0, 0, 200))
    return im
if __name__ == '__main__':
    n, s = sys.argv[1:3]; v = [float(a) for a in sys.argv[3:]]; k, p = v[0], int(v[1]); R = [tuple(int(a) for a in v[i:i+4]) for i in range(2, len(v), 4)]; I = [corta(n, r, k, p) for r in R]
    o = Image.new('RGB', (sum(i.width for i in I)+8*(len(I)-1), max(i.height for i in I)), (0, 0, 0)); x = 0
    for i in I: o.paste(i, (x, 0)); x += i.width+8
    o.save(s)
