# Armaduras dos tamers

Sets inspirados em Soulmonsters, em cinco peças que se usam juntas, sozinhas ou misturadas: capacete, peitoral, calça, luvas e botas. Servem nos três tamers de uniforme (masculino, feminino e robusto).

| Set | Criatura | Concept e argila | 3D |
|---|---|---|---|
| Brasalvor | 967 | pronto | pronto, aprovado |
| Umbrasol | 966 | pronto | APROVADO |
| Ferruguelra | 1000 | pronto | APROVADO |
| Ceralume | 996 | pronto | APROVADO |
| Basalto | Tigre de Basalto, opus-22 nº 16 | prancha da pessoa + vistas no Codex | APROVADO |
| Pastor | Lobo-Pastor, 1053 provisório | prancha da pessoa + vistas no Codex | APROVADO |
| Vitarraia | Vitarraia, opus-22 nº 10 | prancha da pessoa + vistas no Codex | APROVADO |

## Arquivos

- `refs/`: desenhos em cor e em argila, e os pedidos usados. `bash concept.sh nome imagem_da_criatura` gera os quatro desenhos de um set.
- `forja.py`: ferramentas comuns (superfícies do corpo, placas, tubos, mechas, pintura chapada).
- `brasalvor.py`, `umbrasol.py`, `ferruguelra.py`, `ceralume.py`: as cinco peças de cada set.
- `basalto.py`, `pastor.py`, `vitarraia.py`: sets feitos a partir das pranchas da pessoa (`refs/*_conceito.jpg`; passe a prancha como terceiro argumento do `concept.sh`).
- `placas.py`: ferramentas desses três sets (régua entre corpos, abas, folhas, escamas, lã, máscara, chifres).
- `materia.py`: os materiais (ouro, metal, couro, tecido, pelo, lã, osso, pedra, folha, cera, laca, seda, membrana), cada um com sua sombra e seu brilho, mais a sombra que uma peça joga na outra dentro do mesmo arquivo.
- `materiais.py`: tabela que diz de que material é cada peça de cada set. `exporta.py` e `previa.py` já usam; acrescente `liso` para a versão antiga, de uma cor e uma sombra. O Basalto tem ajustes próprios em `basalto_mat.py`.
- Set novo: acrescente uma linha em `materiais.py`. O que não estiver na tabela sai como laca.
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
- Os dois lados do corpo usam a mesma textura. Desenho em placa curva precisa de textura plana (`laje(segue=True)`): mapeado em anéis, ele sai quebrado no lado espelhado. Confira os dois braços.
- Peça centrada no rosto (máscara) se mede a partir de `M.cab.X0`: a cabeça do masculino não está no zero.

## Roupas dos Campos da Alma

Rabbito Retalho, Noveloz, Lanico e Fedim (`rabbito.py`, `noveloz.py`, `lanico.py`, `fedim.py`), nas mesmas cinco peças e nos três corpos. O kit de pano está em `roupa.py`: pele, camisa, calção, tênis, cadarço, laço, tiara e gorro.

- Roupa mostra pele. Braço, canela e dedos entram na própria peça, na cor de cada tamer.
- `ESCONDE` no arquivo do set troca o que a peça esconde: a luva curta esconde só a mão, e a manga do uniforme continua.
- `COS` separa o cós com laço numa malha solta (`<set>_cos`). O arquivo da calça diz em `extras.cos.so_com` com quais peitorais ela aparece. Com o casaco do uniforme ou uma armadura, o jogo deve escondê-la, senão ela fura a saia.
- `MATERIAIS` no arquivo do set é a tabela de materiais dele.
- Sola clara: use `desvira`. A tampa de baixo do `solado2` nasce virada para dentro e aparece como um buraco preto.
