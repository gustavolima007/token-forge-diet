# Security Policy

## Supported versions

Only the latest release of Token Forge Diet receives security fixes.
Please update before reporting an issue that may already be fixed.

## Reporting a vulnerability

Please report security problems privately, so a fix can ship before the
details are public:

1. Preferred: use GitHub's private vulnerability reporting on this
   repository (**Security → Report a vulnerability**), if available.
2. Otherwise, contact the maintainer through the GitHub profile
   [@gustavolima007](https://github.com/gustavolima007) and ask for a
   private channel before sending details.

Do **not** open a public issue with exploit details, and never include
real secrets, tokens, credentials, or private file contents in a report.
A minimal reproduction with fake/example data is enough.

## Scope

In scope:

- `scripts/compress_prompt.py` — the input guard (allowed paths,
  extensions, symlinks, sensitive names, size limit).
- `SKILL.md` — instructions that could lead an agent to install, download,
  or enable external tools/hooks without the user's explicit approval, or
  to compress secrets/sensitive files.
- Documentation in this repository that instructs unsafe installation
  (unpinned versions, unverified binary downloads, undisclosed hooks).

Out of scope (report to the respective projects instead):

- snip — https://github.com/edouard-claude/snip
- LLMLingua — https://github.com/microsoft/LLMLingua

Both are optional external integrations, credited in `NOTICE.md`; this
repository does not redistribute their code.

## What to expect

Reports are reviewed by the maintainer. Confirmed issues get a fix in a
new version, with the change described in the release/commit notes.
