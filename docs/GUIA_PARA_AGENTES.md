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
| Triângulos | 83.106 (meta própria: até 100 mil) |
| Tamanho | 17,2 MB |
| Materiais e texturas | 24 e 19 |
| Expressões | 52 do ARKit + 5 vogais, mais os presets do VRM |
| Ossos dos dedos | 30 |
| Física | 37 cadeias em 6 grupos |
| Altura | cerca de 1,62 m |

**O que nunca foi testado:** nenhum VRM foi aberto no Warudo. Física, espessura do contorno, sombra do MToon e rastreamento por câmera só foram configurados, não vistos.

## 2. Como rodar

Ambiente usado: Windows 11, Git Bash, Blender 5.1.1, Python 3.14 com `numpy` e `Pillow`. Fora do Windows não foi testado. Se o Blender estiver em outro lugar, defina a variável `BLENDER` com o caminho do executável.

Rode tudo na raiz do repositório, nesta ordem:

```bash
python pintar_roupa.py       # textura da roupa e desenhos alinhados
bash render.sh cabelo        # gera a personagem inteira e salva cabeca_v6.blend
bash vtuber/tudo.sh          # exporta o VRM, valida e gera as duas provas
```

`render.sh` aceita vários modos de uma vez e roda em paralelo:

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
| `python limpar_blend.py --gravar` | Tira caminhos locais dos `.blend`; rode antes de cada commit |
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
cabeca_v6.blend --> vtuber/exportar_vrm.py --> vtuber/personagem_b.vrm
                                                  |-- validar_vrm.py (estrutura)
                                                  |-- ver_vrm.py --> prova_vrm.png (expressões)
                                                  |-- poses.py --> prova_poses.png (deformação)
```

| Arquivo | Papel |
|---|---|
| `cabeca_v6.py` | Script principal: cabeça, olhos, boca, orelhas, materiais, controles e renders |
| `cabelo_b.py` | 37 mechas, touca, forro, casco e presilha |
| `corpo_b.py` | Corpo, mãos, pés, esqueleto e pesos |
| `roupa_b.py` | Moletom, capuz, cordões, short e botas |
| `pintar_roupa.py` | Textura única da roupa |
| `separar_camadas.py` | Separa olhos, sobrancelhas, nariz e boca do desenho de frente |
| `recortar_arte.py` | Recorta a arte do interior da orelha |
| `recortar_gato.py` | Recorta a presilha |
| `vtuber/bocas.py` | Lê os contornos das bocas desenhadas e grava `camadas/bocas.json` |
| `vtuber/exportar_vrm.py` | Escreve o VRM byte a byte, sem add-on |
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
- Sobreposição da silhueta com os desenhos, na medição feita ao terminar o cabelo, antes de existir corpo: 92,2% frente, 88,0% 45°, 91,5% perfil, 93,1% costas.
- Não há faixa de brilho de propósito. Três versões foram testadas e pareciam uma fita colada (`BRILHO = False`).

### 5.6 Corpo
- Malha única, sem emendas: tronco, braços, mãos de cinco dedos, pernas e pés.
- As aberturas dos braços são buracos no tronco, costurados em anéis de 20 pontos. As pernas usam anéis de 24.
- Cada ponto nasce com um osso, e os pesos são difundidos pela malha. As juntas ficam em `JUNTAS`.
- Um `assert` garante que só a boca do pescoço fica aberta.
- Os pés não têm dedos, porque ficam dentro das botas.

### 5.7 Roupa
- Tudo é um objeto só (`Roupa`), com uma textura só (`camadas/roupa.png`, 2048×1024).
- A textura tem painéis: frente, costas, manga, capuz e bota desenrolados, mais amostras de cor chapada. **As funções de UV em `roupa_b.py` e as de pintura em `pintar_roupa.py` precisam combinar.** Se mudar uma, mude a outra.
- Os pesos vêm dos quatro pontos mais próximos do corpo e depois são suavizados. Botas, cordões e capuz têm regras próprias.
- A meia-calça é a própria perna do corpo com outra cor.
- No fim, `roupa_b.py` apaga as faces do corpo escondidas, para a pele não atravessar o tecido.
- Para mudar cores, edite as constantes no topo de `pintar_roupa.py`.

### 5.8 Exportação para VRM
- O arquivo é montado direto em glTF binário, sem add-on.
- São quatro malhas: `Face`, `Cabelo`, `Corpo` e `Roupa`. **Só `Face` carrega expressões**, o que reduziu o arquivo de 31,9 para 16,9 MB quando o corpo entrou.
- A física usa seis grupos de spring bones: franja, lados, soltas, costas e menta, cordões e capuz. Há colisores na cabeça, no pescoço e no peito.
- Das 37 mechas de cabelo, 34 balançam. As três sob a presilha (`painel_esq`, `painel2_esq`, `lado0_esq`) ficam fixas, para o cabelo não atravessar o gato. Somando dois cordões e o capuz, são 37 cadeias.

## 6. Verificação

Nenhuma mudança está pronta sem estes passos:

1. Rodar o modo de render da parte alterada e **olhar a imagem** contra o desenho.
2. Rodar `render.sh cabelo` e `vtuber/tudo.sh`.
3. Confirmar zero erros no validador.
4. Olhar `prova_vrm.png` (expressões) e `prova_poses.png` (oito poses).

O validador pega osso faltando, lado trocado, peça virada para dentro, expressão morta e pescoço que gira errado. **Ele não vê beleza nem tecido atravessando.** Isso só aparece nas imagens.

A geração é reproduzível: refeita numa cópia limpa do repositório, na mesma máquina, produziu um VRM idêntico byte a byte.

As provas são renders do Blender com materiais refeitos, não o MToon real. Elas não mostram a física.

## 7. Erros já cometidos

| Sintoma | Causa | Solução |
|---|---|---|
| Rosto afundado de perfil | Nariz, boca e queixo recuados sem recuar a testa | `RECUO` quase zero |
| Olho distante quebrado em 45° | Olho colado na curva da testa | Plano próprio dos olhos |
| Uma pálpebra sumia no VRM | Espelhar inverte as faces | Inverter a ordem dos pontos; o validador confere |
| Boca aberta com riscos soltos de perfil | Contornos fora da superfície | Traço e interior acompanham o rosto |
| Cabelo parecendo capacete | Traço com o mesmo brilho do azul | Traço mais escuro e sombras pintadas por mecha |
| Validação de um arquivo velho | A exportação falhava e o script seguia | `tudo.sh` para se o VRM não for criado |
| Bota atravessando a sola | Cano mais largo que a sola embaixo | Cano limitado ao contorno da sola |
| Mancha no meio do short | Corpo aparecendo por baixo | Faces escondidas apagadas até `y = 801` |
| Linhas pintadas pontilhadas | Poucas amostras por traço | Amostragem proporcional ao comprimento |

## 8. Pendências

**Defeitos conhecidos, do mais visível ao menos:**
- Joelho bem erguido: abre uma pequena fresta escura na boca do short.
- Sentada: a barra do short quase some sob o moletom.
- Decote mais arredondado que o V do conceito.
- Short sem as costuras do desenho.
- Costeleta com um bico sobre a orelha.
- 45°: falha branca fina entre os cílios distantes e o contorno, e risco do nariz um pouco grosso.
- Presilha estreita de frente.
- Linha da biqueira da bota serrilhada bem de perto.

**Próximas etapas, nesta ordem:**
1. Abrir o VRM no Warudo **sem câmera** e conferir física, contorno e cores.
2. Ajustar o que aparecer e corrigir os defeitos acima.
3. Testar com câmera. A pessoa dona do projeto pediu que isso fique para o fim.
4. Fase C: separar medidas, cores e arte em configuração, para a segunda personagem reaproveitar a base.

## 9. Como fazer outra personagem

1. Gerar um conceito novo usando `refs/frente.png` como rosto. Os pedidos em `conceitos/*.pedido` servem de modelo.
2. Gerar cabelo em quatro vistas e roupa em três, como em `refs_b/*.pedido`.
3. Copiar `cabelo_b.py` e reescrever a lista `M_` e as cores.
4. Copiar `roupa_b.py` e `pintar_roupa.py` e refazer as peças.
5. Reaproveitar cabeça, corpo, esqueleto, expressões e exportador.

Hoje os nomes dos arquivos `_b` estão fixos em `cabeca_v6.py`, `render.sh` e `tudo.sh`. Troque-os ou faça a fase C antes.

## 10. Direitos e licença

- As personagens são originais. Não use personagens de terceiros como entrada.
- As imagens de referência foram geradas por IA. Confira os termos da ferramenta antes de monetizar.
- Os VRMs estão marcados como uso só do autor, sem uso comercial e com redistribuição proibida. É um valor provisório e precisa ser decidido.
- O repositório ainda não tem licença definida.
