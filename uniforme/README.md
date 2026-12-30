# Uniforme verde: masculino, feminino e robusto

Três tamers feitos por código a partir das pranchas em `refs/`. Edite os scripts, nunca o que está em `saida/`.

| | Masculino | Feminino | Robusto |
|---|---|---|---|
| Triângulos (vestido) | 10.875 | 12.138 | 12.389 |
| Cabelo / rosto / uniforme | 1.771 / 1.858 / 7.246 | 3.486 / 1.862 / 6.790 | 3.749 / 1.858 / 6.782 |
| Juntas | 77 | 77 | 77 |
| Materiais (sem luz) | 2 | 2 | 2 |
| Texturas | 2048² e 1024² | 2048² e 1024² | 2048² e 1024² |
| Influências por vértice | até 4, soma 1 | até 4, soma 1 | até 4, soma 1 |
| Controles do rosto | 57 | 57 | 57 |
| Animações | 34 | 34 | 34 |
| Altura com cabelo | 1,71 m | 1,69 m | 1,71 m |

Triângulos, juntas, pesos e texturas lidos do GLB reimportado (`prova.py`, modo `confere`).

## Arquivos

| Arquivo | Para quê |
|---|---|
| `animados/nome.glb` | jogo: mesmo formato de `leve/animados/` (frente -Z, dados de cada clipe em `extras`) |
| `saida/nome/nome.vrm` | jogo: mesmo formato dos `.vrm` de `leve/` (17 expressões + 57 controles, molas no cabelo) |
| `acessorios/nome/peca.glb` | jogo: mesmo formato, ossos e dados em `extras` de `leve/acessorios/` |
| `animados/nome_chapeu.glb` e `saida/nome/nome_chapeu.vrm` | jogo: cabelo acomodado, para usar com 7 dos 8 chapéus |
| `animados/fantasias/nome_look_variante.glb` e `saida/fantasias/nome_look_variante.vrm` | jogo: tamer já vestido com a fantasia, com 34 clipes no `.glb` |
| `saida/nome/nome.blend` e `.glb` | edição: os mesmos 34 clipes, em trilhas (frente +Z no `.glb`) |

Os dois GLB dão a mesma pose (diferença máxima de 0,02 mm em dois quadros de cada clipe, `iguais.py`).

## Comparação com os tamers atuais (`leve/`)

| | Atuais | Uniforme |
|---|---|---|
| Animações | 27 | as mesmas 27, mais `correr` e 6 transições |
| Controles do rosto | 57 | os mesmos 57 |
| VRM | sim | sim |
| Pano, cabelo e bolsa com movimento próprio | no motor do atual | casaco, cabelo, bolsa e puxador, com desvio das pernas |
| Fantasias | 3, com 2 opções de cabeça | as mesmas 3, com as mesmas 2 opções (18 arquivos por formato), nos 34 clipes |
| 24 acessórios | sim | os mesmos 24 (32 arquivos por corpo), com a capa nos 34 clipes |

Fluidez (`medir.py`): todo clipe que repete emenda em 0,0 mm. O tranco (mudança brusca de giro entre quadros) é menor ou igual ao do Kael na maioria. Fica acima em `escalar` e `escalar_parado` nos três, `montado_correr` (masculino e feminino), `montado` (masculino), `aterrissar` (feminino), `dano` e `levantar` (robusto); a maior diferença é de 7.

## Andar, correr, pular e transições

`locomocao.py` substitui `andar`, `correr`, `pular`, `cair` e `aterrissar` e acrescenta seis transições. O ciclo de corrida segue as poses clássicas: contato, baixo, passagem, alto (perna de trás esticada) e voo.

| Clipe | Duração | Sai de → entra em | Dados em `extras` |
|---|---|---|---|
| `andar` | 0,93 s, repete | | `velocidade` 1,27 / 1,32 / 1,05 m/s |
| `correr` | 0,53 s, repete | | `velocidade` 4,04 / 4,19 / 3,34 m/s |
| `parado_andar`, `andar_parado` | 0,50 e 0,57 s | `espera` ↔ `andar` | `avanco`, `distancia`, `de`, `para` |
| `parado_correr` | 0,80 s | `espera` → `correr` | idem |
| `andar_correr`, `correr_andar` | 0,73 e 0,80 s | `andar` ↔ `correr` | idem |
| `frear` | 1,07 s | `correr` → `espera` | idem |
| `pular` | 0,57 s | `espera` → `cair` | `sai` 0,167 s (antes 0,37), `topo` 0,567 s, `altura` |
| `cair` | 0,87 s, repete | | |
| `aterrissar` | 0,80 s | `cair` → `espera` | `pisa` |

Velocidades na ordem masculino, feminino, robusto.

- **Transições:** `avanco` é quanto a origem já andou, em metros, a cada 1/30 s. O jogo move o tamer por ele, senão o pé escorrega. Começam e terminam no tempo 0 do ciclo (calcanhar esquerdo encostando): o melhor é trocar nesse ponto; em outro, misture os dois clipes por uns 0,1 s.
- **`velocidade` mudou** em `andar` e `correr`: leia de `extras`, não de um valor fixo.
- **60 quadros por segundo** nesses 11 clipes do `.glb` do tamer e das fantasias. `avanco` e `altura` continuam por 1/30 s. Capa, câmera e `.blend` seguem em 30, com a mesma duração.
- Emenda com o clipe seguinte: 0,0 mm (`mede_loco.py`). Apoiado, o pé escorrega até 9 mm por quadro, em média; no instante em que encosta ou sai do chão, até 8 cm.

    python animar.py nome loco
    python mede_loco.py nome
    python anima_fantasias.py nome loco
    python loco_capa.py nome          # so esses 11 clipes da capa, cerca de 2 min
    python foto_capa.py nome
    python camera.py nome

`correr.py` ficou só para os guardas de rota, que usam a corrida antiga. Prova: `provas/anim_locomocao.gif`.

## Cabelos a mais

Opções que o jogador troca. O cabelo de sempre não muda, nem o rosto. Só no masculino, por enquanto: `repicado` e `ondas`. O primeiro é o `repicado` (repicado solto), do desenho `refs/cabelos/repicado.png` e da argila `repicado-argila.png`. São 13.507 triângulos, 4.634 deles do cabelo.

- `animados/cabelos/masculino_repicado.glb`: tamer inteiro com os 34 clipes de sempre. Só o balanço do cabelo aumentou, porque as mechas são mais compridas.
- `animados/cabelos/masculino_repicado_chapeu.glb`: para as peças com `cabelo: chapeu`.
- **Peças que cobrem a cabeça** trazem o cabelo dentro do arquivo, então cada uma tem uma versão com o repicado; as de sempre não mudam:
  - `saida/cabelos/repicado/armaduras/<set>_capacete.glb` (41), no lugar de `capacete.glb`. As outras quatro peças do set são as mesmas. O tamer dividido em malhas é `saida/cabelos/repicado/base.glb`.
  - `saida/cabelos/repicado/trajes/<traje>_vestido.glb` (6) e `<traje>_traje.glb` (4; `gelo` e `lava_sem_capacete` usam o traje de sempre).
  - `animados/fantasias/masculino_<look>_<variação>_repicado.glb` (6).
- A ponta da franja passa por cima das máscaras de rosto inteiro.

    python cabelos.py repicado [pasta da comparacao]
    python cabelos.py repicado anima
    python cabelos_pecas.py repicado base
    python cabelos_pecas.py repicado armaduras [set ...]
    python cabelos_pecas.py repicado trajes [traje ...]
    python cabelos_pecas.py repicado fantasias

Armadura nova? Rode `armaduras <set>`: a franja é acomodada medindo o próprio elmo. Tiara ou capuz largo entra em `LIVRE`.

Prova: `provas/cabelo_repicado.jpg`, `provas/cabelo_repicado.gif` e `provas/cabelo_repicado_pecas.jpg`.

`ondas` (ondas para o lado, lateral raspada com duas riscas) vem do desenho `refs/cabelos/ondas.png` e da argila `ondas-argila.png`. São 13.982 triângulos, 5.060 do cabelo. Arquivos: `animados/cabelos/masculino_ondas.glb` e `masculino_ondas_chapeu.glb`. As peças que cobrem a cabeça seguem os mesmos nomes do repicado, com `ondas` no lugar: `saida/cabelos/ondas/` (base, 41 capacetes, 6 trajes vestidos) e `animados/fantasias/masculino_<look>_<variação>_ondas.glb` (6).

Sob chapéu e elmo, `camadas` (em `cabelos.py`) aperta o cabelo por igual e guarda a ordem das mechas; sem isso elas se misturam com o couro raspado. Vale para os cabelos de `EM_CAMADAS`: ponha ali todo cabelo novo.

    python cabelos.py ondas [pasta da comparacao]
    python cabelos.py ondas anima
    python cabelos_pecas.py ondas base | armaduras | trajes | fantasias

Prova: `provas/cabelo_ondas.jpg`, `provas/cabelo_ondas.gif` e `provas/cabelo_ondas_pecas.jpg`.

## Acessórios

As peças vêm de `leve/acessorios/`, sem alterar nada lá; `acessorios.py` só troca o corpo em que elas se apoiam.

- Cada peça vai presa ao osso escrito em `extras`. `cabelo: chapeu` pede o tamer `_chapeu`; `solto` pede o normal.
- A capa tem 35 ossos e 34 clipes próprios, com os nomes e durações dos clipes do tamer: toque juntos.
- Ajustes daqui: alças da mochila e das asas acompanham o ombro do casaco; coleira do masculino passa por baixo das lentes; capa suavizada no tempo e assentada quando a pessoa está sentada ou ajoelhada.
- Atravessamento das peças paradas (`folga.py`): no nível de Kael, Kaela e Bento. As piores continuam sendo a bolsa (27 a 31% dos pontos em `aterrissar`), o escudo do robusto (21% em `montado_andar`) e as máscaras Pavioz e Sussurim de frente (14 a 23% em `rolar` e `dano_critico`).
- Capa: a barra fica a 16 cm do chão no masculino, 17 no feminino e 21 no robusto (Kael: 15). Os trancos são menores que os dos tamers atuais em quase todos os clipes. Em `rolar` ela atravessa mais: até 31% dos pontos no masculino, 20% no robusto e 15% no feminino (Kael, 13%). Em `dano_critico` a barra entra até 4 cm no chão. Montado, ela fica quase parada.

    python acessorios.py nome [filtro] [sem_capa]
    python folga.py nome [filtro]
    python veste.py nome saida.glb peca [peca...]

`veste.py` junta tamer e peças num arquivo, só para ver. A capa leva uns 6 minutos por corpo. Imagens: `provas/acessorios_*.jpg`, `provas/mascaras_*.jpg`, `provas/capa.jpg` e `provas/anim_capa.gif`.

## Câmera fotográfica

`camera_rastreador.glb`, da prancha `refs/rastreador_camera.webp`, em `acessorios/nome/`, para masculino, feminino e robusto. 1.342 triângulos com a alça (a câmera sozinha tem 1.026), cores chapadas, sem marca. Cada corpo tem a sua: a alça, os dedos e o balanço são medidos nele.

A peça é um arquivo só para os dois estados, pendurada e na mão. Ela funciona como a capa: tem ossos próprios e um clipe para cada clipe do tamer, com o mesmo nome e a mesma duração. Prenda no osso `chest` e **toque os dois juntos, no mesmo tempo**. Quem leva a câmera do peito para o olho é o próprio clipe: o jogo não troca de osso nem de peça.

| Clipe | Duração | Dados em `extras` | Depois |
|---|---|---|---|
| `foto_levar` | 1,00 s | `pega` 0,333 s: a mão direita fecha na câmera; `no_olho` 0,8 s | `foto_mirar` |
| `foto_mirar` | 3,20 s, repete | | |
| `foto_clicar` | 0,60 s | **`clique` 0,1667 s: instante da foto** | `foto_mirar` |
| `foto_baixar` | 1,30 s | `solta` 0,70 s: a câmera volta a balançar no peito | `espera` |

- Entre `pega` e `solta` a câmera segue a mão direita (`mao: rightHand`). `foto.lente`, nos dados da peça, é a ponta da lente no espaço do osso `Camera`, para o jogo pôr o flash.
- `foto_levar` começa e `foto_baixar` termina na mesma pose dos outros clipes. O rosto (olho direito fechado, boca aberta) vem nos clipes do tamer.
- Flash, som e interface ficam para o jogo.
- Os quatro clipes também estão na capa, no tamer `_chapeu`, nas fantasias e em `saida/`. Os clipes que já existiam não mudaram (`confere_foto.py`, contra cópias de antes).

Refazer, nesta ordem:

    python camera.py nome mede
    python animar.py nome foto
    python camera.py nome
    python foto_capa.py nome
    python anima_fantasias.py nome foto
    python confere_foto.py

O `_chapeu` e os arquivos de `saida/` seguem o caminho de sempre (`acessorios.py nome nenhum sem_capa` e `montar.py`). `camera_modelo.py` desenha a câmera, `foto.py` tem os quatro gestos, `camera.py` e `camera_grava.py` calculam alça, dedos e balanço. Provas: `provas/camera_*.jpg`, `provas/camera_foto.gif` e `provas/camera_foto_todos.gif`.

O que ainda atravessa: só os clipes de parede passam de 8 mm, porque entre o peito e o muro não cabe a câmera.

| | masculino | feminino | robusto |
|---|---|---|---|
| `escalar` | 6 mm | 9 mm | 63 mm |
| `escalar_parado` | 0 mm | 4 mm | 40 mm |
| `subir_borda` | 35 mm | 27 mm | 56 mm |

No robusto isso dura o clipe inteiro ao escalar: a barriga já encosta no muro. O punho da manga encosta na tampa da bolsa ao pegar a câmera. A medida é da câmera contra o corpo; alça e mãos foram conferidas só por imagem.

Diferenças da prancha: a lente segue o desenho pequeno da câmera e é mais curta que a do quadro grande; a boca aberta aparece de lado e a 60°, e de frente fica atrás das mãos; o olho fechado curva para baixo, porque o rosto não tem controle para o arco de sorriso.

A câmera foi medida sobre a roupa principal. Com a capa (masculino) e com seis das 18 fantasias (duas por corpo), conferi por imagem poses de `foto_levar` e `foto_mirar` e ficou bem. As outras fantasias, as máscaras avulsas, mochila e os outros acessórios juntos com ela não foram conferidos.

## Fantasias

Vermelha (`vermelho`), pirata (`pirata`) e ave (`ave`), cada uma com `mascara` ou com `capuz` (na pirata, `chapeu`). O desenho vem de `leve/look_*.py`, sem alterar nada lá; `fantasias.py` mede cada corpo e refaz a roupa nas larguras dele.

- São modelos inteiros, como em `leve/`: troque o arquivo do tamer, não some ao uniforme.
- 8.358 a 12.565 triângulos (em `leve/`, até 4.000): cabeça e mãos são as dos corpos novos, e as curvas da roupa têm mais segmentos.
- O corpo repete os clipes do tamer. Cauda e abas do casaco têm movimento próprio, com peso, chão, parede e desvio das pernas.
- A máscara acompanha a boca e as expressões. No capuz e no chapéu, o cabelo é recolhido para dentro da peça.
- Emenda de 0,0 mm nos clipes que repetem. Tranco das peças soltas até 11 (em `leve/`, até 23).
- Quadros em que uma aba da pirata entra mais de 12 mm no corpo, de 1.508: 3 no masculino, 27 no feminino e 56 no robusto (Kael 252, Kaela 762 e Bento 540, de 1.487). O pior é o robusto em `dano_critico`, com a aba presa entre a coxa e o chão: 73 mm.
- Cauda: só passa disso em `rolar`, até 35 mm.
- As mãos encostam ou entram nas pernas e no tronco nos mesmos momentos dos tamers atuais (`rolar`, `levantar`, carinho ajoelhado), até 92 mm no robusto.
- Chão: em pé, até 4 mm. Em `rolar` entra até 187 mm nas de pirata e até 96 mm nas outras; em `dano_critico` e `levantar`, até 83 mm.
- Acessórios junto com fantasia não foram conferidos.

    python fantasias.py nome [look] [variante]
    python anima_fantasias.py nome [look] [variante]
    python confere_fantasias.py
    python mede_fantasias.py arquivo.glb [...]
    python valida.py arquivo.vrm [...]

`valida.py` roda o validador de `vtuber/` sem as três linhas que medem a peça `boca_dentro`, que estes rostos não têm (a boca é da própria malha). Os 18 VRM passam no restante. Imagens: `provas/fantasias_*.jpg` e `provas/anim_fantasias.gif`.

## Refazer

Dentro desta pasta, com no máximo 3 Blenders abertos:

    bash tudo.sh "vistas contorno malha rosto rosto_lados controles confere" PASTA_TEMPORARIA
    bash provas.sh PASTA_TEMPORARIA

- `gerar.py` monta malha, pesos e pintura. As medidas da prancha estão em `medidas.py`.
- `animar.py` usa o motor de `leve/animar.py` sem alterá-lo, acrescenta `locomocao.py` e resolve casaco, joelhos, braços, bolsa e cabelo (`colide.py`). Só mexeu no pano? `bash pano.sh so=rolar so=levantar`.
- `vrm.py` grava o `.vrm`; `montar.py`, o `.blend` e o `.glb`; `prova.py` reimporta e fotografa.
- `filme.py` fotografa os clipes, `tira.py` monta tiras e `gif.py`, os GIFs. O comentário no topo de cada um diz como usar.

## Para usar no jogo

- **Ossos:** mesmos nomes, hierarquia e orientação nos três; cada corpo tem suas posições de junta. Raiz no chão.
- **Clipes:** cada corpo tem os seus. Não copie de um para outro: casaco, bolsa e braços foram resolvidos para cada volume.
- **Escala provisória:** 0,00185 m por pixel da prancha (`K` em `medidas.py`), igual nos três.
- **Contorno:** fica fora dos GLB, porque o jogo desenha; no VRM ele vai no MToon. Não aplicar no olho nem no interior da boca, senão aparecem riscos ao piscar e ao falar.
- **`mouthClose`** só faz sentido junto com `jawOpen`; sozinho, vira a boca do avesso.
- **Trocar o tecido:** mude as cores em `medidas.py` e gere de novo, ou use `*_mascara_uniforme.png` (85 = verde, 170 = calça e gola escura, 255 = o resto).

## O que ainda atravessa

Medido quadro a quadro; no pior ponto:

- Perna no casaco: até 66 mm no masculino, 55 mm no feminino e 95 mm no robusto, em `rolar`, `levantar` e `subir_borda`. No robusto também ao ajoelhar (86 mm), com o pano preso entre barriga e coxa.
- Mão ou perna na bolsa: até 32 mm no masculino e no feminino, 57 mm no robusto.
- Braço do robusto na barriga em `montado_correr`: 67 mm.
- `rolar`: o cabelo entra até 54 mm no chão.
- `subir_borda`: o casaco entra até 80 mm na parede.

## Não testado

Abrir no jogo (nem os tamers, nem a câmera e os clipes de foto), sentar em um mon de verdade, carinho em um mon de verdade e o contorno do jogo.

## Diferenças em relação às pranchas

- Divisa amarela aparece mais estreita de frente e de costas.
- Bolsa aparece menos de costas e avança menos no perfil.
- Palma da mão fica num ângulo intermediário: frente e perfil da prancha pedem posições diferentes.
- Masculino: topete mais baixo e com pontas mais curtas; franja em ziguezague mais regular.
- Feminino: no perfil, a orelha fica quase toda coberta pelo cabelo; pontas mais angulosas; repartido com um bico no alto.
- Robusto: cachos do alto menores e mais rombudos; zíper no centro exato.
- Sola sem o recorte do salto; discos dos ombros menos visíveis de frente.
- Pernas e braços simétricos (a prancha varia um pouco de um lado para o outro).

## Armaduras

Sete armaduras, quatro roupas e trinta trajes em cinco peças que se misturam entre si e com o uniforme: veja [armaduras/README.md](armaduras/README.md). As 27 armas e os dez cajados estão em [armas/README.md](armas/README.md).

## Traje espacial

Traje único, com capacete de vidro, para as viagens a outros planetas: veja [traje_espacial/README.md](traje_espacial/README.md).

## Trajes de ambiente

Mergulho, gelo e lava, cada um em peça única: veja [trajes/README.md](trajes/README.md).

## Antes de publicar

Os `.blend` de `saida/` guardam o caminho local: rode `python limpar_blend.py --gravar` na raiz antes do commit.

## Forma lupina

Os três tamers unidos ao Breuivo, com 28 clipes próprios: veja [lupina/README.md](lupina/README.md).
