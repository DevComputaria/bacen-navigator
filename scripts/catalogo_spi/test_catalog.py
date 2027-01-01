from hashlib import sha256
import unittest
from xml.etree import ElementTree as ET

import openpyxl
import yaml

from scripts.catalogo_spi.extract import BASE, markdown, parse


def read(name):
    return yaml.safe_load((BASE / name).read_text(encoding="utf8"))


def schema_paths(file, root):
    schema = ET.parse(BASE / file)
    types = {t.get("name"): t for t in schema.findall("{*}complexType")}
    paths = set()
    groups = {g.get("name"): g for g in schema.findall("{*}group")}
    elements = {e.get("name"): e for e in schema.findall("{*}element")}

    def visit(node, path):
        paths.add(path)
        kind = types.get(node.get("type"), node.find("{*}complexType"))
        if kind is not None:
            children(kind, path)

    def children(kind, path):
        for child in kind:
            tag = child.tag.split("}")[-1]
            if tag == "attribute":
                paths.add(path + "/@" + child.get("name"))
            elif tag == "element":
                if child.get("ref"):
                    child = elements[child.get("ref")]
                visit(child, path + "/" + child.get("name"))
            elif tag == "group":
                children(groups[child.get("ref")], path)
            else:
                children(child, path)

    start = schema.find(f".//{{*}}element[@name='{root}']")
    visit(start, root)
    return paths


class CatalogTests(unittest.TestCase):
    manifest = read("manifest.yaml")
    entries = manifest["mensagens"]

    def test_sources(self):
        self.assertEqual(len(self.manifest["arquivos"]), 135)
        for file, digest in self.manifest["arquivos"].items():
            self.assertEqual(sha256((BASE / file).read_bytes()).hexdigest(), digest, file)

    def test_sheets(self):
        self.assertEqual(len(self.entries), 28)
        for code, entry in self.entries.items():
            book = openpyxl.load_workbook(BASE / entry["planilha"])
            self.assertEqual(entry["abas"], book.sheetnames)
            md = (BASE / entry["markdown"]).read_text(encoding="utf8")
            self.assertEqual(md, markdown(book, code, entry))
            sections = md.split("\n## ")[1:]
            self.assertEqual([part.splitlines()[0] for part in sections], book.sheetnames)
            for sheet, section in zip(book, sections, strict=True):
                first = 3 if sheet.title == "Tabela de Domínios" else 2
                for n in range(first, sheet.max_row + 1):
                    marker = f"| {n} |" if sheet.title == "Exemplos" else f"### Linha {n} ·"
                    self.assertIn(marker, section)
            data = read(entry["yaml"])
            for key, value in parse(book, code, entry.get("grupos_xsd", [])).items():
                self.assertEqual(data[key], value)
            self.assertEqual(len(data["campos"]), entry["campos"])
            self.assertEqual(len(data["dominios"]), entry["dominios"])

    def test_paths(self):
        for code, entry in self.entries.items():
            data = read(entry["yaml"])
            root = data["campos"][0]["caminho"]
            paths = schema_paths(entry.get("xsd", self.entries["pacs.008"]["xsd"]), root)
            used = {field["xml"] for field in data["campos"] if field["xml"]}
            used.update(p for row in data["dominios"] for p in row["caminhos"])
            with self.subTest(code=code):
                self.assertFalse(used - paths, sorted(used - paths)[:3])

    def test_release(self):
        self.assertEqual(self.manifest["historico"]["mensagens"], ["pacs.002"])
        self.assertEqual(self.entries["pacs.002"]["versao_spi"], "1.18")
        self.assertIn("AG01", {r["codigo"] for r in read("mensagens/pacs.002.yaml")["dominios"]})

    def test_references(self):
        import json
        library = BASE.parents[1] / "manuals/lexflow/v1"
        tags = {json.loads(line)["tag"] for file in library.glob("*.jsonl")
                for line in file.read_text(encoding="utf8").splitlines() if '"kind":"chapter"' in line}
        for flow in read("fluxos.yaml")["fluxos"].values():
            self.assertTrue((BASE / flow["norma"]).is_file())
            for item in flow["evidencias"]:
                self.assertIn(item["tag"], tags)
                self.assertTrue(set(item["mensagens"]) <= self.entries.keys())
