**English** · [Português (Brasil)](README.pt-BR.md)

<p align="center">
  <img src="assets/cover.webp" alt="Token Forge Diet cover: a blacksmith forging tokens on an anvil, with the words Token Forge Diet" width="420">
</p>

# Token Forge Diet

> “Forge fewer tokens, deliver the same result.”
> — quote created by **Gustavo Lima**

**Version 2.5.0** · Author: **Gustavo Lima** ([@gustavolima007](https://github.com/gustavolima007)) · MIT License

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

That is all you need. **snip and LLMLingua below are optional integrations** — the skill also works with manual filtering and summarising. An agent must never install, download, or enable either of them (including any hook) without your explicit approval.

### 2. Optional integration: snip (terminal layer)

Checked version: **snip v0.27.0** (verified on 2027-01-02). The Codex integration requires Codex CLI 0.131.0 or newer.

```bash
brew install edouard-claude/tap/snip   # macOS/Linux with Homebrew
snip --version                         # confirm the installed version
```

Without Homebrew, download the binary for your platform from the [snip releases](https://github.com/edouard-claude/snip/releases), pinned to the version above. If the release publishes a checksum file, download it too and verify the binary before running it (for example `shasum -a 256 <file>` on macOS or `sha256sum <file>` on Linux, compared against the published checksum). Do not run a downloaded binary whose origin or checksum you could not verify.

> **Warning — this changes your Codex configuration.** Enabling the integration installs a `PreToolUse` hook, so snip filters command output before it reaches the agent:
>
> ```bash
> snip init --agent codex                # enables the PreToolUse hook in Codex
> ```
>
> Only run it if you want that hook active. To disable it and remove the hook from your configuration:
>
> ```bash
> snip init --agent codex --uninstall
> ```

### 3. Optional integration: LLMLingua (prompt layer)

Install the pinned version in a virtual environment, so it does not mix with your system Python:

```bash
python3 -m venv .venv-token-forge
.venv-token-forge/bin/pip install 'llmlingua==0.2.2'
```

Then run the script from inside the folder that contains your text file:

```bash
.venv-token-forge/bin/python ~/.agents/skills/token-forge-diet/scripts/compress_prompt.py input.txt --rate 0.6 --question "what the compression must preserve"
# or via stdin:
cat input.txt | .venv-token-forge/bin/python ~/.agents/skills/token-forge-diet/scripts/compress_prompt.py - --rate 0.6
```

The script uses the model `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank` at a pinned revision, downloaded by the `llmlingua` package on first use. Without the `llmlingua` package, the script only prints a warning and changes nothing.

**Input guard:** the script only accepts `.txt`/`.md` files inside the current folder (or text via stdin), up to 1,000,000 bytes. It refuses paths outside the current folder, symlinks, sensitive names/paths (`.env`, `.ssh`, credentials, keys, etc.), and other extensions — before reading any content. Never point it at secrets or sensitive files.

## Usage checklist

- [ ] Skill installed in `~/.agents/skills/token-forge-diet` and visible in `/skills`
- [ ] Optional: snip installed (`snip --version`) and, only if you approved it, the Codex hook enabled (`snip init --agent codex`)
- [ ] Test session run with `$token-forge-diet`
- [ ] Numbers checked: before/after tokens and cost noted from your own session
- [ ] Filtered output reviewed: errors, counters, and reproduction command preserved
- [ ] Nothing exact was compressed (code to be edited, errors, numbers, URLs, identifiers, secrets)
- [ ] Optional: LLMLingua installed (`llmlingua==0.2.2`, in a venv) and `scripts/compress_prompt.py` tested on a long text

## Golden rule

Never compress what must stay exact: code that will be edited, error messages, numbers, URLs, identifiers, masked secrets, and the user's current instruction stay intact. If compression could change the meaning, do not compress — or show the original.

The full decision flow, safety limits, and before/after measurement are in [`SKILL.md`](SKILL.md). Security reports: see [`SECURITY.md`](SECURITY.md).

## Versions and authors

| Project | Version | Author(s) | Role here |
| --- | --- | --- | --- |
| **Token Forge Diet** | **2.5.0** | Gustavo Lima | This skill: rules, flow, and its own script |
| [snip](https://github.com/edouard-claude/snip) | v0.27.0 | Edouard Claude and contributors | Optional integration for layer 1 (terminal-output filter) |
| [LLMLingua](https://github.com/microsoft/LLMLingua) | v0.2.2 | Microsoft (Huiqiang Jiang and co-authors) | Optional integration for layer 2 (prompt compression) |

The snip and LLMLingua versions are the latest releases checked on 2027-01-02. Neither is vendored by this repository: install them from the official projects, pinned as shown above, and check the installed version with `snip --version` and `pip show llmlingua`.

## Credits and license

A project by Gustavo Lima, under the MIT License (see [`LICENSE`](LICENSE)).

Credits to the projects that inspired the two layers, both MIT — full notices in [`NOTICE.md`](NOTICE.md):

- **snip** — Copyright (c) 2026 snip contributors — https://github.com/edouard-claude/snip
- **LLMLingua** — Copyright (c) Microsoft Corporation — https://github.com/microsoft/LLMLingua

This repository does not redistribute code from those projects; it only references them and combines their ideas into its own skill.
