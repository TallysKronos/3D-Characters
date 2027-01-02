# Bases neutras: armas, armaduras, roupa, objetos, itens, cenário, natureza, coleta, cavernas, ruínas, fazenda, ninhos, marcos, portais e transporte

A mesma ideia dos ovos: uma forma lisa, uma folha de pintura com **lugares fixos** e encaixes para enfeite. A pintura continua valendo quando a forma muda.

**Vai criar ou customizar algo? Comece pelo [manual para IA](MANUAL_PARA_IA.md).** Ele serve para qualquer agente e traz exemplos que rodam.

| Arquivo | Para quê |
|---|---|
| `mapas/*.png` | Onde fica cada parte na folha de 1024 × 1024 |
| `armas.py` | Espada, escudo, arco e cajado |
| `objetos.py` | Pote, baú, caixa, placa, medalha, ferramenta e móvel |
| `itens.py` | Os itens da bolsa: 11 famílias. Sai o modelo e o ícone com fundo transparente |
| `cenario.py` | Parede, estrutura, bancada, treino e cena |
| `natureza.py` | Árvore, planta, rocha e mar |
| `coleta.py` | Veio, peixe, prato, relíquia e apetrecho, com ícone |
| `masmorra.py` | Cavernas e ruínas: gruta, ruína e mecanismo, em quadras de 2 m |
| `fazenda.py` | Fazenda e ninhos: ninho, casinha, trato e cercado, 45 formas |
| `marco.py` | Marcos, letreiros e portais: estátua, monumento, portal, letreiro, totem e quadro, 66 formas |
| `transporte.py` | Transporte: casco, assento, motor, adorno e proa, 49 formas que se encaixam |
| `escultura.py` | Transforma um Soulmonster em estátua de pedra, em qualquer pose, com menos triângulos |
| `efeito.py` | Efeitos de golpe: 22 formas de golpe e 6 avisos no chão, lisas e paradas |
| `fluido.py` | Os mesmos efeitos na versão final, em movimento: malha para o jogo, folhas e vídeos |
| `godot/` | `efeito.gd` e `efeito.gdshader` tocam os efeitos no Godot; `prova.gd` grava os vídeos |
| `lista.py` | Formas, áreas e encaixes de cada base, sem abrir o código: `python lista.py espada camisa` |
| `preparar.py` | Uma vez por computador: faz os dados dos três corpos, para roupa e armadura |
| `neutras.py` | Foto das formas lisas: `python neutras.py natureza` |
| `confere.py` | Acha receita quebrada sem parar nas outras: `python confere.py natureza` |
| `parceiro.py` | Acessórios do parceiro: coleira, pingente, laço, peitoral, dorso, orelha, cabeça e cauda, em qualquer criatura |
| `criatura.py` | Mede o corpo da criatura: pescoço, tronco, orelha, cauda e topo da cabeça |
| `armadura.py` | As cinco peças, nos três corpos, com uma folha só |
| `vestuario.py` | Roupa do treinador: chapéu, rosto, costas, camisa, parte de baixo e pés, nos três corpos |
| `rapido.py` | Deixa a abertura do corpo cerca de 3 vezes mais rápida, com o mesmo resultado |
| `receitas_*.py` | Os exemplos. Copie uma linha para criar outra peça |
| `kit.py` | Pincéis, símbolos, enfeites e o exportador |
| `saida/` | Os `.glb`, no formato que o jogo já usa |
| `_prova/` | Fotos de conferência |

## Criar uma peça

1. Copie a receita mais parecida, troque nome, cores e formas.
2. `python gera.py armas`, `objetos`, `itens`, `cenario`, `natureza`, `coleta`, `masmorra`, `fazenda`, `marco` ou `transporte` (de 10 a 50 segundos para o grupo inteiro; um filtro no fim mostra só algumas). Um grupo de cada vez.
3. `python armadura.py nome` (cerca de 1 minuto nos três corpos; `corpo=masculino rapido` só mostra a foto).
4. `python vestuario.py nome` faz o mesmo para a roupa, e `python vestuario.py neutras chapeu` mostra as formas lisas.
5. `python veste_prova.py nome corpo saida.glb` junta personagem e roupa (ou armadura) num arquivo com as animações.
6. Olhe a foto em `_prova/`.

Cores da receita: `a` principal, `b` segunda, `c` detalhe, `d` metal. Fixas: ouro, prata, creme, noite, couro, madeira, vidro, osso.

## Formas

| Base | Opções |
|---|---|
| Espada | lâmina: reta, larga, folha, fina, curva, chama, serra, gancho · guarda: cruz, asa, lua, disco, broto · pomo: gema, bola, disco, garra |
| Escudo | redondo, gota, pipa, brasao, octo, flor, coracao, folha |
| Arco | simples, recurvo, lua, quina |
| Cajado | lua, sol, folha, chama, coroa, gancho, asa, joia |
| Pote | redondo, alto, cone, facetado, vaso, barril, saco, balde, tigela, lampiao · tampa: rolha, gema, aberta, chata, no, telhado |
| Baú | redonda, alta, chata |
| Placa | reta, seta, arco, lasca, brasao |
| Ferramenta | machado, picareta, martelo, pa, enxada, foice, ancinho |
| Móvel | mesa, banco, cadeira, cama, armario, estante, balcao |
| Pedra | cristal, cacho, lapidada, seixo, bruto, geodo, lasca, perola |
| Chapa | pena, folha, escama, petala, tabua, retalho, asa |
| Ponta | garra, dente, presa, espinho, chifre, osso, molar |
| Fruto | semente, noz, bulbo, fruta, bagas, cogumelo, capulho, broto |
| Concha | leque, espiral, torre |
| Papel | rolo, aberto, carta, bilhete |
| Comida | pao, bolinho, bolo, fatia, favo, espeto, bala, rosca |
| Joia | anel, pingente, broche, bracelete, fivela · molde: disco, gota, coracao, estrela, lua, folha, losango, brasao, sol, flor, octo |
| Peça | engrenagem, valvula, sino, bussola, lente, chave, mola, cravo, rebite |
| Fibra | novelo, tufo, tranca, bandagem, meada |
| Núcleo | orbe, prisma, cubo, gota |
| Parede | lisa, porta, janela, arco, meia, empena, quebrada |
| Estrutura | pilar, coluna, cerca, piso, escada, telhado, ponte, portal, palco |
| Bancada | aparelho: bigorna, morsa, forno, caldeirao, tear, fogao, alquimia, incubadora, runas, mapa · corpo: pernas, armario, pedra, tronco, nada · painel |
| Treino | boneco, alvo, saco, tronco, barreira, argola, trave, pesos, cones, gongo, tatame, rampa |
| Cena | barraca, tenda, bandeira, poco, fogueira, poste, fonte, mural, canteiro, carroca |
| Chapéu | bone, aba, explorador, cartola, bruxo, gorro, boina, tricornio, coroa, tiara, orelhas, lenco, capacete, capuz |
| Rosto | meia, inteira, raposa, boca, bico, focinho, filtro, oculos, quadrado, sol, voo, tapa-olho |
| Costas | capa, capa-curta, cachecol, mochila, bolsa, asas, aljava, laco |
| Camisa | camiseta, regata, longa, moletom, jaqueta, colete, sobretudo, vestido, quimono |
| Parte de baixo | calca, larga, bermuda, short, saia, pregas, longa, jardineira |
| Pés | bota, tenis, cano-alto, galocha, felpuda, alta, sapato |
| Árvore | redonda, cone, chorao, palmeira, seca, gigante, nuvem, cristal, bambu, toco, tora |
| Planta | flor, tulipa, girassol, capim, samambaia, arbusto, cogumelos, vitoria, cacto, trigo, couve, junco, cipo |
| Rocha | seixos, pedregulho, laje, pilar, arco, paredao, agulhas, teto, basalto, cristais |
| Mar | galhada, leque, tubos, cerebro, alga, anemona, estrela, concha |
| Veio | minerio, cristal, madeira, arbusto, horta · estado: cheio, meio, vazio |
| Peixe | comum, redondo, alto, comprido, bagre, arraia, espada, caranguejo, lula, cavalinho |
| Prato | tigela, prato, assado, peixe, torta, panela, frigideira, caneca, tacinha, marmita |
| Relíquia | vaso, tabuleta, mascara, disco, estatueta (inteira ou quebrada), fossil, pegada |
| Apetrecho | vara, boia, isca, rede, balde, cesto, sonda, pincel, escova, mamadeira, cobertor, faca, colher |
| Gruta | parede, canto, quina, boca, chao, rampa, teto, coluna, ponte, abismo, abismo-canto, abismo-quina |
| Ruína | parede, nicho, arco, caida, canto, coluna, coluna-caida, chao, chao-quebrado, teto, escada, bloco, ponte, ponte-quebrada, ponte-corda, abismo |
| Mecanismo | porta, grade, alavanca, placa, tocha, braseiro, altar, totem, selo, pedestal, cristal · estado: -acionada, -apertada, -apagado(a), -partido |
| Ninho | galho, palha, pedra, folha, flor, concha, nuvem, cristal, toco, suspenso |
| Casinha | chale, redonda, cogumelo, abobora, toca, tenda, tronco |
| Trato | comedouro, bebedouro, cocho, manjedoura, fardo, almofada, cesto, cama, bola, corda, arranhador, argola, tunel, gangorra, plaquinha, plaquinha-ovo · estado: -cheio |
| Cercado | estaca, tora, vime, pedra, sebe, corda, portao, portao-aberto, poste |
| Parceiro | coleira: fita, corda, elos, gola, lenco, espinhos · pingente: guizo, medalha, gema, estrela · laco: simples, duplo, flor · peitoral: tiras, placa · dorso: capa-curta, capa-longa, manta, sela, sela-alta, alforje · orelha: argola, faixa, guizo · cabeca: flores, chapeu, coroa · cauda: argola, laco, guizos |
| Armadura | ombro: redondo, pontudo, duplo, quadrado · peito: quilha, liso, curto, musculo · saia: abas, longa, curta · elmo: liso, vinco · capa |

`pipa` é só o nome do contorno clássico de escudo, não um tema.

## Pintar

Na receita, com os pincéis: `fundo`, `faixa`, `beira` (dente, onda, chama, arco), `simb` (estrela, sol, brilho, lua, losango, disco, raio, gota, folha, chama, olho, coracao, cruz, coroa, pata, seta), `repete`, `traco`, `forma`.

À mão ou por imagem gerada: `o.salva_folha()` grava a folha lisa em `pintadas/<tipo>_<nome>.png`. Pinte por cima, mantendo os lugares do mapa. Enquanto o arquivo existir, ele vale no lugar da receita. Não pinte sombra: ela entra sozinha.

## Ícones

`python gera.py itens` grava também `saida/icones/<nome>.png`, 256 × 256, fundo transparente. Qualquer base faz ícone com `o.icone(arq='...')`.

## Montar construções

- Parede, piso, cerca e telhado têm 2 m e se emendam lado a lado. Parede: 2,6 m de altura e 20 cm de grossura.
- O telhado tem z = 0 no alto da parede e cobre 2 m de fundo. A empena fecha a ponta com a mesma inclinação.
- As texturas `tijolo`, `pedras`, `ripas`, `deitadas`, `telhas` e `ladrilho`, em `receitas_cenario.py`, casam na emenda.
- `casa('nome', cores, texturas, formas=(...))` faz a família inteira de paredes com uma linha.
- Os modelos não trazem colisão. Ela é posta no jogo.

## Natureza e coleta

- Trocar as quatro cores muda o bioma. `k` muda o amassado e `tam` o tamanho: a mesma linha rende várias árvores diferentes.
- `fruta(n, cor)` e `flor(n, cor)` espalham frutos ou flores pela copa, sempre nos mesmos lugares.
- Pedra com `topo=True` ganha musgo, neve ou areia só no que está virado para cima. O paredão tem 2 m e se emenda.
- `veios(...)` faz os três estados com uma linha.
- Cada base pode ter até 7 cores avulsas (`#rrggbb`) além da paleta.
- Peixe tem luz só de cima, igual nos dois lados, porque vira o tempo todo.

## Enfeitar

`chifre`, `leque` (asa, juba, folhagem), `lamina_`, `gema`, `bola`, `anel`, `fita`, `laco`, `placa` (contorno livre), `tubo`. Nas armas e objetos, os encaixes estão em `o.E`. Na armadura use `o.em('ombro', ...)`: testa, topo, lado, nuca, peito, costas, ombro, cinto, quadril, rabo, joelho, pulso, canela, pe.

## Quando não usar

Chefe, traje de criatura e peça de silhueta única continuam feitos à mão em `../armas` e `../armaduras`.

## Cuidados

- Armas usam o `../armas/saida/encaixe.json` de sempre. Ferramenta nasce com o pé do cabo na origem, como a picareta e o machado do jogo.
- O símbolo já desconta o quanto a folha estica (`ESTICA`). Área nova precisa desse número.
- A capa segue só as costas. Presa também aos lados da saia, ela abre como tenda ao escalar.

## Cavernas e ruínas

- `familia(gruta, 'nome', cores, pintura, enfeites, formas)` faz o conjunto inteiro com uma linha.
- Temas prontos: raízes, safira, eco, catacumba e sol. `python receitas_masmorra.py` monta uma sala de cada, em `_prova/masmorra_<tema>.jpg`.
- Como encaixar e defeitos conhecidos: seção 5 do [manual](MANUAL_PARA_IA.md).

## Fazenda e ninhos

- Temas prontos: pomar, bosque, lagoa, neve e luar. `python receitas_fazenda.py` monta uma fazendinha de cada, em `_prova/fazenda_<tema>.jpg`.
- `tratos(...)` e `cercas(...)` fazem a linha inteira de um tema com uma chamada.
- Como encaixar e defeitos conhecidos: seção 5 do [manual](MANUAL_PARA_IA.md).

## Marcos, letreiros e portais

- Temas prontos: praça, bosque, maré, gelo e astral. `python receitas_marco.py` monta uma pracinha de cada, em `_prova/marco_<tema>.jpg`.
- A figura da estátua é sempre um Soulmonster de `mascotes/`. `python marco.py estatuas` mostra todos.
- `placa_(...)`, `passagem(...)` e `totem(...)` fazem uma peça inteira com uma linha.
- Como encaixar e defeitos conhecidos: seção 5 do [manual](MANUAL_PARA_IA.md).

## Transporte

- Temas prontos: porto, bosque, feira, gelo e astral. `python receitas_transporte.py` monta os de cada tema, em `_prova/transporte_<tema>.jpg`.
- O casco diz onde cada peça entra, na foto (`o.E`) e no arquivo do jogo (`extras.encaixes`).
- Roda, hélice, remo, leme e asa são arquivos à parte, com a origem no eixo.
- Como encaixar e defeitos conhecidos: seção 5 do [manual](MANUAL_PARA_IA.md).

## Efeitos de golpe

- `python fluido.py` grava em `saida/efeito` um `.glb` por forma, uma folha por elemento e `efeitos.json`.
- `python fluido.py video` grava também `_prova/efeitos_elementos.mp4` e `_prova/efeitos_formas.mp4`. Precisa do ffmpeg e do Godot 4, com o caminho dele em `GODOT`.
- A mesma malha serve aos nove elementos. Elemento novo é uma entrada em `receitas_efeito.py`.
- Como usar e defeitos conhecidos: seção 5 do [manual](MANUAL_PARA_IA.md).

## Acessórios do parceiro

- A receita recebe a criatura e se ajusta ao corpo dela: `lambda b: parceiro('passeio', cores, b, coleira='fita', pingente='guizo')`.
- `python parceiro.py de=parceiro` faz os 12 exemplos em 6 criaturas (cerca de 40 segundos). `em=dober,rabbito` escolhe as criaturas e `rapido` só faz a foto.
- Cada peça sai sozinha em `saida/parceiro/<criatura>/`, presa a um osso só: `extras.osso`. A pasta não vai para o git.
- Peça que o corpo não aceita fica de fora, sem erro, e o motivo entra em `o.faltou`.
- Passo a passo e defeitos conhecidos: seção 6 do [manual](MANUAL_PARA_IA.md).

## Roupa do treinador

- Todas as peças são opcionais: `roupa('nome', cores, chapeu='bone', camisa='jaqueta')`. Cada uma sai num `.glb` próprio, com o esqueleto do personagem, e `extras.esconde` diz o que some por baixo.
- O chapéu leva junto o cabelo do personagem já recolhido. Corpo ou cabelo novo pede exportar de novo.
- Parte de baixo que não seja `calca` pede uma camisa da base: o casaco do uniforme tem aba e atravessa.
- Braços e pernas à mostra usam uma malha de baixo na cor `b`. O corpo não tem pele ali.
- A perna por baixo da saia se pinta na área PERNA (meia-calça, listras).
- Encaixes: testa, topo, lado, peito, broche, cinto, quadril, dorso e asa.
