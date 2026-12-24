# Fluxo de produção: personagens 3D cel shading para VTuber

## A ideia central

**Construir uma base única e trocar só o que muda.** Corpo, topologia do rosto, esqueleto e as 52 expressões são feitos uma vez. Cada personagem nova altera medidas, arte dos olhos, cabelo, roupa e cores.

**Testar em tempo real desde o começo.** Um render bonito no Blender não garante um avatar que funciona. Toda etapa termina com um `.vrm` exportado e conferido.

## Decisões técnicas

| Tema | Escolha | Motivo |
|---|---|---|
| Programa de live | Warudo | Já instalado; aceita VRM direto |
| Formato principal | VRM 0.x | É a opção mais segura: há relatos de problemas com VRM 1.0 no Warudo |
| Formato avançado | `.warudo` | Só se precisarmos de shader próprio ou física melhor |
| Sombreamento | MToon, 2 tons, contorno por malha | É o padrão do VRM e dispensa Unity |
| Rastreamento | 52 expressões ARKit + expressões padrão do VRM | O Warudo reconhece os nomes automaticamente |
| Olhos e boca | Camadas desenhadas sobre o rosto | Mantém a aparência de desenho; já funciona na nossa cabeça |
| Olhar | Por expressão, não por osso | Os olhos são planos; girar um osso os tiraria do rosto |

## As etapas

Cada etapa só termina quando passa no seu critério. **[Você]** marca as decisões que são suas.

### 1. Ficha da personagem [Você]
Nome, personalidade, idade aparente, altura, paleta de 5 a 7 cores, roupa, acessórios, o que balança, e de 3 a 5 emoções marcantes.
**Critério:** ficha aprovada antes de gerar qualquer imagem.

### 2. Referências (Codex)
Gerar nesta ordem, sempre usando a imagem aprovada anterior como entrada:

1. Rosto de frente [Você aprova: é a imagem que manda em todas as outras]
2. Rosto de perfil e a 45°
3. Olhos fechados; bocas A, I, U, E, O; sorriso, raiva, tristeza, surpresa
4. Corpo em pose T: frente, lado e costas
5. O corpo **sem cabelo e com roupa de base**, para medir o que fica escondido
6. Cabelo isolado: frente, lado e costas
7. Normal map do rosto e das vistas do corpo

**Critério:** olhos, nariz, boca e queixo na mesma altura em todas as vistas. Se não baterem, refazer a imagem, não compensar no 3D.

### 3. Rosto
Medir os contornos e gerar a malha por código, como já fazemos. O normal map entra só na **sombra e no relevo interno**; a silhueta vem das medidas.
**Critério:** erro médio de contorno abaixo de 6 px em 1254 de frente e abaixo de 10 px a 45°. Hoje temos até 6,0 e 9,1: a frente está no limite.

### 4. Expressões
As 52 do ARKit, em blocos: olhos (14), mandíbula e boca (27), sobrancelhas (5), bochechas, nariz e língua (6). Depois, as combinações: A I U E O, alegria, raiva, tristeza, diversão.
**Critério:** cada uma testada sozinha, a 50%, e nas misturas mais comuns (sorrir + falar, piscar + sorrir).

### 5. Corpo, cabelo e roupa
- **Corpo base:** uma vez só, em pose T, com mãos de 5 dedos.
- **Cabelo:** mechas em volume, com franja, laterais e parte de trás separadas para balançar.
- **Roupa:** apagar o corpo que fica escondido embaixo, para não atravessar o tecido.

**Critério:** no máximo ~100 mil triângulos no total (meta nossa, não limite do Warudo). Cabeça, cabelo, corpo e roupa usam cerca de 83 mil, então a personagem está dentro da meta; se apertar, o cabelo pode ser simplificado.

### 6. Esqueleto e física
17 ossos obrigatórios + dedos. Correntes de spring bones para cabelo, saia e acessórios, com colisores na cabeça, no tronco e nas pernas.
**Critério:** braços erguidos, tronco girado e agachamento sem quebrar ombro, quadril e saia.

### 7. Exportar
`exportar_vrm.py` converte o `.blend` em `.vrm`, traduz as expressões para os nomes ARKit e monta os materiais MToon.

### 8. Conferir
`validar_vrm.py` reprova arquivo com osso faltando, lado trocado, peça invisível ou expressão morta. `ver_vrm.py` reabre o arquivo e renderiza as expressões.
**Critério:** 0 erros e a imagem de prova revisada.

### 9. Teste no Warudo [Você]
Calibrar e gravar 2 minutos: falar, rir, piscar um olho de cada vez, olhar para os cantos, virar a cabeça até perder o rastreamento.
**Critério:** 60 fps com a cena da live aberta e nenhuma expressão estranha em repouso.

## Ordem de produção

| Fase | Entrega | Para que serve |
|---|---|---|
| **A. Rosto falante** | Cabeça com normal map, 52 expressões e arquivo VRM conferido | Concluída |
| **B. Primeira personagem** | Cabelo, corpo, roupa e física; no fim, teste no Warudo com câmera | Primeira VTuber utilizável |
| **C. Base reutilizável** | Medidas, cores e arte separadas em arquivo de configuração | A segunda personagem reaproveita quase tudo |
| **D. Acabamento** | Versão `.warudo` com shader próprio, se o MToon limitar | Sombra de rosto desenhada, tecido melhor |

A fase D exige instalar o **Unity 2021.3.45f2** exato e o SDK do Warudo. O Unity 6 não serve.

## Situação atual

| Item | Estado |
|---|---|
| Rosto medido e em camadas | Pronto |
| Conversão para VRM | Funciona; conferida fora do Warudo |
| Expressões ARKit | 52 de 52 |
| Expressões padrão do VRM | Prontas: A I U E O, piscar, olhar, alegria, raiva, tristeza, diversão |
| Normal map do rosto | Aplicado às normais; a sombra acompanha a luz |
| Cabelo da personagem B | Refeito (v3): 35 mechas com textura pintada, 32 com física (`cabelo_b.py`; a anterior está em `cabelo_b_v1.py`); balanço conferido em simulação (`fisica.py`), ainda não no Warudo |
| Corpo base e mãos | Feito (`corpo_b.py`): malha única, 30 ossos de dedos, cerca de 1,6 m; poses conferidas em `vtuber/prova_poses.png`, ainda não no Warudo |
| Roupa | Feita (`roupa_b.py` + `pintar_roupa.py`): moletom, capuz, cordões, short, meia-calça e botas numa textura única; física no capuz e nos cordões conferida em simulação, ainda não no Warudo |
| Kael (versão masculina) | Feito (`kael/`): rosto, cabelo, roupa e física próprios sobre a mesma base; conferido no Blender, ainda não no Warudo |
| Editor de forma | Feito (`vtuber/editor.py`): peso, corpo e rosto por sliders, com prévia 3D e gravação do VRM |
| Teste no Warudo com rastreamento | Adiado: só quando a pessoa dona do projeto pedir; o foco atual é o 3D |

## Cuidados

- **Direitos:** personagens originais, sem usar as de terceiros como entrada. Antes de monetizar, conferir os termos da ferramenta que gerou as imagens.
- **Licença do avatar:** o arquivo de teste está marcado como uso só do autor, sem uso comercial. Isso precisa ser definido na versão final.
- **Câmera:** rastreamento por iPhone (ARKit) costuma captar mais nuances que webcam. Dá para decidir perto do teste no Warudo, no fim da fase B.

## Comandos

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b cabeca_v5.blend --python vtuber/exportar_vrm.py -- vtuber/rosto_falante.vrm "Rosto falante"
```

```powershell
python vtuber/validar_vrm.py vtuber/rosto_falante.vrm
```

## Fontes

- [Warudo: personagens](https://docs.warudo.app/docs/assets/character)
- [Warudo: instalação do SDK e versão do Unity](https://docs.warudo.app/docs/modding/sdk-installation)
- [Warudo: mod de personagem](https://docs.warudo.app/docs/modding/character-mod)
- [Warudo: introdução a 3D, ARKit e shaders](https://docs.warudo.app/docs/tutorials/3d-primer)
- [Relato sobre VRM 1.0 no Warudo](https://steamcommunity.com/app/2079120/discussions/0/4633734370401714370)


### Exportar e conferir a personagem B (Git Bash)

`bash render.sh cabelo` salva o .blend; `bash vtuber/tudo.sh` exporta a base, aplica a forma escolhida no editor (`vtuber/forma.json`), valida e gera as duas provas (rosto e poses). Para mudar rosto e corpo por sliders, abra `Editor.bat`.
