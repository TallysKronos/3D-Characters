# exporta a base, aplica a forma dos sliders (forma.json), valida e renderiza as duas provas (rosto e poses) em paralelo. uso: [PERSONAGEM=kael] bash vtuber/tudo.sh
. "$(dirname "$0")/../blender.sh"
if [ "${PERSONAGEM:-b}" = b ]; then BL=cabeca_v6.blend; D=vtuber; V=personagem_b; N="Personagem B"; else BL=$PERSONAGEM/$PERSONAGEM.blend; D=$PERSONAGEM; V=$PERSONAGEM; N="${PERSONAGEM^}"; fi
O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; rm -f $D/_novo.vrm; SP="$(cygpath -m "$TEMP" 2>/dev/null || echo /tmp)/vrmtest_$V"; mkdir -p "$SP"
"$B" -b $BL --python-exit-code 1 --python vtuber/exportar_vrm.py -- $D/_novo.vrm "$N" 2>&1 | grep -E "^VRM|Error|line" 
[ -s $D/_novo.vrm ] || { echo "EXPORTACAO FALHOU"; exit 1; }; mv $D/_novo.vrm $D/base.vrm
python vtuber/forma.py $D/base.vrm $D/forma.json $D/$V.vrm || { echo "A FORMA ($D/forma.json) FALHOU"; exit 1; }; cp $D/$V.vrm "$SP/t.glb"
python vtuber/validar_vrm.py $D/$V.vrm | grep -vE "^ok +indices" &
"$B" -b --factory-startup --python-exit-code 1 --python vtuber/ver_vrm.py -- "$SP/t.glb" "$SP" "$O/$D/prova_vrm.png" 2>&1 | grep -E "^Q|Error|line " &
"$B" -b --factory-startup --python-exit-code 1 --python vtuber/poses.py -- "$SP/t.glb" "$SP" "$O/$D/prova_poses.png" 2>&1 | grep -E "^Q|Error|line " & wait; rm -r "$SP"; rm -f *.blend1 $D/*.blend1
