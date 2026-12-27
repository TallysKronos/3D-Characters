# Traje espacial dos tamers

Traje único para as viagens a outros planetas: capacete, macacão, arnês, luvas, botas e mochila são **uma peça só** e não se misturam com as armaduras. Serve nos três tamers de uniforme. Pranchas em `refs/`.

## Arquivos

- `saida/<tamer>_vestido.glb`: tamer já com o traje e os 34 clipes. É o jeito mais simples de usar.
- `saida/<tamer>_traje.glb`: só o traje, no esqueleto do tamer e sem clipes. Ligue ao esqueleto e esconda as malhas de `extras.esconde` (todo o uniforme e o cabelo; fica só `Rosto`). Os nomes das malhas são os de `../armaduras/saida/base/<tamer>.glb`.
- `traje.py`: o modelo. `previa.py`: imagem rápida sem Blender. `exporta.py`: gera os dois arquivos. `mede_vidro.py`: diz em quais clipes a mão entra no capacete.

        python previa.py feminino saida.png 0,45,90,180
        python exporta.py feminino

## Vidro

`Traje_vidro` tem dois materiais transparentes, de um lado só (`alphaMode: BLEND`, sem `doubleSided`): `vidro_fundo_sem_contorno` é o azul que aparece atrás da cabeça, e `vidro_sem_contorno` é a camada quase invisível da frente, com o brilho. Desenhe depois do resto e sem a casca de contorno, senão o capacete fica preto.

O cabelo de cada tamer vem junto (`Traje_cabelo`), acomodado dentro do capacete e preso à cabeça.

## Limites conhecidos

- Nos quatro clipes de foto a mão entra cerca de 5 cm no vidro, porque o movimento leva a câmera ao olho. Também acontece por instantes em `rolar` e, no robusto, em `captura`.
- Com a coxa muito erguida (montado, pulo), a parte da frente da correia some na dobra do quadril.
- O gancho que prende o arnês à montaria (terceiro quadro da prancha) não foi feito.
- Não testado no jogo, nem com acessórios.
