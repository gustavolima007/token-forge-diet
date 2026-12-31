**English** · [Português (Brasil)](README.pt-BR.md)

<p align="center">
  <img src="assets/cover.webp" alt="Token Forge Diet cover: a blacksmith forging tokens on an anvil, with the words Token Forge Diet" width="420">
</p>

# Token Forge Diet

> “Forge fewer tokens, deliver the same result.”
> — quote created by **Gustavo Lima**

**Version 2.4.1** · Author: **Gustavo Lima** ([@gustavolima007](https://github.com/gustavolima007)) · MIT License

A token-saving skill for coding agents. It combines two complementary layers, without copying or redistributing either project's code:

| Layer | What it trims | How |
| --- | --- | --- |
| **1. Terminal output** | Tests, `git`, builds, and verbose logs | A deterministic filter, inspired by [snip](https://github.com/edouard-claude/snip), applied before the output enters the context — preserving errors, counters, and the reproduction command |
| **2. Prompt and context** | Long documents, history, and redundant RAG context | Small-model compression, inspired by [LLMLingua](https://github.com/microsoft/LLMLingua), preserving the instruction, the question, and critical passages |

## Recorded result

In a test session recorded by the author, usage fell from **47,000 to 18,000 tokens (−62%)**, and the estimated session cost fell from **US$5.12 to US$1.98**.

This is an example, not a guarantee: actual savings depend on the commands, the context size, and the model. Always measure before/after in your own session (see the checklist below). For the terminal layer, the snip project reports a 60–90% reduction in command output, also depending on the command.

### Cost per correct answer

In addition to the total cost, record the **cost per correct answer**:

```text
cost per correct answer = total cost ÷ number of correct answers
```

Illustrative example: a session that cost US$2.00 and delivered 10 correct answers cost US$0.20 per correct answer (2.00 ÷ 10). Compare before/after using the same tasks and the same correctness criteria. If there are no correct answers, the metric is undefined: record the total cost and 0 correct answers, without dividing by zero.

## Installing in Codex

### 1. Install the skill

Clone this repository into the Codex user skills folder (`~/.agents/skills`):

```bash
git clone https://github.com/gustavolima007/token-forge-diet.git ~/.agents/skills/token-forge-diet
```

Alternative: ask Codex's own skill installer to download the skill from this repository:

```text
$skill-installer install the skill from the repository https://github.com/gustavolima007/token-forge-diet
```

Then invoke the skill explicitly with `$token-forge-diet` (or pick it in `/skills`). If it does not show up, restart Codex.

### 2. Install and enable snip (terminal layer)

```bash
brew install edouard-claude/tap/snip   # macOS/Linux with Homebrew
snip init --agent codex                # enables the PreToolUse hook in Codex
```

Without Homebrew, download the binary for your platform from the [snip releases](https://github.com/edouard-claude/snip/releases). The Codex integration requires Codex CLI 0.131.0 or newer. To disable it: `snip init --agent codex --uninstall`.

### 3. Optional: LLMLingua (prompt layer)

```bash
pip install llmlingua
python3 ~/.agents/skills/token-forge-diet/scripts/compress_prompt.py input.txt --rate 0.6 --question "what the compression must preserve"
```

Without the `llmlingua` package, the script only prints a warning and changes nothing.

## Usage checklist

- [ ] Skill installed in `~/.agents/skills/token-forge-diet` and visible in `/skills`
- [ ] snip installed (`snip --version`) and the Codex hook enabled (`snip init --agent codex`)
- [ ] Test session run with `$token-forge-diet`
- [ ] Numbers checked: before/after tokens and cost noted from your own session
- [ ] Filtered output reviewed: errors, counters, and reproduction command preserved
- [ ] Nothing exact was compressed (code to be edited, errors, numbers, URLs, identifiers, secrets)
- [ ] Optional: LLMLingua installed and `scripts/compress_prompt.py` tested on a long text

## Golden rule

Never compress what must stay exact: code that will be edited, error messages, numbers, URLs, identifiers, masked secrets, and the user's current instruction stay intact. If compression could change the meaning, do not compress — or show the original.

The full decision flow, safety limits, and before/after measurement are in [`SKILL.md`](SKILL.md).

## Versions and authors

| Project | Version | Author(s) | Role here |
| --- | --- | --- | --- |
| **Token Forge Diet** | **2.4.1** | Gustavo Lima | This skill: rules, flow, and its own script |
| [snip](https://github.com/edouard-claude/snip) | v0.27.0 | Edouard Claude and contributors | Inspiration for layer 1 (terminal-output filter) |
| [LLMLingua](https://github.com/microsoft/LLMLingua) | v0.2.2 | Microsoft (Huiqiang Jiang and co-authors) | Inspiration for layer 2 (prompt compression) |

The snip and LLMLingua versions are the latest releases checked on 2026-12-31. Neither is vendored or pinned by this repository: install them from the official projects and check the installed version with `snip --version` and `pip show llmlingua`.

## Credits and license

A project by Gustavo Lima, under the MIT License (see [`LICENSE`](LICENSE)).

Credits to the projects that inspired the two layers, both MIT — full notices in [`NOTICE.md`](NOTICE.md):

- **snip** — Copyright (c) 2026 snip contributors — https://github.com/edouard-claude/snip
- **LLMLingua** — Copyright (c) Microsoft Corporation — https://github.com/microsoft/LLMLingua

This repository does not redistribute code from those projects; it only references them and combines their ideas into its own skill.
