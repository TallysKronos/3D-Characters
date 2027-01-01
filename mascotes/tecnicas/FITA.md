# Fita: corpo comprido, duas cabeças

Base das animações da família Equinoxia (1075 a 1078). Motor: `fita.py`, em cima de `ave.py`. Medida: `ferramentas/fluidez_fita.py`. Modelagem: `banda`, `pluma` e `laco_s`, em `dex/seda.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei a defasagem exata entre as duas ondas da cobra que anda de lado, nem medida de sono em cobra. Confira na fonte antes de usar algo daqui como fato.

## O que o animal faz e como virou movimento

| No animal | No modelo |
| --- | --- |
| Quem anda de lado soma uma onda horizontal e uma vertical: um trecho segura parado no chão enquanto outro sobe e é levado à frente ([Astley 2015](https://crablab.gatech.edu/pages/publications/pdf/PNAS-2015-Astley-6200-5.pdf), [Marvi 2014](https://arxiv.org/pdf/1410.2945.pdf)) | `pisada` e `reveza`: dois apoios se alternam, e sempre há um no chão |
| No rastejar reto, a cobra avança sem dobrar o corpo; a pele se move sobre o esqueleto ([Newman e Jayne](https://cob.silverchair.com/jeb/article-pdf/doi/10.1242/jeb.166199/1905044/jeb166199.pdf)) | Fitim: a frente avança e segura, depois vem o rolo |
| O peso se redistribui, com trechos erguidos ([Hu 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2700932)) | O lado que se move sai do chão; não é arrastado |
| O bote estica a parte da frente a partir de uma curva, em menos de 0,5 s ([PMC12582407](https://pmc.ncbi.nlm.nih.gov/articles/PMC12582407)) | O pescoço recua em S e estica em 0,13 a 0,15 s |
| Em cobra de duas cabeças, os cérebros são separados e podem discordar ([National Geographic](https://www.nationalgeographic.com/animals/2002/03/news-two-headed-snakes-confusing)) | Cada cabeça tem giro próprio e tempo próprio |

**Escolhas nossas, sem fonte confirmada:** duração dos passos, altura do trecho erguido, atraso da onda na espera e a cabeça que dorme de olho fechado (cobra não tem pálpebra móvel; é da arte).

## IK

A pose diz para onde vai cada junta. `resolve` acha a curva com ossos de tamanho fixo e as duas pontas no lugar. O aro fechado são duas cadeias, uma por lado, que terminam no mesmo nó. Em `pes`, a primeira junta de cada lado vira pé: guarda altura e frente, e só cede para o lado.

## Medidas

| | Meta | Fitim | Fiapoente | Laçanoite | Equinóxia |
| --- | --- | --- | --- | --- | --- |
| Cada apoio no chão (parte do ciclo) | mais de 0,50 | 0,73 / 0,69 | 0,73 / 0,69 | 0,71 / 0,71 | 0,75 / 0,72 |
| Tempo sem apoio | 0 | 0 | 0 | 0 | 0 |
| Apoio plantado escorrega (cm por quadro) | 0 | 0,00 | 0,00 | 0,21 | 0,25 |
| Osso da fita muda de tamanho (%) | 0 | não se aplica | 0,00 | 0,00 | 0,00 |
| Vão no fecho do aro (cm) | menos de 0,1 | não se aplica | não se aplica | 0,07 | 0,06 |
| Cabeça sobe e desce no andar (% da altura) | pouco | 3,7 | 2,2 | 0,8 | 0,5 |
| Onda na espera: atraso por junta (ciclo) | sempre no mesmo sentido | não se aplica | não medido | 0,12 a 0,18 | 0,10 a 0,16 |
| Emenda do laço (graus) | menos de 0,1 | 0,04 | 0,04 | 0,04 | 0,04 |
| Maior tranco (graus por quadro) | quanto menor, melhor | 16 | 79 | 24 | 26 |

"No chão" aceita até 1% da altura do mon; o escorregão conta só até 0,6%. O tranco do Fiapoente é o bote.

## Armadilhas

- **Cadeia que começa longe do quadril quebra a curva.** A primeira junta tem de nascer junto dele, ou o trecho entre os dois vira pedra e o bote dobra num canto.
- **Divisa de peso é na junta.** Em `veste`, o lugar de cada osso é onde ele começa na fita.
- **Folha fechada com normal radial** pinta o verso como frente. `banda` já corrige.
- **Olho fechado aparecendo duas vezes.** O motor desenha o traço da pálpebra; não pinte outro por baixo. Use `olho_d` e `caras_d`.
- **Laço e juba levantam o corpo.** Ponha os ossos deles em `leve`, ou o nivelamento tira os apoios do chão.
