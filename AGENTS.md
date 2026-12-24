# Instruções para agentes

Personagens 3D cel shading para VTuber, geradas por código no Blender e exportadas em VRM. Leia [docs/GUIA_PARA_AGENTES.md](docs/GUIA_PARA_AGENTES.md) antes de alterar qualquer coisa.

## Regras

- Responda em português do Brasil.
- Edite os scripts, nunca o `.blend`: ele é regravado a cada geração.
- Depois de qualquer mudança: `bash render.sh cabelo` e, em seguida, `bash vtuber/tudo.sh`. Sem o primeiro, o VRM sai com a versão antiga.
- Mudou `pintar_roupa.py`? Rode `python pintar_roupa.py` antes.
- Olhe as imagens geradas. O validador confere a estrutura, não a aparência.
- Diga o que não foi testado. Até agora, nada foi aberto no Warudo.
- Mantenha a personagem abaixo de 100 mil triângulos.
- O desenho de frente manda; depois o perfil; por último o 45°.
- Só personagens originais e adultas, sem conteúdo sexual.
- O teste com câmera fica para o fim.
- O repositório é público: não envie logs, caminhos locais, e-mails ou chaves. Os `.blend` guardam o caminho de onde foram salvos: rode `python limpar_blend.py --gravar` antes de cada commit.
