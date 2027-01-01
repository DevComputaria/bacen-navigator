import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.update_communications import parse_page, save

PAGE = """
<h3>Pix - Ecossistema</h3><h4>Documentos Técnicos</h4>
<li><a href="/content/pix.pdf">Manual do Pix (12/10/2026)</a></li>
<h3>Catálogo de Serviços do SFN</h3><h4>Versão 5.14 - Comunicado nº 46.472</h4>
<li>Início da Homologação para o SPI: 14\u200b/6/2027<br></li>
<li>Implantação em Produção para o SPI: 27/6/2027</li>
<li><a href="/content/spb.zip">Mensagens</a></li>
<li><a href="https://example.org/content/spb.zip">Externo</a></li>
<h4>Versão 5.12 - prazos revogados</h4><li>Produção: 28/6/2027</li>
"""


class CommunicationTests(unittest.TestCase):
    def test_documents_and_notices(self):
        data = parse_page(PAGE)
        self.assertEqual([item["date"] for item in data["notices"]], ["2027-06-14", "2027-06-27"])
        self.assertEqual(len(data["documents"]), 2)
        self.assertEqual(data["documents"][0]["url"], "https://www.bcb.gov.br/content/pix.pdf")
        self.assertEqual(data["documents"][1]["group"], "Catálogo SFN · 5.14")

    def test_history_and_alert(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            latest = root / "src/communications.json"
            first = datetime(2027, 1, 1, 1, tzinfo=timezone.utc)
            self.assertFalse(save(PAGE, first, root))
            self.assertTrue((root / "data/communications/2026/2026-12-31.json").exists())
            self.assertFalse(save(PAGE.replace("Manual", " Manual "), first.replace(hour=6), root))
            self.assertTrue((root / "data/communications/2027/2027-01-01.json").exists())
            updated = PAGE.replace("pix.pdf", "new.pdf").replace("27/6/", "28/6/")
            delta = save(updated, first.replace(day=3), root)
            self.assertEqual(len(delta), 4)
            self.assertFalse(save(updated, first.replace(day=4), root))
            self.assertEqual(json.loads(latest.read_text())["lastChange"]["items"], delta)
            before = latest.read_bytes()
            with self.assertRaises(ValueError):
                save("<h1>Erro</h1>", first.replace(day=5), root)
            self.assertEqual(latest.read_bytes(), before)
