"""Folha geral: os 15 NPCs na mesma escala, a 40 graus e de frente. Usa as provas ja geradas. uso: python npcs/folha.py"""
import os, re; from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); N = 'aquarintore vaelith pyrak kharven sylvara iskarel voltrix nocthar auralis nexaris luma rui locutor marta filha'.split(); o = Image.new('RGB', (5*480, 3*600), (232, 232, 236)); d = ImageDraw.Draw(o)
for k, n in enumerate(N):
    alt = float(re.search(r"Npc\('\w+', ([\d.]+)", open(f'{A}/{n}.py', encoding='utf8').read())[1]); im = Image.open(f'{A}/provas/{n}_corpo.png'); h = im.height; e = 560*(alt/1.86)*(h/(h-25))/h; x, y = k % 5*480, k//5*600
    for a, b, c in ((430, 860, 0), (2220, 2600, 225)): q = im.crop((a, 0, b, h)); q = q.resize((round(q.width*e), round(h*e)), 1); o.paste(q, (x+c+(240-q.width)//2, y+590-q.height))
    d.text((x+8, y+6), f'{n}  {alt:.2f} m', (70, 60, 80))
o.save(A+'/provas/folha.png')
