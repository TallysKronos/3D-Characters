# Manual das bases neutras, para qualquer IA

Para Claude, GPT ou outro agente com acesso a terminal. Com este arquivo você cria ou customiza roupas, armaduras, armas, objetos, itens, cenário, natureza, comida, acessórios do parceiro, cavernas, ruínas, efeitos de golpe, fazenda, ninhos, estátuas, letreiros, portais e transportes no estilo do jogo, sem modelar do zero e sem conhecer a conversa que deu origem às bases.

## 1. A ideia

Uma **forma lisa** já pronta, uma **folha de pintura com lugares fixos** e **encaixes** para enfeite. Você escreve uma receita curta; o código faz a malha, a textura, a sombra, o contorno e o `.glb`.

- A pintura não depende da forma: o mesmo desenho serve em espada reta ou curva, e a mesma roupa veste os três corpos.
- Você **não** calcula vértice, não abre o Blender e não pinta sombra.
- Uma peça custa de 1 a 10 linhas. Se passou de 20, escolha outra forma ou veja a seção 9.

## 2. Preparar (uma vez)

Python 3.12 ou mais novo, com `numpy` e `Pillow`. Testado no Windows, com o Git Bash. Rode tudo dentro de `uniforme/bases/`.

```bash
pip install numpy pillow
cd uniforme/bases
python lista.py                # as bases que existem
```

Só para **roupa e armadura**, gere também os dados dos três corpos (não vão para o git). Um comando por corpo, e eles podem rodar ao mesmo tempo:

```bash
python preparar.py
```

Armas, objetos, itens, cenário, natureza, coleta, masmorra, fazenda, marcos e transporte não precisam disso.

## 3. O caminho, sempre o mesmo

1. **Escolha a base** na tabela da seção 4.
2. **Consulte** sem abrir o código: `python lista.py espada camisa`. Sai cada forma, área da folha e encaixe.
3. **Escreva a receita** num arquivo seu, `receitas_minhas.py` (seção 5). Não edite as receitas dos outros.
4. **Gere**: `python gera.py minhas`.
5. **Olhe a foto** em `_prova/minhas.jpg`. Abrir a imagem é obrigatório: o programa não sabe se ficou feio.
6. **Corrija uma coisa por vez** e gere de novo.
7. **Entregue** o `.glb`, a foto e o que não foi testado.

Não leia `kit.py`, `vestuario.py` ou as receitas inteiras antes de começar. `lista.py` e este manual bastam para quase tudo.

## 4. Qual base usar

| Quero fazer | Base | Gerar com |
|---|---|---|
| Espada, adaga, escudo, arco, cajado | `espada` `escudo` `arco` `cajado` | `gera.py` |
| Poção, vaso, barril, saco, balde, lampião | `pote` | `gera.py` |
| Baú, caixote, placa, medalha, ferramenta, móvel | `bau` `caixa` `placa` `medalha` `ferramenta` `movel` | `gera.py` |
| Item de bolsa, com ícone | `pedra` `chapa` `ponta` `fruto` `concha` `papel` `comida` `joia` `peca` `fibra` `nucleo` | `gera.py` |
| Casa, cerca, bancada, treino, feira, praça | `parede` `estrutura` `bancada` `treino` `cena` | `gera.py` |
| Árvore, flor, pedra, coral | `arvore` `planta` `rocha` `mar` | `gera.py` |
| Minério, peixe, prato, relíquia, apetrecho | `veio` `peixe` `prato` `reliquia` `apetrecho` | `gera.py` |
| Caverna: parede, canto, chão, teto, rampa, ponte, abismo | `gruta` | `gera.py` |
| Ruína: parede, arco, coluna, escada, ponte, abismo | `ruina` | `gera.py` |
| Porta, grade, alavanca, placa de pressão, tocha, altar, totem, selo, cristal | `mecanismo` | `gera.py` |
| Ninho de criatura | `ninho` | `gera.py` |
| Casinha de criatura | `casinha` | `gera.py` |
| Comedouro, bebedouro, cama, brinquedo, placa com nome | `trato` | `gera.py` |
| Cerca e portão da fazenda | `cercado` | `gera.py` |
| Estátua de Soulmonster, com base trocável | `estatua` | `gera.py` |
| Obelisco, arco, círculo de pedras, relógio, sino, farol, memorial, globo | `monumento` | `gera.py` |
| Portal entre mapas | `portal` | `gera.py` |
| Letreiro de loja, seta, placa de rua | `letreiro` | `gera.py` |
| Totem de viagem | `viagem` | `gera.py` |
| Mapa na parede, no cavalete ou na mesa | `quadro` | `gera.py` |
| Barco, canoa, jangada, carroça, carruagem, bonde, trenó, nave, cesto de balão | `casco` | `gera.py` |
| Banco, sofá, almofada, poltrona de piloto, cestinho do parceiro | `assento` | `gera.py` |
| Roda, hélice, remo, leme, timão, asa | `motor` | `gera.py` |
| Vela, balão, toldo, lanterna, bandeira, boia, âncora, carga | `adorno` | `gera.py` |
| Figura de proa com Soulmonster | `proa` | `gera.py` |
| Projétil, corte, impacto, explosão, escudo, cura, aviso no chão | `golpe` `aviso` | `fluido.py` |
| Chapéu, máscara, capa, mochila, camisa, calça, saia, sapato | `roupa` | `vestuario.py` |
| Conjunto de armadura | `armadura` | `armadura.py` |
| Coleira, laço, peitoral, capa, sela, alforje ou enfeite de criatura | `parceiro` | `parceiro.py` |
| Chefe, traje de criatura, silhueta única | nenhuma: é trabalho à mão | `../armas`, `../armaduras` |

As fotos das formas lisas estão em `_prova/*_neutras.jpg` e os mapas em `mapas/`.

## 5. Objetos, armas, itens e cenário

Crie `receitas_minhas.py`. Este exemplo roda como está:

```python
# arquivo: receitas_minhas.py
from armas import *
from objetos import *
from coleta import *          # traz junto itens, cenario e natureza

def todas():
    return [
        # so cores e formas
        lambda: pote('pocao-de-mel', '#f2a93b #ffe2a0 #ffffff #b5651d', 'redondo', 'rolha'),

        # com pintura: o.pinta(area, funcao) desenha naquele lugar da folha
        lambda: escudo('aurora', '#3f7fd6 #24407f #ffd166 #f4efe4', 'brasao', pinta=lambda o: o.pinta('frente', lambda p: (
            p.fundo('b'), p.beira(.55, 'a', 'onda', 4, .12), p.simb('sol', .5, .40, .18, 'c')))),

        # com enfeite 3D: o.E tem os pontos de encaixe, em metros
        lambda: espada('gelo', '#8fd6f2 #3a6ea5 #ffffff #dfe9f2', 'serra', 'asa', 'gema',
            pinta=lambda o: o.pinta('lamina', lambda p: (p.fundo('a'), p.beira(.60, 'b', 'dente', 3, .15), p.simb('brilho', .5, .30, .16, 'c'))),
            enfeita=lambda o: [o.chifre(o.E[k], (s, 0, .6), .09, .014, 'c') for k, s in (('lado_d', 1), ('lado_e', -1))]),

        lambda: arvore('pessegueiro', '#f7b2c4 #e88aa6 #ffd9a0 #7a5236', 'nuvem', tam=.9, k=4),
        lambda: joia('broche-do-vento', '#9fe6cf #3f6a6b #ffffff #e0b23e', 'broche', 'folha'),
    ]
```

```bash
python gera.py minhas            # o grupo inteiro
python gera.py minhas gelo       # so mostra os que tem "gelo" no nome
python confere.py minhas         # diz qual receita quebrou e por que
```

Sai `saida/<base>/<nome>.glb`, `_prova/minhas.jpg` e o mapa de cada base usada. Para o ícone de bolsa com fundo transparente:

```python
# arquivo: icone.py
from receitas_minhas import todas
for f in todas():
    o = f(); o.icone(256, arq=f'saida/icones/{o.nome}.png')
```

**Cavernas e ruínas.** `familia(base, nome, cores, pinta, enfeita, formas)` faz o conjunto inteiro com uma pintura só. Crie `receitas_minha_masmorra.py`:

```python
# arquivo: receitas_minha_masmorra.py
from receitas_masmorra import *

GELO = J(P('parede', *camada((.34, '#9cc4e4'), (.66, '#7fa9d4')), fendas('#5b83b0', 8, 4)),
         P('chao', manchas('#ffffff', 12, .05)), P('topo', manchas('#ffffff', 10, .06)))

def todas():
    return [
        *familia(gruta, 'gelo', '#b9dcf2 #5b83b0 #e8fbff #ffffff', GELO,
                 {'parede-2': cristais((.5, 0, .7, .12, .3))}, [*GRUTA, 'parede-2', 'chao-2']),
        *familia(mecanismo, 'mec-gelo', '#b9dcf2 #5b83b0 #ffe08a #8d8a96', MLUA, {}, ['porta', 'selo', 'cristal']),
    ]
```

```bash
python lista.py gruta ruina mecanismo      # formas e áreas
python confere.py minha_masmorra           # acha receita quebrada
python gera.py minha_masmorra              # grava os .glb, os mapas e a foto
python neutras.py masmorra                 # as formas lisas
python receitas_masmorra.py eco            # a sala montada de um tema pronto
```

- **Três famílias:** `gruta` é rocha natural, `ruina` é pedra construída e `mecanismo` são as peças de jogo. Porta e grade cabem no `arco` da ruína e na `boca` da gruta.
- **Medidas:** quadra de 2 m, parede de 2,6 m, piso de 12 cm. A origem é o meio da quadra, no chão. A escada e a rampa sobem meio andar (1,3 m).
- **Onde pôr:** parede e abismo ficam na beirada da quadra, virados para −y; gire de 90 em 90 graus. `canto` faz a sala virar para dentro e `quina` faz a rocha sair; cada um cobre duas beiradas. O `teto` vai na altura 2,6. Peça de jogo sobre o piso vai na altura 0,12.
- **Variar a rocha:** número no fim da forma (`parede-2`) muda o amassado. As pontas são sempre iguais, então qualquer uma emenda em qualquer outra.
- **Desenho que fecha na emenda:** na área `parede`, use um número par de repetições. `camada` já faz isso.
- **Enfeite na rocha:** `rente(o, x, z)` devolve o ponto na frente da parede. `raizes`, `cristais`, `escora`, `trilho`, `lascas` e `cogumelos` já vêm prontos.
- **Dois estados:** alavanca, placa, tocha, braseiro e cristal têm a segunda forma (`-acionada`, `-apertada`, `-apagada`, `-partido`). Troque o modelo no jogo.
- **Nome é arquivo:** use um começo diferente para cada família (`mec-lua`, `ruina-sol`), senão um conjunto grava por cima do outro.

Defeitos conhecidos, ainda sem conserto:

- A beirada do abismo da gruta avança até 30 cm sobre o piso vizinho e parece uma moldura.
- No encontro de dois abismos retos, as beiradas se cruzam. Use `abismo-canto` ou `abismo-quina`.
- As peças da gruta são abertas por baixo: só aparece com a câmera abaixo do piso.
- Nas pedrinhas da alavanca e nos degraus da escada, o desenho de tijolo fica miúdo.
- A chama é um cone parado. Movimento e luz são do jogo.
- Não conferido no jogo, e sem colisão.

**Fazenda e ninhos.** `tratos` e `cercas` fazem a linha inteira de um tema; ninho e casinha ganham uma receita cada. Crie `receitas_minha_fazenda.py`:

```python
# arquivo: receitas_minha_fazenda.py
from receitas_fazenda import *

def todas():
    return [
        um(ninho, 'outono-galho', '#8a5a36 #6b4226 #e08a3c #b98550', 'galho', P('cama', F('#f0b45a'), tufos('#d97a2e', 40, .05))),
        um(casinha, 'outono-redonda', '#f6e3c0 #c96a2e #ffd35a #7a4a2c', 'redonda',
           J(P('telhado', B(.8, '#a84f22', 'onda', 12, .08)), P('chao', palha())), emblema('folha')),
        *tratos('outono', '#fff1dc', '#d97a2e', '#7a4a2c', 'folha', pano='#c9552e', formas=['comedouro-cheio', 'cesto', 'plaquinha']),
        *cercas('outono', '#c98f55', '#d97a2e', '#ffd35a', '#7a4a2c', ['estaca', 'portao', 'poste'], P('frente', casca('#7a4a2c', 24, 3))),
    ]
```

```bash
python lista.py ninho casinha trato cercado   # formas, áreas e encaixes
python confere.py minha_fazenda               # acha receita quebrada
python gera.py minha_fazenda                  # grava os .glb, os mapas e a foto
python neutras.py fazenda                     # as formas lisas
python receitas_fazenda.py lagoa              # a fazendinha montada de um tema pronto
```

- **Quatro famílias:** `ninho`, `casinha`, `trato` (comida, água, descanso, brinquedo e placa) e `cercado`.
- **Medidas:** ninho de cerca de 2 m; o `suspenso` tem 1,5 m. Porta de cerca de 1,5 m de altura e 1 m de largura. Lance de cerca de 2 m, com 1 m de altura. Arco do portão de 2,3 m.
- **Ovo:** ponha no encaixe `o.E['ovo']`, que já está na altura da cama.
- **Cercado:** a origem é o meio do lance, e cada lance traz só o poste da esquerda. Feche o último com a forma `poste`, 1 m à direita do meio dele. Para virar, gire 90 graus.
- **Nome do parceiro:** `plaquinha` e `plaquinha-ovo` saem sem nome. O texto é do jogo, na frente de `o.E['nome']`.
- **Dois estados:** comedouro, bebedouro e cocho têm a forma `-cheio`; o portão tem a forma `-aberto`. Troque o modelo no jogo.
- **Cores de `tratos`:** louça ou tecido claro, segunda cor, madeira e símbolo. `agua`, `racao` e `pano` trocam o resto.
- **Área dividida:** na `cama`, a cabeceira e a beirada usam a mesma área `frente`. Desenho ali aparece nas duas e estica; figura na cabeceira vai como relevo. No comedouro, a área `corpo` começa por dentro: a borda fica perto de .5 e o pé, perto de .9.

Defeitos conhecidos, ainda sem conserto:

- Os tufos no alto da `toca` são finos e parecem riscos de longe; no tema de neve, quase somem.
- As raízes do `toco` terminam em ponta.
- Os gomos da `abobora` são rasos: quem os mostra é a pintura.
- Na cerca de `pedra`, as pedras parecem bolas em fileira.
- As peças são abertas por baixo.
- A água é parada. Movimento e som são do jogo.
- Não conferido no jogo, e sem colisão.

**Marcos, letreiros e portais.** Seis famílias: `estatua`, `monumento`, `portal`, `letreiro`, `viagem` (totem) e `quadro` (mapa). Crie `receitas_meus_marcos.py`:

```python
# arquivo: receitas_meus_marcos.py
from receitas_marco import *

def todas():
    c = '#f6e3c0 #c98f55 #ffd35a #7a4a2c'                  # pedra, segunda cor, detalhe, madeira
    return [
        E_('quadrada', 'outono-dober', '#d9a066 #c9a27a #ffd35a #7a4a2c', 'dober', P('letra', dizeres('folha', '#fff1dc', y=(.72, .84))), ('vitoria', .6)),
        um(monumento, 'outono-relogio', c, 'relogio', J(P('face', mostrador()), P('topo', telhas('#c9552e', '#a84320', 16)))),
        *passagem('outono', c, 'arco', [gelo('#d2b27c', 16, 4)], redemoinho('#a8431f', '#d97a2e', '#ffc46a', simb='folha'), apagado=True),
        placa_('outono', 'redondo', 'pao', c, '#fff1dc', '#d9913f', '#8a4f24'),
        *totem('outono', c, 'coluna', [veia('#d2b27c')], selo('folha', '#f6e3c0', '#d97a2e', '#ffd35a'), ('#fff6d6', '#ffb93c')),
        um(quadro, 'outono-mapa', c, 'moldura', P('mapa', mapa('#9fd0d6', '#e8b866', '#f8e7bd', '#c9702e', g=11))),
    ]
```

```bash
python lista.py estatua monumento portal letreiro viagem quadro   # formas, áreas e encaixes
python confere.py meus_marcos                 # acha receita quebrada
python gera.py meus_marcos                    # grava os .glb, os mapas e a foto
python neutras.py marco                       # as formas lisas
python marco.py estatuas                      # todos os Soulmonsters em pedra
python receitas_marco.py mare                 # a pracinha montada de um tema pronto
```

- **Estátua é sempre um Soulmonster.** `E_(base, nome, cores, bicho, pintura, pose, tam)`. O bicho é qualquer um com modelo em `mascotes/`, com ou sem o número. Não invente figura: se falta o modelo, faça o Soulmonster primeiro.
- **Cor da estátua:** a primeira cor vira quatro tons da mesma pedra. Mármore `#e9dfcb`, bronze `#d99a4a`, cobre velho `#8fb5a4`, gelo `#cfe6f5`, ouro `#e8c36a`.
- **Base:** `redonda`, `quadrada`, `degraus`, `rocha` ou `flor`. Ela cresce quando o bicho é largo. `base-redonda` e as outras saem vazias; o topo está em `o.E['figura']`.
- **Pose:** `('vitoria', .6)` congela a animação em 60% do tempo. Clipes: `espera andar ataque dano vitoria queda carinho`.
- **Dois estados:** `-apagado` tira a luz do portal; `-aceso` acende o totem. Troque o modelo no jogo.
- **Medidas:** vão do portal de cerca de 2 m por 2,8 m. Estátua de 1,6 m mais a base. Farol de 5 m.
- **Letreiro de parede:** a parede fica em x = 0 e a placa sai para +x. Lê-se dos dois lados. `placa_(tema, forma, desenho, cores, fundo, c, c2)` faz tudo; desenhos: `frasco espada pao peixe caneca ovo martelo camisa pata` e os símbolos do kit.
- **Texto é do jogo.** As placas saem com símbolo e riscos. Escreva na frente de `o.E['texto']` ou `o.E['nome']`.
- **Mapa:** `mapa(...)` desenha uma terra inventada, só para mostrar a pintura; `g` muda a terra. O mapa de verdade entra com `P('mapa', cola('meu_mapa.png'))`, na proporção de 980 por 650.
- **Quadro `redondo` e `folha`:** cortam os cantos do mapa. Use `junto=True`.

Defeitos conhecidos, ainda sem conserto:

- Os portais redondos (`anel`, `lua`, `nuvem`, `espelho`) são estreitos perto do chão.
- Nas `setas`, o poste cobre parte do texto por trás, e as três placas usam a mesma pintura.
- Estátua de Véuprumo tem cerca de 25 mil triângulos e a de Tigre, 18 mil. As outras ficam abaixo de 9 mil.
- Cervarco, Véuprumo e Fuligato têm muita peça fina e ficam confusos de longe.
- O redemoinho do portal é parado, e a luz do farol e do totem não ilumina. Movimento, luz e som são do jogo.
- Os ponteiros do relógio são fixos, às quatro horas.
- Não conferido no jogo, e sem colisão.

**Transporte.** Cinco famílias: `casco`, `assento`, `motor` (o que gira, rema ou bate), `adorno` (vela, balão, toldo, luz, carga) e `proa` (um Soulmonster entalhado). Cada peça sai num arquivo; o jogo junta pelos encaixes do casco. Crie `receitas_meu_transporte.py`:

```python
# arquivo: receitas_meu_transporte.py
from receitas_transporte import *

def todas():
    c = '#f6e3c0 #e8c48a #ffd35a #7a4a2c'                  # principal, por dentro, detalhe, madeira
    return tema_('outono', c, {
        'casco bote': J(lados(costado('#c9552e', '#9a3d1f', '#fff1dc', 3, .28, 8)), P('chao', tabuado('#dba86c', '#a8713f'))),
        'casco cesto': P('cabine', trama('#e0ad62', '#c08a42')),
        'assento tabua': P('estofo', listras('#fff1dc', 5)),
        'motor remo': (P('pa', ponta('#fff1dc', '#c9552e')), '#a8713f #fff1dc #ffd35a #7a4a2c'),      # (pintura, cores só desta peça)
        'adorno vela-ponta': vela_('#fff1dc', 'folha', '#c9552e', '#ffb45a', .70, .075),
        'adorno balao': gomos(6, '#c9552e', '#ffb45a', renda(.15, '#7a4a2c', 12, .05)),
        'proa dober': (None, '#c98f55 #7a4a2c #ffd35a #7a4a2c', dict(tam=.5)),                       # o terceiro valor são os parâmetros da base
    })
```

```bash
python lista.py casco assento motor adorno proa   # formas, áreas e encaixes
python confere.py meu_transporte                  # acha receita quebrada
python gera.py meu_transporte                     # grava os .glb, os mapas e a foto
python neutras.py transporte                      # as formas lisas
python transporte.py montado                      # cada casco com os encaixes ocupados
python receitas_transporte.py porto               # os transportes montados de um tema pronto
```

- **Montar na foto:** `monta_(casco, [(peca, 'mastro'), (peca, 'assento1')], x, y, giro)` devolve a lista para `cena`.
- **Montar no jogo:** o `.glb` do casco traz `extras.encaixes`, com `[x, y, z, giro]` já nos eixos do jogo: y para cima, frente em -z, giro em graus em torno de y. `giro` vale para remo e roda do outro lado.
- **Encaixes:** `assento1..3 remo1 remo2 roda1..4 leme timao helice asa_direita asa_esquerda mastro balao toldo lanterna flamula ancora carga proa puxa agua`. Cada casco tem só os que usa.
- **O que se mexe:** a origem do `motor` é o eixo. Gire a roda em x, a hélice e o timão em z e o leme em y. O remo e a asa balançam na origem.
- **Água:** `agua` é a altura da linha da água. Ela fica logo abaixo do piso, senão a água aparece dentro do casco.
- **Mastro, toldo e balão não cabem juntos.** Escolha um por casco.
- **Canoa:** é estreita. Use assento com `tam=.7` e proa com `tam=.5`.
- **Rodas:** `roda`, `roda-flor` e `roda-cheia` têm 45 cm de raio; `trilho`, para o bonde, tem 32 cm. `tam` muda o tamanho.
- **Proa é sempre um Soulmonster**, como a estátua: `proa(nome, cores, bicho, tam=.75)`. Não invente figura.
- **Lados:** `lados(...)` pinta os dois iguais. Para nome ou número, pinte `esquerda` e `direita` separados; nenhum sai espelhado.
- **Balão:** `gomos(n, a, b)` leva metade dos gomos: 6 no `balao`, 4 no `balao-gota`, 3 no `balao-flor`.
- **Onda macia:** use `renda(y, cor, n, altura)`. O `beira(..., 'onda')` fica bicudo em área esticada.

Defeitos conhecidos, ainda sem conserto:

- Não há arreio nem corda entre o Soulmonster e o veículo.
- O para-brisa da nave é opaco.
- A flâmula, a vela e o pano são parados. Vento, balanço e espuma são do jogo.
- As tampas da frente e de trás dos cascos usam a cor `b`, sem pintura.
- Não conferido no jogo, sem colisão e sem ninguém sentado.

**Efeitos de golpe.** O efeito final é fluido, nunca um bloco duro. A malha dá o caminho; o sombreador faz o miolo correr, a beira rasgar e a fumaça ferver. Forma e elemento são separados: toda forma aceita todo elemento.

```bash
python lista.py golpe aviso                # formas e áreas
python efeito.py                           # as formas lisas e paradas
python fluido.py                           # grava tudo em saida/efeito
python fluido.py video                     # e os vídeos (ffmpeg, e GODOT=caminho do Godot 4)
```

Elemento novo é uma entrada no dicionário de `todas()`, em `receitas_efeito.py`:

```python
    lava=dict(cores='#fff0b0 #ff5a1f #ffb02e #4a1410', faisca='chama', golpes=['bola', 'explosao', 'racha'],
        jeito=jeito(.6, .6, .5, .98, 1.5, .4),
        pinta=junto(fios('borda', ('#d83a10', 6, .12), ('#ff9a2e', 7, .05)), fios('centro', ('#ffe08a', 7, .08)), fios('rastro', ('#5a1a12', 8, .10)))),
```

- **cores:** claro, cor, detalhe e fundo. **faisca:** um símbolo pronto ou uma lista de pontos. **golpes:** a sequência sugerida, do que voa ao que fica.
- **jeito:** pressa do miolo, balanço, beira desfiada, opacidade, brilho e largura do miolo claro. Água balança pouco; sombra, muito; gelo quase não se mexe.
- **Pintura:** `centro`, `borda` e `rastro` correm sem parar. Desenhe riscos compridos (`fios`), sem moldura nem figura grande.

No Godot, ponha o conteúdo de `saida/efeito` com `efeito.gd` e `efeito.gdshader` na pasta `res://efeitos/`:

```gdscript
const Efeito := preload("res://efeitos/efeito.gd")
add_child(Efeito.novo("explosao", "fogo"))          # toca uma vez e some
var bola := Efeito.novo("bola", "agua", -1.0)       # fica no ar até chamar bola.acaba()
var aviso := Efeito.novo("circulo", "fogo", 1.8)    # enche em 1,8 s
aviso.scale *= 3.0                                  # 3 m de raio
```

- **Aviso no chão:** a beira branca é o alcance exato: 1 m de raio, ou 1 × 3 m na `linha`. O enchimento é o relógio. Vermelho é sempre perigo; no `abrigo`, verde-água é sempre proteção. O elemento só tinge o fundo.
- **Ligar ao relógio do servidor:** ponha `solto = false` e chame `mostra(t)`, com `t` de 0 a 1.

Defeitos conhecidos, ainda sem conserto:

- A `explosao` cobre a criatura no auge. Use a escala menor ou ponha o efeito atrás do alvo.
- `trio` e `arranque` ficam finos vistos de lado.
- A `espiral` parece cortada reta onde a fita vira de lado para a câmera.
- `explosao` é a mais pesada: 4.702 triângulos.
- Fora do Godot, o `.glb` abre parado e sem a pintura: o movimento é do sombreador.
- Não conferido no jogo, e sem som.

## 6. Roupa

Toda peça é opcional. Cada uma sai num arquivo próprio, para o jogador misturar. Crie `receitas_minhas_roupas.py`:

```python
# arquivo: receitas_minhas_roupas.py
from vestuario import *

def todas():
    return [
        roupa('padeiro', '#f4efe4 #7a8fb5 #d8433b #c98b3f', chapeu='boina', costas='laco', camisa='longa', baixo='jardineira', pes='tenis',
            pinta=lambda o: (
                o.pinta('tronco', lambda p: (p.fundo('a'), p.repete('coracao', .30, .018, 'c', 12, 3))),
                o.pinta('manga', lambda p: (p.fundo('a'), p.faixa(.80, .90, 'c'))),
                o.pinta('pe', lambda p: p.fundo('c'))),
            enfeita=lambda o: o.em('testa', lambda q: q.gema((0, 0, 0), .022, 'c', (0, -1, 0)))),
        roupa('so-um-gorro', '#3f8fb5 #f2efe8 #e0524a #28486b', chapeu='gorro'),
    ]
```

```bash
python vestuario.py de=minhas_roupas corpo=feminino rapido    # so a foto, num corpo: use enquanto ajusta
python vestuario.py de=minhas_roupas                          # os tres corpos e os .glb
python vestuario.py neutras chapeu                            # as formas lisas
python veste_prova.py padeiro feminino _prova/padeiro.glb     # personagem vestido, com as 34 animacoes
```

A foto sai em `_prova/minhas_roupas_<corpo>.jpg`.

- Corpos: `masculino`, `feminino`, `robusto`. Confira sempre os três.
- Cores de partida: `a` chapéu, camisa, manga, capa e mochila; `b` perna e cachecol; `c` saia; `d` calçado. Troque com `o.pinta(area, lambda p: p.fundo(cor))`.
- Encaixes: `testa`, `topo`, `lado`, `peito`, `broche`, `cinto`, `quadril`; com peça nas costas, também `dorso` (e `asa`, nas asas). O que tem dois lados já sai espelhado. Em `o.em`, as medidas são em metros a partir do encaixe, com a frente em −y. O encaixe precisa da peça dele: `testa` pede chapéu, `peito` pede camisa.
- O que não é `calca` na parte de baixo pede `camisa`. O casaco original tem aba e atravessaria.
- O corpo **não tem pele** nos braços e nas pernas. Manga curta e bermuda mostram uma malha na cor `b`.
- O chapéu já leva o cabelo recolhido daquele personagem. `extras.esconde`, dentro do `.glb`, diz quais partes do personagem somem.

**Armadura** é igual, em `receitas_<nome>.py`, com `from armadura import *` e `python armadura.py de=<nome>`:

```python
# arquivo: receitas_minhas_armaduras.py
from armadura import *

def todas():
    return [armadura('geada', '#8fc7e8 #2b4a6f #ffffff #dfe9f2', 'pontudo', 'longa', elmo='vinco', peito='curto',
        pinta=lambda o: (o.pinta('couraca', lambda p: (p.beira(.60, 'b', 'dente', 9, .14), p.simb('brilho', .5, .36, .05, 'c'))), o.pinta('aba', lambda p: p.beira(.65, 'c', 'dente', 3, .2))),
        enfeita=lambda o: o.em('lado', lambda q: q.chifre((0, 0, 0), (-1, 0, .6), .14, .024, 'c')))]
```

**Acessórios do parceiro.** A receita recebe a criatura (`b`) e se ajusta ao corpo dela. Crie `receitas_meus_parceiros.py`:

```python
# arquivo: receitas_meus_parceiros.py
from parceiro import *

def todas():
    return [
        lambda b: parceiro('jardim', '#6fbf5a #3f7a3a #ffd35a #fbb22c', b, coleira='lenco', pingente='guizo', dorso='manta', cabeca='flores',
            pinta=lambda o: o.pinta('pano', lambda p: (p.fundo('a'), p.beira(.82, 'creme', 'arco', 9, .1), p.simb('folha', .5, .45, .10, 'c'))),
            enfeita=lambda o: o.em('flanco', lambda q: q.gema((0, 0, 0), .025, 'c', (0, -1, 0)))),
    ]
```

```bash
python lista.py parceiro                                             # formas, áreas e encaixes
python confere.py meus_parceiros                                     # acha receita quebrada
python parceiro.py de=meus_parceiros em=dober,rabbito rapido         # só a foto, enquanto ajusta
python parceiro.py de=meus_parceiros em=dober,rabbito                # grava os .glb
python parceiro.py neutras dober,rabbito                             # as formas lisas
```

A foto sai em `_prova/<grupo>.jpg` e cada peça em `saida/parceiro/<criatura>/<nome>_<peça>.glb`.

- **Criatura:** o nome do arquivo em `mascotes/` ou `mascotes/dex/`, sem `_vivo.glb`. Precisa do `.glb` com esqueleto na pasta.
- **Encaixes de `o.em`:** `coleira pescoco peito dorso flanco testa tempora topo cauda`. `pescoco`, `flanco` e `tempora` saem nos dois lados. Meça como se o lugar tivesse 10 cm de raio, com a frente em −y; a base aumenta ou diminui. Se a criatura não tem a peça, o enfeite é pulado.
- **A área `pano` é uma só** para capa, manta, lenço, gola e chapéu. Usou dois deles? O desenho aparece nos dois. O mesmo vale para `faixa`.
- **No jogo:** pendure o `.glb` no osso de `extras.osso`, sem deslocar: a origem já é a junta. A sela traz `extras.assento`, o ponto de sentar.
- **Não leva:** sela, manta e alforje só em quem anda em quatro patas; orelha, só em quem tem osso de orelha; o resto depende de o corpo ter pescoço ou cauda.

Defeitos conhecidos, ainda sem conserto:

- A cauda atravessa a capa em quem anda em pé.
- O chapéu bate no broto do `graofo` e do `girafulo`.
- As faixas de orelha do `rabbito` se encostam e parecem uma só.
- A sela disputa lugar com a vela do `029_lacertubo` e com os enfeites do `129_lupisco`. A coleira do `129_lupisco` quase some no pelo e no lenço dele.
- Capa, manta e lenço são rígidos: não balançam e descolam um pouco quando o corpo deita.
- `060_brotim`, `276_corolho` e `309_grifim` só aceitam cabeça e cauda, porque a medida não achou pescoço. No `309_grifim` pode ser falha da medida.
- Em pescoço achatado, como o do `305_gravurso_crianca`, o desenho da coleira estica dos lados.
- Não conferido no jogo, nem com o treinador montado.

## 7. Cores, pincéis e enfeites

**Cores.** A receita recebe quatro: `a` principal, `b` segunda, `c` detalhe, `d` metal ou beira. Fixas: `ouro prata creme noite couro madeira vidro osso folhagem`. Cabem até 7 cores avulsas `#rrggbb` por peça.

**Pincéis**, dentro de `o.pinta(area, lambda p: ...)`. `x` e `y` vão de 0 a 1, com `y = 0` em cima. Nas áreas que dão a volta, `x = .5` é a frente, salvo dica diferente no mapa.

| Pincel | Faz |
|---|---|
| `p.fundo(cor)` | pinta a área toda |
| `p.faixa(y0, y1, cor, tinta=5)` | faixa deitada; `tinta=0` tira o contorno |
| `p.beira(y, cor, forma, n, alt, sobe=False, fase=0)` | de `y` até embaixo, com recorte `reto dente onda chama arco`. `sobe=True` vai para cima |
| `p.simb(nome, x, y, tamanho, cor, tinta=5, gira=0)` | símbolo: `estrela sol brilho lua losango disco raio gota folha chama olho coracao cruz coroa pata seta` |
| `p.repete(nome, y, tamanho, cor, n)` | `n` símbolos em fila, dando a volta |
| `p.traco([(x, y), ...], cor, largura)` | linha |
| `p.forma([(x, y), ...], cor, tinta=5)` | polígono livre |

Um `lambda` faz várias coisas com parênteses: `lambda p: (p.fundo('a'), p.faixa(.2, .3, 'b'))`. Para repetir, use lista: `[p.traco([(x, 0), (x, 1)], 'b', 5) for x in (.25, .5, .75)]`.

**Enfeites**, dentro de `enfeita`. Metros, z para cima, frente em −y:

| Enfeite | Faz |
|---|---|
| `o.gema(ponto, raio, cor, direcao)` | joia lapidada |
| `o.bola(ponto, raio, cor)` | esfera |
| `o.anel(ponto, raio, grossura, cor, direcao)` | aro |
| `o.chifre(ponto, direcao, comprimento, raio, cor)` | chifre ou espinho curvo |
| `o.lamina_(ponto, direcao, comprimento, largura, cor, lado, forma='folha')` | uma pena, folha, pétala ou espinho |
| `o.leque(ponto, [angulos], comprimento, largura, 'a b', lado, 'pena')` | asa, juba ou folhagem. Ângulo 0 aponta para cima e 90 para a direita |
| `o.tubo([pontos], raio, cor=, m=)` | corda, cano ou alça. `volta=True` **só** para anel fechado |
| `o.laco(ponto, raio, cor)` | laço |
| `o.placa([(x, z), ...], espessura, cor=, onde=)` | chapa de contorno livre |

## 8. Customizar o que já existe

**Recolorir.** Copie a receita, troque o nome e as quatro cores. Áreas pintadas com `#rrggbb` ficam iguais, então troque essas também.

**Trocar de forma.** Mude só a palavra da forma. A pintura continua no lugar.

**Pintar à mão ou com gerador de imagem:**

```python
# arquivo: folha.py
from receitas_minhas import todas
o = next(o for o in (f() for f in todas()) if o.nome == 'aurora')
print(o.salva_folha())        # pintadas/escudo_aurora.png
```

Pinte por cima, mantendo 1024 × 1024 e cada desenho dentro do retângulo do mapa (`mapas/escudo.png`). Não mexa no rodapé, que é a paleta, e **não pinte sombra, luz nem contorno da peça**. Gere de novo: enquanto o arquivo existir em `pintadas/`, ele vale no lugar da receita. Para voltar atrás, mova o arquivo de lá. Roupa e armadura funcionam do mesmo jeito, com `roupa_<nome>.png` e `armadura_<nome>.png`.

Pedido que funciona num gerador de imagem, com a folha e o mapa anexados:

> Pinte esta folha de textura de jogo anime em cor chapada, com contorno escuro fino só nos desenhos internos. Mantenha cada desenho dentro do próprio retângulo e o tamanho 1024 × 1024. Sem sombra, sem luz, sem texto, sem perspectiva. Não altere a faixa do rodapé. Tema: [tema].

Usar gerador pago ou baixar arquivo pede autorização de quem é dono do projeto.

## 9. Forma nova numa base

Só quando nenhuma forma serve **e** ela vai se repetir em várias peças.

1. Abra só a função da base (`grep -n "def pote" objetos.py`) e copie a forma mais parecida.
2. Formas redondas são um perfil de `(altura, raio)`; chapas são uma lista de `(x, z)`.
3. Acrescente o nome na lista de formas (`BASES`, `FORMAS` ou `lista.py`).
4. Mantenha áreas e encaixes com os mesmos nomes, senão as pinturas antigas deixam de servir.
5. Veja lisa antes de pintar: `python neutras.py itens` ou `python vestuario.py neutras chapeu`.
6. Gere o grupo de exemplos de novo e confirme que nada antigo mudou.

Na roupa, peça que dobra usa `s.volta_` ou `_folha` com os pesos do corpo (`s.w_cima`, `s.w_perna_`, `s.w_casaco`). Alça usa `_correia`. Peso inventado fura em movimento.

## 10. Crítica visual antes de entregar

Abra a foto e responda com sinceridade:

- [ ] Dá para dizer o que é em um segundo, do tamanho de um ícone?
- [ ] A silhueta é diferente da peça vizinha, ou só a cor mudou?
- [ ] Há uma cor que manda, uma que apoia e um detalhe pequeno?
- [ ] O símbolo está na frente, inteiro e sem esticar?
- [ ] Algo flutua, atravessa ou aponta para dentro?
- [ ] Roupa: serve nos três corpos? Cabelo, orelha e queixo estão livres?
- [ ] Roupa: vista parada, correndo, pulando, rolando, agachando, montando e escalando, sem furar?
- [ ] Nenhum tema de pipa, rabiola ou carretel. `pipa` no escudo é só o nome do contorno.

Só diga que viu em movimento, ou no jogo, se viu mesmo.

## 11. Problemas comuns

| O que aparece | Causa e conserto |
|---|---|
| `KeyError` numa área ou encaixe | nome errado. Veja `python lista.py <base>` |
| Falta `_dados/masculino.pkl` ou `saida/base` | rode `python preparar.py` |
| Desenho nas costas | nas áreas que dão a volta, a frente é `x = .5` |
| Símbolo cortado | passou da área ou do contorno: diminua ou centralize |
| Símbolo achatado | a folha estica ali. A base já desconta; em área nova, ajuste `ESTICA` |
| Peça escura de um lado | é a luz fixa do estilo. Não clareie pintando |
| Cor estranha com muitas cores | passou de 7 avulsas. Reaproveite `a b c d` |
| Alça virou linha fina | `volta=True` num tubo aberto |
| Mancha de cor no ombro ou na virilha | a malha de baixo aparece. Pinte a manga ou a perna na cor da roupa |
| Mudou o nome e o arquivo antigo ficou | o programa não apaga `.glb` velho. Remova só o que você criou |
| Lento | `corpo=feminino rapido` na roupa e um grupo de cada vez |

## 12. O arquivo que sai

- `.glb` com uma textura de 1024 × 1024, sem luz, no máximo uma malha por peça (o chapéu traz também a do cabelo). No arquivo, y é o alto e a frente é −z.
- Chão em z = 0. Arma tem a origem na pega; ferramenta, no pé do cabo. Parede, cerca, piso e telhado têm 2 m e se emendam.
- Roupa e armadura usam o mesmo esqueleto do personagem. Esconda as partes de `extras.esconde` e ligue a malha ao esqueleto dele.
- O modelo **não** traz colisão, vento nem partícula. Isso é feito no jogo.
- `saida/roupa`, `saida/armadura` e `saida/parceiro` não vão para o git, por causa do tamanho. Saem iguais com `python vestuario.py`, `python armadura.py` e `python parceiro.py de=parceiro`.

## 13. Pedido pronto para colar em outra IA

> Leia `uniforme/bases/MANUAL_PARA_IA.md` e siga a seção 3. Crie [peça], com o tema [tema], para [uso]. Use as bases prontas e um arquivo de receitas só seu. Consulte com `lista.py` em vez de ler o código inteiro. Gere, abra a foto, faça a crítica da seção 10 e corrija antes de me mostrar. No fim, diga o que foi visto e o que não foi testado. Não envie nada ao git sem eu pedir.

## 14. Regras do projeto

- Português do Brasil nos nomes e nas respostas.
- Só criação original, e nenhum conteúdo sexual.
- O repositório é público: nada de caminho local, e-mail, chave ou log.
- Não edite arquivo gerado (`saida/`, `mapas/`): mude a receita e gere de novo.
- Não desfaça mudança que você não fez.
- Commit e envio só com pedido do dono.
