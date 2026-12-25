"""Junta as fotos de catalogo.sh numa prancha. uso: python cabelos/junta.py saida.png nome,nome [largura]  (linhas = cabelo x personagem; colunas = frente, 45, perfil, costas)
     python cabelos/junta.py catalogo   (grava cabelos/catalogo_<personagem>.png: os 30 cabelos, frente + 45 graus)"""
import sys, os
from PIL import Image, ImageDraw
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prontos'); 
if sys.argv[1] == 'catalogo':
    TODOS = 'raspadinho degrade moicano espetado cachinhos dreads lateral para_tras tigela meio repicado franja_longa black ondulado mullet mullet_repartido liso_longo ondulado_longo rabo_lateral coque liso_extra selvagem tranca antena wolf rabo_alto hime topete assimetrico samurai'.split()
    for p in ('b', 'kael', 'bento'):
        o = Image.new('RGB', (5*640, 6*400), 'white'); d = ImageDraw.Draw(o)
        for i, n in enumerate(TODOS):
            f = Image.open(os.path.join(D, f'_cat_{p}_{n}.png')).convert('RGB'); q = f.height; f = f.crop((0, 0, 2*q, q)); w = int(q*.76); c = Image.new('RGB', (2*w, q)); [c.paste(f.crop((k*q+(q-w)//2, 0, k*q+(q-w)//2+w, q)), (k*w, 0)) for k in (0, 1)]
            c = c.resize((630, 414), Image.LANCZOS).crop((0, 0, 630, 390)); x, y = i % 5*640+5, i//5*400+5; o.paste(c, (x, y)); d.text((x+8, y+4), n, fill=(190, 40, 40), font_size=24)
        o.save(os.path.join(D, '..', f'catalogo_{p}.png'))
    sys.exit()
nomes = sys.argv[2].split(','); L = int(sys.argv[3]) if len(sys.argv) > 3 else 0
linhas = []
for n in nomes:
    fs = [Image.open(os.path.join(D, f'_cat_{p}_{n}.png')).convert('RGB') for p in ('b', 'kael', 'bento')]; w = sum(f.width for f in fs); im = Image.new('RGB', (w, fs[0].height), 'white'); x = 0
    for f in fs: im.paste(f, (x, 0)); x += f.width
    ImageDraw.Draw(im).text((8, 6), n, fill=(200, 30, 30), font_size=30); linhas.append(im)
o = Image.new('RGB', (linhas[0].width, sum(i.height for i in linhas)), 'white'); y = 0
for i in linhas: o.paste(i, (0, y)); y += i.height
if L: o = o.resize((L, o.height*L//o.width), Image.LANCZOS)
o.save(sys.argv[1])
