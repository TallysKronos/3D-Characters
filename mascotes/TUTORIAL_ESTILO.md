# Tutorial: deixar os modelos com a cara dos concepts

Como levar os Soulmonsters e a flora ao estilo dos concepts de Aurélia e dos quatro biomas. Junta as cinco regras do tutorial dos iniciais (Torrim, Boiote, Grãofo) com o que foi medido e testado aqui.

![Arte, modelo de hoje e modelo refinado](tutorial/estilo_1_refino.jpg)

## Por que os modelos destoam dos concepts

| O que se vê | Nos concepts | Nos modelos de hoje |
| --- | --- | --- |
| **Forma** | Curva limpa, poucas peças grandes | Quinas visíveis. Torrim, Boiote e Grãofo têm de 670 a 914 triângulos; o tutorial dos iniciais usa de 4.900 a 7.700 |
| **Sombra** | Um tom chapado, com beira curva | De 4 a 6 tons, em blocos que seguem as faces |
| **Olho** | Branco cortado por uma linha reta, íris pequena | Oval fechado, com aro preto grosso |
| **Cor** | Clara e limpa | Diferença típica de 9,6 (ΔE) para a arte; 20 de 100 mons estão visivelmente mais escuros |
| **Rosto** | Cada mon tem cara própria, que muda | Parado: olho e boca são pintura fixa. Só 4 de 116 mons têm o osso `queixo` |
| **Copa das árvores** | Andares separados, topo claro, barriga escura | Uma bola facetada em dois tons |

ΔE mede a distância entre duas cores: até 5 é difícil de notar; acima de 10, salta aos olhos. As maiores diferenças: `046_azuligero`, `050_azulume`, `120_lazinho`, `005_flautrevo` e `009_hiponilo`.

## Ordem de trabalho

Forma, olho, cor, detalhe, rosto vivo. Pintura não conserta silhueta.

## Parte 1: Soulmonsters

### Passo 1: refino automático

```bash
python mascotes/refina.py torrim saida.png
python mascotes/refina.py torrim saida.png grava
```

O primeiro mostra a arte, o antes e o depois. O segundo também grava `mascotes/refinados/torrim.glb`. O modelo original e o script do mon não mudam.

Ele faz três coisas:

1. **Forma:** põe lados e anéis intermediários nas peças de `tubo`. A silhueta é a mesma, sem as quinas.
2. **Cor:** troca cada rampa por dois tons tirados da arte.
3. **Olho:** redesenha os que usam `olho`, com a linha reta em cima e a íris menor.

Se uma parte piorar, desligue só ela: `sem=forma`, `sem=cor` ou `sem=olho`.

| Testado em | Triângulos antes | Depois | O que mudou mais |
| --- | --- | --- | --- |
| Torrim | 834 | 2.234 | Forma, sombra e olhar |
| Boiote | 914 | 2.248 | Cor e olhar |
| Grãofo | 670 | 1.534 | Forma e sombra |
| Flautrevo | 758 | 1.306 | Cor e cauda |
| Hiponilo | 1.881 | 3.832 | Pouco: falta silhueta |
| Azuligero | 1.266 | 1.724 | Pouco |
| Lazinho | 3.244 | 4.006 | Pouco |
| Rabbitknight | 6.374 | 6.694 | **Piorou:** perdeu a sombra que dava volume às pernas |

O refino não mexe em peças de `placa` e `molde` nem nos olhos feitos com `olhar`. Quanto mais o mon usa essas funções, menos ele muda. Em mon feito com `Pele`, como o Rabbitknight, não use: ele já é liso e perde as dobras, mesmo com `sem=cor`.

### Passo 2: o que ainda é feito à mão

Ponha a arte ao lado e pergunte, nesta ordem:

1. **A silhueta bate?** Pinte de preto a arte e o modelo. No Hiponilo falta o manto cair em pontas soltas; no Boiote, o focinho largo e a cauda grossa.
2. **As peças têm espessura?** Capuz, chapéu, pétala e folha são volumes, não chapas.
3. **As peças se fundem?** Ombro, coxa e pescoço nascem do tronco. Use `Pele`, de `pele.py`.
4. **O olhar é o mesmo?** Íris perto do nariz e linha inclinada dão firmeza. Pupila estreita só em réptil.

### Passo 3: cores

- Dois tons por material: a cor e a sombra dela.
- `python mascotes/cores.py 009` lista as cores da arte, da mais usada para a menos usada.
- A sombra muda de matiz: rosa vai para vinho, azul vai para anil. Nunca é só a cor com preto.
- Dourado, marfim e branco ficam reservados para detalhe e ponta.

## Parte 2: rosto vivo

![Riscaz, Runalce e Riscarion com oito expressões](tutorial/estilo_3_rosto.jpg)

Riscaz, Runalce e Riscarion rodando o `rosto.js` do jogo (versão 0.1.7). O rosto não faz parte da animação: é uma camada por cima dela, e por isso a mesma corrida pode sair brava ou assustada.

### Como funciona

| Parte | Como mexe |
| --- | --- |
| Olho, pálpebra, íris, corado, lágrima | O jogo desenha a cada quadro, sobre uma textura sem olho nem boca |
| Linha da boca | Desenhada também; `sorriso` sobe ou desce o canto |
| Boca aberta, focinho comprido ou bico | Peça de verdade no osso `queixo`, que abre até 26 graus |
| Boca aberta, focinho curto | Pintada: `pintada: 1` nas medidas |
| Orelhas e cabeça | Giram alguns graus somados à animação |
| Quem usa capacete | `fenda`: a luz da viseira muda de forma, e não há boca |

São 10 caras: neutro, feliz, animado, bravo, triste, assustado, desconfiado, piscadinha, dormindo e ferido. O jogo escolhe: bravo ao atacar, ferido ao apanhar ou cair, animado ao vencer. Parado, o mon pisca, faz uma cara à toa de vez em quando e dorme depois de 40 segundos.

### O que o modelo precisa ter

1. **Osso `queixo`**, filho de `cabeca`, com a junta no canto da boca, perto da orelha. Nele vão mandíbula, língua e dentes de baixo.
2. **Interior da boca** com cor própria: escuro no fundo, língua rosada. Sem ele, abrir a boca mostra um buraco.
3. **Ossos `orelha_E` e `orelha_D`**, quando houver orelha.
4. **Segunda textura, a limpa:** a mesma, sem olho e sem linha da boca.
5. **Dados no material** (`extras.rosto`): número da imagem limpa, retângulo da cabeça na textura, medidas do olho e da boca e as 10 expressões.

O olho e a boca seguem a posição de repouso do modelo. Mudou a cabeça, meça de novo.

### Antes de aprovar

- Veja as 10 caras de frente, a 45° e de lado.
- `animado` e `assustado` abrem mais a boca: procure fresta no canto e dente atravessando o focinho.
- Em `feliz` e `dormindo` o olho fecha: o traço da pálpebra precisa aparecer contra a cor do pelo. No Runalce, que é escuro ali, ele quase some.

### Exemplo pronto: Hiponilo

![Hiponilo com as 10 caras, de frente, a 38 graus e de perfil](tutorial/estilo_4_hiponilo.jpg)

`python mascotes/dex/009_hiponilo_vivo.py` gera uma versão separada; o Hiponilo original não muda. As ferramentas ficam em `rosto_vivo.py`:

| Função | Para que serve |
| --- | --- |
| `corte` | Uma seção da cabeça, com lábio e céu da boca |
| `pousa` | Acha o ponto da pele e a direção do olho, para o desenho encostar na cabeça |
| `medidas` | Monta os dados do olho e da boca |
| `grava` | Salva o GLB com a textura limpa e as 10 caras |

![Arte, primeira versão (em cima) e versão atual (embaixo)](tutorial/estilo_5_antes_depois.jpg)

A primeira versão (em cima) funcionava, mas perdeu o traço de mangá e a cara de filhote. O que trouxe de volta:

- **Olho redondo:** `abre` por volta de 1,95 no neutro. Com 0,9 o olho vira amêndoa com cílio comprido. `bravo: .7` inclina a pálpebra e mantém o olhar decidido.
- **Cabeça em esferas:** crânio em bola, bochechas e focinho curto somados numa pele só, em vez de um bloco comprido.
- **Boca pequena:** a linha só aparece na frente do focinho (`fim` perto da ponta).
- **Sombra desenhada:** três tons chapados, com brilho no focinho e sombra sob a bochecha.
- **Peças gordas:** orelha em disco, presa em gota, corda como faixa na testa.
- **Prévia com o contorno e a luz do jogo.** Sem eles, o modelo parece liso e realista, e o julgamento sai errado.

Dois cuidados técnicos: `grava` estica a cor das bordas da textura, para não aparecer risco cinza nas emendas; e gerar o modelo de novo apaga o clipe `carinho`, que volta com `carinho.py --grava`.

### Receita para o próximo mon

O Hiponilo foi aprovado como modelo. Copie `dex/009_hiponilo_vivo.py` e siga a ordem:

1. **Amplie o rosto na arte.** Anote a forma do crânio, a altura do olho, o comprimento do focinho e onde a boca termina.
2. **Troque só a cabeça.** O corpo vem do script original, com `refina.liga(nome, sem=('olho',))`.
3. **Ajuste as três formas em `raio`:** crânio (`C0`, `R0`), bochecha e focinho (`F0`). `ZS` são as fatias da cabeça e `ZQ`, as da mandíbula.
4. **Escolha a altura do lábio** (`LABIO`). Acima dela é cabeça; abaixo, mandíbula, com o mesmo contorno.
5. **Pinte sem olho e sem linha da boca:** pele, sombra, brilho, narinas e o interior da boca.
6. **Encoste o olho** com `pousa` e monte os dados com `medidas`. Comece com `k: .50` e `abre: 1.95`.
7. **Acerte primeiro o neutro.** É a cara que mais aparece; as outras nove partem dela.
8. **Compare com a arte** de frente, a 35, 60 e 88 graus, com o contorno e a luz do jogo.
9. **Rode as animações** e reponha o clipe `carinho`.

### Mais três exemplos aprovados

![Arte, antes e agora: Lacertubo, Bicapena e Jubarco](tutorial/estilo_6_tres.jpg)

| Mon | Tipo de rosto | O que muda na receita |
| --- | --- | --- |
| Lacertubo (`029_lacertubo_vivo.py`) | Facetas de pipa, focinho comprido | Cabeça ponto a ponto, sem arredondar (`sem=('olho', 'forma')`); olho estreito com `abre: 1.1` |
| Bicapena (`051_bicapena_vivo.py`) | Bico | A cabeça fica; só o olho sai da pintura e o bico gira até fechar. Não há linha de boca |
| Jubarco (`118_jubarco_vivo.py`) | Corpo de pele contínua | A cabeça antiga sai antes de a pele ser costurada; a nova é uma peça separada, com a emenda sob a juba |

Para os próximos, `rosto_vivo.py` já traz `Cranio` (soma as formas e faz a mandíbula), `tons`, `fecha_boca` e `caras`.

**Modele a boca fechada.** O jogo soma a abertura ao repouso; quem nasce de boca aberta abre em dobro. Se a arte mostra a boca aberta, diga isso no neutro (`boca: .45` no Bicapena).

Máscara preta em volta do olho esconde a pálpebra fechada: ponha a mancha atrás do olho, não embaixo dele.

### Trio fofo (aprovado)

![Arte, antes e agora: Lazinho, Marulume e Flautrevo](tutorial/estilo_7_fofos.jpg)

- **Lazinho** (`120_lazinho_vivo.py`): rosto dentro de capuz. O rosto precisa encher a abertura, senão aparece um vão de perfil.
- **Marulume** (`010_marulume_vivo.py`): golfinho. Bola mais bico curto e grosso; bico fino e comprido vira pato.
- **Flautrevo** (`005_flautrevo_vivo.py`): olho grande em cabeça pequena; orelhas com espessura, uma rasgada e outra enrolada.

**Comece a boca só no focinho.** Se ela nasce lá atrás (`zboca`), a emenda da mandíbula atravessa a bochecha.

**Feche a nuca e olhe de costas.** O primeiro anel da cabeça fica aberto; junte todos os pontos dele num só.

**Pano com forro precisa de `rv.separa_forro(m)`.** O jogo desenha os dois lados de cada face; pano e forro no mesmo lugar fazem o forro cobrir o desenho da frente.

### Filhotes (aprovado)

![Arte, antes e agora: Caramund criança, Galhim e Ossito](tutorial/estilo_8_filhotes.jpg)

- **Caramund criança** (`072_caramund_crianca_vivo.py`): cabeça em bola e focinho curto de filhote.
- **Galhim** (`097_galhim_vivo.py`): cabeça pequena, então o olho também encolhe. Tufo de bochecha comprido aparece por baixo do queixo a 40° e parece um dente.
- **Ossito** (`154_ossito_vivo.py`): boca até embaixo do olho. O pescoço precisa parar antes da boca, e ela leva um fundo escuro próprio.

**Orelha solta foge da mão no carinho.** Reponha o clipe com `SEM="orelha|orelhb" python carinho.py --grava NOME`.

### Crescidos (aprovados)

![Arte, antes e agora: Caramund, Galhombra e Ossavento](tutorial/estilo_9_crescidos.jpg)

- **Caramund** (`070_caramund_vivo.py`): em cima é capacete, embaixo é rosto humano. O focinho do elmo não abre; quem abre é o queixo humano. Refeito depois da foto acima:

![Caramund: arte, antes e agora](tutorial/estilo_10_caramund.jpg)

  - Guerreiro adulto tem **cerca de 8 cabeças de altura** (medido na ficha). Com 6,5 ele parece boneco.
  - Elmo é **placa, não pele**: seções com quina (`molde`), vinco no meio, olho num plano a 45° e abas em bico no rosto e na nuca.
  - Modele a cabeça **nas medidas do desenho ampliado** (1 unidade = 1 ponto) e converta no fim: frente e perfil batem de primeira.
  - Asa aberta: desenhe os panos num plano só (`W(s, y, n)`), atrás do braço, e recorte a beira em arcos.
- **Galhombra** (`177_galhombra_vivo.py`): refeito, porque a versão da foto acima trocou o olho da arte por um olho de anime com branco e cílio:

![Galhombra: arte, original, reprovada e agora](tutorial/estilo_12_galhombra.jpg)

  - **O olho segue a arte; o anime fica no traço** (contorno, cor chapada, brilho). Antes de modelar, responda: a arte tem branco? tem cílio? qual a forma da íris?
  - **Olho sem branco** (inseto, bicho de olho inteiro colorido): faça uma bolha do tamanho exato da íris que o jogo desenha (`.0685 k` por `.0905 k`) e passe a pintura dela para `grava`. O branco cai fora da peça e a pálpebra continua piscando.
  - Íris redonda: encolha o eixo do lado em `MED['olho'][2]`. Use `abre` perto de 3,2 e `olharX`/`olharY` em zero, senão o branco aparece.
  - Achate a pele em volta (encaixe) para a borda da bolha não afundar.
  - No teste, não abra na mesma página duas versões com o mesmo nome em `medidas`: a segunda herda o olho da primeira.
- **Ossavento** (`153_ossavento_vivo.py`): cara refeita pela ficha: morcego, com olho em fenda inclinada e moldura escura:

![Ossavento: arte, antes e agora](tutorial/estilo_13_ossavento.jpg)

  - **Descubra que bicho é antes de modelar.** Com focinho comprido ele virava lobo, mas é morcego: focinho curto e alto, nariz pequeno e osso em V saindo do próprio nariz (folha nasal).
  - Meça a cara em **larguras de olho**, na ficha: nariz 1,1 à frente e 1 abaixo do olho; queixo 1,6 abaixo; osso até 2 acima.
  - **Risco vertical no focinho:** massa que acaba de repente perto da ponta torce os anéis. Use uma massa só, que suba até a testa.
  - **Fenda inclinada:** gire os eixos do olho (`GIRO`) e encolha a altura (`FINO`) em `MED['olho']`. Pupila fina: `pupila` perto de 0,7.
  - **Moldura escura** em pelo escuro: pinte em volta do olho e deixe a pálpebra na cor do pelo, senão o olho fechado some.
  - Pinte moldura e riscas nas coordenadas do olho (`plano`), assim tudo gira junto.
  - **Olho que some de lado:** vire o plano um pouco para o lado e achate a pele nele. Girar demais estreita o olho de frente, e a frente manda.

**Boca humana** (`malha_rosto` em `070_caramund_vivo.py`): queixo em peça separada abre como gaveta e parece ruim. Faça o rosto numa pele só (`carta`), com um corte na linha da boca:

![Boca do Caramund: antes e agora](tutorial/estilo_11_boca.jpg)

- **Pesos:** no canto do corte, quase tudo na `cabeca`; no meio do lábio de baixo, tudo no `queixo`. A boca abre em curva e a bochecha estica.
- **Dentro:** fundo escuro com a língua pintada, preso ao `queixo` e colado na pele; dentes de cima presos à `cabeca`.
- **Fechada:** um traço fino e reto que afina nos cantos, e uma sombra curta embaixo. Nada de lábio em relevo.
- **Perfil:** lábio à frente, dobra e queixo, medidos na ficha. Cara brava fica de boca fechada: aberta, ela parece sorrir.

**Anel que some:** se o corte da boca (`zboca`) começa onde o crânio ainda não desce até o lábio, o anel fecha num ponto e abre um buraco na nuca.

Os iniciais refeitos ficam em `arte-3d/estudos`, no projeto do jogo. O que `refina.py` produz para eles é só estudo e não substitui os do jogo.

## Parte 3: flora

![Prévia do jogo, concept e estudo](tutorial/estilo_2_arvore.jpg)

O estudo é a Pomareira, em `mascotes/flora/01_pomareira.py`, com 4.000 triângulos e 13 cores. Para ver:

```bash
python mascotes/flora/01_pomareira.py saida.png
```

### Receita da copa

1. **Andares separados**, um por galho, com ar entre eles. De quatro a cinco bastam.
2. **Cada andar é um cacho:** uma cúpula baixa no meio e de seis a oito menores na beira. Uma cúpula lisa sozinha vira cogumelo.
3. **A luz é do andar inteiro**, não de cada gomo: floração em cima, verde claro no meio, verde escuro na barriga.
4. **A troca de cor é recortada** em pequenas ondas, que sugerem folhas sem modelar nenhuma.
5. **O fruto pende abaixo da beira**, contra o fundo, para ser visto de longe.
6. **O tronco faz um S** e engrossa muito na base, com raízes que abraçam o chão.

### As 16 plantas em cinco receitas

| Receita | Plantas | O segredo |
| --- | --- | --- |
| Copa em andares | 01 Pomareira, 05 Manto-rubro, 09 Mangue-pérola, 13 Vidoeiro-coroa | Vão entre andares e tronco com gesto. No 05, beira em ponta com filete âmbar; no 13, galhada nua e cortinas pendentes |
| Roseta de folhas | 04 Trevo-de-sol, 06 Roseta de veludo, 12 Leque-dourado, 14 Samambaia-corvo | Folha com dobra no meio e verso de outra cor. Filete e lua são pintados |
| Haste com flor | 02 Flor-ninho, 07 Presa-de-lua, 10 Trombeta de maré, 15 Sino de geada | Flor é volume oco; haste em curva; alturas diferentes |
| Haste com bola | 03 Capim-pompon, 11 Alga de vidro | Uma massa clara por bola, com recorte só no contorno. Sem transparência em camadas |
| Rasteira | 08 Cipó-de-nó, 16 Líquen-galhada | Peças que se repetem e escondem a emenda |

### Quantos triângulos

Ponto de partida, ainda sem teste no jogo: 3.000 a 4.000 para árvore perto do caminho, 600 a 1.200 para planta de destaque e 100 a 300 para o que se repete no chão. Árvore distante precisa de uma versão leve.

### Cuidado com as fichas

- A paleta da ficha começa pelo tom mais escuro. Usado como cor principal, ele apaga a planta: a casca da Pomareira é `6A4231` na ficha, mas a cor mais usada no desenho é perto de `CA956E`. Meça na prancha.
- As pranchas têm frente, perfil e costas, mais peças soltas e crescimento. Falta a vista de cima, que é a mais próxima da câmera do jogo em plantas baixas.

## Conferir

- [ ] De longe, em tamanho pequeno, dá para reconhecer?
- [ ] A sombra tem um tom só e beira curva?
- [ ] O olhar é o da arte, de frente, a 45° e de lado?
- [ ] Mon e planta parecem do mesmo mundo quando postos juntos?
- [ ] O validador terminou com `APROVADO: 0 erros` (Soulmonsters)?
- [ ] As 10 caras funcionam de frente, a 45° e de lado (quem tem rosto vivo)?
- [ ] As animações foram vistas na tira (`tira.py`)?

## Pedido pronto para uma IA

> Leia `mascotes/TUTORIAL_ESTILO.md` e `mascotes/GUIA.md`. Refine [número e nome]. Comece por `refina.py` e me mostre arte, antes e depois. Depois corrija no script a silhueta e as peças que faltam, comparando com a arte em frente, 45° e perfil. Não troque o modelo original sem eu aprovar e não faça commit sem eu pedir.

### Papisco e felinos (aprovado)

![Arte, antes e agora: Papisco, Raibroto e Raisoberano](tutorial/estilo_14_felinos.jpg)

- **Papisco** (`155_papisco_vivo.py`): cachorrinho de olho redondo e boca entreaberta no neutro (`boca: .35`). O pelo preto só começa acima do meio do olho; assim a pálpebra fechada continua aparecendo.
- **Raibroto** (`170_raibroto_vivo.py`): cara quase plana, olho amendoado de cílio comprido e boca pequena entre as presas. O guizo desceu para não tapar o queixo.
- **Raisoberano** (`172_raisoberano_vivo.py`): tigre adulto, com olho pequeno (`k: .20`) e severo, sabres do tamanho da cara e juba caída.

![Raisoberano: arte, focinho comprido e focinho curto](tutorial/estilo_15_raisoberano.jpg)

**O focinho é o da espécie.** Comprido e afinado, todo bicho vira lobo. Felino tem cara curta e larga: focinho em bloco, nariz logo abaixo dos olhos, queixo forte e sabres saindo do lábio.

![Olho do Raisoberano: arte, antes e agora](tutorial/estilo_16_olho_felino.jpg)

**Olho severo de fera adulta**, medido na ficha: pálpebra de cima quase reta, de baixo curva, canto de fora cerca de 26 graus mais alto.
- Gire o eixo do olho (`GIRO` de 10 graus; a pálpebra do jogo já soma uns 14).
- `abre` baixo (.66) com `bravo: .6` deixa a pálpebra de cima reta. Com `abre` perto de 1 o olho volta a ser redondo.
- `olharY: -.9` desce a íris, para ela não sumir atrás da pálpebra.
- Pinte o delineado em cunha nos dois cantos, na pele. Só nos cantos: em cima do olho ele sobraria nas caras de olho fechado.

**Risco preto cruzando o olho é dobra na malha.** Acontece em cara plana quando o crânio e o focinho fecham em alturas diferentes. Centre os dois no mesmo eixo (`E`), com o crânio mais alto para cima do que para baixo, e use `solda` baixa (3 a 4).

**Boca pequena:** `zboca` precisa ficar à frente do crânio e da bochecha. Se eles ainda existem ali, a mandíbula sai da largura da cara.

### Farpim, Pavioz e Borealvo (aprovado)

![Arte, antes e agora: Farpim, Pavioz e Borealvo](tutorial/estilo_17_parentes.jpg)

- **Farpim** (`094_farpim_vivo.py`): olho em pé (`AL` multiplicado por 1.22), íris escura em cima e âmbar embaixo. O raio torto vai numa faixa rente à pele, porque a textura do rosto é espelhada.
- **Pavioz** (`156_pavioz_vivo.py`): olho comprido e inclinado (`GIRO` de 17 graus), bico de osso com a parte de baixo que abre.
- **Borealvo** (`054_borealvo_vivo.py`): sobrancelha pesada encostada no olho, mandíbula com presas e boca caída nos cantos.

**Olho e boca em peças diferentes:** `rv.grava(..., tudo=True)` deixa o rosto desenhar na textura inteira.

**Boca com desenho próprio** (em "w" ou caída): curve o lábio na malha, guarde a forma reta em `P0` e pinte a linha na borda do lábio. Sem `boca` nas medidas, o jogo não desenha outra linha por cima; em troca, `sorriso` deixa de ter efeito.

### Azulim, Brasim e Brotim (aprovado)

![Arte, antes e agora: Azulim, Brasim e Brotim](tutorial/estilo_18_bebes.jpg)

- **Azulim** (`047_azulim_vivo.py`): olho grande e marrom, bico curto que abre. Asas e fitas agora mostram a frente certa.
- **Brasim** (`058_brasim_vivo.py`): o neutro é de olho fechado, em arco azul-água pintado na pele. O arco some embaixo do olho quando ele abre.
- **Brotim** (`060_brotim_vivo.py`): olho de botão numa folha oval rente à pele, com o arquinho do olho fechado já pintado nela.

**Pano com frente e avesso:** `rv.avesso(Mascote)`, antes de carregar o corpo, separa os dois lados. Sem isso, o avesso pode cobrir a frente.

**Risco no meio do rosto:** `rv.margem(m)` dá folga às peças na textura, para a cor de uma não vazar na outra.

**Cara redonda, sem focinho:** pinte a boca aberta na pele e cubra com `rv.casca` no osso `queixo`; ela desce e mostra a boca.

### Família Gambalhote (aprovado)

![Arte, antes e agora: Cavaleiro, bebê, Gambalhote e jovem](tutorial/estilo_19_gambalhote.jpg)

- **Cavaleiro (099) do zero.** Só as animações vieram do modelo antigo. O corpo usa as alturas da ficha, com a perna um pouco mais longa. A silhueta vem do contraste: cintura fina contra ombro em ponta, placa do quadril que desce na diagonal (reta, ela vira abóbora), joelho fino e bota aberta para fora.
- **Ouro só na borda que importa** (ombreira teal, joelho, punho, gola). Friso igual em toda peça achata o desenho.
- **`boca_humana.py`**: rosto humano sob elmo, pele única com corte na boca, pelo método do Caramund adulto. Recebe escala e posição, então serve para outros cavaleiros.
- **`gamba_vivo.py`**: cabeça comum ao 098 e ao 101. O focinho tem de afinar até a luneta; cara chata com um tubo colado não funciona.
- **Olho do bebê sem branco**: placa em amêndoa, menor que a íris do jogo, então o âmbar a enche inteira.

`pintada: 1` só serve para o tamanho do Riscotim: a altura da boca é fixa no código do jogo. Nos outros, use mandíbula.
