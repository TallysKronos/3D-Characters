# Nado: anatomia, metas e medidas

Base das animações da família Caravelume (1063 a 1066). Motor: `nado.py`. Medida: `ferramentas/fluidez.py`.

**Limite desta pesquisa:** a maioria dos números veio de resumos e trechos de busca, não da leitura do artigo inteiro. Confira na fonte antes de usar um deles como fato fora daqui.

## O que o animal faz e como virou movimento

| No animal | No modelo |
| --- | --- |
| Cetáceo bate a cauda para cima e para baixo; quase só o terço traseiro dobra ([Fish 1993](https://cob.silverchair.com/jeb/article-pdf/185/1/179/3384330/jexbio_185_1_179.pdf)) | `onda`: a amplitude cresce do peito para a cauda |
| Curso da cauda perto de 20% do comprimento, quase igual em qualquer velocidade; quem muda é a frequência ([Rohr e Fish 2004](https://cob.silverchair.com/jeb/article/207/10/1633/14703/Strouhal-numbers-and-optimization-of-swimming-by)) | `ENV`: 0,10 para cada lado na cauda |
| Strouhal (frequência × curso ÷ velocidade) entre 0,20 e 0,30 em 74% dos casos (mesma fonte) | `STROUHAL = .30` |
| Bicho maior bate mais devagar, com expoente perto de −0,53 ([Gough 2019](https://cob.silverchair.com/jeb/article/222/20/jeb204172/224449/Scaling-of-swimming-performance-in-baleen-whales)) | Ciclo de 0,92 s no Velavolta e 1,17 s no Caravelume |
| No bote, a jubarte acelera com batidas fortes e abre a boca ([Cade 2016](https://cascadiaresearch.org/files/Cade_etal_2016_CB.pdf)) | `ataque` do Caravelume |
| Remada por arrasto: puxa com a pá de frente e volta com ela de fio ([Lauder e Jayne 1996](https://sites.harvard.edu/glauder/files/2022/03/LauderJayne1996.pdf), [Ribak 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2935360)) | `rema`, em Remim e Viraquilha |
| Peixe-voador plana de peitorais abertas e cauda firme ([bioRxiv](https://www.biorxiv.org/content/10.1101/765560.full.pdf)) | `reacao` do Velavolta |

**Escolhas nossas, sem fonte confirmada:** onda de 1,25 corpo, ataque da cauda de 18° e defasagem de 90° entre subida e giro da cauda. As velas, os mastros e as borlas são molas, ajustadas a olho.

## Medidas

`python ferramentas/fluidez.py 1065_velavolta 1066_caravelume`

| | Meta | Velavolta | Caravelume |
| --- | --- | --- | --- |
| Curso da cauda (÷ comprimento) | perto de 0,20 | 0,246 | 0,166 |
| Curso da cabeça (÷ comprimento) | bem menor | 0,042 | 0,055 |
| Atraso da cauda em relação à raiz | maior que 0 | 0,36 do ciclo | 0,22 do ciclo |

| Remada | Remim | Viraquilha |
| --- | --- | --- |
| Parte do ciclo com a pá indo para trás | 0,58 | 0,65 |
| Giro da pá entre puxada e volta | 87° | 103° |

Nos quatro, a emenda do laço fica em 0,04° ou menos. O maior tranco entre quadros vai de 30 a 44°, sempre no ataque (mons já feitos, na mesma medida: 18 a 69°).

A cauda erguida do Caravelume balança para a frente e para trás, então o curso vertical sai menor que o do Velavolta. É do desenho.

## Armadilhas

1. `L` da onda é o comprimento até a junta da cauda, não até a ponta dos lobos. Medido até a ponta, a cauda move metade do que devia.
2. O comprimento usado na tabela é o do modelo inteiro, em z. A velocidade que o script mostra só **supõe** Strouhal 0,30: ela serve para acertar o passo no jogo, não prova eficiência.
3. Vela em diagonal aparece de frente e de lado, mas some quase de quina no 3/4 oposto. Gire cada vela num ângulo diferente.
