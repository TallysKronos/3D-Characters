#!/bin/bash
# Refaz as animacoes. uso: bash leve/animar.sh [filtro]   ex.: bash leve/animar.sh kael   (sem filtro: todas)
cd "$(dirname "$0")/.." && mkdir -p leve/animados
ls leve/*.vrm | grep -v tatu | grep "${1:-}" | sed 's#.*/##;s#.vrm##' | xargs -P4 -I{} sh -c 'python leve/animar.py leve/{}.vrm leve/animados/{}.glb > /dev/null && echo "ok {}" || echo "FALHOU {}"'
# os clipes de tirar foto (uniforme/foto.py) entram por cima, em todos os arquivos dos tamers refeitos
ls leve/*.vrm | grep -v tatu | grep "${1:-}" | sed 's#.*/##;s#_.*##' | sort -u | xargs -P2 -I{} sh -c '{ [ -f uniforme/_dados/{}_camera.json ] || python uniforme/camera.py {} mede; python uniforme/foto_leve.py {}; } > /dev/null && echo "ok foto {}" || echo "FALHOU foto {}"'
