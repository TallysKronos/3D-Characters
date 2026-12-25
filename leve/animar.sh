#!/bin/bash
# Refaz as animacoes. uso: bash leve/animar.sh [filtro]   ex.: bash leve/animar.sh kael   (sem filtro: todas)
cd "$(dirname "$0")/.." && mkdir -p leve/animados
ls leve/*.vrm | grep -v tatu | grep "${1:-}" | sed 's#.*/##;s#.vrm##' | xargs -P4 -I{} sh -c 'python leve/animar.py leve/{}.vrm leve/animados/{}.glb > /dev/null && echo "ok {}" || echo "FALHOU {}"'
