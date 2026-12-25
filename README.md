# 3D Characters

Personagens originais em 3D com cel shading, feitas para uso como VTubers. A malha é gerada por código no Blender a partir de desenhos de referência e exportada em VRM 0.x.

![Conceito ao lado do modelo 3D](v6_personagem.png)

## Personagem B, "moletom"

- Arquivo pronto: [vtuber/personagem_b.vrm](vtuber/personagem_b.vrm)
- 82 mil triângulos, 52 expressões do ARKit, dedos e física no cabelo, no capuz e nos cordões
- Conferida no Blender; **ainda não testada no Warudo** (o foco atual é o 3D)

![Poses de teste](vtuber/prova_poses.png)

## Kael

Versão masculina, com o mesmo esqueleto, as mesmas 52 expressões e os mesmos sliders.

![Kael em três poses](kael/personagem.png)

- Arquivo pronto: [kael/kael.vrm](kael/kael.vrm)
- 72 mil triângulos, 52 expressões do ARKit, dedos e física no cabelo e nas fitas da jaqueta
- Conferido só no Blender

## Bento

Amigo do Kael, da mesma idade (13 anos), gordo e de cabelo cacheado. O nome é provisório.

![Bento em três poses](bento/personagem.png)

- Arquivo pronto: [bento/bento.vrm](bento/bento.vrm)
- Editor: `Editor_Bento.bat`
- Para gerar: `python bento/medir_rosto.py`, `python bento/pintar_roupa.py`, `PERSONAGEM=bento bash render.sh cabelo` e `PERSONAGEM=bento bash vtuber/tudo.sh`

## Cabelos

30 cabelos que servem na Kaela, no Kael e no Bento. Cada um se ajusta à cabeça e usa as cores da personagem.

![Cabelos na Kaela](cabelos/catalogo_b.png)

- Também: [no Kael](cabelos/catalogo_kael.png) e [no Bento](cabelos/catalogo_bento.png)
- Para gerar o VRM com um deles: `bash cabelos/gerar.sh "b kael bento" mullet,tranca`

## Editor

No Windows, dê dois cliques em `Editor.bat`. Ele abre uma página com a personagem em 3D e sliders de peso, bochecha, queixo, nariz, boca, olhos e corpo. **Salvar no VRM** grava os valores em `vtuber/forma.json` e atualiza `vtuber/personagem_b.vrm`. Para o Kael, use `Editor_Kael.bat`. Em outros sistemas: `python vtuber/editor.py` ou `python vtuber/editor.py kael`.

Na primeira vez ele gera o modelo base com o Blender; depois, só precisa do Python com `numpy`.

## Gerar de novo

Requer Blender 5.3 ou 5.1, Python com `numpy` e `Pillow`, e Git Bash no Windows. Se o Blender não estiver na pasta padrão, defina a variável `BLENDER`.

```bash
python pintar_roupa.py
bash render.sh cabelo
bash vtuber/tudo.sh
```

Para o Kael:

```bash
python kael/medir_rosto.py
python kael/pintar_roupa.py
PERSONAGEM=kael bash render.sh cabelo
PERSONAGEM=kael bash vtuber/tudo.sh
```

## Documentação

- [Guia técnico para agentes](docs/GUIA_PARA_AGENTES.md): o que foi feito, como e o que falta
- [Regras para agentes](AGENTS.md)
- [Fluxo de produção](vtuber/FLUXO.md): etapas, critérios e fases
