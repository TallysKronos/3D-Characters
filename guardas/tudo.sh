# refaz os clipes dos tres (poses proprias + tecido). uso: bash tudo.sh [novos|pano|tudo]
cd "$(dirname "$0")"; for n in dario iara sargento_bento; do python anima_g.py $n ${1:-tudo} > _dados/log_$n.txt 2>&1 & done; wait; tail -qn 1 _dados/log_dario.txt _dados/log_iara.txt _dados/log_sargento_bento.txt
