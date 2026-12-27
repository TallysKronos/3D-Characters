#!/bin/bash
# gera os tres e as folhas de comparacao, em paralelo. bash roda.sh pasta [nomes]
S="$1"; shift; for n in ${@:-iara sargento_bento dario}; do (python guarda.py $n 2>&1 | tail -4 && python ver.py $n corpo "$S" && python ver.py $n cara "$S") & done; wait
