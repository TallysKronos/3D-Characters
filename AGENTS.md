# Instruções para agentes

Personagens 3D cel shading para VTuber, geradas por código no Blender e exportadas em VRM. Leia [docs/GUIA_PARA_AGENTES.md](docs/GUIA_PARA_AGENTES.md) antes de alterar qualquer coisa.

## Regras

- Responda em português do Brasil.
- Edite os scripts, nunca o `.blend`: ele é regravado a cada geração.
- Depois de qualquer mudança: `bash render.sh cabelo` e, em seguida, `bash vtuber/tudo.sh`. Sem o primeiro, o VRM sai com a versão antiga.
- Há duas personagens com scripts em comum. Para o Kael, ponha `PERSONAGEM=kael` antes dos dois comandos. Mudou `cabeca_v6.py`, `corpo_b.py` ou algo em `vtuber/`? Gere e confira as duas.
- Não rode mais de 3 Blenders ao mesmo tempo: a memória acaba e tudo trava.
- `vtuber/forma.json` e `kael/forma.json` guardam as escolhas feitas no editor (`Editor.bat` e `Editor_Kael.bat`). Não troque esses valores sem a pessoa dona do projeto pedir.
- Mudou `pintar_roupa.py`? Rode `python pintar_roupa.py` antes.
- Olhe as imagens geradas. O validador confere a estrutura, não a aparência.
- **Foco atual: só o 3D.** Não proponha nem inicie o teste no Warudo; ele só entra quando a pessoa dona do projeto pedir.
- Diga o que não foi testado. Até agora, nada foi aberto no Warudo.
- Mantenha a personagem abaixo de 100 mil triângulos.
- O desenho de frente manda; depois o perfil; por último o 45°.
- Só personagens originais. São adultas, com uma exceção decidida pela pessoa dona do projeto: o Kael tem 13 anos. Nenhum conteúdo sexual, para ninguém.
- O teste com câmera fica para o fim.
- O repositório é público: não envie logs, caminhos locais, e-mails ou chaves. Os `.blend` guardam o caminho de onde foram salvos: rode `python limpar_blend.py --gravar` antes de cada commit.
