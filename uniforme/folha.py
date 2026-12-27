"""junta fotos: python folha.py saida.jpg colunas largura arquivo..."""
import sys; from PIL import Image
o, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); I = [Image.open(f).convert('RGB') for f in sys.argv[4:]]; h = I[0].height*w//I[0].width; O = Image.new('RGB', (c*w, (len(I)+c-1)//c*h), 'white')
for i, a in enumerate(I): O.paste(a.resize((w, h), 3), (i % c*w, i//c*h))
O.save(o, quality=88)
