#!/usr/bin/env python3
"""Comprime prosa longa com o LLMLingua-2 (camada 2 do Token Forge Diet).

Uso:
    python3 scripts/compress_prompt.py entrada.txt [--rate 0.6] [--question "..."]
    cat entrada.txt | python3 scripts/compress_prompt.py - [--rate 0.6]

Trava de entrada (segurança):
    - Só aceita arquivo `.txt` ou `.md` dentro da pasta atual (incluindo
      subpastas dela), ou texto via entrada padrão (`-` ou sem arquivo).
    - Recusa caminho fora da pasta atual, link simbólico (para fora ou para
      dentro), nome/caminho sensível (`.env`, `.ssh`, credenciais, chaves
      etc.) e arquivo acima do limite de tamanho — tudo isso antes de ler
      o conteúdo.
    - Nunca use em código, erros, diffs, segredos ou texto que precise ser
      exato.

Requer o pacote oficial `llmlingua==0.2.2` (projeto MIT da Microsoft,
creditado em NOTICE.md), instalado pelo usuário em ambiente virtual.
Sem o pacote, nada é alterado e o script apenas avisa.
"""

import argparse
import re
import sys
from pathlib import Path

# Limite de entrada: prosa longa cabe folgado; arquivo gigante não é prompt.
MAX_BYTES = 1_000_000
EXTENSOES_PERMITIDAS = {".txt", ".md"}

MODELO = "microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank"
# Revisão fixada do modelo (conferida em 2027-01-02). Não trocar por "main".
MODELO_REVISAO = "5f0c82792b7ea14c6484e015b6a072009496b7f2"

# Pastas que nunca devem ser lidas, mesmo com extensão permitida.
PASTAS_SENSIVEIS = {
    ".ssh", ".aws", ".gnupg", ".git", ".env", ".kube", ".docker",
    ".config", "credentials", "secrets",
}
# Trechos de nome que indicam segredo/credencial.
PADRAO_NOME_SENSIVEL = re.compile(
    r"(secret|credential|password|passwd|private[_-]?key|api[_-]?key|"
    r"access[_-]?token|auth[_-]?token|id_rsa|id_ed25519|\.env($|\.)|"
    r"\.pem$|\.key$|\.p12$|\.pfx$)",
    re.IGNORECASE,
)


class EntradaRecusada(Exception):
    """Entrada recusada pela trava de segurança, antes de qualquer leitura."""


def _nome_sensivel(partes) -> bool:
    for parte in partes:
        minuscula = parte.lower()
        if minuscula in PASTAS_SENSIVEIS or minuscula.startswith(".env"):
            return True
        if PADRAO_NOME_SENSIVEL.search(parte):
            return True
    return False


def ler_arquivo_seguro(caminho_bruto: str) -> str:
    """Valida o caminho e só então lê. Recusa antes de abrir o conteúdo."""
    base = Path.cwd().resolve()
    bruto = Path(caminho_bruto)

    if bruto.suffix.lower() not in EXTENSOES_PERMITIDAS:
        raise EntradaRecusada(
            f"extensão não permitida: só .txt ou .md ({bruto.name!r})"
        )
    if _nome_sensivel(bruto.parts):
        raise EntradaRecusada(
            f"nome/caminho sensível recusado: {caminho_bruto!r}"
        )

    # Caminho final resolvido precisa ficar dentro da pasta atual.
    # Isso também barra link simbólico apontando para fora.
    alvo = (base / bruto).resolve() if not bruto.is_absolute() else bruto.resolve()
    if alvo != base and base not in alvo.parents:
        raise EntradaRecusada(
            "caminho fora da pasta atual recusado; "
            "rode o script de dentro da pasta do arquivo ou use stdin (-)"
        )
    if _nome_sensivel(alvo.relative_to(base).parts):
        raise EntradaRecusada(
            f"nome/caminho sensível recusado: {caminho_bruto!r}"
        )

    # Nenhum link simbólico no caminho informado, nem para dentro.
    if ".." in bruto.parts:
        raise EntradaRecusada(
            "caminho com '..' recusado; informe o arquivo a partir da "
            "pasta atual ou use stdin (-)"
        )
    candidato = bruto if bruto.is_absolute() else base / bruto
    try:
        partes_originais = candidato.relative_to(base).parts
    except ValueError:
        partes_originais = ()
    atual = base
    for parte in partes_originais:
        if parte in ("", "."):
            continue
        atual = atual / parte
        if atual.is_symlink():
            raise EntradaRecusada(
                f"link simbólico recusado: {caminho_bruto!r}"
            )

    if not alvo.is_file():
        raise EntradaRecusada(f"arquivo não encontrado: {caminho_bruto!r}")
    tamanho = alvo.stat().st_size
    if tamanho > MAX_BYTES:
        raise EntradaRecusada(
            f"arquivo acima do limite de {MAX_BYTES} bytes ({tamanho} bytes)"
        )

    dados = alvo.read_bytes()
    if len(dados) > MAX_BYTES:  # arquivo cresceu entre a checagem e a leitura
        raise EntradaRecusada(
            f"arquivo acima do limite de {MAX_BYTES} bytes"
        )
    return dados.decode("utf-8", errors="strict")


def ler_stdin_seguro() -> str:
    dados = sys.stdin.buffer.read(MAX_BYTES + 1)
    if len(dados) > MAX_BYTES:
        raise EntradaRecusada(
            f"entrada padrão acima do limite de {MAX_BYTES} bytes"
        )
    return dados.decode("utf-8", errors="strict")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "arquivo",
        nargs="?",
        default="-",
        help="arquivo .txt/.md dentro da pasta atual, ou '-' para stdin",
    )
    parser.add_argument("--rate", type=float, default=0.6,
                        help="fração de tokens a manter (0.1 a 1.0, padrão 0.6)")
    parser.add_argument("--question", default="",
                        help="pergunta que a compressão deve preservar")
    args = parser.parse_args()

    if not 0.1 <= args.rate <= 1.0:
        parser.error("--rate deve ficar entre 0.1 e 1.0")

    try:
        if args.arquivo == "-":
            if sys.stdin.isatty():
                parser.error(
                    "informe um arquivo .txt/.md da pasta atual "
                    "ou envie o texto via stdin com '-'"
                )
            texto = ler_stdin_seguro()
        else:
            texto = ler_arquivo_seguro(args.arquivo)
    except EntradaRecusada as erro:
        print(f"Entrada recusada: {erro}", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print("Entrada recusada: o texto não é UTF-8 válido.", file=sys.stderr)
        return 2

    try:
        from llmlingua import PromptCompressor
    except ImportError:
        print(
            "Pacote 'llmlingua' não instalado; nada foi alterado. "
            "Instale a versão fixada em ambiente virtual, com aprovação "
            "do usuário: pip install 'llmlingua==0.2.2'",
            file=sys.stderr,
        )
        return 1

    compressor = PromptCompressor(
        model_name=MODELO,
        use_llmlingua2=True,
        model_config={
            "revision": MODELO_REVISAO,
            "trust_remote_code": False,
        },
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
