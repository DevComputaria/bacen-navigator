import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pymupdf as pdf

from scripts import update_manuals as manuals


class ArchiveTests(unittest.TestCase):
    def test_sources(self):
        row = dict(url="https://www.bcb.gov.br/content/a.pdf", group="SPI", name="Manual")
        result = manuals.sources({"documents": [row, dict(row, group="SFN"), dict(row, url="a.zip")]})
        self.assertEqual(len(result), 1)
        self.assertEqual(len(next(iter(result.values()))["references"]), 2)
        with self.assertRaises(ValueError):
            manuals.sources({"documents": [dict(row, url="https://example.org/content/a.pdf")]})

    def test_chapters_and_checksums(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            doc = pdf.open()
            doc.new_page().insert_text((50, 80), "Introducao")
            doc.new_page().insert_text((50, 80), "O participante deve enviar a mensagem.")
            doc.set_toc([[1, "Inicio", 1], [1, "Mensagens", 2]])
            doc.save(folder / "original.pdf")
            doc.close()
            manuals.process(folder, {"id": "demo"}, {})
            index = manuals.verify(folder)
            self.assertEqual(len(index["chapters"]), 2)
            path = folder / index["chapters"][1]["path"]
            self.assertIn("participante deve", path.read_text())
            path.write_text("alterado")
            with self.assertRaises(ValueError):
                manuals.verify(folder)

    def test_multiline_page_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with pdf.open() as doc:
                doc.new_page().insert_text((50, 80), "Primeira linha\nSegunda linha\nTerceira linha")
                doc.new_page().insert_text((50, 80), "Outra pagina")
                doc.save(folder / "original.pdf")
            manuals.process(folder, {"id": "demo"}, {})
            index = manuals.verify(folder)
            chapter = index["chapters"][0]
            lines = (folder / chapter["path"]).read_text().splitlines()
            self.assertIn("[Página 2]", lines[chapter["pages"][1]["line"] - 1])
            self.assertTrue(index["review"])

    def test_failure_preserves_archive(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(manuals, "ARCHIVE", Path(tmp)):
            original = Path(tmp) / "demo/original.pdf"
            original.parent.mkdir()
            original.write_bytes(b"%PDF-original")
            with patch.object(manuals, "process", side_effect=ValueError("falha")):
                with self.assertRaises(ValueError):
                    manuals.update({"id": "demo"}, {}, offline=True, force=True)
            self.assertEqual(original.read_bytes(), b"%PDF-original")

    def test_current_archive(self):
        manifest = manuals.load(manuals.ARCHIVE / "index.json")
        diagrams = manuals.load(manuals.TOOLS / "diagrams.json")
        for entry in manifest["documents"]:
            folder = manuals.ARCHIVE / entry["id"]
            info = manuals.verify(folder)
            self.assertEqual(manuals.summary(info), entry)
            for image in info["images"]:
                if "diagram" in image:
                    self.assertIn(diagrams[image["pixel_sha256"]]["mermaid"],
                                  (folder / image["diagram"]).read_text())
