import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import update_spi as spi


class SpiTests(unittest.TestCase):
    def test_archive(self):
        for series in ("spi", "str"):
            with self.subTest(series=series):
                self.check_archive(spi.ROOT / "src" / f"informes-{series}")

    def check_archive(self, archive):
        years = json.loads((archive / "years.json").read_text())
        self.assertEqual(years, sorted(int(p.parent.name) for p in archive.glob("*/index.json")))
        for year in years:
            directory = archive / str(year)
            entries = json.loads((directory / "index.json").read_text())
            self.assertEqual(len(entries), len({item["number"] for item in entries}))
            for item in entries:
                pdf = (directory / item["pdf"]).read_bytes()
                self.assertTrue(pdf.startswith(b"%PDF-"))
                self.assertEqual(hashlib.sha256(pdf).hexdigest(), item["sha256"])
                self.assertTrue(item["text"].endswith(".md"))
                document = (directory / item["text"]).read_text()
                self.assertIn(item["title"], document)
                self.assertIn(item["url"], document)
                for asset in item["assets"]:
                    self.assertIn(f"]({asset})", document)
                    self.assertTrue((directory / asset).read_bytes().startswith(b"\x89PNG"))
            self.assertEqual({p.relative_to(directory).as_posix() for p in directory.glob("assets/**/*.png")},
                             {path for item in entries for path in item["assets"]})

    @patch.object(spi, "extract_assets", return_value={})
    @patch.object(spi, "catalog", return_value={2: ("https://www.bcb.gov.br/content/002.pdf", None)})
    def test_gap_replacement_and_failure(self, catalog, assets):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"%PDF-1"

            def download(url, target):
                if "001-" in url:
                    return False
                target.write_bytes(data)
                return True

            with patch.object(spi, "download", download), patch.object(spi, "extract") as extract:
                extract.return_value = ("2027-01-01", "Primeira", False)
                self.assertFalse(spi.collect(2027, 2, root, 0))
                self.assertFalse(spi.collect(2027, 2, root, 0))
                extract.assert_called_once()
                data = b"%PDF-2"
                extract.return_value = ("2027-01-01", "Revisada", False)
                self.assertFalse(spi.collect(2027, 2, root, 0))
                data = b"%PDF-3"
                extract.side_effect = ValueError("Inválido")
                self.assertTrue(spi.collect(2027, 2, root, 0))
                self.assertEqual((root / "2027/InformeSPI-002-2027.pdf").read_bytes(), b"%PDF-2")
                self.assertIn("Revisada", (root / "2027/InformeSPI-002-2027.md").read_text())

    def test_identity(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(spi.subprocess, "run"):
            pdf = Path(tmp) / "test.pdf"
            pdf.with_suffix(".md").write_text("Informe SPI - 006/2026, de 8/6/26\nTexto")
            self.assertEqual(spi.extract(pdf, 6, 2026)[0], "2026-06-08")
            with self.assertRaises(ValueError):
                spi.extract(pdf, 7, 2026)

    def test_catalog(self):
        records = [{"Url": "/content/Informe STR-009-2026.pdf", "dataReferencia": "2026-06-24T03:00:00Z"},
                   {"Url": "/content/Anexo.csv"}]
        self.assertEqual(spi.parse_catalog(records, "STR", 2026), {
            9: ("https://www.bcb.gov.br/content/Informe%20STR-009-2026.pdf", "2026-06-24")
        })
        with self.assertRaises(ValueError):
            spi.parse_catalog(records, "SPI", 2026)

    def test_str_ocr_and_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / "test.pdf"
            def parse(args, **kwargs):
                text = "--- Page 1 ---" if "--no-ocr" in args else "O Banco Central do Brasil comunica: aviso STR"
                pdf.with_suffix(".md").write_text(text)
            with patch.object(spi.subprocess, "run", side_effect=parse):
                date, text, ocr = spi.extract(pdf, 34, 2026, "STR", "2026-12-29")
                self.assertEqual(date, "2026-12-29")
                self.assertTrue(ocr)
                self.assertIn("aviso STR", text)
