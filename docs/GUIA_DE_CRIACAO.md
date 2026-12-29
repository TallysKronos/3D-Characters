# Guia de criação: como fazer peças magníficas

Para você, Opus 5.6, que vai criar neste repositório sem ter visto o que veio antes. Aqui está o método que produziu os trajes, as armas, os cajados e as animações aprovados: como olhar, medir, modelar, pintar, criticar e entregar. As seções 1 a 16 tratam de trajes, armas e movimento dos tamers; a parte 2, dos Soulmonsters. O padrão, o método e a crítica das seções 1 a 6, 9 a 11, 13 e 14 valem para tudo.

A qualidade não vem de uma função secreta. Vem de três hábitos:

1. **Partir de um desenho rico** e medir nele, em vez de inventar de cabeça.
2. **Pôr o 3D ao lado do desenho** e corrigir até a diferença sumir.
3. **Olhar os lados que o desenho não mostra** com o mesmo cuidado da frente.

## Comece por aqui

| Vai fazer | Leia este guia e depois |
|---|---|
| Armadura, roupa ou traje de tamer | [uniforme/armaduras/README.md](../uniforme/armaduras/README.md) |
| Espada, arco, escudo, cajado | [uniforme/armas/README.md](../uniforme/armas/README.md) |
| Traje de peça única | [uniforme/trajes/README.md](../uniforme/trajes/README.md) |
| Animação de tamer | [uniforme/README.md](../uniforme/README.md) |
| Soulmonster | A [parte 2](#parte-2-soulmonsters) deste guia, e depois os três documentos que ela indica |
| NPC | [guardas/README.md](../guardas/README.md) |
| Personagem de VTuber | [docs/GUIA_PARA_AGENTES.md](GUIA_PARA_AGENTES.md) |

As regras curtas do projeto estão em [AGENTS.md](../AGENTS.md) e valem acima deste guia. Os tamers em uso são os três de `uniforme/`: masculino, feminino e robusto. Não gere nada novo para os antigos, de `leve/`, e não apague essa pasta: o motor de animação ainda sai de lá.

**Antes da primeira peça, faça o exercício da [seção 15](#15-exercício-de-calibração).** Ele mostra, em poucos minutos, qual é o nível esperado.

---

## 1. O padrão de qualidade

![Desenho, versão quase pronta, versão pronta e costas](criacao/quase_pronto.jpg)

A segunda imagem parece boa numa olhada rápida. Não está pronta: a beira prateada da capa saiu falhada. A terceira é a que foi aprovada. **A distância entre "parecido" e "pronto" é quase sempre desse tamanho, e só aparece ampliada e ao lado do desenho.**

O que faz uma peça ser magnífica:

- **Silhueta:** pintada de preto, em tamanho pequeno, ainda dá para reconhecer.
- **Três tamanhos de forma:** poucas massas grandes, peças médias que as quebram, detalhes pequenos só nos pontos de interesse. Detalhe igual em toda parte vira ruído.
- **Camadas de profundidade:** algo na frente, algo no meio, algo atrás. Peça toda no mesmo plano parece adesivo.
- **Espessura:** pano, placa, pena e pétala têm beira. Folha sem espessura denuncia modelo barato.
- **Material:** metal, couro, pano, pelo e osso se distinguem sem ler o nome.
- **Descanso:** áreas lisas ao lado das ricas. É o contraste que dá valor ao ornamento.
- **Costas e perfil próprios:** pensados, não sobras da frente.

O que já foi reprovado, e por quê:

| Aconteceu | Resposta da pessoa | Lição |
|---|---|---|
| Cajados desenhados por código | "ficaram muito básicos" | O desenho vem do Codex ou das pranchas dela, nunca de formas simples suas |
| Armadura feita direto da criatura, sem desenho | Ficou pior que o conceito | Cor, depois argila, aprovação, e só então 3D |
| Andar e correr feitos com seno | "está muito feio" | Movimento tem poses, peso e atraso entre as partes |
| Lordes com a cabeça da forma criança | "ficaram com caras de crianças" | Adulto tem cabeça pequena, olho em fenda e ombro largo |
| Três mons aprovados por mim só no 3/4 pequeno | Recusados | Compare frente, perfil e costas, na mesma altura |

## 2. Regras que não se quebram

- Responda em português do Brasil, com palavras simples.
- Edite o script, nunca o arquivo gerado.
- **Aprovado não muda.** Os kits (`forja.py`, `placas.py`, `oficio.py`, `materia.py`, `roupa.py`, `gala.py`, `dobra.py`, `mage.py`, `oficina.py`, `lavra.py`) servem a peças aprovadas. Precisa de função nova? Crie um arquivo que importa o último kit e o estende.
- Quando a pessoa manda a prancha, ela é o desenho final. Não redesenhe.
- Só personagens e criaturas originais. Nenhum conteúdo sexual, para ninguém.
- No máximo 3 Blenders ao mesmo tempo, contando os de outras sessões.
- Não proponha Warudo. O foco é o 3D.
- Efeitos (brilho, partícula, fogo solto) são feitos por ela no jogo.
- Commit, envio ao GitHub e junção na `main` só quando ela pedir. Cada autorização vale só para aquele envio.
- Diga o que não foi testado.

## 3. O caminho, do pedido à entrega

| Passo | O que fazer | Só avance quando |
|---|---|---|
| 1. Entender | Ler o pedido, a prancha inteira e o README da área | Souber dizer o que entra em cada arquivo |
| 2. Desenho | Se não houver prancha, pedir cor e argila ao Codex (seção 4) | A pessoa aprovar os desenhos |
| 3. Inventário | Listar todas as peças da prancha, com lado e camada | A lista cobrir cada ornamento |
| 4. Medir | Pôr a régua e anotar pontos (seção 5) | Tiver números, não impressões |
| 5. Primeira | Fazer **uma** peça completa e olhar | Ela sozinha já passar na crítica |
| 6. O resto | Modelar as demais, das grandes para as pequenas | Todas existirem |
| 7. Crítica | Comparar, listar defeitos, corrigir, repetir (seção 10) | Uma rodada inteira sem defeito visível |
| 8. Três corpos | Ver nos três tamers | O robusto e o feminino estiverem tão bons quanto o masculino |
| 9. Movimento | Exportar e ver no Blender, parado e correndo | Nada atravessar de forma visível |
| 10. Entrega | Mostrar, dizer o que falta, perguntar | A pessoa responder |

Reserve mais esforço para o passo 7 que para o 6. A primeira versão que funciona é o começo do trabalho, não o fim.

## 4. O desenho antes do 3D

Se a pessoa não mandou prancha, peça ao Codex. Modelo de pedido, testado: [01-Noctiluna.pedido](../uniforme/armas/refs/cajados/01-Noctiluna.pedido). Para armadura, use `uniforme/armaduras/concept.sh` e um dos `.pedido` de `uniforme/armaduras/refs/`.

Um bom pedido tem cinco partes:

1. **Referências:** o traje ou a criatura, e uma prancha do jogo só para o traço.
2. **Ambição:** "arma de fim de jogo, rica, imponente e única". Sem isso, sai um ícone.
3. **Tema concreto:** nomeie cada elemento, material e posição. "Lua crescente em camadas: lâmina externa facetada, friso de ouro, renda de luas menores."
4. **Limites do 3D:** nada flutuando, sem raios nem fumaça, pega livre, tamanho em metros.
5. **Saída:** frente exata, perfil exato e detalhe ampliado, sem perspectiva, em fundo branco. Depois a argila com frente, três quartos, perfil e costas.

A argila não é enfeite: é ela que mostra profundidade e costas. Confira se a argila é mesmo o desenho em cor. Se uma inventou peça, a cor manda.

Codex sem créditos? Avise e espere. **Não substitua por desenho seu.** Mostre cor e argila e aguarde a resposta antes de modelar.

## 5. Ler a prancha

Abra a imagem inteira, depois cada região ampliada. Escreva o inventário em uma frase por peça: *o que é, onde começa e termina, de que material, o que passa na frente dela, se é igual dos dois lados*.

Depois ponha a régua:

```bash
cd uniforme
python grade.py armas/refs/cajados/02-Conde-da-Ultima-Hora-Cajado.png regua.png 860,200,1380,560 2 20
```

![Régua sobre o desenho](criacao/regua.jpg)

Os números vermelhos são pontos do desenho original e entram direto no código das armas. Regras de leitura:

- Meça uma parte de cada vez, ampliada 2 ou 3 vezes.
- Ache primeiro o eixo de simetria. Peça central fora do eixo é o erro mais visível que existe.
- Anote os cantos vivos e os pontos onde a curva muda de lado. Não precisa de mais que isso.
- Tire as cores do desenho, com um conta-gotas em código. Não chute.
- Frente e perfil discordam às vezes. A frente manda, depois o perfil, e por último o 45°.
- Antes de copiar um contorno de rosto, veja se a câmera do desenho é reta. Rosto visto de baixo não serve de medida.

## 6. Escolher a técnica pela forma

Este é o ponto em que mais se ganha ou se perde. Pergunte *como esta coisa é feita no mundo*:

| A forma é | Use | Não use |
|---|---|---|
| Redonda em volta de um eixo (haste, frasco, lanterna, joia) | `giro`, `torneia`, `bola`, `cristal` | Recorte: de lado vira papelão |
| Fio, aro, corrente, cordão, chifre, cauda | `cano`, `tubo`, `fio_`, `tranca`, `chifre` | Pintura: some de lado |
| Placa lapidada (lâmina, joelheira, ombreira) | `placa` das armas, `laje`, `piram`, `placa_t` | Superfície lisa com facetas pintadas |
| Pétala, pena, folha | `petala`, `lamina`, `gomo` | Triângulo solto |
| Pano que cai em volta do corpo | `Cone` com `painel` ou `gomo`; `capa_longa`; `manto` | Camadas soltas: elas se cruzam |
| Manga larga | `sino` | Cone reto: ignora o antebraço |
| Asa e pano nas medidas do desenho | `recorte`, `tela`, `vela` | Os dois lados colados |
| Elmo, capuz, chapéu | `Cupula` com `casca_c` e `aba_c`; `casca` | Meia esfera sobre o cabelo |
| Ornamento cheio de curvas e pintura (gata, corvo, tentáculo, renda) | `rec`, de `lavra.py` | Dezenas de primitivas |
| Desenho plano sobre o tecido | Pintura: `forma`, `tira`, `risco` | Geometria |

**Peça híbrida é o normal.** No cajado do Conde, a capa, a gola de pelo, as engrenagens e os laços são recortes do desenho; os aros, a ampulheta e a haste são sólidos. Recorte dá o traço do artista. Sólido dá o volume quando a câmera gira.

Para achar o que já existe, cada kit abre com um resumo e cada função tem uma linha de explicação:

```bash
cd uniforme/armaduras
grep -nE "^(class|def|    def) " mage.py dobra.py gala.py roupa.py placas.py oficio.py forja.py
```

Leia também uma peça aprovada parecida com a sua antes de começar. Reaproveite a solução, não a aparência.

## 7. Trajes: cinco peças em três corpos

### Medidas

- Tudo é medido na **prancha do masculino**. `P.R` (a régua) leva cada linha ao corpo certo pelos mesmos marcos: olho, pescoço, cinto, joelho e sola. Marcos em `placas.py`: `MARCO`.
- `P.R.Y(y)` converte a linha do desenho para o corpo. `P.R.r` é a escala dos enfeites. **Multiplique por `r` todo raio, espessura e largura de adorno.** Número solto fica certo no masculino e errado nos outros.
- x negativo = lado direito da pessoa; y negativo = frente; z = alto. Nas saias e mantos, ângulo 0 = frente, positivo = esquerda da pessoa, 180 = costas.
- `par(L, peça)` põe a peça e o espelho. Modele o lado direito.

### Pesos

O último argumento da maioria das funções diz a que osso a peça se prende. Peso errado só aparece em movimento.

| Peça | Peso |
|---|---|
| Colada no tronco, na perna ou no braço | `M.w_tronco`, `M.w_perna`, `M.w_braco` |
| Elmo e adorno da cabeça | `{'Head': 1.}` (ou `H1`) |
| Saia aberta na frente | `lambda V: w_saia(M, V)` |
| Pano estreito da frente | `w_frente(M, largura)` |
| Vestido fechado | `w_vestido`: com `w_saia` ele levanta como tábua na corrida |
| Peça dura presa num ponto | Um peso só para a peça inteira |
| Cauda e pano comprido | Um peso por fileira, senão frente e verso se atravessam |

### Exemplo completo, que roda

Salve como `uniforme/armaduras/exemplo.py`:

```python
"""Exemplo do guia: saia de petalas em duas camadas, cinto com joia e luva."""
from mage import *
COR = dict(pano=('3B3F6B', '262845', '5E64A0'), creme=('F8E6D3', 'D8BDB0', 'FFFFFF'), gema=('1FB8A6', '0E6F70', '8FF0DD'),
           ouro=('F7C52E', 'C98C1C', 'FFEE9A'), noite=('262845', '191A30', '3B3F6B'), gola=('3B3F6B', '262845', '5E64A0'))   # cor, sombra, luz
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_braco(s, T): s.mat(T, 'pano', -.22)
MATERIAIS = ('bacia:tecido perna:calca petala:tecido mao:couro cinto:couro', 'ouro:ouro creme:tecido gema:gema noite:nada')
def calca(M, P):
    r = P.R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna')
    S = Cone(M, P, [(430, 4, 4), (520, 22, 14), (640, 60, 34), (760, 96, 52)])          # linha, abertura dos lados, abertura de frente e tras
    for camada, (n, y1, e, larg) in enumerate(((8, 740, 4, 30), (8, 640, 12, 24))):     # e = distancia do cone: por isso as camadas nao se cruzam
        for i in range(n):
            a = (i+.5*camada)*360/n
            L += gomo(M, P, S, f'petala{camada}{i}', a-larg, a+larg, a, 448, y1, e, e+4, W, bordo(P, 'pano', 'creme', 5.))
    C = np.array([S(440, a, 8*r) for a in np.arange(0, 360, 12)])
    L.append(aro('cinto', 'pano', C, 9*r, 5*r, UP, W, 8))
    L += losango('fivela', 'ouro', S(440, 0, 17*r), FR, UP, 19*r, 17*r, 8*r, HP)
    L += losango('joia', 'gema', S(440, 0, 22*r), FR, UP, 12*r, 10*r, 9*r, HP)
    return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .30, 3., 2.6)
    par(L, l.aro_m('punho', 'creme', -4, 8*g, 5*g, 4.)); return L
PECAS = dict(calca=calca, luvas=luvas)
```

```bash
cd uniforme/armaduras
python previa.py exemplo robusto saida.png calca,luvas 0,45,180
```

![Os exemplos deste guia: saia e luva nos três corpos, espada e recorte](criacao/exemplos.jpg)

A mesma receita serviu nos três corpos sem nenhum ajuste, porque tudo passou por `P.R` e `r`. **O exemplo é só a base:** a saia de um traje aprovado soma avesso de outra cor, friso, cordões, pingentes e um padrão próprio. Compare com `noctiluna.py`.

Um traje inteiro tem as cinco funções em `PECAS` (`capacete`, `peitoral`, `calca`, `luvas`, `botas`), mais `cabelo(M, m)`, que recolhe o cabelo do tamer sob o elmo. Os trajes prontos têm de 15 mil a 55 mil triângulos no total.

### O que costuma dar errado

- Capacete e máscara se medem por `M.cab.X0` ou `Topo(M)`: a cabeça do masculino não está no zero.
- Pano e asa precisam de avesso (`tras`), senão somem por trás.
- Asa e barbatana: lados separados. Colados, o contorno do jogo sai preto por cima da cor. **A prévia não mostra isso; o Blender mostra.**
- Bota curta precisa de meia: a calça do uniforme acaba na linha 824.
- Sola clara: `desvira` e altura de 17 para cima.
- Os dois lados do corpo dividem a textura. Texto, emblema ou lado diferente pede peça própria.
- As peças são usadas misturadas. Cada uma tem de funcionar sozinha com o uniforme.

## 8. Armas e cajados

### Placas lapidadas: `Arma`, de `oficina.py`

Para espada, arco e escudo de facetas largas. Você digita pontos do desenho; `eixo` diz de onde até onde vai o comprimento em metros.

```python
from oficina import *
def exemplo_espada():
    s = Arma('exemplo', 'espada', 0, ((200, 600), (200, 40)), (200, 520), .80,          # eixo (pomo, ponta), origem na pega, 80 cm
             dict(azul=('2C4E9C', '1B3270', '6F92DC'), gema=('1FB8A6', '0E6F70', '8FF0DD')), curvo=False)
    E = ((200, 600), (200, 40))
    s.placa([(200, 40), (232, 130), (222, 250), (240, 330), (222, 432), (178, 432), (160, 330), (178, 250), (168, 130)], 'creme',
            [('azul', [(200, 110), (212, 250), (208, 420), (192, 420), (188, 250)])],   # desenho pintado na lamina
            12, 14, [(200, 130, 16), (200, 260, 19), (200, 380, 20)])                   # espessura, bisel, cristas que levantam as facetas
    for k in (-1, 1): s.placa([(200+k*16, 440), (200+k*70, 408), (200+k*122, 380), (200+k*96, 440), (200+k*60, 474), (200+k*16, 478)], 'ouro', (), 11, 11, [(200+k*50, 446, 18)], mat='ouro')
    s.cabo((200, 578), (200, 478), 15, 'azul'); s.gema((200, 600), 26, eixo=E); s.joia((200, 454), 32, 25, 'gema', -14); return s
ARMAS = [exemplo_espada]
```

Salve em `uniforme/armas/exemplo_arma.py` e veja com `python olha.py exemplo_arma saida.png exemplo 0,50,90,180`.

### Ornamento rico: `Cajado`, de `lavra.py`

`rec` recorta a peça do próprio desenho, por contorno e família de cor, infla em relevo e usa a pintura original como textura. É a técnica dos dez cajados.

```python
from lavra import *
def exemplo_cajado():
    s = Cajado('exemplo', '01-Noctiluna', 1113, (2.12, 69, 14), (14, 1011), 640,
               dict(plum=('523549', '38222F', '7A5968'), creme=('FBF1E2', 'DFC2AE', 'FFFFFF'), verm=('E23D6E', 'AE2452', 'FF8FAC')),
               dict(creme=['fbf1e2', 'f5e1c7', 'c9a68e', 'dfc2ae', '987e77'], ouro=['fad358', 'cf901d', 'fae789', 'e8af2d', 'b2751a', '865417'],
                    plum=['523549', '452c3c', '7a5968'], verm=['a82753', '721937', 'e7426e', 'c22a5e']))
    fora = [(1035, 8), (940, 50), (860, 130), (815, 220), (800, 275), (850, 285), (855, 330), (900, 400), (950, 440), (1010, 462)]
    dentro_ = [(985, 402), (920, 335), (895, 250), (905, 160), (960, 80), (1035, 8)]
    s.rec(fora+[(1114, 470), (1114, 440)]+dentro_, 'creme', 0, 20, 34, 1.5, 30)          # metade da lua: contorno frouxo, a cor acha a beira
    s.giro((1117, 145), [(-96, 2), (-13, 51), (93, 1.5)], 'verm', None, 4, 6, 'joia')    # joia: solido de 6 lados, nao recorte
    s.tubo([(1113, 590), (1113, s.yt(558))], 24, 'plum', 0, 'laca', 12)
    s.torneia(556, 805, larg=[(556, 11.8), (805, 11.8)], lados=12); return s             # haste torneada pela silhueta
ARMAS = [exemplo_cajado]
```

Argumentos de `Cajado`: nome, prancha em `refs/cajados/`, eixo x da cabeça ampliada, encaixe da vista inteira na ampliada (escala e deslocamentos), topo e base, linha da pega, cores dos sólidos, famílias de cor do desenho. **Acerte o encaixe pelo anel da haste**, que aparece nas duas vistas; o ajuste automático pela silhueta errou em dois dos dez.

Como usar bem o `rec`:

- `y` põe a peça na frente (negativo) ou atrás. Distribua de verdade: capa atrás, corpo no meio, joia na frente.
- `esp` é o volume no meio e `bis`, a largura da beira que sobe. Bicho pede `bis` largo; metal, estreito.
- `dobra(x, y)` curva a peça para trás. Asa e capa retas parecem cartão.
- `tapa` (por cor) e `cobre` (por contorno) dizem quem passa na frente. A peça continua inteira por baixo, e o que falta é preenchido. **Se duas cores se parecem, use `cobre`.** Foi o que consertou a beira prateada da capa.
- `base` limita as cores desse preenchimento.
- `verso='cor'` faz costas lisas. Bicho e rosto sempre: sem isso, a cara aparece também atrás.
- `penas` e `espinha` vestem as costas; `torneia` faz haste e frasco.

```bash
cd uniforme/armas
python olha_cajados.py cajados saida.jpg noctiluna,conde 0,45,180
python cajados_exporta.py so=noctiluna
python cajados_exporta.py prova feminino noctiluna
```

### Encaixe na mão

`saida/encaixe.json` guarda osso, posição e rotação por tamer. Acrescente chaves; não mude as que existem. Veja a arma na mão dos três, com o traje, e procure: mão que não fecha, haste atravessando a saia, ornamento tapando o rosto de frente.

## 9. Cor, sombra e material

- O jogo não tem luz. **Sombra e brilho são pintados na textura.**
- Cor chapada de mangá: uma cor e uma sombra de borda dura por material, mais um brilho pequeno onde o material pede. Sem degradê.
- Cada cor é um trio `(cor, sombra, luz)`. A sombra muda de matiz: rosa vai para vinho, azul para anil, creme para rosado. Nunca é a cor com preto.
- Uma cor domina, uma apoia, uma chama. Dourado e branco são tempero.
- Na lista `MATERIAIS`, a primeira parte casa com o **começo do nome da peça**; a segunda, com o **tipo de cor**. O que não estiver na tabela sai como `laca`.

| Material | Para | Cuidado |
|---|---|---|
| `ouro`, `metal`, `casco` | Friso, lâmina, elmo | Em peça minúscula vira mancha |
| `couro`, `cano` | Luva, bota, cinto | |
| `tecido`, `calca`, `manga`, `tronco`, `capa`, `seda`, `trico` | Pano | `tecido` em branco risca de marrom |
| `pelo`, `la`, `folha`, `membrana` | Gola, lã, folha, asa | Pelo claro: use `laca` |
| `osso`, `pedra`, `cera`, `gema` | Chifre, rocha, vela, joia | |
| `liso` | Pena, sola | |
| `nada` | Fundo, vão, avesso escuro | |

Em `T.tinta(cor, d)`, pinta onde `d < 0`. Com `sdf` (contorno) e `dseg` (linha) dá para desenhar qualquer emblema. O traço preto fica entre cores e materiais, não em toda dobra.

## 10. Crítica visual

Faça como se a peça fosse de outra pessoa e você estivesse procurando motivo para recusar.

**Como olhar**

1. Desenho e 3D lado a lado, na mesma altura e no mesmo ângulo.
2. Um passo atrás: a imagem pequena, só a silhueta.
3. Ampliado, região por região, na ordem do inventário. Cada peça existe? Está no lugar, no tamanho e na cor?
4. 45°, 90°, 180° e 225°.
5. Escreva a lista de defeitos **antes** de abrir o código.

**Em que ordem corrigir:** silhueta, proporção, camadas, peças que faltam, cor, beiras, detalhe pequeno. Pintura não conserta silhueta.

**Pare quando** uma rodada inteira não mostrar defeito visível no tamanho em que a pessoa vai ver. Um defeito que você notou e decidiu deixar vai escrito na entrega.

**Perguntas que pegam quase tudo**

- [ ] Reconheço de longe?
- [ ] O centro está no centro?
- [ ] Conta certa: garras, pontas, contas, penas, janelas?
- [ ] Alguma beira falhada, serrilhada ou manchada?
- [ ] Algum buraco preto, face virada ou peça toda preta?
- [ ] De lado, tem volume ou virou papelão?
- [ ] De costas, há rosto repetido, corte reto ou área vazia?
- [ ] Algo flutua, encosta onde não devia ou atravessa?
- [ ] O robusto parece desenhado para ele, ou esticado?
- [ ] Ao lado de duas peças aprovadas, parece do mesmo jogo?

**Sintoma, causa e conserto**

| Sintoma | Causa provável | Conserto |
|---|---|---|
| Peça preta inteira | Tubo ou giro aberto, face virada | Feche as pontas; `desvira`; inverta a ordem dos pontos |
| Cor preta sobre pano fino, só no Blender | Frente e verso colados | Afaste os lados (`folha`, `lamina`, `tela`) |
| Beira falhada no recorte | Cor da beira igual à de quem passa na frente | Troque `tapa` por `cobre` com contorno |
| Mancha onde outra peça cobria | Preenchimento pegou cor errada | `base=[...]` ou `verso` |
| Lateral de cor suja | Textura esticada na parede | Peça lateral com cor limpa (o `rec` já faz) |
| Aro torto ou descentrado | Centro lido no olho | Leia dois extremos na régua e tire a média |
| Objeto redondo borrado de lado | Foi recortado | Torneie |
| Camadas da saia se cruzam na corrida | Alturas de pontos ou pesos diferentes | Mesmo `Cone`, mesmo `W`, `e` crescente |
| Desenho quebrado só no braço esquerdo | Textura em anéis, espelhada | `laje(segue=True)` |
| Bom no masculino, torto nos outros | Número sem régua | `P.R.Y`, `P.R.k`, `r` |
| Tudo tem o mesmo peso visual | Detalhe por toda parte | Tire; deixe áreas lisas |
| Cara de criança em adulto | Cabeça e olho grandes | Cabeça menor, olho em fenda, ombro largo |

## 11. Movimento

- Comece por poses fortes e peso, não por `sin`. Corrida: contato, baixo, passagem, alto, voo.
- As curvas passam pelas poses **sem parar** nelas. Parada em cada pose deixa o movimento duro.
- As partes se atrasam umas das outras: quadril, tronco, ombro, mão; depois cabelo e pano.
- Golpe tem quatro tempos: antecipa, acelera, bate, assenta. A pausa curta no impacto é o que dá força.
- Pé apoiado fica preso no mundo. O clipe traz `velocidade`, ou `avanco`, para o jogo mover o tamer junto.
- Emenda com o clipe vizinho: diferença zero.
- Resposta rápida ao comando. Agachar 0,37 s antes do pulo pareceu lento; hoje a saída é em 0,17 s.
- **Cada corpo tem seus clipes.** Não copie de um para outro.
- Meça (`mede_loco.py`, `mede_luta.py`, `folga.py`) e **olhe**: tira de quadros primeiro, GIF depois. Número bom não garante movimento bonito.
- Mostre em um tamer antes de levar aos três.

`luta.py` tem espada, escudo e arco. Em 29/12/2026 existe só no masculino e **aguarda avaliação**. Cajado ainda não tem clipe.

## 12. Exportar e provar

A prévia em Python é rápida e serve para trabalhar. O Blender mostra o contorno do jogo e é a prova final.

```bash
# traje: gera as cinco pecas e as misturas de um tamer, em saida/ e _prova/
cd uniforme/armaduras && python exporta.py noctiluna masculino

# fotos no Blender, 3 por vez (rode dentro de uniforme/; em PASTA, use o caminho completo)
C="espera:0 correr:0,.13,.3 rolar:.35 montado:0" G=35,150 bash filma.sh PASTA armaduras/_prova/noctiluna_masculino_completo.glb

# arma ou cajado na mao
C=arma:0 G=0,40 bash filma.sh PASTA armas/_prova/feminino_conde_cajado.glb
```

- Um traje novo só usa `ver3.py` (desenho e três corpos na mesma folha) depois de entrar na tabela de nomes desse arquivo.
- Confira também as misturas (`mix_a` a `mix_e`): capacete de um com o casaco do uniforme, e assim por diante.
- `rolar`, `montado` e `escalar` são os que mais atravessam. Compare com um traje aprovado antes de achar que é defeito novo.
- Reexportou um kit? Compare os arquivos que não deviam mudar com `md5sum`. Se um aprovado mudou, desfaça.
- Faltou `_dados/*.pkl` numa cópia nova do repositório? `python gerar.py masculino`, dentro de `uniforme/`; repita para os outros dois.

**Trabalhe rápido sem afobar a máquina:** prévias em paralelo (4 processos), 3 Blenders, comandos longos em segundo plano. Confira uma peça pequena antes de gerar tudo.

## 13. Mostrar e conversar

A pessoa decide por imagem. Entregue:

1. Uma folha com o desenho ao lado do 3D, com 45° e costas.
2. Uma folha nos três tamers.
3. GIF, se houver movimento.

O texto é curto: o que está pronto, o que ficou diferente do desenho, o que não foi testado e **uma** pergunta. Admita o ponto fraco. É mais útil que elogio e evita uma rodada.

Como interpretar as respostas:

- **"Aprovado"**: registre. A aparência não muda mais.
- **"Muito básico"**: faltou riqueza. Volte ao desenho, não ao detalhe.
- **"Pode modelar", "Pode levar"**: autoriza aquele passo, não o envio ao GitHub.
- **"Pode enviar"**, **"Juntar na main"**: duas autorizações diferentes.
- **"ótimo"** seguido de um pedido novo: siga em frente e deixe anotado o que ficou sem aprovação explícita.

## 14. Git

O repositório é público.

1. `python limpar_blend.py --gravar` na raiz, cerca de um minuto e meio.
2. Procure caminho local, e-mail e chave nos arquivos do envio.
3. Só os seus arquivos. Outras sessões trabalham na mesma pasta: não use `stash`, `reset` nem troque de ramo.
4. Autor com o e-mail `noreply` do GitHub, igual aos commits anteriores.
5. Depois de enviar, compare o commit do GitHub com o seu.
6. Para a `main`, só avanço direto, e só se ela pedir.

## 15. Exercício de calibração

Faça antes da primeira peça. Não grave nada por cima do que existe.

1. Abra [compara_cajados_1.jpg](../uniforme/armas/provas/compara_cajados_1.jpg) e [mage_1.jpg](../uniforme/armaduras/provas/mage_1.jpg). Esse é o piso, não o teto.
2. Rode os três exemplos deste guia e veja as imagens.
3. Rode `python olha_cajados.py cajados saida.jpg noctiluna 0,45,180` e ache **três** diferenças para o desenho. Elas existem. Se não achar, amplie: seu olho ainda não está calibrado.
4. Leia `noctiluna_cajado`, em `cajados.py`, e ligue cada chamada a uma parte da imagem.
5. No exemplo da saia, troque o perfil do `Cone` e some um avesso colorido. Veja nos três corpos.
6. Apague os arquivos de exemplo que você criou.

## 16. Pedido pronto

Para começar uma sessão nova, a pessoa pode colar isto e completar o que está entre colchetes:

> Leia `AGENTS.md` e `docs/GUIA_DE_CRIACAO.md` inteiros e faça o exercício de calibração antes de criar.
>
> Quero [o que é], baseado em [prancha ou criatura]. Vai servir em [masculino, feminino e robusto].
>
> Se não houver prancha, peça ao Codex os desenhos em cor e em argila e me mostre antes de modelar. Depois faça o inventário, meça na régua, modele uma peça completa e critique antes de seguir. Compare com o desenho de frente, a 45°, de perfil e de costas, e corrija até uma rodada sair sem defeito visível. Confira nos três corpos e no Blender.
>
> Me mostre o desenho ao lado do 3D e diga o que ficou diferente e o que não foi testado. Não mude nada aprovado e não envie ao GitHub sem eu pedir.

---

# Parte 2: Soulmonsters

Um mon não é um traje sem gente dentro. Tem corpo, rosto e temperamento próprios, e a pessoa dona do projeto percebe na hora quando a criatura virou um boneco genérico.

![Do volume cinza ao mon com rosto e movimento](criacao/mon_exemplo.jpg)

*O mon de exemplo da seção 21: volume cinza, cinco ângulos, cinco das dez caras e cinco momentos de animação. É simples de propósito: mostra o caminho, não o nível de riqueza. O nível está nas pranchas de `mascotes/tutorial/`.*

## 17. Antes de começar um mon

Leia nesta ordem:

1. [mascotes/CONTINUAR.md](../mascotes/CONTINUAR.md), inteiro: o que está pronto, o que foi reprovado, os comandos e os defeitos que voltam.
2. Em [mascotes/TUTORIAL_ESTILO.md](../mascotes/TUTORIAL_ESTILO.md), só a seção da família mais parecida com a sua. O documento é longo; procure com `grep -n "^###"`.
3. Em [mascotes/GUIA.md](../mascotes/GUIA.md), "Método da pele contínua" e "Movimento". A tabela "As regras", no começo, é do estilo antigo de peças soltas. **Não a use em mon novo.**

**Há dois jeitos de construir no repositório:**

| Jeito | Quem usa | Quando |
|---|---|---|
| Volume cinza com `Argila`, depois cor e movimento, em dois arquivos | Os lordes refeitos (966 a 968) e tudo de 969 em diante | **Mon novo. É o que este guia ensina** |
| `ReguaD`, `tronco_`, `cranio` e `bipede`, num arquivo só (seção 5.3 do CONTINUAR.md) | A maioria dos `_vivo` até o 965 | Para corrigir um mon que já nasceu assim |

Tudo roda em Python puro, sem Blender. Trabalhe de dentro de `mascotes/`.

## 18. O que faz um Soulmonster ser bom

- **Uma ideia, exagerada.** Diga em uma frase: *bicho + objeto + temperamento*. "Boi que carrega um celeiro nas costas." "Bebê gelatina com um linguão que vive no chão." Se a frase serve para dez criaturas, falta ideia.
- **A silhueta conta a ideia.** Pinte de preto, reduza a 60 pixels. A ideia ainda aparece?
- **Corpo em pele contínua.** Ombro, coxa e pescoço nascem do tronco. Peças soltas são para o que é solto: concha, folha, corda, arma.
- **O olho segue a arte.** Fenda, bola preta, olho aceso, fechado: copie o formato. O traço de anime entra só no acabamento.
- **Boca só se a arte tiver.** Se é um traço, é pintura.
- **O corpo obedece ao material.** Gelatina estica, pedra não dobra, pano atrasa, vela pinga. O movimento nasce daí.
- **A família se reconhece.** Bebê, criança, jovem e adulto dividem cor, símbolo e uma forma. O que muda é proporção, postura e função do objeto.

**Proporção por fase**

| Fase | Cabeça | Olho | Postura | Triângulos dos feitos (menor, mediana, maior) |
|---|---|---|---|---|
| Bebê | Quase o corpo todo | Grande e redondo, ou o da arte | Senta, rola, pula | 1.444 / 3.986 / 12.342 |
| Criança | Grande e baixa, pescoço curto | Grande | Curiosa, desajeitada | 1.216 / 7.872 / 12.302 |
| Jovem | Média | Mais estreito | Ágil, inclinada para a ação | 2.638 / 11.234 / 18.706 |
| Adulto | 0,12 a 0,22 da altura, quando é figura em pé | Fenda sob sobrancelha com volume | Peso, base larga, ombro forte | 3.914 / 16.100 / 29.952 |

Medido nas formas 966 a 1055. O limite combinado para os grandes e trabalhados é 30 mil.

**Adulto com cabeça grande e olho redondo é a reprovação mais comum.** Confira antes de qualquer detalhe. **Focinho comprido em felino ou morcego** vira lobo.

## 19. Do desenho ao volume cinza

1. **Desenho.** Se a pessoa mandou ficha, ela manda. Se não, peça ao Codex duas pranchas do mesmo mon, em frente, perfil e costas: cor (`dex/pranchas/NNN_3d.png`) e argila (`NNN_argila.png`). Modelo de pedido: [966_3d.pedido](../mascotes/dex/pranchas/966_3d.pedido).
2. **Inventário e régua**, como na seção 5. Anote a linha do chão, o meio da frente e o meio do perfil. No perfil, veja para que lado o mon olha.
3. **Número.** Olhe no CONTINUAR.md qual é o último usado. Número e nome inventados são provisórios: diga isso à pessoa.
4. **Volume** em `dex/nome_corpo.py`, sem cor nenhuma.
5. **Compare o cinza com o desenho** em frente, 45°, perfil e costas. Corrija aqui: é barato. Depois da pintura, não é.
6. **Lorde, montaria ou forma muito imponente:** mostre o volume cinza à pessoa e espere antes de pintar.

**As coordenadas** são as do desenho: `a` = distância do meio para o lado, `Y` = para baixo, como na imagem, `z` = para a frente. `Argila(metros_por_ponto, linha_do_chao)` converte o resto.

| A forma é | Use | Onde |
|---|---|---|
| Massa do corpo, bochecha, barriga, coxa | `bolha`, `g` (gomos que se fundem) | `goma`, `argila` |
| Buraco: boca, capuz, órbita | gomo com `cava=True`; `boca_d` | `argila`, `pao` |
| Pé, mão, olho saltado, botão | `ovo` | `cofre` |
| Braço, folha, chifre, cauda, pata em ponta | `tronco`, `gota`, `folha` | `manta`, `batuque`, `mare` |
| Cordão, borla, conta | `corda`, `borla` | `chorume` |
| Peça de torno: vidro, sino, casco | `torno`, `bojo` | `campanula`, `nectar` |
| Pelo e juba em mechas largas | `mecha`, `pena`, `mec` | `argila`, `bolor`, `novelo` |
| Asa de panos e nervuras | `leque`, `asa` | `argila`, `manta` |
| Concha, pétala, laço, pedra, fatia | `lente`, `petala`, `pedra`, `laje` | `batuque`, `truque`, `rocha`, `pao` |

Cada kit em `dex/` abre com uma linha dizendo o que tem. Veja todas de uma vez:

```bash
cd mascotes
head -qn 1 dex/cofre.py dex/campanula.py dex/chorume.py dex/bolor.py dex/palha.py dex/manta.py dex/novelo.py dex/cera.py dex/ferro.py dex/fumaca.py dex/mare.py dex/goma.py dex/truque.py dex/orvalho.py dex/fole.py dex/nectar.py dex/rocha.py dex/pao.py dex/rede.py dex/batuque.py
```

Família nova com material novo pede kit novo: `dex/material.py` para a forma e `material_vivo.py` para cor, olho e movimento. Não mude os kits existentes: há mon aprovado em cima deles.

## 20. Cor, rosto e movimento

**Cor.** Uma função por peça. `t.cor(cor, onde)` pinta, e a última vence. Dentro dela, `P_(A, t)` devolve `a, Y, z` do desenho: a mesma medida que você leu na régua serve para a barriga, a boca e a mancha. Cor chapada, uma sombra dura, contorno do jogo.

**Rosto.** O jogo desenha o olho a cada quadro. O modelo entrega a posição, a direção e as dez caras.

| O olho da arte é | Função | Onde |
|---|---|---|
| Branco, com íris em pé | `olho_v`, `olho_b` | `pao_vivo`, `goma_vivo` |
| Aceso, sem branco | `olho_p`, `olho_n` | `nectar_vivo`, `batuque_vivo` |
| Fechado, em arco | `olho_s` | `fole_vivo` |
| Um só, no meio | `globo` com `grava_c`; `olho_c` | `campanula_vivo`; `truque_vivo` |
| Meio escondido por franja | `olhar(..., um=True)` | `palha_vivo` |

Há funções com o mesmo nome em kits diferentes, e o último `import` vence. Confira de onde vem a sua.

- `solta=(x, y, z)` vira o olho: aumente o primeiro valor se ele some no perfil.
- Boca em traço: `boca=0` nas dez caras. Com `caras_g`, já sai assim.
- Boca de verdade: osso `queixo`, filho da cabeça, céu da boca escuro e `rv.fecha_boca(m)` no fim. Exemplo: `dex/1041_migalho_vivo.py`.

**Movimento.** São nove clipes, mais os de montaria:

| Clipe | O que tem de mostrar |
|---|---|
| `espera` | Respiração e temperamento; a ponta das peças atrasada |
| `andar` | Pé que empurra o chão, peso que cai. O bebê pode pular |
| `ataque` | A ação **deste** mon, com o objeto dele. Nunca um golpe genérico |
| `dano`, `queda` | Tranco e recuo; queda em quatro tempos, com o rosto visível no fim |
| `vitoria` | Alegria do jeito dele |
| `natural` | Uma pequena cena sozinho: o que ele faz quando ninguém olha |
| `reacao` | Percebe algo perto |
| `carinho` | Gravado por último, com um comando |
| montaria | Só em quem carrega o tamer; veja abaixo |

As poses são dicionários pequenos que se somam: `{**no, **C(...), **F(...), 'salto': .02}`. Um ângulo em graus por osso; `@~osso` desliza, em metros; `@f_E` leva o pé; `pos` move o corpo; `salto` tira do chão. Folha, orelha, cauda e pano recebem a mesma curva da cabeça **com atraso** e um pouco maior.

**Montaria.** O tamer sai de um programa próprio, para os três corpos. Copie o caso parecido: na sela, `sela.py`; na rede, `balanco.py`; na cabine, `cabine.py`; em voo, `voo_tamer.py`. As notas estão no TUTORIAL_ESTILO.md.

## 21. Exemplo completo, que roda

Primeiro o volume. Salve como `mascotes/dex/exemplo_corpo.py`:

```python
"""Volume do mon de exemplo. a = lado, Y = para baixo (como na imagem), z = para a frente, em pontos do desenho; chao em Y 450."""
from pao import *
A = Argila(.0014, 450); g = A.g                                            # metros por ponto, linha do chao
bolha(g, 'corpo', 'barriga', (0, 330, 0), 150, 104, 138, 30)               # centro, meia largura, meia altura, meia profundidade, quanto funde
bolha(g, 'corpo', 'cabeca', (0, 214, 6), 172, 134, 154, 34)
bolha(g, 'corpo', 'bochecha', (96, 262, 84), 62, 48, 60, 26)
g('corpo', 'coto', [(0, 96, 0, 40, 36), (0, 70, -4, 20, 18)], 24)          # de onde nasce o broto
ovo(A, 'pe', (74, 424, 44), 50, 27, 70, 16, 9, True)                       # True = faz o par
tronco(A, 'braco', [(128, 302, 16, 16, 16), (168, 322, 34, 25, 23), (186, 352, 50, 27, 24), (186, 374, 56, .5, .5)], 12, True, 3, (0, 0, 1))
tronco(A, 'folha', [(4, 84, -4, 8, 7), (34, 40, -6, 30, 11), (84, 6, -14, 46, 13), (144, 0, -26, 32, 9), (194, 18, -36, .5, .5)], 12, True, 3, (0, -.45, 1))
ovo(A, 'coxa', (72, 392, 26), 30, 30, 30, 10, 6, True)                     # quase escondida: da um quadril ao pe
A.k.update(corpo=.0095); TRI = dict(corpo=2600)
if __name__ == '__main__': foto(A, TRI, 'exemplo', .70)
```

Depois a cor, o rosto e o movimento, em `mascotes/dex/9001_exemplo_vivo.py`:

```python
"""Mon de exemplo do guia: broto bebe, com folhas que demoram a acompanhar o corpo."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from pao_vivo import *
import exemplo_corpo as mc
A = mc.A; p = lambda *q: tuple(A.p(*q))
VD, VDE, CRM, CRME, FO_, FOE_, ROS, TRC = map(c1, ('38b59c', '1f7f7c', 'fdebc8', 'e3bd94', 'f2a33c', 'c96a26', 'f58f7c', '3a2430'))      # cor e sombra
# 1. ossos: nome, pai, junta, par
m = Mascote('Exemplo', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 400, 0), 0), ('cabeca', 'quadril', (0, 300, 0), 0), ('folha', 'cabeca', (6, 84, -4), 1), ('ponta', 'folha', (100, 18, -16), 1), ('braco', 'quadril', (130, 304, 18), 1), ('coxa', 'quadril', (72, 376, 20), 1), ('pe', 'coxa', (74, 424, 30), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
# 2. pintura: cor chapada, uma sombra dura; a ultima vence
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(VD); t.cor(VDE, Y > 388 - .0012 * b ** 2 + .10 * z)
    t.cor(CRM, (z > 0) & (np.hypot(b / 92, (Y - 356) / 66) < 1)); t.cor(CRME, (z > 0) & (np.hypot(b / 92, (Y - 356) / 66) < 1) & (Y > 402))
    t.cor(ROS, (z > 0) & (np.hypot((b - 118) / 21, (Y - 268) / 11) < 1)); t.cor(TRC, (z > 0) & (linha_(b, Y, [(0, 277), (12, 275), (24, 266)]) < 2.6)); return t.img
def folha_(t): t.cor(FO_); t.cor(FOE_, (t.n[..., 1] < -.25) | (abs((t.u * 2) % 1 - .5) < .02)); return t.img
def mao_(t): t.cor(VD); t.cor(VDE, t.n[..., 1] < -.25); t.cor(CRM, t.v > .56); t.cor(CRME, (t.v > .56) & (t.n[..., 1] < -.25)); return t.img      # mao de outra cor: o braco aparece no perfil
FO = dict(folha=(('folha', 'ponta'), (.52,), folha_, 1.3), braco=u1('braco', mao_, 1.1), coxa=u1('coxa', liso(VDE, VDE), .3), pe=u1('pe', liso(CRM, CRME, -.25), 1.1))
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'cabeca', dict(corpo=(corpo_, 1.6)), FO)
pesap(m, A, PL, 'corpo', ('cabeca', 'quadril'), lambda a, Y, z: [suave_((Y - 268) / 84)])      # a pele passa da cabeca ao quadril sem dobra seca
# 3. movimento: poses pequenas que se somam
M = Maquina(m, {'f_E': ('coxa_E', [], 'pe_E', []), 'f_D': ('coxa_D', [], 'pe_D', [])}); no = M.no
C = lambda y=0., x=0, g=0, z=0: {**D_('cabeca', 0, y), 'cabeca': (x, g, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
F = lambda z=0, x=0: {**par_('folha', x, 0, z), **par_('ponta', x * 1.3, 0, z * 1.5)}; B = lambda z=0, x=0: par_('braco', x, 0, z)
P = lambda x=0, y=0, z=0, g=0: {'@f_E': (x, y, z, g, 1), '@f_D': (-x, y, z, g, 1)}                    # pes: lado, alto, frente, ponta
esp = lambda t: {**no, **C(.008 * S(t), 1.5 * S(t, 1, -.1), 0, 1.5 * S(t, 1, .2)), **F(5 * S(t, 1, -.2)), **B(4 * S(t, 1, -.1)), **P()}; Z = esp(0)
def andar(t): s = S(t, 2, -.12); return {'@f_E': anda(.10, t, 1.5, .55, .56, 16), '@f_D': anda(.10, t + .5, 1.5, .55, .56, 16), 'pos': (0, .010 * s, 0), **Q(4, 5 * S(t), 6 * S(t)), **C(.010 * s, 0, -5 * S(t), -5 * S(t, 1, -.08)), **F(11 * S(t, 2, -.28)), 'braco_E': (-24 * S(t, 1, .2), 0, 6), 'braco_D': (24 * S(t, 1, .2), 0, -6)}
arma = {'pos': (0, 0, -.05), **Q(-10), **C(-.045, -8), **F(26, -10), **B(16, 20), **P()}                       # antecipa: encolhe
bate = {'pos': (0, .03, .17), **Q(22), **C(.030, 6), **F(-24, -30), **B(34, -30), 'salto': .02, **P(.01, 0, .10, 8)}  # cabecada
ataque = cena((0, Z), (.30, arma), (.40, {**arma, **C(-.055, -11)}), (.55, bate, 'bate'), (.64, {**bate, **F(20, 16)}), (.84, {**Q(-4), **C(-.012), **F(-8), **B(4), **P()}), (1, Z))
susto = {'pos': (0, 0, -.07), **Q(-15, 8, 6), **C(-.040, -6), **F(30, 14), **B(40), **P(0, 0, -.05)}
dano = cena((0, Z), (.15, susto, 'bate'), (.42, {'pos': (0, 0, -.05), **Q(6, -4, -4), **C(.022), **F(-14), **B(8), **P()}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .14 * h, **Q(-5 * h, 0, 7 * S(t)), **C(.030 * h - .040 * g, 0, 9 * S(t, 1, .1)), **F(26 * h - 16 * g), **B(80 * h + 14), **P(.02 * h, .10 * h, 0, 20 * h)}
fim = {'pos': (0, -.045, 0), **Q(-4, 0, 7), **C(-.060, 5, 0, 12), **F(-34, 12), **B(8, -10), **P(.03, 0, .06)}
queda = cena((0, Z), (.14, susto, 'bate'), (.34, {**Q(-4, 0, -8), **C(.020, -5), **F(14), **B(24), **P()}), (.56, {**fim, **C(-.085, 9, 0, 15)}, 'cai'), (.68, {**fim, **C(-.045, 3, 0, 9), **F(-18, 6)}, 'bate'), (.80, fim), (1, fim))
M.faz(dict(espera=2.4, andar=.7, ataque=1.1, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
M.gesto('natural', 72, (12, {**C(.01, -10, 14), **F(16)}), (26, {**C(-.03, 10, -16), **F(-14)}), (40, {**C(.02, -6, 0, 10), **F(24), **B(50)}), (56, {**C(-.01, 4), **F(-8), **B(6)}))
M.gesto('reacao', 36, (5, {**C(.03, -10), **F(34), **B(36)}, 'bate'), (14, {**Q(6), **C(-.01, 6, 14), **F(6)}), (26, {**C(0, 0, -8), **F(-8)}))
# 4. rosto: olho desenhado pelo jogo; boca so em traco, entao boca=0 nas dez caras
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'exemplo', 72, 222, 34, 42, 0, volta='38b59c', parte='corpo', solta=(1.15, .5, 1))
CARAS = caras_g(-.05, 1.4, 1.1)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
```

```bash
cd mascotes
python dex/exemplo_corpo.py                                   # volume cinza em ferramentas/_saida/volexemplo.png
python ferramentas/oficina.py gera 9001_exemplo               # 4.652 triangulos, 0 erros
python foto.py saida.png 9001_exemplo_vivo pose=espera L=380  # frente, 45, perfil, costas
python tira.py tira.png 9001_exemplo_vivo giro=50 quadros=8   # uma linha por clipe
python flutua.py 9001_exemplo_vivo                            # pes no chao e emenda do laco
python pisada.py 9001_exemplo_vivo                            # escorregao do pe e velocidade para o jogo
python ferramentas/oficina.py carinho 9001_exemplo            # sempre por ultimo: gerar de novo apaga
python ferramentas/oficina.py confere 9001_exemplo            # clipes, dez caras, aprovados intactos
```

**Rode sempre o `_corpo.py` antes de `gera`** quando mudar a forma: ele prepara as peles em paralelo.

O que a crítica pegou neste exemplo, mesmo com "0 erros" desde a primeira versão:

| O que se viu | Conserto |
|---|---|
| Folhas deitadas: de frente eram dois riscos | Virar a largura para a frente, no último argumento do `tronco` |
| Sombra embaixo da bochecha em recorte duro | Uma sombra só, pela altura, com curva |
| Pés que só subiam e desciam | Osso de coxa e `anda(...)`: o pé empurra para trás |
| Braço sumia no perfil, da cor do corpo | Mão creme |
| Na queda, a cara no chão escondia o rosto | Menos giro da cabeça, corpo tombado de lado |

**É este o trabalho.** O validador aprovou todas as versões. Só o olho reprovou.

## 22. Crítica própria de mon

Além da lista da seção 10:

- [ ] A frase da ideia ainda aparece na silhueta?
- [ ] Frente, perfil e costas ao lado da arte, na mesma altura: larguras de cabeça, ombro, cintura e pé batem?
- [ ] A idade está certa? Adulto parece adulto?
- [ ] O olho tem a forma da arte? Aparece no perfil e a 45°?
- [ ] As dez caras são diferentes entre si? Em `dormindo` e `feliz`, o traço aparece contra a cor da pele?
- [ ] Alguma peça que a arte não tem? Alguma que falta?
- [ ] Os pés tocam o chão em todos os clipes? Alguma ponta mais baixa levanta o corpo?
- [ ] O golpe seria reconhecido sem saber o nome do mon?
- [ ] Ao lado de dois aprovados, parece do mesmo jogo?

**Olhe com o contorno e a luz do jogo**, no visor (CONTINUAR.md, seção 4). `foto.py` serve para a forma, não para aprovar. O visor não está no git; se faltar, peça a pasta à pessoa e diga que a aprovação visual ficou pendente. `foto.py` com `poses=1` ainda falha em mon que tem `natural` e `reacao`: use `tira.py`.

| Sintoma | Causa provável | Conserto |
|---|---|---|
| Topo do corpo em degraus | Muitas fatias juntas | Poucas `bolha` maiores |
| Contorno do jogo vira mancha preta | Gomos pequenos com vale fundo | Mais fusão, ou menos gomos |
| Pele rasga ou dobra seca | Peso muda de osso de repente | `pesap` com `suave_` e faixa mais larga |
| Olho some dentro da pele, sem erro | Direção calculada de frente em focinho estreito | `olho_n(..., de=(z, normal))` |
| Mechas viram folhas, dentes ou tentáculos | Finas, muitas ou penduradas | Poucas, largas, nascidas da pele |
| Corpo pula no gesto | Uma fita ou arma ficou mais baixa que o pé | Diminua o balanço dela |
| Mão do carinho sem lugar | Peça solta na frente | `SEM="osso|osso"` antes do comando |
| Mon fraco ao lado do desenho | Volume tímido | Volte ao cinza e exagere; não ponha mais detalhe |

## 23. Mostrar e registrar

Mostre a família inteira ou três mons por vez, numa prancha com a arte ao lado de 45°, frente, perfil, costas e duas caras (`oficina.py prancha`, CONTINUAR.md, seção 5.10). Diga o que ficou diferente da arte e que nada foi testado no jogo.

Depois da resposta, registre no TUTORIAL_ESTILO.md (prancha, lições, situação) e no CONTINUAR.md (número, nome, próxima). Guarde também o `SEM` usado no carinho: sem ele, a próxima pessoa não consegue regerar igual.

**Exercício de calibração para mons:** rode o exemplo da seção 21; depois abra `dex/migalho_corpo.py`, `dex/1041_migalho_vivo.py` e a [prancha da família](../mascotes/tutorial/estilo_121_familia_fornalodonte.jpg) e ligue cada linha a uma parte da imagem. Por fim, transforme o exemplo em outra criatura, com outra ideia, mudando só o volume e um golpe. Apague tudo no fim: os dois `.py`, o `.glb` e a textura em `dex/`, e a cópia em `ferramentas/visor/`.

## 24. Pedido pronto para Soulmonster

> Leia `AGENTS.md`, `docs/GUIA_DE_CRIACAO.md` (com atenção à parte 2) e `mascotes/CONTINUAR.md`. Faça o exercício de calibração para mons antes de criar.
>
> Quero [nome ou ideia do mon], fase [bebê, criança, jovem ou adulto], a partir de [ficha ou descrição]. [Se for montaria, diga como o tamer vai.]
>
> Se não houver ficha, peça ao Codex as pranchas em cor e em argila e me mostre antes de modelar. Faça primeiro o volume cinza e compare com o desenho em frente, perfil e costas. Só depois ponha cor, rosto com dez caras e os clipes. O ataque e a cena `natural` têm de ser só dele.
>
> Confira no visor, com o contorno do jogo, e ao lado de dois mons aprovados. Me mostre a prancha e diga o que ficou diferente e o que não foi testado. Não mude mon aprovado e não envie ao GitHub sem eu pedir.
