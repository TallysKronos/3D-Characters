# exporta, valida e renderiza as duas provas (rosto e poses) em paralelo
B="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.1/blender.exe}"; O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; rm -f vtuber/_novo.vrm; SP="$(cygpath -m "$TEMP" 2>/dev/null || echo /tmp)/vrmtest"; mkdir -p "$SP"
"$B" -b cabeca_v6.blend --python-exit-code 1 --python vtuber/exportar_vrm.py -- vtuber/_novo.vrm "Personagem B" 2>&1 | grep -E "^VRM|Error|line" 
[ -s vtuber/_novo.vrm ] || { echo "EXPORTACAO FALHOU"; exit 1; }; mv vtuber/_novo.vrm vtuber/personagem_b.vrm; cp vtuber/personagem_b.vrm "$SP/t.glb"
python vtuber/validar_vrm.py vtuber/personagem_b.vrm | grep -vE "^ok +indices" &
"$B" -b --factory-startup --python-exit-code 1 --python vtuber/ver_vrm.py -- "$SP/t.glb" "$SP" "$O/vtuber/prova_vrm.png" 2>&1 | grep -E "^Q|Error|line " &
"$B" -b --factory-startup --python-exit-code 1 --python vtuber/poses.py -- "$SP/t.glb" "$SP" "$O/vtuber/prova_poses.png" 2>&1 | grep -E "^Q|Error|line " & wait; rm -r "$SP"; rm -f *.blend1
