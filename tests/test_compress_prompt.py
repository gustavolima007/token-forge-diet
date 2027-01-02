"""Testes da trava de entrada de scripts/compress_prompt.py.

Rodam sem o pacote llmlingua: entrada permitida chega até o aviso de
pacote ausente (ou comprime, se o pacote estiver instalado); entrada
bloqueada é recusada com código 2 antes de qualquer leitura.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compress_prompt.py"


def rodar(cwd, *args, stdin=""):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        input=stdin,
        capture_output=True,
        text=True,
        timeout=60,
    )


class TravaDeEntradaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.dentro = self.base / "projeto"
        self.dentro.mkdir()
        (self.dentro / "notas.md").write_text(
            "Texto longo de exemplo para compressão.\n", encoding="utf-8"
        )
        (self.base / "fora.md").write_text("fora\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def assertRecusado(self, resultado):
        self.assertEqual(resultado.returncode, 2, resultado.stderr)
        self.assertIn("Entrada recusada", resultado.stderr)

    def test_arquivo_permitido_nao_e_recusado(self):
        resultado = rodar(self.dentro, "notas.md")
        self.assertNotEqual(resultado.returncode, 2, resultado.stderr)
        self.assertNotIn("Entrada recusada", resultado.stderr)

    def test_stdin_permitido_nao_e_recusado(self):
        resultado = rodar(self.dentro, "-", stdin="texto via stdin\n")
        self.assertNotEqual(resultado.returncode, 2, resultado.stderr)
        self.assertNotIn("Entrada recusada", resultado.stderr)

    def test_caminho_fora_da_pasta_e_recusado(self):
        self.assertRecusado(rodar(self.dentro, "../fora.md"))
        self.assertRecusado(rodar(self.dentro, str(self.base / "fora.md")))

    def test_extensao_nao_permitida_e_recusada(self):
        (self.dentro / "codigo.py").write_text("print(1)\n", encoding="utf-8")
        self.assertRecusado(rodar(self.dentro, "codigo.py"))

    def test_link_simbolico_para_fora_e_recusado(self):
        link = self.dentro / "atalho.md"
        try:
            link.symlink_to(self.base / "fora.md")
        except (OSError, NotImplementedError):
            self.skipTest("links simbólicos indisponíveis neste sistema")
        self.assertRecusado(rodar(self.dentro, "atalho.md"))

    def test_nome_sensivel_e_recusado(self):
        for nome in (".env.md", "credentials.md", "api-key.txt", "secret.md"):
            with self.subTest(nome=nome):
                (self.dentro / nome).write_text("x\n", encoding="utf-8")
                self.assertRecusado(rodar(self.dentro, nome))

    def test_pasta_sensivel_e_recusada(self):
        pasta = self.dentro / ".ssh"
        pasta.mkdir()
        (pasta / "notas.md").write_text("x\n", encoding="utf-8")
        self.assertRecusado(rodar(self.dentro, ".ssh/notas.md"))

    def test_arquivo_acima_do_limite_e_recusado(self):
        (self.dentro / "grande.md").write_bytes(b"a" * 1_000_001)
        self.assertRecusado(rodar(self.dentro, "grande.md"))

    def test_stdin_acima_do_limite_e_recusado(self):
        self.assertRecusado(rodar(self.dentro, "-", stdin="a" * 1_000_001))


if __name__ == "__main__":
    unittest.main()
