# Fita que abraça

Base das animações da família Velarco (1087 a 1090). Motor: `abraco.py`, em cima de `carga.py`, `nado.py` e `ave.py`. Medida: `ferramentas/fluidez_abraco.py`. Modelagem: `fita_`, `lua_` e `flecha_`, em `dex/fitas.py`. Cores: `fitas_vivo.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei estudo da onda na fita de ginástica rítmica nem da guarda com escudo. Confira na fonte antes de usar algo daqui como fato.

## O que o corpo faz e como virou movimento

| No bicho | No modelo |
| --- | --- |
| Em sanfona, a cobra prende um trecho do corpo enquanto o outro avança ([PMC7391877](https://pmc.ncbi.nlm.nih.gov/articles/PMC7391877), [Marvi e Hu 2012](https://hoogle.gatech.edu/Publications/Hu12-marvi-concertina.pdf), [Jayne e Davis 1991](https://cob.silverchair.com/jeb/article-pdf/156/1/539/2579662/jexbio_156_1_539.pdf)) | Andar do Fitico: `arrasta` reveza os apoios `frente` e `tras` |
| Dormir enrolado diminui a área exposta ([Frontiers 2019](https://www.frontiersin.org/articles/10.3389/fnins.2019.00336/full)) | O Fitico nunca desfaz o círculo; respirar ergue as costas |
| No trote do lagarto o tronco dobra em onda parada, com os nós sobre as cinturas ([Sceloporus](https://cob.silverchair.com/jeb/article/200/4/753/7444/Sprawling-locomotion-in-the-lizard-Sceloporus), [Frontiers 2021](https://www.frontiersin.org/articles/10.3389/fnbot.2021.645731/full), [arXiv 2201.09312](https://arxiv.org/pdf/2201.09312)) | Andar da Mimifita: `trote` e `dobra`; ombros e quadril viram para lados opostos |
| A onda da enguia cresce da cabeça para a cauda ([Tytell 2004](https://sites.harvard.edu/glauder/files/2022/03/Tytell.2004.pdf), [Tytell e Lauder 2004](https://sites.harvard.edu/glauder/files/2022/03/Tytell.Lauder.2004.pdf), [PMC2981590](https://pmc.ncbi.nlm.nih.gov/articles/PMC2981590)) | Abraçarte: `serpeia` no corpo e, com a mesma ideia, `ondula` nas fitas |
| O golpe nasce nas pernas e no giro do tronco, antes do braço ([MDPI 2025](https://www.mdpi.com/2306-5354/12/12/1355/htm), [PMC7739747](https://pmc.ncbi.nlm.nih.gov/articles/PMC7739747)) | Golpe do Velarco: pé, tronco, escudos e, por último, as fitas |

Escolhas de desenho, sem fonte: a onda e o atraso das fitas, a guarda com os dois escudos e o encontro das pontas.

## Medidas

```text
1087_fitico     emenda 0.04 | tranco 30 (espera/orelhb_E) | v 0.12 m/s, apoio 0.68/0.64, pes min 1, desliza 0.35/0.03 cm | eixo 8.8 cm | fita estica 0.00%
1088_mimifita   emenda 0.04 | tranco 106 (queda/fi_D5) | v 0.39 m/s, apoio 0.63/0.58/0.68/0.63, pes min 2, desliza 0.00/0.00/0.00/0.00 cm | eixo 19.1 cm | fita estica 0.00% | encontro 11.0 cm | onda 1.76 s
1089_abracarte  emenda 0.04 | tranco 162 (ataque/fi7_E) | fita estica 0.00% | encontro 5.2 cm | onda 2.60 s
1090_velarco    emenda 0.04 | tranco 230 (ataque/al3_E) | v 1.54 m/s, apoio 0.64/0.64, pes min 1, desliza 0.00/0.00 cm | eixo 2.1 cm | fita estica 0.00% | encontro 6.6 cm | onda 2.35 s
```

- `encontro` compara o meio das duas pontas em forquilha. Os pontos que o IK junta ficam a 1,2 cm (1088), 0,6 cm (1089) e 3,3 cm (1090).
- O `tranco` alto está nas pontas das fitas, no quadro do golpe ou da queda, não no corpo.
- O `eixo` de 19 cm da 1088 é o ponto fraco: no trote, o centro de massa sai da linha entre as duas patas de apoio.
- O apoio de trás do 1087 escorrega até 0,35 cm por passo.

## Armadilhas

1. **Fita é osso, não pano.** `ondula` dá a vida, `puxa` leva a ponta e `une` junta o par. O comprimento não muda.
2. **Piso.** `piso` é a altura mínima dos ossos da fita. Ponta larga pede mais: .065 na criança, .13 no jovem e .24 no adulto.
3. **Voo com peça que desliza** usa a emenda de `Ave`. A de `Nado` só entende giros.
4. **Fita na frente do rosto.** Junte as pontas no peito e olhe de frente: a 40° parece bom e de frente tapa os olhos.
5. **Pintura pela volta da peça.** Na `lua_` e na `pena`, o meio da face fica onde `sin(2πu)` é zero; na `fita_`, `cos(2πu)` atravessa o pano.
