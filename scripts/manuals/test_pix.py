import hashlib
from html import escape
import unittest

from scripts import update_pix as pix
from scripts.update_manuals import load
from scripts.export_manual_tags import family


class PixTests(unittest.TestCase):
    def accordion(self, group, body):
        return f'<bcb-accordion-page [card_header]="{group}" [card_body]="{escape(body)}"></bcb-accordion-page>'

    def test_groups(self):
        def link(kind, number):
            return f'<a href="/estabilidadefinanceira/exibenormativo?tipo={kind}&numero={number}">Ato</a>'
        rule = link("Resolução BCB", 1)
        data = pix.catalog(self.accordion("A", rule + '<a href="/content/manual.pdf">Manual</a>')
                           + self.accordion("B", rule + link("Instrução Normativa BCB", 16)))
        self.assertEqual(data["acts"][0]["groups"], ["A", "B"])
        self.assertEqual(len(data["acts"]), 2)
        self.assertEqual(data["documents"][0]["name"], "Manual")

    def test_invalid(self):
        with self.assertRaisesRegex(ValueError, "Origem"):
            pix.catalog(self.accordion("A", '<a href="https://example.org/content/doc.pdf">PDF</a>'))
        with self.assertRaisesRegex(ValueError, "incompleto"):
            pix.catalog("")

    def test_archive(self):
        index = load(pix.ROOT / "index.json")
        for item in index["acts"]:
            md = (pix.ROOT / item["markdown"]).read_bytes()
            self.assertEqual(hashlib.sha256(md).hexdigest(), item["sha256"])
            self.assertTrue(load(pix.ROOT / item["json"])["conteudo"]["texto"].strip())
        refs = load(pix.ROOT / "manuals.json")
        self.assertGreaterEqual(len(refs["manuals"]), 12)
        for paths in refs["manuals"].values():
            self.assertTrue(paths)
            for path in paths:
                self.assertTrue((pix.ROOT / path).is_file())
        for version in refs["future"]:
            self.assertGreater(len(load(pix.ROOT / version["index"])["chapters"]), 1)

    def test_version_family(self):
        self.assertEqual(family("iv-requisitosminimosparaexperienciadousuario-versao7-4-35b851a6"),
                         "pix-experiencia")
