# gera uma personagem leve (ate 4.000 triangulos) sem tocar nos modelos atuais. uso: bash leve/gerar.sh [kaela|kael|bento|rubi] [vermelho|pirata|ave] [capuz|chapeu|mascara]  (chapeu so no pirata; corte feminino ou masculino conforme a personagem)
. "$(dirname "$0")/../blender.sh"
Q="${1:-kaela}"; L="$2"; A="$3"; S="${Q}_${L:-leve}${A:+_$A}"; N="${Q^} ${L:-leve}${A:+ $A}"; [ "$Q" = rubi ] && [ -z "$L" ] && L=jardineira          # a mulher nova so existe em versao leve
if [ "$Q" = kaela ] || [ "$Q" = rubi ]; then BL=cabeca_v6.blend; FO=vtuber/forma.json; else BL=$Q/$Q.blend; FO=$Q/forma.json; fi
O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; T="$(cygpath -m "$(mktemp -d)" 2>/dev/null || mktemp -d)"       # pasta nova a cada vez: nada antigo e reaproveitado
"$B" -b $BL --python-exit-code 1 --python leve/montar.py -- "$O" "$T/k.blend" $Q $L $A 2>&1 | grep -E "^(CABE|CABELO cr|MOLE|TRI|TOTAL)|Error|line "
[ -s "$T/k.blend" ] || { echo "MONTAGEM FALHOU"; exit 1; }
sed "s/NS = 88 /NS = cab['NS'] /" vtuber/exportar_vrm.py > "$T/exportar.py"; sed -i "s/^bind = lambda l: /_c = [IDX[f\"roupa_{c['nome']}_0\"] for c in CADR if c['nome'].startswith('cauda')]; _c and mola('cauda', _c, 1.1, 0, .4, .02, [])\n&/" "$T/exportar.py"; grep -q "^_c = " "$T/exportar.py" && grep -q "cab\['NS'\]" "$T/exportar.py" || { echo "o exportador mudou: ajuste leve/gerar.sh"; exit 1; }
"$B" -b "$T/k.blend" --python-exit-code 1 --python "$T/exportar.py" -- "$T/base.vrm" "$N" 2>&1 | grep -E "Error|line "
[ -s "$T/base.vrm" ] || { echo "EXPORTACAO FALHOU"; exit 1; }
python vtuber/forma.py "$T/base.vrm" $FO leve/$S.vrm || { echo "A FORMA FALHOU"; exit 1; }; cp leve/$S.vrm "$T/t.glb"; mkdir -p leve/provas
python vtuber/validar_vrm.py leve/$S.vrm | grep -vE "^ok " &
[ -z "$RAPIDO" ] || { wait; exit; }       # RAPIDO=1: so monta, exporta e valida; as provas ficam para depois
"$B" -b --factory-startup --python-exit-code 1 --python vtuber/ver_vrm.py -- "$T/t.glb" "$T" "$O/leve/provas/${S}_rosto.png" 2>&1 | grep -E "Error|line " & [ -z "$UM" ] || wait          # UM=1: uma prova por vez, para gerar duas personagens em paralelo
"$B" -b --factory-startup --python-exit-code 1 --python vtuber/poses.py -- "$T/t.glb" "$T" "$O/leve/provas/${S}_poses.png" 2>&1 | grep -E "Error|line " & wait
