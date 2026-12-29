"""Desenho do cajado ao lado do 3D, sem Blender: python olha_cajados.py modulo saida.jpg nome[,nome] [angulos]
Cada linha: desenho, cabeca ampliada em cada angulo, cajado inteiro de frente e de perfil. Imprime triangulos e densidade da textura."""
import sys, glob, importlib; from lavra import *; from concurrent.futures import ProcessPoolExecutor
def cena(a):
    mod, n, an = a; s = getattr(importlib.import_module(mod), n+'_cajado')(); m = s.monta(); V = m['V']; H = 1000; e = s.esc; pt = 1000/1024/e; c = np.array([0, V[:, 1].mean(), (s.o[1]-512)*e]); f = [x for x in sorted(glob.glob(f'{AQ}/refs/cajados/*-Cajado.png')) if n in x.lower()][0]; q = [Image.open(f).convert('RGB').crop((740, 0, 1536, 1024)).resize((777, H))]
    q += [Image.fromarray(raster.render(dict(m, V=V-c), [m['tex']]*3, g, 0, 0, pt, 777, H, contorno=1.6)) for g in an]; zz = (V[:, 2].max()+V[:, 2].min())/2; q += [Image.fromarray(raster.render(dict(m, V=V-[0, 0, zz]), [m['tex']]*3, g, 0, 0, 960/np.ptp(V[:, 2]), 400, H, contorno=1.)) for g in (0, 90)]
    o = Image.new('RGB', (sum(x.width for x in q), H), 'white'); x = 0
    for i in q: o.paste(i, (x, 0)); x += i.width
    return n, len(m['T']), round(m['dens']['uniforme'], 2), o
if __name__ == '__main__':
    mod, sai, N = sys.argv[1:4]; an = [float(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '0,45,180').split(',')]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(cena, [(mod, n, an) for n in N.split(',')]))
    for n, t, d, _ in R: print(n, t, 'triangulos, densidade', d)
    o = Image.new('RGB', (R[0][3].width, 1000*len(R)), 'white'); [o.paste(r[3], (0, 1000*i)) for i, r in enumerate(R)]; o.thumbnail((3900, 3900*len(R))); o.save(sai, quality=90)
