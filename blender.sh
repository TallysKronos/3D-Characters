# acha o Blender; use com: . "$(dirname "$0")/blender.sh" (a variavel BLENDER tem prioridade)
B="${BLENDER:-}"
if [ -z "$B" ]; then for v in 5.3 5.1; do p="/c/Program Files/Blender Foundation/Blender $v/blender.exe"; [ -x "$p" ] && { B="$p"; break; }; done; fi
command -v "$B" >/dev/null 2>&1 || { echo "ERRO: Blender 5.3 ou 5.1 nao encontrado. Defina a variavel BLENDER com o caminho do executavel."; exit 1; }
