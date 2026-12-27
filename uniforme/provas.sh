# junta as fotos ja feitas em provas/. bash provas.sh pasta_das_fotos
D="$PWD/provas"; mkdir -p "$D"; W="$(cygpath -m "$1")"; J="python $PWD/folha.py"; A="$PWD"; cd "$1"
$J "$D/vistas_glb.jpg" 5 440 {masculino,feminino,robusto}_vistas_{frente,perfil,costas,tresquartos,tresquartos_dir}.png
$J "$D/malha.jpg" 4 460 {masculino,feminino,robusto}_malha_{frente,perfil,costas,tresquartos}.png
$J "$D/cabecas.jpg" 5 480 {masculino,feminino,robusto}_cabeca_{0,45,90,180,-45}.png
$J "$D/expressoes.jpg" 9 260 {masculino,feminino,robusto}_rosto_{neutro,meio_piscar,piscar,sorriso,boca_aberta,sorriso_aberto,bravo,triste,surpresa}_f.png
$J "$D/virar_cabeca.jpg" 4 400 {masculino,feminino,robusto}_rosto_virar_{e,d}_{f,t}.png
for n in masculino feminino robusto; do $J "$D/controles_$n.jpg" 10 170 ${n}_ctl_*.png; done
cd "$A"; python - "$W" <<'P'
import sys; from PIL import Image
S = sys.argv[1]
for n, r in (('masculino', '01-masculino'), ('feminino', '02-feminino'), ('robusto', '03-robusto')):
    a = Image.open(f'refs/{r}.jpg').convert('RGB'); I = [Image.open(f'{S}/{n}_contorno_{q}.png').convert('RGB') for q in ('frente', 'perfil', 'costas', 'tresquartos')]; h = 1024; I = [i.resize((i.width*h//i.height, h), 3) for i in I]; w = sum(i.width for i in I); a = a.resize((w, a.height*w//a.width), 3); o = Image.new('RGB', (w, a.height+h), 'white'); o.paste(a, (0, 0)); x = 0
    for i in I: o.paste(i, (x, a.height)); x += i.width
    o.save(f'provas/comparacao_{n}.jpg', quality=88)
P
