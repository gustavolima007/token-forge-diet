# Token Forge Diet

Skill de economia de tokens que junta duas camadas complementares, sem copiar o código de nenhuma delas:

1. **Saída de terminal enxuta** — inspirada no [snip](https://github.com/edouard-claude/snip): filtrar deterministicamente a saída de comandos (testes, `git`, builds, logs) antes de ela entrar no contexto, preservando erros, contadores e o comando de reprodução.
2. **Prompt enxuto** — inspirada no [LLMLingua](https://github.com/microsoft/LLMLingua): comprimir texto longo e redundante (documentos, histórico, contexto de RAG) com um modelo pequeno, preservando instrução, pergunta e trechos críticos.

## Como usar

- Leia [`SKILL.md`](SKILL.md): é a skill em si, com o fluxo de decisão, os limites de segurança e a medição antes/depois.
- Opcional: [`scripts/compress_prompt.py`](scripts/compress_prompt.py) comprime um arquivo de texto com o LLMLingua-2, se o pacote `llmlingua` estiver instalado; sem ele, o script apenas avisa e não altera nada.
- Para a camada de terminal, instale o snip a partir do repositório oficial acima e siga a documentação dele.

## Regra de ouro

Nunca comprimir o que precisa ser exato: código que será editado, mensagens de erro, números, URLs, identificadores, segredos mascarados e a instrução atual do usuário ficam intactos. Se a compressão puder mudar o sentido, não comprima — ou mostre o original.

## Créditos e licença

Projeto de Gustavo Lima, sob licença MIT (veja [`LICENSE`](LICENSE)).

Créditos aos projetos que inspiraram as duas camadas, ambos MIT — avisos completos em [`NOTICE.md`](NOTICE.md):

- **snip** — Copyright (c) 2026 snip contributors — https://github.com/edouard-claude/snip
- **LLMLingua** — Copyright (c) Microsoft Corporation — https://github.com/microsoft/LLMLingua

Este repositório não redistribui código desses projetos; ele apenas os referencia e combina as ideias em uma skill própria.
