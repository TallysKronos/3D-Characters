#!/bin/bash
# Refaz os NPCs, os objetos e as animacoes. uso: bash npcs/gerar.sh [nome ...]   (sem nome: os 15 e os objetos). SEM_ANIM=1 pula as animacoes (1 minuto por personagem)
cd "$(dirname "$0")/.." && mkdir -p npcs/animados npcs/provas; export OPENBLAS_NUM_THREADS=1
N="${*:-aquarintore vaelith pyrak kharven sylvara iskarel voltrix nocthar auralis nexaris luma rui locutor marta filha}"; [ $# -gt 0 ] || python npcs/objetos.py || exit 1
printf '%s\n' $N | xargs -P4 -I{} sh -c 'python npcs/{}.py || echo "FALHOU {}"'
[ -n "$SEM_ANIM" ] || printf '%s\n' $N | xargs -P4 -I{} sh -c 'python leve/animar.py npcs/{}.glb npcs/animados/{}.glb > /dev/null && echo "animado {}" || echo "FALHOU animado {}"'
case " $N " in *" filha "*) [ -n "$SEM_ANIM" ] || python npcs/tira_clipe.py npcs/animados/filha.glb carinho;; esac      # bracos curtos demais: a mao nao chega ao soulmonster
[ -n "$SEM_ANIM" ] || printf '%s\n' $N | xargs -P4 -I{} sh -c 'python npcs/passos.py {} || echo "FALHOU idle e walk {}"'      # idle e walk proprios de cada um
