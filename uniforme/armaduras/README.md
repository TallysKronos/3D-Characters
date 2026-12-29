# Armaduras dos tamers

Sets inspirados em Soulmonsters, em cinco peças que se usam juntas, sozinhas ou misturadas: capacete, peitoral, calça, luvas e botas. Servem nos três tamers de uniforme (masculino, feminino e robusto).

| Set | Criatura | Concept e argila | 3D |
|---|---|---|---|
| Brasalvor | 967 | pronto | pronto, aprovado |
| Umbrasol | 966 | pronto | APROVADO |
| Ferruguelra | 1000 | pronto | APROVADO |
| Ceralume | 996 | pronto | APROVADO |
| Basalto | Tigre de Basalto, opus-22 nº 16 | prancha da pessoa + vistas no Codex | APROVADO |
| Pastor | Lobo-Pastor, 1053 provisório | prancha da pessoa + vistas no Codex | APROVADO |
| Vitarraia | Vitarraia, opus-22 nº 10 | prancha da pessoa + vistas no Codex | APROVADO |

## Arquivos

- `refs/`: desenhos em cor e em argila, e os pedidos usados. `bash concept.sh nome imagem_da_criatura` gera os quatro desenhos de um set.
- `forja.py`: ferramentas comuns (superfícies do corpo, placas, tubos, mechas, pintura chapada).
- `brasalvor.py`, `umbrasol.py`, `ferruguelra.py`, `ceralume.py`: as cinco peças de cada set.
- `basalto.py`, `pastor.py`, `vitarraia.py`: sets feitos a partir das pranchas da pessoa (`refs/*_conceito.jpg`; passe a prancha como terceiro argumento do `concept.sh`).
- `placas.py`: ferramentas desses três sets (régua entre corpos, abas, folhas, escamas, lã, máscara, chifres).
- `materia.py`: os materiais (ouro, metal, couro, tecido, pelo, lã, osso, pedra, folha, cera, laca, seda, membrana), cada um com sua sombra e seu brilho, mais a sombra que uma peça joga na outra dentro do mesmo arquivo.
- `materiais.py`: tabela que diz de que material é cada peça de cada set. `exporta.py` e `previa.py` já usam; acrescente `liso` para a versão antiga, de uma cor e uma sombra. O Basalto tem ajustes próprios em `basalto_mat.py`.
- Set novo: acrescente uma linha em `materiais.py`. O que não estiver na tabela sai como laca.
- `oficio.py`: peças que se repetem entre os sets (asas, leques, cera, saia, pano da frente, luva, bota, garras).
- `vitrine.py`: as cinco peças soltas numa imagem.
- `previa.py`: imagem rápida, sem Blender. `python previa.py brasalvor feminino saida.png capacete,luvas 0,45,90,180`
- `exporta.py`: gera os arquivos do jogo. `python exporta.py brasalvor feminino`; acrescente `base` se o uniforme ou as animações mudarem, ou `so=luvas` para refazer só uma peça.

## Como o jogo veste

1. Carregue `saida/base/<tamer>.glb`: é o tamer com as 34 animações e o uniforme separado em malhas (`Casaco`, `Bolsa`, `Punhos`, `Calca`, `Maos`, `Botas`, `Cabelo`, `Rosto`).
2. Carregue `saida/<set>/<tamer>/<peca>.glb` e ligue a malha ao esqueleto do tamer. Os ossos têm os mesmos nomes e a mesma ordem; a peça não traz animação.
3. Esconda as malhas listadas em `extras.esconde` da peça.

| Peça | Esconde |
|---|---|
| capacete | Cabelo (o arquivo traz o cabelo do tamer já arrumado para o elmo) |
| peitoral | Casaco, Punhos, Bolsa |
| calca | Calca, Bolsa |
| luvas | Maos, Punhos |
| botas | Botas |

## Regras para os próximos sets

- O que passa da cintura para baixo fica por fora da saia do casaco e usa os ossos dela: assim a calça serve com o uniforme e com o peitoral.
- O peitoral traz a própria manga e um punho simples, que cabe dentro da luva.
- Aba e pano soltos precisam de verso (`verso`), senão somem quando vistos por trás.
- Medir pela argila, em relação ao olho, ao pescoço e ao cinto, para valer nos três corpos.
- Primeiro o desenho em cor, depois a argila, mostrar, e só então o 3D.
- Pano fino (asa, barbatana) sai de `folha`, com os dois lados separados: colados, o contorno do jogo aparece preto por cima da cor. A prévia não mostra esse defeito; confira no Blender com `filme.py`.
- Peça dura presa num ponto (garra, lampião, engrenagem) leva um peso só para a peça inteira.
- Saia com avesso precisa das mesmas alturas de pontos dos dois lados, senão as camadas se cruzam quando a perna sobe.
- Os dois lados do corpo usam a mesma textura. Desenho em placa curva precisa de textura plana (`laje(segue=True)`): mapeado em anéis, ele sai quebrado no lado espelhado. Confira os dois braços.
- Peça centrada no rosto (máscara) se mede a partir de `M.cab.X0`: a cabeça do masculino não está no zero.

## Roupas dos Campos da Alma

Rabbito Retalho, Noveloz, Lanico e Fedim (`rabbito.py`, `noveloz.py`, `lanico.py`, `fedim.py`), nas mesmas cinco peças e nos três corpos. O kit de pano está em `roupa.py`: pele, camisa, calção, tênis, cadarço, laço, tiara e gorro.

- Roupa mostra pele. Braço, canela e dedos entram na própria peça, na cor de cada tamer.
- `ESCONDE` no arquivo do set troca o que a peça esconde: a luva curta esconde só a mão, e a manga do uniforme continua.
- `COS` separa o cós com laço numa malha solta (`<set>_cos`). O arquivo da calça diz em `extras.cos.so_com` com quais peitorais ela aparece. Com o casaco do uniforme ou uma armadura, o jogo deve escondê-la, senão ela fura a saia.
- `MATERIAIS` no arquivo do set é a tabela de materiais dele.
- Sola clara: use `desvira`. A tampa de baixo do `solado2` nasce virada para dentro e aparece como um buraco preto.

## Dez trajes de outras áreas

Tomoeryu, Rabiolava, Najarcal, Lupregente, Raiatar, Aurorastro, Bradamara, Velocista, Chaspiral Imperial e Etrusvara, pelas pranchas de `refs/outras-areas/`. Cada um está no arquivo com o próprio nome (`tomoeryu.py`, `chaspiral.py`...), nas mesmas cinco peças e nos três corpos. **Aguardando avaliação.**

- `gala.py`: kit comum. `Cone` + `painel`/`gomo` (saia em camadas que não se cruzam), `capa_base` + `pena_ombro` (gola de penas), `chifre`, `bambu`, `roda`, `voluta`, `cachinho`, `gola_aberta`, `Topo` (pontos da cabeça) e `cabelo_capacho` (cabelo sob elmo ou gorro).
- `python ver3.py tomoeryu saida.jpg 0,45,180 n=masculino`: folha rápida, sem Blender, com o desenho ao lado.
- Cada adorno fica em uma peça só, como manda `refs/outras-areas/pecas/README.md`: asas, aro e crescente no peitoral; saias e fitas na calça; punhos no arquivo das luvas.
- A Chaspiral recolhe o cabelo do tamer para dentro da cabeça e traz os cachos rosa no capacete.
- A Etrusvara é o único traje com os dois lados diferentes: ombreira no direito, capa no esquerdo, luva clara no direito e de aço no esquerdo.
- Rabiolava e Velocista mostram o braço: a pele entra no peitoral, na cor de cada tamer.
- Bota curta traz uma meia escura (`bota_` já põe): a calça do uniforme acaba na linha 824 e, sem a meia, a canela some na mistura.
- Vestido fechado na frente (Najarcal) usa `w_vestido`; com `w_saia` ele levanta como uma tábua na corrida.
- Pano comprido solto (`cauda`) tem um peso por fileira, senão frente e verso se atravessam.
- Provas: `provas/dez_trajes_1.jpg`, `provas/dez_trajes_2.jpg` e `provas/dez_trajes_correr.gif`.

## Dobrácula e companhia

Dobrácula, Dragão Espacial, Eonaxis, Bicavela, Nevagume, Cidraco, Tufanocorte, Vespergume, Vespardo e Anubitie, pelas pranchas de `refs/dobracula-e-companhia/`. Um arquivo por armadura, nas mesmas cinco peças e nos três corpos. **Aprovadas.**

- `dobra.py`: kit comum, em cima do `gala.py`. `quilha` (barbatana grossa), `placa_t`/`placa_p`/`placa_b` (placa lapidada no tronco, na perna e no braço), `orelha4` (orelha em facetas), `nuvem` (pelo fofo em bolas), `veste` (casaquinho aberto), `capa_longa`, `vela` e `fitaf` (pano e fita), `dedos_` e `casco_` (pés).
- Cada adorno segue os recortes de `refs/dobracula-e-companhia/pecas/`: capa, asas, pipas, balança e a cauda do Nevagume no peitoral; saias, a cauda do Bicavela, a do Tufanocorte e a corda do Vespardo na calça.
- Pelo claro usa o material `laca`; `pelo` e `tecido` riscam de marrom. Pena usa `liso`; `laca` cria manchas claras.
- O capuz do Vespardo (`Capuz`) é uma casca própria, maior que a cabeça: o cabelo aparece dentro dela.
- As viseiras coloridas da Dobrácula e do Dragão Espacial são faixas curtas acima dos olhos, não lentes transparentes.
- Provas: `provas/dobracula_e_companhia_1.jpg`, `_2.jpg` e `provas/dobracula_e_companhia_correr.gif`.

## Dez trajes Mage

Noctiluna, Conde da Última Hora, Verdestrama, Alvorraia, Canticripta, Coroabissal, Eclipsarro, Hipolanterna, Runalce e Vortentáculo, pelas pranchas de `refs/mage-10/`. Um arquivo por traje, nas mesmas cinco peças e nos três corpos. **Aprovados.**

- `mage.py`: kit comum, em cima do `dobra.py`. `Cupula` + `casca_c`/`aba_c` (capuz, chapéu e aba), `sino` (manga larga aberta, presa ao antebraço), `Quadro` + `recorte` (asa e pano nas medidas do desenho), `tela` (folha de grade livre, com os dois lados), `pregas`, `lua`, `onda`, `bico_curvo` (bota de bico enrolado).
- Asas, mantas, tambor e gola ficam no peitoral; saias, caudas, fitas da cintura e tentáculos na calça; o gomo do antebraço do Vortentáculo nas luvas.
- Sola clara pede altura de 17 para cima em `bota_`: com menos, parte da lateral sai virada e aparece preta.
- Conde, Coroabissal, Eclipsarro, Hipolanterna, Runalce e Vortentáculo têm lados diferentes na cabeça ou na cintura, como no desenho.
- Provas: `provas/mage_1.jpg`, `provas/mage_2.jpg` e `provas/mage_correr.gif`.

