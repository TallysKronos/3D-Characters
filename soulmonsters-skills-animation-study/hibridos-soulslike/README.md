# Soulmonsters • Quatro híbridos para combate soulslike

**Instrução para o Opus** — Construa os quatro adultos em 3D, faça a pele, o esqueleto e os clipes finais no pipeline de [mascotes](../../mascotes/CONTINUAR.md). Entregue modelos jogáveis em GLB, fontes de geração, eventos e provas visuais. O pacote atual contém direção de arte e movimento. A produção 3D definitiva é sua etapa.

| Ficha por quadro | Vista colorida | Volume | Estudo local |
|---|---|---|---|
| [Véuprumo](veuprumo/) | [Cor](veuprumo/cor.png) | [Argila](veuprumo/argila.png) | [Apoios e golpes](veuprumo/estudo.html) |
| [Remocanto](remocanto/) | [Cor](remocanto/cor.png) | [Argila](remocanto/argila.png) | [Apoios e golpes](remocanto/estudo.html) |
| [Bojaforte](bojaforte/) | [Cor](bojaforte/cor.png) | [Argila](bojaforte/argila.png) | [Apoios e golpes](bojaforte/estudo.html) |
| [Gelofuso](gelofuso/) | [Cor](gelofuso/cor.png) | [Argila](gelofuso/argila.png) | [Apoios e golpes](gelofuso/estudo.html) |

Baixe a pasta e abra [revisao.html](revisao.html) localmente junto de [campo.mp4](campo.mp4) e [combate.mp4](combate.mp4). Aurélia mostra um ensaio com o cenário pausado. A arena reproduz eventos de teste. Use os protótipos para estudar ritmo. A anatomia, as cores e as expressões vêm das seis vistas. Preserve o aspecto grotesco dos adultos, presas, assimetrias, nós e silhuetas. Use sombras duras de mangá e luz branca chapada. Resolva divergências pela frente, perfil e depois três quartos. Registre decisões sobre partes ocultas.

## Da argila ao movimento

1. Meça altura da cernelha, largura, comprimento do tronco, distância entre apoios, focinho e extremos dos acessórios. Faça o bloco em argila, compare as seis câmeras e confira a silhueta preta na distância de jogo. Mostre a primeira prova antes de detalhar a malha.
2. Separe raiz de navegação, pelve, lombar, tórax, pescoço e crânio. Isole escápulas e clavículas móveis. Dê volume às axilas nas poses extremas. Prenda olhos e dentes superiores ao crânio, inferiores ao queixo. Revise a boca fechada, a abertura máxima e o retorno sem queda da mandíbula.
3. Para cada membro de apoio, fixe o alvo IK no mundo entre toque e saída. Use polos estáveis para cotovelo e joelho, articule carpo, jarrete e dedos. Transfira o peso antes de liberar a pata. Se faltar alcance, ajuste a pelve e a escápula antes de esticar o membro. Misture IK e FK sem saltos e grave as transformações nos ossos exportados. Teste a importação sem os controles do Blender.
4. Use as faixas de apoio dos HTML para os ciclos. Faça espera, caminhada, trote, corrida, freada, virada de 90° e 180° para os dois lados e transições. Adapte a marcha aos bípedes. Marque apoios, suspensão e distância percorrida por ciclo em metros. Mantenha a velocidade de reprodução ligada à velocidade real. No giro curto, plante o pé interno e reposicione o outro.
5. Preserve os clipes e as expressões exigidos pelo pipeline. Acrescente ataque básico, três habilidades, reação leve direcional, quebra de postura, queda e retomada. Para captura elegível, faça entrada em colapso e espera respirando por até cinco segundos, repetível durante a tentativa até a resposta do servidor. Separe a saída de captura da derrota definitiva.

## Quatro assinaturas

- **Véuprumo** carrega a esfera no alto. O dorso abaixa antes de a garra sair. A dianteira contrária recebe o peso. No aríete, o ombro lidera. Fixe haste e suporte ao tórax, deixe a rede ceder dois quadros na freada. Verifique lâmina contra juba e esfera contra pescoço.
- **Remocanto** usa as pernas como molas. Diferencie a tesoura, com lâminas em planos distintos, do canto, com expansão torácica e dedos firmes. No rasante, libere os pés e tensione a vela pelas extremidades. O arco dorsal deve dobrar sem atravessar os punhos. Faça o cone seguir a boca até a direção travar.
- **Bojaforte** protege o berço mesmo no impacto. Desloque a bacia sobre o pé de pivô, antecipe a cauda com o olhar e amorteça o pouso em tornozelos, joelhos e quadris. Mantenha o aro rígido, a carga acima do contato e as cordas sob tensão. A cabeça verifica o passageiro durante a recuperação.
- **Gelofuso** comprime a coluna antes do bote. A cauda equilibra o corpo e vira arma no ataque traseiro. Use uma cadeia curva com controle separado do gancho. Recolha a ponta na torção aérea. Na chegada, escápulas absorvem o choque antes de os posteriores voltarem sob a pelve. Preserve espaço entre orelhas, vela e cauda.

## Contrato de combate para prototipagem

[Eventos dos 16 golpes](eventos.json) usa a régua das pranchas a 30 quadros/s. Os limites de fase e as áreas vêm dos estudos. Trava de mira, punição e regras de interrupção abaixo são propostas para testar no jogo. Confirme os nomes de clipes e eventos com o importador antes da integração.

- **Sinal** — Q0 inicia uma mudança visível do corpo. Permita acompanhar o alvo com passos e giro limitado. Mostre a diferença entre ataques frontais, traseiros e de área sem depender de cor ou partículas.
- **Compromisso** — fixe a direção e o destino do golpe no quadro indicado. O inimigo continua o movimento se o jogador esquivar. Evite correções instantâneas de 180° e perseguição durante o voo. Na preparação, teste interrupção por quebra de postura. Depois do compromisso, diferencie dano leve de interrupção real e desarme o evento pendente ao interromper.
- **Contato** — use intervalos com fim exclusivo. Garra de proa prepara em Q0–11, compromete em Q12, pode acertar em Q19–22, recupera em Q23–33 e libera em Q34. Um pulso só dispara ao cruzar o primeiro quadro de contato. Na varredura, teste entre a posição anterior e a atual a cada passo. Limite a um acerto por alvo por execução. Ao pular quadros, processe os limites cruzados em ordem. A autoridade de dano, defesa e invulnerabilidade fica no servidor.
- **Recuperação** — encerre o dano antes dos ecos. Mostre o esforço de voltar à guarda. Mantenha a abertura mesmo quando errar. Bloqueie nova ofensiva até o fim do clipe na primeira versão. Teste se um jogador próximo consegue retaliar e registre a margem em milissegundos. Evite esconder a recuperação com transições antecipadas.
- **Deslocamento** — exporte clipes no lugar e uma curva separada de avanço e rotação por tempo em metros e graus. O controlador aplica o deslocamento uma vez e corta a trajetória na parede. Crie saída de colisão com freada curta, sem teleporte de volta à origem. Registre o eixo de frente. Em cada GLB identifique os ossos de origem de garra, boca, cauda e impacto no chão conforme a espécie.
- **Leitura** — desenhe o aviso de área antes do salto ou da emissão. Faça coincidir o limite visível e o volume de dano. Use hitstop apenas na apresentação, sem replicar eventos nem atrasar o relógio de combate. Avalie sobretudo o Estalo de presa, com 333 ms até o contato. Se a latência tornar a resposta inviável, apresente uma segunda tomada com antecipação maior, preservando a primeira para comparação.

## Provas de entrega

Para cada adulto, entregue fontes reproduzíveis, GLB reimportado, lista de clipes, duração, marcadores, curva de movimento, mapa dos ossos, contagem de triângulos e seis vistas comparadas às artes. Não atribua IDs definitivos sem conferir o catálogo.

Grave ciclos e os quatro golpes em velocidade normal e a 0,25×, com câmera lateral e câmera de combate travada no alvo. Mostre uma passada sem efeitos e outra com área, direção, apoios e quadro de contato sobrepostos. Inclua acerto, erro, esquiva para ambos os lados, bloqueio, interrupção, colisão com parede e retorno à guarda. Teste em piso plano, declive e degrau.

Meça deriva das patas plantadas, colisão entre pernas, encaixe dos ombros, olhos e mandíbula, continuidade dos ciclos e diferença entre contato visual e dano. Alvo inicial de revisão de até um quadro de diferença e deriva inferior a 1% da altura do corpo no piso plano. Rode em 30, 60 e 120 FPS, inclusive com queda de quadros. Registre o que foi medido no GLB e o que foi validado em partida separadamente. Se só houver visor, marque o teste em jogo como pendente.
