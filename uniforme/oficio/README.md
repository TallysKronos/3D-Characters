# Itens de ofício

Modelos 3D finais de tudo o que o jogo fabrica, cozinha, constrói e planta, e dos ingredientes da Feira. São 240 modelos novos. As armas e armaduras que já existiam em `uniforme/` entram no catálogo sem serem refeitas.

| Arquivo | O que faz |
|---|---|
| `malha.py` | Modelador: formas redondas, folha de cores pequena e sombra lisa |
| `ferramentas.py` | 13 ferramentas e a sela (mão na origem) |
| `insumos.py` | 24 materiais |
| `pocoes.py` | 12 poções e itens de bolsa |
| `comidas.py` | 64 pratos |
| `estacoes.py` | 15 estações e obras |
| `moveis.py` | 22 móveis, na medida `meio` do jogo |
| `plantas.py` | 8 plantas em 4 fases e 7 veios |
| `feirinha.py` | 51 itens da Feira |
| `vigilia.py` | Caderno do Vigília, um objeto por ID: gera `.glb`, miniatura, ficha e vistas |
| `vigilia_lote1.py` | V002 a V038: objetos dos níveis 1 a 5 |
| `vigilia_lote2.py` | V041 a V080: objetos dos níveis 6 a 10 |
| `vigilia_lote3.py` | V081 a V120: objetos dos níveis 11 a 15 |
| `vigilia_lote4.py` | V121 a V160: objetos dos níveis 16 a 20 |
| `vigilia_lote5.py` | V161 a V200: objetos dos níveis 21 a 25 |
| `vigilia_lote6.py` | V201 a V240: objetos dos níveis 26 a 30 |
| `vigilia_lote7.py` | V241 a V280: objetos dos níveis 31 a 35 |
| `vigilia_lote8.py` | V281 a V320: objetos dos níveis 36 a 40 |
| `vigilia_lote9.py` | V321 a V360: objetos dos níveis 41 a 45 |
| `vigilia_lote10.py` | V361 a V400: objetos dos níveis 46 a 50 |
| `reaproveita.py` | Traz para o caderno uma arma já aprovada em `uniforme/armas`, sem mudar a malha |
| `vigilia_roupa.py` | Conjuntos do Cadete, da Margem e da Patrulha, do Vigia, da Serra, do Elo, do Recife, da Lua e do Corsário Carmesim, da Guarda Imperial, do Véu e de Kronasta, nos três corpos |
| `vigilia_fichas.py` | Receita e colisor proposto de cada ID |
| `conferir_vigilia.py` | Confere os arquivos do caderno |
| `mapa_vigilia.py` | Compara o caderno de 400 objetos com o catálogo |

## Gerar e conferir

```
python gerar_oficio.py            # tudo, ou só um grupo: python gerar_oficio.py moveis
python conferir_oficio.py
python pranchas.py moveis1        # foto em _prova/
python vigilia.py v001 v002       # sem nada, faz todos
python ../bases/preparar.py       # uma vez, antes da roupa
python vigilia_roupa.py             # Cadete e Elmo da Margem
python vigilia_roupa.py lote2       # conjunto da Margem e Patrulha
python vigilia_roupa.py lote3       # resto da Patrulha e Vigia
python vigilia_roupa.py lote4       # resto do Vigia e Serra
python vigilia_roupa.py lote5       # botas da Serra e Elo
python vigilia_roupa.py lote6       # Recife e Elmo da Lua
python vigilia_roupa.py lote7       # resto da Lua e Corsário Carmesim
python vigilia_roupa.py lote8       # resto do Corsário e Guarda Imperial
python vigilia_roupa.py lote9       # resto da Guarda Imperial e Véu
python vigilia_roupa.py lote10      # botas do Véu e Kronasta
python conferir_vigilia.py v001 v400
```

`catalogo.json` traz id, nome, modelo, ícone, tamanho e triângulos. Não edite `saida/`, `icones/` nem `catalogo.json`: mude a receita e gere de novo.

Medidas em metros. No `.glb`, o alto é +y e a frente é −z. Chão em zero, menos nas ferramentas.

Na roupa do Vigília, `vigilia_v007.glb` é o corpo masculino; `_feminino` e `_robusto` são os outros dois. A capa do Corsário é um arquivo à parte (`vigilia_v278_capa.glb`), para tirar e pôr.

**Falta:** testar dentro do jogo. Só foi conferido que o Godot 4.8 abre todos os arquivos.
