# Soulmonsters Skills Animation Study

[Baixar o estudo ilustrado em Word](Pardalia-Opus.docx)

## A terceira skill em área

### Direção de animação para o Opus · Piloto 01 · Pardália

A terceira skill de cada Soulmonster deve mudar a maneira como ele ocupa o campo. Na Pardália, o jogador acompanha uma caçadora que cerca a presa tão rápido que parece estar em vários lugares. O golpe termina quando uma única pata dianteira interrompe toda essa velocidade sobre o inimigo. O círculo inteiro responde ao contato.

O teste mais importante é desligar os efeitos. Ainda devemos reconhecer a direção do olhar, a troca de apoio, o instante em que ela escolhe a presa e o peso da aterrissagem. Se o efeito de velocidade fizer todo o trabalho, a coreografia precisa de outra passagem.

### O que faltou na versão anterior

Em docs/pilotos-tecnicas.mjs, encenar desloca Pardália em um salto curto para a frente e traz as duas mãos à frente quase juntas. O movimento termina perto da origem. Sem chão de referência, borda ou alvo físico, a pose pouco revela sobre alcance e intenção. Ampliar esse salto manteria o mesmo problema.

| Técnica da linha | Leitura corporal desejada |
|---|---|
| 1 · Garra de Folha | Corte curto. Um ombro avança, a outra pata sustenta o peito. A cabeça acompanha a saída da garra. |
| 2 · Cauda de vinha | O quadril arma a víbora. A onda percorre a cauda até a ponta e o tronco compensa a tração. |
| 3 · Juramento das duas presas | O corpo inteiro percorre a arena. Duas rotações com apoios diferentes desembocam em um único golpe pesado. |

### Escopo da aprovação

Começar pela terceira técnica em um visor separado. Conservar os ataques básicos aprovados e o comparativo anterior. A meta é chegar às três técnicas dos 363 modelos, com 1.089 combinações de modelo e slot. Formas que compartilham um modelo ainda precisam de revisão de comportamento.

Pardália é a segunda forma de Linfolha → Pardália → Najaryx → Elyndra. A progressão atual libera a terceira técnica em Najaryx. Exibir Pardália com a técnica 3 no estúdio para validar a direção. Qualquer mudança de desbloqueio depende de uma decisão de design.

## 01   O percurso da caçadora

Vista superior. O centro O é o alvo no início do ensaio. O eixo longitudinal aponta do atacante para o alvo. Cada coordenada é uma fração do raio R de 7 m. O desenho mostra a trajetória do corpo até C e a aproximação da pata até O.

![Trajetória da Pardália na arena](trajetoria.png)

Percurso visto de cima — S → A → B → C → O. As coordenadas estão abaixo da tabela.

| Quadros a 60 fps | Ação e leitura da silhueta |
|---|---|
| 00–09 · Mirar | Em S, o peito desce entre os ombros. A garupa permanece alta. A víbora mira O antes da cabeça. |
| 10–22 · Disparar | Dois impulsos rasantes até A. A pata externa freia a curva. Os posteriores passam sob a bacia e empurram o solo. |
| 23–42 · Cruzar | De A a B, cambalhota frontal sobre a diagonal. Recolher patas, enrolar coluna, abrir antes do toque. A sombra cruza a zona de ameaça. |
| 43–49 · Virar | Em B, dianteiras recebem em sequência. A bacia passa de lado. Os posteriores carregam a saída enquanto o olhar já procura C. |
| 50–62 · Desviar | Até C, giro lateral compacto. A cauda fica por fora. Desenrolar primeiro a cabeça e depois estender as patas para o apoio. |
| 63–71 · Caçar | Em C, fincar, comprimir e saltar para O. A direita arma acima do focinho. A esquerda se abre para equilibrar. |
| 72–78 · Cravar | Aos 1.200 ms, a direita toca. Segurar a leitura por dois quadros. A esquerda busca o chão ao lado. O peito cede, depois a bacia. |
| 79–96 · Sair | A víbora completa o arco. Retirar a pata, dar um passo lateral e recuperar a guarda olhando a presa. |

S (0, −0,78) · A (−0,84, −0,18) · B (+0,62, +0,61) · C (+0,78, −0,36) · O (0, 0). A borda é chão de impulso. Nenhuma parede invisível sustenta as voltas.

## 02   Como manter o corpo inteiro vivo

### Construir a pose a partir do apoio

O arquivo public/3d/leapardx.glb tem 27 ossos. Usar quadril → tronco → cabeca como linha de ação. O quadril inicia o impulso. O tórax atravessa a curva um pouco depois. A cabeça antecipa o próximo apoio quando o pescoço permite. Na parte fechada da cambalhota, soltar a mira e retomá-la na abertura. Isso evita torcer o pescoço para olhar através do próprio corpo.

| Cadeia do modelo | Trabalho durante o golpe |
|---|---|
| braco → antebraco → mao, E e D | Ombro, cotovelo e pata dianteira. Marcar a almofada em coordenadas locais de mao. Conduzir o alcance pelo peito. |
| coxa → canela → pe, E e D | Projetar a garupa na largada, absorver a virada e estender até o último contato dos dedos. |
| vibora1 → vibora4 | A base segue a bacia. A ponta mantém intenção própria. Atrasar a resposta ao giro ao longo da cadeia e proteger o corredor das pernas. |
| queixo, orelhas, broto, juba, laco e babado | Preservar o encaixe facial. Orelhas baixam no disparo. Acessórios assentam depois do corpo, com amplitude limitada. |

### IK e FK em momentos diferentes

FK é a animação pelas rotações das articulações. Usá-la para desenhar a silhueta no ar, o arco da pata e o enrolamento da coluna. IK resolve as articulações a partir de um contato desejado. Ativá-la por membro durante apoio ou golpe. Cada pata precisa de seu próprio intervalo, peso e alvo.

O rig não possui escápula independente. Representar o deslizamento escapular com rotação do tronco e do braço, usando um marcador virtual para medir o ombro. Manter a origem do braço presa à pose de referência. Se faltar alcance, aproximar o corpo antes de tentar estender o membro.

### Ritmo e personalidade

A primeira volta é longa e exibe a barriga durante a inversão. A segunda é curta, lateral e assimétrica. O jogador deve distinguir as duas em silhueta. Se a segunda volta completa esconder os apoios em velocidade normal, testar meia rotação lateral com pouso oblíquo ou alongar o trecho no estúdio. Evitar acelerar todos os ossos juntos.

## 03   Resolver contatos sem deslizamento

### Ordem de avaliação por quadro

1. Amostrar o tempo absoluto da ação. Construir a trajetória da raiz em espaço de mundo. Aplicar a pose FK local sobre a referência original a cada avaliação. Evitar acumular correções do quadro anterior.
2. Projetar os apoios no terreno por raio, guardar ponto, normal e direção dos dedos. No início do apoio, congelar a almofada no mundo. Em plataforma móvel, gravar no espaço da plataforma. Reamostrar o chão apenas para o próximo passo.
3. Corrigir altura e inclinação de quadril e peito pelo conjunto de apoios. Resolver primeiro a pata que recebe o peso. Antes de resolver cada cadeia, atualizar as matrizes dos pais. Evitar que o último ajuste do tronco desfaça um contato anterior.
4. Misturar FK e IK por curvas suaves. Começar com dois quadros de entrada antes do toque, peso 1 no trecho plantado e liberação gradual na saída. Deixar o calcanhar girar ao redor dos dedos na impulsão. No ar, peso zero.
5. Resolver cauda, cabeça e acessórios. Verificar colisões, orientação das patas e planos de dobra. Exportar o mesmo esqueleto resolvido para palitos e malha.

### Solução analítica de dois segmentos

Para ombro S, alvo articular T e comprimentos a e b medidos na referência, descontar do contato o deslocamento da almofada já rotacionado. Usar d = limitar(‖T − S‖, |a − b| + ε, a + b − ε). Se a distância for quase zero, recuperar a última direção válida.

Seja u a direção unitária de S até T. Projetar o vetor guia do cotovelo ou joelho no plano perpendicular a u e normalizar para obter v. Calcular x = (a² − b² + d²) / (2d). A articulação intermediária fica em S + xu + √máx(0, a² − x²) v.

Usar a dobra da pose de referência no espaço do tronco como guia. Na singularidade, preservar o plano anterior e evitar inversão de lado. Converter rotações mundiais para o espaço do pai e limitar a torção local. Preservar comprimentos e escala. O limite matemático protege o cálculo. O erro restante precisa ser registrado e corrigido no apoio ou na trajetória.

### Contato final

Fixar um marcador na superfície da cápsula do alvo. O centro O orienta a investida. A raiz para antes da cápsula, à distância de alcance da pata. Para alvos altos, atingir a lateral acessível. Se o alvo sair, terminar no solo dentro da área validada. Nunca esticar o braço para persegui-lo.

## 04   Trajetória, câmera e efeitos

### Separar o deslocamento da pose

Usar +Y para cima e +Z como frente local. Construir a base horizontal do golpe com a direção até o centro e a perpendicular à direita. Converter os pontos da planta para metros nessa base. S é a entrada do ensaio. Se o lançador estiver a 11 m, há 5,54 m até S. Mostrar a aproximação ou adaptar o primeiro trecho à posição real. Para início muito próximo, abrir em curva para A.

Traçar curvas cúbicas com tangentes contidas no disco e parametrizar por distância percorrida. Distribuir a velocidade por trecho. Frear antes do apoio e acelerar depois da extensão dos posteriores. A diagonal A–B mede cerca de 11,6 m em um terço de segundo. É um disparo sobrenatural. Manter a aceleração legível pelos contatos e pela posição da sombra.

### Duas voltas que não desaparecem na interpolação

Separar a orientação da trajetória de um pivô de giro próximo ao centro de massa. Na primeira volta, girar ao redor do eixo transversal local. Na segunda, ao redor da direção do voo. Registrar o ângulo contínuo com amostras em 0°, 90°, 180°, 270° e 360°. Uma interpolação direta entre a primeira e a última orientação pode eliminar a volta inteira.

Usar um arco vertical que conecte as alturas reais dos apoios. Para o tempo local u entre 0 e 1, somar 4hu(1 − u) à altura interpolada. Ajustar h pela folga necessária para cabeça, orelhas e cauda na inversão. Validar por varredura de cápsulas. Quando houver obstáculo, espelhar o percurso ou compactar os saltos, conservando o raio de dano.

### O que o jogador precisa enxergar

| Momento | Imagem e som propostos |
|---|---|
| Mira e largada | Aro baixo de folhas e tinta verde. A víbora deixa um traço rosa fino. Um arranhar de terra marca a arrancada. |
| Bordas | Pequenos leques de poeira tangentes ao impulso. Ecos curtos só atrás da silhueta. Pausa no som do vento antes da queda. |
| Impacto | Clarão branco sob a pata. Nervuras se espalham pelo disco em uma única onda. Som grave curto com estalo de folha. |

Manter a câmera de jogo estável. No visor, oferecer vista superior, lateral e três quartos, alvo com volume, chão quadriculado e sombra projetada. Em câmera lenta, manter a mesma amostragem temporal dos efeitos e dos ossos.

## 05   O contrato com o combate

### O que existe no MMO

Em shared/data.js, SKILL[2] usa alcance de 11 m, raio de 7 m centrado no inimigo, custo de 28 e recarga de 16 s. A base é 3,4×. A descrição da linha prevê bônus de 40% contra alvos abaixo de 35% de vida. Preservar a fórmula existente e suas modificações por progressão.

Em server/world.js, skill emite o evento de efeito e resolve os acertos em área imediatamente para esta linha. Os temporizadores atuais são 450 ms de castAt, 800 ms de stay e 900 ms de atkAt. O contato proposto aos 1.200 ms ocorre depois dessas três janelas. Uma animação de 1.600 ms sobreposta ao sistema atual pode continuar enquanto outra ação já começou.

### Escolha a validar antes de integrar

| Caminho | Consequência para o jogador |
|---|---|
| Piloto recomendado | Simular no estúdio um único acerto aos 1.200 ms. Todos os alvos válidos no disco reagem juntos. Mostrar o instante com um marcador de tempo. |
| Compatibilidade imediata | A abertura do círculo causa o dano atual. A pata final fecha o efeito visual. Há perda de coincidência entre impacto e dano. |
| Integração com impacto tardio | O servidor agenda e resolve o golpe uma vez. A equipe precisa aprovar nova janela de reação, interrupção e encadeamento. |

### Se o impacto tardio for aprovado

O servidor valida alvo, alcance, recursos e recarga. Publica castId, atacante, técnica, startAt, impactAt, centro, raio, orientação e variante. Fixar o centro ao lançar e recalcular os inimigos válidos no instante do impacto. Assim, sair do círculo pode evitar dano. Confirmar essa mudança de equilíbrio também para duelos.

Consumir recursos uma vez. Deduplicar por ação e vítima. Uma mensagem atrasada deve avançar para a fase atual. Cancelamento confirmado antes do impacto encerra o efeito pendente. A morte do alvo original pode deixar o solo como destino, desde que a ação continue válida.

Separar a trajetória de apresentação da posição lógica. Para o estúdio, usar uma arena isolada. No MMO, definir se o deslocamento move a colisão e como retornar ao estado de locomoção. Evitar uma criatura visualmente a metros de sua área vulnerável. A pausa de impacto é local à pose e não congela o servidor.

## 06   Aplicar a direção aos 363 modelos

### A pergunta para cada criatura

Qual estrutura do corpo produz força e como essa força atravessa a área? A terceira técnica de todas as espécies deve atingir uma área. Cada espécie pode usar um gesto diferente para explicar essa cobertura. Os exemplos abaixo são propostas de direção para o próximo conjunto de testes.

| Anatomia ou comportamento | Ação que explica a área | Controle indispensável |
|---|---|---|
| Pardália, caçadora felina | Cercar, inverter no ar e cravar a pata. A cauda denuncia o alvo antes do salto. | Alternar apoios e limitar a extensão dos ombros. |
| Equino territorial | Plantar as dianteiras, recolher o quadril e soltar um coice duplo. A queda dos cascos abre uma onda pelo chão. | Travar os cascos de apoio e proteger o arco dos jarretes. |
| Canivinc, perseguidor | Fechar a curva em corrida baixa, fincar as patas e lançar um uivo que expande o anel. | Transferir a frenagem até o peito. Mandíbula presa à articulação. |
| Ave de rapina | Ganhar altitude, dobrar as asas e frear em leque sobre o centro. O ar desce radialmente. | Coordenar batida, dedos e cauda. Reservar espaço para as pontas. |
| Ondelfim, nadador | Mergulhar em espiral, romper a lâmina d’água e bater a cauda no centro. | Propagar flexão ao longo da coluna. Usar a superfície como referência. |
| Lacustrel, guerreiro terrestre | Abrir a base, torcer o tronco e varrer uma lâmina de água ao redor dos pés. | Manter os apoios terrestres mesmo com elemento Água. |
| Corpo pesado com carapaça | Afundar a base, suspender a frente e deixar a massa cair. A compressão expulsa detritos. | Atrasar o assentamento da massa e reduzir a altura do salto. |

### Ficha por forma

Registrar espécie, forma, modelo, temperamento, técnica, fonte da força, gesto de preparação, trajetória, apoios por membro, emissor, instante de impacto e recuperação. Para cada contato, guardar os quadros de entrada e saída, o espaço de referência, o vetor guia e o limite articular. Só compartilhar curvas entre formas depois de comparar proporções e amplitude.

Modelos sem o osso esperado exigem marcador próprio ou trajetória alternativa. Uma malha sem pernas dispensa IK de patas. Uma criatura que flutua precisa de controle de altitude e inclinação.

## 07   Pedido de implementação para o Opus

### Texto pronto para encaminhar

Implemente uma V3 isolada de Juramento das duas presas para Pardália, modelo leapardx.glb. Use a planta e os tempos deste documento como primeira tomada. Quero reconhecer a perseguição, duas inversões diferentes e o peso de uma pata atingindo a presa mesmo com os efeitos desligados. Entregue uma comparação com a V2, palitos e modelo 3D sincronizados, com avanço quadro a quadro, câmera livre e repetição a 1×, 0,5× e 0,25×. Preserve a galeria anterior, os golpes básicos e as regras do MMO.

### Onde começar em soulmonsters-online

| Arquivo | O que revisar |
|---|---|
| docs/pilotos-tecnicas.mjs | Isolar a nova encenação da Pardália. Manter a tomada anterior como controle. |
| docs/movimento-tecnicas.mjs | Reaproveitar apoiar e coreografar. Acrescentar contatos por pata e metas no mundo. |
| docs/gerar-estudio.mjs | Exportar duração, amostras, apoios e eventos por técnica. Usar 97 poses para os quadros 0 a 96. |
| docs/visor-golpes.js e docs/estudio.html | Substituir índices fixos de 49 poses por deslocamento e contagem por clipe. Conservar leitura do formato anterior. |
| docs/poses-revisao.mjs e public/js/rosto.js | Conferir olhos e queixo na inversão. Usar as mesmas matrizes para malha, marcadores e palitos. |

### Critérios de aprovação propostos

Medir o deslizamento de cada almofada durante apoio integral. Meta inicial de até 2% do comprimento da perna. Registrar o pior quadro por membro. Procurar inversões de cotovelo, patas atravessadas, ombros separados, olhos soltos, queixo oscilando e cauda entrando na malha.

Ensaiar a 30, 60 e 120 fps. Repetir com alvo pequeno, grande, móvel e ausente, em terreno plano, declive e junto a um obstáculo. Verificar um único impacto por vítima, nenhum fora da área e ausência de salto de pose na recuperação. Na repetição, sinalizar o reinício da tomada para distinguir a reposição da cena de um retorno jogável.

Gerar a V3 em Atlas-Golpes-Soulmonsters/Pardalia-V3. Comparar com Pilotos/Comparativo.mp4 e Pilotos/index.html. Entregar vídeo, visor e relatório de falhas restantes. Aguardar avaliação da Pardália antes de estender a solução às demais anatomias.
