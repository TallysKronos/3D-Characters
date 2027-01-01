# Ave: anatomia, metas e medidas

Base das animações da família Bordalume (1067 a 1070). Motor: `ave.py`. Medida: `ferramentas/fluidez_ave.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei números de garça ou grou para a cabeça nem para a batida de asa, e nada medido em pintinho. Confira na fonte antes de usar algo daqui como fato.

## O que o animal faz e como virou movimento

| No animal | No modelo |
| --- | --- |
| O "joelho para trás" é o calcanhar; a ave anda com o pé no chão por mais da metade do ciclo ([galinha-d'angola](https://repository.essex.ac.uk/43854/1/bio062880.pdf), [PMC4240980](https://pmc.ncbi.nlm.nih.gov/articles/PMC4240980)) | Coxa, canela e pé resolvidos por IK até o apoio, com o calcanhar dobrando para trás |
| A cabeça fica parada no espaço e depois é lançada, junto com o passo; no andar, o lance começa pouco antes de os dois pés tocarem ([codorna](https://pmc.ncbi.nlm.nih.gov/articles/PMC3987125)) | `cabeceia`: dois lances por ciclo, começando um pouco antes do toque |
| Em gansos o lance dura mais que a parada ([PMC12162510](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12162510/)) | Parada em 42 a 46% de cada passo |
| O pescoço da garça fica em S, e uma vértebra serve de dobradiça para o bote ([Audubon](https://www.audubon.org/magazine/more-you-ever-wanted-know-about-heron-necks)) | Pescoço de dois ossos com IK: encolhe em S e estica de uma vez no `ataque` |
| A asa dobra na subida, e isso muda com a velocidade ([JEB 2004](https://sites.usc.edu/drydenwt/files/2022/06/RSH_JEB_2004.pdf), [pomba](https://elifesciences.org/reviewed-preprints/89968)) | `asas`: ombro, cotovelo e punho em cadeia, dobrando na subida |
| Ave mais pesada bate mais devagar ([Pennycuick 1996](https://cob.silverchair.com/jeb/article-pdf/199/7/1613/3391219/jexbio_199_7_1613.pdf)) | Batida de 0,85 s no Bordalume |
| Pato e frango andam como pêndulo, e o balanço lateral conta ([pato](https://pmc.ncbi.nlm.nih.gov/articles/PMC2978950), [frango](https://cob.silverchair.com/jeb/article/216/17/3237/11610/The-gait-dynamics-of-the-modern-broiler-chicken-a)) | O Pespim ginga e pende para o pé que segura |

**Escolhas nossas, sem fonte confirmada:** descida da asa em 55% da batida, atraso entre ombro, cotovelo e punho, duração dos passos e do bote. Fio, borla, crista e cauda são molas, ajustadas a olho.

## Medidas

`python ferramentas/fluidez_ave.py 1067_pespim 1068_cerzibico 1069_alfineteiro 1070_bordalume`

| | Meta | Pespim | Cerzibico | Alfineteiro | Bordalume |
| --- | --- | --- | --- | --- | --- |
| Pé no chão (parte do ciclo) | mais de 0,50 | 0,67 | 0,67 | 0,68 | 0,67 |
| Pé plantado escorrega (cm por quadro) | 0 | 0,00 | 0,00 | 0,00 | 0,00 |
| Cabeça quase parada (parte do ciclo) | perto de 0,40 | não se aplica | 0,40 | 0,37 | 0,42 |
| Ginga (graus) | maior no bebê | 14,7 | 7,0 | 4,4 | 3,6 |
| Emenda do laço (graus) | menos de 0,1 | 0,04 | 0,04 | 0,04 | 0,04 |
| Maior tranco (graus por quadro) | quanto menor, melhor | 99 | 60 | 56 | 42 |

No Bordalume, o cotovelo chega 0,14 de batida depois do ombro e o punho 0,24; a descida ocupa 0,54. O tranco do Pespim é o pé pequeno no ataque. O fio solto fica fora do tranco: ele chicoteia mais que isso.

## Armadilhas

- **Osso em metro, desenho em ponto.** O fio nascido sem `A.p` joga o mon 40 m para baixo do chão.
- **Bebê redondo flutua.** Se a barriga encosta antes, os pés ficam no ar e o passo patina. Suba o corpo em `andar` e meça a altura da sola.
- **Pé sem canela não rola.** Em mon de pé solto, ponta caída no apoio empurra o corpo inteiro para cima.
- **Perna solta na queda.** Ao largar o IK, a pose solta tem de dobrar para o mesmo lado (coxa +, canela −). Do contrário, a perna estala.
- **Olho em cabeça estreita.** Diga a direção com `olho_u`; a direção medida pela pele erra quando o olho dá a volta na cabeça.
