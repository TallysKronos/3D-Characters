# Passagem de trabalho: Soulmonsters em 3D

Para o próximo Claude. Atualizado em 26/12/2026. Leia inteiro antes de modelar.

O trabalho é criar, por código Python, o modelo 3D de cada forma do jogo Soulmonsters: fiel à ficha, em cor chapada de mangá, com 10 caras e 7 animações. A pessoa dona do projeto avalia três mons por vez.

**Resumo de um ciclo:** medir a ficha, escrever `dex/NNN_nome_vivo.py`, gerar, comparar com a arte no visor, corrigir, conferir caras e animações, gravar o carinho, montar a prancha, mostrar e esperar a avaliação.

## 1. Onde estamos

| Item | Situação |
| --- | --- |
| Originais do acervo (96) | Todos com versão `_vivo` aprovada |
| Formas novas aprovadas (147) | 187, 188, 189, 191, 193, 195, 196, 198, 199, 200, 201, 202, 203, 204, 205, 207, 209, 212, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 226, 227, 228, 229, 230, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 244, 245, 248, 250, 251, 252, 256, 257, 265, 267, 268, 271, 272, 273, 274, 275, 276, 278, 282, 286, 288, 289, 290, 291, 292, 293, 295, 297, 298, 300, 301, 305, 306, 308, 309, 310, 312, 314, 318, 319, 321, 323, 325, 326, 327, 328, 329, 330, 331, 333, 337, 338, 339, 343, 345, 347, 350, 351, 353, 354, 355, 356, 362, 363, 365, 366, 367, 370, 371, 374, 376, 377, 378, 379, 381, 384, 385, 386, 387, 388, 389, 390, 391, 392, 398, 401, 402, 403, 404, 405, 411, 413, 414, 417, 418, 419, 420, 421, 423, 424, 425, 426 e 427 |
| Fora do índice, aprovadas (4) | 962 (Plim), 963 (Sondim), 964 (Batísca) e 965 (Quebramar), prancha 97. Linha do tubarão-martelo dos sinos: os números são provisórios e as fichas não dizem o elemento |
| Fora do índice, lordes refeitos (3) | 966 (Umbrasol), 967 (Brasalvor) e 968 (Dobrespério), prancha 98. A pessoa sentiu falta de imponência, sobretudo no Umbrasol e no Brasalvor, e achou os detalhes duros. Refazer pelas pranchas 3D do Codex, em `dex/pranchas/NNN_3d.png` (cor) e `NNN_argila.png` (volume), com até 30 mil triângulos (autorizado). O Umbrasol foi refeito assim: volume cinza em `dex/umbrasol_corpo.py` (motor em `argila.py`), que a pessoa liberou, depois cor, rosto e animação em `dex/966_umbrasol_vivo.py`; está na prancha 99, **aprovado**. O Brasalvor também: volume em `dex/brasalvor_corpo.py` (liberado), cor, rosto e animação em `dex/967_brasalvor_vivo.py`; está na prancha 100, **aprovado**. O Dobrespério também: volume em `dex/dobresperio_corpo.py` (liberado), cor, rosto e animação em `dex/968_dobresperio_vivo.py`; está na prancha 101, **aprovado**. Lordes das trevas: os números são provisórios e as fichas não dizem fase nem elemento |
| Linha do Leaflynx (`502` a `505`) e montaria do Elyntros | Prontas, sem avaliação da pessoa |
| Formas do índice ainda sem 3D | **249 de 501** (`python ferramentas/oficina.py faltam`) |
| Fora do índice, família do Pingo (4) | 969 (Pingo, bebê), 970 (Nozinho, criança), 971 (Vazante, jovem) e 972 (Nódechorume, adulto), prancha 102, **aprovado**. Feitos pelas pranchas 3D (cor e argila) que a pessoa mandou. Números provisórios; elemento não informado. **Já existe outro Nozinho, o 027**: os arquivos deste são `970_nozinho_vivo` e `nozinho2_corpo.py`, e o 027 não foi tocado |
| Fora do índice, família do Mofofo (4) | 973 (Mofofo, bebê), 974 (Franjinha, criança), 975 (Umbrela, jovem) e 976 (Bolorenda, adulta), prancha 103, **aprovado**. Feitos pelo desenho colorido (só de frente) e pelas quatro pranchas de argila que a pessoa mandou; a cor das costas foi deduzida. Números provisórios; elemento não informado |
| Fora do índice, família dos bois-celeiro (4) | 977 (Fardinho, bebê), 978 (Cestouro, criança), 979 (Celetouro, jovem) e 980 (Paiotouro, adulto), prancha 104, **aprovado**. Feitos pelas quatro pranchas coloridas e quatro de argila que a pessoa mandou. Nomes e números provisórios, escolhidos aqui; elemento não informado |
| Fora do índice, família da Sebarraia (4) | 981 (Píris, bebê), 982 (Listral, criança), 983 (Marisma, jovem) e 984 (Sebarraia, adulta), prancha 105, **aprovado**. Primeira das 27 famílias de `pendentes/` (`sujeira/02-sebarraia`), com nove clipes (`natural` e `reacao`). Números provisórios |
| Fora do índice, família da Cotobola (4) | 985 (Fiapo, bebê), 986 (Carrelim, criança), 987 (Tramurso, jovem) e 988 (Cotobola, adulta), prancha 106, **aprovado**. `pendentes/sujeira/03-cotobola`, com nove clipes. Números provisórios. Próxima: `sujeira/04-rolhama` |
| Fora do índice, família da Rolhama (4) | 989 (Tampim, bebê), 990 (Trincola, criança), 991 (Brocal, jovem) e 992 (Rolhama, adulta), prancha 107, **aprovada**. `pendentes/sujeira/04-rolhama`, com nove clipes e pernas de pistão. Números provisórios. Próxima: `sujeira/05-ceralume` |
| Fora do índice, família da Ceralume (4) | 993 (Pavio, bebê), 994 (Candeia, criança), 995 (Velarim, jovem) e 996 (Ceralume, adulta), prancha 108, **aprovada**. `pendentes/sujeira/05-ceralume`, com nove clipes. Números provisórios. Próxima: `sujeira/06-ferruguelra` |
| Fora do índice, família da Ferruguelra (4) | 997 (Fagulha, bebê), 998 (Rebite, criança), 999 (Oxilança, jovem) e 1000 (Ferruguelra, adulta), prancha 109, **APROVADA**. `pendentes/sujeira/06-ferruguelra`, com nove clipes. Números provisórios. Próxima: `sujeira/08-cacareco` |
| Fora do índice, família do Cacareco (4) | 1001 (Trocim, bebê), 1002 (Fechisco, criança), 1003 (Baújo, jovem) e 1004 (Cacareco, adulto), prancha 110, **APROVADA**. `pendentes/sujeira/08-cacareco`, com nove clipes. Números provisórios. Próxima: `sujeira/09-fuligato` |
| Fora do índice, família do Fuligato (4) | 1005 (Cisco, bebê), 1006 (Breuco, criança), 1007 (Sombrisco, jovem) e 1008 (Fuligato, adulto), prancha 111, **APROVADA**. `pendentes/sujeira/09-fuligato`, com nove clipes. Números provisórios. Próxima: `sujeira/10-salicraca` |
| Fora do índice, família da Salicraca (4) | 1009 (Salim, bebê), 1010 (Jorrim, criança), 1011 (Reciforte dos sifões, jovem; não é o caranguejo 180) e 1012 (Salicraca, adulta), prancha 112, **aprovados**. `pendentes/sujeira/10-salicraca`, com nove clipes. Números provisórios. Próximas: as famílias de `pendentes/fome` |
| Fora do índice, família do Viscoleque (4) | 1013 (Gotim, bebê), 1014 (Gomíngua, criança), 1015 (Estilingo, jovem) e 1016 (Viscoleque, adulto), prancha 113, **aprovados**. `pendentes/fome/01-viscoleque`, com nove clipes. Números provisórios. Próxima: `pendentes/fome/02-tramburgo` |
| Fora do índice, família do Tramburgo (4) | 1017 (Bolsim, bebê), 1018 (Fundofalso, criança), 1019 (Duplúcio, jovem) e 1020 (Tramburgo, adulto), prancha 114, **aprovados**. `pendentes/fome/02-tramburgo`, com nove clipes. Números provisórios. Próxima: `pendentes/fome/04-orvalatriz` |
| Fora do índice, família da Orvalatriz (4) | 1021 (Plic, bebê), 1022 (Lamborvalho, criança), 1023 (Pingulha, jovem) e 1024 (Orvalatriz, adulta), prancha 115, **aguardando avaliação**. `pendentes/fome/04-orvalatriz`, com nove clipes. Números provisórios. Próxima: `pendentes/fome/05-trovocal` |
| Fora do índice, família do Canhastro (4) | 1025 (Orbitim, bebê), 1026 (Propulim, criança), 1027 (Jatastra, jovem) e 1028 (Canhastro, adulto), prancha 116, **aprovados**. Alienígena pedido à parte, fora de `pendentes/`; nove clipes. Nomes e números provisórios, inventados aqui |
| Viagem do Canhastro (montar, decolar, voar, pousar) | `dex/1028_canhastro_viagem.py` e depois `viagem.py`; prancha 117 e `tutorial/viagem_canhastro.gif`, **aprovada**. Três tamers, 18 clipes cada. Não testada no jogo |
| Fora do índice, família do Trovocal (4) | 1029 (Bufim, bebê), 1030 (Roncaboca, criança), 1031 (Folejo, jovem) e 1032 (Trovocal, adulto), prancha 118, **aguardando avaliação**. `pendentes/fome/05-trovocal`, com nove clipes. Números provisórios. Próxima: `pendentes/fome/06-fornalodonte` |
| Fora do índice, família da Luarosa (4) | 1033 (Nuvim, bebê), 1034 (Meliris, criança), 1035 (Gotalva, jovem) e 1036 (Luarosa, adulta), alienígenas do planeta Rosalua, prancha 119, **APROVADA**. Nove clipes. Nomes e números provisórios |
| Fora do índice, família do Magnolito (4) | 1037 (Tinim, bebê), 1038 (Diapaco, criança), 1039 (Ferrosso, jovem) e 1040 (Magnolito, adulto), alienígenas do planeta Rosalua, prancha 120, **APROVADA**. Nove clipes. Nomes e números provisórios |
| Fora do índice, família do Fornalodonte (4) | 1041 (Migalho, bebê), 1042 (Pãofóssil, criança), 1043 (Crostrito, jovem) e 1044 (Fornalodonte, adulto), prancha 121, **aprovada**. Nove clipes. Números provisórios |
| Fora do índice, montaria da rede (1) | 1045 (Balancorda, adulto), prancha 122, **aprovada**. Nove clipes, osso `assento` na rede. Nome e número provisórios; elemento não informado. Tamer sentado: `balanco.py` grava `balanco/tamer_*.glb` para os três corpos |
| Fora do índice, linha do Tiquim (5) | 1046 a 1050 (Tiquim bebê, Casquim criança, Batuqueiro jovem, Rufarão adulto, Marasqui montaria), prancha 123, **aprovada**. Fichas em `refs/opus-15/`. O Batuqueiro tem dois caminhos: Rufarão ou Marasqui. Números provisórios. Kit: `dex/batuque.py` (volume) e `batuque_vivo.py` (cor, olho e movimento). Tamer na sela do Marasqui: `sela.py` grava `sela/tamer_*.glb` para os três corpos. |
| Fora do índice, montarias (2) | 1051 Bastiatu e 1052 Abissonda, prancha 124, **aprovada**. Números provisórios. Tamer na cabine: `cabine.py bastiatu` e `cabine.py abissonda` gravam `cabine/<montaria>/tamer_*.glb` para os três corpos. A bolha da Abissonda é transparente e vai à parte, em `dex/1052_abissonda_bolha.glb`, presa ao osso `bolha`. |
| Fora do índice, guerreiros de `opus-15` (3) | 1053 Lobo-Pastor, 1054 Ornitorrinco-Remador e 1055 Tigre-de-Cristal, prancha 125, **aprovada**. Nomes descritivos e números provisórios. Faltam cinco formas de `opus-15`: Nervalume, Azulão, Solim, Solescolta e Rai Sombra de Asa |
| Fora do índice, lendário de voo (1) | 1056 Aurivento, prancha 126, **aguardando avaliação**. Nome e número provisórios. Fichas do Codex em `refs/lendario-aurivento/`. Dois modelos: `1056_aurivento_vivo` (parado, golpes e gestos) e `1056_aurivento_voo` (montaria, 15 clipes). O tamer sai de `voo_tamer.py` para os três corpos, em `voo/`. Não testado no jogo |
| Lote opus-22, primeiros (2) | 1057 Tigre de Basalto e 1058 Vitarraia, prancha 127, **aguardando avaliação**. Números provisórios. O tigre apoia o peso no punho direito (`punho_vivo.py`). A Vitarraia é montaria: o tamer vai de joelhos na cavidade, `python cabine.py vitarraia`, clipes em `cabine/vitarraia/` para os três corpos. Não testado no jogo |
| Fora do índice, trio por fichas (3) | 1059 Azurak (adulto), prancha 128; 1060 Nivara (armadura Soulform), prancha 129; 1061 Ignidra (adulto), prancha 130, **aguardando avaliação**. Números provisórios. A Nivara segue a vista 3/4 colorida, a de ação e a argila (asa de garras à direita dela, cauda com flor à esquerda). A boca do peito da Ignidra abre pelos ossos `maxila` e `mandibula`. Kits: `dex/moldura.py`, `dex/lua.py` e `moldura_vivo.py`. Não testados no jogo |
| Fora do índice, parceiro da forma Mid (1) | 1062 Breuivo (jovem), prancha 131, **APROVADO** ("Perfeito"). Número provisório. Espera e todos os clipes em quatro apoios (`quatro.py`); pintura de mangá, uma cor e uma sombra dura (`luz.instala_chapada`), e ciano de fantasma translúcido, neon e cintilante, a pedido da pessoa. O GLB traz a faixa de triângulos em `extras.fantasma`, e o efeito mora em `fantasma.js` (three.js); **falta ligar no jogo**, e até lá o ciano sai opaco. Clipes a mais: `correr`, `uniao` (salta para o peito do personagem, contato no último quadro) e `soltar`. A dissolução em luz é efeito do jogo. A forma Mid dos três tamers está em `uniforme/lupina/`, com a transformação **APROVADA**. Não testado no jogo |
| Fora do índice, família do Caravelume (4) | 1063 (Remim, bebê), 1064 (Viraquilha, criança), 1065 (Velavolta, jovem) e 1066 (Caravelume, adulto), prancha 132, **aprovada**. `pendentes/fome/07-caravelume`, com nove clipes. Números provisórios. Motor `nado.py`, pesquisa em `tecnicas/NADO.md`, medida em `ferramentas/fluidez.py`. O Velavolta fica com **duas velas** (decidido pela pessoa em 30/12/2026), embora a prancha mostre uma: não trocar. Viraquilha e Caravelume não têm lugar para a mão em 0,6 m. Não testados no jogo. |
| Fora do índice, família do Bordalume (4) | 1067 (Pespim, bebê), 1068 (Cerzibico, criança), 1069 (Alfineteiro, jovem) e 1070 (Bordalume, adulto), prancha 133, **aprovada**. `pendentes/fome/08-bordalume`, com nove clipes. Números provisórios. Motor `ave.py`, pesquisa em `tecnicas/AVE.md`, medida em `ferramentas/fluidez_ave.py`. Carinho do Alfineteiro fora da folga só no tamanho de 3,5 m. Não testados no jogo. |
| Fora do índice, família do Loucatlas (4) | 1071 (Ervilim, bebê), 1072 (Praterrante, criança), 1073 (Travessal, jovem) e 1074 (Louçatlas, adulto), prancha 134, **aprovada**. `pendentes/fome/09-loucatlas`, com nove clipes. Números provisórios. Motor `carga.py`, pesquisa em `tecnicas/CARGA.md`, medida em `ferramentas/fluidez_carga.py`. A cabeça do Travessal olha reto de frente, como a ficha pede para conferir. Carinho: Ervilim sem lugar para a mão em 0,6, 1,0 e 3,5 m; Louçatlas em 3,5 m; Praterrante fora da folga em 3,5 m. Não testados no jogo. |
| Fora do índice, família da Equinóxia (4) | 1075 (Fitim, bebê), 1076 (Fiapoente, criança), 1077 (Laçanoite, jovem) e 1078 (Equinóxia, adulta), prancha 135, **aprovada**. `pendentes/fome/10-equinoxia`, com nove clipes. Números provisórios. Motor `fita.py`, pesquisa em `tecnicas/FITA.md`, medida em `ferramentas/fluidez_fita.py`. Carinho sem caso fora da folga nos cinco tamanhos. Não testados no jogo. É a última pasta de `pendentes/fome`. |
| Fora do índice, família do Baritonte (4) | 1079 (Sussurim, bebê), 1080 (Ecofante, criança), 1081 (Clarimante, jovem) e 1082 (Baritonte, adulto), prancha 136, **aprovada**. `pendentes/abandono/01-baritonte`, com nove clipes. Números provisórios. Motor `tromba.py`, pesquisa em `tecnicas/TROMBA.md`, medida em `ferramentas/fluidez_tromba.py`. Carinho: 1080 com um caso fora da folga (1,5 m); 1081 sem lugar para a mão em 0,6 m e 1082 em 2,2 m. Não testados no jogo. |
| Fora do índice, família do Duplarcano (4) | 1083 (Breuzim, bebê), 1084 (Sombrirmão, criança), 1085 (Laçombra, jovem) e 1086 (Duplarcano, adulto), prancha 137, **aprovada**. `pendentes/abandono/02-duplarcano`, com nove clipes. Números provisórios. Motor `sombra.py`, pesquisa em `tecnicas/SOMBRA.md`, medida em `ferramentas/fluidez_sombra.py`. Carinho: 1083 com um caso fora da folga (3,5 m); 1085 sem lugar para a mão em 3,5 m e 1086 em 0,6 e 1,5 m. Não testados no jogo. |
| Fora do índice, família do Velarco (4) | 1087 (Fitico, bebê), 1088 (Mimifita, criança), 1089 (Abraçarte, jovem) e 1090 (Velarco, adulto), prancha 138, **aprovada**. `pendentes/abandono/03-velarco`, com nove clipes. Números provisórios. Motor `abraco.py`, pesquisa em `tecnicas/ABRACO.md`, medida em `ferramentas/fluidez_abraco.py`. Carinho: 1087 com um caso fora da folga (3,5 m); 1090 com um caso fora da folga (0,6 m) e sem lugar para a mão em 3,5 m. Não testados no jogo. |
| Fora do índice, família do Portaleza (4) | 1091 (Batentim, bebê), 1092 (Portacão, criança), 1093 (Soleirão, jovem) e 1094 (Portaleza, adulto), prancha 139, **aprovada**. `pendentes/abandono/04-portaleza`, com nove clipes. Números provisórios. Motor `portal.py`, pesquisa em `tecnicas/PORTAO.md`, medida em `ferramentas/fluidez_portao.py`. Carinho: 1092 com um caso fora da folga (3,5 m) e 1094 com um (2,2 m). Não testados no jogo. |
| Fora do índice, família da Sinetriz (4) | 1095 (Selim, bebê), 1096 (Cartacoruja, criança), 1097 (Postálua, jovem) e 1098 (Sinetriz, adulta), prancha 140, **aprovada**. `pendentes/abandono/05-sinetriz`, com nove clipes. Números provisórios. Motor `correio.py`, pesquisa em `tecnicas/CORUJA.md`, medida em `ferramentas/fluidez_coruja.py`. Carinho: 1095 com dois casos fora da folga (2,2 e 3,5 m) e 1098 com um (0,6 m) e sem lugar para a mão em 1,5 m. Não testados no jogo. Próxima: `pendentes/abandono/06-ninhorbita` |
| **Passe de fluidez no elenco (prioridade; híbridos novos em pausa)** | Pedido do dono em 2026-12-30: levar a qualidade do Véuprumo a todos os soulmonsters prontos gastando muito menos, antes de criar novos. `python ferramentas/passe.py ferramentas/_saida/passe tudo` trata os 364 em uns 30 segundos e não toca em `dex/`. Nível 1 (automático) pronto, amostra em `_saida/passe_amostra.mp4`, aguardando avaliação; 71 clipes em 45 modelos ficaram como eram (`relatorio.json`). Nível 2: uma coreografia em cadeia por tipo de corpo (13), aplicada a todos do tipo: `python ferramentas/coreo.py ferramentas/_saida/coreo guerreiro` (uns 10 segundos). **Guerreiro APROVADO (58)** (`_saida/guerreiros.mp4`). Cada mon guarda o golpe, a arma, a passada e a pose final da queda; o clipe que não serve fica com o passe. **Demais de duas pernas (52, seis tipos) APROVADOS**: mesmo comando com `duas` no lugar de `guerreiro` (`_saida/duas_pernas.mp4`); a energia de cada tipo está em `TIPO`. `tecnicas/corpos.json` separa o elenco pelo apoio: 112 em duas pernas, 108 em quatro patas, 127 sem pernas, 17 especiais. **Quatro patas (108): primeira versão reprovada pelo Dober; a segunda está no fim deste arquivo**: `ataque4` ergue o cotovelo até a cara e solta as patas da frente do chão (geral, corrigir na base); no modelo do Dober o cotovelo dobra para a frente (mais 12 na mesma medida, ver `_saida/junta.py`), faltam punho e joelho, e a ponta da cauda se solta. Conferir sempre de lado (`passe.html?w=640&h=600`, `window.ANG=90`): mesmo comando com `quatro` (`_saida/quatro_patas.mp4`), classe `Quatro`, `andar4`, `ataque4`, `dano4`; o passo dos grandes saía na ordem errada e agora a pata de trás puxa a da frente do mesmo lado. O que sai pior nas medidas fica com o passe ou com o antigo. Próximo: sem pernas (voo, nado, pulo, serpente). Comparar em `ferramentas/visor/passe.html`. Nunca mon por mon. `dex/` ainda não foi trocado |
| Híbridos soulslike, adultos (4) | Pedido em `soulmonsters-skills-animation-study/hibridos-soulslike` (commit 0d478dc, no `main`). Ordem: Véuprumo, Gelofuso, Remocanto, Bojaforte, com 30 quadros por segundo. **Véuprumo: a primeira versão foi recusada (membros truncados, movimento duro). Prancha refeita e aprovada em `refs/veuprumo/`. Corpo v2 aprovado (`tutorial/prova_1099_veuprumo_v2.jpg`). Viradas novas (`Fera.volta`: `olha90/180` imponentes e `vira90/180` de combate) aprovadas em linhas gerais. Corpo ganhou dedos, bochecha, maçã do rosto e limite nas juntas; andar, trotar e correr refeitos (`Fera.reage`) e aprovados. Os quatro golpes refeitos (`Fera.cadeia`) e aprovados. Pancadas, quebra, queda, levantar, captura, arranque, freada, vitória e gestos refeitos do mesmo jeito (`Fera.vida` nos gestos) e aprovados: Véuprumo fechado. Gelofuso em pausa, só a prancha foi lida** (`dex/1099_veuprumo_vivo.py`, `dex/veuprumo_clipes.py`, `dex/1099_veuprumo_golpes.json`, `fera.py`, `tecnicas/FERA.md`, prancha 141). Número 1099 provisório. Falta testar em partida |
| Quinze novos de `refs/opus-15/` | Ler antes `refs/opus-15/Guia-Opus-15.md`. Ordem: linha do Tiquim (Tiquim, Casquim, Batuqueiro, Rufarão, Marasqui), montarias Bastiatu e Abissonda, Lobo-Pastor, Ornitorrinco-Remador e Tigre-de-Cristal (nomes descritivos), Nervalume, Azulão, Solim, Solescolta e Rai Sombra de Asa. Números provisórios a partir de 1046: os da pasta (025, 030, 042, 050) já são de outras formas em `dex/` |
| Próximo trio, pela ordem da lista | 429 (Abissolume, Adulto, Água), 430 (Abrineve, Adulto, Gelo) e 432 (Algodossel, Adulto, Natureza): não começadas. Pranchas de três vistas feitas pelo Codex em `dex/pranchas/NNN_volta.png` |
| Teste no jogo | Nenhum mon `_vivo` foi testado dentro do jogo |

Três avisos sobre números:

- **502, 503 e 504 estão repetidos.** Em `dex/` são Leaflynx, Leapardx e Nagarynx; no índice são Voltabeco, Caraquilha e Cararente. Antes de fazer esses três, pergunte como numerar.
- 028, 085 a 088, 168 e 949 a 951 já têm modelo, sem número, em `mascotes/` (Rabbito, Dóber, Dobrácula, Dobrim, Dobrinco, Rai, Torrim, Boiote, Grãofo). São do estilo antigo.
- O índice tem lacunas (não há 206, 208, 210…). Use a lista do comando, não conte de um em um.

**Não mexa em mon aprovado.** Se precisar mudar um módulo comum que ele usa, acrescente uma função nova em vez de alterar a que existe.

## 2. Regras que não se negociam

1. Responda em português do Brasil. Leia também [AGENTS.md](../AGENTS.md): ele vale para o repositório inteiro.
2. Edite scripts, nunca o arquivo gerado. No máximo 3 gerações ao mesmo tempo.
3. **Só 3D.** Não proponha Warudo.
4. Só envie ao git quando a pessoa pedir. O repositório é público: nada de caminhos locais, e-mails, chaves ou código do jogo.
5. Só personagens originais e nenhum conteúdo sexual. Modelos de outros jogos servem para medir e estudar; nada deles entra no repositório.
6. Baixar arquivo, instalar programa ou usar outro gerador de imagem ou 3D exige permissão antes.
7. Diga com franqueza o que não ficou igual à arte e o que não foi testado.

## 3. O que a pessoa gosta e o que já reprovou

Isto veio de reprovações reais. É a parte mais importante do documento.

| Regra | O que aconteceu |
| --- | --- |
| **O olho segue a arte.** O anime entra só no traço e no acabamento | Galhombra ganhou olho com branco e cílio e foi recusado; o Raisoberano estava "redondo" |
| **Boca só se a arte tiver.** Boca em traço é pintura: sem cavidade, sem osso `queixo`, `boca=0` em todas as caras | "você está fazendo cavidades para bocas eles não tem" |
| **Adulto não tem cara de criança.** Cabeça de 0,12 a 0,22 da altura, olho em fenda, armadura imponente | Lacustrel, Lupunhal e Lupregente refeitos |
| **Filhote é filhote.** Cabeça grande e baixa, pescoço curto | O Etrupim saiu com pescoço longo |
| **O focinho segue a espécie.** Felino e morcego têm cara curta; focinho comprido vira lobo | Ossavento e Raisoberano corrigidos |
| **Cor chapada:** uma cor e uma sombra por material, sem degradê nem brilho | O Elyntros saturado foi recusado |
| **Corpo do zero, pelas medidas da ficha.** Trocar só a cabeça não resolve | Rabbitknight, Conde e Velocista reprovados e refeitos |
| **Silhueta forte.** Evolução final parece herói, com cintura fina e formas grandes | "ficou muito fraco", sobre a primeira linha do Leaflynx |
| **Elmo é elmo.** Descubra na ficha o que é capacete, máscara, pele ou pelo | No Caramund, a parte de cima é capacete e a de baixo é rosto humano |

Ordem de importância das vistas: **frente, depois perfil, por último 45 graus**. Se duas vistas da ficha se contradizem, a frente manda.

Ela costuma responder "Aprovados, siga". Quando aponta um defeito, corrija **só aquilo** e mostre de novo. Não repita uma oferta que ela já ignorou.

## 4. Preparar a máquina

O caminho dos mons usa só Python 3 com `numpy` e `Pillow`; o Blender não entra. Trabalhe de dentro de `mascotes/`:

```bash
cd mascotes
python ferramentas/oficina.py            # lista os comandos
python ferramentas/oficina.py faltam 6   # deve começar em 429, Abissolume
```

No Windows com Git Bash:

- `python3` pode não existir e `python` pode não estar no PATH. Ache a instalação e ponha a pasta dela no começo do PATH.
- Use `PYTHONIOENCODING=utf8`, para os acentos saírem certos em scripts seus. A oficina já faz isso nas gerações.
- Caminho `/c/...` não funciona dentro de código Python: passe como argumento ou use caminho relativo.

### O visor

`ferramentas/visor/` mostra o mon com o contorno, a luz e o rosto do jogo. Sem isso o julgamento sai errado. **Ele está fora do git**, porque contém código do jogo; existe só no computador onde foi criado.

Se a pasta não existir (outra máquina, clone novo), peça à pessoa a cópia dela. Enquanto isso, `python foto.py saida.png NNN_nome_vivo` dá uma prévia sem o contorno e sem as caras: serve para conferir a forma, não para aprovar.

```bash
python ferramentas/oficina.py visor liga      # cria .claude/launch.json na raiz do projeto
python ferramentas/oficina.py visor desliga   # apaga no fim
```

Depois de `liga`, use `preview_start` com o nome `ver`. A cada nova geração, **navegue de novo** para `http://localhost:8765/`, ou o modelo antigo continua na memória. Em seguida, em `javascript_tool`:

```js
window.t = [['neutro','espera',0],['neutro','espera',0],['neutro','espera',0]];
await mostra([
  {n:'199_tramadraco_cavaleiro_vivo', y:.72, r:.82, z:0, g:[-35,0,-90], q:t},
  {n:'195_solguarda_vivo',            y:.66, r:.74, z:0, g:[-35,0,90],  q:t},
  {n:'198_tomoeryu_vivo',             y:.80, r:.88, z:0, g:[-35,0,-90], q:t}], 450)
```

- Cada linha é um mon; cada item de `q` é `[cara, animação, segundo]`.
- `y` = altura do centro em metros, `r` = meia altura visível, `z` = centro em profundidade, `g` = ângulos: 0 é a frente, 180 as costas.
- O último número é o tamanho de cada quadro: **450 para 3 colunas, 270 para 5**, com a janela em 1360 × 1360 (`resize_window`).
- Guarde variáveis em `window.`, porque `const` não passa de uma chamada para outra. Elas somem quando você navega.
- Junte navegar, montar e fotografar numa só chamada de `browser_batch`.

Para o rosto, use `r` entre .12 e .30, com `y` na altura do olho.

## 5. O ciclo de um trio, passo a passo

### 5.1 Ver e medir a ficha

```bash
python ferramentas/oficina.py ficha 203
python ferramentas/oficina.py regua 203 640,10,1500,380 2
```

Olhe a ficha inteira primeiro. Depois recorte as vistas com a régua: os números da grade são pixels **da própria ficha**, e são eles que entram no script. Amplie também o rosto (escala 4 ou 5).

Antes de escrever código, anote:

1. Espécie, estágio e o que cada parte é: pele, elmo, pano, corda.
2. `Y0` (linha do chão), X do centro da frente e X do meio do corpo no perfil.
3. Para que lado o perfil olha.
4. Alturas e meias larguras de cabeça, ombro, cintura, quadril, joelho e pé.
5. Olho: tem branco? Cílio? Qual a inclinação, a forma da íris e da pupila?
6. Boca: traço, aberta com dentes ou coberta?
7. As 6 a 8 cores, cada uma com a sua sombra (`python cores.py 203`).
8. A ação que a ficha mostra: ela vira o ataque.

### 5.2 Escolher de onde partir

Copie a estrutura de um script aprovado do mesmo tipo. Não parta de folha em branco.

| Tipo | Script de exemplo | Módulos |
| --- | --- | --- |
| Guerreiro de armadura com arma | `199_tramadraco_cavaleiro_vivo`, `198_tomoeryu_vivo` | `cavaleiro_vivo`, `general_vivo` |
| Em pé, com boca que abre | `195_solguarda_vivo` | `cavaleiro_vivo`, `rosto_vivo.Cranio` |
| Criança em pé | `202_tramino_vivo` | `dragao_pipa`, `canino_vivo` |
| Lobo ou canino em pé | `131_lupunhal_vivo`, `093_etrusvara_vivo` | `lobo_vivo` |
| Quadrúpede | `189_roscapata_vivo` (com boca), `015_nevagume_vivo` | `canino_vivo` |
| Potro ou cavalo | `132_luziquino_vivo` | `potro` |
| Serpente | `034_anaconda_do_retrato_crianca_vivo` | `serpente` |
| Serpente com braços | `188_rolandor_vivo` | `alado_vivo` |
| Alado | `193_singravel_vivo`, `030_alvacordo_vivo` | `alado_vivo`, `guerreiro_vivo` |
| Bebê que flutua | `196_sussurim_vivo`, `201_traminho_vivo` | `voo` |
| Ave redonda | `075_carquim_vivo` | `vivo.couro` |
| Monstro marinho com patas palmadas | `328_makarim_vivo`, `327_makareu_vivo` | `maka` |
| Pipa | `001_carcara_vivo`, `002_mata_verde_vivo` | `voo` |
| Inseto de seis pernas | `158_pernalume_vivo` | ossos `meia`, `meia2`, `meia3` |
| Dama | `078_chavalsa_vivo`, `191_seraf_seda_vivo` | `chas_vivo`, `alado_vivo` |

O [TUTORIAL_ESTILO.md](TUTORIAL_ESTILO.md) tem uma seção com prancha e lições para cada trio já feito. Leia a do tipo que você vai modelar.

### 5.3 Escrever o script

A anatomia é sempre esta. O exemplo completo é `dex/202_tramino_vivo.py`.

```python
R = ReguaD(.0013, 1000, 770)                 # metros por pixel da ficha, X do meio do corpo no perfil, Y do chão
K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y))   # a = distância do meio (vem da frente); X, Y = perfil
m = Mascote('Tramino', (1024, 1024), 15000, min_tri=300)
bipede(m, quadril, tronco, cabeca, braco, antebraco, mao, coxa, canela, pe)   # juntas, com p(...)
m.osso('capa', 'tronco', p(...), True)       # osso extra; True cria o par _E e _D

tronco_(m, R, linhas, (Y_quadril, Y_tronco), pinta)    # corpo numa pele só: (Y, X de trás, X da frente, meia largura)
cranio(m, R, linhas, cara)                             # cabeça, no mesmo formato
perna(m, R, ossos, linhas, juntas, pinta)              # braço ou perna numa pele só
# ... armadura, panos, cordas, cauda ...

anima_bipede(m, repouso, golpe, queda, mexe=..., troca=..., cenas=..., extra=...)
rv.separa_forro(m); rv.margem(m)             # sempre, antes do olho
OC, NO = rv.pousa(m, cara, x, y, raio)       # ponto da pele e direção do olho
pinta, KO, OLHO = amendoa(...)               # o olho
MED = rv.medidas(...); MED['olho'] = rente(...)
CARAS = rv.caras(dict(abre=1.5, bravo=.55, pupila=.5, boca=0, sorriso=0), bravo=dict(bravo=1.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
```

Convenções que confundem:

- **Eixos:** +x é o lado esquerdo do mon (`_E`), +y é para cima, +z é a frente. A mão direita (`_D`) fica em x negativo.
- **`Regua` ou `ReguaD`:** `Regua` (em `potro.py`) quando o perfil da ficha olha para a **esquerda**; `ReguaD` (em `canino_vivo.py`) quando olha para a **direita**.
- **No visor:** para o perfil ficar como na ficha, use g = −90 com `ReguaD` e g = 90 com `Regua`.
- **`par=True`** espelha a peça. Peça de um lado só leva `par=False`.
- **Pintura:** é uma função que recebe `t` (`t.x`, `t.y`, `t.z`, a normal `t.n`, e em `chapa` também `t.c` e `t.r` de 0 a 1). `t.cor(rampa, onde)` pinta; a última vence. Volte para a ficha com `R.X(t.z)` e `R.Y(t.y)`.
- **Triângulos:** os últimos aprovados têm de 9 mil a 13 mil. Fique abaixo de 15 mil.
- **O ponto mais baixo toca o chão em todo quadro.** Se uma arma ou fita desce mais que o pé, o corpo inteiro sobe e os pés flutuam.

Imports: `from corpos import *` troca `borda`, `gola`, `dedos` e `mecha` pelos dele. Importe esses quatro de novo, do módulo certo, logo depois. Não use `pes`, `par` nem `empunha` como nome de variável: são funções das cenas.

### 5.4 Caixa de peças

| Preciso de | Função | Onde |
| --- | --- | --- |
| Placa com espessura | `chapa` (grade de pontos), `grade` | `armadura`, `general_vivo` |
| Debrum, fio, cordão | `friso`, `fio` | `armadura`, `guerreiro_vivo` |
| Pétala, pena, folha | `lamina`, `petala`, `folha_` | `armadura`, `lobo_vivo` |
| Placa em volta do membro | `meia`, `cano` | `lobo_vivo`, `guerreiro_vivo` |
| Mão aberta, mão em cabo | `dedos`; `fecha`; `punho_v` (cabo em pé) | `guerreiro_vivo`, `alado_vivo` |
| Pé com armadura, pata | `pe_armado`; `patas`, `pata` | `general_vivo`, `lobo_vivo`, `canino_vivo` |
| Cara de fera em relevo, cabeça de fera | `mascara`; `fera` | `general_vivo` |
| Ombreira de dragão, capa rasgada, cristal | `ombro_dragao`, `capa_rasgada`, `cristal` | `cavaleiro_vivo` |
| Nó de corda grande, nó pequeno | `no_laco`; `no_bola` | `armadura`, `cavaleiro_vivo` |
| Forro de outra cor | `forro` | `cavaleiro_vivo` |
| Pano em pontas, asa de pano, asa em leque | `manto`, `asa`, `leque_` | `lobo_vivo`, `general_vivo`, `alado_vivo` |
| Trança | `tranca` | `etrusco` |
| Chifre, mecha, labareda | `mecha`; `chifre` | `potro`, `general_vivo` |
| Bola, elipse | `elip`; `no` (de `feras`) | `vivo`, `feras` |
| Arma ou escudo sempre em pé | `nivela(m, osso)` | `corpos` |
| Saia que acompanha as pernas | `saia_segue` | `lynx` |

Para saber os parâmetros, leia a docstring e veja um uso: `grep -n "capa_rasgada(" dex/*_vivo.py`.

### 5.5 Rosto

**Sem boca que abre (a maioria):** pele fechada, traço da boca pintado, `boca=0` em todas as caras. `rv.caras` põe `boca` em várias delas, então zere no fim:

```python
for c in CARAS.values(): c['boca'] = 0
```

**Com boca que abre:** só se a ficha mostrar. Osso `queixo` filho de `cabeca`, modelado **de boca fechada**, com céu da boca, língua e dentes, e `rv.fecha_boca(m)` depois das animações. Exemplos: `195_solguarda_vivo`, `189_roscapata_vivo`.

**Olho:** `amendoa` faz o olho sem branco, em folha; `rente` o encosta na pele. `abre` fica perto de 1,45 a 1,6 nesse tipo. `pupila=0` deixa o olho todo preto; use de .3 a .5, ou .02 a .12 em olho de luz. Olho redondo de filhote, com branco: siga o Hiponilo (`009_hiponilo_vivo.py`), com `abre` perto de 1,95.

As 10 caras: neutro, feliz, animado, bravo, triste, assustado, desconfiado, piscadinha, dormindo, ferido.

### 5.6 Animação

`anima_bipede`, `anima_quadrupede`, `anima_voa` e `anima_rasteja` já fazem espera, andar, ataque, dano, vitória e queda. Personalize pelo menos o ataque, a partir da ação da ficha:

- `cenas=dict(ataque=f)` troca a cena inteira. `f(Z, pn)` recebe a pose de espera e devolve `cena((0, Z), (.26, arma), (.48, bate, 'bate'), ..., (1, Z))`. A chegada pode ser `suave`, `cai`, `bate` ou `reto`.
- `troca=dict(andar=lambda f: {...})` impõe só alguns ossos. `extra` soma por cima. `mexe` balança peças soltas.
- Chaves da pose: osso = ângulos em graus `(x, y, z)`; `baixa` = quanto agacha; `leva` = avanço do corpo; `**pes((x, y, z, ponta), (...))` = onde cada pé fica plantado.
- `aponta(m, 'D', cima, frente)` dá as direções do braço e do antebraço; `mira` faz o mesmo em direções do mundo.
- Em peça pendurada, ângulo x positivo leva a ponta para **trás**. Use isso para tirar rabiola e saia do chão em pose baixa.

### 5.7 Gerar

```bash
python ferramentas/oficina.py gera 203_tricordio 204_trincaguarda 205_trincasco
```

"APROVADO: 0 erros" quer dizer que a malha está certa. **Não diz nada sobre a aparência.**

### 5.8 Comparar e corrigir

Abra a ficha e o visor lado a lado, nesta ordem:

1. 45 graus, frente e perfil. Depois costas e o outro 45 graus.
2. Rosto ampliado, de frente, de lado e a 35 graus.
3. As 10 caras, em duas linhas de 5.
4. Momentos de cada animação: andar 0 e .3; ataque em 3 ou 4 tempos; dano .2 e .45; vitória 0 e .5; queda .7, 1.3 e no fim.
5. O mon novo ao lado de dois aprovados, para ver se parecem do mesmo jogo. O visor só abre `.glb` que esteja em `ferramentas/visor/`: `gera` copia sozinho; os outros, copie de `dex/`.

Pergunte sempre: a silhueta em preto seria reconhecida? Existe alguma peça que a arte não tem? Falta alguma? Algo fura, flutua ou entra no chão?

Conte com duas ou três rodadas. Ajuste os scripts com `troca`, que falha se o trecho não existir exatamente uma vez.

### 5.9 Carinho e conferência final

Gerar de novo **apaga** o clipe `carinho`. Grave por último:

```bash
python ferramentas/oficina.py carinho 203_tricordio 204_trincaguarda 205_trincasco
python ferramentas/oficina.py confere 203_tricordio 204_trincaguarda 205_trincasco
```

- "sem lugar para a mão em [3.5] m" é um limite aceito em mon alto: conte à pessoa e siga.
- Orelha solta que atrapalha a mão: `SEM="orelha"` antes do comando.
- Mon de pé com arma alta: a altura conta a arma, e a cabeça pode sair do alcance em 0,6, 1,5 e 2,2 m. Prenda as penas ou placas do ombro num osso `ombro` (lá a mão pode pousar; no `tronco`, não) e confira de novo.
- `carinho.json` ainda não lista os mons `_vivo`. Os dados deles estão no `extras` do clipe, dentro do `.glb`.

### 5.10 Mostrar

Tire duas fotos de tamanho 450, com os três mons na mesma ordem: a primeira com 45 graus, frente e perfil; a segunda com costas, feliz e bravo. Depois:

```bash
python ferramentas/oficina.py prancha tutorial/estilo_52_nomes.jpg FOTO1 FOTO2 203:x0,y0,x1,y1 204:... 205:...
```

FOTO1 e FOTO2 são os arquivos que a captura de tela do navegador salva; o caminho aparece no resultado dela. As quatro medidas são o recorte da arte colorida na ficha. A última prancha é a 140. **Olhe a prancha pronta antes de enviar.**

Na mensagem, diga: o que cada um tem, as diferenças que sobraram em relação à arte, os limites encontrados e que nada foi testado no jogo.

### 5.11 Registrar

1. `TUTORIAL_ESTILO.md`: seção nova com a prancha e de 3 a 5 lições, marcada "(aguardando avaliação)". Troque para "(aprovado)" quando ela aprovar.
2. `GUIA.md`: acrescente os números ao Lote 9.
3. Este arquivo: atualize a seção 1.
4. Sua memória, se tiver: o que foi aprovado e o que está pendente.
5. `python ferramentas/oficina.py visor desliga`.

## 6. Defeitos que voltam e como resolver

| Sintoma | Causa e solução |
| --- | --- |
| O avesso da capa ou do capuz repete a frente | `chapa` espelhada: crie um `forro` separado, com a grade inteira. Peça sem espelho: pinte `t.c > .995` |
| O forro atravessa o pano | Afaste pela normal do pano, não só em z |
| Nó de corda vira borrão | Pequeno: `no_bola`. Grande: `no_laco` com raio grande e fio fino |
| Mecha ou chifre torce | Tubo com `frente` fixa, ou com `corte` igual ao produto da direção pelo lado |
| Os pés flutuam na queda | Arma em pé: deite aos poucos |
| Rabiola ou saia entra no chão | Suba com ângulo x positivo na cena, ou `saia_segue` |
| Cabeça de fera no ombro parece mão | Chifres deitados para trás, focinho curto, eixo perto de `(-.65, -.27, .71)` |
| Ombreira de dragão parece cavalo | Olho em fenda e seis pares de espinhos para trás |
| Olho some em máscara clara | Pinte antes uma amêndoa escura, um pouco maior |
| Olho solto no perfil | Não achate demais a normal; confira a direção de `pousa` |
| Corpo fura a faixa do peito | Mais colunas (17) e `rente_` |
| Risco cinza no rosto | Faltou `rv.margem(m)` ou `folga=2` |
| "malha assimétrica" | Peça de um lado só sem `livre=True` ou `par=False` |
| "ossos sem peça" | Osso criado e não usado |
| Linha escura atravessa o focinho de quem tem mandíbula | A linha da boca é desenhada na altura `y` de `medidas`: ponha `y` de 3 a 5 mm abaixo do corte do lábio e `sorriso=0` nas caras de boca aberta |
| Olho fechado some debaixo do elmo | `arco` por volta de .35 em `feliz` e `piscadinha`, e pálpebra de cor diferente do traço |
| `prancha` não acha a foto | Caminho com mais de 260 letras no Windows: copie a foto para uma pasta curta |
| Elmo parece boina | Quina no meio da frente, sem suavizar, ou testa e queixo em placas separadas |

## 7. Notas do trio 203 a 205 (aprovado)

Foram as primeiras impressões das fichas e serviram de roteiro. O que se aprendeu está em `TUTORIAL_ESTILO.md`. Nas três, o perfil olha para a **esquerda**: use `Regua`.

**203 Tricórdio (Adulto, Fogo).** Guardião canino em pé, de armadura laranja, vinho, ouro e ameixa.
- Elmo com máscara clara, orelhas e flor-de-lis no topo. **Sem boca:** o que se vê é capacete.
- As ombreiras são duas cabeças de cão diferentes: a da mão da lança tem a boca fechada; a da mão do escudo rosna, com dentes. São enfeite: não abrem.
- Peito em coração com gema turquesa, três chaves na cintura, saiote em pontas, rabiola trançada com três losangos.
- Lança com ponta em losango e escudo em forma de pipa, apoiado no chão. Ataque: estocada comprida com a lança na horizontal.
- Partida: `198_tomoeryu_vivo` para corpo, saiote, trança e arma em pé.

**204 Trincaguarda (Jovem, Fogo).** Cérbero de quatro patas, mesma paleta.
- Três cabeças de tamanhos diferentes: a do meio é maior e mais alta, e as outras olham para os lados. A do meio mostra os dentes; as laterais têm boca em traço.
- **Decida cedo como as três terão expressão.** O sistema do rosto desenha um plano de olho espelhado, para uma cabeça. A saída mais simples é rosto vivo na do meio e olhos pintados, sérios, nas laterais. Conte isso à pessoa.
- Cauda trançada, curvada sobre o dorso, com três pontas de lança. Peitoral em coração e braceletes.
- Partida: `189_roscapata_vivo` e a cabeça de `093_etrusvara_vivo`.
- Faça junto com o Tricórdio: cores, coração, chaves, trança e losango cabem num módulo da família.

**205 Trincasco (Criança, Vento).** Besouro de seis patas, casco em cúpula roxo com ondas rosadas e faixa rosa no meio.
- Chifre claro que nasce da aba do capacete. Duas presas curvas ao lado da boca.
- Olhos verdes em meia-lua, severos, com moldura vermelha. A arte mostra a boca aberta com língua: aqui a boca se justifica, pequena.
- Patas em gancho, vermelhas em cima. Ataque: bate a borda do casco no chão.
- Partida: `158_pernalume_vivo` para as seis pernas; `anima.Pernas` já move o par do meio.

## 8. Git

- Trabalhe na branch `ambiente-blender-53`. Só faça commit, envio ou junção à `main` quando a pessoa pedir.
- Antes do commit, na raiz: `python limpar_blend.py --gravar` e uma busca por caminhos locais, e-mails e chaves nos arquivos novos.
- A `main` tem arquivos de concepts que a branch não tem. Para juntar, faça merge; nunca sobrescreva a `main`. Depois confira se nada ficou de fora.
- Se o git estiver sem autor configurado, use as variáveis de ambiente `GIT_AUTHOR_*` e `GIT_COMMITTER_*` com os dados do último commit, sem mudar a configuração.

## 9. Onde ler mais

| Arquivo | Para quê |
| --- | --- |
| [TUTORIAL_ESTILO.md](TUTORIAL_ESTILO.md) | Rosto vivo e lições de cada trio. O mais útil no dia a dia |
| [GUIA.md](GUIA.md) | Método da pele, animação, acervo e erros antigos |
| [TUTORIAL.md](TUTORIAL.md) | Medir pela prancha, com exemplo completo |
| [../docs/GUIA_PARA_AGENTES.md](../docs/GUIA_PARA_AGENTES.md) | As personagens humanas (Kaela, Kael, Bento) |
| `refs/soulmons-501/Indice.csv` | Nome, estágio, elemento e família de cada forma |

Quando este documento e um guia antigo discordarem sobre os mons `_vivo`, vale este.

## Dober refeito e quatro patas corrigidos (2026-12-30)

- **Dober:** corpo novo APROVADO (`dober_vivo.py`, uns 65 s). Os seis movimentos estão em `dober_clipes.py` (`python dober_clipes.py` refaz só eles em uns 10 s); APROVADOS (`ferramentas/_saida/dober_antes_depois.mp4`). Sai em `ferramentas/_saida/dober/dober_novo.glb`; `dober.glb` já é este corpo novo; `dober.py` ainda gera o antigo, não rodar. O clipe `carinho` já sai junto (na cópia de prova; a tabela dele fica em `_saida/dober/carinho_dober.json` e só vai para `carinho.json` quando o modelo for trocado). Não gravar como `dober_vivo.glb` antes do sim para trocar, porque o elenco pega esse nome sozinho.
- Retoques menores do Dober: a flor da cernelha e os cordões descolam um pouco do dorso quando o pescoço deita; costas sem o desenho completo da prancha.
- **Quatro patas (108), segunda versão, APROVADA** (`ferramentas/_saida/quatro_patas.mp4`). `ataque4`: a pata no ar acompanha o corpo e fica tão abaixo do ombro quanto no golpe original; o corpo só desce até onde o cotovelo aguenta; a regra de recusa ganhou `cotovelo`. `assenta` corrige a pose final da queda de quem flutuava (25 no original, resta 1: Brancofaro jovem, com 6%).
- Medir: `ferramentas/_saida/golpe4.py <pasta>` (cotovelo e patas no golpe), `ferramentas/_saida/queda4.py <pasta>` (corpo no chão na queda), `ferramentas/_saida/mede_dober.py`. Conferir sempre de lado e grande.
- Fica para ver: Fuligato anda com um giro brusco numa pata de trás, igual ao original; os golpes que não serviram ficaram com o passe ou com o original.

## Sem pernas (127), APROVADOS (2026-12-30)

- `python ferramentas/coreo.py <saida> sem` (uns 12 s). Classe `Livre` em `coreo.py`, com quatro modos achados sozinhos: voa, quica, rasteja e pernas (perninha de um osso ou várias patas; nesses o andar parte do passe e ganha balanço).
- `cauda` amplia o balanço que o modelo já tem, no mesmo compasso; somar uma onda nova por cima anulava o arco original. `nada` marca os 16 que nadam como golfinho: o focinho desce junto com a cauda.
- Já era assim no original: o pescoço do Najarcal bebê mostra um vão escuro quando estica.
- Vídeo: `ferramentas/_saida/correcoes.mp4`. O visor só abre o Abissonda com `1052_abissonda_bolha.glb` dentro de `visor/passe/` e o endereço desviado.

### Critica visual dos sem pernas (2026-12-30): corrigida e APROVADA pelo dono, com o dano novo dos 220

- Causa: dano e queda novos partiam da pose de espera e trocavam a atuacao do mon por uma generica. Agora `reage` (dano, todos os tipos) e `tomba` (queda, so sem pernas) partem do clipe do proprio mon, via `proprio`, e a fluidez entra por cima. A queda dos aprovados nao mudou.
- Recusas novas em `um`: `fraco` (menos de 85% da forca do original no dano; nos sem pernas tambem ataque e queda) e `junta` (perna ou pe dobrando 35 graus alem do original). `rente`: nada entra no chao mais do que ja entrava.
- Outros: caracol inclina a casca e nao a raiz; `patinhas` da balanco de corpo a quem tem muitas patas; `porte` faz pequeno sacudir e grande deslizar; Rolhama tem uma peca (`bota`) entre canela e pe, fora do ajuste de dois ossos.
- Resultado nos 347: dano abaixo de 85%, zero. Nos 220 aprovados so o clipe de dano mudou (`_saida/igual.py`). Ficam com o original: ataque e dano do Ferrosso. A Elyntros montaria nao tem clipe de dano.
- Medir: `ferramentas/_saida/crit.py`, `torce.py`, `igual.py`. Video: `ferramentas/_saida/correcoes.mp4`.

## Especiais (17), APROVADOS (2026-12-30)

- `python ferramentas/coreo.py <saida> especial`. Usa a classe `Livre`; junta os grupos `pes soltos` e `pernas no ar` de `corpos.json`.
- `solta`: pe ou perna presa direto no corpo e que pisa fica plantada enquanto o corpo mexe (perna alta gira, pe baixo desloca). Em quem voa, a perninha entra nas partes soltas e balanca atrasada.
- Nao falhou nenhum. Movimento novo em tudo, menos ataque do Cotobola e queda do Tramurso, que ficaram com o original suavizado. Os 127 sem pernas sairam identicos aos aprovados.
- Video: `ferramentas/_saida/especiais.mp4`. Todos os grupos ficam em `ferramentas/_saida/coreo/` (364). Modelos trocados: ver abaixo.

## Modelos oficiais trocados (2026-12-30), com o sim do dono, no git desde 2027-01-01

- Os 364 `.glb` do elenco (344 em `dex/`, 20 na raiz) sao agora os aprovados. No Dober entrou o corpo refeito, e em `carinho.json` mudou so a entrada `dober`.
- Copia dos antigos em `ferramentas/_saida/antes_da_troca/` (com `lista.json` e `carinho.json`); tambem estao no commit 4273683. Nao apagar.
- ATENCAO: `passe.py` e `coreo.py` leem o modelo oficial. Rodar de novo por cima do ja trocado soma o efeito duas vezes. Para refazer um mon, voltar antes o original dele da copia. Refazer pelo `.py` do mon tambem apaga a fluidez: rodar `coreo.py` depois.
- Conferido: `ferramentas/_saida/confere_troca.py` (mesmos ossos, malhas, clipes e duracoes, menos o Dober) e os 364 abertos no visor. A Elyntros montaria so tem espera e andar, como antes.
- Peso: `python ferramentas/enxuga.py <saida>` tira os movimentos antigos que ficavam sem uso dentro do arquivo e os quadros que uma reta reproduz (209 para 160 MB, o mesmo de antes). Malha, cor e imagem identicas; maior desvio 0,4% da altura (`_saida/prova_leve.py`). Rodar sempre depois de `coreo.py`. As versoes cheias ficam em `_saida/coreo/`.
- No jogo (2026-12-30, sem commit): 114 modelos receberam os seis movimentos por `ferramentas/leva_ao_jogo.py`, que troca so esses clipes. Nunca copiar o .glb inteiro por cima: corrida, montado e carinho sao proprios do jogo. Conferido em combate, computador e 375 x 812.
- Ficaram com os movimentos do jogo, por terem corpo ou versao propria la: anubitie, barrancor, bastigarra, bicavela, boiote, dober, dobracula, dobrim, dobrinco, eonaxis, graofo, leapardx, orquisara, rebocare, riscatu, runalce, saltisco, semevento, torrim, tyranodilo.
- Pe patina no jogo: o andar toca num ritmo unico (2,6) para todos. O pe ja escorregava 87% do caminho e passou a 93%; piores Elyntros, Tramadraco e Azulume. Copia dos modelos antigos do jogo em `ferramentas/_saida/jogo_antes/` (nao apagar).
- Falta, so com o sim do dono: commit no projeto do jogo e acertar a passada no jogo.
