#!/usr/bin/env bash
# Modelo em repouso sobre a prancha: bash mascotes/comparar.sh anubitie   (antes: python mascotes/medir.py nome ALTURA regua.png)
set -e
cd "$(dirname "$0")/.."; . ./blender.sh; n=$1; R="$(cygpath -m "$PWD" 2>/dev/null || pwd)/mascotes"
N=$(python -c "import json,sys;d=json.load(open(sys.argv[1]));sys.path.insert(0,'mascotes');dz=__import__(sys.argv[2]).m.dz;d['x'][2]=round(d['x'][2]-dz*d['escala']);print(d['escala'],d['chao'],*d['x'])" "$R/refs/$n.json" "$n")
"$B" -b --factory-startup --python-exit-code 1 --python mascotes/compara.py -- "$R/$n.glb" "$R/refs/${n}_volta.png" "$R/${n}_comparacao.png" $N 2>&1 | grep -E "COMPARA|Error|line "
