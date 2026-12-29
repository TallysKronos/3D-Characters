# desenhos dos cajados pelo Codex: bash concept.sh 01-Noctiluna [...]     le <nome>.pedido, grava <nome>-Cajado.png e <nome>-Cajado-Argila-6-vistas.png
cd "$(dirname "$0")"; C=${CODEX:-codex}; command -v "$C" >/dev/null || C=$(ls -t "$LOCALAPPDATA"/OpenAI/Codex/bin/*/codex.exe | head -1)
for n in "$@"; do
  [ -s "$n-Cajado.png" ] && [ -s "$n-Cajado-Argila-6-vistas.png" ] || "$C" exec --skip-git-repo-check -s workspace-write -C . -i "../../../armaduras/refs/mage-10/$n.png" -i ../02-Mata-e-Veu.png - < "$n.pedido"
  [ -s "$n-Cajado.png" ] && [ -s "$n-Cajado-Argila-6-vistas.png" ] && echo "OK $n" || echo "SEM $n"
done
