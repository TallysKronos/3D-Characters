"""Gera tudo em paralelo: python gera.py armas|objetos|itens|cenario|natureza|coleta|masmorra|fazenda|marco|transporte [filtro]   -> saida/<tipo>/<nome>.glb (itens e coleta: tambem saida/icones/<nome>.png), _prova/<grupo>.jpg e mapas/<base>.png"""
import sys, importlib, time; from concurrent.futures import ProcessPoolExecutor; from kit import *
def um(a):
    mod, i, ang, l, h = a; o = importlib.import_module(mod).todas()[i](); o.monta(); arq = o.grava()
    if mod.endswith(('itens', 'cenario', 'natureza', 'coleta', 'masmorra', 'fazenda', 'marco', 'transporte')): i = o.icone(arq=f'{AQ}/saida/icones/{o.nome}.png' if mod.endswith(('itens', 'coleta')) else None).resize((l, l), Image.LANCZOS); b = Image.new('RGB', (l, h), '#e8ecf2'); b.paste(i, (0, 0), i); return o.nome, '', len(o.m['T']), os.path.getsize(arq)//1024, np.asarray(b)
    return o.nome, o.tipo, len(o.m['T']), os.path.getsize(arq)//1024, o.foto(ang, l, h, alto=0. if mod.endswith('armas') else 24.)
if __name__ == '__main__':
    g = sys.argv[1]; fi = sys.argv[2] if len(sys.argv) > 2 else ''; t0 = time.time(); M = importlib.import_module('receitas_'+g); n = len(M.todas()); l, h = (230, 350) if g == 'armas' else (200, 232) if g == 'itens' else (270, 300) if g in ('cenario', 'natureza', 'coleta', 'masmorra', 'fazenda', 'marco', 'transporte') else (300, 280); ang = (22,) if g == 'armas' else (28,)
    for k, c in vars(M).items():
        if isinstance(c, type) and issubclass(c, Base) and c.AREAS: guia(c, f'{AQ}/mapas/{k.lower()}.png', k)
    with ProcessPoolExecutor(8) as ex: R = [r for r in ex.map(um, [('receitas_'+g, i, ang, l, h) for i in range(n)]) if fi in r[0]+'_'+r[1]]
    R.sort(key=lambda r: r[1]) if g == 'armas' else None; co = dict(armas=5, itens=10, cenario=8, natureza=10, coleta=10, masmorra=10, fazenda=12, marco=10, transporte=10).get(g, 6); w, al = R[0][4].shape[1], R[0][4].shape[0]; im = Image.new('RGB', (w*min(co, len(R)), al*-(-len(R)//co)), '#e8ecf2'); d = ImageDraw.Draw(im)
    for i, r in enumerate(R): im.paste(Image.fromarray(r[4]), (i % co*w, i//co*al)); d.text((i % co*w+w/2, i//co*al+al-3), f'{r[1]} {r[0]}'.strip(), font=fonte(14 if g == 'itens' else 16), fill='#3b2140', anchor='mb', stroke_width=3, stroke_fill='#e8ecf2')
    os.makedirs(f'{AQ}/_prova', exist_ok=True); im.save(f'{AQ}/_prova/{g}.jpg', quality=92); print(len(R), 'itens em', round(time.time()-t0, 1), 's; triangulos', min(r[2] for r in R), 'a', max(r[2] for r in R), '; KB', min(r[3] for r in R), 'a', max(r[3] for r in R))
