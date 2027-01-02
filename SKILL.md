---
name: token-forge-diet
description: Economiza tokens juntando filtragem determinística da saída de terminal (ideia do snip) com compressão semântica de prompts longos (ideia do LLMLingua). Use quando saídas de comandos, logs, documentos ou histórico estiverem inchando o contexto, e preserve sempre o que precisa ser exato.
license: MIT
---

# Token Forge Diet

Duas camadas, nesta ordem: primeiro corte o ruído óbvio sem modelo nenhum; só depois, se ainda sobrar texto longo e redundante, comprima o sentido.

## Segurança e aprovação (vale antes de tudo)

- **Nunca instale, baixe ou ative hook ou ferramenta externa sem aprovação explícita do usuário.** Isso inclui instalar o snip, rodar `snip init` (que ativa o hook `PreToolUse` e altera a configuração do agente), baixar binário de release e instalar pacote Python. Sem aprovação, trabalhe só com o que já estiver instalado — ou filtre/resuma manualmente.
- **Nunca comprima segredo ou arquivo sensível**: `.env`, chaves, credenciais, tokens, senhas, arquivos em `.ssh`/`.aws`/`.gnupg` e qualquer texto com segredo, mesmo mascarado. Se o texto tiver segredo misturado, pare e avise o usuário em vez de comprimir.
- O script `scripts/compress_prompt.py` já recusa caminho fora da pasta atual, link simbólico, nome sensível, extensão diferente de `.txt`/`.md` e arquivo acima do limite. Não contorne essa trava copiando o conteúdo para outro arquivo.
- Integrações externas são **opcionais**: a skill funciona sem snip e sem LLMLingua, com filtragem e resumo manuais.

## Camada 1 — Terminal enxuto (snip)

Para saída de comandos (`git`, testes, build, lint, logs, listagens):

1. Rode o comando uma vez e guarde o original fora do contexto; traga só o resumo filtrado.
2. Preserve: código de saída, primeira e última ocorrência de cada erro, arquivo:linha, contadores (passou/falhou), e o comando exato para reproduzir.
3. Corte: barras de progresso, linhas repetidas idênticas (conte-as: `×N`), caminhos absolutos repetidos, ruído de instalação e sucesso verboso.
4. Se houver ferramenta de filtragem instalada (ex.: o snip, do repositório oficial creditado no `NOTICE.md`), prefira-a a filtrar na mão; confira com `snip gain` ou equivalente quanto foi economizado.
5. Falhou algo importante? Mostre o trecho original do erro, sem compressão semântica.

## Camada 2 — Prompt enxuto (LLMLingua)

Para texto longo em prosa (documentos, contexto de RAG, histórico, instruções repetidas):

1. Separe o intocável: instrução atual, pergunta, restrições, números, datas, nomes, URLs, identificadores e trechos entre aspas ou código.
2. Comprima só o restante, com meta modesta primeiro (ex.: manter 50–70% dos tokens); aperte mais apenas se a resposta continuar correta.
3. Com o pacote `llmlingua` instalado, use `scripts/compress_prompt.py` (LLMLingua-2) ou a API oficial do projeto creditado no `NOTICE.md`. Sem o pacote, resuma manualmente mantendo os fatos e as citações.
4. Nunca comprima: código que será editado ou executado, mensagens de erro, diffs, contratos, valores monetários e qualquer texto cuja redação exata importe.

## Fluxo de decisão

- Saída de terminal? → Camada 1. Não passe pelo compressor semântico.
- Prosa longa e redundante? → Camada 2, com o intocável separado.
- Curto ou exato? → Não comprima. Economia que muda o sentido é prejuízo.
- Mistura? → Camada 1 primeiro; o que restar em prosa pode ir à Camada 2.

## Medição e retorno

- Anote tokens (ou caracteres) antes e depois, e a taxa mantida.
- Se a resposta ficar vaga ou errar um fato do original, volte um nível: taxa maior, depois original.
- Relate a economia em uma linha, sem despejar o texto cortado de volta no contexto.

### Custo por resposta certa

Ao medir, calcule também o **custo por resposta certa**:

```text
custo por resposta certa = custo total ÷ número de respostas certas
```

- Custo total: todo o custo da sessão ou do conjunto de tarefas avaliado.
- Respostas certas: só as que passaram no critério de acerto definido para a avaliação.
- Exemplo ilustrativo: US$ 2,00 ÷ 10 respostas certas = US$ 0,20 por resposta certa.
- Compare antes/depois com as mesmas tarefas e o mesmo critério: economizar tokens derrubando os acertos pode piorar esta métrica.
- Com 0 respostas certas, a métrica fica indefinida: registre o custo total e 0 acertos, sem dividir por zero e sem reportá-la como zero.

## Créditos

Ideias combinadas a partir de dois projetos MIT, sem redistribuir o código deles — avisos completos em `NOTICE.md`:

- snip — Copyright (c) 2026 snip contributors — https://github.com/edouard-claude/snip
- LLMLingua — Copyright (c) Microsoft Corporation — https://github.com/microsoft/LLMLingua
