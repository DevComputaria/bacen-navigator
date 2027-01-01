import json
from pathlib import Path
import tempfile
import unittest

from scripts import export_manual_tags as tags


class ManualTagTests(unittest.TestCase):
    def test_stable_family(self):
        def key(volume, version):
            return tags.family(f"catalogo-de-servicos-do-sfn-volume-{volume}-versao-{version}-ab123456")
        self.assertEqual(key("vi", "512"), key("vi", "513"))
        self.assertNotEqual(key("vi", "512"), key("v", "512"))
        self.assertNotEqual(tags.family("unknown-a"), tags.family("unknown-b"))

    def fragment(self, paragraph, number="1", extra=""):
        md = f"# {number}. Integração\n\n[Página 1](../original.pdf#page=1)\n\n{extra}{paragraph}\n"
        chapter = dict(id="ch-001", title=f"{number}. Integração", sha256=tags.sha(md),
                       pages=[dict(line=3, page=1)], sections=[], start=1)
        return list(tags.chapter_records(chapter, md, "bcb:manual:demo"))[-1]

    def test_stable_text_and_revision(self):
        a = self.fragment("A instituição deve enviar.")
        b = self.fragment("A instituição\ndeve enviar.", "2", "Outro bloco.\n\n")
        self.assertEqual(a["tag"], b["tag"])
        self.assertNotEqual(a["sha256"], b["sha256"])
        c = self.fragment("A instituição não deve enviar.")
        self.assertEqual(a["parent"], c["parent"])
        self.assertNotEqual(a["tag"], c["tag"])

    def test_repeated_paragraphs_and_exclusions(self):
        with tempfile.TemporaryDirectory() as tmp:
            md = "# Fluxo\n\nAviso.\n\n![Figura](x.png)\n\n```mermaid\nflowchart TD\n```\n\nAviso.\n"
            Path(tmp, "ch.md").write_text(md)
            chapter = dict(id="ch-001", title="Fluxo", path="ch.md", sha256=tags.sha(md),
                           pages=[], sections=[], start=1)
            rows = list(tags.records({"chapters": [chapter]}, Path(tmp), "bcb:manual:demo"))
            self.assertEqual([row["occurrence"] for row in rows[1:]], [1, 2])
            self.assertTrue(all(row["ambiguous"] for row in rows[1:]))

    def test_all_locators(self):
        for doc in json.loads((tags.EXPORT / "catalog.json").read_text())["documents"]:
            folder = tags.ARCHIVE / doc["documentKey"]
            info = json.loads((folder / "index.json").read_text())
            chapters = {c["id"]: (folder / c["path"]).read_text() for c in info["chapters"]}
            unique = set()
            for line in (tags.EXPORT / doc["fragments"]).read_text().splitlines():
                row = json.loads(line)
                a, b = row["span"]
                self.assertEqual(tags.sha(chapters[row["chapter"]][a:b]), row["sha256"])
                unique.add((row["tag"], row.get("occurrence", 1)))
            self.assertEqual(len(unique), doc["count"])
