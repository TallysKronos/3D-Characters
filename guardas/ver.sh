# gera e mostra ao lado da prancha: bash ver.sh pasta nome [nome ...]
cd "$(dirname "$0")"; O="$1"; shift
for n in "$@"; do (python gerar.py $n 2>&1 | tail -4; for q in corpo cara; do python gerar.py $n ver "$O" $q 2>&1 | tail -3 & done; wait) & done; wait
