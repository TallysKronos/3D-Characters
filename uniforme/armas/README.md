# Armas dos tamers

27 armas: espada, arco e escudo de nove Soulmonsters, a partir das pranchas em `refs/`. Uma arma serve nos três tamers.

| Prancha | Arquivo | Famílias |
| --- | --- | --- |
| `01-Colinas` | `colinas.py` | Voltriz, Aracanto, Hiporiba |
| `02-Mata-e-Veu` | `mata.py` | Gravulto, Pavisco, Horlac |
| `03-Brasas` | `brasas.py` | Faisquim, Cidragon, Cenúbis |

Cada arma tem de 1,2 mil a 4,3 mil triângulos e uma textura só. Espadas têm cerca de 85 cm, arcos 1,25 m, e escudos por volta de 60 cm.

## Como o jogo usa

- `saida/<família>/<espada|arco|escudo>.glb`: malha parada, sem ossos.
- `saida/encaixe.json`: para cada tamer, o osso, a posição e a rotação onde prender. Espada na mão direita, arco na esquerda, escudo no antebraço esquerdo, com o braço passando pela alça.
- **Ainda não há animação de luta.** Os clipes atuais têm a mão aberta. As poses e os dedos fechados das provas estão em `exporta.py` (`POSES` e `fecha`) e só servem para conferir.
- A corda do arco é fixa: ela não estica.

## Comandos

```
python olha.py mata saida.png [filtro] [0,60,180]     # prévia rápida, sem Blender
python exporta.py [colinas mata brasas] [so=horlac_arco]
python exporta.py encaixe                             # refaz o encaixe.json
python exporta.py prova robusto cenubis               # tamer com espada e escudo, em _prova/
python compara.py mata provas/compara_mata.jpg        # desenho ao lado do 3D
```

## Cajados

Dez cajados, um para cada traje Mage: Noctiluna, Conde, Verdestrama, Alvorraia, Canticripta (`cajados.py`), Coroabissal, Eclipsarro, Hipolanterna, Runalce e Vortentáculo (`cajados2.py`). Têm cerca de 1,6 m, de 11 mil a 18 mil triângulos e uma textura de 2048.

- Desenhos e argila em `refs/cajados/`. Imagens em `provas/compara_cajados_*.jpg` e `provas/cajados_na_mao_*.jpg`.
- `saida/<traje>/cajado.glb`, preso na mão direita: chave `cajado` do `encaixe.json`.
- `lavra.py` recorta as peças do próprio desenho (forma e pintura) e dá volume. O que é redondo de verdade é torneado.
- Ainda não há clipe com cajado: a pose das provas (`POSES['cajado']`) só serve para conferir.

```
python cajados_exporta.py [so=conde]
python cajados_exporta.py encaixe                     # rode de novo se refizer o encaixe das outras armas
python cajados_exporta.py prova feminino conde        # usa o traje se a prova dele existir em ../armaduras/_prova
```

## Como modelar outra

- As medidas são digitadas em pontos do recorte da prancha ampliado duas vezes; `Arma(eixo, origem, tam)` leva tudo para a arma em pé, com a origem na pega.
- `placa` é a peça principal: contorno livre, bisel e pontos de `crista` que levantam facetas. `curvo=False` mantém todos os cantos vivos.
- O jogo não tem luz: o tom de cada faceta vai pintado na textura, pela normal da própria faceta.
- Pano ou osso que abraça o corpo da arma precisa ser mais grosso que ele, senão some por dentro.
- Pingente usa `pende(ponto, guarda, raio)`: fica na beira da guarda e cai para baixo com a arma em pé, sem cobrir a mão.
- Escudo tem costas lisas (`verso`) e alça de pé com 9 cm de vão. Em três pranchas de argila a alça é deitada; ficou de pé para o braço passar igual em todos.
