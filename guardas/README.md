# Guarda de Rotas: Capitã Iara, Sargento Bento e Cabo Dário

NPCs adultos que perseguem o jogador em caso de infração (por exemplo, montar um Soulmonster sem licença) e o chamam para a batalha. Aqui ficam só o 3D e os clipes: o estado de "procurado", a perseguição e o início da batalha são do jogo. O Sargento Bento não é o tamer Bento: nos arquivos ele é sempre `sargento_bento`.

| | Iara | Sargento Bento | Dário |
|---|---|---|---|
| Triângulos | 16.270 | 12.828 | 12.447 |
| Juntas | 145 | 97 | 97 |
| Correr | 3,34 m/s | 2,38 m/s | 3,28 m/s |
| Patrulha (`walk`) | 0,96 m/s | 0,62 m/s | 1,01 m/s |

Jogo: `animados/nome.glb` (frente -Z, dados em `extras`) e `saida/nome/nome.vrm`. Edição: `saida/nome/nome.blend` e `.glb`.

## Clipes próprios (12), na ordem de uso

| Clipe | Quando | `extras` |
|---|---|---|
| `idle`, `walk` | de guarda e em patrulha; o `idle` muda com cada guarda | repete, velocidade |
| `procurar` | perdeu o jogador de vista | repete |
| `avistar` | viu a infração e aponta | ve, aponta |
| `correr` (dos tamers, com rosto bravo) | perseguição | repete, velocidade |
| `abordar` | "pare!", palma aberta | segura, voz |
| `pedir_licenca` | mão estendida, cobra o documento | segura, mao |
| `desafiar` | abre a capa e aponta: chama para a batalha | segura, voz |
| `batalha`, `atacar` | base de luta em laço; ordem de ataque que sai dela e volta | ordem (segundo do comando) |
| `vitoria`, `derrota` | fim da batalha; param na última pose | fica |
| `continencia` | entre eles, ou licença em dia | segura |

Os outros 24 são os clipes dos tamers (`espera`, `andar`, `dano`, `montado`...). Os 4 de foto ficaram de fora.

## Refazer

```
python guarda.py nome        # malha e pintura
python anima_g.py nome tudo  # ou: novos (só foto.py), pano (só tecido), pano clipe,clipe
bash tudo.sh                 # os três clipes de uma vez
blender -b --factory-startup --python montar.py -- nome
python mede.py nome ; python ../uniforme/valida.py saida/nome/nome.vrm
```

`medidas_g.py` = medidas das pranchas; `foto.py` = poses dos clipes próprios (o motor de `uniforme/` procura esse nome); `solta.py` = capa, rabo de cavalo e brincos; `ver.py` = comparação com a prancha; `provas.py` = imagens de `provas/`. Usa `uniforme/`, `leve/` e `npcs/` sem alterá-los.

## Limites conhecidos

- No `rolar`, por poucos quadros, a capa entra no chão: até 34 cm na Iara, 4 a 10 cm nos outros. A da Iara também entra até 12 cm em `dano_critico` e `levantar` e até 7 cm nos carinhos.
- Com o braço esticado para a frente, a manga atravessa a capa no ombro.
- Nada foi testado dentro do jogo.
