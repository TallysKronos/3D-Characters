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

### Balancorda, montaria que leva o tamer na rede (aprovado)

![Balancorda](tutorial/estilo_122_balancorda.jpg)

- **Rede que balança de verdade:** a rede tem osso próprio, na lista `pendura`, e fica a prumo quando o corpo inclina. As cordas têm só duas fileiras, uma presa no corpo e outra na rede: ficam retas em qualquer pose.
- **Corda por cima do pano:** ponha a corda na superfície da vela, medida ponto a ponto (`sobre`). Corda solta afunda no pano e aparece picotada.
- **Peças do mesmo lugar, mesmo peso:** vela, corda e nó usam uma conta só, pelo lugar (`poe`). Com um osso por peça, a corda descola do pano no golpe.
- **Juba:** cada mecha nasce na pele (`J`), larga e com ponta. Mecha colada em cima de um ovo parece casca.
- **Tamer sentado:** meça o braço antes. As duas cordas da frente ficam a mais de um braço uma da outra, então ele senta perto de uma, segura nela por dentro e descansa a outra mão na coxa.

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

### Linha do Tiquim: Tiquim, Casquim, Batuqueiro, Rufarão e Marasqui (aprovado)

![Linha do Tiquim](tutorial/estilo_123_tiquim.jpg)

- **Braço que toca instrumento:** a mão persegue o ponto do golpe (`Torto.leva`), e `Torto.falta` diz quanto sobrou. Girar o braço no olho erra o contato ou tapa o rosto.
- **Pata comprida de siri:** o `Caranguejo` comum estica a canela como pistão, e em pata longa ela descola da coxa. Use o `Pernado` do Marasqui (`dex/1050_marasqui_vivo.py`): peças rígidas, ponta no lugar, junta que dobra. Veja de perto ataque, dano, vitória e queda.
- **Montaria com sela:** o casco precisa de cintura onde a perna desce. Teste o tamer antes de fechar o volume. O tornozelo fica atrás da correia do estribo; em cima dela, a correia corta a bota.
- **`casca_` com a primeira fileira toda em `a = 0`:** a peça inteira é achatada no meio. Comece a grade um pouco para fora.
- **Topo redondo na pele contínua:** fatias deitadas saem em degraus. Faça a calota com fatias da frente para trás.

### Montarias de cabine: Bastiatu e Abissonda (aprovado)

![Bastiatu e Abissonda](tutorial/estilo_124_montarias.jpg)

- **Tampa que fecha:** modele fechada, rente ao casco, e abra por conta (sobe, tomba). Fechar é desfazer a conta, então o encaixe sai exato.
- **Tampa aberta:** confira de frente e de lado com o corpo robusto, o mais alto. Inclinada demais, ela mostra o forro de frente; baixa demais, tapa os olhos.
- **Peça transparente:** o jogo lê uma malha opaca por mon. O vidro vai em outro `.glb`, com as posições contadas a partir do osso que o carrega.
- **Boca em pele redonda:** focinho em fatias finas de elipsoide e recorte em 16 linhas. Com 5 linhas o lábio sai serrilhado.
- **Cauda perto da cabine:** meça a menor distância entre as duas em todos os clipes, não só no golpe.

### Guerreiros de arma grande (prancha 125, aprovada)

![Lobo-Pastor, Ornitorrinco-Remador e Tigre-de-Cristal](tutorial/estilo_125_guerreiros.jpg)

- **Arma de duas mãos:** prenda a arma numa mão só e recalcule a outra em cada quadro, a partir de onde a pegada foi parar (`tranca` em `1054_remador_vivo.py`). Assim a mão nunca solta, nem entre dois quadros-chave.
- **Escudo grande:** mova o escudo em pé, por deslocamento (`Fera` em `1055_tigre_vivo.py`), e meça a folga até a perna em todos os clipes. A perna que passa no andar é o pior caso.
- **Pano com avesso:** faça a volta completa na malha e pinte pelo `t.u`, não pela normal. Se a grade foi invertida para a face olhar para fora, o `t.u` também inverte.
- **Peça que arrasta no chão:** quem toca primeiro o chão levanta o corpo todo. Na queda, suba rabo, aba e ponta de arma.
- **Juba:** mecha que acaba dentro do volume vira cabeça de urso. A ponta tem de sair da silhueta.

### Asas enormes que arrastam e montaria de voo: Aurivento (aguardando avaliação)

1. **A pena arrasta girando inteira na raiz.** Prender uma junta no chão e dobrar a pena como uma perna faz a ponta pular de um quadro para o outro. Em `voo_vivo.py`, a pena guarda a curva e a ponta escorre rente ao piso.
2. **Asa fechada e asa aberta pedem penas a mais.** As lilases e as coberturas internas ficam escondidas no parado e tapam os vãos no voo.
3. **Focinho estreito pede o olho pelo lado.** O plano calculado de frente saiu virado para dentro da cabeça, e o olho sumiu sem nenhum erro no validador. Use `olho_n(..., de=(z, normal))` e olhe o rosto de perto antes das poses.
4. **Quem é alto oferece a mão.** O tamer pisa na palma, a mão sobe e ele passa para o pescoço. O pé que pisa manda na altura do quadril; o que está no ar é que se encolhe.
5. **O assento decide o pescoço.** Com o pescoço esticado como na ficha, a coroa atravessa quem monta. No voo ele fica mais recolhido.

### Punho que carrega peso e raia que nada: Tigre de Basalto e Vitarraia (aguardando avaliação)

1. **Punho apoiado é uma perna.** `finca` em `punho_vivo.py` prende a mão no chão e recalcula ombro e cotovelo em cada quadro. Se o ombro se afasta, a manopla inclina em volta do apoio. No andar ela dá um passo próprio; no golpe, solta e volta a cravar.
2. **Manopla grande se mede como cilindro.** Contar vértices próximos não diz se atravessou. Meça quanto cada parte entra no cilindro da manopla, em todos os clipes, e abra o braço para fora quando passar.
3. **Fenda de lava é uma fita, não um vão.** O vão entre pedras some de lado. Uma fita em zigue-zague, rente à pedra, aparece de todos os ângulos.
4. **Boca cortada se pinta pelo corte.** Guarde as medidas do volume cortado e pinte o que encosta nele (`dentro_c` em `1058_vitarraia_vivo.py`). Pela direção da face, o vermelho vaza para o queixo.
5. **Quem nada não se assenta pela ponta mais baixa.** O corpo dá um tranco quando outra garra passa a ser a mais baixa. `flutua`, no mesmo arquivo, segura a altura pelo corpo.
6. **Mãos apoiadas são espelhadas.** O eixo da mão direita é o espelho do da esquerda; com o mesmo eixo nas duas, uma palma vira para cima. Confira de frente.

### Trio por fichas: Azurak, Nivara e Ignidra (aguardando avaliação)

1. **Fichas que se contradizem pedem uma escolha escrita.** Na Nivara, as vistas pequenas mostram um manto simétrico; a 3/4, a de ação e a argila mostram asa de um lado e cauda do outro. Siga o grupo maior e diga qual foi.
2. **Boca que abre se modela fechada.** Na Ignidra os dentes ficam para dentro e curtos em repouso; `maxila` e `mandibula` giram para abrir. Confira fechada, aberta, de frente e de lado.
3. **Aro com tampa: confira o lado da face.** `torno` fechado some por trás. Use `aro_t` ou `anel_z(dentro=...)`, em `dex/moldura.py`.

### Breuivo: lobo em quatro apoios e ciano de fantasma (APROVADO)

1. **A espera é a pose da prancha.** O corpo nasce em pé, mas a espera é de quatro. `quatro.py` prende os pulsos no chão, e `falta` baixa o corpo quando o braço não alcança. `onde`, em `corpos.py`, não conta o quanto a pose abaixa: use `lugar`.
2. **Sombra dura no lugar certo.** `luz.py` posa o modelo como na espera e calcula oclusão, luz e sombra projetada; `instala_chapada` corta isso em dois tons. A pessoa pediu primeiro a versão com degradê (`instala`) e, com a forma acertada, voltou ao mangá chapado.
3. **Pelo é mecha comprida, não telha.** Raiz na cor da sombra e um sulco que some na ponta. Fileira curta e larga vira escama de dragão.
4. **Ponha a cabeça ampliada ao lado da ficha.** De longe parecia certo; de perto, o crânio era estreito, os olhos ficavam na quina e o creme parecia pétala.
5. **Olho em fenda numa cabeça baixa:** a inclinação aumenta na vista de frente. Gire menos do que mede no desenho.
6. **Confira o olho no visor, não só na foto.** O motor redesenha a íris: `pupila` zero divide por zero e o olho some. Para olho sem pupila, use .12.
7. **Fantasma: translúcido sem contorno preto.** `fantasma.py` põe os triângulos ciano no fim da lista e `fantasma.js` desenha primeiro a profundidade, depois a cor, depois um halo em quatro cascas. Sem a primeira passada a chama mostra o próprio avesso. O halo afina onde a peça afina.

### Família Caravelume: nado com onda e remo (aprovado)

![Remim, Viraquilha, Velavolta e Caravelume](tutorial/estilo_132_familia_caravelume.jpg)

1. **Meça o bicho antes de animar.** As metas e as fontes estão em `tecnicas/NADO.md`; `ferramentas/fluidez.py` lê o GLB e diz se a cauda, a remada e a emenda do laço chegaram lá.
2. **Mastro tem de sair do pano.** Vela com barriga engole o tubo: o mastro segue a mesma curva da barriga, pela frente e por trás.
3. **Sombra por altura, não pela face.** O corte pela direção do triângulo faz ziguezague em pele lisa.
4. **Boca grande se pinta pela medida da boca.** Limitar pela direção da face deixa a beira rasgada.
5. **Carinho em bicho com remo e vela:** `SEM="remo|pa|borla|mastro|leva|leme|rabo"` e `LIMPO=1`, senão a mão pousa no remo ou na vela.

### Família Bordalume: ave de linha e agulha (aprovado)

![Pespim, Cerzibico, Alfineteiro e Bordalume](tutorial/estilo_133_familia_bordalume.jpg)

1. **Ave anda com a cabeça parada.** O pescoço tem IK próprio: a pose diz onde a cabeça fica no espaço, e o corpo passa por baixo. Metas e fontes em `tecnicas/AVE.md`.
2. **Fio é corrente de ossos.** `fio_` põe a junta no meio de cada pedaço, e a emenda não abre. O fio deita no chão e nunca levanta o corpo.
3. **Asa aberta sai em diagonal para trás.** Assim ela se lê de frente e de perfil.
4. **Rede vai no meio da pena.** Com o tubo mais grosso que a pena, o bordado aparece pela frente e pelas costas.
5. **Olho de cabeça estreita se aponta à mão** (`olho_u`), e a sobrancelha sobe até deixar o olho aparecer de frente.

### Família Loucatlas: quadrúpede de porcelana (aprovado)

![Ervilim, Praterrante, Travessal e Louçatlas](tutorial/estilo_134_familia_loucatlas.jpg)

1. **A louça manda no corpo.** O prato se nivela e o corpo se mexe embaixo dele. Metas e fontes em `tecnicas/CARGA.md`.
2. **Ervilha rola por conta.** Ela responde à aceleração e à inclinação do prato; a pose só diz para onde levá-la.
3. **Louça tem frente e verso.** Use `tigela` e `gira_`, de `dex/louca.py`: o `torno` comum pinta o lado de dentro como o de fora.
4. **Desenho azul se pinta na medida da peça.** `flor`, `onda_` e `disco_louca` dão a volta no eixo, e o motivo não estica.
5. **Carinho**: 1071 com `SEM="tampa|coxaf|pef"`, 1072 com `SEM="prato|ervilha|fita|orelha"`, 1073 com `SEM="prato|asa|folha|borla|tufo"`, 1074 com `SEM="bacia|ervilha|disco|fita|tufo"`.

### Família Equinóxia: fita de duas cabeças (aprovado)

![Fitim, Fiapoente, Laçanoite e Equinóxia](tutorial/estilo_135_familia_equinoxia.jpg)

1. **Um trecho segura, o outro viaja.** A fita anda como cobra: apoio parado no chão, o resto erguido e levado à frente. Metas e fontes em `tecnicas/FITA.md`.
2. **Fita tem frente e avesso.** `banda`, de `dex/seda.py`, recebe a direção da face de fora em cada ponto; mudar essa direção torce a fita e mostra o vinho.
3. **Aro fechado são duas cadeias.** Elas saem do quadril e se encontram no nó do laço.
4. **As duas cabeças não se copiam.** A acordada mira; a que dorme só respira e é levada.
5. **Carinho**: 1075 com `SEM="ponta|^no$"`, 1076 com `SEM="fita|aba"`, 1077 com `SEM="juba|crista|sono|fita"`, 1078 com `SEM="ju|so|crista|fita"`.

### Família Baritonte: tromba, orelha e arma nas duas mãos (aprovado)

![Sussurim, Ecofante, Clarimante e Baritonte](tutorial/estilo_136_familia_baritonte.jpg)

1. **Tromba é corrente de ossos.** A dobra corre da base à ponta com atraso. Metas e fontes em `tecnicas/TROMBA.md`.
2. **Cada orelha tem ordem própria.** Uma vira antes da outra; a metade de fora chega depois.
3. **Orelha-sino tem dois lados.** `orelha_`, de `dex/concha.py`, afunda as duas faces para o mesmo rumo e pinta dentro e fora em separado.
4. **A arma manda, as mãos seguem.** Mova a arma; os dois braços são resolvidos até as pegadas em todo quadro.
5. **Carinho**: 1079 com `LIMPO=1 SEM="rabo|orelhb|^tr[23]$"`, 1080 com `LIMPO=1 SEM="rabo|orelh"`, 1081 com `SEM="rabo|orelh|garfo|tr[2-5]|cabeca"`, 1082 com `LIMPO=1 SEM="arma$|orelh"`.

### Família Duplarcano: dono, sombra e cordão (aprovado)

![Breuzim, Sombrirmão, Laçombra e Duplarcano](tutorial/estilo_137_familia_duplarcano.jpg)

1. **Capuz de quina nasce de `casco`.** Cada fatia é um oval com pontas; barras redondas deixam a beira serrilhada.
2. **A sombra copia, atrasada e maior.** `eco` liga cada osso dela ao do dono. O que a pose mandar nela soma por cima.
3. **Corda é corrente com presilhas.** Diga em `prende` quem segura cada nó. Fontes e medidas em `tecnicas/SOMBRA.md`.
4. **Num pé só, use `'@eq'`.** O corpo se ajeita sobre a ponta do pé em todo quadro.
5. **Rosto na sombra.** A máscara do adulto não tem olhos; quem muda de expressão é a cabeça da sombra.
6. **Arco do olho fechado se nivela na cara, não no `giro`.** Dê `bravo=-.7` às caras fechadas. Um `giro` muito negativo endireita o arco, mas o olho aberto fica zangado.
7. **Carinho**, todos com `LIMPO=1`: 1083 com `SEM="guizo"`, 1084 com `SEM="guiz|aba|sombra|scab|sor|sfre|stra|spe|g[0-9]"`, 1085 com `SEM="crista|lobo|pet|sombra|srab|stro|scab|chi|sbra|sante|smao|l[0-9]|mao"`, 1086 com `SEM="pain|sai|sombra|stro|scab|chi|sbra|sante|smao|cap|borla|sd|sf|l[0-9]|k[0-9]|cabeca"`.

### Família Velarco: fitas que abraçam (aprovado)

![Fitico, Mimifita, Abraçarte e Velarco](tutorial/estilo_138_familia_velarco.jpg)

1. **Fita tem frente e avesso.** `fita_`, de `dex/fitas.py`, guarda qual face olha para fora; `pano_` pinta as duas em separado.
2. **O abraço não tapa o rosto.** As pontas se encontram no peito. Confira de frente, não só a 45°.
3. **Amplie a cabeça da arte antes de modelar o elmo.** A primeira versão do adulto tinha gema pequena e um sorriso que a ficha não tem.
4. **Pálpebra se acerta por medida.** Fotografe a cara `dormindo` e compare a cor dela com a da pele ao lado.
5. **Bebê enrolado anda em sanfona.** Um apoio fica parado enquanto o outro avança. Fontes e medidas em `tecnicas/ABRACO.md`.

### Família Portaleza: cães que são portais (aprovado)

![Batentim, Portacão, Soleirão e Portaleza](tutorial/estilo_139_familia_portaleza.jpg)

1. **O vão passa de lado.** Fica entre as patas da frente e as de trás. O arco é um tronco no plano do perfil, com dois ossos de pilar.
2. **Quando as vistas da arte discordam, vale o perfil.** A ficha diz isso para o Soleirão.
3. **Porta é osso com dobradiça.** `folhas(f, t)` dá os graus e a mola faz a folha chegar depois do corpo. Ao agachar, a folha sobe na dobradiça em vez de entrar no chão.
4. **Emblema sobre o telhado fica por fora da beira.** Encostado na pedra, a ponta fura as telhas.
5. **O tempo de `mostra` é em segundos**, não em fração do clipe. Fontes e medidas em `tecnicas/PORTAO.md`.

### Véuprumo: tigre de gelo com carga nas costas (aprovado)

![Véuprumo](tutorial/estilo_141_veuprumo.jpg)

- **Listra que acompanha o volume:** a fase mistura altura e profundidade, com uma onda pequena. Some perto da barriga e das patas.
- **Favos na esfera:** cada ponto pertence ao centro mais próximo; a linha clara fica onde dois centros empatam.
- **Movimento:** patas presas no mundo, curva de avanço e golpes por quadro em [FERA.md](tecnicas/FERA.md).

### Família Sinetriz: corujas de papel e lacre (aprovado)

![Selim, Cartacoruja, Postálua e Sinetriz](tutorial/estilo_140_familia_sinetriz.jpg)

1. **Olhar sério vem da testa.** A faixa em V passa por cima do olho e corta o canto de dentro.
2. **Rosa de lacre é relevo mais pintura.** O disco dá a beira ondulada; as voltas de pétala são linhas em `rosa_p`.
3. **Pote sem pés anda sobre a beira.** `barril` inclina e gira em cima do ponto que toca o chão, e ele não escorrega.
4. **Arma se comanda pela mão.** `@g_` diz onde a mão fica e `@h_` para onde a arma aponta; ombro e cotovelo se resolvem.
5. **Cabeça sem pescoço gira direto**, com `firme`. Fontes e medidas em `tecnicas/CORUJA.md`.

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

### Família do Azulim (aprovado)

![Arte, antes e agora: Azulineo, Azulígero, Azulume e Azultor](tutorial/estilo_22_azulim.jpg)

`azul_vivo.py` guarda o que os quatro têm em comum: cores, cabeça de garça, bico e penacho.

- **Cor da família toda de uma vez:** `dois(rampa, sombra, cor)` troca a rampa por uma cor e uma sombra antes de carregar o corpo antigo. O original não muda.
- **Avesso da asa:** pinte cada cor na própria sombra (`avesso`). Multiplicar a imagem por 0,75 deixa o creme acinzentado.
- **Pena de papel some de lado:** use `pluma`, que tem volume, e afine a ponta. Pena larga e redonda vira crista de galo.
- **Máscara de coruja:** puxe os pontos da própria cabeça para fazer os cantos. Placa colada parece tábua.
- **Bico em gancho:** faça a curva em muitos anéis pequenos; virada brusca dobra a ponta.
- **Pálpebra dentro de máscara escura:** deixe-a na cor da máscara. Mais clara, vira uma bolha.

### Avelince, Avelince bebê e Orelavela (aprovado)

![Avelince, bebê e Orelavela](tutorial/estilo_23_avelince_orelavela.jpg)

- `vivo.py` reúne o que serve para qualquer mon que parte do corpo antigo: `corpo` (executa o script original com trocas), `dois`, `fina`, `avesso`, `leva`, `afim`, `eixos`, `olho`, `grava`. Importe por último: `voo` e `armadura` têm funções com os mesmos nomes.
- **Mancha solta na vela:** a folha é torcida, e o verso atravessa a frente. `fina(G)` dobra a grade de 3 colunas e resolve; o degrau na borda pintada some junto.
- **Felino que parece lontra:** a massa larga estava na altura da boca. Suba o centro do crânio para perto do olho e deixe só o focinho estreito na linha da boca. A franja em pontas fecha a testa.
- `proporcao` mexe na cabeça depois de pronta: monte a cabeça dentro do corpo e use `afim` para levar olho e boca às medidas finais.
- Rosto em pelo escuro: pinte a pálpebra um tom acima, em amêndoa, senão o olho fechado some.
- Carinho da Orelavela: rode com `SEM=orelha`, para a mão não cair na orelha solta.

### Raiatar, Rabiolava e Lunim (aprovado)

![Raiatar, Rabiolava e Lunim](tutorial/estilo_24_raiatar_rabiolava_lunim.jpg)

- **Fita que parece perna:** peças separadas por osso marcam a emenda, e a direção da largura invertia nas curvas. `vivo.fita` faz a rabiola inteira, com peso suave entre os ossos, e não inverte.
- **Olho sem branco:** `vivo.amendoa` põe a folha em amêndoa e devolve as medidas. Grave com `folga=2`; com `tudo=True` o jogo desenha o olho com branco por cima.
- Olho em máscara escura: pinte o cílio na pele em volta e a pálpebra um tom acima da máscara.
- Linha da boca: pinte na borda do queixo, não no crânio. No crânio ela vira linha dupla quando a boca abre.
- Folha de pano com frente e verso diferentes: use duas folhas (`Plano`), porque o tubo repete meia frente no verso.

### Rabbitknight, Conde e Velocista (reprovado: refazer o corpo)

![Rabbitknight, Conde e Velocista](tutorial/estilo_25_rabbitknight_conde_velocista.jpg)

- **Riscos pretos no rosto são dobras da malha.** Aparecem quando a testa e o focinho se encontram num degrau. Recue a massa da testa, baixe a `solda` do `Cranio` e espace por igual os anéis da frente.
- **Rosto torto com desenho simétrico:** a diagonal dos quadrados ia para o mesmo lado nas duas metades. Use `m.pecas[-1]['espelho'] = True` no crânio.
- **Viseira que cobre a boca** (Rabbitknight) vai no osso `queixo`: ela desce quando ele fala. Abertura pequena, senão descola do rosto.
- **Olho em fenda** (Conde): incline a amêndoa uns 40° e feche o neutro (`abre` .78). As caras de susto abrem de volta.
- **Boca pequena:** língua em tubo aparece com a boca fechada. Pinte a língua no fundo da boca.

### Conde da Última Hora do zero (aprovado)

![Conde refeito do zero](tutorial/estilo_26_conde_do_zero.jpg)

- **Régua por cima da ficha antes de modelar.** Recorte cada vista, trace uma grade em unidades do modelo e leia as juntas, larguras e pontas direto no desenho.
- **Capa inteira** (`manto` no script): um pano só, com peso suave entre `tronco`, `capa` e `saia`. Duas metades em ossos separados abrem no meio e viram tiras.
- **Mecha com sombra de um lado só é lâmina, não tubo.** O tubo repete a mesma pintura nas duas metades; a lâmina tem a coluna 0..1 inteira. Poucas mechas em S, com a parte mais larga antes do meio.
- **Chevrons das costas e capa usam a mesma superfície** (`costa`), cada camada um pouco mais para fora.
- **Cauda da casaca abre na diagonal, longe da canela.** Encostada na perna, ela vira calça larga.

### Velocista Relâmpago do zero (aprovado)

![Velocista refeito do zero](tutorial/estilo_27_velocista_do_zero.jpg)

- **Rosto quase humano não é soma de formas.** Somar bolas deixa um vinco ao lado do nariz e vira focinho. A classe `Face` do script desenha a cabeça por seções: altura do topo, da maçã do rosto e do queixo, e meia largura, em cada z.
- **Sem cavidade nem mandíbula em quem não tem boca que abre.** Antes de modelar, veja se a boca da arte é só um traço. Se for, a pele fecha inteira, a boca é um traço curto pintado na textura e as medidas vão sem `boca` (o traço do jogo pula o meio do rosto, foi feito para focinho). A expressão fica nos olhos.
- **Todos os anéis com a mesma divisão até a ponta do nariz.** Se a divisão muda na linha do lábio, a malha torce e aparece um risco.
- **Em cano fechado (`chapa` em volta do membro), a frente e o verso dividem a mesma pintura.** `t.u > .60` ali escurece um lado do membro. Pinte pelo ângulo em volta do eixo.
- **Boca de bota e manopla em bico**: `cano` recorta a primeira linha por ângulo, numa peça só.
- **Saiote com osso próprio na cintura** (`fralda`, `rabada`) e `saia_segue`: abre com a corrida. Preso na coxa, ele dobra junto com a perna.

### Rabbitknight do zero (aprovado)

`dex/164_rabbitknight_vivo.py`, prancha `tutorial/estilo_28_rabbitknight_do_zero.jpg`.

- **A máscara cobre a boca: o modelo não tem boca nenhuma.** A expressão fica só nos olhos.
- **Olho em cunha:** o olho padrão é alto e redondo. Para deitar, divida o eixo do lado (`eixos(NF, GIRO)[0] / LAR`, com `LAR` 1,75), diminua `KO` e feche a pálpebra (`abre` .66). Meça o giro no desenho de frente: o plano do olho virado para o lado já inclina o traço, por isso 17 graus no código viram uns 35 na tela.
- **Argola é um tubo de seis anéis em volta do braço**, não um `friso` fechado: o friso deixa a emenda à vista no perfil.
- **Bola lisa** (`esfera`): tubo com sete anéis por latitude. A `bola` comum fica facetada de perto.
- **Compare na pose de espera**, não só parado de braços caídos: é a pose da arte.

### Mestre dos Fios, Plumico e Rasapena do zero (aprovado)

![Arte, antes e agora do Mestre dos Fios, Plumico e Rasapena](tutorial/estilo_29_mestre_plumico_rasapena.jpg)

`dex/135`, `163` e `176_*_vivo.py`. Dos originais só vieram as animações. Os três têm boca ou bico fechado: nenhuma cavidade.

- **Corpo de pipa:** um corte por altura, com três tabelas (lado, frente, costas). Frente cheia, quina do lado e costas em cumeeira. Nas pontas, o recuo do corte precisa ir a zero junto com a largura, senão a ponta entorta.
- **Pena grossa:** curva de três pontos que afina até a ponta. Pena que incha no meio vira pétala.
- **Ponta creme na bochecha é peça, não só pintura:** de frente, a pintura some na curva da cabeça e o rosto fica redondo.
- **Pálpebra da cor do contorno, não da máscara:** pálpebra creme sobre a pele escura do olho vira um buraco branco quando ele fecha.
- **Osso sem peça reprova no validador:** se o corpo é inteiriço, deixe uma peça mínima escondida nele, para não perder a animação original.

### Pipas: Carcará, Mata Verde e Gata lunar bebê do zero (aprovado)

![Arte, antes e agora do Carcará, Mata Verde e Gata lunar bebê](tutorial/estilo_30_pipas.jpg)

`dex/001`, `002` e `102_*_vivo.py`. Dos originais só vieram as animações. Bico e bocas fechados, sem cavidade.

- **O perfil decide a pipa:** Carcará e Mata Verde têm frente cheia e costas quase retas; na Gata as quinas do lado vão para trás e as costas são uma pirâmide. O corte por altura ganhou uma tabela para a profundidade da quina.
- **Olho em bloco preto:** folha convexa rente à pele, como no Brotim. A sobrancelha é pintada no rosto, porque a folha não aceita contorno côncavo. A cor da folha é mais clara que a pele (`ffffe2`), pois o jogo escurece a pálpebra.
- **Peça de um lado só** (remendo, orelha caída): use o osso já com o sufixo, `asa_E` ou `orelha_D`, e `livre`.
- **Tubo repete a pintura nos dois lados do eixo `frente`:** para pintar metade clara e metade escura, vire o `frente` para o lado.

### Aves redondas: Carquim, Cristim e Platyx do zero (aprovado)

![Aves redondas](tutorial/estilo_31_aves_redondas.jpg)

Corpo gordo feito em tubos separados mostra a emenda na barriga. Os três usam agora `couro` (em `vivo.py`): uma grade só da cabeça ao quadril, com peso dividido entre os ossos.

- **`couro(m, ossos, G, W, pinta)`**: `G` é a grade da metade +X, `W` o peso de cada ponto em até 3 ossos. `degrau(y, a, b)` faz a passagem suave. A sombra vai por altura (`t.y`), não por osso.
- **`almofada(G, esp)`**: fecha uma grade em volta, com espessura. As asas de bolso do Carquim são uma almofada que dobra em três ossos.
- **`cinto(...)`**: cano deitado em volta do corpo. O `friso` torce quando o fio vira para trás e deixa falhas pretas.
- **Costura fina no peito**: `placa` sem espessura, a .0065 da pele. Com `friso` ela ganha contorno dos dois lados e vira linha dupla.
- **Raiz das penas**: um punho da cor do corpo, no mesmo osso da asa, esconde a raiz quando o braço estica (Cristim).
- **Peça de um lado só** (remendo, estilingue): conferir na ficha de que lado fica. A direita da imagem de frente é +X.
- Os três têm bico fechado: `boca` = 0 em todas as caras, sem cavidade.

### Pequenos: Raio de Sol, Nozinho e Infusim do zero (aprovado)

![Pequenos](tutorial/estilo_32_pequenos.jpg)

- **Corda trançada (Nozinho)**: cada volta é um tubo achatado e fechado. O caminho é o corte da bola por um plano (`tira(n, d, w, sobe)`), e `sobe` diz qual passa por cima. O vão do rosto sai da escolha dos planos: a inclinação em z afasta a tira do rosto na frente e a leva ao meio nas costas.
- **Rosto fora do centro na ficha**: o jogo espelha o olho, então o rosto fica no meio e só as tiras são assimétricas.
- **Capuz-pipa (Raio de Sol)**: um pano é uma `chapa` em triângulo, com cor clara e sombra próprias. Não usar `pano` com forro escuro: o forro aparecia por fora.
- **Olho sem branco em pele clara (Infusim)**: `amendoa(..., oval=True)` dá a pintura, mas a folha tem espessura e ganha contorno quando o olho fecha. Trocar por `placa` na cor da pele, com a mesma pintura.
- **`elip`**: bolinha oval lisa, para dedo, nó e conta. **`couro`** aceita agora 1, 2 ou 3 ossos.
- **Grade fechada em volta** (xícara): começar em 180 graus, para a emenda ficar nas costas.
- **Bolas com tiras em relevo muito finas** brigam com o contorno. Na mão do Nozinho, a volta é pintada.
- Boca pintada nos três, `boca` = 0, sem cavidade.

### Corpo comprido: Jarabrasa, Folhante e Hipomoranga do zero (aprovado)

![Corpo comprido](tutorial/estilo_33_corpo_comprido.jpg)

- **Olho inclinado que fecha direito**: `rente(m, OC, NO, A, B, giro, k, reto)`, depois de `amendoa`, separa o giro da forma do olho do giro da pálpebra (`reto`). Com os dois iguais e mais de uns 15 graus, a cara feliz parece brava. A folha também perde a espessura, e o olho fechado não deixa contorno. Em cabeça curva, baixar `sobe` (.003) para ela não passar da silhueta.
- **Argola fechada (Hipomoranga)**: `anilha` faz um tubo com `frente` no eixo do aro e `corte` para fora. O `friso` fechado torce e abre falhas pretas.
- **Abóbora de gomos**: um `molde` só, com o raio afundando em cada fenda (`fenda(g)`), e as linhas pintadas no mesmo ângulo. Nove gomos põem um no meio da frente e uma fenda no meio das costas.
- **Asa de morcego**: `morcego(o, raízes, pontas, ...)` abre um pano côncavo entre varetas vizinhas; a barra clara é larga no meio e some nas pontas.
- **Cabeça de focinho em tubo**: seções ao longo do focinho (z), não anéis por altura.
- **Seda dobrada (Jarabrasa)**: sombra em triângulos por trecho da fita (`t.v` e `t.u`), poucos e grandes.
- **Crista e capelo**: as penas dos lados ficam estreitas de frente e longas para trás; largas, viram capacete e tapam o capelo.
- Sem boca ou boca só em traço, `boca` = 0, sem cavidade. O furo do focinho da Hipomoranga é da arte.

### Serpentes: Anaconda do retrato bebê, criança e Najarcal bebê do zero (aprovado)

![Serpentes](tutorial/estilo_34_serpentes.jpg)

Ferramentas novas em `serpente.py`:

- **`Corpo(m, ossos, juntas, P, barriga)`**: um tubo só, com pesos que passam de um osso para o outro, então o pescoço dobra sem emenda. `barriga` é a direção da barriga em cada ponto. Na pintura, `t.ang` vai de 0 (barriga) a 180 (costas) e `t.s` é o comprimento em metros: oval, losango e sombra saem em medida real, sem esticar.
- **`vareta(a, b, ang, r, pinta, contas)`**: cano que acompanha a pele no mesmo ângulo e engrossa em cada conta. No rolo deitado, pôr só a do lado de cima.
- **`no_corda`** (cinco voltas em flor), **`argola`** e **`losango`** (pipa de oito faces planas; em tubo de quatro lados o miolo pintado entorta).
- **`lente`**: cabeça da linha da Anaconda pela tabela da ficha. A coroa vai para a frente do topo, senão não aparece de frente.
- **Olho com contorno grosso**: só o rabo do cílio fica pintado na pele. Contorno inteiro fixo vira buraco preto quando o olho fecha. `palpebra` faz a pálpebra continuar o verde da testa.
- **Capuz em concha (Najarcal)**: duas curvas do perfil, a de fora e a da beira, e a largura lida de frente; `almofada` dá a espessura. O vão entre a cabeça e o gancho do queixo é só forma, sem boca pintada.
- **Peça de vários ossos de um lado só**: `lowpoly.py` agora respeita `par=False` nas cartas, e a pintura do corpo sai direto da curva (de 2 minutos para 20 segundos).

### Najarcal criança, Brumim e Coromar do zero (aprovado)

![Najarcal criança, Brumim e Coromar](tutorial/estilo_35_najarcal_brumim_coromar.jpg)

- **Contorno da frente vira largura.** A asa do Brumim só tem desenho no perfil; a largura de cada ponto vem do contorno da frente: perto da cabeça manda a profundidade, atrás manda a altura (`X(z, y)`). Assim ela fecha em redoma em vez de virar duas placas retas.
- **Pano que vira rabiola é uma tira só.** Coluna e pano de baixo do Brumim são a mesma `vela`; separados pareciam um braço com junta.
- **Peça par que encosta no meio** (golas da Najarcal, debrum do Coromar): ponha uma coluna quase no meio e a última um pouco além dele e mais funda. Sem isso aparece um risco preto na emenda.
- **`chapa` repete a pintura no verso**: `t.u > .5` não é o verso, é metade da frente. Só `almofada` + `couro` separa frente e verso.
- **Boca aberta só quando a arte tem.** A bocarra da Najarcal é o repouso (a cara negativa fecha o queixo); o sorriso do Coromar é pintado; o Brumim não tem boca.

### Luziquino, Lumevigia e Nebripasso do zero (aprovado)

![Luziquino, Lumevigia e Nebripasso](tutorial/estilo_36_luziquino_lumevigia_nebripasso.jpg)

- **Potros de casco: `potro.py`.** A `Regua` guarda escala, meio do corpo e chão; tudo é escrito no X, Y lido no perfil. `corpo` faz rabo, tronco e pescoço numa pele só, `perna` faz ombro até o tornozelo com três ossos, `casco` e `mecha` completam. Cores, elmo, peitoral e cauda de ouro da família Lumicerno ficam em `lumicerno_vivo.py`.
- **Placa que cruza o meio é inteira, sem espelho** (`par=False`). No peitoral, cruzar as duas metades fez o risco preto piorar.
- **Pálpebra na divisa de duas cores**: pinte uma folga da cor da pálpebra em volta do olho, só um pouco maior que ele. Sem ela o olho fechado vira um bloco; grande demais, vira mancha de panda.
- **Sombra da barriga pela altura do contorno**, não pela normal: pela normal ela sai em bloco.
- **Janela vazada**: cada furo da cúpula do Nebripasso é um anel entre a oval e o quadro em volta, com face de dentro.

### Etrupim, Fiafalso e Lobo em pele de cordeiro do zero (aprovado)

![Etrupim, Fiafalso e Lobo em pele de cordeiro](tutorial/estilo_37_etrupim_fiafalso_lobo.jpg)

- **Caninos: `canino_vivo.py`**, em cima do `potro.py`. `ReguaD` lê perfis que olham para a direita; `pata`, `orelha`, `anel`, `nariz`, `floco`, `rolo`, `remendo`, `pipa` e `leque` servem a qualquer fera de quatro patas.
- **Filhote não tem pescoço à mostra.** A primeira versão do Etrupim seguia a régua, mas o pescoço fino e liso parecia comprido. Cabeça 14% maior e mais baixa (`Cabeca`, régua só da cabeça), pescoço grosso, juba cobrindo os lados, focinho mais curto e olho maior resolveram. Confira a leitura da idade, não só a medida.
- **Nariz é peça, não pintura.** Pintado na ponta do focinho vira uma tira alta com risco no meio; um botão (`nariz`) resolve.
- **Desenho com lado (espiral, metade de cada cor) não vai em `chapa` nem em `elip`**: a pintura delas se repete ou espelha. Use `placa`: um disco para a espiral, um gomo de cada cor na bandeirola, com uma placa de tinta maior por baixo fazendo o contorno.
- **Manto que cobre as costas** (`inteira`) desce da espinha até a barra em cada lado; ponha uma estação a mais na garupa, onde o corpo fura o pano.
- **Lã facetada**: `floco` de seis faces e quatro anéis. Com mais anéis vira bolinha.

### Lupisco, Gata lunar jovem e Riscaz do zero (aprovado)

![Lupisco, Gata lunar jovem e Riscaz](tutorial/estilo_38_lupisco_gata_riscaz.jpg)

- **Cauda no plano do perfil**: em `m.tubo` com `tang`, passe `corte=[np.cross(t, V(1, 0, 0)) for t in T]` e não passe `frente`. Com o corte paralelo à frente, os anéis se achatam e a cauda some em pedaços.
- **Máscara em volta do olho** se pinta no plano do próprio olho (`eixos(NO, GIRO)`, medindo a partir de `OC`), não com polígono no perfil. Assim ela acompanha a pálpebra em qualquer ângulo.
- **Olho em focinho comprido**: afine o focinho de cima para baixo para a lateral virar para a frente. Girar só a normal do olho faz ele flutuar na silhueta.
- **Casco de papel**: `inteira` com quatro pontos por estação (espinha, vinco, quina, barra) dá as quinas; uma cor por faceta.
- **Arte e vista de frente discordam?** A frente manda: a gata não leva o pano magenta do braço, que só aparece na pose colorida.

### Nevagume, Brancofaro jovem e Gata lunar criança do zero (aprovado)

![Nevagume, Brancofaro jovem e Gata lunar criança](tutorial/estilo_39_nevagume_brancofaro_gata.jpg)

- **Olho com branco**: não use `amendoa`. Pinte a cara com `olho_solto` (textura comum), chame `plano(OV, giro)` para as medidas e passe a própria `cara` para `grava`. A expressão desenha branco, íris e pálpebra direto na cabeça.
- **Corda torcida**: a textura do tubo é espelhada, então listra diagonal pintada vira "V". Incline os anéis (`tang` com um pouco de z) e pinte a listra reta, só por `t.v`.
- **Tubo a 45°**: passe `corte`; sem ele o lado do anel troca de sinal no meio e a peça vira gravata-borboleta.
- **Arte sentada, modelo em quatro patas**: uma função `S(x, X, Y)` gira os pontos da ficha para a pose de base, e o clipe de espera devolve a pose da arte. Serve para capa, losango e colar.
- **Folha do olho mordida embaixo** é folha afundada na pele: suba `sobe` aos poucos (.004 mordia, .011 ficou limpo).

### Araruna, Gevardente e Pernalume do zero (aprovado)

![Araruna, Gevardente e Pernalume](tutorial/estilo_40_araruna_gevardente_pernalume.jpg)

- **Retalho não é listra.** Faixas em ziguezague dando a volta no corpo viram suéter. Na Araruna a cor muda também por setor do contorno, e cada setor começa em outra altura.
- **Fita em dois ossos:** os dois pedaços acabam no mesmo anel (mesmo ponto, raio, `tang` e `corte`), senão o contorno desenha uma linha na emenda.
- **Crina em lâminas:** as do meio são largas de frente e as dos lados são achatadas, com pontas separadas. Muitas lâminas gordas viram um bloco.
- **Orelha inclinada:** se a raiz aparecer dobrada, fixe o eixo dos anéis com `tang` e `corte` iguais em todos.
- **Chifre curvo:** passe os pontos por `suave` antes do `tubo`; com poucos pontos a curva quebra num degrau.
- **Boca aberta da arte** (Pernalume) é pintura plana, com língua e dentes, sem cavidade.

### Chaspiral, Bocobasto e Reciforte do zero (aprovado)

![Chaspiral, Bocobasto e Reciforte](tutorial/estilo_41_chaspiral_bocobasto_reciforte.jpg)

- **Lado direito diferente do esquerdo:** `tubo` e `elip` espelham a textura. Para roupa de duas cores, pirulito em espiral ou foice com fio de um lado só, use `sem_espelho` (canino_vivo.py).
- **`couro` sempre cria o par.** Em peça única, marque `par=False` depois; em peça que atravessa o meio, isso também evita a malha dobrada.
- **Grade que vai de um lado ao outro:** confira o sinal do lado negativo (`abs(sin)` vezes o lado), senão o validador acusa malha assimétrica.
- **Divisa em V no braço:** meça pelo ângulo em volta do braço, não pela distância ao meio; assim o V fecha igual na frente e no perfil.
- **Olho flutuando no perfil:** em rosto redondo, baixe `sobe` (.0045) e use a direção quase real da pele.

### Capibaluarte, Chaspiral Imperial e Chavalsa do zero (aprovado)

![Capibaluarte, Chaspiral Imperial e Chavalsa](tutorial/estilo_42_capibaluarte_imperial_chavalsa.jpg)

- **Peças da família Chaspiral crescida** ficam em `chas_vivo.py`: caracol facetado, cartola, mãos, botas, rabiola com guizo e disco do cetro. O `chapeleira.py` continua só dos originais.
- **Avesso de `chapa`:** use `t.c > .995`. Com `t.u > .5`, metade da face de fora sai pintada como avesso (saiote, joelheira e aba do chapéu).
- **Losango pendurado (`tubo` de 4 lados):** a frente é `(0, 0, 1)`; com `(1, 0, 0)` ele fica fino de frente e largo no perfil.
- **Olho escondido pelo focinho:** o focinho tem de ser mais estreito que a testa, com degrau na altura do olho, para o olho aparecer de frente.

### Etrusvara, Lupregente e Lupunhal do zero (aprovado)

![Arte, antes, agora, frente, costas, rosto, feliz e perfil](tutorial/estilo_43_etrusvara_lupregente_lupunhal.jpg)

Três lobos em pé, refeitos pelas medidas das vistas. As peças comuns ficam em `lobo_vivo.py`:

- `manto`: pano em pontas. Cada coluna leva gola, meio e barra; as colunas ímpares são as pontas. Duas ou três camadas dão o volume do Lupunhal e do Lupregente.
- `meia`: placa em volta da perna, com bico; `patas`: pé de quatro dedos com garra; `flama`: flâmula com a pegada.
- Em `couro` (e em `perna`), a normal da pintura não aponta a direção do membro. Para pintar chama ou sombra de um lado, use `volta(t, angulo)`.
- Mecha que nasce na horizontal torce, porque o eixo dela coincide com o da seção: faça com `m.tubo` e frente `(0, 0, 1)`.
- Flâmula: vire a face para a frente, onde a arte mostra a pegada, mesmo que ela afine no perfil.

### Alvacordo, Cavaleiro do retrato e Riscárion do zero (aprovado)

![Prancha](tutorial/estilo_44_alvacordo_cavaleiro_riscarion.jpg)

Scripts `dex/030`, `033` e `184_*_vivo.py`, com o módulo novo `guerreiro_vivo.py`: `dedos` (mão caída, com ou sem garra), `fecha` (mão em volta de um cabo), `cano` (placa em volta de osso inclinado) e `fio`.

- **Elmo que virou boina ou bola:** corte redondo não serve para elmo. No Cavaleiro, faça cortes horizontais com quina no meio da frente (`sin(g) ** 1.12`) e sem suavizar. No Riscárion, ponha a testa e a focinheira como duas placas (`chapa`) sobre a cabeça: o olho fica no vão entre elas.
- **Olho todo preto em `amendoa`:** `pupila=0` faz a pupila tomar a íris. Use de .3 a .5, com `abre` perto de 1.45.
- **Olho que some na máscara clara:** pinte uma amêndoa escura na pele, um pouco maior que o olho.
- **Forro que atravessa o pano da frente:** afaste o forro pela normal do pano, não só em z.
- **Pelo da nuca rasgado:** `mecha` quase vertical torce. Use `tubo` com frente `(0, 0, 1)`, em camadas, como na juba do peito.
- O retrato do Cavaleiro é pintado, como na ficha. O espelho ao vivo continua só no `033` original.

### Cidraco, Geordraco e Joanacendra do zero (aprovado)

![Prancha](tutorial/estilo_45_cidraco_geordraco_joanacendra.jpg)

Scripts `dex/079`, `105` e `117_*_vivo.py`, com o módulo novo `general_vivo.py`: `mascara` (cara de fera em relevo), `fera` (cabeça de fera em volume), `elmo` (testa e queixo), `asa` (capa em asa), `pe_armado`, `gola`, `grade`, `chifre` e `rabicho`.

- **Avesso de `chapa`:** use sempre `t.c > .995`. Com `t.u > .55` o forro invade a frente da peça.
- **Bico do elmo:** só o ponto do meio à frente deixa o elmo redondo. A segunda coluna também avança, bem estreita, e a última fica mais larga que a cabeça.
- **Cabeça atravessando a placa do queixo:** alargue as colunas do meio da placa e pinte a cabeça de escuro só na faixa do olho.
- **Cabeça de fera no ombro:** chifre para cima vira dedo de mão. Deite os chifres para trás, junto da ombreira, e use focinho curto e largo.
- **Nó de corda:** use `no_laco` com raio grande e fio fino; pequeno e grosso, vira uma bola com buracos.
- Os nomes `pes`, `par` e `empunha` são das cenas de animação: não os reutilize em peças.

### Aurorastro, Bradamara e Lacustrel do zero (aprovado)

![Prancha](tutorial/estilo_46_aurorastro_bradamara_lacustrel.jpg)

Scripts `dex/037`, `055` e `119_*_vivo.py`, com `general_vivo.py`.

- **Cabeça de dragão no ombro:** eixo perto de `(-.65, -.27, .71)` mostra o perfil dela de frente, como na ficha. Virada para a frente, volta a parecer mão.
- **Forro da capa `asa`:** o avesso não aparece por dentro. Ponha uma segunda `chapa` lilás com os mesmos pontos, .019 m à frente.
- **Vela com desenho dos dois lados:** duas `chapa` quase juntas, sem pintar o avesso; pintado, ele cria manchas na borda.
- **Saia de pétalas:** olhe a frente parada. Se tapar as marcas das pernas, estreite as pétalas da frente e leve-as para o lado.
- **Aro em volta do braço:** deixe o raio uns 5 pontos maior que o do braço, senão a borda sai serrilhada.

### Noctiluna e Joanígnea do zero (aprovado)

![Prancha](tutorial/estilo_47_noctiluna_joanignea.jpg)

Scripts `dex/151` e `178_*_vivo.py`. São os dois últimos originais do acervo.

- **Ficha só em pixel art:** meça na prancha de volta (`dex/pranchas/178_volta.png`).
- **Aro que dá a volta no corpo:** `friso` torce ao passar pelo lado. Use uma `chapa` em meia rosca, como `aro_` da Joanígnea.
- **Aro de baixo parece queixo:** se tiver a largura da cúpula, o rosto vira uma boca aberta. Estreite-o e suba mais o arco da frente.
- **Olho em rosto inclinado:** não achate a normal, senão ele fica solto no perfil. Depois ache o giro que o deixa a prumo com `eixos`.
- **Olho liso de lanterna:** `pupila=.02` em todas as caras e `oval=True` também em `rente`.

### Riscotim, Roscapata e Sussurim: lote 9, os primeiros sem versão antiga (aprovado)

![Prancha](tutorial/estilo_48_riscotim_roscapata_sussurim.jpg)

Scripts `dex/187`, `189` e `196_*_vivo.py`. Mon novo já nasce com rosto vivo: não existe `dex/NNN.py` sem o `_vivo`.

- **Animação pronta:** `anima_voa` (bebês que flutuam) e `anima_quadrupede` fazem os seis clipes; o carinho entra depois com `carinho.py --grava`.
- **Rosto de papel dobrado:** cada anel com topo, quina do lado e quilha (`anel_` do Riscotim).
- **Orelhas diferentes:** peças soltas em `orelha_D` e `orelha_E`, sem espelhar.
- **Chifre curvo:** `mecha` torce; use tubo com `corte` igual ao produto da direção pelo lado.
- **Boca com mandíbula só na Roscapata,** porque a arte mostra a boca aberta com presas. As outras duas são pintadas.

### Traminho, Tramino e Tramassauro: família inteira de uma vez (aprovado)

![Prancha](tutorial/estilo_49_traminho_tramino_tramassauro.jpg)

Scripts `dex/201`, `202` e `200_*_vivo.py`; as peças comuns ficam em `dragao_pipa.py` (cores, etiqueta de papel, crista e cor da cauda).

- **Ficha inclinada:** meça os olhos, gire as medidas até o rosto ficar a prumo e modele simétrico. A inclinação volta em `extra` das animações.
- **Capuz de pano:** abas em `chapa` que seguem a pele por uma função `sup(a, Y)`, cada uma com folga maior que a de baixo.
- **Faixa sobre o peito:** use muitas colunas (17) e `rente_`; com 5 colunas o corpo fura a faixa.
- **Cauda de duas cores:** tubo com `frente=(0, 1, 0)` e sem `corte`; com `corte` ao contrário a casca vira do avesso e as cores trocam de lado.
- **Orelha que faz parte do elmo:** leve a base para dentro do crânio e pinte as duas peças com a mesma função.

### Rolandor, Seraf Seda e Singravel: guerreiros alados de pipa (aprovado)

![Prancha](tutorial/estilo_50_rolandor_seraf_seda_singravel.jpg)

Scripts `dex/188`, `191` e `193_*_vivo.py`; membrana em leque, haste com nós e punho em volta de cabo em pé ficam em `alado_vivo.py`.

- **Arma que apoia no chão:** `nivela(m, 'lanca')` mantém lança, espada e escudo em pé seja qual for o braço. Na `queda`, deite a arma aos poucos; se ela ficar em pé, o corpo inteiro sobe e os pés flutuam.
- **Serpente com braços:** ossos `tronco`, `pescoco1`, `pescoco2` e `cabeca`, com os braços presos em `pescoco2`; `anima_rasteja` recebe a pose dos braços em `extra` e as cenas próprias em `cenas`.
- **Faixa de armadura em bico:** estreita e bem funda na frente. Alta demais, vira uma pilha de anéis.
- **Ombreira de dragão:** olho em fenda e seis pares de espinhos para trás; olho grande e poucos espinhos parecem cavalo. Confira de costas se algum espinho fura a asa.
- **Cabelo comprido de costas:** a mecha do meio precisa ser larga de lado (`achata` acima de 2), senão a nuca aparece nas frestas.
- **Imports:** depois de `from corpos import *`, importe de novo `borda`, `gola`, `mecha` e `dedos`, que esse módulo troca.

### Tramadraco cavaleiro, Solguarda e Tomoeryu: cavaleiros com arma e capuz (aprovado)

![Prancha](tutorial/estilo_51_tramadraco_solguarda_tomoeryu.jpg)

Scripts `dex/199`, `195` e `198_*_vivo.py`; ombreira em asa, ombreira de dragão, capa rasgada, cristal, nó redondo e forro ficam em `cavaleiro_vivo.py`.

- **Capuz aberto precisa de forro próprio.** Numa `chapa` espelhada o avesso repete a pintura da frente. `forro` cria uma segunda folha, escura, a partir da mesma grade. Use a grade inteira: sem a última fileira, o dourado aparece de um lado.
- **Nó pequeno é pintado.** `no_laco` em tamanho de botão vira borrão; `no_bola` é um botão achatado com a trama na textura.
- **Pose baixa exige tirar do chão o que pende.** No golpe e na queda, a rabiola sobe junto (`fita1`, `fita2`) e o cabo da arma se inclina.
- **Boca segue a ficha.** O Solguarda ruge na arte, por isso tem mandíbula. Os outros dois são de elmo e não têm boca.

### Tricórdio, Trincaguarda e Trincasco: a família do cérbero e o besouro (aprovado)

![Prancha](tutorial/estilo_52_tricordio_trincaguarda_trincasco.jpg)

Scripts `dex/203`, `204` e `205_*_vivo.py`; cabeça de cão, coração com gema, chave, nó, losango, pata e gola sem emenda ficam em `cerbero.py`.

- **Três cabeças, um rosto vivo.** O sistema do rosto só anima uma cabeça. No Trincaguarda, a do meio tem olho e mandíbula; as laterais têm olho pintado, sério, e se mexem por osso próprio (`cabeca2_E` e `cabeca2_D`).
- **Quem tem mandíbula não precisa da linha da boca.** Ela é desenhada na altura `y` de `medidas` e risca o focinho. Ponha `y` de 3 a 5 mm abaixo do corte do lábio.
- **Enfeite repetido gasta o limite.** O Tricórdio passou de 21 mil triângulos por causa de nós, chaves e cabeças de ombro. Simplifique primeiro o que se repete; `sys.exit` de `grava` só aprova abaixo de 15 mil.
- **Seis patas em gancho:** cada pata é um `couro` só, do corpo à ponta, com peso em três ossos. O par do meio usa `meia`, `meia2` e `meia3`, e o andar é em tripé (`marcha4`).
- **Olho debaixo de elmo:** a aba corta o olho em meia-lua sozinha. O arco do olho fechado precisa descer (`arco` .35), senão some atrás dela.

### Tufanocorte, Valdrisa e Velcão: rodas de pipa, asa de vela e lobo (aprovado)

![Prancha](tutorial/estilo_53_tufanocorte_valdrisa_velcao.jpg)

Scripts `dex/207`, `209` e `212_*_vivo.py`; a cabeça do Velcão usa `cerbero.cao` com o focinho mais fino.

- **Asa com frente e verso de cores diferentes:** `chapa` pinta a frente e `forro` põe o avesso, para o lado oposto ao da chapa. Confira de costas: se as cores saírem trocadas, inverta o sinal de `olha` no `forro`.
- **Enfeite plano vira para fora.** As rodas do Tufanocorte, de lado, sumiam no 45°. Giradas uns 25° para fora, aparecem na frente, no perfil e no 45°.
- **Elmo com bico:** alongue o crânio inteiro e faça o gancho curto. Gancho grande em crânio redondo vira papagaio.
- **Olho fechado em pelo preto some.** Pinte uma pálpebra cinza só na área que o olho aberto cobre; maior que isso, ela vira olheira.
- **Peça grande muda a queda.** Com rodas na cabeça ou asas, use `queda='barriga'` ou caia de joelho, para nada entrar no chão.

### Ventucravo, Verdestrama e Vertim: boca em anel, esgrimista e pescoço comprido (aprovado)

![Prancha](tutorial/estilo_54_ventucravo_verdestrama_vertim.jpg)

Scripts `dex/215`, `216` e `217_*_vivo.py`.

- **Boca sempre aberta na arte:** o lábio do Ventucravo é um anel de `couro` com peso entre `cabeca` e `queixo`. A mandíbula estica o anel, e o fundo da boca é pintado na pele de trás, que nunca abre buraco.
- **Pescoço comprido:** corpo e pescoço numa pele só, com fatias que vão girando, e a junta `cabeca` na base do pescoço. Assim o Vertim olha e dá cabeçada com o pescoço inteiro.
- **Tubo com pontinhos pretos:** é o anel torcendo. Dê a `tubo` uma direção perpendicular à vareta.
- **Folha de `lamina` com ponta amassada:** a ponta estava mais fina que a espessura. Use ponta de 1 a 1,5 ponto e espessura de 2 a 3.
- **Tubo espelha a textura.** Peça de duas cores, uma de cada lado, sai com uma cor só. Faça com `placa`, como os losangos do Vertim.
- **`S` já é o seno das cenas.** Não use esse nome para outra função.

### Veskoro, Vesperália e Vespergume: crocodilo de vela, porta-estandarte e asa de um lado só (aprovado)

![Prancha](tutorial/estilo_55_veskoro_vesperalia_vespergume.jpg)

Scripts `dex/218`, `219` e `220_*_vivo.py`.

- **Boca entreaberta em repouso:** se a arte mostra as presas sempre, dê `boca` entre .3 e .4 à cara neutra. As presas nascem na beira do lábio, lida em `Cranio.fatia`.
- **Olho amarelo de pálpebra pesada:** pinte uma elipse mais clara em volta do olho, presa ao plano dele. Mantenha a folha do olho baixa, senão ela aparece no contorno a 45°.
- **Casco de placas sobrepostas:** use a própria fatia do corpo, engordada aos poucos para trás. A placa da frente fica por cima.
- **Asa presa ao braço:** ela gira com o ombro. Mantenha esse ombro perto do repouso em todas as animações e mexa só o antebraço.
- **Estandarte:** `nivela` deixa a haste em pé em qualquer pose. A bandeira passa à frente das orelhas, que se inclinam para trás.
- **Avesso de outra cor numa `chapa` espelhada:** use `forro` com a grade que a `chapa` devolve.
- **Nó de corda pequeno:** bolinhas de quatro anéis e seis lados bastam. Trocar as de `elip` por elas tirou cerca de 2.400 triângulos da Vesperália.
- **Dois `borda` diferentes:** o de `corpos` cobre o de `general_vivo`. Importe o de `general_vivo` por último.

### Vesperina e as duas primeiras Seraf Seda: flauta na diagonal e aranhas de corda (aprovado)

![Prancha](tutorial/estilo_56_vesperina_serafseda_bebe_crianca.jpg)

Scripts `dex/221_vesperina`, `222_seraf_seda_bebe` e `223_seraf_seda_crianca` (`_vivo.py`).

- **Bastão na diagonal:** modele em pé e passe a inclinação em `nivela(m, 'lanca', (0, 0, -44))`. O lencinho é desenhado já desfazendo essa inclinação, para esvoaçar para o lado.
- **Olho todo vermelho:** com `longe=4.4` sobra branco nos cantos de uma amêndoa comprida. Com `longe=6` e o giro da pálpebra perto do giro do olho, o branco some.
- **Varetas sobre uma bola:** a mesma função de contorno serve à pintura e à vareta. Assim a troca de cor cai sempre debaixo do bambu.
- **Oito patas:** seis andam (`braco`, `meia`, `coxa`). O par erguido e o fio ficam num osso só, `arco`, para o fio nunca se soltar das patas.
- **Nó de corda:** três gomos lado a lado no eixo da vareta (`fila`) leem melhor que uma bola.
- **Losango de duas cores:** use placas separadas para cada metade. No tubo de quatro lados, a pintura saiu quase toda creme.

### Seraf Seda jovem, Voto do Elo e Yaguarda: aranha armada, lobo de velo e onça de faixas (aprovado)

![Prancha](tutorial/estilo_57_serafseda_jovem_voto_yaguarda.jpg)

Scripts `dex/224_seraf_seda_jovem`, `226_voto_do_elo` e `227_yaguarda` (`_vivo.py`).

- **Fio claro em pata escura:** pinte pelo ângulo em volta do membro, `volta(t, 28) > .945`. Pela normal, a faixa toma quase toda a frente da pata.
- **Queda de aranha:** com `queda='barriga'`, as patas longas ficam esticadas na horizontal. Em `deitado`, levante a coxa e o braço (z perto de 74 a 106) e dobre a junta de baixo ao contrário (perto de -80): os joelhos sobem e o corpo encosta no chão. Tombe também o `arco`, senão as asas continuam armadas.
- **Mão que falta:** `dedos` faz um lado só. Para as duas mãos iguais, passe `par=True`.
- **Placa que dá a volta na perna:** use `meia` de -180 a 180. Com -172 a 172 sobra uma fresta preta atrás.
- **Dedo de cor inteira:** a `unha` de `pata` só faz garras. Para dedos marrons, pinte a ponta da própria pata por X.
- **Painel pendurado sobre a coxa:** o canto de baixo precisa ficar além da meia largura da coxa, senão afunda nela.

### Yaguarion, Yaguim e Algodauro: elmo sobre rosto humano, cabeça em pipa e boi de algodão (aprovado)

![Prancha](tutorial/estilo_58_yaguarion_yaguim_algodauro.jpg)

Scripts `dex/228_yaguarion`, `229_yaguim` e `230_algodauro` (`_vivo.py`).

- **Faixa que cruza o corpo:** faça em relevo, com `faixa` (228). Ela acha a pele do tronco por ângulo e altura (`pele(g, Y, folga)`), e cada faixa tem uma folga diferente para uma passar por cima da outra.
- **Elmo com queixo de fora:** `boca_humana.rosto` faz o rosto e a boca que abre. Os olhos vivos ficam no elmo.
- **Orelha em concha:** a curva precisa diminuir junto com a largura da linha. Com curva fixa, a ponta estreita dobra e abre um entalhe.
- **Pálpebra de `amendoa`:** use a cor do rosto em volta. Preta, o olho fechado vira um buraco.
- **Algodão-doce:** `elip` tem poucos anéis e parece pedra. Use `nuvem` (230), com nove anéis e 16 lados, e deixe os gomos afastados para o contorno separar um do outro.
- **Vareta sobre pano curvo:** tire os pontos da mesma função que faz o pano (`fpt`). Em linha reta, a vareta afunda.
- **Fita que serpenteia em vários ossos:** calcule a direção na fita inteira e só depois corte os trechos, senão a emenda torce.
- **Bicho de pata curta deitado:** em `deitado`, ponha braço e coxa perto de -80 para o corpo descer até o chão.

### Alvorraia, Atadim e Azulão · Alísio: arraia de vela, bebê enfaixado e cavalo alado (aprovado)

![Prancha](tutorial/estilo_59_alvorraia_atadim_azulao_alisio.jpg)

Scripts `dex/232_alvorraia`, `233_atadim` e `234_azulao_alisio` (`_vivo.py`).

- **Peça que muda de lugar entre as vistas:** a vareta do Atadim é um arco de lado a lado na frente e uma linha no perfil. Dois braços que saem do nó, um para cada lado, atendem às duas vistas (`sobre` acha a pele do lombo).
- **Faixa pintada em volta de uma ponta** vira alvo quando vista de costas. Pinte só a metade de cima, em arco.
- **Desenho que passa do corpo para a perna:** use a mesma função de máscara nas duas peles (`peito`, no 234), senão a emenda aparece.
- **Sombra pintada por limites retos** deixa um quadrado na bochecha. Corte na diagonal.
- **Crina de frente:** as fitas precisam abrir para os lados além da cabeça, senão somem atrás dela. O avesso verde-água vai pintado na beira de baixo.
- **Asa com frente e perfil em alturas diferentes:** a ponta fica no meio-termo, mais perto da frente.

### Azulão · Monção, Chifre de Zokk e Bobim: besouro de guarda-chuva, ave-arraia e caracol-coelho (aprovado)

![Prancha](tutorial/estilo_60_azulao_moncao_chifre_de_zokk_bobim.jpg)

Scripts `dex/235_azulao_moncao`, `236_chifre_de_zokk` e `237_bobim` (`_vivo.py`).

- **Avesso de chapa repete a pintura da frente.** Guarde a grade que `chapa` devolve e passe para `forro`: orelha, capuz e cúpula ganham avesso de cor própria.
- **Cúpula e capuz são uma chapa só, de lado a lado** (`par=False`, grade de -a até +a). Com `par=True` aparece uma linha de contorno no meio.
- **Beira que fecha num ponto** deixa um risco escuro. Termine a última coluna com alguma largura.
- **Ponta de tubo curvo que vira um nó:** a direção `frente` ficou paralela ao tubo naquele trecho. No chifre deitado, use `(0, 1, 0)`.
- **Queda de quem voa:** `queda='frente'` deixa o corpo em pé sobre o bico. Passe `deita=` com a pose de barriga no chão.
- **Pálpebra:** um tom só um pouco mais claro que a pele. Muito clara, parece mancha no olho fechado.

### Boialuz, Bolhim e Botolume: pipa viva, baleia-bolha e boto de vela (aprovado)

![Prancha](tutorial/estilo_61_boialuz_bolhim_botolume.jpg)

Scripts `dex/238_boialuz`, `239_bolhim` e `240_botolume` (`_vivo.py`).

- **Desenho que não é igual dos dois lados** (onda da testa, panos alternados): `molde` e `tubo` espelham sempre a pintura. Faça a pele com `couro` na volta inteira e troque `m.pecas[-1]['par'] = False`; `t.x` passa a ter sinal.
- **`rv.pousa` não funciona na pele de `couro`.** Calcule o ponto e a direção do olho pela própria conta da forma (`sup` no 239, `fr` no 238).
- **Boquinha numa bola:** pinte a boca na barriga e cubra com uma tampa no osso `queixo`. Com o eixo acima do centro da bola, a tampa gira para baixo e entra na barriga. As beiras da tampa ficam afundadas, senão sobra um contorno preto.
- **Bicho inteiro numa peça só:** o primeiro osso pode se chamar `cabeca`, e o olho fica preso nele.
- **Leque de lado na frente:** incline o leque para o lado em que a foto de 45° o vê aberto.

### Brancofaro, Brasca e Brotim do zero (aprovado)

![Brancofaro, Brasca e Brotim](tutorial/estilo_62_brancofaro_brasca_brotim.jpg)

- **Juba de poucas mechas largas**: muitas mechas finas viram franja de ouriço. Aumente a massa de baixo e ponha só quatro pares de mechas gordas na beira.
- **Listra de pelo é polígono com bico**, não ziguezague em volta do membro: o ziguezague vira suéter.
- **Peça presa no ombro** (colar, argola, verga) precisa ficar para fora da pele: medida só pela ficha, some dentro da juba ou do braço.
- **Risco reto na boca**: é a linha que o jogo desenha. Quando a boca já é modelada e tem lábio em onda, ponha `fim` à frente da ponta da cara, e a linha some.
- **Tampa da boca**: afunde também a beira de cima (`r in (0, 1)`), senão o contorno risca a boca aberta.
- **Cabelo que pende para o lado na frente e para trás no perfil**: leve-o na diagonal; as duas vistas e o 45° da arte ficam certos juntos.
- **Quadrúpede pesado caído de barriga**: a pata de trás em pé levanta o corpo todo. Gire o `pe` ao contrário da coxa até a sola deitar.

### Cacau bebê, Cacau adulto e Caligíbis do zero (aprovado)

![Cacau bebê, Cacau adulto e Caligíbis](tutorial/estilo_63_cacau_bebe_cacau_adulto_caligibis.jpg)

- **Compare também com a arte colorida, não só com as linhas**: nas linhas a boca do bebê está fechada; na colorida ela está aberta, com língua, e é ela que dá a cara do bicho.
- **Boca redonda e aberta**: o maxilar modelado abre um vão reto. Pinte a boca aberta na cabeça e cubra com uma tampa no `queixo`, com o pivô acima da boca, no meio da cabeça.
- **Íris quase preta**: o tamanho da íris é fixo no jogo. Para o olho parecer todo escuro, escureça os três tons da íris e aumente `pupila`.
- **Nó preto no meio do cordão**: o `friso` torce onde a curva passa pela direção de referência. Use a normal do plano da curva como frente do anel (`fio`, nos dois Cacaus).
- **Folha que some de lado ou de costas**: a face dela tem de ficar atravessada em relação à direção em que cresce. Folha aberta para o lado e para trás, com a face em pé, aparece nas duas vistas.
- **Casca que abre**: duas metades presas na crista, com forro escuro por dentro; a nervura do meio fica no tronco e esconde a emenda.

### Calquim, Canticripta e Caracol + pneu do zero (aprovado)

![Calquim, Canticripta e Caracol + pneu](tutorial/estilo_64_calquim_canticripta_caracol_pneu.jpg)

- **Tampa de boca com contorno solto em volta**: afunde bem a beira da tampa no rosto (no Calquim, 5 unidades da ficha) e deixe só o meio para fora.
- **Bolinha que parece quadrada**: `elip` tem poucos anéis para peça grande. Use mais anéis no tubo (`bola`, no Calquim).
- **Asa com beira em degraus**: não suavize a linha da beira; interpole reto entre os pontos da ficha.
- **Asas em par picotadas por trás**: elas estão se cruzando perto da ponta. Abra a de trás e feche a da frente alguns graus.
- **Casca grande em cima de bicho pequeno**: no ataque ela engole os olhos. Incline pouco a casca e leve o corpo inteiro para a frente.
- **Perfil da ficha desenhado em 45°**: confira com a frente antes de medir. No Caracol a cabeça foi levada para a frente da casca.

### Caracol + pneu (Criança), Cavalume e Cernebravio do zero (aprovado)

![Caracol + pneu, Cavalume e Cernebravio](tutorial/estilo_65_caracol_crianca_cavalume_cernebravio.jpg)

- **Pneu, roda e tambor**: torneie um `tubo` no eixo x, com a lista de (largura, raio), e pinte por raio e ângulo. Ponha a emenda da pintura embaixo (`frente` = (0, -1, 0)), ou a seta da frente sai deformada.
- **Pétalas que se cruzam**: o avesso de uma fura a outra. Dê a cada uma a raiz e a ponta um pouco mais à frente ou atrás.
- **Pano em volta de um canto vivo**: uma chapa só faz uma cunha preta no canto. Use duas, uma do lado e outra atrás, cada uma com o seu desenho.
- **Folha de carvalho**: largura que oscila três vezes ao longo do eixo. A mesma conta serve para a folha modelada e para a pintada no pano.
- **Olho sumido embaixo de máscara**: comece as folhas da bochecha atrás do olho e suba a sobrancelha antes de aumentar o olho.
- **Listra pintada até a ponta do corpo**: na ponta ela vira um círculo. Pare a listra antes.

### Cervarco e Cervoráculo (Bebê e Criança), do zero (aprovado)

![Cervarco e Cervoráculo](tutorial/estilo_66_cervarco_cervoraculo_bebe_crianca.jpg)

- **Olho com branco nos cantos**: na `amendoa` a íris ocupa toda a abertura. `olho_claro` (nos três scripts) põe uma folha da cor da pele, maior que o olho, e encaixa nela a abertura inteira. O branco aparece e a pálpebra fechada não vira mancha.
- **Pata reta dobra ao menor agachamento.** A `espera` comum abaixa 5% da perna, e a pata reta da ficha aparece dobrada. Troque a cena por uma que quase não abaixa (`cenas=dict(espera=reta)`) e ponha a junta 2 ou 3 unidades à frente da linha da pata, para o joelho dobrar para o lado certo.
- **Leque aberto de perfil e de costas**: em concha. A vareta do meio sobe e as dos lados vão para trás.
- **Folha sobre o lombo**: `chapa` que segue a curva do corpo, com altura crescente até passar por fora da coxa. Folha plana afunda e vira listra.
- **Corda presa em dois lugares** (galhada e mão): `couro` com o peso passando de um osso ao outro. Pipa segura pelas duas mãos: metade em cada palma, com os braços girando só no eixo x para não abrir no meio.
- **Veja as costas da ficha antes de modelar**: o leque simétrico e a couraça de trás só aparecem lá.

### Cervoráculo (Jovem), Contrapira e Coroabissal, do zero (aprovado)

![Cervoráculo jovem, Contrapira e Coroabissal](tutorial/estilo_67_cervoraculo_jovem_contrapira_coroabissal.jpg)

- **Boca larga que fecha sem fresta (Coroabissal)**: cabeça e papo usam as mesmas fatias do corpo, cortadas na mesma altura (`anel_b(X, corta)`). Fechada, a silhueta é uma só; aberta, aparece o interior escuro.
- **Maxilar fino (Jovem)**: o topo da peça fica escondido dentro da cabeça. Se ele encosta na borda, surge um risco vermelho com a boca fechada.
- **Capa sem emenda (Contrapira)**: `chapa` que dá a volta inteira deixa uma linha preta onde fecha. Use `molde` com meia volta espelhada, um cordão fechado na borda e `forro` por dentro.
- **Pé virado para trás**: na queda, o tornozelo precisa girar o contrário do giro da perna, senão o pé aponta para cima.
- **Placa curva na testa**: a primeira fila segue a pele vista de frente (`frente(a, Y, h)`), não a fatia da ponta, que é quase um ponto e faz a barra atravessar a cabeça.
- **Galhada comprida para trás**: some um giro para a frente no dano e na vitória, senão as velas entram no lombo.

### Corolho, Guerreiro da balança e Cravofenda, do zero (aprovado)

![Corolho, Guerreiro da balança e Cravofenda](tutorial/estilo_68_corolho_guerreiro_da_balanca_cravofenda.jpg)

- **Vela em meia-lua (Corolho)**: três linhas da base ao bico (a de fora, a do meio estufada e a de dentro) dão a forma nas três vistas. O pano creme é só pintura na metade de dentro.
- **Filhote de uma linha pronta**: aproveite do adulto as cores, o nó, a corda e o leque; refaça corpo, olho e boca para ficar com cara de criança.
- **Íris maior sem mexer no olho**: no `olho_claro`, baixe o fator de `s`. A abertura continua a mesma.
- **Balança que pende**: haste, trave e pratos em ossos separados. O prato gira ao contrário da haste e continua pendurado no golpe.
- **Pálpebra sobre máscara clara**: use um tom mais escuro que a máscara, senão o olho fechado parece um buraco.
- **Pipa armada (Cravofenda)**: um pano na frente e outro atrás, unidos pela mesma beira de cima. De perfil aparece o volume, e as varetas cobrem as emendas.
- **Queda de bruços**: fita presa nas costas aponta para o céu. Gire-a cerca de -60 graus durante a queda.

### Dirubastião, Dunelo e Eclipsarro, do zero (aprovado)

![Dirubastião, Dunelo e Eclipsarro](tutorial/estilo_69_dirubastiao_dunelo_eclipsarro.jpg)

- **Arco de balista em perspectiva**: na 3/4 o arco parece ir de trás para a frente, mas a vista de frente mostra que ele abre de lado a lado. Faça como na frente e leve as pontas um pouco para trás.
- **Peça chata que a ficha mostra inteira em todas as vistas** (disco do Eclipsarro, estandarte): não há posição que atenda todas. Na diagonal, a uns 45 graus, ela aparece de frente, de lado, de costas e na 3/4 da arte; só some na 3/4 do outro lado.
- **Disco pintado**: não use `tubo` com anéis no mesmo lugar, que borra a pintura. Use `chapa` em anéis (centro até a beira) e deixe a emenda num trecho de cor lisa.
- **Retalhos de pano**: quadriculado miúdo vira fantasia de arlequim. Use pedaços grandes, com a divisa levemente ondulada, e cubra metade com as faixas claras.
- **Queda de barriga**: gire as pernas até a altura do quadril menos a da barriga caber no comprimento da perna (perto de 60 graus). Girar pouco deixa o corpo apoiado nas patas; girar só as de trás deixa essas no ar.

### Entreflor, Espirrodante e Esporilho, do zero (aprovado)

![Entreflor, Espirrodante e Esporilho](tutorial/estilo_70_entreflor_espirrodante_esporilho.jpg)

- **Cabeça deitada na ponta de um braço**: o `tubo` espelha a pintura em volta do eixo `frente`. Com o focinho para o lado, use `frente=(0, 1, 0)`; com `(0, 0, 1)` o olho sai dobrado, um em cima do outro.
- **Peito de penas**: penas soltas em relevo viram bolotas. Faça uma placa só, com a beira em V, que acompanha o corpo, e risque as penas nela.
- **Faixas sobre o corpo**: com menos de 4 unidades de folga a beira some dentro da pele e a faixa parece rasgada.
- **Lâmina com verso**: o `forro` reto engrossa a ponta e a deixa quadrada. Afaste só as linhas do meio e junte frente e verso na ponta.
- **Caracol com roda na frente**: o eixo da roda aponta para a frente e a cabeça sai adiante dela. De frente a cabeça cobre o centro da roda; a ficha esconde a cabeça nessa vista.
- **Nomes iguais em módulos diferentes**: `vivo` e `corpos` têm, cada um, a sua `dois`. Importe a de `corpos` por último.

### Etruslança, Festarrio e Freyalince, do zero (aprovado)

![Etruslança, Festarrio e Freyalince](tutorial/estilo_71_etruslanca_festarrio_freyalince.jpg)

- **Divisa de cor num corpo que faz curva**: escolher a cor pela posição na ficha não serve quando o corpo desce. Meça, em cada fatia, a altura entre as costas e a barriga, e use muitas fatias na conta (14 por trecho); com poucas a divisa sai em degraus.
- **Lâmina que a ficha mostra inteira na frente e no perfil**: gire o plano dela uns 35 graus, com a frente como prioridade. Some só na 3/4 do outro lado.
- **Vela grande presa à cabeça**: bate bem menos que uma asa. Com a batida normal ela rasga na emenda com o topo.
- **Manto que vira asa**: um osso por lado, preso na altura do ombro. Abrir 74 graus no bote já dá a silhueta da arte.
- **Presas com a boca fechada**: a ponta do dente de cima não pode passar da mandíbula, senão aparece no rosto neutro.

### Galofuso, Gevim e Gevisco, do zero (aprovado)

![Galofuso, Gevim e Gevisco](tutorial/estilo_72_galofuso_gevim_gevisco.jpg)

- **Arma presa ao braço**: vai num osso próprio, filho do antebraço. O cordão que a liga ao ombro é uma pele com peso nos dois ossos, então estica sem abrir quando o braço avança.
- **Bola com focinho**: some à esfera um relevo suave na altura da boca e use a mesma conta na tampa do queixo, senão ela afunda ou flutua.
- **Boquinha de bebê**: presas pequenas nos cantos e boca larga em cima. Presas grandes no meio viram um borrão de longe.
- **Orelha que se vê por trás**: o avesso repete a cor de fora; o vermelho de dentro é uma aba separada, embaixo da barra.
- **Mon cheio de peças**: conte os triângulos por osso antes de cortar. Varas, aros e raios de roda aguentam menos lados sem mudar o desenho.

### Gravurso criança, Gravurso jovem e Grifarca, do zero (aprovado)

![Gravurso criança, Gravurso jovem e Grifarca](tutorial/estilo_73_gravurso_grifarca.jpg)

- **Pano dobrado sobre o corpo**: descreva três curvas (beira de cima, barriga e beira de baixo). A curva do meio dá a folga e evita que o corpo fure o pano.
- **Perna de cor lisa**: sombreie só o lado de dentro. Sombra pela inclinação da malha desenha uma faixa reta no joelho.
- **Focinho escuro com boca aberta**: dê altura à parte de cima do focinho e baixe a mandíbula de verdade, senão a boca vira um risco.
- **Asa listrada de vareta**: as listras seguem as penas e abrem em leque. Pinte a mesma conta nos dois lados e não duplique a pele se a chapa já tem espessura.
- **Urso pesado**: cabeça baixa, à frente do peito, e o ponto mais alto nas costas. O ataque ergue as duas patas e desaba com o peso.

### Grifim, Grifote e Hipolanterna, do zero (aprovado)

![Grifim, Grifote e Hipolanterna](tutorial/estilo_74_grifim_grifote_hipolanterna.jpg)

- **Mecha torta de um lado só**: passe `par=False`. Com o valor vazio, uma mecha fora do centro sai espelhada e o topete vira um par de chifres.
- **Corpo de pipa**: um losango com dobra na frente e costas quase planas. As asinhas são chapas à parte, presas na beira.
- **Pano puxado pela mão**: uma pele com peso na mão e no corpo. Quando o braço mexe, o pano e o cordão acompanham sem abrir.
- **Asa de vareta**: a beira entre duas pontas é uma curva para dentro, e a lua creme é pintada mais larga no meio de cada vão.
- **Bico sobre juba**: pinte o bico por uma elipse. Um corte reto parece uma faixa amarrada no rosto.
- **Queda de quem tem cauda para trás**: dobre a cauda na pose caída, senão ela vira apoio e o corpo fica no ar.

### Ibisco e os Javalis guerreiros, do zero (aprovado)

![Ibisco e Javalis guerreiros](tutorial/estilo_75_ibisco_javali.jpg)

- **Crina listrada**: a listra creme vai na face que olha para cima e para a frente (`.8 * n.y + .6 * n.z`). Só pela altura, as mechas do lado saem inteiras creme.
- **Casco fendido**: dois troncos de cone na vertical, com a sola reta. Dedos deitados parecem pantufas.
- **Crânio com focinho**: a altura da massa do focinho tem de ser igual ao `eixo_y` do `rv.Cranio`. Fora do eixo, ele não acha onde a boca começa.
- **Olho sob a sobrancelha pesada**: vire o plano do olho para a frente e puxe-o um pouco para fora. Seguindo a pele do lado, de frente só sobra uma fresta.
- **Babador comprido**: dê a ele um osso próprio e dobre-o na queda, senão a ponta segura o corpo no ar.
- **Pintura feita dentro de um laço**: ela só roda no fim. Passe a variável do laço como valor padrão (`s=s`).

### Lácrulo, Lobumbrário e Lunafauce, do zero (aprovado)

![Lácrulo, Lobumbrário e Lunafauce](tutorial/estilo_76_lacrulo_lobumbrario_lunafauce.jpg)

- **Casco se mede em arcos.** No Lácrulo, uma função devolve o ponto da casca por fatia do perfil e ângulo (0 = crista, 90 = beira). Varetas, faixas em X e nós usam essa mesma função e por isso encostam na casca.
- **Tubo solto pinta metade e espelha a outra em volta da `frente`.** Pescoço com barriga clara e costas escuras precisa da `frente` no plano da curva, e nunca paralela ao tubo. Com `frente` lateral, as costas do Lunafauce saíam creme.
- **Cauda de fita comprida é uma peça só.** Três chapas em três ossos deixam um risco preto em cada emenda. Um `couro` fechado (frente e verso no mesmo laço), com peso nos três ossos e `par=False, livre=True`, dobra sem emenda.
- **Largura de fita acompanha a curva.** Leve a direção da largura de um ponto ao seguinte, tirando só a parte que corre pela fita. Recalcular em cada ponto pelo "para cima" torce a fita na dobra.
- **Braço enorme pede cabeça baixa.** No Lobumbrário, a cabeça fica abaixo dos ombros e a crista sobe por trás das orelhas: a força vem dos ombros e das garras.

### Lunarrufo, Makaréu e Makarim, do zero (aprovado)

![Lunarrufo, Makaréu e Makarim](tutorial/estilo_77_lunarrufo_makareu_makarim.jpg)

- **Família divide peças em módulo.** `maka.py` guarda o que se repete na linha do Makaréu: leque de nadadeira (`leque`), pata palmada (`pata`), corda trancada, nós, losango, narina e fita. Makaronda e Makim devem partir dele.
- **Leque é base, pontas e recorte.** Diga onde a nadadeira nasce e onde ficam as pontas; `barriga` afunda (positivo) ou estufa (negativo) cada gomo. `t.q` é o gomo e `t.f` a distância até a vareta, para pintar aro, vareta e lua.
- **Vela única vista de frente é abaulada.** A meia-lua do Lunarrufo tem a crista no meio e as beiras a 74 pontos de cada lado. Um lado espelhado fecha a frente e o perfil da ficha.
- **Vareta passa por fora do pano**, com folga de uns 6 pontos. No mesmo lugar, a espessura do pano a engole.
- **Broto de chifre claro e redondo em cima do olho parece outro olho.** Faça em ponta e com anéis.
- **Losango e outras placas soltas não podem ficar de quina no 45°.** Vire a largura para o lado contrário ao da câmera do jogo.
- **Mandíbula de crocodilo é funda.** O Makaréu voltou por falta de mandíbula: era uma faixa fina de dentes encostada no pescoço. Confira a queixada de perto, com a boca aberta: aumente o raio de baixo do focinho no `Cranio`, ponha queixo em ponta e friso na quina (pontos de `Kr.baixo`) e recue o pescoço por baixo dela.
- **Espinho de nuca pede volume** (`potro.mecha`), não lâmina: de perfil a lâmina some.

### Makaronda, Makim e Marenove, do zero (aprovado)

![Makaronda, Makim e Marenove](tutorial/estilo_78_makaronda_makim_marenove.jpg)

- **`potro.mecha` não multiplica a largura pela régua.** O primeiro número de cada ponto já é metro: escreva `22 * K`. Sem isso o espinho foi parar a 22 m, apareceu como um cisco no ar e jogou o mon para fora da tela no andar e na queda.
- **Cisco no ar ou mon que some na queda:** olhe o mínimo e o máximo dos vértices do `.glb` antes de mexer na animação.
- **Bola com capuz em gancho:** abaixe o lombo atrás do gancho (`baixa`, no Makim). Numa bola perfeita o gancho some dentro dela.
- **Tampa da boca numa bola:** ponha o eixo do queixo acima do centro. A tampa entra na barriga ao abrir, em vez de sobrar por fora.
- **Osso sem peça derruba a geração** (`zero-size array`). Todo osso com mola precisa de alguma peça presa nele.
- **Linha dourada em couraça é cano por cima da pele** (`M.fio`), não pintura: pintada em tubo de poucos lados, ela sai picotada.
- **Campânula aberta é um tubo só:** suba pelo lado de fora até a beira e volte por dentro. As faces de dentro já saem viradas para o lado certo.

### Marivela, Melicódia bebê e Melicódia criança, do zero (aprovado)

![Marivela, Melicódia bebê e Melicódia criança](tutorial/estilo_79_marivela_melicodia.jpg)

- Asa ou pano de grade torta (a beira de cima e a de baixo com passos diferentes) deforma o desenho no verso: refazer a grade com 13 colunas iguais antes da `chapa`.
- `rv.pousa` não lê peça de `couro`: usar `pousa_couro` (337 e 338), que empresta a grade só durante a conta.
- Corpo facetado como a Melicódia bebê: um painel de `m.placa` por face, com risco marrom nas quinas e `liso` nas emendas que a arte não mostra.
- `couro` com densidade alta demais leva mais de dois minutos para pintar; 1,7 bastou na Marivela.

### Linha do Leaflynx (aguardando avaliação)

![Frente e costas da linha Leaflynx, Leapardx, Nagarynx e Elyntros](tutorial/estilo_20_leaflynx.jpg)

Quatro mons novos, 502 a 505, que já nascem com rosto vivo. O que é comum à linha fica em `lynx.py`. A primeira versão, fiel à ficha, foi achada "muito fraca". Os desenhos foram refeitos com mais força e o 3D recomeçou do zero.

O que dá força:

- Uma forma enorme que sai do corpo (fitas, víbora, naja, dragões), lida já na silhueta.
- Massa escura grande e cor viva em poucos pontos.
- Volume pintado na textura, garras e pontas, e alguma assimetria.

Lições do 3D:

- **Projetar o desenho na textura.** `projeta.py` (classe `Prancha`) busca a cor de cada ponto na frente, no perfil ou nas costas do desenho e troca pela tinta mais próxima. Não confundir com `prancha.py`, que mede a prancha e a compara com o 3D. Rosto e peças pequenas continuam pintados à mão: projetados, viram ruído.
- **Peças que se afastam não podem dividir a mesma `Pele`.** O braço do Leaflynx puxava o quadril e formava uma membrana. Cada carta guarda a sua `Pele`, então um mon pode ter mais de uma.
- **O nome do osso liga o balanço.** `cauda`, `fita`, `capa` e outros ganham mola em `corpos.py`. Forma enorme e pesada precisa de outro nome (`naja1`, `vibora1`, `ponta1`) e de um movimento pequeno em `mexe`.
- **Espada aponta no mundo, não na mão.** Com `nivela`, a pose diz para onde a lâmina aponta e o giro do braço é descontado.
- **Risco preto em volta do focinho é quina côncava.** Uma massa a mais entre a testa e o focinho resolve.
- **Saia comprida acompanha a coxa** (`saia_segue`), senão a perna fura o pano ao andar.
- **Língua fica atrás da frente do queixo**, ou aparece com a boca fechada.
- **Volume pintado não é cor a mais.** O Elyntros tinha quatro azuis por peça, listras e brilhos, e destoava dos outros mons. Ficou certo com uma cor e uma sombra por material, tons menos saturados (azul `58a9c4` com `3a7c9e`, ouro `f2ae44` com `c67f2a`) e sombra só embaixo e no lado de dentro. Antes de mostrar, ponha o mon ao lado de dois aprovados na mesma imagem.

### Montaria: tamer sentado no braço

![Os quatro tamers no braço do Elyntros](tutorial/estilo_21_montaria.jpg)

`dex/505_elyntros_montaria.py` parte do Elyntros normal: tira a espada, põe uma sela no antebraço direito e o osso `assento`, que fica sempre nivelado. Ordem para refazer:

1. `python mascotes/dex/505_elyntros_montaria.py`
2. `python mascotes/montaria.py` mede onde a mão segura e grava `leve/montaria.json`
3. `bash leve/animar.sh` refaz os clipes `montado`, `montado_andar` e `montado_correr`; `python leve/acessorios/balanco.py kaela` (e os outros tres) refaz o balanço da capa, que esbarra no braço da montaria
4. `python mascotes/montaria.py --confere` mede o encaixe; `montaria_ver.py` mostra

No jogo: a montaria usa a `escala` do extras (2,0); o tamer vira filho do osso `assento`, sem giro nem deslocamento, com escala 1/escala; os dois clipes têm a mesma duração e começam juntos. `velocidade` no extras é a que casa com os pés, em m/s.

`pintada: 1` só serve para o tamanho do Riscotim: a altura da boca é fixa no código do jogo. Nos outros, use mandíbula.

### Melicódia jovem, Miralcaide e Nimbala, do zero (aprovado)

![Melicódia jovem, Miralcaide e Nimbala](tutorial/estilo_80_melicodia_miralcaide_nimbala.jpg)

- **Perfil para a direita:** use `ReguaD` de `canino_vivo.py` (Miralcaide) no lugar da `Regua`.
- **Pincas de inseto são a mandíbula dele.** Na Melicódia jovem elas têm osso próprio (`presa`) e abrem no ataque.
- **V de caneleira pintado pela normal sai serrilhado.** Calcule o ângulo pela posição em volta do eixo da perna.
- **Peça que prende arma fica por fora do manto.** O losango do ombro sumiu debaixo dos leques até sair para 62 pontos do meio.
- **Vela em meia-lua:** uma curva de dentro (vareta e beira) e outra de fora, com as mesmas pontas; a pintura vai por `t.r` (Nimbala).
- **Confira a grafia do nome com `PYTHONIOENCODING=utf-8 python ferramentas/oficina.py faltam`.** O terminal troca o acento, e Melicódia já saiu errada uma vez.

### Nimbim, Ofirastro e Ofirisco, do zero (aprovado)

![Nimbim, Ofirastro e Ofirisco](tutorial/estilo_81_nimbim_ofirastro_ofirisco.jpg)

- **Serpente nova:** parta do Ofirastro (350). O corpo é um `sp.Corpo` só, da ponta do rabo à cabeça; ele junta mandíbula (`Cranio`), vareta que muda de lado (`cana_`) e losango colado na pele (`losa`).
- **Vareta com ângulo por ponto:** `c.ponto(x, ang[:, None])` aceita um ângulo para cada ponto; na roda ela corre por cima, no pescoço pelas costas.
- **Ponta que aparece larga na frente e no perfil:** gire a placa na diagonal para o lado da câmera de 45°; na outra diagonal ela some de quina.
- **Cordão que sobe do meio do corpo é filho do `tronco`.** Filho do pescoço, ele tomba junto na queda.
- **Cílio preto pintado longe do olho fica solto quando o olho fecha.** Num olho grande e redondo, deixe só o contorno do olho vivo.
- **Pipa que dobra (Nimbim):** pano, vareta e nós saem de `couro` com o mesmo peso por distância do meio; assim a vareta não descola da beira.
- **Vão entre dois chifres:** as colunas das costas contornam o chifre por fora (`MEIO`); em linha reta elas tapam o vão.

### Selacrábio, Selatrava e Tatimbo, do zero (aprovado)

![Selacrábio, Selatrava e Tatimbo](tutorial/estilo_90_selacrabio_selatrava_tatimbo.jpg)

- **`selacra.py` guarda a linha do Selacrábio:** paleta, `banda` (faixa de curativo inclinada), `duas_voltas` e `flor` (nós), `canhao` com face de lacre, furo ou barra, `corda2`, `medalha` e `pe_`.
- **Ordem dos imports:** traga `folha_`, `petala` e `meia` de `lobo_vivo` depois de `from selacra import *`, porque outros módulos têm funções com o mesmo nome. Nome que começa com `_` não vem no `import *`.
- **Face de disco grande:** faça em `chapa`, com a normal do disco. Em `tubo` a sombra sai torta e o ouro vira laranja escuro.
- **Seis membros (Selatrava):** `quadrupede` cuida das quatro pernas. Os braços-canhão são ossos à parte (`canh1` a `canh3`), presos ao tronco.
- **Olho em fenda escura:** a pálpebra precisa ser mais clara que a fenda, ou o olho fechado some.
- **Manta (Tatimbo):** duas `Casca` da `preguica.py`, uma sobre a outra. O corpo por baixo tem de ser mais baixo que a manta, senão aparece atrás.
- **Ponta dobrada da orelha:** a largura da dobra vai na altura da ficha, para aparecer de lado e no 45°.
- **Fim da queda:** a animação tem 2,0 s e o visor volta ao começo nesse ponto. Olhe em 1,95.

### Saciventim, Saltavela e Seixim, do zero (aprovado)

![Saciventim, Saltavela e Seixim](tutorial/estilo_89_saciventim_saltavela_seixim.jpg)

- **`Riso` e `esfera` em `tiras.py`:** `Riso` é o `Rosto` com sorriso de cantos para cima e tampa que segue a normal da pele, sem degrau dos lados. `esfera` é bola lisa; `bola` grande sai facetada.
- **Feche as duas pontas da cabeça:** comece a lista de `pele` com `C.costas()` e termine com `C.ponta()`. Sem isso fica um furo na nuca e outro no focinho.
- **Gorro torto (Saciventim):** cada anel guarda frente, costas, lado, centro e largura. A aba em V sai com a altura caindo em linha reta do lado até o bico.
- **Desenho de um lado só na barriga:** use `sem_espelho` e pinte com `t.x` sem `abs`.
- **Espiral na bochecha de cabeça redonda:** meça no plano da pele (`rv.pousa` e `eixos`). Pela vista de frente ela estica no perfil.
- **Vela em tenda (Saltavela):** dois panos por lado, da verga até o canto e do canto até o nó. O canto precisa ser bem largo para aparecer atrás dos chifres.
- **Base de mecha para dentro:** se a base sai da juba, vê-se uma fenda escura. Recue o começo da mecha até sumir.
- **`P.fio` com `suaviza=None` espera metros:** com pontos da ficha, o mon sai com mil metros de altura e o validador aprova. Confira a altura.
- **Olho preto só de longe no visor:** recarregue a página antes de mexer no modelo. Aqui o mesmo arquivo voltou certo.

### Rodamastro, Rugikor e Runalce, do zero (aprovado)

![Rodamastro, Rugikor e Runalce](tutorial/estilo_88_rodamastro_rugikor_runalce.jpg)

- **Módulo novo, `tiras.py`:** `cobra` (corpo ou rabo em tubo que dobra em até três ossos, com faixa pintada por ângulo), `vela` (pano entre duas beiras) e `disco` (orelha redonda com miolo de outra cor).
- **Serpente em S (Rodamastro):** o S e o laço do rabo são duas `cobra` que se encontram na ponta de apoio. A faixa creme abre e fecha pela altura Y.
- **Vela atrás do mastro:** na frente da ficha a lâmina passa por cima da vela. O X da vela precisa ser maior que o da lâmina na altura em que se cruzam.
- **Focinho no eixo do `Cranio`:** a massa do focinho deve ter o centro exatamente em `eixo` (`EX`). Fora dele, a medida para baixo é ignorada, a mandíbula encolhe ou a geração falha com `IndexError`.
- **Labareda com bico (Rugikor):** uma vela só com muitos recortes sai quadrada. Faça três crescentes lisos que se sobrepõem, cada um com as duas pontas fechadas.
- **`fundo` da mandíbula:** fundo demais fura a pele e aparece como mancha rosa no lábio. No Rugikor, 15 furou e 9 ficou certo.
- **Armadura colada (Runalce):** `faixa` lê a largura do corpo em cada ponto e fica 2,2 acima dele.
- **Órbita escura:** use o roxo escuro, não a tinta; senão a linha do olho fechado some.
- **Galhada pesada:** `nuca=.1` segura a cabeça no tombo.

### Redemastro, Rexestrato e Riscamenta, do zero (aprovado)

![Redemastro, Rexestrato e Riscamenta](tutorial/estilo_87_redemastro_rexestrato_riscamenta.jpg)

- **Mola sem perna (Redemastro):** a hélice é uma pele só em três ossos (`mola1`, `mola2`, `tronco`). Ela encolhe dobrando em zigue-zague, porque a animação só gira ossos. As cenas são próprias, entregues direto a `fecha`.
- **Peça sem espelho:** aro com faixa de um lado só, espiral no peito e fita usam `couro` com `par=False, livre=True` (função `solta`).
- **Rotor que gira:** o osso fica no centro do aro e gira em torno do eixo inclinado (`eixo`). As cordas ficam na cabeça e só encostam no aro, então o giro não as solta.
- **`m.voa = True` em mon sem quadril:** sem isso, o encosto automático da queda entorta o que está pendurado na cabeça.
- **Costela que acompanha o barril (Rexestrato):** cada ponto da costela lê a largura e a altura da membrana naquele X, com folga de 3. Assim ela corre para a frente embaixo sem afundar.
- **Pescoço de gomos:** bolinhas parecem pipoca. Use gomos compridos e inclinados, do queixo para as costas.
- **Olho de tiranossauro visto de frente:** o focinho precisa ser mais estreito que o crânio e acabar cedo atrás, senão tapa o olho.
- **Barba que não parece dente (Riscamenta):** pinte o queixo de creme e use mechas largas que se sobrepõem. Mecha fina e separada embaixo da boca vira presa.
- **Pipa no dorso:** uma vela por lado, da espinha central até a beira. A ponta sai de duas curvas emendadas; uma curva só arredonda o canto.

### Reciférreo, Recim e Recipinça, do zero (aprovado)

![Reciférreo, Recim e Recipinça](tutorial/estilo_86_reciferreo.jpg)

Peças comuns em `recifer.py`: casco, corda, amarra, nó da sorte, trança, bandeira, barbatana, pata de gomo e garra.

- **Casco de guarda-chuva:** `Casco` guarda uma forma só (raio por altura), e a beira em degraus apenas corta essa forma. Assim o degrau não entorta o casco. `bico` puxa a ponta dos lados.
- **Cascos empilhados (Reciférreo):** as três camadas usam o mesmo `Casco`, cada uma mais para fora. A sombra da camada de cima é pintada na de baixo.
- **Rosto sob a aba:** a placa do rosto é peça da `cabeca`. Recolha a beira do casco atrás dela e use `segura_rosto(m)`; sem isso, o rosto afunda no casco no dano e na vitória.
- **Olho em haste:** a frente da haste precisa ser reta na altura do olho, senão a folha do olho flutua de perfil.
- **Garra de duas cores:** a textura do tubo é espelhada. O lado creme é uma segunda peça, deslocada para dentro.
- **Queda de caranguejo:** `arria()` escorrega as seis patas para fora até a barriga encostar. A placa de trás precisa de osso próprio, ou segura o corpo no ar.

### Raptório bebê, Raptório criança e Rasquim, do zero (aprovado)

![Raptório bebê, Raptório criança e Rasquim](tutorial/estilo_85_raptorio_rasquim.jpg)

- **Cabeça facetada com capuz (Raptório bebê):** uma tabela dá, em cada altura, frente, bochecha, lado, canto de trás e nuca. O capuz usa a mesma tabela, 6 pontos para fora, e a beira dele faz a sobrancelha. Faça o capuz em duas partes, frente e costas, cada uma olhando para fora: numa peça só, os cantos racham.
- **Capuz que cobre o olho:** confira a cara feliz. Se o arco sumir, suba a beira e desça o centro do olho.
- **Folha de carvalho:** `LB_` dá a largura ao longo da folha: contorno redondo nas duas pontas e lóbulos em onda. Meça os pontos direto, com `n=1` em `P.folha`; `n=0` apaga a peça.
- **Pose torta de propósito (Raptório criança):** modele os dois braços iguais e erga um deles em `extra`, só na espera. A asa é filha do braço e sobe junto.
- **Asa e cabo na queda de costas:** eles ficam por baixo e levantam o corpo. Gire o topete para a frente e a asa para o lado; o sinal muda de um mon para outro, então olhe a imagem.
- **Capa rasgada (Rasquim):** a beira de baixo é uma lista de pontas sem suavizar; a de cima é lisa.
- **Marca de um lado só no rosto:** a pele da cabeça é espelhada, e a pintura com `t.x < 0` não aparece. Faça uma peça fina com os pontos de `rv.pousa`.
- **Orelha felpuda:** mechas curtas e largas na beira. Compridas e finas, viram um sol de espinhos.

### Preguiça do cacau: adulto, criança e jovem, do zero (aprovado)

![Preguiça do cacau, os três](tutorial/estilo_84_preguica_cacau.jpg)

- **Peças da família:** ficam em `preguica.py` (`Peles` para mechas, garras, folhas, orelha, cordão e rabiola; `Casca` para folhas e panos deitados nas costas; `Rosto` para a cabeça de duas massas com boca de tampa). As medidas entram em pontos da ficha.
- **Garras que tocam o chão:** a mão fica acima e o tubo da garra sai para a frente e desce até a linha do chão. O corpo se apoia nelas.
- **Furo sob o nariz:** a última fatia da pele do focinho precisa passar da ponta da massa, para o anel fechar em zero. Se parar antes, fica um buraco que só aparece no 45°.
- **Topete:** a base da mecha entra na testa. Base na frente da testa mostra um corte reto no perfil.
- **Queda de barriga em quem tem braço comprido:** a pose pronta deixa o peito no ar. Use `deitado` com a coxa para trás (66 a 74), o braço esticado para a frente e a mão pouco dobrada. No corpo em pé (jovem), gire o `quadril` 58 e desconte isso no braço e na coxa.
- **Casca de duas cores (jovem):** duas metades nos ossos `asa_E` e `asa_D`, sem espelho, que abrem como capuz no ataque e na vitória.

### Fulguar, Piriló e Pivico, do zero (aprovado)

![Fulguar, Piriló e Pivico](tutorial/estilo_83_fulguar_pirilo_pivico.jpg)

- **Tampa de boca em rosto que afina para baixo (Piriló):** ponha o eixo do queixo acima e na frente, quase em cima da boca. A tampa recua para dentro ao abrir; com o eixo no meio da cabeça ela sai por baixo como uma gola.
- **Fita que acaba em ponta:** afine a espessura junto com a largura, senão a ponta vira uma cunha. Na curva fechada, a meia largura tem de ser menor que o raio da curva, ou aparecem furinhos.
- **Placa solta perto do chão (raios do Fulguar):** deitada, ela some de frente. Deixe-a em pé e apontada para o lado de fora: aparece de frente e no 45°.
- **Aro na beira de um pano (Pivico):** desça o aro uns 5 pontos e puxe-o para a frente da pele; na mesma linha ele fica enterrado.
- **Asinha em ponta:** a raiz de cima precisa ficar para fora do corpo naquela altura, senão o perfil mostra só uma lasca.

### Umbrasol, refeito pelo volume cinza (aprovado)

![Umbrasol refeito](tutorial/estilo_99_umbrasol.jpg)

- **Volume antes da cor:** meça a prancha cinza, modele em `dex/umbrasol_corpo.py` e mostre sem pintura. Só depois vêm cor, ossos e rosto.
- **`argila.py`** funde os gomos numa pele só (`g`), faz tubos, aros, mechas e leques (asa e saia) e monta tudo com pesos macios (`monta`).
- **Ordem ao mudar a forma:** `python dex/umbrasol_corpo.py` primeiro (faz as peles em paralelo e guarda), depois a geração. As peles e as cartas ficam em `ferramentas/_saida/peles/`; com elas prontas, a geração leva cerca de 45 segundos.
- **Pupila de lorde:** fixa em .35 em todas as caras. A pupila grande de "animado" e "triste" tira a imponência.
- **Golpe com quatro braços:** abra mais o par de cima que o de baixo, senão as garras se atravessam.

### Brasalvor, refeito pelo volume cinza (aprovado)

![Brasalvor refeito](tutorial/estilo_100_brasalvor.jpg)

- **Juba:** mechas longas que se soltam da massa, em dois tamanhos e com ponta em S. Mecha curta e grossa vira presa ou capacete com espinhos.
- **Barba:** pontas abertas e fundidas. Tiras penduradas viram tentáculo.
- **Labareda pintada:** `chama` faz quatro tons em volta de um eixo; a largura em dente de serra dá línguas de fogo. Faixa por comprimento da mecha vira cenoura.
- **Mandíbula em pele contínua:** o queixo é uma peça própria (`queixo`), com céu da boca pintado na cabeça e presas em tubos.
- **Passada:** a espera põe uma pata à frente com `cenas=dict(espera=...)`; o volume fica simétrico.
- **Queda:** dobre os pingentes (`gola`, `pano`) para cima, senão eles seguram o corpo no ar.
- **Carinho:** `SEM="queixo"`.

### Família do Fornalodonte, 1041 a 1044 (aprovada)

![Família do Fornalodonte](tutorial/estilo_121_familia_fornalodonte.jpg)

- **Kit de pão**: `dex/pao.py` faz fatias grossas sobre um casco em ovo (`laje`, `Domo.telha`) e a pele torta costurada (`torta`, para o corpo mordido do Migalho). Cores, flor, ossos das fatias e boca estão em `pao_vivo.py`.
- **Vão entre os tijolos**: `cresce` alto fecha tudo. No adulto, 1.05 deixa a brasa pintada na pele aparecer.
- **Flor em placa dobrada**: medir no plano da placa encolhe a metade que dobra. Use a direção no plano e a distância no espaço (`laje_`).
- **Boca aberta que fecha (`labio`)**: o peso do queixo cresce do lábio de cima ao de baixo, e a boca achata por igual. Contorno pintado pela medida (`boca_p`), não pelo gomo.
- **Boca aberta de perfil**: só aparece se o focinho e o queixo forem mais finos que a boca e passarem à frente da cara; senão, a parede do focinho a esconde.
- **Punho redondo grande**: dois juntos na frente do peito viram outra silhueta. Na queda, abra e apoie um de cada lado; na reação, leve ao queixo.
- **Carinho**: `LIMPO=1`; `SEM` 1041 `pe|pet|queixo`, 1042 e 1044 `coxa|aa|pe|t[a-z0-9]*|porta|queixo`, 1043 `mao|rabo|queixo`.

### Famílias de Rosalua: Luarosa, 1033 a 1036, e Magnolito, 1037 a 1040 (aprovadas)

![Família da Luarosa](tutorial/estilo_119_familia_luarosa.jpg)
![Família do Magnolito](tutorial/estilo_120_familia_magnolito.jpg)

- **Kit da flor**: `dex/nectar.py` traz pétala, saia de pétalas, fita de duas faces, vidro e cuia. Cores, olho e movimento estão em `nectar_vivo.py`.
- **Kit da rocha**: `dex/rocha.py` faz pedra de faces planas (`pedra`), diapasão, anel e punho. `rocha_vivo.py` pinta uma cor por face (`pedras`). Cada bloco fica num osso só: pedra não dobra.
- **Olho aceso sem branco (`olho_p`)**: a folha tem o tamanho da íris. `foco` e `zoom` deslocam só a pupila; `arco=True` pinta o olho sorrindo no fundo, e ele aparece quando o jogo fecha o olho.
- **Corpo torto na ficha (Tinim)**: o olho do jogo é espelhado, então o corpo nasce endireitado e todo clipe devolve os 22 graus. Tire foto com o clipe `espera`, não em repouso.
- **Olho em face funda**: some de perfil. Deixe o fundo da face abaulado e vire cada olho 20 graus para fora.
- **Vinco entre gomos (`vinco`)**: risco lilás onde muda o dono do pixel na pele.
- **Braço que passa por cima do corpo**: procure a pose por busca, medindo se o punho entra na pele. Em `pose_pontos`, o deslocamento usa a chave `~osso`; `@~osso` só vale dentro do clipe.
- **Fita comprida em golpe**: ponta com vários ossos somados salta muito entre quadros; dê mais tempo ao golpe e use ritmo suave.
- **Carinho**: `LIMPO=1`, com o `SEM` de cada um. 1033 `b1|b2|mao|vidro`; 1034 `f[0-9]`; 1035 `f[0-9]|a[0-9]|gota`; 1036 `f[0-9]|t[0-9]|a[0-9]|pingo`; 1037 `pe|fork`; 1038 `coxa|pe|fork|cauda`; 1039 e 1040 `coxa|aa|bb|pe|fork|gema|solta`.

### Família do Trovocal, 1029 a 1032 (aguardando avaliação)

![Família do Trovocal](tutorial/estilo_118_familia_trovocal.jpg)

- **Kit do fole**: `dex/fole.py` traz a bochecha de gomos (`melao`), a sanfona, a corneta de flor e o laço. Cores, olho e movimento estão em `fole_vivo.py`.
- **Olho que vive fechado (`olho_s`)**: o arco grosso é pintado numa folha própria (`folha_p`). A folha antiga espelha o desenho de cima para baixo: serve para olho aberto, não para arco.
- **Folha do olho com os pesos da pele (`pesap` guarda, `folha_p` usa)**: presa só na cabeça, ela some dentro da bochecha quando a pele enche.
- **Olho de lado**: em cúpula, leve o olho para fora e aumente o primeiro valor de `solta`; senão ele some no perfil.
- **Brilho de um lado só (`brilho_p`)**: folha solta, sem `par`. Pintado na pele espelhada, ele sai em dobro.
- **Partes que enchem (`infla`)**: desloca ossos no tempo, com atraso. Vale para bochecha, corneta e papo.
- **Barriga no chão (`assoalho`)**: o fundo tem osso próprio que não desce; o corpo amassa em vez de erguer as patas. Em corpo comprido, use `gira=0`, senão a ponta fura o chão.
- **Anca nas costas (`junta`)**: contorno pintado na pele onde a coxa encosta.
- **Massa grande e redonda**: poucas `bolha`; muitas fatias juntas deixam degraus.
- **Carinho**: `LIMPO=1`. 1029 `SEM="buf|pata"`; 1030 `SEM="buf|laco|canela|coxa|pe"`; 1031 `SEM="mao|antebraco|zig|fol|laco|pe|canela|coxa"`; 1032 `SEM="corn|sino|papo|laco|canela|coxa|pe"`.

### Viagem do Canhastro: montar, decolar, virar estrela e pilotar (aprovada)

![Viagem do Canhastro](tutorial/estilo_117_viagem_canhastro.jpg)

Gere nesta ordem: `python dex/1028_canhastro_viagem.py`, `python viagem.py`, `python viagem.py --confere`. O segundo lê o primeiro: mudou o Canhastro, regere os três tamers.

- `dex/1028_canhastro_viagem.glb` é o mesmo modelo do 1028, com outros clipes e cinco ossos a mais: `assento`, `jato_canhao_E/D` e `jato_prop_E/D` (boca de cada propulsor; o fogo sai no +y do osso).
- `viagem/tamer_masculino.glb`, `_feminino` e `_robusto` têm só ossos e clipes `viagem_<clipe>`. Ligue ao tamer de `../uniforme/animados/` pelo **nome** do osso.
- O tamer é filho de `assento`, escala 1/`escala`, sem giro nem deslocamento. Os dois clipes tocam no mesmo relógio, também na subida e na descida.

Ordem: `montar` → `espera`/`andar` → `decolar` → (carregamento) → `chegar_espaco` → voo → `entrar_planeta` → `mergulho` → (carregamento) → `pousar` → `espera` → `desmontar`. Parar no espaço: `voo_freia` → `voo_parado` → `voo_arranca` → `voo`.

Cada clipe leva em `extras` o que o jogo precisa:

- `repete` e `vira`: se é ciclo e qual clipe vem depois. A última pose de um é a primeira do outro.
- `raiz`: lista `[tempo, lado, alto, frente]` em metros. O clipe fica no lugar; quem sobe ou desce é o objeto, por essa lista.
- `pivo`: altura do quadril em metros. No espaço, gire o objeto em torno desse ponto.
- `decolar`: `liga` (acende), `sai` (deixa o chão), `estrela` (some e vira estrela). `pousar`: `toca`.

**Pilotar:** `voo`, `voo_rapido`, `voo_esquerda`, `voo_direita`, `voo_sobe` e `voo_desce` têm a mesma duração e a mesma fase. Toque todos no mesmo tempo e misture os pesos pelo controle. A inclinação já está no clipe: o jogo só gira o rumo.

O que deu errado e a regra que ficou:

1. **Transição com `'bate'` gira o tronco 25° no primeiro quadro.** Freada e arrancada usam curva suave e duram 1,4 a 1,5 s.
2. **Mão fixa num ponto do chifre passa por trás do ombro e o braço vira.** A mão corre pelo chifre, sempre 17 cm à frente do ombro, e o corpo se inclina até alcançar (`preso`).
3. **Joelho e cotovelo com direção fixa viram do avesso** quando o membro aponta para ela. A direção sai do próprio membro (`anda`).
4. **Limitar a perna quadro a quadro dá tranco no quadril.** O caminho é limitado uma vez, alisado, e só então os pés são resolvidos (`rampa`).
5. O robusto não alcança o pescoço: segura os chifres também no chão.

Fogo, estrela, atmosfera, planeta e carregamento são efeitos do jogo.

### Família do Canhastro, 1025 a 1028 (aprovada)

![Família do Canhastro](tutorial/estilo_116_familia_canhastro.jpg)

- **Kit do espaço**: `dex/astro.py` traz o canhão oco (`canhao_`), o propulsor com lâmina, as garras, os espinhos dentro da pele e o rabo. Cores, olho e pintura de metal estão em `astro_vivo.py`.
- **Canhão**: a boca é um disco escuro à parte e os aros acesos são pintura (`boca_a`), medida pela distância ao eixo. A boca vai no osso `mao`; sem isso, o validador acusa mão sem peça.
- **Rabo no meio do corpo**: tronco próprio, sem `par`. Espelhado, ele sai duplicado.
- **Risco verde do rosto (`risco_p`)**: a grossura é medida no espaço, sobre a pele. Medida só de frente, a tinta borra na lateral.
- **Olho feroz**: a moldura preta é pintada na pele e a pálpebra é da mesma cor. Fechado, vira uma fresta.
- **Bolha com brilho branco**: faça de peça solta (`FO`), não de pele fundida; na pele os brilhos somem.
- **Apontar um rabo de quatro ossos**: não tente no olho. Procure os giros por conta, com a direção do canhão, o lugar da boca e a distância até o corpo como medida.
- **Queda no visor**: o último instante do clipe volta ao começo. Fotografe 0,05 s antes.
- **Carinho**: sempre com `LIMPO=1`. 1025 com `SEM="rab|rabo|orelha"`; 1026 e 1027 com `SEM="mao|antebraco|asa|foguete|cauda|pe|canela|coxa"`; 1028 com `SEM="mao|prop|cauda|pe|canela|coxa"`.

### Família da Orvalatriz, 1021 a 1024 (aguardando avaliação)

![Família da Orvalatriz](tutorial/estilo_115_familia_orvalatriz.jpg)

- **Kit de orvalho**: `dex/orvalho.py` traz a gota pendurada, a gota deitada no pano, a perna de agulha, a tenda, o telhado de pagode, o fio de contas e a placa em folha. Cores, olho e a classe `Aranha` estão em `orvalho_vivo.py`.
- **Tenda por colunas (`Tenda`)**: diga os pontos de cada nervura, do alto à barra, da frente para trás. `em(c, v)` devolve o ponto e a direção do pano, para pousar gotas e nós.
- **Coluna que nasce no meio**: a `casca_` com `par` cola em a = 0 toda coluna cujo primeiro ponto está no meio. A `Tenda` afasta as outras 1,2; sem isso, o pano inteiro some.
- **Pagode (`telhado`)**: oito cantos, para haver canto na beira de frente, de lado e a 45 graus. Entre os cantos a beira recua e desce (`sag`). O forro escuro fica abaixo da beira, senão atravessa o telhado.
- **Quantas patas**: some as vistas. No Lamborvalho a frente mostra seis e o perfil quatro, então são oito, duas escondidas. A Pingulha tem cinco e a Orvalatriz oito.
- **Língua reta para a frente**: de frente ela vira um toco. Deixe cair até a altura do desenho de frente e curve só a ponta.
- **Olho que é quase todo íris (`cheia`)**: encolha a medida do jogo no lado e no alto. Olho amendoado: `caras_o`, que também sobe a pálpebra de baixo.
- **Pingente da barriga**: `ergue(m, ['gc'], .004, pes=(...))` dobra o que passaria dos pés; sem isso ele levantava a aranha até 11%.
- **`M.L` já existe** na `Maquina` (comprimento da perna): a língua usa `ln`.
- **Carinho**: sempre com `LIMPO=1`. 1021 com `SEM="li"`; 1022 e 1023 com `SEM="li|fio|vara|g|coxa|pe|copa"`; 1024 com `SEM="li|g|coxa|pe"`.

### Família do Tramburgo, 1017 a 1020 (aprovada)

![Família do Tramburgo](tutorial/estilo_114_familia_tramburgo.jpg)

- **Kit de truque**: `dex/truque.py` traz a capa de duas faces, as pétalas do laço, o cata-vento, o rabanete, a borla, o guizo e a boca da barriga. Cores, xadrez, olho e movimento estão em `truque_vivo.py`.
- **Capa (`casca_`)**: uma grade só, com a face de fora em `t.v < .5` e o avesso no resto. Deixe a queda em sino e a barra mais grossa que o pano; cone reto parece papelão.
- **Xadrez**: `xadrez(nu, nv, diag)`. Na capa em losango, a grade nasce no canto de cima, então o xadrez já sai em losangos.
- **Boca da barriga (`riso`)**: folha colada na barriga, com a metade de baixo presa no osso `labio`. A faixa escura do meio só cresce quando o lábio desce. Escavar a pele deixou a boca serrilhada.
- **Peça que some e volta (`fruta`)**: ela segue a mão, vai para dentro do corpo e volta quando a mão está perto, sem salto.
- **Braço de um lado só (`Braco`)**: diga aonde vai o punho, em medidas do desenho. Serve para o terceiro braço.
- **Pano com muitos ossos (`pesos`)**: cada ponto guarda os três ossos mais fortes.
- **Guizo na ponta da capa (`ergue`)**: sem isso ele passava dos pés e erguia o corpo do chão.
- **Peça que gira sem parar**: na espera, use um balanço. Uma volta incompleta dá um salto quando o clipe recomeça.
- **Olho único no meio (`olho_c`)**: grave com `grava_c`, como na Rolhama.
- **Carinho**: sempre com `LIMPO=1`. 1017 com `SEM="laco|olho"`; 1018 com `SEM="omb|cot|pul|rab|capa|fio|cauda|fundo"`; 1019 com `SEM="capa|aba|labio|barriga|braco|antebraco|mao"`; 1020 com `SEM="omb|cot|pul|rab|ded|capa|borla|aba|cauda|pa|labio|barriga|braco|antebraco|mao"`. No 1019 e no 1020 não há lugar para a mão com 2,2 e 3,5 m.

### Família do Viscoleque, 1013 a 1016 (aprovada)

![Família do Viscoleque](tutorial/estilo_113_familia_viscoleque.jpg)

- **Kit de goma**: `dex/goma.py` traz a língua, a poça, a tenda de goma sobre o chão, o pano em pregas, o leque, o laço macio e a bolha. Cores, olho e pesos estão em `goma_vivo.py`.
- **Pano macio**: poucas dobras (`fr` 4 ou 5), fundura baixa (`amp` 15 a 27), `dobra` até .30 e barra ondulada (`onda` 11 a 19). Com `amp` 46 e `dobra` .85, o pano virou painéis duros e colados.
- **Sombra do pano**: escuro em cima, claro na barra, e a linha entre os dois segue a dobra.
- **Olho branco com íris (`olho_b`)**: meça largura e altura na prancha. Olho bravo é largo e inclinado (`giro` 17 a 20, `brabo` perto de .6). Subir só o `brabo` deixa o olho alto e estreito. O cílio do canto vem do desenho de olho do jogo.
- **Peça em par fora do eixo** (leques, pano, fita): ponha tudo numa diagonal. A frente, o perfil e as costas batem ao mesmo tempo.
- **Leque que dobra**: cinco ossos no mesmo ponto, um por fatia (`reparte`). Para cobrir o rosto, gire o braço e desvire a folha (`ge` e `gd` em `LE`); sem isso, ela fica de quina.
- **Tenda sobre a cabeça**: a cúpula do pano precisa passar um pouco da cabeça. Encostada nela, aparecem riscos escuros nas costas.
- **Língua comprida**: confira em cada quadro qual é o ponto mais baixo; se for a língua, ela levanta o corpo.
- **Carinho**: 1013 com `SEM="li"`, 1014 com `SEM="li|haste|laco"`, 1015 com `SEM="queixo|braco|mao|laco|pinha|esp"` e 1016 com `SEM="queixo|mao|le|ld|fita|saia|rabo"`, sempre com `LIMPO=1`.

### Família da Salicraca, 1009 a 1012 (aprovada)

![Família da Salicraca](tutorial/estilo_112_familia_salicraca.jpg)

- **Kit de tartaruga**: `dex/mare.py` traz a cúpula do casco (`Concha`, com pontos em graus e altura), a treliça em relevo, a barra lisa ou de espuma, a crista, o tubo de sal com bocal e a nadadeira. Cores, olho e gestos estão em `mare_vivo.py`.
- **Tubos que mudam de lugar entre as vistas**: ponha a fileira na diagonal do casco. Ela bate com a frente, o perfil e as costas ao mesmo tempo. No 45° do lado oposto, os tubos ficam mais juntos.
- **Espuma em volta da fileira**: um cordão na frente e outro atrás (`crista_`). Um cordão só, no meio, some atrás dos tubos.
- **Nadadeira**: a grossura fica perto da largura. Lâmina fina some quando vista de frente.
- **Olho parado pintado** (apertado no Salim, fechado no Reciforte): desenhe em `pinta_` e use `SO` nas caras de olho fechado. O arco 6 tira a pálpebra do jogo do desenho; quando o olho abre, ele cobre a pintura.
- **`aperta` do olho**: valor menor que 1 aumenta o desenho do jogo. Se o olho sair recortado na beira, suba para 1.
- **Pressão da água**: `pulso(c=.05)` sobe cada tubo pelo próprio eixo. A base desce dentro do casco, para não abrir fresta.
- **Carinho**: 1009 com `SEM="coxa|pe|tub"` e os outros com `SEM="coxa|pef|pet|tub|rabo"`, sempre com `LIMPO=1`.

### Família do Fuligato, 1005 a 1008 (APROVADA)

![Família do Fuligato](tutorial/estilo_111_familia_fuligato.jpg)

- **Kit de fumaça**: `dex/fumaca.py` faz o rolo contínuo que engrossa e se enrola (`rolo`), o gancho que nasce da massa (`gancho`), a franja de gomos numa peça só (`franja`), a orelha de gato (`orelha`), as mechas da própria pele (`mechas`) e a sombrinha aberta (`sombrinha`) ou fechada (`fechada`). Cores, olho e gestos estão em `fumaca_vivo.py`.
- **Cabeça e cauda no mesmo rolo**: `reto=(Y1, Y2)` deixa os anéis deitados até Y1. Sem isso, a cabeça do Cisco entortava para acompanhar a curva da cauda.
- **Fumaça em massa**: anca e ganchos ficam numa pele separada (`fumo`), com fusão pequena (5). Com fusão grande, as voltas somem e vira um caroço.
- **Sombra por volta**: `voltas_` escurece a metade de baixo do rolo mais perto de cada pixel. A sombra pela normal deixava as costas parecendo um bloco.
- **Sombrinha com ossos**: `copa_ossos` cria o miolo, uma vareta por ponta e um pingo em cada uma. `Copa` abre, fecha e inclina, e o pano segue as duas varetas vizinhas. Para fechar por inteiro, `peso` acompanha o ângulo de cada vareta em relação ao cabo.
- **Pingos em pé**: `prumo` nos ossos `gota`, senão eles giram com a copa.
- **Franja que cobre os olhos**: ela gira em volta do centro da cabeça, não do topo, para a testa não furar.
- **Osso que desliza nos quadrúpedes**: `desliza_em` entra por último, porque a emenda dos gestos só entende giros. As garras do Sombrisco se recolhem assim.
- **Quem flutua**: o ponto mais baixo é sempre levado ao chão. Para subir, use `salto`; a classe `Fiapo` faz essa conversão.
- **Quadro no visor**: o tempo de cada ação é em segundos. O instante igual à duração volta ao começo; para ver o fim da queda, peça um pouco antes.
- **Carinho**: 1005 com `SEM="topete|cauda|franja|orelha"`, 1006 com `SEM="coxa|pe|pluma|guarda|fita|rabo"`, 1007 com `SEM="coxa|canela|pe_|mao|unhas|vara|copa|raio|gota|cauda|penacho"`, 1008 com `SEM="coxa|canela|pe_|mao|vara|copa|raio|gota|pluma|lobo|queixo"`; nos dois últimos, também `LIMPO=1`, que recusa um ponto embaixo dos pingos da sombrinha. O filtro casa pelo começo do nome: `pe` pega `pescoco`, use `pe_`.

### Família do Cacareco, 1001 a 1004 (APROVADA)

![Família do Cacareco](tutorial/estilo_110_familia_cacareco.jpg)

- **Kit de cofre**: `dex/cofre.py` faz a barra chanfrada (`viga`), a argola (`anel`), a pata de caranguejo numa peça só (`pata`), a chave (`chave_`), a chapa (`chapa`) e o buraco da fechadura (`buraco`). Cores, olho e gestos estão em `cofre_vivo.py`.
- **Buraco de fechadura é geometria**: pintado no centro de uma chapa em leque, ele sai serrilhado. `buraco` recorta a forma e fica nítido de perto.
- **Olho preto com íris amarela**: o jogo pinta a íris no olho inteiro. `olho_a` escurece a metade de cima e a pálpebra desce (`bravo` .85 no neutro). A amêndoa toda preta só aparece de longe.
- **Caranguejo**: a classe `Caranguejo` prende todas as patas no chão e traz espera, passo, dano, vitória e queda. `H` é a altura da barriga em metros.
- **Gesto que encosta em alguma coisa se mede**: calcule onde estão a ponta da garra, da chave e a moeda no quadro certo antes de gerar. No olho, a chave parecia longe da fechadura e a moeda sumia atrás da garra.
- **Carinho**: 1001 com `SEM="coxa|pe"`, 1002 com `SEM="coxa|pe|mao|chave|fecho"`, 1003 com `SEM="coxa|pe|mao|chave|alca|argola|tira|polegar"`, 1004 com `SEM="coxa|pe|mao|chave|pano|solta"`.

### Família da Ferruguelra, 997 a 1000 (APROVADA)

![Família da Ferruguelra](tutorial/estilo_109_familia_ferruguelra.jpg)

- **Kit de ferro**: `dex/ferro.py` faz o segmento de armadura (`gomo`, `gomos`), a porca com furos (`porca`), a garra, a lâmina (`espinho`) e o pano com furo de verdade entre duas nervuras (`pano`). As cores, o olho e os gestos estão em `ferro_vivo.py`.
- **Leque que fecha sem rasgar**: `reparte(m, A, centro, u, v, [(graus, osso), ...])`, depois de `A.monta`, divide o peso de cada ponto entre os dois raios vizinhos.
- **Pássaro de duas pernas**: a classe `Passaro` prende os pés no chão. Com peso 0 em `'@E'` e `'@D'`, ele paira.
- **Olho medido fora da cabeça**: se um dos cantos do olho passa da borda da peça, a direção sai errada e o olho vai parar de lado. Confira a linha `olho` que a geração escreve: o último número precisa ser bem maior que zero.
- **Tampa plana preta**: a tampa de uma peça fechada precisa de uma leve inclinação (12 no desenho), senão uma parte sai virada e aparece preta.
- **Armadura é gomo e sombra**: com poucos segmentos compridos, o corpo parecia de borracha. Mais gomos curtos, junta escura e a metade de baixo em vinho devolveram o ferro.
- **Gola vista de perfil**: as pontas da beira varrem para trás. Só com a medida da frente, elas caíam como gomos grossos.
- **Pé erguido em metros**: na classe `Maquina`, a altura do pé é em metros. Um valor de perna inteira estica a pata para cima do corpo.
- **Carinho**: 997 com `SEM="bico|coxa|pe"`, 998 com `SEM="asa|dobra|raio|coxa|canela|pe_"`, 999 com `SEM="fita|elitro|tronco|quadril|cauda"`, 1000 com `SEM="leque|gola"`.

### Família da Ceralume, 993 a 996 (aprovada)

![Família da Ceralume](tutorial/estilo_108_familia_ceralume.jpg)

- **Kit de cera**: `dex/cera.py` faz a mecha larga (`tufo`), a volta de mechas (`coroa`), a gota, a poça ondulada (`poca`), a chama, a lanterna e a asa de membrana. As cores e pinturas estão em `cera_vivo.py`.
- **Gesto de quadrúpede**: `Quatro(...).gesto(nome, quadros, (quadro, pose), ...)` mantém os pés plantados. `'@E'` e `'@D'` são os pés de trás, `'@bE'` e `'@bD'` os da frente, sempre com cinco números: lado, alto, frente, ponta e peso.
- **Lanterna pendurada**: `prumo(m, ossos)` a deixa na vertical, qualquer que seja a pose da asa ou da haste.
- **Peça que se levanta tem pele própria**: a orelha do Pavio, colada ao corpo, esticava como tábua ao cobrir a chama. Separada, dobra bem e ganha a linha de contorno do desenho. A haste da Candeia só se curva, então fica na pele da cabeça.
- **Franja só onde o desenho tem**: com mechas em volta de todo o corpo, a Candeia parecia uma ovelha. Gola no peito, duas mechas na anca e o flanco liso devolveram o cervo.
- **Queda de quadrúpede**: dobre as patas até o corpo baixar e levante a cauda comprida, senão ela atravessa o chão.
- **Carinho**: 993 com `SEM="pavio|chama|chamap|orelhap"`, 994 com `SEM="haste1|haste2|haste3|lant|pinga"`, 995 com `SEM="fitaa1|fitaa2|fitab1|fitab2|asa|punho|asap|pinga"`, 996 com `SEM="asa|punho|asap|leque|lant"`.

### Família da Rolhama, 989 a 992 (aprovada)

![Família da Rolhama](tutorial/estilo_107_familia_rolhama.jpg)

- **Kit de metal**: `dex/campanula.py` faz a peça torneada (`torno`), o aro com rebites (`aro_`), a mangueira (`mangueira`), a chapa de fechadura (`chapa`) e a perna de pistão (`pistao`). Os rebites são pintados no lugar guardado por `rebites`; só os da silhueta da Trincola têm relevo. O nome `sino.py` já era de outro mon.
- **Osso que desliza**: numa pose, `'~osso': (x, y, z)` desloca o osso em metros. `lowpoly.py` só grava isso para quem usa; os outros mons saem iguais, byte a byte (provado no 986).
- **Perna de pistão**: `Maquina`, em `campanula_vivo.py`, planta o pé, aponta o quadril para ele e reparte entre os segmentos o que falta ou sobra. `'pos'` com y negativo encolhe as pernas; `'@pé': (lado, alto, frente, ponta, peso)` move um pé. A bota segue a perna e só a sapata fica reta: por isso são ossos separados.
- **Um olho só**: o jogo desenha o rosto em |x|, e um olho no meio sai espelhado, com dois brilhos. `globo` e `grava_c` gravam os pontos do olho 1,2 m ao lado, e a matriz do osso `olho` os traz de volta. Em cena nada sai do lugar.
- **Pupila em fenda**: `fenda_=(.92, .62)` encolhe os eixos da medida do olho; a pupila fica mais alta que larga, e o brilho estica junto.
- **Cúpula que abre**: a saia dela desce por dentro do aro, e um fundo escuro fecha o interior.
- **Sem olho na arte**: a Trincola só tem o buraco da chave. Ele faz o papel de olho e fecha com uma tampinha dourada.
- **Carinho**: 989 com `SEM="haste|tampa|argola"`, 990 com `SEM="argola|coxa|canela|bota|pe"`, 991 com `SEM="haste|pinga|bico|pino|tanque|coxa|canela|bota|pe"`, 992 com `SEM="haste|pinga|sino|laco|pino|coxa|canela|bota|pe"`.

### Família da Cotobola, 985 a 988 (aprovado)

![Família da Cotobola](tutorial/estilo_106_familia_cotobola.jpg)

- **Kit comum**: `dex/novelo.py` faz a nuvem de algodão numa casca só (`nuvem`), o carretel (`carretel`, `disco`), a faixa de lã que passa por três pontos da bola (`tres`), o andar de pelo inclinado (`pelo`), a mecha de duas pontas vivas (`mec`) e a fita (`fita`). `novelo_vivo.py` guarda cores, a sombra gomo a gomo (`nuvem_`), a cor mecha a mecha (`pelo_`), o olho ciano (`fenda`) e o giro no próprio eixo (`eixo_`).
- **Nuvem**: os gomos do rosto ficam em peças separadas, à frente da massa; é o contorno entre elas que desenha a cara. Gomo pequeno demais atrás abre vale fundo, e o contorno vira mancha preta.
- **Pelo comprido**: cada andar é uma volta inteira, e o ângulo vai virando da nuca (para trás) à garupa (para o chão). O corpo de dentro precisa ser bem menor, senão aparece no lugar das mechas.
- **Peça assimétrica**: se nenhuma peça for espelhada, a conferência da malha para. O fio do Fiapo é espelhado por isso.
- **Fio no chão**: `firma` desfaz o giro do corpo, e o ponto em volta do qual a nuvem rola foi escolhido para ela tocar o piso nos dois jeitos.
- **Carretéis da Cotobola**: são quatro. O giro parte de um ponto dentro do tronco, para os dos flancos abrirem na barreira e virem à frente no abraço.
- **Carinho**: 985 com `SEM="tufos|aro|eixo"`, 986 com `SEM="fita|carr|ficha"`, 987 com `SEM="fita|carr|no|rabo|orelha"`, 988 com `SEM="carr|roda|rabo"`.

### Família da Sebarraia, 981 a 984 (aprovada)

![Família da Sebarraia](tutorial/estilo_105_familia_sebarraia.jpg)

- **Kit comum**: `dex/manta.py` faz o corpo e a cauda numa volta só (`tronco`), o fio que engorda e termina em gota (`fio`), a asa em lâmina com beira recortada (`asa`), a faceta (`leque`) e o focinho em losango (`losango`). `manta_vivo.py` guarda cores, o olho branco sem pupila (`olho`) e os gestos (`gesto`).
- **Clipes natural e reacao**: `gesto(m, nome, quadros, (quadro, pose), ...)`. A pose se soma à espera, e o começo e o fim encostam nela depois das molas; sem isso a cauda dava um tranco de até 18% da altura na volta. `confere` cobra os nove clipes de 981 em diante.
- **Quem encosta no piso é o ponto mais baixo**: um fio que sobe ou desce muito leva o corpo junto. Se o corpo pular no gesto, diminua o balanço do fio mais comprido.
- **Fio preso nas duas pontas**: dê ao último trecho o osso da asa onde ele termina (`('quadril', 'fitad', 'asa')`), senão ele solta quando a asa bate.
- **Corpo e cauda na mesma peça**: cortar em duas deixa um risco de contorno na emenda.
- **Asa que some no 45°**: se o plano dela fica a 45°, a vista a corta de quina. Ajuda inclinar menos e deixar as pontas mais para trás.
- **Olho perdido na prancha**: a prancha 3D da Marisma não mostra olho; o desenho original tem uma fenda branca, e foi ela que valeu.
- **Carinho**: 981 com `SEM="fita"`, 982 com `SEM="fita|ponta|asa"`, 983 com `SEM="fita|ponta"`, 984 com `SEM="fita|ponta|leme"`.

### Família dos bois-celeiro, 977 a 980 (aprovada)

![Família dos bois-celeiro](tutorial/estilo_104_familia_bois_celeiro.jpg)

- **Kit comum**: `dex/palha.py` faz a volta de palha em pontas (`saiote`), o telhado em andares (`telhado`), a aba sobre os olhos (`aba`), o cesto e os arcos (`cesto`, `vime`), a borla (`pendao`) e o chifre em lâmina (`lamina`); `palha_vivo.py` guarda cores, golpes e o olho branco.
- **Palha é volta inteira, não mecha solta**: mechas separadas viraram folhas coladas. Um anel com a beira em pontas lê como pelo, e a sombra em bicos na raiz de cada volta separa as camadas.
- **Chifre em lâmina**: dê a beira de dentro e a de fora em cada altura; o corte em losango faz a quina, e duas cores mais um filete claro mostram as faces.
- **Olho com branco**: `olhar` (em `palha_vivo.py`) faz a folha da cor da pele e deixa o jogo desenhar branco, íris e pálpebra. `cai` endireita a inclinação da pálpebra.
- **Um olho só sob a franja**: `um=True` põe a folha só do lado esquerdo. Ela não pode cruzar o meio do rosto, porque o jogo espelha o desenho e aparece um segundo olho.
- **Boca escavada**: nenhuma volta de barba pode nascer dentro dela; comece a barba abaixo do lábio.
- **Carga que é o corpo**: o celeiro precisa aparecer inteiro. As pernas de trás começam abaixo do meio do cesto; se subirem até o telhado, tapam a massa do bicho.
- **Volta larga na textura**: a peça mais larga define a nitidez de todas. Corte a volta em dois panos.
- **Carinho**: 977 com `SEM="tufo"`, 978 com `SEM="laco|rabo"`, 979 com `SEM="pingo|fitinha|rabo"`, 980 com `SEM="pingo|rabo"`.

### Família do Mofofo, 973 a 976 (aprovado)

![Família do Mofofo](tutorial/estilo_103_familia_mofofo.jpg)

- **Kit comum**: `dex/bolor.py` faz o cogumelo que derrete (`cogu`), a gota (`pingo`), a mecha macia (`pena`) e a volta de mechas (`camada`); `bolor_vivo.py` guarda as cores, o rasgo creme sobre verde (`rasgo`) e o olho amarelo.
- **Manto de mechas**: poucas e largas. Com muitas mechas finas o volume virou palha; com metade delas e o dobro da largura, virou manto. A mecha abre em S e cai em gancho (`abre` e `desce`).
- **Cogumelo visto de frente**: inclinar a copa para trás (`up` com z negativo) mostra o forro lima, como no desenho.
- **Rosto debaixo de aba**: a frente da aba sobe (`sobe`) e, no golpe e na queda, o tronco inclina pouco e a cabeça compensa para trás. Senão o chapéu tapa o rosto.
- **Carinho em figura de pé**: a mão nunca vai no tronco. O osso com nome começado em `manto` (manga larga, cogumelo da frente) é o que dá lugar para ela nos tamanhos grandes. Para repetir: 973 com `SEM="pingo"`, 974 com `SEM="cogu|cauda|petala|folha|roda"`, 975 com `SEM="cogu|roda|asa"`, 976 com `SEM="cogua"`.

### Família do Pingo: Pingo, Nozinho, Vazante e Nódechorume (aprovado)

![Família do Pingo](tutorial/estilo_102_familia_pingo.jpg)

- **Kit da família**: `dex/chorume.py` faz corda (aberta ou fechada, sem emenda), conta, borla em gomos, anel de canhão com fundo escuro, garra e remendo de um lado só; `chorume_vivo.py` pinta, põe o olho e tem o golpe `disparo` (recolhe, aponta, leva o coice).
- **Capuz com rosto fundo**: a abertura é uma cunha que cresce para a frente (gomo `cava`, com `frente=(0, 1, 0)`), entre a viseira e o queixo do capuz. Cortar com uma bola deixa a viseira com cara de bico de pato.
- **Rosto preto**: o jogo desenha o olho fechado com traço escuro, que some. Feliz, dormindo e piscadinha viram fresta acesa.
- **O rosto tem de aparecer no perfil**: a beira de corda recua nos lados e avança no alto e embaixo.
- **Canhão oco**: o braço termina antes do fundo (`ponta=.2`), e a boca não pode encostar na barriga.
- **Ponta de capuz de um lado só** nasce cortada no eixo: a cúpula do capuz precisa cobrir o corte.

### Dobrespério, refeito pelo volume cinza (aprovado)

![Dobrespério refeito](tutorial/estilo_101_dobresperio.jpg)

- **Manga de morcego:** `foice` em `dex/dobresperio_corpo.py` liga uma borda de fora lisa a uma borda de dentro em recortes. Leque de nervuras retas vira folha seca. Um segundo pano por cima dá o gancho de fora.
- **Braços diferentes de cada lado:** `A.um.update(bracoE=1, bracoD=-1)` faz a pele de um lado só. Modele sempre com `a > 0`; o motor espelha.
- **Barba:** penas soltas em camadas, da mais comprida para a mais curta. Volumes fundidos parecem derretidos.
- **Saia de sino:** cone que abre de uma cintura fina, inclinado 21 graus. Perfil arredondado vira cúpula.
- **Ataque:** a saia badala para a frente e mostra a boca do sino; o badalo vai atrasado.

### Umbrasol, Brasalvor e Dobrespério, do zero (a refazer: perderam imponência, detalhes duros)

![Umbrasol, Brasalvor e Dobrespério](tutorial/estilo_98_umbrasol_brasalvor_dobresperio.jpg)

- **`lorde.py` guarda as peças comuns:** `corda_` (trança de duas cores), `argola`, `dedos` (garra em dois tons), `gema_` (losango lapidado), `pingente` e `rosa`.
- **Quatro braços:** `braco` segue a animação pronta; `braco2` só balança, e o ataque move os dois pares juntos. As mãozinhas do sol ficam presas ao tronco.
- **Chifre em espiral:** plano a 45° entre a frente e o lado, para a espiral aparecer nas duas vistas. O miolo leva uma bola de brasa, senão sobra um furo.
- **Boca do sino:** incline a beira cerca de 23°. Com 16°, a câmera do alto esconde o lado de dentro.
- **Queda de quem usa saia:** tombar de costas mostra só o fundo do sino. Deixe a saia em pé e inclinada, com o tronco curvado.
- **Olho todo aceso:** `pupila=.10` em todas as caras, porque "animado" e "triste" trazem pupila própria.
- **Triângulos:** argolas com n=5 e v=1, dedos com n=5. As cordas e os aros são o que mais pesa.

### Plim, Sondim, Batísca e Quebramar, do zero (aprovado)

![Plim, Sondim, Batísca e Quebramar](tutorial/estilo_97_plim_sondim_batisca_quebramar.jpg)

- **`sino.py` guarda a linha dos sinos:** `Sino` (casca aberta por baixo, escama de onda e badalo), `aro` e `trama` (corda torcida), `borla`, `perola`, `martelo` (cabeça em martelo com a máscara), `olhao`, `dentada` e `cede` (queda de joelho com os braços abertos).
- **`assenta`:** encosta o olho na curva da pele. Sem isso, o olho em bola numa ponta fica como um pires, com anel preto riscado de lado.
- **Máscara do martelo:** só o meio da barra desce até o focinho (graus 19 no meio, 11 logo ao lado). Se tudo descer, os olhinhos laranja e a boca somem de frente.
- **Eixo do queixo:** distância até a boca perto de duas vezes a altura dela. Longe demais, o queixo cai e abre um vão.
- **Bola centrada no corpo:** a textura é espelhada ao meio, então brilho de lado se perde. Ponha no centro.
- **Espuma:** rolo fino por baixo e bolhas de tamanhos variados, cada uma com um caracol. Só o rolo vira tábua; só bolas iguais viram colar de pérolas.
- **Sinos pendurados:** `nivela` deixa o sino em pé seja qual for o braço. Na queda, abra os braços, senão o sino toca o chão antes do corpo.
- **Carinho:** Plim `SEM="fita|cauda|asa"`, Sondim `SEM="laco|fita|sino"`, Batísca `SEM="laco|fita|sino|manga|lamina"`, Quebramar `SEM="guizo|fita|laco|manga"`.
- **Página de fotos:** ela guarda o modelo já aberto. Recarregue depois de gerar, senão a foto mostra a versão antiga.

### Vortelo, Vortentáculo e Vortim, do zero (aprovado)

![Vortelo, Vortentáculo e Vortim](tutorial/estilo_96_vortelo_vortentaculo_vortim.jpg)

- **`polvo.py` guarda a linha dos polvos:** `Tenta` (braço em par de três ossos), `onda` (onda creme e avesso laranja), `selo`, `argola`, `rabicho` (corda com nadadeira), `no_redondo` e `anima_polvo`, com as seis animações para oito braços.
- **`Bola` e `aneis`:** cabeça de volta inteira, para desenho de um lado só. A pele sai em fatias; por isso `grava` leva `tudo=True`. O ponto do olho vem de `B.plano`.
- **`Face`:** boca do `Riso` em cima de uma `Bola`. O osso `queixo` precisa ficar uns 50 pontos atrás da boca; perto demais, a tampa quase não sai do lugar.
- **Lado roxo do braço (`olha`):** para a frente nos braços que descem, para cima nos que saem de lado. Assim a onda aparece de frente e as costas ficam roxas.
- **Chapéu do adulto:** anéis em lente (`lente`), com bicos dos lados. Para encolher um anel use `fora`, que gira em torno do meio; multiplicar o X da ficha joga a aba para a frente.
- **Barra em pontas no rosto:** comece a chapa dentro da pele e deixe só a ponta sair, senão a beira de cima vira um risco na bochecha.

### Vesperálito, Vespim e Virarraiz, do zero (aprovado)

![Vesperálito, Vespim e Virarraiz](tutorial/estilo_95_vesperalito_virarraiz.jpg)

- **Queixada do `Cranio`:** a grossura vem do terceiro número da massa (quanto desce). Se a massa mal passa do lábio, a mandíbula sai como uma lâmina solta. Com queixada funda, `t.u < .29` já não separa dentro de fora: use `larg_` (largura do crânio em cada altura), como em `424_virarraiz_vivo.py`.
- **Perna grossa como tronco:** `perna(..., meia=.20)` alarga a dobra do joelho. Com os 3 cm de fábrica a pele se fecha num vinco preto.
- **Pano com desenho de um lado só (pipa):** duas peles `couro`, frente e verso, com a mesma pintura em `t.x` com sinal, `par=False, livre=True`.
- **Bebê-bola (Vespim):** rosto, abrigo e saco na mesma pele, com pesos cabeça, tronco e quadril pelo X. O ponto do olho sai da fórmula da bola, porque `rv.pousa` não lê peça de `couro`.
- **Portal de duas pernas (Virarraiz):** `anima_bipede` com `cenas={'queda': ...}` para o arco ceder com os pés plantados; ajoelhar quebraria os troncos.

### Velim, Ventapulo e Vespardo, do zero (aprovado)

![Velim, Ventapulo e Vespardo](tutorial/estilo_94_velim_vespardo.jpg)

- **`couro` de volta inteira em gomos:** um casulo numa carta só demora minutos para pintar. Cortar a grade em fatias de 4 colunas (`G[:, i:i + 5]`) gera em 30 s, com a mesma pintura.
- **Peça do meio sem costura (capuz, carapaça):** grade única de um lado ao outro, com ângulo de `-g` a `g` e `par=False`. Metade espelhada deixa um traço preto na linha do meio.
- **Boca do `Riso` perto do queixo:** a tampa segue a pele. Se a boca encosta na borda de baixo do crânio, a tampa dobra e amassa. Desça o crânio (terceiro número da massa) até sobrar queixo.
- **Gorro-pipa (Ventapulo):** quatro cantos ligados por lados arqueados e levados até a ponta por uma curva; a faixa creme fica no `t.u` do canto da frente.
- **Carapaça-tenda (Vespardo):** arcos do espinhaço até a beira, bambu em `M.fio` sobre os mesmos pontos e forro escuro por dentro.

### Borealvo bebê, Borealvo criança e Velaruta, do zero (aprovado)

![Borealvo bebê, Borealvo criança e Velaruta](tutorial/estilo_93_borealvo_velaruta.jpg)

- **Pintura de um lado só:** tubo e `molde` espelham a textura. Faixa atravessada no peito ou espiral no pescoço pede `couro` com a volta inteira e `m.pecas[-1].update(par=False, livre=True)`.
- **Faixa torta na testa:** a cabeça fica espelhada e a faixa é uma `chapa` por cima, com muitas linhas e a folga medida do centro da cabeça para fora. Folga só para a frente afunda no alto.
- **Corpo de pedra lapidada (Borealvo bebê):** frente, costas, largura e linha da moldura em tabelas com `np.interp`, sem `suave`, para as quinas ficarem.
- **Gola alta:** duas peles (`couro`), uma por fora e outra por dentro com a volta dos triângulos invertida, e um fio dourado na beira.
- **Ombreira em arco (Velaruta):** grade em volta da perna com a beira de cima e a de baixo em curva; anel reto parece cinto.
- **Orelha caída lisa parece chifre:** deixe quinas na dobra e mostre o forro na beira de baixo.
- **`disco` é aberto atrás:** ponha uma `elip` achatada fechando as costas da orelha.

### Torvargo criança, Torvargo jovem e Umbrauivo, do zero (aprovado)

![Torvargo criança, Torvargo jovem e Umbrauivo](tutorial/estilo_92_torvargo_umbrauivo.jpg)

- **Manto que vai da testa ao rabo (Torvargo criança):** um `couro` só, com quatro linhas por fatia (crista, quina, quina, beira) e a volta por dentro. O peso passa de `cabeca` para `tronco` e `quadril`, então não abre fenda quando a cabeça baixa. Sem `suave`, as quinas ficam de papel dobrado.
- **Placas no peito (Torvargo jovem):** `rente_` dá a frente do tronco; a placa precisa de pelo menos 3 pontos de folga até a beira, senão sai rasgada.
- **Coxa sem degrau no bípede:** a primeira fatia da perna é estreita e fica dentro do quadril.
- **Família pronta antes:** o Umbrauivo (411) parte do Lunarrufo (326): mesmas luas, orelha dobrada, vela e vareta. Veja se a linha já tem alguém feito antes de começar.
- **Desenho que cruza corpo e coxa (lua):** pinte nas duas peles com a mesma conta.
- **Peito branco:** mechas estreitas parecem dentes; use poucas e largas.

### Torronco Bastão, Torvargo e Torvargo bebê, do zero (aprovado)

![Torronco Bastão, Torvargo e Torvargo bebê](tutorial/estilo_91_torronco_torvargo.jpg)

- **Rosto dentro de juba (Torronco):** a juba da cabeça começa atrás dos chifres e só avança abaixo do queixo. Se a frente dela passar do meio da cabeça, engole chifre e moldura. Creme sobre creme: um tom mais escuro só na juba.
- **Arma presa nas costas:** osso próprio (`bastao`) com base na nuca; `vira(de, para)` dá o giro para erguer e para bater. Desvie para um lado, senão atravessa a cabeça.
- **Peito em bico:** pinte o corpo por baixo na mesma cor da placa, senão a beira afunda e some.
- **Concha de um ombro só (Torvargo):** duas `vela` com a mesma crista, uma para a frente e outra para trás, com `barriga` alta (20) atrás para passar por fora do ombro.
- **Queda de barriga com mão grande:** a soma de `braco`, `antebraco` e `mao` tem de dar zero, senão a sola fica virada para cima.
- **Focinho chato com narina pintada:** use uma `chapa` por cima, com várias linhas. O fim do `molde` entorta o desenho.

### Ossirrex, Paleórix e Bastião, do zero (aprovado)

![Ossirrex, Paleórix e Bastião](tutorial/estilo_82_ossirrex_paleorix_bastiao.jpg)

- **Tiranossauro de ossos:** parta do Ossirrex (353). `vert` faz a vértebra em carretel, `espinho` a lâmina de cima, e as costelas são argolas inteiras de `M.fio` por fora de um tubo só, a membrana.
- **Bípede de corpo deitado:** a queda, o andar e o ataque prontos foram feitos para tronco em pé. Troque por `cenas` próprias (`giro`, `tomba`, `anda`).
- **Tubo que torce no meio da curva:** passe `corte` a `m.tubo` (o `cano_` já passa). Sem ele, o lado do anel muda de sinal quando a direção cruza o eixo, e a peça fica com cintura.
- **Braços diferentes (Paleórix):** ossos em par, peças soltas em `_E` e `_D`. O golpe `garra` bate com o braço D; a queixada fóssil abre num osso próprio (`garra`).
- **Couraça de pangolim (Bastião):** `cas(X, g, h)` dá o ponto da cúpula e `fila` estende as escamas de trás para a frente. Quatro ou cinco escamas grandes por fileira; seis estreitas viram listras.
- **Recorte de frente:** as escamas da cúpula somem de frente. Três lâminas em ponta no ombro devolvem a silhueta da arte.
