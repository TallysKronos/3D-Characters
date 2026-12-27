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
| Animações | 24 | 24 | 24 |
| Altura com cabelo | 1,71 m | 1,69 m | 1,71 m |

Triângulos, juntas, pesos e texturas lidos do GLB reimportado (`prova.py`, modo `confere`).

## Arquivos

| Arquivo | Para quê |
|---|---|
| `animados/nome.glb` | jogo: mesmo formato de `leve/animados/` (frente -Z, dados de cada clipe em `extras`) |
| `saida/nome/nome.vrm` | jogo: mesmo formato dos `.vrm` de `leve/` (17 expressões + 57 controles, molas no cabelo) |
| `acessorios/nome/peca.glb` | jogo: mesmo formato, ossos e dados em `extras` de `leve/acessorios/` |
| `animados/nome_chapeu.glb` e `saida/nome/nome_chapeu.vrm` | jogo: cabelo acomodado, para usar com 7 dos 8 chapéus |
| `animados/fantasias/nome_look_variante.glb` e `saida/fantasias/nome_look_variante.vrm` | jogo: tamer já vestido com a fantasia, com 24 clipes no `.glb` |
| `saida/nome/nome.blend` e `.glb` | edição: os mesmos 24 clipes, em trilhas (frente +Z no `.glb`) |

Os dois GLB dão a mesma pose (diferença máxima de 0,02 mm em dois quadros de cada clipe, `iguais.py`).

## Comparação com os tamers atuais (`leve/`)

| | Atuais | Uniforme |
|---|---|---|
| Animações | 23 | as mesmas 23, mais `correr` |
| Controles do rosto | 57 | os mesmos 57 |
| VRM | sim | sim |
| Pano, cabelo e bolsa com movimento próprio | no motor do atual | casaco, cabelo, bolsa e puxador, com desvio das pernas |
| Fantasias | 3, com 2 opções de cabeça | as mesmas 3, com as mesmas 2 opções (18 arquivos por formato), nos 24 clipes |
| 24 acessórios | sim | os mesmos 24 (32 arquivos por corpo), com a capa nos 24 clipes |

Fluidez (`medir.py`): todo clipe que repete emenda em 0,0 mm. O tranco (mudança brusca de giro entre quadros) é menor ou igual ao do Kael na maioria. Fica acima em `escalar` e `escalar_parado` nos três, `montado_correr` (masculino e feminino), `montado` (masculino), `aterrissar` (feminino), `dano` e `levantar` (robusto); a maior diferença é de 7.

## Acessórios

As peças vêm de `leve/acessorios/`, sem alterar nada lá; `acessorios.py` só troca o corpo em que elas se apoiam.

- Cada peça vai presa ao osso escrito em `extras`. `cabelo: chapeu` pede o tamer `_chapeu`; `solto` pede o normal.
- A capa tem 35 ossos e 24 clipes próprios, com os nomes e durações dos clipes do tamer: toque juntos.
- Ajustes daqui: alças da mochila e das asas acompanham o ombro do casaco; coleira do masculino passa por baixo das lentes; capa suavizada no tempo e assentada quando a pessoa está sentada ou ajoelhada.
- Atravessamento das peças paradas (`folga.py`): no nível de Kael, Kaela e Bento. As piores continuam sendo a bolsa (27 a 31% dos pontos em `aterrissar`), o escudo do robusto (21% em `montado_andar`) e as máscaras Pavioz e Sussurim de frente (14 a 23% em `rolar` e `dano_critico`).
- Capa: a barra fica a 16 cm do chão no masculino, 17 no feminino e 21 no robusto (Kael: 15). Os trancos são menores que os dos tamers atuais em quase todos os clipes. Em `rolar` ela atravessa mais: até 31% dos pontos no masculino, 20% no robusto e 15% no feminino (Kael, 13%). Em `dano_critico` a barra entra até 4 cm no chão. Montado, ela fica quase parada.

    python acessorios.py nome [filtro] [sem_capa]
    python folga.py nome [filtro]
    python veste.py nome saida.glb peca [peca...]

`veste.py` junta tamer e peças num arquivo, só para ver. A capa leva uns 6 minutos por corpo. Imagens: `provas/acessorios_*.jpg`, `provas/mascaras_*.jpg`, `provas/capa.jpg` e `provas/anim_capa.gif`.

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
- `animar.py` usa o motor de `leve/animar.py` sem alterá-lo, acrescenta `correr.py` e resolve casaco, joelhos, braços, bolsa e cabelo (`colide.py`). Só mexeu no pano? `bash pano.sh so=rolar so=levantar`.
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

Abrir no jogo, sentar em um mon de verdade, carinho em um mon de verdade e o contorno do jogo.

## Diferenças em relação às pranchas

- Divisa amarela aparece mais estreita de frente e de costas.
- Bolsa aparece menos de costas e avança menos no perfil.
- Palma da mão fica num ângulo intermediário: frente e perfil da prancha pedem posições diferentes.
- Masculino: topete mais baixo e com pontas mais curtas; franja em ziguezague mais regular.
- Feminino: no perfil, a orelha fica quase toda coberta pelo cabelo; pontas mais angulosas; repartido com um bico no alto.
- Robusto: cachos do alto menores e mais rombudos; zíper no centro exato.
- Sola sem o recorte do salto; discos dos ombros menos visíveis de frente.
- Pernas e braços simétricos (a prancha varia um pouco de um lado para o outro).

## Antes de publicar

Os `.blend` de `saida/` guardam o caminho local: rode `python limpar_blend.py --gravar` na raiz antes do commit.
