# Mascotes de baixo polígono: guia do estilo

Receita para criar mascotes **originais** com a cara dos jogos 3D do fim dos anos 90. Os números vieram da medição de modelos da época. Nenhuma malha, textura ou animação de terceiros entra aqui.

## Usar

```
bash mascotes/gerar.sh bandeiro
```

Gera `bandeiro.glb` (malha, ossos, textura e animações), `bandeiro_textura.png` e `bandeiro_prova.png`. Precisa de Python com numpy e Pillow; o Blender só fotografa a prova.

| Arquivo | Para quê |
|---|---|
| `lowpoly.py` | Gerador: peças, pintura, ossos, animação, GLB e conferência |
| `bandeiro.py` | Primeiro mascote; use como modelo para os próximos |
| `anubitie.py` | Modelo feito a partir de arte e prancha; exemplo de panos, forro e peças penduradas |
| `comparar.sh` | Põe o modelo em repouso sobre a prancha, na mesma escala |
| `filtro.py`, `filtro.html` | Visualizador com cel shading e sprite em tempo real; os shaders estão no HTML |
| `refs/` | Arte original e pranchas |
| `pele.py` | Corpo contínuo: gomos que se fundem, pesos suaves e pintura com sombra nas dobras |
| `prova.py` | Folha com ângulos, rosto de perto e quadros das animações |

## As regras

| Regra | Medido na época (10% / mediana / 90%, quando há três) | O que usar |
|---|---|---|
| Triângulos | 380 a 1.246, mediana 710 | 600 a 1.250 |
| Peças rígidas com osso | 13 / 19 / 28 | cerca de 20 |
| Triângulos que ligam dois ossos | **0** | **0, sempre** |
| Triângulos por peça | 28 / 39 / 53 | 30 a 50; a cabeça pode levar 120 |
| Maior peça, em fração do total | 11% / 18% / 28% | a cabeça |
| Texels ao longo da altura | 82 / 127 / 194 | 130 a 190 |
| Cores | 38 / 72 / 122 | 35 a 120 |
| Animação | 30 quadros por segundo, cerca de 3 s | 1 a 2,5 s, chaves a 24 por segundo |

1. **Peças encaixadas, não pele contínua.** Cada osso tem um volume fechado que entra no vizinho. Ombro, joelho e pescoço precisam de sobreposição, senão abre fresta ao dobrar.
2. **A silhueta vem primeiro.** Cabeça de 35 a 45% da altura do corpo, mãos e pés grandes e **uma** ideia exagerada (no Bandeiro, a cauda). Tem de ser reconhecível em 60 pixels.
3. **A luz é pintada.** Material sem iluminação; 4 a 6 tons por cor, em degraus duros, claro em cima e escuro embaixo e nas juntas. A sombra muda de matiz, não vai só para o preto.
4. **Textura pequena, sem filtro.** Vizinho mais próximo; metade espelhada; braço e perna de um lado servem aos dois.
5. **O olho recebe mais resolução.** Contorno escuro, branco, íris com três tons, pupila, um brilho grande e um pequeno, pálpebra grossa.
6. **Garras, chifres e tufos são cones** de quatro lados.
7. **A pose exprime.** Sem expressão facial separada: tronco, cabeça, orelhas e cauda contam a emoção, com a cauda atrasada em relação ao corpo.

## Criar outro mascote

1. Escreva em uma frase: animal ou objeto + ideia exagerada + três cores.
2. Copie `bandeiro.py`, troque o nome e ajuste `osso` (esqueleto) e `tubo`/`cone` (peças). `par=True` cria os dois lados.
3. Pinte cada peça com uma função que recebe `Tinta`: `cor` aplica uma rampa, `sombra` escurece, `plano` serve para olho e marca.
4. Escreva as animações como função de 0 a 1 (ciclos) ou com `chaves` (golpes). O chão é acertado sozinho; `salto` levanta.
5. Rode `gerar.sh` e **olhe a prova**. A conferência vê estrutura, chão e simetria, não beleza nem peças que se atravessam.

## A partir de uma arte pronta

1. Guarde a arte em `refs/nome.png`. Ela manda; a prancha só completa o que ela não mostra.
2. Gere duas pranchas no Codex, com a arte anexada (`codex exec -i arte.png`): **volta** (frente, 3/4, perfil e costas, mesma escala e chão, braços abertos) e **detalhe** (cabeça, mão, pé, acessórios). Salve como `refs/nome_volta.png` e `refs/nome_detalhe.png`.
3. Confira a prancha contra a arte antes de medir: o gerador de imagem pode inventar ou trocar peças de lado.
4. Escolha a escala (no Anubitie, 300 px = 1 unidade) e tire as posições em pixels: x e y da vista de frente, z do perfil.
5. Rode `bash mascotes/comparar.sh nome` (depois de `medir.py`) e corrija até a silhueta bater nas quatro vistas.

Recursos para isso: `placa` faz pano ou lâmina com `verso` de outra cor; `t.borda[i]` pinta barra na borda i; `pendura` mantém pratos e lanternas a prumo; `livre=True` marca peça que existe só de um lado; `max_tri` sobe o limite para personagem com muitos acessórios.

## Pós-produção: cel shading e sprite

`python mascotes/filtro.py nome` gera `nome_filtro.html`: abre no navegador, sem internet, e mostra o 3D original, o cel e o sprite. O sprite é um **filtro sobre o 3D em tempo real**, não uma folha de imagens.

1. **Cor sem luz:** a textura é repintada com `Tinta.chapada = True`; quem ilumina é o shader. Usar a textura normal somaria duas sombras.
2. **Cel:** três tons (sombra, base, brilho), sombra projetada e contorno. A luz fica presa à câmera, então vem sempre do mesmo lado da tela.
3. **Sprite:** desenha em até 4× a resolução final e cada pixel recebe a cor **mais frequente** do bloco, nunca a média, que borra. Detalhe raro, como o olho, pesa mais (alfa da textura chapada).
4. **Acabamento:** sombra votada em área maior para não chuviscar, contorno de 1 pixel, paleta de 16 a 48 cores, 8 direções e animação a 8 ou 12 quadros por segundo.

Para levar ao jogo: exporte também a textura chapada e refaça os passos 1 a 5 dos shaders no motor.

## Erros já cometidos

- Dourado e creme pintados no tom mais claro estouram e somem os detalhes: o tom principal deve ser o do meio da rampa.
- Barbatana só de perfil vira um risco vista de trás: cruze com uma placa de frente.

- Pelo em tracinhos densos virou "chuva" na tela: use poucos tufos.
- Ao tombar o quadril, a cauda ficou em pé: gire os ossos dela no sentido contrário.
- Braços erguidos à frente taparam o rosto na vitória: abra para os lados.

## Originalidade

Não copie nome, marca, silhueta ou combinação de cores de personagem existente. Antes de publicar um mascote, compare-o com os conhecidos em uma busca por imagem.

## Linhas evolutivas (Starters de Kronasta II e Dobrinco)

12 mons em três linhas: Túneis (`torrim`, `furatoca`, `riscatu`, `barrancor`), Cais (`boiote`, `remisco`, `bicavela`, `rebocare`) e Pomar (`graofo`, `saltisco`, `girafulo`, `semevento`).

Mais a linha do Dobrinco, dobermans de papel dobrado: `dobrinco`, `dobrim`, `dober`, `dobracula`. No visualizador ela aparece como "Papel", rótulo provisório.

E duas crianças de pipa, sem linha ainda: `rabbito` (coelho) e `rai` (Rai / Saber, dentes-de-sabre). Foram medidas direto na ficha da arte (`refs/*_ficha.png`), que já traz frente, perfil e costas; `refs/*_volta.png` é a montagem dessas vistas.

| Arquivo | Para quê |
| --- | --- |
| `anima.py` | Movimento: pés plantados (cinemática inversa), ritmo das cenas, molas e peças que dobram ao tocar o chão |
| `tira.py` | Tira de quadros sem Blender: `python mascotes/tira.py saida.png rai queda giro=60` |
| `flutua.py` | Mede se um acessório levanta o corpo e se o laço emenda |
| `corpos.py` | Olho, garras, dedos, boia, cauda, esqueleto e as 6 animações prontas de bípede (`anima_bipede`) e quadrúpede (`anima_quadrupede`) |
| `cais.py`, `pomar.py` | Cores e peças que só a linha usa: chapéu, vela e onda; folha, bico e pata |
| `medir.py nome ALTURA saida.png` | Põe uma régua sobre `refs/nome_volta.png` e grava `refs/nome.json`, usado por `comparar.sh nome` |
| `dobra.py` | Peças da linha do Dobrinco: orelha dobrada, fita de papel, flor de cordão, `rede` (cordão projetado sobre o peito) e `segura` (braço com arma) |
| `pipa.py` | Varetas, esferas, remendo, laço de rabiola, gomo de flor e a flor de cerejeira |
| `colecao.py` | Junta os 18 visualizadores em `starters_filtro.html` |

Para um mon novo: prancha em `refs/`, `medir.py`, script com as medidas lidas na régua, `gerar.sh`, `comparar.sh`, `filtro.py`.

- `dz` no `Mascote` é a profundidade, na régua, do eixo em que o corpo gira. Assim as medidas do perfil entram sem conta.
- A prancha pode inventar coisas: a do Riscatu trouxe protetores de orelha que a arte não tem. A arte manda.
- Cauda no plano do perfil some de frente: use `gira_y` para virá-la para o lado.
- Pintura vale para frente e costas: limite marcas com `t.u < .5`.
- Emblema assimétrico (a onda) não pode ir na textura espelhada: use `emblema`, uma placa à parte.
- Arma na mão: osso filho da mão, com o rumo calculado em cada pose (`segura`, em `rebocare.py`).
- Arma longa apoiada: o ponto mais baixo do modelo é que toca o chão, então uma ponta abaixo dos pés deixa o mon no ar, e o validador não acusa. Confira a altura do pé e da ponta em cada animação. Vale também para a capa ao ajoelhar.
- O mesmo vale para a rabiola: na queda e nos golpes, estenda `cauda1` (`extra=`) para ela não levantar o corpo.
- Cordão fino pintado sai tremido: modele com `rede`.
- Mon sem corpo (Dobrinco): esqueleto e animações próprios com `fecha`, e `min_tri` menor no `Mascote`.
- Peça larga em volta da perna (casaco, saia) precisa de folga, senão a calça atravessa.

## Movimento

- **Olhe a tira antes de aprovar:** o validador não julga movimento. Rode `tira.py` de lado (`giro=90`) e em 3/4 (`giro=60`), e depois `flutua.py`.
- **Todo golpe e toda queda têm quatro tempos:** antecipa, acelera, bate, assenta. Em `cena`, o terceiro valor é o ritmo de chegada: `cai` (acelera com a gravidade), `bate` (chega seco), `suave`.
- **Derrota nunca é pose esticada.** Quadrúpede: leva o golpe, cambaleia, as patas da frente cedem, tomba de lado, quica pouco e a cabeça assenta por último. Bípede: joelhos primeiro (ou senta, se cai de costas), depois o corpo.
- **Pé no chão é com `pes(...)`**, não girando coxa e canela. O corpo desce com `baixa` e os joelhos se resolvem sozinhos.
- **Cauda, orelha e pano:** dê a pose geral; o atraso vem das molas (`MOLA` em `corpos.py`).
- `anima_quadrupede`: `queda` (`lado`, `barriga`), `marcha` (`trote`, `passo`), `nuca` (menor em quem já anda de cabeça baixa), `rabo` (rabiola que pende), `deitado` (ajuste da pose final).

## Animação a partir de prancha

O Codex desenha as poses; o código anima. A prancha dá silhueta e peso; o ritmo, os pés no chão e as molas continuam em código, sem captura de terceiros.

1. Escreva `dex/pranchas/NNN_ataque.pedido` (copie o do 030 para bípede, o do 039 para quadrúpede). Anexe a arte e o perfil do 3D atual: `codex exec --skip-git-repo-check -s workspace-write -C pasta -i arte.png -i perfil3d.png - < pedido`. São seis poses em fila, perfil olhando para a direita, mesma escala, mesmo chão, numeradas.
2. Confira contra a arte: peça inventada, lado trocado ou pose fora de perfil pede outra prancha.
3. No script do mon, escreva `def golpe(Z, pn)` (quadrúpede: `Z, pn, P`) que devolve `cena(...)` e passe `cenas=dict(ataque=golpe), tempos=dict(ataque=1.4)`. Só a animação citada muda.
4. `python prancha.py saida.png 030_alvacordo ataque 0,.31,.39,.50,.65,.90` põe a prancha em cima e o 3D nos mesmos momentos embaixo. Corrija até bater; depois `tira.py` e `flutua.py`.

- `rola(m, pose, 'D', 90)` torce o antebraço: sem isso a lâmina do Alvacordo ficava de lado e sumia no perfil.
- `mira(m, pose, 'D', cima, frente, 'espada', D, rumo, gira)` aponta braço e arma em direções do mundo, já descontando o giro do corpo. Use em estocada e corte: com `aponta`, o florete saía torto quando o tronco virava. `gira` mostra a lâmina de chapa no perfil.
- O que pende das costas (vela, espelho) gira com o tronco e passa na frente do rosto. Dê ao osso o giro contrário, como em `033` e `037`. Confira o nome do osso: nome errado é ignorado sem aviso.
- Pés flutuando com o corpo empinado: alguma peça (a nuvem da cauda do Azultor) tocou o chão e empurrou tudo para cima. Erga a peça.
- Cada mon pede um golpe próprio: estocada, corte de foice, empinada, bote. Repetir o mesmo golpe tira o caráter.
- Pata erguida demais cobre o rosto. Some os giros de `quadril`, `tronco` e `braco`: perto de -90 a pata já está na horizontal.
- A pose funda e a do impacto pedem uma segunda chave quase igual logo depois; é a pausa que dá peso.

### Andar por prancha

Seis poses do ciclo: contato, peso e passagem, e as mesmas três do outro lado. Copie `030_andar.pedido` (bípede) ou `039_andar.pedido` (quadrúpede). Nos quadrúpedes o Codex repete a pata de cá nas poses 4 a 6: use a silhueta e deixe a alternância com o código.

- `cenas=dict(andar=f)`, onde `f(Z, pn)` devolve uma função do tempo `t` de 0 a 1 que emenda em si mesma: só `sin` e `cos` de voltas inteiras.
- `pisa(t, comp, alto, apoio, calc, bico, pende, lado)` faz um pé: bate o calcanhar, assenta, sai pela ponta, passa com o joelho alto. O outro pé usa `t + .5`; quatro patas usam 0, .25, .5 e .75.
- Passe os pés por `pn.rola(...)`. Sem isso o pé desliza quando rola do calcanhar para a ponta.
- O corpo desce logo após o contato e sobe na passagem: `baixa` com `cos(4 * pi * (t - .11))`. O tronco gira contra o quadril.
- `python pisada.py nome` mede o escorregão e dá a velocidade, em alturas do mon por segundo. O jogo precisa mover o mon nessa velocidade, senão os pés patinam.
- Cajado que apoia: `procissao`, em `037`, acha a altura da mão que deixa a ponta parada no chão.

### Lote já animado: receita curta

- `cenas.py` tem o andar pronto para afinar: `marcha(m, comp, alto, ...)` para dois pés e `marcha4(...)` para quatro. `braco` diz onde vão os braços e `mais` soma capa, saia ou cauda.
- O ataque é sempre próprio: seis poses da prancha dentro de `cena(...)`. Exemplos: `054` (marretada), `055` (aríete), `063` (palma), `066` (investida), `070` (montante), `056` (desaba), `051` (bicada).
- Arma na mão: `empunha(m, pose, cD, fD, rumo, cE, fE, arma, D)`, com x positivo sempre para fora. No `mira` puro, o rumo da arma tem x positivo para a esquerda do mon.
- Mudou a pose de espera com `troca`? Dê também `dano` e `queda` que comecem dela (`cena((0, guarda()), ...)`) e some `guarda()` ao `Z` do ataque. Sem isso a arma pula no primeiro quadro.
- Quem voa também aceita `cenas`: `anima_voa(..., cenas=dict(ataque=f))`, com `f(Z)`. Cambalhota: gire o primeiro osso e compense `pos` para rodar em volta da barriga (`060`).
- Braço, manto ou pingente mais baixo que o pé levanta o mon inteiro: `pisada.py` diz `NAO TOCA` ou `flutua.py` acusa.
- `chapa` já se orienta sozinha; em `molde` ou `tubo` que dobra para dentro (capuz), use `m.pecas[-1]['solido'] = True`. No verso da `chapa`, `t.c` vale 1 e `t.beira` vale 0.

## Proporção sem remodelar

`proporcao(m, {osso: escala}, {osso: deslocamento})`, em `corpos.py`, muda o tamanho de cada parte em volta da junta e leva os ossos filhos junto. Chame depois de modelar e antes de `anima_*`. A pintura não muda, porque continua lendo a forma original (`P0`), e a altura total fica igual.

- Herói alto: cabeça 0,8, coxa e canela 1,2 em y, e pernas afastadas pelo deslocamento de `canela` e `pe`.
- Fera baixa: pernas 0,88 em y, mais grossas em x e z, e `canela` e `pe` deslocados para trás.
- Meça antes na prancha: quantas cabeças de altura, onde fica o quadril, largura do ombro contra a do quadril.
- Confira depois com `flutua.py` e `foto.py saida.png nome pose=espera`. O repouso fica de braços abertos e engana na comparação.

## Acervo das 501 formas (`dex/`)

As artes estão em `refs/soulmons-501/`. Cada mon vira `dex/NNN_nome.py`, com o número do acervo. Feitos em `dex/`: 001, 002, 004, 005, 008, 009, 010, 011, 015, 024, 027, 029 (lote 1), 030, 032, 033, 034, 037, 039, 040, 046, 047, 048, 049 e 050 (lote 2), 051, 052, 054, 055, 056, 058, 060, 062, 063, 066, 070 e 072 (lote 3, já com ataque e andar próprios), 075, 077, 078, 079, 080, 081, 092, 093, 094, 095, 096 e 097 (lote 4), 098, 099, 100, 101, 102, 103, 104, 105, 106, 114, 115 e 117 (lote 5). Já existiam na pasta de cima: Rabbito (028), Dóber (085), Dobrácula (086), Dobrim (087), Dobrinco (088), Rai (168), Torrim (949), Boiote (950) e Grãofo (951). Lote 6: 118, 119, 120, 126, 127, 128, 129, 130, 131, 132, 135, 146. Lote 7: 147, 149, 151, 152, 153, 154, 155, 156, 158, 162, 163, 164. Lote 8: 165, 166, 167, 169, 170, 172, 176, 177, 178, 180, 184, 186. Lote 9 (só `_vivo`, ver TUTORIAL_ESTILO.md): 187, 188, 189, 191, 193, 195, 196, 198, 199, 200, 201, 202, 203, 204, 205, 207, 209, 212, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 226, 227, 228, 229, 230, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 244, 245, 248, 250, 251, 252, 256, 257, 265, 267, 268, 271, 272, 273, 274, 275, 276, 278, 282, 286, 288, 289, 290, 291, 292, 293, 295, 297, 298, 300, 301, 305, 306, 308, 309, 310, 312, 314, 318, 319, 321, 323, 325, 326, 327, 328, 329, 330, 331, 333, 337, 338, 339, 343, 345, 347, 350, 351, 353, 354, 355, 356, 362, 363, 365, 366, 367, 370, 371, 374, 376, 377, 378, 379, 381, 384, 385, 386, 387, 388, 389, 390, 391, 392, 398, 401, 402, 403, 404, 405, 411, 413, 414, 417, 418, 419, 420, 421, 423, 424, 425, 426 e 427. Fora do índice: 962 a 965 (linha dos sinos) e 966 a 968 (lordes das trevas).

1. `python mascotes/cores.py 001`: cores dominantes da arte.
2. `python mascotes/regua.py saida.png 001:.47,.07,1,.46`: recorta frente, perfil e costas da prancha e põe a régua (altura da frente = 1).
3. Escreva o script e rode `python mascotes/dex/NNN_nome.py`.
4. `python mascotes/foto.py saida.png NNN_nome`: prévia com textura, sem Blender (`poses=1` mostra as animações).
5. `tira.py`, `flutua.py` e `filtro.py` aceitam `NNN_nome`. `colecao.py dex` monta o índice `dex_filtro.html`, que abre os visualizadores de `dex/`.

`voo.py` traz o que é próprio de pipa e de quem voa: `pipa` (corpo em losango), `folha`, `pena`, `pano`, `varal`, `rabiola`, `espiral` e `anima_voa` (6 animações; ossos `asa` e `ponta` batem, `fita...` e `cauda...` arrastam).

**Rosto de bicho não sai de elipses.** Empilhar `tubo` na cabeça vira uma bola. Amplie o rosto da arte (3/4 e perfil) antes de modelar e use `molde` (`voo.py`), que esculpe cada anel ponto a ponto: testa, órbita, focinho e queixo. Olhos, listras e boca são polígonos copiados da arte com `poli`. Compare de perto com a arte antes de dar por pronto. Exemplo: `dex/015_nevagume.py`.

**Olhos.** Use `olhar` (`voo.py`), não `olho`, nos mons do acervo: íris grande de dois tons, cílio e pupila redonda. `bravo` inclina, `palpebra` menor que 1 fecha por cima (bravo ou confiante) e `branco=False` serve para olho todo colorido. Cada mon tem o seu; copie o formato da arte.

**Mon trabalhado pede volume, não pintura.** Armadura, penas, saia e vela de quem é majestoso na arte são peças com espessura, em camadas. As ferramentas estão em `armadura.py`: `chapa` (placa a partir de uma grade de pontos), `metal` (filete e quina clara), `friso` (debrum em relevo), `lamina` (pena ou pétala com quilha), `braceleta`, `mecha` e `fita_pelo` (pelo), `no_laco` (nó de corda), `cana` (bambu). Nesses mons a textura é 1024x512 e o limite sobe para 5500 ou 6500 triângulos; os simples seguem em 512x512 e até 3000. Exemplos: `dex/030_alvacordo.py` e `dex/033_cavaleiro_do_retrato.py`.

**Proporção também é detalhe.** Cabeça e ombros grandes demais deixam um herói com cara de boneco. Compare a altura da cabeça e a largura dos ombros com a arte.

Famílias: `anaconda.py` (cabeça e pele das serpentes do retrato), `azulao.py` (aves de papel), `chapeleira.py` (077 e 078: cabeça, cartola, salto, losangos) e `etrusco.py` (092 e 093: cabeça de lobo, orelha, juba, trança). Em `voo.py`: `cobra` (corpo de serpente), `lua` (faixa em arco) e `anima_rasteja`. Saia ou fita que encosta no chão levanta o mon: rode `flutua.py` e gire o osso com ângulo x positivo, que leva a ponta para trás.

**Espelho.** O retrato do Cavaleiro (033) reflete o próprio mon. `espelho.py` faz duas coisas: pinta o reflexo no vidro (parado, aparece em qualquer programa) e passa ao visualizador os dados da segunda câmera, que refaz o reflexo a cada quadro. No jogo, o motor precisa fazer o mesmo: ler `extras.espelho` no material do `.glb` (retângulo `uv` do vidro, `centro`, `alto`, `larg`, `giro`, ossos `fora`), desenhar o mon de frente, invertido, numa textura e mostrá-la nesse retângulo.

**Lote 4: o que veio de prancha e o que não veio.** Os créditos do Codex acabaram no meio. Têm prancha: ataque e andar de 077, 078, 079 e 093, e o ataque de 092. O resto foi animado direto em código e traz `# sem prancha` no script. Os pedidos ficaram em `dex/pranchas/*.pedido`.

**Lote 5, primeira versão: tudo sem prancha (o lote foi refeito; ver o método da pele abaixo).** Ataque e andar foram feitos em código a partir das poses do concept (`# sem prancha`). Famílias novas: `noctiluna.py` (102, 103, 104: cabeça-pipa, luas, pingente), `gamba.py` (098 a 101: focinho de fósforo, cruzeta, cauda anelada) e `couraca.py` (105 e 117: malha, punhos, caras em relevo, capa dupla).

Ferramentas novas:
- `gamba.fios(m, lista)`: corda esticada entre dois ossos em todo quadro (duas metades que se apontam).
- `corpos.nivela(m, osso)`: o giro do osso nas poses vale no mundo, não na mão. Serve para escudo e estandarte ficarem em pé.
- `voo.inclina` e `voo.desloca`: giram ou mudam de lugar peças já modeladas sem estragar a pintura.
- Em `tubo`, `giro` também gira o espelho da pintura: rosto num corpo de 8 lados sai torto. Use `molde`.

**`aumenta(..., plano=True)`.** Use em modelo novo quando ampliar uma cabeça que já tem olhos pintados. Sem isso, a pintura fica no lugar antigo e o olho sai deslocado.

## Método da pele contínua (obrigatório nos próximos)

Nasceu do estudo de sete modelos de jogo comerciais, usados só como referência de construção. Neles o corpo é uma malha única: no modelo infantil, 92% dos triângulos estão no mesmo pedaço. Os nossos eram 60 a 163 pedaços soltos, com o maior em 2% a 8%, e por isso as juntas sumiam e a silhueta ficava básica.

1. `pele.py`: descreva o corpo em gomos (`p.gomo(nome, pontos, ossos)`), que se fundem numa pele só, com pesos de até três ossos. `p.faz(pinta, foco)` gera malha e pintura; rosto e mãos vão no `foco`. Chame antes de `proporcao`.
2. Membro é grosso, fino, grosso. Ombro e coxa nascem do tronco. Mãos, pés e garras são exagerados.
3. Armadura vai por cima, em poucas peças grandes e curvas (`couraca.py`): `veste` (chapa que acompanha o corpo), `cupula` (ombreira), `sino` (greva, manopla, bota que abre) e `capa_longa`.
4. Olhe a silhueta em preto antes da textura. Se não der para reconhecer o mon, falta forma, e pintura não resolve.
5. Assimetria da arte é silhueta: ombreira direita maior, cacho gigante de um lado, asa que sobe.

**Figura feminina (077 e 078, `chapeleira.corpo_dama`).** Pernas longas que afinam até o tornozelo, cintura bem mais estreita que o quadril, ombros e braços finos, saia que começa no quadril e deixa a perna aparecer, punhos e tornozeleiras justos. Na espera, base aberta, quadril inclinado para um lado e tronco para o outro. Joia larga ou saia que nasce na cintura apaga tudo isso.

**Espiral e desenho assimétrico:** a textura dos tubos é espelhada ao meio, e a espiral vira alvo. Use `espiral_plana`, que é uma chapa.

**Lote 6: módulos de família.** `feras.py` (olho pintado na régua, pata com garras, nó de corda, flâmula com pegada, pano de dois lados), `lupunhal.py` (128 a 131: cabeça de lobo, arcos de bambu, trança, adaga), `lumicerno.py` (127 e 132: cabeça de cavalo, elmo com janelas, crina, peitoral, casco) e `cordeiro.py` (120 e 126: losango, remendo, pingente, leque, floco de lã). `anima_rasteja` agora aceita `cenas`, como as outras.

- Pintura de chapa também é espelhada entre a frente e o verso: `t.u > .54` escurece a borda da frente, não o forro. Forro de outra cor é `pano2` (duas chapas).
- Disco (orelha redonda) é um tubo curto com `tang` fixo nos dois lados; sem isso, o anel que volta vira farpa.
- Perna muito curta ainda precisa de malha nos dois ossos (`[(o0, 0), (o, 1)]`), ou o validador reprova.
- Serpente derrotada: o pescoço dobra para a frente e o queixo desce até perto do chão. Tombada de lado, a cabeça fica no ar.

**Adulto e majestoso não podem ter cara de criança (119, 130 e 131, refeitos).** A primeira versão foi recusada por isso. Meça a cabeça no traço de frente e de perfil do concept, não na arte colorida:

- **Cabeça:** nos adultos do lote ela vale de 0,12 a 0,22 da altura total. Passou disso, encolha a cabeça antes de mexer em qualquer outra coisa.
- **Olho:** fenda inclinada debaixo de uma sobrancelha com volume (`palpebra=.42`, `bravo=.42`), íris pequena. Olho alto e redondo só em criança.
- **Focinho:** comprido, em cunha, com a testa baixa quase na mesma linha. `lupunhal.fera` é a cabeça de lobo adulto; `lupunhal.cabeca` fica para as crianças (128 e 129).
- **Elmo:** testa em V por cima da fenda acesa, em chapa separada, e máscara de queixo também separada. Só pintura num capacete redondo não dá expressão.
- **Manto e casaca:** `ponta` (lança larga) em duas ou três fiadas, com a mais larga perto de 0,8 da altura; `pano_f` faz a barra creme contínua. A casaca abre para o lado e para trás, para a perna aparecer; de frente, vira calça.
- **Placas das pernas:** uma peça comprida em losango (`bicuda`) por segmento, em vez de várias pequenas, que viram picote no sprite.
- Saia ou casaca comprida precisa girar para trás no agachamento, ou atravessa o chão.

**Lote 7: o que ficou de aprendizado.** `vespergume.py` guarda a família de 152, 153 e 156 (cabeça de morcego-raposa, lâminas de osso, orelha de vela, tufos).

- **Seis pernas (158):** os ossos `meia`, `meia2` e `meia3` são o par do meio. `anima.Pernas` planta esse par sozinho, junto com a pata de trás do outro lado, e isso dá a marcha em tripé. Com `marcha4`, use `fase=(.0, .5, .0, .5)`.
- **Compare com as três vistas do concept, não só com a arte (151, 154 e 164, refeitos).** A primeira versão dos três foi recusada: rosto perdido, corpo oval, sem silhueta. Ponha frente, perfil e costas do 3D em repouso ao lado do traço, na mesma altura, e meça as larguras (ombro, cintura, quadril, pé, cabeça) em fração da altura antes de detalhar.
- **Balão redondo (154)** é uma esfera inteira num osso só, com varetas calculadas na esfera (`sup(giro, latitude)`). Dividida entre quadril e tronco, ela entorta.
- **Máscara com rosto por baixo (151):** a máscara é uma chapa facetada escura (`mascara`), com fio claro fino só na borda; nariz, boca e queixo ficam na pele e ocupam uns 40% da cabeça. Pintar tudo num volume só dá cara de bicho.
- **Boxeador (164):** a silhueta vem da coxa larga, da ombreira que passa do ombro, da luva com três faixas grandes e da guarda assimétrica (uma luva alta, outra baixa). Não invente peça que a arte não tem: joelheira e tornozeleira saíram.
- **Mão perto da coxa na pose de repouso vira uma pele só** e estica no golpe (luvas da 164). Modele o braço aberto e deixe a pose trazer a mão para perto.
- **Orelha presa em cabeça de placas (156):** a base entra uns 5% para dentro da máscara e o osso gira pouco (até 9 graus), ou abre uma fresta.
- **Arma com desenho de um lado só** (a lua do cajado da 151): com o cabo em repouso para +z, desenhe no plano x-z. Assim ela fica de frente para a câmera quando o cajado sobe.
- **Boca aberta sorrindo** é um polígono com o canto mais alto que o meio. Só escurecer o lado de baixo do focinho parece raiva.
- **Mecha pequena repetida vira dente** (penas da testa da 163): abaixo de uns 5% da altura, pinte em vez de modelar.

## Do lote 8 em diante: medir o desenho antes de modelar

Passo a passo com imagens e exemplo completo: [TUTORIAL.md](TUTORIAL.md).

Para aproximar um mon pronto do estilo dos concepts novos, e para a flora: [TUTORIAL_ESTILO.md](TUTORIAL_ESTILO.md).

Decisão da pessoa dona do projeto. **Polígonos: 1.500 nos pequenos até 8.000 nos detalhados** (vale no lugar da tabela antiga, de 600 a 1.250).

1. Pranchas pelo Codex, quando houver créditos: corpo inteiro em frente, perfil e costas, e cada peça importante em cor, normal (direção das faces) e profundidade.
2. Medir no desenho as alturas e larguras de cabeça, ombro, cintura, quadril, mãos e pés, em fração da altura, e usar esses números no script.
3. Encaixar a cabeça na linha do perfil antes de pintar o rosto.
4. Cabelo em mechas; roupa e armadura de dentro para fora; acessórios por último.
5. Comparar frente, perfil e costas do 3D com o traço, lado a lado, antes de mostrar.

**Lote 8, o primeiro com este método:** 165, 166, 167, 169, 170, 172, 176, 177, 178, 180, 184 e 186. As pranchas do Codex (cor, normal e profundidade nas três vistas) estão em `dex/pranchas/NNN_volta.png`.

- `python prancha.py regua NNN`: a prancha com régua (altura = 1), para ler as medidas. No perfil da prancha o mon olha para a esquerda: z = −x da régua.
- `python prancha.py contra NNN`: o 3D ao lado da prancha, com a coincidência da silhueta em cada vista. Serve para achar o que está fora do lugar, não como nota: chão desenhado e rabiola em outra pose baixam o número.
- `medidas.py`: peças feitas a partir de medida: `membro` (manopla e greva), `rabo` (cordão em vários ossos), `vela`, `tufo`, `laco2` e uma `lamina` que afina na ponta. `sakura.py`: a família do Rai.
- Bola ou guizo pendurado na frente do corpo encosta no chão antes das patas e o mon anda sem pisar: rode `pisada.py`.
- `colecao.py dex` agora gera só um índice leve, que abre os `dex/NNN_nome_filtro.html` ao lado. Um arquivo único passaria do limite de 100 MB do GitHub. Leve a pasta `dex/` junto com ele.

- **Carinho:** gerar um mon apaga o clipe `carinho` dele. Depois de gerar, rode `python mascotes/carinho.py --grava <nome>`. O uso no jogo está no começo do script; `carinho_ver.py` faz a folha com o tamer.
