# Tutorial: criar uma personagem pelo método do mordomo

Do desenho ao modelo 3D animado, passo a passo, com o **Riscárion** (184) de exemplo. Todas as imagens saíram do modelo real, `dex/184_riscarion.py`.

O método vem do [vídeo do mordomo 3D, de shisuna_lab](https://x.com/shisuna_lab/status/2136360714386514145). A ideia central: **não modelar de olho**. Primeiro o desenho vira medida; depois a medida vira modelo; no fim, o modelo volta para cima do desenho e o que sobrou de diferença é corrigido.

![As cinco etapas do Riscárion](tutorial/3_etapas.jpg)

## Se você só quer pedir para uma IA fazer

Copie, troque o que está entre colchetes e anexe a arte:

> Leia `mascotes/TUTORIAL.md` e `mascotes/GUIA.md`. Crie o 3D de [número e nome], usando a arte em anexo. É [um bípede adulto / uma criança / um quadrúpede / um voador]. Siga as etapas na ordem: prancha pelo Codex, medidas, corpo, rosto, roupa de dentro para fora, acessórios, comparação nas três vistas e animação. Use de [1.500 a 8.000] triângulos. Antes de me mostrar, compare frente, perfil e costas com a prancha e corrija. Me mostre a comparação e a tira do ataque e do andar. Não envie nada ao GitHub sem eu pedir.

O seu papel é julgar três imagens: a **prancha** (etapa 1), a **comparação** (etapa 7) e a **tira de animação** (etapa 8).

## Os passos do vídeo e os nossos

| No vídeo | Aqui |
| --- | --- |
| Corpo inteiro em várias direções | Etapa 1: frente, perfil e costas numa prancha |
| Cor, normal e profundidade de cada peça | Etapa 1: as três linhas da prancha, de corpo inteiro. Peça complicada ganha prancha própria |
| Ler a direção das faces e a profundidade | Etapa 2 |
| Medir o desenho e virar número | Etapa 2 |
| Corpo sobre o esqueleto | Etapa 3 |
| Rosto a partir dos olhos, encaixado no perfil | Etapa 4 |
| Cabelo em mechas | Etapa 4 |
| Roupa em camadas, de dentro para fora | Etapa 5 |
| Acessórios por último | Etapa 6 |
| Cor tirada do desenho | Etapas 1 e 4 |
| (não faz parte dos passos) | Etapa 7, comparar; etapa 8, animar; etapa 9, conferir e exportar |

O mordomo tem 29.931 polígonos. Os nossos ficam entre **1.500 (pequenos) e 8.000 (detalhados)**, por isso o detalhe miúdo é pintado e só vira volume o que muda a silhueta.

## Antes de começar

- Python com `numpy` e `Pillow`, e Blender 5.3.
- Codex com geração de imagem, para as pranchas.
- Os comandos abaixo são para o **Git Bash**, dentro da pasta `mascotes`.
- A personagem precisa ser original. Escolha um número e um nome sem acento: `184_riscarion`.

## Etapa 1: a prancha

Uma imagem com três colunas (frente, perfil, costas) e três linhas:

- **Cor:** o que pintar.
- **Normal** (azul-violeta): para onde cada face aponta. Mostra as quinas e o que é plano ou redondo.
- **Profundidade** (cinza): o que está perto e o que está longe.

![Prancha do Riscárion](tutorial/1_prancha.jpg)

Salve este texto em `dex/pranchas/NNN_volta.pedido`, trocando só a segunda frase:

```text
Use a ferramenta de geração de imagem. A imagem anexa é o concept de uma criatura original minha. Gere UMA imagem PNG larga e salve como volta.png nesta pasta.

[Descreva em uma ou duas frases: o que é, idade, pose e em que mão fica a arma.]

É uma prancha técnica para modelagem 3D, com três linhas e três colunas, sem nenhum texto:
- Colunas: frente, perfil (olhando para a esquerda) e costas. Corpo inteiro, pose neutra, simétrica quando o desenho permitir. Mesma escala e mesma linha de chão nas nove figuras; olhos, ombros, cintura e joelhos na mesma altura. Cada figura ocupa quase toda a altura da sua linha.
- Linha 1: cor chapada, igual ao concept, sem sombra projetada, fundo cinza-claro liso.
- Linha 2: as mesmas figuras em mapa de normal (azul-violeta de frente, padrão de tangente), fundo azul-violeta liso.
- Linha 3: as mesmas figuras em mapa de profundidade (perto = branco, longe = preto), fundo preto.

Respeite o desenho anexo: proporções, rosto, roupa, marcas e acessórios. Não invente peças. Só faça essa imagem e termine.
```

Rode numa pasta vazia que tenha a arte e guarde o resultado como `dex/pranchas/NNN_volta.png`:

```bash
codex exec --skip-git-repo-check -s workspace-write -C pasta -i arte.png - < dex/pranchas/NNN_volta.pedido
```

**Confira antes de seguir.** O Codex pode inventar peça, trocar a arma de mão ou envelhecer e rejuvenescer o rosto. Se a prancha contradiz a arte, a arte manda: peça outra.

## Etapa 2: medir

```bash
python prancha.py regua 184                      # corpo inteiro: grava r184.png
python prancha.py regua 184 .74 1.02 -.16 .16    # só o rosto: grava r184_faixa.png
```

![Régua sobre o rosto](tutorial/2_regua.jpg)

A altura total vale **1**. Tudo é fração dela: no Riscárion o queixo está em 0,78, a ponta da crista em 1,0 e as orelhas abrem até 0,12 para cada lado.

Anote, na frente e no perfil:

1. Altura do queixo, ombro, cintura, quadril, joelho e tornozelo.
2. Largura da cabeça, ombro, cintura, quadril, mão e pé.
3. No perfil: ponta do focinho ou nariz, testa, nuca, peito e costas.
4. Tamanho da cabeça em relação ao corpo. Num adulto dos nossos ela fica entre 0,12 e 0,22. Passou disso, vira criança.

**Eixos do modelo:** `x` positivo é a esquerda da personagem, `y` é para cima e `z` positivo é para a frente. No perfil da prancha ela olha para a esquerda, então `z` é o número da régua com o sinal trocado.

## Etapa 3: o corpo

Não comece de um arquivo vazio. Copie o script pronto mais parecido e troque as medidas:

| Tipo | Copie |
| --- | --- |
| Bípede adulto com armadura | `dex/184_riscarion.py` |
| Bípede com manto e espada | `dex/165_conde.py` |
| Quadrúpede pequeno | `dex/186_riscaz.py` |
| Quadrúpede grande e majestoso | `dex/172_raisoberano.py` |
| Voador | `dex/167_rabiolava.py` |
| Seis patas | `dex/177_galhombra.py` |

O corpo tem duas partes. Primeiro o **esqueleto**, com a posição de cada junta:

```python
m = Mascote('Riscarion', (1024, 1024), 12000)      # nome, textura, limite de triângulos
bipede(m, (0, .500, 0), (0, .570, 0), (0, .775, -.004),            # quadril, tronco, cabeça
       (.106, .690, -.006), (.158, .565, -.010), (.196, .478, .010),   # ombro, cotovelo, mão
       (.056, .485, .0), (.098, .300, .012), (.122, .100, -.022))      # coxa, joelho, tornozelo
```

Depois a **pele**: gomos que se fundem numa malha só. Cada ponto é `(x, y, z, meia largura, meia fundura)`:

```python
p = Pele(m, 2500, .0086, .020)                     # 2.500 triângulos só para o corpo
p.gomo('coxa', [(.052, .480, .0, .050, .056), (.074, .420, .008, .050, .058),
                (.094, .340, .014, .037, .043), (.098, .300, .012, .032, .038)], 'coxa', .020)
```

O lado direito é espelhado sozinho.

- Membro bom é **grosso, fino, grosso**. Tubo reto parece boneco.
- Ombro e coxa nascem de dentro do tronco.
- Mãos, pés e garras um pouco exagerados leem melhor de longe.
- Figura feminina: cintura bem mais estreita que o quadril, pernas longas que afinam até o tornozelo, ombros e braços finos.
- **Teste da silhueta:** olhe o corpo de uma cor só, como na etapa 1 da primeira imagem. Se não dá para reconhecer a personagem, falta forma, e pintura não resolve.

## Etapa 4: a cabeça e o rosto

É onde a personagem é aprovada ou recusada. A ordem importa:

1. **Perfil primeiro.** Encaixe testa, focinho e queixo na linha do perfil.
2. **Volume do rosto:** sobrancelha, órbita e queixo são forma, não pintura.
3. **Olhos copiados da régua**, ponto a ponto, com `poli`:

```python
t.cor(LIMA, P_([(.013, .814), (.022, .828), (.046, .851), (.052, .842), (.044, .823), (.032, .814)]), luz=.60)
```

4. **Cabelo, juba e orelhas** em mechas pontudas: `tufo` e `lamina`, de `medidas.py`.

As cores saem da arte: `python cores.py 184` lista as dominantes. Cada cor vira uma rampa de três ou quatro tons, do escuro ao claro. Use o tom do meio como principal; o mais claro estoura.

- **Adulto:** olho em fenda inclinada sob a sobrancelha, íris pequena, focinho comprido, testa baixa.
- **Criança:** olho alto e redondo, focinho curto.
- Vire a cabeça a 45 e 90 graus antes de aprovar. Rosto bonito só de frente é o erro mais comum.

## Etapa 5: roupa e armadura, de dentro para fora

Ordem do Riscárion: gola, peitoral, cinto, saiote, joelhos, punhos, ombreira, capa.

| Peça | Função |
| --- | --- |
| Gola, cinto, greva, punho | `sino` (anéis em volta do membro) |
| Manopla entre duas juntas | `membro`, de `medidas.py` |
| Peitoral, aba, saiote | `chapa` (grade de pontos com espessura) |
| Chapa colada no corpo | `veste` |
| Ombreira | `cupula` |
| Capa, asa, vela | `vela` |
| Debrum e cordão | `friso` |

- Poucas peças grandes e curvas valem mais que muitas pequenas.
- Detalhe menor que 5% da altura: pinte em vez de modelar.
- Preserve a assimetria da arte. No Riscárion, ombreira de um lado e meia capa do outro.
- Deixe folga entre saia e perna, ou a perna atravessa ao andar.

## Etapa 6: acessórios

Arma, cauda, laços e guizos entram por último, cada um com seu osso. Arma é filha da mão; cauda e fita são divididas em vários ossos (`rabo`) para balançar com atraso.

Coisa pendurada não pode ficar mais baixa que os pés, ou a personagem inteira flutua.

## Etapa 7: comparar

```bash
python prancha.py contra 184                     # grava v184.png
```

![Comparação nas três vistas](tutorial/4_comparar.jpg)

Em cima a prancha, no meio o 3D, embaixo as silhuetas:

- **Cinza:** os dois coincidem.
- **Vermelho:** está no desenho e falta no 3D.
- **Azul:** sobra no 3D.

Corrija as manchas grandes de cabeça, tronco e pernas e rode de novo. A porcentagem que aparece no terminal **não é nota**: cauda, arma e capa em outra posição derrubam o número. No Riscárion o perfil deu 53% quase só por causa da arma e das rabiolas.

Só mostre para aprovação depois desta etapa.

## Etapa 8: animar

Toda personagem sai com seis animações: `espera`, `andar`, `ataque`, `dano`, `vitoria` e `queda`. São feitas em código, sem animação de terceiros. Ataque e andar são próprios de cada uma.

Todo golpe tem quatro tempos: **antecipa, acelera, bate, assenta**.

```python
return cena((0, Z), (.22, sobe), (.46, trava), (.50, coice, 'bate'), (.78, volta), (1, Z))
```

```bash
python tira.py tira.png 184_riscarion ataque quadros=7 giro=60 lado=320
python pisada.py 184_riscarion                   # os pés escorregam?
python flutua.py 184_riscarion                   # algo levanta o corpo do chão?
```

![Tira do ataque](tutorial/5_ataque.jpg)

- Pé no chão não escorrega. Abaixo de 5% está bom.
- Cauda, orelha e capa chegam depois do corpo.
- Duração entre 1 e 2,5 segundos.
- Derrota nunca é uma pose esticada: os joelhos cedem, o corpo desce, a cabeça assenta por último.

Para poses mais fortes, peça uma prancha de seis poses ao Codex. O processo está em `GUIA.md`, "Animação a partir de prancha".

## Etapa 9: conferir e exportar

```bash
python dex/184_riscarion.py                      # gera o .glb e roda o validador
bash gerar.sh dex/184_riscarion                  # o mesmo, mais a folha de prova no Blender
python carinho.py --grava 184_riscarion          # se o arquivo existir: repõe o clipe "carinho", que a geração apaga
python filtro.py 184_riscarion                   # visualizador: 3D, cel shading e sprite
python colecao.py dex                            # atualiza o índice dex_filtro.html
```

O validador confere a estrutura, não a beleza. "APROVADO" não substitui olhar as imagens.

## Lista final

- [ ] A prancha respeita a arte.
- [ ] A silhueta de uma cor só é reconhecível.
- [ ] O rosto parece com a arte de frente, a 45 e a 90 graus.
- [ ] Adulto tem cara de adulto.
- [ ] As costas foram olhadas, não só a frente.
- [ ] Frente, perfil e costas comparados com a prancha.
- [ ] Entre 1.500 e 8.000 triângulos.
- [ ] Seis animações, com ataque e andar próprios.
- [ ] `pisada.py` e `flutua.py` sem problema grande.
- [ ] Validador aprovado e folha do Blender vista.
- [ ] Clipe "carinho" reposto, se o projeto já tiver o `carinho.py`.

## Erros que já custaram refazer

| Sintoma | Causa | Correção |
| --- | --- | --- |
| Adulto com cara de criança | Cabeça grande e olho redondo | Diminuir a cabeça antes de tudo; olho em fenda |
| Rosto virou uma bola | Rosto pintado sobre esfera | Voltar ao perfil e esculpir testa, órbita e focinho |
| Personagem básica, sem silhueta | Peças pequenas e membros retos | Refazer a pele; poucas peças grandes |
| Bonita de frente, estranha de costas | Costas não comparadas | Etapa 7 nas três vistas |
| Anda sem encostar no chão | Guizo ou cauda mais baixo que o pé | Subir a peça e rodar `pisada.py` |
| Peça piscando | Duas superfícies no mesmo lugar | Afastar ou aumentar uma delas |

## E para personagens humanas?

A ordem das etapas é a mesma, e as pranchas servem do mesmo jeito. Mudam as peças: o rosto é medido a partir dos olhos, o cabelo é feito em mechas da testa para a nuca, e a roupa entra em camadas sobre o corpo pronto. As funções deste tutorial foram usadas nas criaturas do acervo. **O método completo, com prancha de normal e profundidade, ainda não foi testado numa personagem humana nossa.** As personagens de VTuber têm regras próprias em `docs/GUIA_PARA_AGENTES.md`.

Os detalhes de cada função estão em [GUIA.md](GUIA.md).
