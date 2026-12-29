# Breuivo Young • Vínculo Selvagem

**Mid é uma transformação corporal temporária dos três protagonistas.** Breuivo se funde ao personagem, que mantém a identidade e passa a se mover e atacar como um Soulmonster. Young é o estágio do parceiro. Mid é a forma do protagonista durante o vínculo.

**Não cadastrar como armadura, traje ou peças de equipamento.** Orelhas, juba, garras, patas, cauda e marcas surgem juntas. Os nós, o losango e os fios mostram que o vínculo está ativo. Nada disso ocupa os espaços de capacete, peitoral, luvas, pernas ou botas. Mesmo que a produção separe malhas para animá-las, o jogo controla o conjunto por um único estado. Preservar o equipamento do jogador e restaurar sua aparência na saída.

## Referências dos três corpos

| Protagonista | Cor e materiais | Volumes em argila | Traço a preservar |
|---|---|---|---|
| Azul | [Colorida](Breuivo-Azul-3D.png) | [Argila](Breuivo-Azul-Argila.png) | Topete alto, olho humano vermelho, faixa vermelha |
| Verde | [Colorida](Breuivo-Verde-3D.png) | [Argila](Breuivo-Verde-Argila.png) | Cabelo curto, trevo, olho humano verde-água |
| Laranja | [Colorida](Breuivo-Laranja-3D.png) | [Argila](Breuivo-Laranja-Argila.png) | Corpo robusto, cachos, olho humano castanho |

Ler da esquerda para a direita. Em cima ficam frente, três quartos frontal e perfil. Embaixo ficam costas, três quartos traseiro e vista elevada. Usar a frente para resolver diferenças entre vistas e o perfil para a profundidade. A argila orienta o volume. Na versão final, só o olho esquerdo do personagem, à direita de quem o vê de frente, recebe a fenda ciano. Preservar o rosto humano, nariz curto e presas discretas.

## Entrada na forma Mid

![Oito poses da transformação de Azul pelo vínculo com Breuivo](Transformacao.png)

O azul demonstra a sequência comum aos três. Manter cabelo, pele, roupa e proporções de cada um. Os oito desenhos são poses-chave de uma ação contínua. A tabela propõe 72 quadros a 30 fps (2,4 s), contados a partir de zero. As durações e os nomes de eventos são sugestões para prototipagem.

| Pose | Quadros | Ação, som e efeitos |
|---|---|---|
| 01 • Chamado | 00–08 | Plantar os pés, inspirar e estender a mão. Breuivo baixa os ombros e responde com um rosnado curto. |
| 02 • Fusão | 09–17 | Abrir os braços. Dissolver o lobo da cauda à cabeça. Fazer o rastro ciano convergir para dentro do peito. Ocultar o parceiro externo no contato. |
| 03 • Pulso | 18–25 | Arquear o tronco. Uma batida grave acende o losango. A luz corre do nó central aos pulsos e fecha os laços. |
| 04 • Garras | 26–34 | Olhar as mãos e separar os dedos. O pelo cresce dos cotovelos aos punhos, as unhas se alongam e as orelhas surgem entre os cabelos. |
| 05 • Apoio | 35–44 | Baixar a bacia e apoiar as mãos. Trocar a silhueta dos pés sob o pulso de luz, elevar os calcanhares e desenrolar a cauda. Marcar o impacto no chão. |
| 06 • Despertar | 45–53 | Empurrar o chão, revelar a juba e fixar o olhar. Acender apenas o olho esquerdo, as chamas dos ombros e a ponta da cauda. |
| 07 • Uivo | 54–63 | Erguer o queixo, abrir os braços e emitir um uivo com uma onda curta. A cauda reage depois do tronco. O efeito é visual, sem dano automático. |
| 08 • Controle | 64–71 | Voltar à base de combate. Em F64 emitir MID_ATIVA, habilitar habilidades e aceitar direção. Se houver movimento, mesclar diretamente para a passada. |

## Animações para o jogo

Cada nome entre crases indica um clipe proposto. As durações abaixo estão em quadros a 30 fps. Ciclos se repetem enquanto durar o estado. Priorizar a entrada, a saída, a locomoção, a escalada, um ataque e as interrupções no primeiro teste jogável.

| Ação | Clipes e duração | Direção de animação |
|---|---|---|
| Vínculo | `mid_entrar` 72, `mid_sair` 36 | Na saída, soltar os fios em 0–9, recolher garras, juba e cauda em 10–23. Em 24 restaurar corpo e olho humanos, rematerializar Breuivo uma vez e estabilizar até 35. |
| Espera | `mid_idle` 60, `mid_alerta` 36 | Ciclos. Respirar pelo peito. Na ameaça, baixar a base e orientar orelhas e olhar antes do tronco. |
| Caminhada | `mid_andar` 30, `mid_virar_e/d` 12 | Andar bípede em ciclo, apoios em 0 e 15. Girar sobre a pata de apoio. A cauda contrabalança. |
| Corrida | `mid_arrancar` 10, `mid_correr` 20, `mid_frear` 12 | Inclinar para a frente, passar ao galope em quatro apoios e frear com as garras. No ciclo, alternar contatos traseiros e dianteiros e incluir suspensão. |
| Salto | `mid_saltar` 8, `mid_ar` 18, `mid_pousar` 10 | Impulsionar em F6. Repetir apenas a fase aérea até detectar solo. Absorver o impacto com mãos e pernas e permitir retomada da corrida. |
| Parede | `mid_agarrar` 8, `mid_pendurado` 36, `mid_escalar` 24 | Fixar mãos no contato. Alternar mão e pé opostos em 0 e 12. Repetir a espera ou a subida. Criar variantes para descida e deslocamento lateral. |
| Saída da parede | `mid_subir_borda` 24, `mid_soltar` 6, `mid_salto_parede` 10 | Na borda, puxar o peito, apoiar um joelho e plantar os pés. Ao soltar ou saltar, liberar as mãos e entrar em `mid_ar`. |
| Garras | `mid_garra_d` 16, `mid_garra_e` 18 | Cortes alternados. Propor contato em 5–8 e 6–9 respectivamente. Aceitar o segundo golpe na recuperação do primeiro. |
| Investida | `mid_bote` 22 | Comprimir em 0–5, avançar em 6–13 e recuperar em 14–21. Interromper avanço ao tocar obstáculo. |
| Sentidos | `mid_farejar` 36, `mid_uivar` 42 | Farejar em ciclo com focinho baixo. No uivo ativo, abrir o peito e disparar o evento da habilidade em F18. Separar do uivo de entrada. |
| Reações | `mid_dano` 12, `mid_queda` 18, `mid_levantar` 24, `mid_cancelar` 12 | Recuar na direção do golpe. Na queda, proteger a cabeça. Se interrompido antes de MID_ATIVA, apagar efeitos e devolver o controle humano sem duplicar o parceiro. |

## Integração e conferência

- Usar o controlador de movimento para deslocar o personagem. Ajustar a velocidade dos ciclos à distância percorrida. Fixar mãos e pés na superfície durante os apoios por cinemática inversa.
- Prender os fios ao peito e aos pulsos. Dar folga quando os braços se aproximarem. Animar cauda, orelhas, laços e chamas em camadas com atraso de 2 a 4 quadros. Conferir se as garras atravessam a roupa ou a parede.
- Se o vínculo acabar durante a escalada, bloquear novas habilidades, soltar os apoios e passar à queda antes de restaurar o corpo humano. Testar também saída no ar e interrupção durante o uivo.
- Conferir nos três corpos a altura dos apoios, o alcance das garras, a leitura do olho em câmera de jogo e o retorno ao equipamento original. Verificar especialmente o trevo sob a orelha e a distância dos braços ao tronco mais largo.
- Estas sete pranchas são referências visuais. Os clipes, eventos, malhas, sons e efeitos descritos aqui ainda precisam de implementação e teste no jogo.
