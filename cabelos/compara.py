"""Prancha desenhada em cima, 3D embaixo. uso: python cabelos/compara.py prancha.png personagem_cabelo saida.png"""
import sys, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prontos'); a = Image.open(sys.argv[1]).convert('RGB'); b = Image.open(os.path.join(D, f'_cat_{sys.argv[2]}.png')).convert('RGB').resize(a.size, Image.LANCZOS)
o = Image.new('RGB', (a.width, 2*a.height)); o.paste(a, (0, 0)); o.paste(b, (0, a.height)); o.save(sys.argv[3])
