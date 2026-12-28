# concepts de um set pelo Codex: bash concept.sh nome imagem_da_criatura [conceito.jpg]     (imagem: numero em mascotes/dex/pranchas ou caminho)
# 1) <set>_vestido.png e <set>_pecas.png em cor   2) <set>_argila.png e <set>_pecas_argila.png, feitas a partir das duas primeiras
cd "$(dirname "$0")/refs"; C=${CODEX:-codex}; command -v "$C" >/dev/null || C=$(ls -t "$LOCALAPPDATA"/OpenAI/Codex/bin/*/codex.exe | head -1)
M="../../../mascotes/dex/pranchas/$2.png"; [ -f "$M" ] || M="$2"; X=(-i ../../refs/01-masculino.jpg); [ -n "$3" ] && X+=(-i "$3"); X+=(-i "$M")
[ -s "$1_vestido.png" ] && [ -s "$1_pecas.png" ] || "$C" exec --skip-git-repo-check -s workspace-write -C . "${X[@]}" - < "$1.pedido"
[ -s "$1_vestido.png" ] && [ -s "$1_pecas.png" ] || { echo "SEM CONCEPT $1"; exit 1; }
[ -s "$1_argila.png" ] && [ -s "$1_pecas_argila.png" ] || sed "s/SET/$1/g" argila.pedido | "$C" exec --skip-git-repo-check -s workspace-write -C . -i "$1_vestido.png" -i "$1_pecas.png" -
ls -la "$1"_*.png | cut -c24-
