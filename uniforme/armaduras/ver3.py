"""Folha rapida, sem Blender: python ver3.py set saida.jpg [angulos] [so=peca,peca]   -> desenho do masculino e os tres corpos lado a lado"""
import sys, glob, subprocess, os; from PIL import Image
N = {'tomoeryu': 1, 'rabiolava': 2, 'najarcal': 3, 'lupregente': 4, 'raiatar': 5, 'aurorastro': 6, 'bradamara': 7, 'velocista': 8, 'chaspiral': 9, 'etrusvara': 10}
N2 = {'dobracula': 1, 'dragao_espacial': 2, 'eonaxis': 3, 'bicavela': 4, 'nevagume': 5, 'cidraco': 6, 'tufanocorte': 7, 'vespergume': 8, 'vespardo': 9, 'anubitie': 10}     # refs/dobracula-e-companhia
N3 = {'noctiluna': 1, 'conde': 2, 'verdestrama': 3, 'alvorraia': 4, 'canticripta': 5, 'coroabissal': 6, 'eclipsarro': 7, 'hipolanterna': 8, 'runalce': 9, 'vortentaculo': 10}     # refs/mage-10
if __name__ == '__main__':
    st, sai = sys.argv[1:3]; an = sys.argv[3] if len(sys.argv) > 3 and '=' not in sys.argv[3] else '0,90,180'; so = [a[3:] for a in sys.argv if a.startswith('so=')]; qs = [a[2:].split(',') for a in sys.argv if a.startswith('n=')]; ns = qs[0] if qs else ['masculino', 'feminino', 'robusto']; ps = [subprocess.Popen([sys.executable, 'previa.py', st, n, f'{sai}.{n}.png', so[0] if so else '-', an]+[a for a in sys.argv if a.startswith('zoom=')]) for n in ns]; assert not any(p.wait() for p in ps)
    I = [Image.open(f'{sai}.{n}.png').convert('RGB') for n in ns]; f = [x for x in glob.glob(f'refs/outras-areas/{N[st]:02d}-*.png' if st in N else f'refs/mage-10/{N3[st]:02d}-*.png' if st in N3 else f'refs/dobracula-e-companhia/{N2[st]:02d}-*.png')]; c = Image.open([x for x in f if 'Argila' not in x][0]).convert('RGB'); a = Image.open([x for x in f if 'Argila' in x][0]).convert('RGB'); h = I[0].height
    o = Image.new('RGB', (I[0].width+(c.width*h//c.height if ns == ['masculino'] else 0), h*len(I)), 'white')
    for i, x in enumerate(I): o.paste(x, (0, i*h)); 
    if ns == ['masculino']: o.paste(c.resize((c.width*h//c.height, h)), (I[0].width, 0))
    o.save(sai, quality=90); print(o.size); [os.remove(f'{sai}.{n}.png') for n in ns]
