# Fera pesada com carga nas costas

Base das animações do Véuprumo (1099, número provisório) e dos próximos híbridos de combate. Motor: `fera.py`, em cima de `carga.py`. Medida: `ferramentas/fluidez_fera.py` e `ferramentas/visor/golpes.html`.

**Limite desta pesquisa:** os dados vieram de resumos de busca, não da leitura dos artigos inteiros. Não achei números de trote, galope, escápula ou coluna para tigre ou leão. As fases das marchas vêm do estudo `hibridos-soulslike`; o resto é escolha de desenho.

## O que o corpo faz e como virou movimento

| No felino grande | No modelo |
| --- | --- |
| A postura agachada não muda do menor ao maior felino ([Day e Jayne 2007](https://typeset.io/pdf/interspecific-scaling-of-the-morphology-and-posture-of-the-1vzah5q11e.pdf)) | O corpo pesado anda baixo, com cotovelo e jarrete dobrados; nunca de pernas retas |
| O leão anda com cada pata no chão em cerca de 68% do ciclo ([tabela em eLife 2017](https://elifesciences.org/articles/29495/figures)) | Caminhada com 69% de apoio |
| O gato aproveita menos energia no passo, o que os autores ligam à postura agachada e à ordem das patas ([PLOS One 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2583958)) | O tronco sobe e desce pouco (1,4 cm para cada lado) na caminhada |

## Técnicas

- **Pata presa no mundo:** `preso` recebe a curva de avanço e a lista de voos de cada pata, e faz a conta inversa. O jogo soma a curva guardada no JSON.
- **Pata da frente trabalha embaixo do ombro:** na arte ela descansa muito à frente. No passo, `centro` leva o apoio para trás; sem isso o braço não alcança e a pata escorrega.
- **Escápula:** desliza junto com a pata antes de o cotovelo abrir.
- **Chão para peças soltas:** `_piso` acha o giro que falta em cada quadro, alisa no tempo e só então aplica. Aplicar quadro a quadro faz o pingente tremer. Pescoço e cauda levantam pela base; só pela ponta, a cabeça vira para o céu.
- **Galope com 120 poses por segundo:** o apoio dura 6 quadros. Com 30 poses a pata fugia 4,9 cm em telas de 60 e 120; agora foge 0,2 cm. A duração não muda.
- **Um clipe por vez:** `SO='skill1 correr' python dex/1099_veuprumo_vivo.py` gera só os clipes pedidos. Rode sem `SO` no fim.

## Arquivos para o jogo

`dex/1099_veuprumo_golpes.json`: fases dos quatro golpes, área, osso de origem, curva de avanço por quadro, voo de cada pata e quais clipes repetem. No aríete, se bater em parede, corta para o quadro 27.

## Medidas

Deriva da pata apoiada, no motor do visor, com 30, 60 e 120 quadros por segundo. A meta é 1% da altura (2,4 cm). Pior caso: 1,6 cm na quebra de postura; 1,5 cm na queda; 1,0 cm na garra; 0,7 cm na caminhada; 0,2 cm no trote e no galope; 0,1 cm nas viradas.

A tabela abaixo sai do medidor em Python. Nas marchas ele mede o centro da sola, que rola sobre os dedos, por isso o número é maior e passa da meta no galope.

```text
altura 2.44 m, meta de deriva 2.4 cm
espera          | tranco 1@19 cauda3  | laminaxcrina 3@81 laminaxcabeca 10@3 laminaxorelha_D 52@78 cargaxcrina 3@72 cargaxpescoco 59@45
andar          deriva mE 0.5@32 mD 0.6@15 pE 0.7@24 pD 0.4@6 | tranco 13@15 canela_D  
ataque         deriva mE 0.0@28 mD 0.0@25 pE 0.0@7 pD 0.0@10 | tranco 71@13 braco_E | fundo colar -2 | laminaxcrina 1@9 laminaxcabeca 7@15 laminaxorelha_D 32@15 cargaxcrina 1@24 cargaxpescoco 56@15
dano           deriva mE 0.0@2 mD 0.0@5 pE 0.0@0 pD 0.0@5 | tranco 27@0 braco_E  | laminaxcrina 3@12 laminaxcabeca 6@6 laminaxorelha_D 54@0 cargaxcrina 2@3 cargaxpescoco 57@3
vitoria         | tranco 16@17 antebraco_D  | laminaxcrina 2@12 laminaxcabeca 2@39 laminaxorelha_D 33@42 cargaxcrina 1@24 cargaxpescoco 50@27
queda          deriva mE 1.7@0^4 mD 0.0@35 pE 0.0@28 pD 0.0@28 | tranco 33@5 antebraco_E | fundo cabeca -2 
trote          deriva mE 1.1@12 mD 0.8@22 pE 1.0@22 pD 1.3@12 | tranco 21@4 braco_D  
correr         deriva mE 2.2@53 mD 2.2@63 pE 2.5@23 pD 2.6@33 | tranco 12@49 mao_E  | laminaxcrina 1@9 laminaxcabeca 6@12 laminaxorelha_D 59@3 cargaxcrina 2@63 cargaxpescoco 59@33
skill1         deriva mE 0.0@9 mD 0.0@9 pE 0.0@22 pD 0.0@22 | tranco 111@22 antebraco_E | fundo colar -3 | laminaxcrina 1@21 laminaxcabeca 4@24 laminaxorelha_D 26@24 cargaxcrina 2@9 cargaxpescoco 42@24
skill2         deriva mE 0.0@31 mD 0.0@31 pE 0.0@9 pD 0.0@9 | tranco 78@27 antebraco_E | fundo cabeca -3 | laminaxcrina 2@6 laminaxcabeca 4@30 laminaxorelha_D 50@21 cargaxcrina 3@36 cargaxpescoco 59@33
skill3         deriva mE 0.0@19 mD 0.0@19 pE 0.0@22 pD 0.0@22 | tranco 16@8 mao_D  | laminaxcrina 2@18 laminaxcabeca 2@42 laminaxorelha_D 19@39 cargaxcrina 1@6 cargaxpescoco 40@36
parte          deriva mE 0.0@12 mD 0.0@4 pE 0.0@4 pD 0.0@4 | tranco 23@12 coxa_E  
freada         deriva mE 0.0@5 mD 0.2@9 pE 0.0@8 pD 0.0@8 | tranco 42@9 braco_E  | laminaxcrina 4@6 laminaxcabeca 4@6 laminaxorelha_D 50@6 cargaxcrina 0@3 cargaxpescoco 58@12
vira90_E       deriva mE 0.0@22 mD 0.0@12 pE 0.0@25 pD 0.0@22 | tranco 20@7 canela_E  
vira180_E      deriva mE 0.0@24 mD 0.0@45 pE 0.0@30 pD 0.0@18 | tranco 21@40 canela_E  
vira90_D       deriva mE 0.0@12 mD 0.0@22 pE 0.0@22 pD 0.0@25 | tranco 20@7 canela_D  
vira180_D      deriva mE 0.0@29 mD 0.0@24 pE 0.0@18 pD 0.0@30 | tranco 21@40 canela_D  
dano_E         deriva mE 0.0@7 mD 0.0@9 pE 0.0@12 pD 0.0@10 | tranco 27@0 mao_D  
dano_D         deriva mE 0.0@10 mD 0.0@7 pE 0.0@12 pD 0.0@10 | tranco 27@0 mao_E  
dano_T         deriva mE 0.0@3 mD 0.0@3 pE 0.0@1 pD 0.0@7 | tranco 34@0 antebraco_E  
quebra         deriva mE 0.9@4 mD 0.0@25 pE 0.0@23 pD 0.0@21 | tranco 49@10 colar | fundo colar -1 
tomba          deriva mE 1.7@0^4 mD 0.0@24 pE 0.0@23 pD 0.0@21 | tranco 33@5 antebraco_E | fundo cabeca -2 
levanta        deriva mE 0.0@25 mD 0.0@33 pE 0.0@5 pD 0.0@0 | tranco 16@20 antebraco_D | fundo cabeca -3 
captura_entra  deriva mE 0.0@42 mD 0.2@7 pE 0.0@17 pD 0.0@21 | tranco 18@25 colar | fundo cabeca -1 
captura        deriva mE 0.0@8 mD 0.0@7 pE 0.0@35 pD 0.0@32 | tranco 13@66 colar | fundo cabeca -2 
captura_sai    deriva mE 0.0@25 mD 0.0@33 pE 0.0@16 pD 0.0@6 | tranco 26@9 colar  
natural         | tranco 11@11 colar  | laminaxcrina 0@60 laminaxcabeca 4@75 laminaxorelha_D 34@69 cargaxcrina 1@132 cargaxpescoco 54@66
reacao          | tranco 6@2 orelha_E  | laminaxcrina 1@42 laminaxcabeca 8@9 laminaxorelha_D 54@87 cargaxcrina 1@66 cargaxpescoco 56@3
carinho         | tranco 9@25 cauda  
```

## Não testado

Partida de verdade: dano, esquiva, bloqueio, interrupção, parede, declive e degrau.

## Virada em cadeia (`Fera.volta`)

- Cada parte tem a própria curva de rumo no mundo: olho, cabeça, peito, cintura e quadril. A raiz é a média entre peito e quadril; os ossos recebem só a diferença. A garupa fica no lugar até a coluna puxar.
- Limites macios: peito-quadril 46°, cabeça-peito 58°.
- Passos: a pata da frente de dentro abre; cada pata de trás sai um tempo depois, em par diagonal com a da frente. O passo do meio pousa perto do ombro (15% da postura adiantada), senão a perna não alcança.
- O peso é calculado: o corpo procura o meio das patas que vão segurar, e por isso sai de cima da pata antes de ela levantar.
- O olhar vai no JSON do clipe (`olhar`: lado, alto, piscada por quadro). O jogo precisa ler essa faixa; sem ela, a virada funciona, mas o olho fica parado.
- Medidas: `python ferramentas/atraso_fera.py 1099_veuprumo olha90_E`. Virada imponente de 90°: cabeça 0,67 s, peito 0,93 s, quadril 1,17 s (metade do giro); arco de 30°; deriva até 0,3 cm em 30, 60 e 120 Hz.

## Dedos, rosto e limites

- **Dedos:** dois ossos por pata (`dedoa/dedob` na frente, `dedota/dedotb` atrás). Ficam chatos quando o calcanhar sobe, fecham no ar e abrem ao receber peso. `@gbE` (0 a 1) estica a garra no golpe.
- **A sola inclui os dedos já dobrados** (`pe.sola_viva`). Separar dedos em ossos próprios sem isso faz a perna medir só a palma, e a ponta entra 6 a 14 cm no chão.
- **Rosto:** a bochecha segue 42% da mandíbula e a maçã sobe quando a boca abre.
- **Limites:** tronco, pescoço e mandíbula resistem perto do fim do curso (`LIM`, `BOCA`). Cotovelo e joelho têm faixa de ângulo (`DOBRA`); fora dela, o corpo sobe ou desce em vez de a perna esticar.
- **Manga no cotovelo:** a borda de cima divide o giro meio a meio entre braço e antebraço, com o mesmo peso em todas as voltas da borda. Rígida, sobra um canto; só no braço, puxa uma ponta; peso diferente entre as voltas dobra a borda para dentro.

## Marcha que nasce das patas (`Fera.reage`)

O corpo é calculado a partir das quatro patas: o quadril gira com a passada de trás, o peito com a da frente e a cintura e o lombo recebem a diferença com atraso. O peso pende para o lado que segura, cada pisada afunda o corpo e depois a cabeça, e a espádua de quem segura sobe. No galope, a coluna recolhe e abre do quadril para o peito.

Deriva da sola em 30, 60 e 120 quadros por segundo (`sola(hz)`): andar até 0,9 cm, trote 0,6 cm, galope 1,8 cm; meta 2,4 cm.

## Golpe em cadeia (`Fera.cadeia`)

- **O que endurecia:** `cena` freia todos os ossos em cada pose. Em `cadeia`, cada osso segue uma curva que atravessa as poses de passagem e so para onde o movimento inverte.
- **Atrasos em quadros:** quadril -1,2; cintura -0,7; lombo -0,3; peito 0; pescoço 0,8; cabeça 1,5; orelha 2,2; cauda 2,4 e 4,2. Somem nas pontas do clipe.
- As poses são diferenças sobre a espera (`K_`), e as patas saem e voltam para a base `CH`; assim o golpe emenda sem deslizar.
- **Pata no ar:** o arco passa longe do ombro. Alvo colado nele dobra o braço demais e o punho gira quase 180 graus em um quadro.
- **Colar no impacto:** deitar o pingente (`co=-70`) um pouco antes do contato.
- `garras` abre a garra; `mira` grava olhar e piscada no JSON.
- **Filmar dois modelos:** recarregue a página entre eles; `prepara` não tira o anterior da cena.
- Deriva da pata em 30, 60 e 120 quadros por segundo: garra 1,4 cm; quebra-gelo 0,7; aríete 0,2; ruptura 0,1. Meta 2,4 cm.

## Pancada, queda e captura

- **Pancada (`Fera.PANCADA`):** os atrasos se invertem. A cabeça leva o golpe e a onda desce por peito, lombo e quadril; a pata do lado oposto abre para segurar.
- **Queda:** os cotovelos cedem, o peito bate, a garupa vem depois e o queixo pousa. O corpo só pode descer junto com a cabeça: com a cabeça atrasada, a barba entra no chão.
- **Pouso do queixo:** com barba, erguer o pescoço enterra mais. Quem resolve é a cabeça (15 a 20 graus para baixo) com o pescoço quase reto. `_piso` solta o pescoço quando a correção passaria de 20 graus.
- **Captura não é derrota:** o peito encosta e a respiração continua, com o rosto virado para a cena e a garupa um pouco mais alta.
- **Levantar:** cabeça, peito, garupa e uma sacudida curta.
- **Gestos (`Fera.vida`):** a mesma cadeia por cima da espera. `passos` levanta uma pata e devolve no mesmo lugar.
