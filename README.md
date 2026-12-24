# 3D Characters

Personagens originais em 3D com cel shading, feitas para uso como VTubers. A malha é gerada por código no Blender a partir de desenhos de referência e exportada em VRM 0.x.

![Conceito ao lado do modelo 3D](v6_personagem.png)

## Personagem B, "moletom"

- Arquivo pronto: [vtuber/personagem_b.vrm](vtuber/personagem_b.vrm)
- 83 mil triângulos, 52 expressões do ARKit, dedos e física no cabelo, no capuz e nos cordões
- Conferida no Blender; **ainda não testada no Warudo**

![Poses de teste](vtuber/prova_poses.png)

## Gerar de novo

Requer Blender 5.1, Python com `numpy` e `Pillow`, e Git Bash no Windows. Se o Blender não estiver na pasta padrão, defina a variável `BLENDER`.

```bash
python pintar_roupa.py
bash render.sh cabelo
bash vtuber/tudo.sh
```

## Documentação

- [Guia técnico para agentes](docs/GUIA_PARA_AGENTES.md): o que foi feito, como e o que falta
- [Regras para agentes](AGENTS.md)
- [Fluxo de produção](vtuber/FLUXO.md): etapas, critérios e fases
