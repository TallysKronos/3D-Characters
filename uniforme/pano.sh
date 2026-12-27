# refaz pano e colisoes (e mede) sem rodar o motor: bash pano.sh [so=clipe ...]
for n in masculino feminino robusto; do (python animar.py $n so_pano "$@" > _dados/${n}_an.txt 2>&1 && python medir.py $n > _dados/${n}_med.txt 2>&1 || tail -3 _dados/${n}_an.txt) & done; wait; cat _dados/*_med.txt
