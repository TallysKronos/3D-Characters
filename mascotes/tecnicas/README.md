# Técnicas em área

Piloto 01: Pardália (503 Leapardx), técnica 3, *Juramento das duas presas*. Segue o estudo `soulmonsters-skills-animation-study`. **Movimento APROVADO em 29/12/2026.**

| Arquivo | O que é |
| --- | --- |
| `solo.py` | Motor: percurso em metros, dois ossos por pata, apoio travado no chão, gravação do clipe |
| `pardalia_t3.py` | A coreografia: planta S, A, B, C, O, curvas do corpo e tabela de apoios. Gera os dois seguintes |
| `pardalia_t3.glb` | Cópia do modelo com o clipe `tecnica3` (1,6 s; 97 poses e os meios quadros). O modelo de `dex/` não muda |
| `pardalia_t3.json` | Medidas a 30, 60 e 120 fps |
| `provas/pardalia_t3.mp4` | Vídeo: 1×, 0,5× e 0,25× sem efeitos; depois com efeitos |

O corpo anda pelo `extras.raiz` do clipe (`[tempo, x, y, z, giro]`, em unidades do modelo; multiplique por `extras.escala` para metros). `extras.apoios`, `extras.impacto` e `extras.alvo` trazem contatos, instante do golpe e a cápsula do ensaio.

O visor fica em `ferramentas/visor/tecnica.html` (fora do git). Depois de gerar: `python ferramentas/visor/t3/copia.py`.

Medido: deslize de até 0,9% da perna; ponto mais baixo do corpo 1,2 cm abaixo do chão (quadro 15); corpo a até 6,9 m do centro.

Falta: alvo pequeno, grande, móvel e ausente; declive e obstáculo; comparação com a V2, que está em `soulmonsters-online` e não neste repositório; teste no jogo.

## Lote: todos os mons (13 coreografias APROVADAS em 29/12/2026)

`python tecnicas/lote.py tudo` gera os 364 clipes em cerca de 3 minutos; `python tecnicas/lote.py 119 265` gera só esses; `python tecnicas/resumo.py` lista apenas o que falhou. **Olhe só as falhas e uma folha por tipo: não coreografe mon por mon.**

| Arquivo | O que é |
| --- | --- |
| `lote.py` | `Mob` lê o esqueleto (pés que tocam o chão, joelho, asas, massa); `tipo()` escolhe o corpo; `PROGRAMAS` tem as 13 coreografias |
| `ajustes.json` | Tipo escolhido à mão, quando a regra erra: `{"381_rexestrato": {"tipo": "bruto"}}` |
| `clipes/<mon>.glb` | Só o clipe `tecnica3` (30 KB em média); os ossos têm os mesmos nomes do modelo. Os modelos de `dex/` não mudam |
| `relatorio.csv` | Deslize (% da perna), quadro do pior deslize, quanto entra no chão, distância do centro, maior giro num quadro |
| `arrasto.py` | **A medida que vale:** qualquer pé a menos de 2 cm do chão que anda, com ou sem apoio marcado. O deslize do relatório só vê os apoios marcados e engana sozinho |
| `provas/lote_por_corpo.mp4` | Seis mons de cada tipo, em 1× e 0,5× |

Tipos: cacador, coice, pesado, inseto (cinco pés ou mais), guerreiro, bruto, acrobata, conjurador, travesso (bebês), quique (sem pernas), rapina (voa), nadador (flutua), serpente.

O que é de cada mon: o golpe final vem do próprio clipe `ataque`, casado com o impacto (1.200 ms); lado, tamanho da rota e altura variam pelo nome; caudas, panos e orelhas respondem ao giro.

Mon novo: basta rodar o lote. Visor: `python ferramentas/visor/servidor.py` e abrir `http://127.0.0.1:8792/lote.html`.

Falta: alvo grande, móvel ou ausente, declive e obstáculo; colisão entre partes do corpo; teste no jogo. A distância do centro mede o ponto do corpo, não a ponta das asas.

## Ataque básico e técnica 2

`python rapidos.py <pasta 3d do jogo> <saída>` lê os modelos do jogo e grava, para cada um, `basicoA` e `basicoB` (0,7 s, impacto em 0,2) e `golpe2` (1,04 s, impacto em 0,42). O gesto vem do tipo de corpo, em poucas chaves dentro de `gesto()`: corrigir pelo tipo, nunca mon por mon. `elenco_jogo.json` diz o tipo e o estágio de cada modelo. Aprovados em 2026-12-30; ver `provas/golpes_1_e_2_amostra.mp4`.

A técnica em área no jogo está em `provas/no_jogo_amostra.mp4`. Falta ver nos dois casos: chefes, grupo, debaixo d'água e internet lenta.

## Andar, correr, esperas e encontros

`python naturais.py <pasta 3d do jogo> <saída> [processos] [modelos]` gera um arquivo por modelo com `passo`, `corre` e nove gestos (`olha`, `estica`, `coca`, `ola`, `cheira`, `brinca`, `impoe`, `recua`, `aninha`). Os 363 levam cerca de quatro minutos com quatro processos.

- Quatro patas andam em sequência lateral; caçadores galopam e pesados trotam. Insetos usam três apoios alternados. Duas pernas giram a bacia contra o ombro. Serpentes ondulam, caracóis e mantos deslizam, bebês sem perna quicam.
- `anda` guarda quanto o corpo avança por ciclo, para a cadência acompanhar a velocidade e o pé não patinar. `pes` guarda os ossos de cada perna, usados no jogo para ajustar os pés ao relevo.
- Para medir deslize, use a velocidade do pé durante o apoio. O ponto mais baixo do tornozelo engana, porque o calcanhar rola.

Amostra em vídeo: `provas/naturais_amostra.mp4`.
