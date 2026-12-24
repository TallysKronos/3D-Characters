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
