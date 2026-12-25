# Guia técnico: personagem B e o pipeline de VTuber 3D cel shading

Este guia explica o que foi feito, como e por quê, para que outra pessoa ou outro agente continue sem o histórico da conversa. Regras curtas de trabalho estão em [AGENTS.md](../AGENTS.md); o fluxo de produção e as fases, em [vtuber/FLUXO.md](../vtuber/FLUXO.md).

Estado em 24/12/2026.

## 1. Resumo

- **Objetivo:** criar personagens originais em 3D com cara de anime para usar como VTubers no Warudo.
- **Personagem atual:** "B, moletom". Mulher adulta, começo dos 20 anos, calma, de humor seco. Bob curto azul-marinho com camada interna menta, presilha de gato à esquerda dela, moletom creme largo com detalhes menta, short escuro, meia-calça e botas creme.
- **Método:** a malha é gerada por código Python no Blender, a partir de medidas lidas em desenhos de referência. Ninguém esculpe à mão.
- **Entrega:** `vtuber/personagem_b.vrm`, em VRM 0.x com MToon.

| Medida do VRM | Valor |
|---|---|
| Triângulos | 81.814 (meta própria: até 100 mil) |
| Tamanho | 17,1 MB |
| Materiais e texturas | 24 e 19 |
| Expressões | 52 do ARKit + 5 vogais, mais os presets do VRM |
| Ossos dos dedos | 30 |
| Física | 35 cadeias em 4 grupos |
| Altura | cerca de 1,62 m |

A segunda personagem, **Kael**, é a versão masculina e está em `kael/`. Veja a seção 9.

**O que nunca foi testado:** nenhum VRM foi aberto no Warudo. Física, espessura do contorno, sombra do MToon e rastreamento por câmera só foram configurados, não vistos.

## 2. Como rodar

Ambiente usado: Windows 11, Git Bash, Blender 5.3.0 (antes, 5.1.1), Python 3.14 com `numpy` e `Pillow`. Fora do Windows não foi testado. O `blender.sh` procura o 5.3 e depois o 5.1 na pasta padrão. Se o Blender estiver em outro lugar, defina a variável `BLENDER` com o caminho do executável.

Rode tudo na raiz do repositório, nesta ordem:

```bash
python pintar_roupa.py       # textura da roupa e desenhos alinhados
bash render.sh cabelo        # gera a personagem inteira e salva cabeca_v6.blend
bash vtuber/tudo.sh          # exporta a base, aplica forma.json, valida e gera as duas provas
```

`render.sh` aceita vários modos de uma vez e roda até três ao mesmo tempo (doze de uma vez esgotaram a memória):

| Modo | Saída | Serve para |
|---|---|---|
| `cabelo` | `v6_cabelo.png` **e `cabeca_v6.blend`** | Comparar cabelo e atualizar o .blend |
| `angulos` | `v6_angulos.png` | Ver oito ângulos |
| `rosto` | `v6_rosto.png` | Perfil, 45° e frente contra os desenhos |
| `expressoes` | `v6_expressoes.png` | Oito expressões em três ângulos |
| `corpo` | `v6_corpo.png` | Corpo sem roupa contra os desenhos, mão e pé |
| `roupa` | `v6_roupa.png` | Roupa contra os desenhos, mais closes |

> **Só o modo `cabelo` salva o .blend.** O exportador lê o .blend, não os scripts. Se você mudar um script e pular esse passo, vai exportar a versão antiga.

Outras ferramentas:

| Comando | O que faz |
|---|---|
| `python vtuber/validar_vrm.py arquivo.vrm` | Confere a estrutura do VRM |
| `python vtuber/medir_cabelo.py` | Sobreposição da silhueta do cabelo com os desenhos (**hoje não vale:** o render inclui corpo e roupa; esconda os dois no modo `cabelo` antes de medir) |
| `blender -b --factory-startup --python vtuber/fisica.py -- copia.glb pasta medir` | Simula a física do VRM (conta do UniVRM 0.x) num movimento de teste e mede o desvio de cada grupo; com `quadros`, grava as imagens. `vtuber/prova_fisica.mp4` compara antes e depois |
| `python limpar_blend.py --gravar` | Tira caminhos locais dos `.blend`; rode antes de cada commit |
| `Editor.bat` ou `python vtuber/editor.py` | Abre o editor de forma (sliders com prévia 3D) em `127.0.0.1` |
| `python vtuber/forma.py base.vrm forma.json saida.vrm` | Aplica os sliders sem abrir o editor nem o Blender |
| `bash critica/perto.sh nome` | Closes dos olhos e da boca em `critica/_nome.png` |

Resultado esperado do validador: `ESTRUTURA APROVADA: 0 erros, 0 itens ainda faltando`.

## 3. Mapa dos arquivos

```
desenhos (refs/, refs_b/, conceitos/)
   |-- separar_camadas.py, recortar_arte.py, recortar_gato.py, vtuber/bocas.py --> camadas/, refs/arte_*.png
   |-- pintar_roupa.py --> camadas/roupa.png, refs_b/pad_*.png
   v
cabeca_v6.py --(exec)--> cabelo_b.py, corpo_b.py, roupa_b.py
   v
cabeca_v6.blend --> vtuber/exportar_vrm.py --> vtuber/base.vrm (igual ao desenho; fora do git)
                    vtuber/forma.json (sliders) + vtuber/forma.py --> vtuber/personagem_b.vrm
                                                  |-- validar_vrm.py (estrutura)
                                                  |-- ver_vrm.py --> prova_vrm.png (expressões)
                                                  |-- poses.py --> prova_poses.png (deformação)
```

| Arquivo | Papel |
|---|---|
| `cabeca_v6.py` | Script principal: cabeça, olhos, boca, orelhas, materiais, controles e renders |
| `cabelo_b.py` | 35 mechas, touca, forro, casco e presilha |
| `corpo_b.py` | Corpo, mãos, pés, esqueleto e pesos |
| `roupa_b.py` | Moletom, capuz, cordões, short e botas |
| `pintar_roupa.py` | Textura única da roupa |
| `separar_camadas.py` | Separa olhos, sobrancelhas, nariz e boca do desenho de frente |
| `recortar_arte.py` | Recorta a arte do interior da orelha |
| `recortar_gato.py` | Recorta a presilha |
| `vtuber/bocas.py` | Lê os contornos das bocas desenhadas e grava `camadas/bocas.json` |
| `vtuber/exportar_vrm.py` | Escreve o VRM byte a byte, sem add-on |
| `vtuber/forma.py` | Sliders: lista, deformações e aplicação sobre o VRM base |
| `vtuber/forma.json` | Valores escolhidos no editor |
| `vtuber/editor.py`, `vtuber/editor.html` | Servidor local e página do editor |
| `*.pedido` | Texto exato usado para gerar cada imagem de referência |

**Histórico, não é preciso para gerar a personagem:** `cabeca_anime.py`, `cabeca_v2.py` a `cabeca_v5.py`, `cabeca_v6_antes_rosto.py`, `cabelo_b_v1.py`, `vtuber/fazer_v5.py` e as imagens `v2_*` a `v5_*`. O `fazer_v5.py` gerou a v5 aplicando substituições na v4; não rode de novo, porque sobrescreve `cabeca_v5.py`.

Os três scripts `*_b.py` **não rodam sozinhos**. Eles são executados com `exec` dentro de `cabeca_v6.py` e compartilham as mesmas variáveis globais. A ordem importa: cabelo, corpo, roupa. Cuidado ao criar nomes curtos, porque podem sobrescrever outro.

## 4. Coordenadas

É o ponto que mais causa erro. Quase tudo é escrito em pixels dos desenhos e convertido.

| Onde | Conversão |
|---|---|
| Cabeça e cabelo (desenhos 1254×1254) | `x = (px-626.5)/400`, `z = (600-py)/400`, `f = (645-px_perfil)/400` |
| Corpo e roupa (desenhos 1536×1536) | `CP(x, y, f) = (x*.011, -f*.011, -1.05-(y-254)*.011)` |
| Desenhos da roupa (1024×1536) | `x = px-511.5`, `y = py-24`, e no perfil `f = 506-px` |

- `f` é "para a frente". No Blender, a personagem olha para **-Y**, então `y = -f`.
- `x` positivo é a **esquerda dela**, que aparece à direita na imagem.
- Em pixels, `y` cresce para baixo.
- No VRM, 1 unidade vira 0,1 m, com a sola no chão, o rosto para **-Z** e a esquerda dela em **-X**.

## 5. Como cada parte foi feita

### 5.1 Referências
Foram geradas com o Codex (ferramenta de imagem), sempre passando a imagem já aprovada como entrada. O texto de cada uma está no `.pedido` ao lado. O comando tinha esta forma:

```bash
codex exec --skip-git-repo-check -s workspace-write -C refs -i refs/frente.png - < refs/perfil.pedido
```

A ordem importa: primeiro a frente, que manda em todas; depois perfil e 45°; depois bocas, olhos fechados, emoções e normal map; por fim conceito, cabelo, corpo e roupa.

**As imagens não concordam entre si.** O queixo, por exemplo, aparece em alturas diferentes em cada vista. A regra foi usar a frente como verdade, o perfil como segunda prioridade e o 45° como meio-termo.

### 5.2 Cabeça
- A malha é uma pilha de anéis com 88 pontos cada (`NS = 88`). Cada anel tem frente, lado e nuca, lidos das tabelas `LARG`, `FRENTE`, `NUCA` e `_p` (linha do perfil).
- `RECUO` controla quanto o perfil recua em relação ao desenho. Mantenha perto de zero: recuar deixa o rosto "chupado para dentro", que foi uma reclamação da pessoa dona do projeto.
- `bochecha()` dá volume à bochecha mexendo só na profundidade: o contorno de frente, os olhos, a boca e a linha do perfil não mudam. `forca` controla a bochecha baixa e `maca`, a região sob os olhos. Acima de `maca=.045` aparece um vinco abaixo do olho.
- Confira a forma do rosto com material cinza neutro: o cel shading esconde quinas e planos.
- Os olhos ficam num plano próprio (`OLHO`), curvo na horizontal e reto na vertical. Sem ele, o olho distante quebra em 45°.
- O exportador depende dos 88 pontos por anel. Se mudar `NS`, mude nos dois arquivos.

### 5.3 Sombra e contorno
- Dois tons, sem degradê. A luz passa por uma rampa constante.
- O normal map gerado por IA (`refs/normal_rosto.png`) entra **só nas normais**, para a sombra acompanhar o volume. A silhueta vem sempre das medidas.
- O atributo de vértice `sombra` pinta a sombra fixa sob o queixo.
- O contorno é uma casca invertida (modificador Solidify). No VRM vira o contorno do MToon, com uma textura que o desliga sob o queixo.

### 5.4 Olhos, boca e expressões
- Olhos, cílios, pálpebras e sobrancelhas são recortes do próprio desenho, em grades de malha com shape keys (função `peca`).
- A boca é uma malha entre dois contornos, o de cima e o de baixo (`FORMAS`). Cada expressão desloca esses contornos, então dá para sorrir e falar ao mesmo tempo.
- As 52 expressões usam os nomes do ARKit. As vogais são `fala_A` a `fala_O`. As emoções combinam outras expressões em `PRE`.
- `CALMA` abaixa a pálpebra em repouso. É ela que dá o olhar calmo.
- O olhar é por expressão, não por osso, porque os olhos são planos.
- Para testar no Blender: objeto **Controles**, aba *Object > Custom Properties*, valores de 0 a 1.

### 5.5 Cabelo
- Cada mecha é uma linha na lista `M_`: nome, cor (`N` marinho, `M` menta), afastamento e pontos com meia largura. Os pontos são lidos nos desenhos e projetados numa casca 3D em volta da cabeça.
- Vistas dos pontos: `F` frente, `B` costas, `L` e `R` lados, `X` posição direta no espaço.
- Cada mecha tem uma célula própria num atlas de textura, com fios e sombras em cunha. **O limite é de 31 mechas marinho**; há um `assert` para isso.
- Touca, forro e casco ficam por baixo e evitam que apareça pele nas frestas.
- A normal de cada mecha mistura a da própria fita com a da casca da cabeça. Só com a da casca, o contorno do MToon aparecia na frente e deixava manchas escuras.
- Na revisão v3, a sobreposição com os desenhos (medida com outro recorte) foi de 74,2 para 80,8% na frente, 61,0 para 61,2% a 45°, 72,6 para 72,0% no perfil e 86,9 para 89,3% nas costas.
- Sobreposição da silhueta da versão v2, na medição feita ao terminar o cabelo, antes de existir corpo: 92,2% frente, 88,0% 45°, 91,5% perfil, 93,1% costas.
- Não há faixa de brilho de propósito. Três versões foram testadas e pareciam uma fita colada (`BRILHO = False`).

### 5.6 Corpo
- Malha única, sem emendas: tronco, braços, mãos de cinco dedos, pernas e pés.
- As aberturas dos braços são buracos no tronco, costurados em anéis de 20 pontos. As pernas usam anéis de 24.
- Cada ponto nasce com um osso, e os pesos são difundidos pela malha. As juntas ficam em `JUNTAS`.
- Um `assert` garante que só a boca do pescoço fica aberta.
- Os pés não têm dedos, porque ficam dentro das botas.

### 5.7 Roupa
- Tudo é um objeto só (`Roupa`), com uma textura só (`camadas/roupa.png`, 2048×1024).
- A textura tem painéis: frente, costas, manga, capuz, short e bota desenrolados, mais amostras de cor chapada. Short e bota usam metade espelhada; a bota tem duas áreas (canos e pé), com folga entre elas para as linhas não vazarem de uma para a outra. **As funções de UV em `roupa_b.py` e as de pintura em `pintar_roupa.py` precisam combinar.** Se mudar uma, mude a outra.
- Os pesos vêm dos quatro pontos mais próximos do corpo e depois são suavizados. Botas, cordões e capuz têm regras próprias.
- A barra do short usa os mesmos pesos do primeiro anel da coxa (`ANEL_COXA`), e um forro escuro liga os dois. Assim não abre fresta em nenhuma pose.
- O decote em V vem de `BICO`, que quebra a curva do capuz no meio da frente.
- A meia-calça é a própria perna do corpo com outra cor.
- No fim, `roupa_b.py` apaga as faces do corpo escondidas, para a pele não atravessar o tecido.
- Para mudar cores, edite as constantes no topo de `pintar_roupa.py`.

### 5.8 Exportação para VRM
- O arquivo é montado direto em glTF binário, sem add-on.
- São quatro malhas: `Face`, `Cabelo`, `Corpo` e `Roupa`. **Só `Face` carrega expressões**, o que reduziu o arquivo de 31,9 para 16,9 MB quando o corpo entrou.
- A física usa quatro grupos de spring bones: franja, cabelo, cordões e capuz. Todo o cabelo fora da franja tem a mesma rigidez; com valores diferentes, as camadas se separam e o menta aparece como um bolo na nuca.
- `BALANCO` limita quanto do balanço chega à malha do cabelo (hoje, metade).
- Colisores: cabeça, pescoço e cinco esferas grandes cuja superfície coincide com a frente do moletom, para os cordões não afundarem. Mudou a frente em `MT_`? Ajuste as esferas em `exportar_vrm.py`.
- Das 35 mechas de cabelo, 32 balançam. As três sob a presilha (`painel_esq`, `tempora_esq`, `lado0_esq`) ficam fixas, para o cabelo não atravessar o gato. Somando dois cordões e o capuz, são 35 cadeias.

### 5.9 Forma e editor
- O Blender gera sempre a base fiel ao desenho. `forma.py` desloca os vértices dela conforme `forma.json`, em menos de um segundo. Por isso o `.blend` e as imagens `v6_*.png` mostram a base, **sem** os sliders; as provas em `vtuber/` e a capa `v6_personagem.png` já mostram a forma final.
- Cada slider é um campo de deslocamento em `campos()`, somado linearmente: `P' = P + soma(valor * campo(P))`. O editor soma os mesmos campos na placa de vídeo do navegador, então a prévia é igual ao arquivo.
- Pele, olhos, boca, expressões, cabelo, roupa, ossos e colisores passam pelos mesmos campos. Com tudo em zero, a saída é igual à base.
- `NEG` reduz a força do lado negativo onde ele deformava demais.
- As normais não são recalculadas; a sombra em dois tons continua a do desenho.
- **Slider novo:** uma linha em `SLIDERS` e um campo com o mesmo nome em `campos()`. O editor o mostra sozinho. Confira -100 e +100 de frente, 45° e perfil, e rode o validador nos dois.

## 6. Verificação

Nenhuma mudança está pronta sem estes passos:

1. Rodar o modo de render da parte alterada e **olhar a imagem** contra o desenho.
2. Rodar `render.sh cabelo` e `vtuber/tudo.sh`.
3. Confirmar zero erros no validador.
4. Olhar `prova_vrm.png` (expressões) e `prova_poses.png` (oito poses).

O validador pega osso faltando, lado trocado, peça virada para dentro, expressão morta e pescoço que gira errado. **Ele não vê beleza nem tecido atravessando.** Isso só aparece nas imagens.

A geração é reproduzível: refeita numa cópia limpa do repositório, na mesma máquina, produziu um VRM idêntico byte a byte. Do Blender 5.1 para o 5.3, malha, pesos e pixels das texturas saíram iguais; mudou só a compressão dos PNGs, então os bytes do arquivo diferem.

As provas são renders do Blender com materiais refeitos, não o MToon real. A física tem prova própria (`vtuber/fisica.py`): é uma simulação da conta do VRM, não o programa de live.

## 7. Erros já cometidos

| Sintoma | Causa | Solução |
|---|---|---|
| Rosto afundado de perfil | Nariz, boca e queixo recuados sem recuar a testa | `RECUO` quase zero |
| Bochecha afundada em três quartos | Quina do lado do rosto ao canto da boca, com um plano cortado abaixo; o contorno ficava até 13 px para dentro do desenho | `bochecha()` em `cabeca_v6.py` |
| Olho distante quebrado em 45° | Olho colado na curva da testa | Plano próprio dos olhos |
| Uma pálpebra sumia no VRM | Espelhar inverte as faces | Inverter a ordem dos pontos; o validador confere |
| Boca aberta com riscos soltos de perfil | Contornos fora da superfície | Traço e interior acompanham o rosto |
| Cabelo parecendo capacete | Traço com o mesmo brilho do azul | Traço mais escuro e sombras pintadas por mecha |
| Validação de um arquivo velho | A exportação falhava e o script seguia | `tudo.sh` para se o VRM não for criado |
| Bota atravessando a sola | Cano mais largo que a sola embaixo | Cano limitado ao contorno da sola |
| Mancha no meio do short | Corpo aparecendo por baixo | Faces escondidas apagadas até `y = 801` |
| Fresta escura na boca do short | A coxa termina na altura da barra e girava menos que o tecido | Mesmos pesos nos dois e forro entre eles |
| Mancha granulada no moletom, só na prova | Sombra projetada dos braços na prova de poses; o MToon exportado não a recebe | Sombra projetada desligada em `poses.py` |
| Cordões sumindo dentro do moletom | Um só colisor no peito, menor que o tecido | Esferas grandes na superfície da frente |
| Cabelo abrindo em pedaços ao mexer | Rigidez diferente por camada e balanço inteiro na ponta | Mesma rigidez e `BALANCO` |
| Cordões presos no colisor com peso alto | O peito andava mais que os cordões | `forma.py` recua a esfera até soltá-los |
| Fita da jaqueta começando dentro da coxa com o corpo magro | O slider afinava a perna, mas a esfera quase não encolhia | `forma.py` encolhe a esfera até soltar a fita |
| Linhas pintadas pontilhadas | Poucas amostras por traço | Amostragem proporcional ao comprimento |

## 8. Pendências

**Defeitos conhecidos, do mais visível ao menos:**
- Sentada ou com o joelho erguido: a frente da barra do short some sob o moletom, e uma pontinha dela passa por cima dele no quadril.
- Boca aberta de perfil sem contorno na frente, e traço da boca fechada passando do rosto.
- A 135° e 225°, as pontas de menta se cruzam na nuca.
- `vtuber/prova_fisica.mp4` foi gravado antes da última revisão do cabelo.
- Kael: algumas pontinhas de pele na borda da gola da camiseta; borda do raspado um pouco serrilhada atrás da orelha; franja um pouco embolada na têmpora direita dele, vista a 45°.
- 45°: falha branca fina entre os cílios distantes e o contorno, e risco do nariz um pouco grosso.
- Presilha estreita de frente.

**Próximas etapas, nesta ordem:**
1. Corrigir no 3D os defeitos acima, conferindo pelas imagens geradas.
2. Fase C: separar medidas, cores e arte em configuração. O Kael já reaproveita a base, mas ainda por scripts próprios.

**Só quando a pessoa dona do projeto pedir:** abrir o VRM no Warudo sem câmera (física, contorno e cores) e, por último, testar com câmera.

## 9. Kael e como fazer outra personagem

A variável `PERSONAGEM` escolhe quem é gerado. Sem ela, sai a B. Com `PERSONAGEM=kael`, os scripts comuns leem e gravam em `kael/`.

| Comum às duas | Só do Kael |
|---|---|
| `cabeca_v6.py`, `corpo_b.py`, tudo em `vtuber/` | `kael/cranio.py`: forma da cabeça. `kael/rosto.py`: orelhas e `molda()`, que muda as proporções do corpo |
| Esqueleto, expressões, exportador, sliders e validador | `kael/cabelo.py`: topete, raspado e rigidez (`RIGIDEZ_CABELO`) |
| | `kael/roupa.py`: camiseta, jaqueta, gola, fone, calça, botas e fitas |
| | `kael/medir_rosto.py` (lê a prancha do rosto) e `kael/pintar_roupa.py` (textura da roupa) |
| | `kael/forma.json`: sliders dele |

- `molda(p)` recebe um ponto do corpo da B, em pixels, e devolve o ponto no corpo dele. Vale para corpo, ossos e roupa; por isso a roupa é escrita nas medidas da B.
- No cabelo, a massa do topete fica recolhida e escura dos lados e atrás: é ela que aparece como vão entre as mechas. Se ela crescer, o cabelo volta a parecer um capacete. A cunha de sombra na borda de baixo de cada mecha é pintada em `pinta()`.
- As UVs de `kael/roupa.py` e a pintura de `kael/pintar_roupa.py` precisam combinar, como na B.
- As fitas são cadeias com nome começando em `fita`; o exportador cria o grupo de física e as esferas das coxas. As costeletas ficam sem física.
- **O Kael tem 13 anos.** O rosto de menino é largo e curto: a cabeça mantém a altura da B e ganha largura (13% no crânio, 17% nos olhos, 27% ou mais na mandíbula), com os olhos maiores e a boca perto do queixo. A primeira versão saiu adulta porque só copiava a cabeça da B.
- **O rosto vem de uma prancha própria**, em `kael/refs/`: 13 vistas geradas no Codex com `-m gpt-6.3-astra -c model_reasoning_effort=low`, na mesma ordem da B. A frente partiu de recortes da ficha dele (`rosto1.png`, `rosto2.png`) e de um quadro esticado (`guia.png`); depois `frente_contorno.pedido` corrigiu só o contorno. A ficha não está no repositório.
- `python kael/medir_rosto.py` reduz os desenhos para 96,5% (saíram maiores que o quadro da B), recorta olhos, sobrancelhas, nariz e bocas e grava `kael/camadas/` (`medidas.json` traz as curvas do olho e o quadro de cada peça, lidos por `cabeca_v6.py`). Os traços da orelha são os da B, no tom dele.
- `kael/cranio.py` deforma a cabeça da B até o contorno da prancha: `DESCE` (alturas), `LARGK` (meia largura), `PERFK` e `NUCAK` (perfil). `CURTO` encurta o trecho abaixo da boca, porque na ficha o queixo é ainda mais curto que na prancha. O cabelo passa pela mesma `estica()`, então o desenho das mechas não muda. `AJ` diz onde a arte se apoia no rosto.
- O exportador grava essa deformação em `asset.extras.mapa`; `vtuber/forma.py` a usa para os sliders acharem olhos, nariz, boca e queixo.
- Corpo e roupa: a ficha só mostra três quartos e costas; frente e perfil foram interpretados.

Medidas: 72.890 triângulos, 16,0 MB, 17 materiais, 52 expressões do ARKit.

**Para mais uma:** copie a pasta `kael/` ou `bento/` e reescreva os seis scripts. Acrescente o nome em `PELE_CORES` (`cabeca_v6.py`), `QUEM` (`vtuber/editor.py`), `limpar_blend.py`, `.gitignore`, na largura da boca em `vtuber/validar_vrm.py` e crie o `.bat` do editor. Depois gere as duas anteriores e confirme que os VRMs não mudaram.

## 10. Direitos e licença

- As personagens são originais. Não use personagens de terceiros como entrada.
- As imagens de referência foram geradas por IA. Confira os termos da ferramenta antes de monetizar.
- Os VRMs estão marcados como uso só do autor, sem uso comercial e com redistribuição proibida. É um valor provisório e precisa ser decidido.
- O repositório ainda não tem licença definida.

### Bento (terceira personagem)

Amigo do Kael, 13 anos, gordo. Ficha: `conceitos/menino_novo.png`; nome provisório. 80.492 triângulos, 16,3 MB, 18 materiais.

- **Rosto:** `bento/refs/` tem só a frente e o perfil. Olhos e boca ficam no mesmo lugar dos do Kael, então olhos fechados e bocas são lidos de `kael/refs/`. Mexeu nesses desenhos do Kael? Rode também `python bento/medir_rosto.py`.
- **`bento/cranio.py`:** a bochecha estufa abaixo da orelha e o queixo desce até y = 1092, com a papada. O pescoço (`PESCOCO`) usa os mesmos números na cabeça e em `molda()`; mude os dois juntos. O risco do queixo é a camada `papada`.
- **`bento/rosto.py`:** `molda()` leva cada medida da B à dele por tabelas (altura, largura, barriga, costas, braço, perna). Vale só para corpo e ossos.
- **`bento/roupa.py`:** desenhada direto nas medidas finais, **sem** `molda()`, ao contrário do Kael. A camiseta fica mais estreita que a jaqueta acima de y = 500, senão vaza na axila.
- **`bento/cabelo.py`:** cada cacho é uma vírgula gorda com uma bola no centro (`C_`: azimute, elevação, raio, ângulo inicial, volta, folga). `INCL` levanta a borda de baixo; acima de 0,4 os cachos viram abas.
- **Limitações:** a bolsa é rígida, presa ao quadril, e a mão esquerda encosta nela com o braço solto; poucas pontinhas curvas aparecem na silhueta do cabelo; a borda do raspado é um pouco serrilhada; o risco do queixo some com a boca muito aberta.
- **Conferido:** validador sem erros, 65 combinações de sliders, física (franja 9,0°, cabelo 12,4°), oito poses e a página do editor abrindo. B e Kael saíram idênticos byte a byte.

## Cabelos comuns (servem nas três personagens)

São 30 cabelos: 24 em `cabelos/estilos.py` e 6 em `cabelos/estilosos.py` (`wolf`, `rabo_alto`, `hime`, `topete`, `assimetrico`, `samurai`), pintados e lidos de pranchas (`conceitos/cabelo_<nome>.png`); veja `cabelos/estilosos.png`. Os cabelos próprios (`cabelo_b.py`, `kael/cabelo.py`, `bento/cabelo.py`) continuam sendo o padrão e não mudam.

| Para | Comando |
|---|---|
| Ver um cabelo nas três cabeças | `bash cabelos/catalogo.sh nome,nome` e `python cabelos/junta.py saida.png nome,nome 2400` |
| Refazer o catálogo inteiro | `bash cabelos/catalogo.sh` e `python cabelos/junta.py catalogo` |
| Gerar o VRM pronto e validar | `bash cabelos/gerar.sh "b kael" nome,nome` (sai em `cabelos/prontos/`, fora do git) |

- **Medidas:** cada ponto é (azimute, v, h). Azimute 0 é a frente, + é a esquerda da personagem, 180 é a nuca. v vai de 0 (topo) a 1 (meio do crânio); acima disso o cabelo cai reto: 1,08 sobrancelha, 1,3 olhos, 1,7 boca, 2 queixo, 2,4 ombro. h é a altura acima da pele. O motor acha a superfície de cada cabeça, então a mesma receita serve em todas.
- **Peças** (`cabelos/motor.py`): `mecha` (apoiada na cabeça), `fio` (pontos livres), `espeto` (em pé), `bola` (cacho), `capa` (massa por baixo), `raspado`, `corrente` + `corda` (trança).
- **Cores:** saem de `CORES` do cabelo próprio de cada personagem; `cor='M'` é a segunda cor (menta na Kaela).
- **Cabelo pintado** (`ondulado_longo` e os 6 de `estilosos.py`): `c.tinta = (início, fim)` liga o degradê para a segunda cor, os fios finos e o brilho recortado (`BRILHO`, na altura `ZB`). `c.fita(pontos, largura)` faz a mecha ponto a ponto, lida da prancha de 4 vistas.
- **Prancha → 3D:** mande ao Codex as 4 vistas do catálogo e peça só o cabelo novo no mesmo enquadramento (`conceitos/cabelo_ondulado_longo.pedido`). Compare com `python cabelos/compara.py prancha.png b_nome saida.png`; `LADO=900` antes de `catalogo.sh` dá fotos maiores.
- **Testa e topo:** compare sempre com o cabelo próprio da personagem, no mesmo enquadramento. Testa aberta e volume no alto dão impressão de cabeça grande. Franja até perto da sobrancelha, mechas sobre as têmporas, h baixo (até ~0,2) acima da orelha e volume só daí para baixo.
- **Veja também em movimento** (`vtuber/fisica.py ... quadros`): o catálogo não esconde faces viradas e só mostra a pose parada; o VRM esconde.
- **Roupa:** `fora_da_roupa()` empurra as pontas para fora do capuz e da gola.
- **Física:** a rigidez de cada cabelo está em `RIGIDEZ_ESTILO`. Peças com `mola=False` ficam presas à cabeça.
- **Cuidado:** para puxar o cabelo até um lado (rabo, trança), dê a volta pela nuca; pelo caminho mais curto a mecha cruza o rosto.
- **Regras de volume** (pesquisadas em tutoriais e aplicadas no motor):
  - Mechas grandes, médias e pequenas lado a lado, com espaço e comprimento diferentes: `TAM` em `fila()`. Iguais, parecem grama.
  - A mecha vai para um lado e volta; quanto mais curta, menos ondula (`solta`). Em franja curta a curva forte vira gancho.
  - Parte das mechas largas se divide na ponta, menos na franja. A divisão nasce de dentro da mecha, senão vira calombo.
  - Metade da normal vem da massa lisa (`liso=.5`), para a sombra ficar em áreas grandes. Mais que isso entorta o contorno, que cresce na direção da normal.
  - Fontes: [Guilty Gear, modelagem](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling), [Guilty Gear, contorno](https://www.docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng) e [cabelo estilizado em fitas](https://tips.clip-studio.com/en-us/articles/10830).
- **Cabelo comprido:** as mechas dos lados param no ombro (v 2,16); mais longas, furam a manga quando o braço desce.
- **Física medida** em 4 cabelos nas três: franja de 13 a 19 graus e cabelo de 11 a 21 no máximo médio.
- **Proporção:** a silhueta afina para o alto; na frente, o cabelo não abre acima da orelha feito cogumelo. `c.aperta = (lados, alto, largura)` encolhe tudo o que passa do crânio (1 = sem mudar; o `topete` usa .12, .60, .78) e solta aos poucos do queixo para baixo. Compare com a largura do `raspadinho`.
- **Nuca e gola:** mecha do lado (60° a 125°) termina acima do ombro (v até 2) ou embola no capuz. A `capa` para em v 1,1 na nuca quando há mechas por cima; mais baixa, o avesso marrom aparece atrás do pescoço. Mechas largas lado a lado alternam a altura (h) para não serrilhar. `luz=` põe o brilho num ponto escolhido da mecha.
- Um cabelo novo é uma função em `estilos.py` ou `estilosos.py` acrescentada a `ESTILOS`. Confira nas três, a 0, 45, 90 e 180 graus.

## Rosto de lado: o que conferir

Medido em quatro rostos de jogo no mesmo estilo, usados só como estudo (nenhuma malha ou textura entrou aqui). Unidade: altura do queixo ao centro do olho = 1; profundidade contada a partir da linha do rosto na altura do olho.

| Ponto | Medida de referência | Onde mexer |
|---|---|---|
| Garganta | começa uns 0,5 atrás do queixo; a base do queixo é quase plana até lá | linhas `T +=` em `cabeca_v6.py` (coluna 0); no Bento, o recuo da garganta em `estica()` |
| Olho | plano entre -0,13 e -0,33, atrás da pele em volta | `OLHO` e `cav()`; no Kael e no Bento também `orbita()` |
| Ponta do nariz | +0,15 a +0,19, na altura 0,60 a 0,70 | `MEIO` / `PERFK` |
| Boca | -0,01 a +0,03 | `RECUO` / `PERFK` |
| Queixo | -0,14 a -0,21 | `RECUO` / `PERFK` |
| Bochecha na altura da boca | cai aos poucos: -0,10 a 0,3 do centro, -0,20 a 0,5 | `bochecha()`; no Bento, o bojo em `estica()` |

- Mudou o plano do olho? Veja a íris a 0, 45 e 90 graus: se a pele ficar na frente, ela entorta ou é cortada embaixo.
- A cavidade não deve subir até a sobrancelha (y < 500), senão a sobrancelha afunda.
- O traço da boca fica 0,010 acima da pele; mais que isso, aparece saindo do rosto no perfil.
- Ainda fora da tabela: Kaela, boca +0,05 e queixo -0,09 (vem do desenho de perfil dela; recuar mais afasta do desenho); Bento, boca +0,05 e queixo -0,02 (em parte é a papada).
- **Não meça a bochecha do Bento pelo 45 graus da ficha:** aquele desenho é visto de baixo, o que estufa a bochecha e encurta o queixo. Copiar o contorno numa câmera reta piorou o rosto, e a pessoa dona do projeto pediu para voltar. Antes de medir um desenho, confira se a câmera dele é a mesma do render.
