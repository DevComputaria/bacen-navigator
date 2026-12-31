import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import update_spi as spi


class SpiTests(unittest.TestCase):
    def test_archive(self):
        years = json.loads((spi.ARCHIVE / "years.json").read_text())
        self.assertEqual(years, sorted(int(p.parent.name) for p in spi.ARCHIVE.glob("*/index.json")))
        for year in years:
            directory = spi.ARCHIVE / str(year)
            entries = json.loads((directory / "index.json").read_text())
            self.assertEqual(len(entries), len({item["number"] for item in entries}))
            for item in entries:
                pdf = (directory / item["pdf"]).read_bytes()
                self.assertTrue(pdf.startswith(b"%PDF-"))
                self.assertEqual(hashlib.sha256(pdf).hexdigest(), item["sha256"])
                self.assertTrue((directory / item["text"]).read_text().strip())

    def test_gap_replacement_and_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"%PDF-1"

            def download(url, target):
                if "001-" in url:
                    return False
                target.write_bytes(data)
                return True

            with patch.object(spi, "download", download), patch.object(spi, "extract") as extract:
                extract.return_value = ("2027-01-01", "Primeira")
                self.assertFalse(spi.collect(2027, 2, root, 0))
                self.assertFalse(spi.collect(2027, 2, root, 0))
                extract.assert_called_once()
                data = b"%PDF-2"
                extract.return_value = ("2027-01-01", "Revisada")
                self.assertFalse(spi.collect(2027, 2, root, 0))
                data = b"%PDF-3"
                extract.side_effect = ValueError("Inválido")
                self.assertTrue(spi.collect(2027, 2, root, 0))
                self.assertEqual((root / "2027/InformeSPI-002-2027.pdf").read_bytes(), b"%PDF-2")
                self.assertEqual((root / "2027/InformeSPI-002-2027.txt").read_text(), "Revisada")

    def test_identity(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(spi.subprocess, "run"):
            pdf = Path(tmp) / "test.pdf"
            pdf.with_suffix(".txt").write_text("Informe SPI - 006/2026, de 8/6/26\nTexto")
            self.assertEqual(spi.extract(pdf, 6, 2026)[0], "2026-06-08")
            with self.assertRaises(ValueError):
                spi.extract(pdf, 7, 2026)
