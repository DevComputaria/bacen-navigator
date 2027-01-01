import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from scripts.dict_api.extract import ROOT, generate, resolve


DIR = ROOT / "2.13.0"


def load(path):
    return json.loads((DIR / path).read_text(encoding="utf8"))


class DictTests(unittest.TestCase):
    spec = load("openapi.json")
    records = load("manifest.json")["operacoes"]

    def test_coverage(self):
        self.assertEqual(len(self.records), 48)
        self.assertEqual(len(self.spec["paths"]), 40)
        self.assertEqual(len(self.spec["components"]["schemas"]), 153)
        total = 0
        for record in self.records:
            path = self.spec["paths"][record["caminho"]]
            op = path[record["metodo"].lower()]
            self.assertEqual(record["id"], op["operationId"])
            contract = load(record["contrato"])
            self.assertEqual(contract["servidores"], op.get("servers", self.spec["servers"]))
            self.assertEqual(set(contract["corpos"]), {"request", *op["responses"]})
            folder = DIR / Path(record["contrato"]).parent
            for code, raw in [("request", op.get("requestBody", {})), *op["responses"].items()]:
                expected = resolve(self.spec, raw).get("content", {})
                formats = contract["corpos"][code]["formatos"]
                self.assertEqual(set(expected), set(formats))
                for media, data in formats.items():
                    self.assertTrue((DIR / "modelos" / (data["modelo"] + ".md")).exists())
                    examples = expected[media]["examples"]
                    self.assertEqual(len(data["exemplos"]), len(examples))
                    for item in data["exemplos"]:
                        xml = (folder / item["arquivo"]).read_text(encoding="utf8")
                        self.assertEqual(xml.strip(), examples[item["nome"]]["value"].strip())
                        self.assertEqual(ET.fromstring(xml).tag, item["raiz"])
                        total += 1
        self.assertEqual(total, 215)

    def test_policies(self):
        rules = load("politicas.json")
        self.assertEqual(len(rules), 30)
        for record in self.records:
            self.assertEqual(record["politicas"], [key for key, rule in rules.items()
                                                   if record["id"] in rule["operacoes"]])
        self.assertEqual(sum(not r["politicas"] for r in self.records), 14)
        self.assertEqual(sum(r["obsoleto"] for r in self.records), 4)

    def test_rebuild(self):
        with TemporaryDirectory() as temp:
            generate(self.spec, (DIR / "changelog.html").read_text(encoding="utf8"), Path(temp))
            for file in Path(temp).rglob("*"):
                if file.is_file():
                    self.assertEqual(file.read_bytes(), (DIR / file.relative_to(temp)).read_bytes(), file.name)
