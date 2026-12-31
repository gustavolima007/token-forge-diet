[English](README.md) · **Português (Brasil)**

<p align="center">
  <img src="assets/cover.webp" alt="Capa do Token Forge Diet: um ferreiro forjando tokens em uma bigorna, com a inscrição Token Forge Diet" width="420">
</p>

# Token Forge Diet

> “Forjar menos tokens, entregar o mesmo resultado.”
> — frase criada por **Gustavo Lima**

**Versão 2.4.1** · Autor: **Gustavo Lima** ([@gustavolima007](https://github.com/gustavolima007)) · Licença MIT

Skill de economia de tokens para agentes de código. Ela junta duas camadas complementares, sem copiar nem redistribuir o código de nenhuma delas:

| Camada | O que enxuga | Como |
| --- | --- | --- |
| **1. Saída de terminal** | Testes, `git`, builds e logs verbosos | Filtro determinístico, inspirado no [snip](https://github.com/edouard-claude/snip), antes de a saída entrar no contexto — preservando erros, contadores e o comando de reprodução |
| **2. Prompt e contexto** | Documentos longos, histórico e contexto de RAG redundantes | Compressão com modelo pequeno, inspirada no [LLMLingua](https://github.com/microsoft/LLMLingua), preservando instrução, pergunta e trechos críticos |

## Resultado registrado

Em uma sessão de teste registrada pelo autor, o consumo caiu de **47 mil para 18 mil tokens (−62%)**, e o custo estimado da sessão, de **US$ 5,12 para US$ 1,98**.

É um exemplo, não uma garantia: a economia real depende dos comandos, do tamanho do contexto e do modelo. Meça sempre o antes/depois na sua própria sessão (veja o checklist abaixo). Para a camada de terminal, o projeto snip anuncia redução de 60–90% na saída de comandos, também conforme o comando.

### Custo por resposta certa

Além do custo total, registre o **custo por resposta certa**:

```text
custo por resposta certa = custo total ÷ número de respostas certas
```

Exemplo ilustrativo: uma sessão que custou US$ 2,00 e entregou 10 respostas certas custou US$ 0,20 por resposta certa (2,00 ÷ 10). Compare antes/depois usando as mesmas tarefas e o mesmo critério de acerto. Se não houver nenhuma resposta certa, a métrica fica indefinida: registre o custo total e 0 acertos, sem dividir por zero.

## Instalação no Codex

### 1. Instale a skill

Clone este repositório para a pasta de skills do usuário do Codex (`~/.agents/skills`):

```bash
git clone https://github.com/gustavolima007/token-forge-diet.git ~/.agents/skills/token-forge-diet
```

Alternativa: peça ao instalador de skills do próprio Codex para baixar a skill deste repositório:

```text
$skill-installer instale a skill do repositório https://github.com/gustavolima007/token-forge-diet
```

Depois, invoque a skill explicitamente com `$token-forge-diet` (ou escolha em `/skills`). Se ela não aparecer, reinicie o Codex.

### 2. Instale e ative o snip (camada de terminal)

```bash
brew install edouard-claude/tap/snip   # macOS/Linux com Homebrew
snip init --agent codex                # ativa o hook PreToolUse no Codex
```

Sem Homebrew, baixe o binário da sua plataforma nas [releases do snip](https://github.com/edouard-claude/snip/releases). A integração com o Codex requer o Codex CLI 0.131.0 ou mais novo. Para desativar: `snip init --agent codex --uninstall`.

### 3. Opcional: LLMLingua (camada de prompt)

```bash
pip install llmlingua
python3 ~/.agents/skills/token-forge-diet/scripts/compress_prompt.py entrada.txt --rate 0.6 --question "o que a compressão deve preservar"
```

Sem o pacote `llmlingua`, o script apenas avisa e não altera nada.

## Checklist de uso

- [ ] Skill instalada em `~/.agents/skills/token-forge-diet` e visível em `/skills`
- [ ] snip instalado (`snip --version`) e hook do Codex ativado (`snip init --agent codex`)
- [ ] Sessão de teste rodada com `$token-forge-diet`
- [ ] Números conferidos: tokens e custo antes/depois anotados da própria sessão
- [ ] Saída filtrada revisada: erros, contadores e comando de reprodução preservados
- [ ] Nada exato foi comprimido (código a editar, erros, números, URLs, identificadores, segredos)
- [ ] Opcional: LLMLingua instalado e `scripts/compress_prompt.py` testado em um texto longo

## Regra de ouro

Nunca comprimir o que precisa ser exato: código que será editado, mensagens de erro, números, URLs, identificadores, segredos mascarados e a instrução atual do usuário ficam intactos. Se a compressão puder mudar o sentido, não comprima — ou mostre o original.

O fluxo completo de decisão, os limites de segurança e a medição antes/depois estão em [`SKILL.md`](SKILL.md).

## Versões e autores

| Projeto | Versão | Autor(es) | Papel aqui |
| --- | --- | --- | --- |
| **Token Forge Diet** | **2.4.1** | Gustavo Lima | Esta skill: regras, fluxo e script próprio |
| [snip](https://github.com/edouard-claude/snip) | v0.27.0 | Edouard Claude e contribuidores | Inspiração da camada 1 (filtro de saída de terminal) |
| [LLMLingua](https://github.com/microsoft/LLMLingua) | v0.2.2 | Microsoft (Huiqiang Jiang e coautores) | Inspiração da camada 2 (compressão de prompt) |

As versões do snip e do LLMLingua são as releases mais recentes consultadas em 31/12/2026. Nenhum dos dois é vendorizado ou fixado por este repositório: instale-os a partir dos projetos oficiais e confira a versão instalada com `snip --version` e `pip show llmlingua`.

## Créditos e licença

Projeto de Gustavo Lima, sob licença MIT (veja [`LICENSE`](LICENSE)).

Créditos aos projetos que inspiraram as duas camadas, ambos MIT — avisos completos em [`NOTICE.md`](NOTICE.md):

- **snip** — Copyright (c) 2026 snip contributors — https://github.com/edouard-claude/snip
- **LLMLingua** — Copyright (c) Microsoft Corporation — https://github.com/microsoft/LLMLingua

Este repositório não redistribui código desses projetos; ele apenas os referencia e combina as ideias em uma skill própria.
