# Cão que é portal

Base das animações da família Portaleza (1091 a 1094). Motor: `portal.py`, em cima de `carga.py`, `nado.py` e `ave.py`. Medida: `ferramentas/fluidez_portao.py`. Modelagem: `folha_`, `dobradica_` e `telhado_`, em `dex/portao.py`. Cores: `portao_vivo.py`.

**Limite desta pesquisa:** os dados vieram de resumos e trechos de busca, não da leitura dos artigos inteiros. Não achei a frequência do abano do rabo em Hz, o andar do cão recém-nascido nem medida da reverência de brincadeira. Confira na fonte antes de usar algo daqui como fato.

## O que o corpo faz e como virou movimento

| No cão | No modelo |
| --- | --- |
| A frente leva cerca de 60% do peso; ele vai para trás ao acelerar e para a frente ao frear, dado de trote ([Lee, Bertram e Todhunter 1999](https://cob.silverchair.com/jeb/article-pdf/202/24/3565/2606818/jexbio_202_24_3565.pdf)) | Ataque: o corpo recua sobre as patas de trás, avança e afunda na frente ao parar |
| No passo, a pata da frente fica no chão em média 0,278 s e a de trás 0,261 s ([força no passo](https://pubmed.ncbi.nlm.nih.gov/3605807/)) | `marcha`: apoio longo, sempre com duas patas ou mais no chão |
| No passo, a onda lateral do tronco viaja; no trote, fica parada ([Schilling e Carrier 2010](https://carrier.biology.utah.edu/Dave's%20PDF/Schilling%20epaxial%20muscles.pdf)) | `dobra`: o pilar da frente vira antes e o de trás responde depois |
| O abano tem assimetria e padrão próprio de cada cão ([Ren 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9356099), [revisão 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10792393)) | `abana`: a ponta atrasa em relação à raiz e o ritmo cai com o porte |
| O cão inclina a cabeça ao processar sons com significado ([Sommese 2021](https://phys.org/news/2021-10-talk-to-tilt-tilting-dogs.pdf), [lobos e cães](https://pmc.ncbi.nlm.nih.gov/articles/PMC9107419)) | Reação do Portaleza: leva a orelha até a argola e escuta antes de abrir |
| Filhotes têm passo instável enquanto crescem ([LMU 2024](https://epub.ub.uni-muenchen.de/92319/1/%5BAmerican%20Journal%20of%20Veterinary%20Research%5D%20Growing%20Beagles%20and%20Foxhound-Boxer-Ingelheim%20Labrador%20Retriever%20mixed%20breeds%20show%20a%20forelimb-dominated%20gait%20and%20a%20cranial%20shift%20in%20weight%20support%20over%20time%20during%20a%20kinet.pdf)) | Batentim balança mais e tem o menor apoio |
| A divisão do apoio entre frente e trás não muda com o porte ([Fahie 2018](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2018.00256/epub)) | A mesma marcha nos quatro; mudam o ritmo e a altura do passo |

Escolhas de desenho, sem fonte: portas, dobradiças, arco que se ergue, ritmo do abano e o cumprimento do Portacão.

## Medidas

```text
1091_batentim   emenda 0.04 | tranco 69 (ataque/canela_E) | v 0.21 m/s, apoio 0.50/0.50/0.55/0.55, pes min 2, desliza 0.01/0.01/0.00/0.00 cm | eixo 5.1 cm | orelha encurta 2.1 cm
    baixo: espera 0.0 quadril, andar 0.1 mao_D, ataque -0.0 quadril, dano -0.0 quadril, vitoria 0.0 quadril, queda -0.0 quadril, natural 0.0 quadril, reacao 0.0 quadril, carinho -3.2 orelhb_D
1092_portacao   emenda 0.04 | tranco 57 (ataque/canela_E) | v 0.35 m/s, apoio 0.70/0.70/0.70/0.74, pes min 2, desliza 0.00/0.00/0.00/0.00 cm | eixo 4.0 cm
    baixo: espera 0.1 mao_D, andar 0.1 mao_E, ataque 0.0 mao_E, dano 0.0 antebraco_E, vitoria 0.1 mao_D, queda -0.0 antebraco_D, natural -0.0 antebraco_E, reacao 0.1 mao_D, carinho 0.1 mao_D
1093_soleirao   emenda 0.04 | tranco 47 (ataque/folhat_E) | v 0.73 m/s, apoio 0.56/0.60/0.68/0.68, pes min 2, desliza 0.00/0.00/0.00/0.00 cm | eixo 1.3 cm
    baixo: espera 0.0 pe_D, andar 0.0 pe_E, ataque 0.0 pe_D, dano 0.0 pe_D, vitoria 0.0 pe_D, queda 0.0 pe_D, natural 0.0 pe_E, reacao 0.0 pe_D, carinho 0.1 pe_E
    porta: espera 3, andar 16, ataque 72, dano 42, vitoria 47, queda 65, natural 77, reacao 83, carinho 5
1094_portaleza  emenda 0.04 | tranco 43 (andar/antebraco_E) | v 0.65 m/s, apoio 0.72/0.72/0.75/0.75, pes min 2, desliza 0.20/0.20/0.23/0.23 cm | eixo 0.8 cm
    baixo: espera 0.1 pe_D, andar 0.0 pe_D, ataque 0.0 pe_D, dano 0.0 pe_D, vitoria 0.0 pe_D, queda 0.0 peito, natural -0.0 pe_D, reacao 0.0 pe_E, carinho 0.1 pe_E
    porta: espera 2, andar 14, ataque 73, dano 42, vitoria 79, queda 63, natural 86, reacao 58, carinho 5
```

- `porta` é o maior giro de uma folha, em graus. No natural do Soleirão e do Portaleza ela passa de 75.
- No andar do Batentim e do Soleirão as patas da frente ficam menos tempo no chão que as de trás, ao contrário do cão medido.
- O deslize do Portaleza é de até 0,23 cm por quadro.
- Na queda, a folha do Portaleza sobe até 23 cm na dobradiça; a do Soleirão, 6 cm.

## Armadilhas

1. **Barriga baixa rouba o apoio.** Com o ventre no chão, o motor ergue o corpo e as patas do bebê ficam no ar. No andar ele sobe um pouco.
2. **Altura se mede com os pesos de verdade.** Tratar a perna como rígida acusou 8 cm de falha que não existia.
3. **Orelha comprida no chão** precisa entrar em `roca`, senão atravessa.
