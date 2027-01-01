# Coruja de papel e lacre

Base das animações da família Sinetriz (1095 a 1098). Motor: `correio.py`, em cima de `abraco.py`, `sombra.py`, `carga.py` e `ave.py`. Medida: `ferramentas/fluidez_coruja.py`. Modelagem: `rosa_`, `bico_`, `elmo_`, `carta_` e `borla_c`, em `dex/carta.py`. Cores: `lacre_vivo.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei a frequência da batida da coruja-das-torres nem o andar de coruja em números, e não pesquisei estocada de lança. Confira na fonte antes de usar algo daqui como fato.

## O que o corpo faz e como virou movimento

| Na coruja | No modelo |
| --- | --- |
| A cabeça combina giro e tombo em partes diferentes de um pescoço de 14 vértebras ([J. Anatomy 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5472525)) | `olha_`: vira de uma vez, tomba junto e espera; `firme` faz a cabeça ignorar parte da inclinação do corpo |
| O giro de cerca de 270° é número de divulgação ([National Geographic](https://www.nationalgeographic.com/animals/article/how-owls-twist-heads-almost-360-degrees)) | Não usado: a pele de peça única não aguenta. O maior giro é de cerca de 40°, na reação da Postálua |
| A forma da asa muda ao longo da envergadura e da fase ([Wolf e Konrath 2015](https://dx.doi.org/10.1007/s00348-015-1898-6)); no rouxinol, a subida dobrada é o que mais varia ([JEB 2004](https://cob.silverchair.com/jeb/article/207/24/4255/2687/The-relationship-between-wingbeat-kinematics-and)) | `asas`: ombro, cotovelo e punho em cadeia, com a asa dobrada na subida |
| Outra coruja, a boobook, bate a cerca de 6 Hz ([arXiv 1804.08772](https://arxiv.org/pdf/1804.08772)) | A Postálua bate a cerca de 1 Hz: escolha de desenho, pelo tamanho e pela leitura |
| No bote as pernas vão à frente e o impacto passa de vários pesos do corpo ([Usherwood 2014](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4148188/), [eLife](https://elifesciences.org/reviewed-preprints/87775)) | Ataque da Postálua: sobe, recua e desce com as garras à frente |
| Alisar as penas: o bico corre da base à ponta ([Preening](https://en.wikipedia.org/wiki/Preening)) | Natural da Cartacoruja: as asas alisam o envelope e o bico confere o lacre |

Escolhas de desenho, sem fonte: o pote que anda sobre a beira, o arco de cartas, a lança e o escudo.

## Medidas

```text
1095_selim      emenda 0.03 | tranco 34 (reacao/cabeca)
    baixo: espera 0.0 quadril, andar 0.0 quadril, ataque -0.0 quadril, dano -0.0 quadril, vitoria 0.0 quadril, queda -0.0 quadril, natural 0.0 quadril, reacao 0.0 quadril, carinho 0.1 quadril
    beira: v 0.22 m/s, foge 0.25 cm (pior 1.08) | giro: pote 29, cabeca 5
1096_cartacoruja emenda 0.04 | tranco 60 (ataque/canela_D) | v 0.36 m/s, apoio 0.69/0.69, pes min 1, desliza 0.00/0.00 cm | eixo 5.2 cm
    baixo: espera 0.2 pe_D, andar 0.2 pe_D, ataque -0.2 asa2_D, dano 0.2 pe_D, vitoria 0.2 pe_D, queda -1.5 asa2_D, natural 0.2 pe_E, reacao 0.2 pe_D, carinho 0.2 pe_E
1097_postalua   emenda 0.04 | tranco 154 (ataque/fi5_E)
    baixo: espera 7.4 fi6_D, andar 37.2 rabo, ataque 0.8 fi6_E, dano 0.9 fi6_D, vitoria 2.6 fi6_E, queda -0.6 rabo, natural 4.4 fi6_E, reacao 3.5 fi6_E, carinho 8.9 fi6_D
    batida: cotovelo 4%, punho 10%, descida 55%, corpo 5%, sobe 17 cm
1098_sinetriz   emenda 0.04 | tranco 75 (ataque/mao_D) | v 1.35 m/s, apoio 0.67/0.67, pes min 1, desliza 0.00/0.00 cm | eixo 3.8 cm
    baixo: espera 0.6 pe_D, andar 0.1 mao_D, ataque 0.6 pe_D, dano 0.6 pe_D, vitoria 0.6 pe_D, queda 0.6 pe_D, natural 0.6 pe_D, reacao 0.5 pe_D, carinho 0.6 pe_D
    lanca: rumo muda 16 graus no golpe, ponta 28.7 m/s, aponta [-0.01 -0.03  1.  ]
```

- `beira`: o ponto do pote que toca o chão recua em velocidade quase constante; a pior diferença aparece quando ele troca de beira.
- `batida`: atraso em relação ao ombro, em parte da volta. O corpo fica mais baixo perto do meio da descida da asa.
- `lanca`: o rumo muda pouco em volta do golpe, embora o tronco gire. No fim da estocada o braço chega ao alcance máximo.

## Armadilhas

1. **Ave sem pescoço à mostra não usa `pesc1` e `pesc2`.** Os dois ossos enrugam o peito e o queixo cobre o lacre. Use um osso `cabeca` e `firme`.
2. **Testa em V é uma faixa e a orelha é outra folha.** Num contorno só, as faces se cruzam perto da ponta e surgem pintas pretas.
3. **Disco tem normal de lado.** A frente do lacre se acha pela altura no eixo, não pela normal.
4. **Fita larga precisa de `piso` maior que meia largura**, senão a beira entra no chão.
5. **Lança comprida raspa no andar** e ergue o corpo inteiro. A mão sobe um pouco ao caminhar.
