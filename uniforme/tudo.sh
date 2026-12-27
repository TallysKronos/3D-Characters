# faz tudo: malha, animacoes, .blend/.glb/.vrm e fotos (3 processos por vez; uns 6 min). bash tudo.sh "modos do prova.py" pasta_das_fotos [sem_motor]
# sem_motor: aproveita as poses ja calculadas. Serve quando so mudou cabelo, rosto ou pintura; mudou corpo ou roupa, rode sem isso
. ../blender.sh; W="$(cygpath -m "$2")"; T="masculino feminino robusto"; bl() { "$B" -b --factory-startup --python-exit-code 1 "$@" 2>&1 | grep -E "^GLB|^CONFERE|^IGUAIS|Error|line "; }
for n in $T; do python gerar.py $n > /dev/null & done; wait
[ "$3" = sem_motor ] || { for n in $T; do python animar.py $n so_poses > _dados/${n}_motor.txt 2>&1 & done; wait; }
bash pano.sh
for n in $T; do bl --python montar.py -- $n & done; wait
for n in $T; do bl --python iguais.py -- $n & done; wait
for m in $1; do for n in $T; do bl --python prova.py -- $n "$W" $m & done; wait; done
