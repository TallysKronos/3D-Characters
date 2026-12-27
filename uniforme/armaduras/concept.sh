# concepts de um set pelo Codex: bash concept.sh nome imagem_da_criatura
# 1) <set>_vestido.png e <set>_pecas.png em cor   2) <set>_argila.png e <set>_pecas_argila.png, feitas a partir das duas primeiras
cd "$(dirname "$0")/refs"; C=${CODEX:-codex}; command -v "$C" >/dev/null || C=$(ls "$LOCALAPPDATA"/OpenAI/Codex/bin/*/codex.exe | tail -1)
[ -s "$1_vestido.png" ] && [ -s "$1_pecas.png" ] || "$C" exec --skip-git-repo-check -s workspace-write -C . -i ../../refs/01-masculino.jpg -i "../../../mascotes/dex/pranchas/$2.png" - < "$1.pedido"
[ -s "$1_vestido.png" ] && [ -s "$1_pecas.png" ] || { echo "SEM CONCEPT $1"; exit 1; }
sed "s/SET/$1/g" argila.pedido | "$C" exec --skip-git-repo-check -s workspace-write -C . -i "$1_vestido.png" -i "$1_pecas.png" -
ls -la "$1"_*.png | cut -c24-
