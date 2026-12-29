"""Regua sobre um desenho, para ler medidas: python grade.py desenho.png saida.png x0,y0,x1,y1 [ampliacao] [passo]
Os numeros vermelhos sao pontos do desenho original: use-os direto nas funcoes que medem pela prancha. Amplie 2 ou 3 vezes e leia uma parte de cada vez."""
import sys; from PIL import Image, ImageDraw, ImageFont
n, sai = sys.argv[1:3]; a = Image.open(n).convert('RGB'); x0, y0, x1, y1 = [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else (0, 0, *a.size); k = int(sys.argv[4]) if len(sys.argv) > 4 else 2; p = int(sys.argv[5]) if len(sys.argv) > 5 else 20
a = a.crop((x0, y0, x1, y1)).resize(((x1-x0)*k, (y1-y0)*k), Image.LANCZOS); d = ImageDraw.Draw(a); f = ImageFont.load_default(15); cor = lambda v: (0, 140, 255) if v % 100 == 0 else (150, 205, 255)
for x in range(-(-x0//p)*p, x1, p): d.line([((x-x0)*k, 0), ((x-x0)*k, a.height)], fill=cor(x)); [d.text(((x-x0)*k+2, y), str(x), fill=(255, 0, 0), font=f) for y in (0, a.height//2)]
for y in range(-(-y0//p)*p, y1, p): d.line([(0, (y-y0)*k), (a.width, (y-y0)*k)], fill=cor(y)); [d.text((x, (y-y0)*k+1), str(y), fill=(255, 0, 0), font=f) for x in (0, a.width//2)]
a.save(sai)
