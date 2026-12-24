#!/usr/bin/env bash
# Gera, confere e fotografa um mascote: bash mascotes/gerar.sh bandeiro
set -e
cd "$(dirname "$0")/.."; source ./blender.sh
python "mascotes/$1.py"
"$B" -b --factory-startup --python-exit-code 1 --python mascotes/prova.py -- "mascotes/$1.glb" 2>&1 | grep -E "PROVA|Error|line " 
test -f "mascotes/$1_prova.png"
