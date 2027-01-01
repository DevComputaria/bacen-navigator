import hashlib
import json
from pathlib import Path
import unittest

import yaml

from scripts.pix_automatico.cenarios import avaliar

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "planejamento/pix/automatico"


def ler(path):
    return yaml.safe_load(path.read_text(encoding="utf8"))


FONTES = ler(DIR / "fontes.yaml")
LEX = ler(DIR / "lexflow.yaml")
PRD = ler(DIR / "prd.yaml")
PILOTO = ler(DIR / PRD["herdar_de"])
REGRAS = {k: v for k, v in PILOTO["regras_candidatas"].items() if k.startswith("PIX-AUT-")}
REQUISITOS = {k: v for k, v in PILOTO["requisitos_propostos"].items() if k.startswith("PRD-AUT-")}


class Produto(unittest.TestCase):
    def test_evidencias(self):
        for key, fonte in FONTES.items():
            with self.subTest(fonte=key):
                path = ROOT / fonte["arquivo"]
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), fonte["sha256"])
                if key in PILOTO["fontes"]:
                    self.assertEqual(fonte["arquivo"], PILOTO["fontes"][key])
                if "tag" in fonte:
                    tags = ROOT / "data/manuals/lexflow/v1" / (path.parents[1].name + ".jsonl")
                    self.assertIn((fonte["tag"], path.stem),
                                  {(r["tag"], r["chapter"]) for r in map(json.loads, tags.read_text().splitlines())
                                   if r["kind"] == "chapter"})
                if fonte["natureza"] == "contrato":
                    entry = ler(path)
                    self.assertEqual(entry["id"], "spi:5.13.2:" + key)
                    self.assertTrue((path.parents[1] / entry["xsd"]).is_file())

    def test_rastreabilidade(self):
        self.assertTrue(REGRAS.keys().isdisjoint(LEX["regras"]))
        self.assertTrue(REQUISITOS.keys().isdisjoint(PRD["requisitos"]))
        regras = REGRAS | LEX["regras"]
        requisitos = REQUISITOS | PRD["requisitos"]
        self.assertEqual(len(regras), 17)
        self.assertEqual(len(requisitos), 9)
        for sujeito, verbo, objeto in LEX["fatos"]:
            self.assertIn(sujeito, LEX["vocabulario"])
            self.assertIn(objeto, LEX["vocabulario"])
        for regra in regras.values():
            self.assertEqual(FONTES[regra["fonte"]]["natureza"], "norma")
            self.assertTrue(regra["dispositivo"] and regra["texto"])
        self.assertEqual({r for req in requisitos.values() for r in req["regras"]}, regras.keys())
        for req in requisitos.values():
            for key in req["fontes"]:
                if key in PILOTO["fontes"]:
                    self.assertIn(PILOTO["fontes"][key], [v["arquivo"] for v in FONTES.values()])
                else:
                    self.assertIn(key, FONTES)
            if "tag" in req:
                self.assertEqual(req["tag"], FONTES["GUIA"]["tag"])
            self.assertTrue(req["aceite"])

    def test_campos(self):
        for key, linha, xml in PRD["campos"].values():
            msg = ler(ROOT / FONTES[key]["arquivo"])
            self.assertEqual([f["xml"] for f in msg["campos"] if f["linha"] == linha], [xml])
        for nome, codigo in [("situacao", "RJCT"), ("iniciacao", "AUTO")]:
            key, _, xml = PRD["campos"][nome]
            msg = ler(ROOT / FONTES[key]["arquivo"])
            self.assertTrue(any(r["codigo"] == codigo and xml in r["caminhos"] for r in msg["dominios"]))

    def test_cenarios(self):
        for key, req in (REQUISITOS | PRD["requisitos"]).items():
            for i, case in enumerate(req["aceite"], 1):
                with self.subTest(requisito=key, caso=i):
                    entrada = case.copy()
                    saida = entrada.pop("esperado")
                    self.assertEqual(avaliar(key, entrada), saida)
