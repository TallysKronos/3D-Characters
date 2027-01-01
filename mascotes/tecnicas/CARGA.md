# Carga: quatro patas que levam louça

Base das animações da família Loucatlas (1071 a 1074). Motor: `carga.py`, em cima de `ave.py` e `anima.Pernas`. Medida: `ferramentas/fluidez_carga.py` e `ferramentas/fluidez_ave.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei medida de animal de carga andando com peso nem do balanço do corpo da tartaruga. Confira na fonte antes de usar algo daqui como fato.

## O que o animal faz e como virou movimento

| No animal | No modelo |
| --- | --- |
| O elefante mantém a sequência lateral em toda velocidade e nunca tira os quatro pés do chão ([Hutchinson 2006](https://cob.silverchair.com/jeb/article/209/19/3812/16362/The-locomotor-kinematics-of-Asian-and-African)) | `marcha`: trás, frente do mesmo lado, trás do outro lado, frente do outro lado. O Louçatlas não pula nem na vitória |
| A pata do elefante cede ao pisar e amortece o choque ([PMC2872429](https://pmc.ncbi.nlm.nih.gov/articles/PMC2872429)) | O corpo assenta um pouco a cada apoio e no fim do golpe |
| Bicho lento, como a tartaruga, deixa cada pé no chão por cerca de 0,8 do ciclo ([RVC](https://rvc-repository.worktribe.com/OutputFile/1390551)) | Apoio de 0,72 a 0,75 no Praterrante e no Louçatlas |
| Quando o chão foge, o gato corrige com as quatro patas ao mesmo tempo, em dezenas de milésimos de segundo ([Ting e Macpherson 2004](https://scholarblogs.emory.edu/neuromechanicslab/files/2024/06/Ting-and-Macpherson-2004.pdf)) | Nas reações, o corpo cede primeiro e as patas compensam logo depois |
| Prato que gira resiste a tombar, e mais ainda se girar depressa ([giro de pratos](https://en.wikipedia.org/wiki/Plate_spinning)) | Pratos do Travessal nivelados, com bamboleio pequeno que corre em volta do eixo. Na reação, o pulso acelera e o bamboleio some |

**Escolhas nossas, sem fonte confirmada:** duração dos passos, quanto a louça se nivela, velocidade dos pratos e a força que puxa a ervilha para o meio. Os pratos do Louçatlas flutuam: não há animal para copiar.

## A ervilha rola de verdade

`_ervilha` calcula a aceleração e a inclinação do prato em cada quadro. A bola fica para trás, sobe a beira e volta. O giro dela é o caminho dividido pelo raio.

## Medidas

| | Meta | Ervilim | Praterrante | Travessal | Louçatlas |
| --- | --- | --- | --- | --- | --- |
| Ordem dos pés | lateral | dois pés | lateral | lateral | lateral |
| Menor número de pés no chão | nunca zero | não medido | 3 | 2 | 3 |
| Pé de trás no chão (parte do ciclo) | mais de 0,50 | 0,71 | 0,75 | 0,71 | 0,83 |
| Pé plantado escorrega (cm por quadro) | 0 | 0,00 | 0,00 | 0,00 | 0,15 |
| Corpo sobe e desce (% da altura) | pouco | não medido | 1,3 | 1,6 | 0,8 |
| Louça inclina no andar (graus; corpo entre parênteses) | menos que o corpo | não se aplica | 1,1 (2,4) | 2,5 (2,8) | 0,7 (1,4) |
| Bola sai do meio no andar (cm) | pouco | não se aplica | 2,8 | não se aplica | 2,2 |
| Emenda do laço (graus) | menos de 0,1 | 0,04 | 0,04 | 0,04 | 0,04 |
| Maior tranco (graus por quadro) | quanto menor, melhor | 79 | 65 | 57 | 25 |

O carinho nasce depois do motor e não nivela a louça: nele, os pratos do Travessal chegam a 22 graus.

## Armadilhas

- **Torno pinta o verso como frente.** Em peça fechada, `torno` aponta tudo para longe do eixo, e o lado de dentro sai com a tinta de fora. Use `gira_` ou `tigela`, de `dex/louca.py`.
- **Osso que desliza com pernas por IK.** `Pernas` toma toda chave com `@` por pata. `Carga.resolve` separa as `@~osso` antes.
- **Perna de sino não dobra muito.** Na queda do Louçatlas, descer 0,80 da perna fazia o joelho furar a manga. Com 0,56 e os pés abertos, ela se mantém.
- **Olho de focinho largo.** Se de frente o olho some na lateral, traga o ponto para o meio e aponte `olho_u` mais para a frente.
