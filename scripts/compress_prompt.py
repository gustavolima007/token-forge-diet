#!/usr/bin/env python3
"""Comprime prosa longa com o LLMLingua-2 (camada 2 do Token Forge Diet).

Uso:
    python3 scripts/compress_prompt.py entrada.txt [--rate 0.6] [--question "..."]

Requer o pacote oficial `llmlingua` (pip install llmlingua), projeto MIT da
Microsoft creditado em NOTICE.md. Sem o pacote, nada é alterado.
Nunca use em código, erros, diffs ou texto que precise ser exato.
"""

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", help="arquivo de texto em prosa para comprimir")
    parser.add_argument("--rate", type=float, default=0.6,
                        help="fração de tokens a manter (0.1 a 1.0, padrão 0.6)")
    parser.add_argument("--question", default="",
                        help="pergunta que a compressão deve preservar")
    args = parser.parse_args()

    if not 0.1 <= args.rate <= 1.0:
        parser.error("--rate deve ficar entre 0.1 e 1.0")

    texto = Path(args.arquivo).read_text(encoding="utf-8")

    try:
        from llmlingua import PromptCompressor
    except ImportError:
        print("Pacote 'llmlingua' não instalado; rode: pip install llmlingua",
              file=sys.stderr)
        return 1

    compressor = PromptCompressor(
        model_name="microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank",
        use_llmlingua2=True,
    )
    resultado = compressor.compress_prompt(
        texto,
        question=args.question,
        rate=args.rate,
        force_tokens=["\n", "?"],
    )
    print(resultado["compressed_prompt"])
    print(
        f"# tokens: {resultado.get('origin_tokens')} -> "
        f"{resultado.get('compressed_tokens')} "
        f"(taxa {resultado.get('rate')})",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
