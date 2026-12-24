B="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.1/blender.exe}"; O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; for m in "$@"; do "$B" -b --python-exit-code 1 --python cabeca_v6.py -- "$O" $m > $m.log 2>&1 & done; wait
for m in "$@"; do echo "$m: $(grep -E 'Error|ERRO|FACES|PRESILHA|CABELO|line ' $m.log | tail -6)"; rm $m.log; done
