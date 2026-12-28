# Trajes de ambiente dos tamers

Três trajes para os tamers de uniforme (masculino, feminino e robusto): **mergulho**, **gelo** e **lava**. Como o [traje espacial](../traje_espacial/README.md), cada um é uma peça única e não se mistura com as armaduras. Pranchas em `refs/`, conferência em `provas/`.

| Traje | O que é | Triângulos do traje |
|---|---|---|
| `mergulho` | roupa de neoprene, máscara de vidro, cilindros e nadadeiras | 18 mil |
| `gelo` | casaco com gola de pelo, lenço, mitenes, mochila com colchonete | 18 mil |
| `gelo_capuz` | o mesmo, com o capuz erguido e óculos de neve | 20 mil |
| `lava` | roupa escura com frisos laranja, capa curta, capacete com lanterna e visor âmbar, reator nas costas | 19 mil |
| `lava_sem_capacete` | o mesmo, sem o capacete | 14 mil |

## Arquivos

- `saida/<traje>/<tamer>_vestido.glb`: tamer já vestido, com os 34 clipes. É o jeito mais simples de usar.
- `saida/<traje>/<tamer>_traje.glb`: só o traje, no esqueleto do tamer e sem clipes. Ligue ao esqueleto e esconda as malhas de `extras.esconde`.
- `<traje>.py`: o modelo. `comum.py`: o que os três usam. `previa.py`: imagem rápida sem Blender. `exporta.py`: gera os dois arquivos. `mede.py`: diz em quais clipes a mão entra na cabeça ou o pé entra no chão.

        python previa.py lava feminino saida.png 0,45,90,180
        python exporta.py lava feminino
        python mede.py lava feminino

Os scripts usam a oficina de `../traje_espacial/traje.py`: mudou lá, gere e confira estes também.

## Vidro

`Traje_vidro` (mergulho e lava) é transparente: desenhe depois do resto e sem a casca de contorno, igual ao traje espacial. A lente dos óculos de neve é pintada, não é transparente. A lanterna e a pilha do reator são cor pintada: não emitem luz.

`Traje_cabelo` aparece quando a máscara, o capuz ou o capacete mexe no cabelo do tamer.

## Limites conhecidos

- `rolar`: a mão entra no capacete ou no capuz por instantes (12 a 15 cm no masculino e no feminino). Na máscara, 3 a 4 cm.
- Clipes de foto: a mão entra cerca de 2 cm no capacete de lava.
- `captura`, no robusto: 2 a 3 cm por instantes, no mergulho e na lava.
- Nadadeiras: descem até 2 cm no chão ao andar, correr e fazer carinho, e atravessam a parede em `escalar`. Não há clipe de nadar.
- Não testado no jogo, nem com os acessórios.
