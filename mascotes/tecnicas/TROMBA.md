# Tromba, orelha e arma de duas mãos

Base das animações da família Baritonte (1079 a 1082). Motor: `tromba.py`, em cima de `carga.py` (quatro patas) e `ave.py` (guerreiro em pé). Medida: `ferramentas/fluidez_tromba.py`. Modelagem: `orelha_`, `oval_`, `tromba_`, `bola` e `seta`, em `dex/concha.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. O mecanismo da escuta pelo chão não está fechado entre os pesquisadores, e não achei estudo próprio da marcha de filhote. Confira na fonte antes de usar algo daqui como fato.

## O que o animal faz e como virou movimento

| No animal | No modelo |
| --- | --- |
| A tromba se move em trechos, como se criasse juntas que mudam de lugar ([Dagenais 2021](https://ui.adsabs.harvard.edu/abs/2021CBio...31E4727D), [UNIGE](https://www.unige.ch/medias/en/2021/comprendre-comment-les-elephants-utilisent-leur-trompe)) | Corrente de 3 a 6 ossos. `curva` reparte a dobra da base à ponta e `sopro` a faz correr com atraso; a ponta ainda tem mola |
| Na mesma pesquisa, a curva de agarrar nasce na ponta e corre para a base | Não foi usado: nenhuma das quatro agarra algo com a tromba |
| Para ouvir pelo ar, abre bem as orelhas e gira a cabeça ([KQED](https://kqed.org/science/1926248/how-elephants-listen-with-their-feet), [ElephantVoices](https://elephantvoices.org/elephant-ethogram/ethogram-table/behaviorconstellation?id=43)) | `orelhas(E, D)`: cada orelha tem ordem própria e a metade de fora chega depois |
| Para sentir o chão, para, inclina para a frente e aperta os pés da frente ([Stanford](https://med.stanford.edu/news/all-news/2007/05/caller-id-in-the-wild-african-elephants-communicate-by-ground-vibration-stanford-researcher-finds)) | Gesto do Baritonte: encosta o diapasão, fecha os leques, espera, e só depois os ergue |
| Anda em sequência lateral, sem tirar os quatro pés do chão ([Hutchinson 2006](https://cob.silverchair.com/jeb/article/209/19/3812/16362/The-locomotor-kinematics-of-Asian-and-African)), com pernas que cedem um pouco ([PMC2872429](https://pmc.ncbi.nlm.nih.gov/articles/PMC2872429)) | `marcha` de `carga.py`, passo curto e corpo um pouco mais baixo |

Escolhas de desenho, sem fonte: o bebê anda sentado, trocando mãos e bumbum; o ritmo das orelhas é bem mais rápido que o de um elefante calmo.

## Arma presa às duas mãos

`Arauto` trata a arma como um osso do tronco. A pose move a arma ('arma' em graus, '@arma' em metros). Depois do chão, das molas e da emenda, `_maos` ergue a arma se ela entrou no chão e resolve os dois braços até as pegadas, em todo quadro.

## Medidas

```text
1079_sussurim    emenda 0.04 | tranco 30 (ataque/tr2) | v 0.09 m/s, apoio 0.65/0.70/0.70, pes min 1, desliza 0.01/0.00/0.00 cm | tromba: atraso +0.24
1080_ecofante    emenda 0.04 | tranco 44 (ataque/antebraco_D) | v 0.16 m/s, apoio 0.72/0.72/0.72/0.72, pes min 2, desliza 0.00/0.00/0.00/0.00 cm, ordem TE FE TD FD | tromba: atraso +0.20
1081_clarimante  emenda 0.04 | tranco 37 (ataque/antebraco_D) | v 0.32 m/s, apoio 0.73/0.73/0.73/0.73, pes min 2, desliza 0.02/0.02/0.00/0.00 cm, ordem TE FE TD FD | tromba: atraso +0.19
1082_baritonte   emenda 0.04 | tranco 65 (ataque/braco_E) | v 0.79 m/s, apoio 0.71/0.71, pes min 1, desliza 0.00/0.00 cm | tromba: atraso +0.16 | mao 0.00 cm (queda E), arma {'espera': 4.0, 'andar': 0.0, 'ataque': -0.0, 'dano': -0.0, 'vitoria': 0.0, 'queda': -0.0, 'natural': -0.0, 'reacao': 2.5, 'carinho': 6.0}
```

## Armadilhas

- Passo longo com perna reta: o pé não alcança o chão e o apoio some. Encurte o passo antes de baixar o corpo.
- Orelha-sino: a face de dentro e a de fora precisam afundar para o mesmo lado (`rumo`), senão uma atravessa a outra e o avesso aparece na frente.
- A raiz da tromba não pode chegar à altura da boca: ela aparece dentro da boca aberta.
- Contorno de boca redonda: muitas fatias finas em `boca_p`; com poucas, o topo sai quadrado.
