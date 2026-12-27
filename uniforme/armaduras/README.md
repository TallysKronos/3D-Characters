# Armaduras dos tamers

Sets inspirados em Soulmonsters, em cinco peças que se usam juntas, sozinhas ou misturadas: capacete, peitoral, calça, luvas e botas. Servem nos três tamers de uniforme (masculino, feminino e robusto).

| Set | Criatura | Concept e argila | 3D |
|---|---|---|---|
| Brasalvor | 967 | pronto | pronto, aprovado |
| Umbrasol | 966 | pronto | pronto, aguardando avaliação |
| Ferruguelra | 1000 | pronto | pronto, aguardando avaliação |
| Ceralume | 996 | pronto | pronto, aguardando avaliação |

## Arquivos

- `refs/`: desenhos em cor e em argila, e os pedidos usados. `bash concept.sh nome imagem_da_criatura` gera os quatro desenhos de um set.
- `forja.py`: ferramentas comuns (superfícies do corpo, placas, tubos, mechas, pintura chapada).
- `brasalvor.py`, `umbrasol.py`, `ferruguelra.py`, `ceralume.py`: as cinco peças de cada set.
- `oficio.py`: peças que se repetem entre os sets (asas, leques, cera, saia, pano da frente, luva, bota, garras).
- `vitrine.py`: as cinco peças soltas numa imagem.
- `previa.py`: imagem rápida, sem Blender. `python previa.py brasalvor feminino saida.png capacete,luvas 0,45,90,180`
- `exporta.py`: gera os arquivos do jogo. `python exporta.py brasalvor feminino`; acrescente `base` se o uniforme ou as animações mudarem, ou `so=luvas` para refazer só uma peça.

## Como o jogo veste

1. Carregue `saida/base/<tamer>.glb`: é o tamer com as 34 animações e o uniforme separado em malhas (`Casaco`, `Bolsa`, `Punhos`, `Calca`, `Maos`, `Botas`, `Cabelo`, `Rosto`).
2. Carregue `saida/<set>/<tamer>/<peca>.glb` e ligue a malha ao esqueleto do tamer. Os ossos têm os mesmos nomes e a mesma ordem; a peça não traz animação.
3. Esconda as malhas listadas em `extras.esconde` da peça.

| Peça | Esconde |
|---|---|
| capacete | Cabelo (o arquivo traz o cabelo do tamer já arrumado para o elmo) |
| peitoral | Casaco, Punhos, Bolsa |
| calca | Calca, Bolsa |
| luvas | Maos, Punhos |
| botas | Botas |

## Regras para os próximos sets

- O que passa da cintura para baixo fica por fora da saia do casaco e usa os ossos dela: assim a calça serve com o uniforme e com o peitoral.
- O peitoral traz a própria manga e um punho simples, que cabe dentro da luva.
- Aba e pano soltos precisam de verso (`verso`), senão somem quando vistos por trás.
- Medir pela argila, em relação ao olho, ao pescoço e ao cinto, para valer nos três corpos.
- Primeiro o desenho em cor, depois a argila, mostrar, e só então o 3D.
- Pano fino (asa, barbatana) sai de `folha`, com os dois lados separados: colados, o contorno do jogo aparece preto por cima da cor. A prévia não mostra esse defeito; confira no Blender com `filme.py`.
- Peça dura presa num ponto (garra, lampião, engrenagem) leva um peso só para a peça inteira.
- Saia com avesso precisa das mesmas alturas de pontos dos dois lados, senão as camadas se cruzam quando a perna sobe.
