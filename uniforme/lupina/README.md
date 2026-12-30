# Forma lupina dos tamers (forma Mid, Vínculo Selvagem)

Os três tamers depois da união com o Breuivo (1062). Pedido: `conceitos/soulmonsters-online/formas/breuivo-mid/README.md`; desenhos em `mascotes/refs/breuivo/`. **Situação: transformação APROVADA em 2026-12-29. Nada foi aberto no jogo.**

É uma transformação do corpo, não um traje: um estado só, sem ocupar espaço de equipamento.

| Arte | Tamer | Arquivo | Triângulos |
|---|---|---|---|
| Azul | masculino | `animados/masculino_mid.glb` | 34.423 |
| Verde | feminino | `animados/feminino_mid.glb` | 34.106 |
| Laranja | robusto | `animados/robusto_mid.glb` | 34.053 |

`animados/<tamer>_vinculo.glb` é a transformação: o corpo humano de uniforme e o lupino no mesmo esqueleto, com `mid_entrar`, `mid_sair` e `mid_cancelar`. O corpo cresce aos poucos por controles de malha gravados nos próprios clipes, então basta tocar o clipe:

1. luz e fios saem do peito; a roupa muda;
2. o pelo cresce do cotovelo ao punho, depois mãos e unhas; orelhas e cauda junto;
3. pernas, patas e unhas dos pés;
4. juba em três camadas, chamas e o olho, que muda numa piscada.

`mid_sair` faz o caminho de volta. No jogo: ao apertar o botão, mostre `_vinculo.glb`; no fim do clipe (`extras.eventos.troca_modelo`, em segundos), passe para `_mid.glb` ao entrar, ou para o tamer comum ao sair ou cancelar. Os clipes de mesmo nome em `_mid.glb` só têm o corpo lupino e não são precisos no jogo. Com os dois corpos são cerca de 43 mil triângulos, só durante a transformação. A dissolução do Breuivo e a onda do uivo são efeitos do jogo. Quem usa outra roupa ou armadura vê o uniforme durante a transformação.

Provas: [desenho e 3D](provas/forma_lupina.jpg), [movimentos](provas/movimentos.gif), [transformação](provas/transformacao.gif), [ação](provas/acao.gif).

## Os 28 clipes

| Uso | Clipes |
|---|---|
| Vínculo | `mid_entrar`, `mid_sair`, `mid_cancelar` |
| Espera | `mid_idle`, `mid_alerta`, `mid_farejar` (repetem) |
| Chão | `mid_andar`, `mid_correr` (repetem), `mid_virar_e`, `mid_virar_d`, `mid_arrancar`, `mid_frear` |
| Salto | `mid_saltar`, `mid_ar` (repete), `mid_pousar` |
| Parede | `mid_agarrar`, `mid_pendurado`, `mid_escalar` (repetem os dois últimos), `mid_subir_borda`, `mid_soltar`, `mid_salto_parede` |
| Luta | `mid_garra_d`, `mid_garra_e`, `mid_bote`, `mid_uivar`, `mid_dano`, `mid_queda`, `mid_levantar` |

Durações do pedido, a 30 quadros por segundo; gravados a 60. O deslocamento sai em `extras`, em metros: `avanco` e `altura` por quadro, `raiz` (frente, cima) na borda, `giro` em graus ao virar, `velocidade`, `sobe` e `parede`. Os tempos vão em segundos: `eventos`, `contato`, `evento` (uivo), `sai` (impulso) e `combo`.

## Ciano fantasma

O material `*_uniforme_sem_contorno` é só o ciano (losango, fios e chamas) e traz `extras.fantasma`. Use `fantasma(T, malha, null, dados)` de `mascotes/fantasma.js` nessa parte da malha. Sem ligar o efeito, o ciano sai opaco.

## Refazer

```
cd uniforme/lupina
python monta.py masculino            # malha e texturas (idem feminino, robusto)
python gera.py masculino             # os 28 clipes
python cresce.py masculino           # a transformação, com o corpo crescendo
python folha.py masculino saida.png correr:0,5,10,15@90   # quadros sem Blender
```

`forma.py`: peças. `monta.py`: rosto, mãos e junção com a cabeça do tamer. `corpo_mid.py`: cinemática inversa das quatro patas e molas da cauda, orelhas, chamas, saia e fitas. `clipes.py`: poses. `cresce.py`: controles e tempos do crescimento.

## Falta

- Ligar no jogo: estado único, troca de modelo, efeitos e o ciano fantasma.
- Variantes de escalada para descer e andar de lado, citadas no pedido.
- Fios de luz presos ao peito e aos punhos: esticam com o braço, sem folga simulada.
