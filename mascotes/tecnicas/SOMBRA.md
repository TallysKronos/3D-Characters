# Mestre, sombra e corda

Base das animações da família Duplarcano (1083 a 1086). Motor: `sombra.py`, em cima de `ave.py`. Medida: `ferramentas/fluidez_sombra.py`. Modelagem: `casco`, `corda_`, `luva`, `torus` e `losango_`, em `dex/arlequim.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei, em milissegundos, quanto um imitador atrasa em relação a quem ele copia. Confira na fonte antes de usar algo daqui como fato.

## O que o corpo faz e como virou movimento

| Na pessoa | No modelo |
| --- | --- |
| Num pé só, o centro de massa fica sobre o apoio, e tornozelo e quadril corrigem ([bioRxiv](https://www.biorxiv.org/content/10.1101/215905.full.pdf), [Mayo](https://mayoclinic.elsevierpure.com/en/publications/multi-segmental-postural-coordination-in-professional-ballet-danc/)) | `'@eq'` leva o centro de massa para cima da ponta do pé. A sombra e o laço não pesam |
| No giro, braços e tronco preparam e dão o impulso ([Lin 2019](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2019.00290/full), [Notre Dame](https://sites.nd.edu/biomechanics-in-the-wild/2025/10/29/turning-pretty-the-biomechanics-of-perfecting-piques-in-dance/)) | Gesto da Laçombra: vira para o lado contrário antes, e o pulso conduz |
| No jogo do espelho, quem segue corre atrás de quem lidera ([PMC3248496](https://pmc.ncbi.nlm.nih.gov/articles/PMC3248496), [Frontiers 2017](https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00531/full)) | `eco`: a sombra repete o gesto 0,25 s depois |
| Na estocada, o braço estica antes do pé da frente, e a perna de trás empurra ([Mulloy](https://ojs.ub.uni-konstanz.de/cpa/article/view/6606), [PMC5302478](https://pmc.ncbi.nlm.nih.gov/articles/PMC5302478)) | Golpe do Duplarcano: braço, depois pé, depois as garras da sombra |
| O bebê engatinha com pares cruzados quase juntos ([Patrick, Noah e Yang](https://pmc.ncbi.nlm.nih.gov/articles/PMC3378364)) | Andar do Breuzim |

Escolhas de desenho, sem fonte: o atraso de 0,25 s, o galope da sombra do Sombrirmão e o peso das cordas.

## Medidas

```text
1083_breuzim     emenda 0.04 | tranco 44 (ataque/pe_E) | v 0.15 m/s, apoio 0.68/0.68/0.64/0.64, pes min 2, desliza 0.00/0.00/0.00/0.00 cm | eixo 1.9 cm sobre mao_E+mao_D+pe_E+pe_D
1084_sombrirmao  emenda 0.04 | tranco 188 (ataque/g8) | v 0.25 m/s, apoio 0.74/0.70, pes min 1, desliza 0.00/0.00 cm | eixo 2.3 cm sobre pe_E+pe_D | corda 0.00 cm (reacao speb)
1085_lacombra    emenda 0.04 | tranco 127 (ataque/l17) | v 0.66 m/s, apoio 0.67/0.67, pes min 1, desliza 0.00/0.00 cm | eixo 1.5 cm sobre pe_E | eco 0.33 s | corda 0.00 cm (queda smao_E)
1086_duplarcano  emenda 0.04 | tranco 48 (andar/canela_D) | v 1.12 m/s, apoio 0.65/0.65, pes min 1, desliza 0.00/0.00 cm | eixo 3.1 cm sobre pe_D | eco 0.36 s | corda 0.00 cm (queda stro)
```

`eco` sai maior que 0,25 s porque o quadril também gira a sombra. O `tranco` alto da 1084 e da 1085 está na guia e no laço, no quadro do golpe, não no corpo.

## Armadilhas

- Misturar um clipe com a espera solta a corda da presilha. `_presa` devolve o nó ao lugar e acerta os comprimentos depois da mistura.
- Sombra que vive solta precisa de `limita`; sem isso a guia estica mais que o dobro.
- Joelho aberto: `'@abre_E'` e `'@abre_D'` positivos abrem para fora nos dois lados.
- Capa inclinada: o cordão das costas acompanha a inclinação, senão some dentro dela.
- Cauda comprida da sombra pede osso próprio, para dobrar para trás quando a dona cai.
