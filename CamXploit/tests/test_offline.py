import json
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = json.loads((ROOT / "CamXploit_Audit.ipynb").read_text(encoding="utf-8"))
SAMPLE = (ROOT / "exemplos" / "cameras_demo.json").read_text(encoding="utf-8")
NS = {}
with patch("socket.socket", side_effect=AssertionError("Rede proibida")), patch("subprocess.Popen", side_effect=AssertionError("Processos proibidos")):
    exec(compile("".join(next(c for c in NOTEBOOK["cells"] if c.get("id") == "motor")["source"]), "notebook-motor", "exec"), NS)

class TestOffline(unittest.TestCase):
    def test_summary(self):
        with patch("socket.socket", side_effect=AssertionError("Rede proibida")), patch("subprocess.Popen", side_effect=AssertionError("Processos proibidos")):
            summary, rows = NS["relatorio"](SAMPLE)
        self.assertEqual(len(rows), 3)
        self.assertEqual(summary, {"Sem alertas declarados": 1, "A rever": 2})

    def test_unknown(self):
        data = json.loads(SAMPLE)[:1]
        data[0]["firmware_atualizado"] = None
        self.assertEqual(NS["relatorio"](json.dumps(data))[0], {"Por confirmar": 1})

    def test_rejects_bad_types_and_extra_fields(self):
        for key, value in (("upnp", "false"), ("senha_unica", 1), ("senha", "ficticia")):
            data = json.loads(SAMPLE)[:1]
            data[0][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                NS["validar_inventario"](json.dumps(data))

    def test_rejects_invalid_json_and_duplicate_fields(self):
        for value in ("not json", "[]", '[{"nome":"a","nome":"b"}]', "x" * 100001):
            with self.subTest(value=value[:30]), self.assertRaises(ValueError):
                NS["validar_inventario"](value)

    def test_rejects_duplicate_names(self):
        data = json.loads(SAMPLE)[:1]
        with self.assertRaises(ValueError):
            NS["validar_inventario"](json.dumps(data + data))

    def test_notebook_clean(self):
        for cell in NOTEBOOK["cells"]:
            if cell["cell_type"] == "code":
                self.assertIsNone(cell["execution_count"])
                self.assertEqual(cell["outputs"], [])
                self.assertFalse(any(line.lstrip().startswith(("!", "%")) for line in cell["source"]))

    def test_demo_cell_offline(self):
        from contextlib import redirect_stdout
        from io import StringIO
        scope = dict(NS)
        source = "".join(next(c for c in NOTEBOOK["cells"] if c.get("id") == "exemplo")["source"])
        with patch("socket.socket", side_effect=AssertionError("Rede proibida")), patch("subprocess.Popen", side_effect=AssertionError("Processos proibidos")), redirect_stdout(StringIO()) as out:
            exec(compile(source, "notebook-demo", "exec"), scope)
        self.assertIn("Total: 3", out.getvalue())

if __name__ == "__main__":
    unittest.main()
