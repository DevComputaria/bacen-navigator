"""Validação condicional sem depender da rede ou do catálogo em produção."""

import tempfile
import unittest
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import patch

import pymupdf as pdf

from scripts import update_manuals as manuals


class HttpTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.archive = Path(temp.name)
        self.source = dict(id="demo", url="https://www.bcb.gov.br/content/a.pdf", references=[])
        self.folder = self.archive / "demo"
        self.folder.mkdir()
        self.previous = self.folder / "original.pdf"
        self.cache = self.folder / "http.json"
        self.enterContext(patch.object(manuals, "ARCHIVE", self.archive))
        self.previous.write_bytes(self.make_pdf("Original"))
        self.old = manuals.process(self.folder, self.source, {})
        self.state = dict(url=self.source["url"], etag='"a,b"', lastModified="Wed, 24 Dec 2025 11:54:19 GMT",
                          sha256=self.old["sha256"])
        manuals.dump(self.cache, self.state)

    @staticmethod
    def make_pdf(text):
        with pdf.open() as doc:
            doc.new_page().insert_text((40, 70), text)
            return doc.tobytes()

    def respond(self, status, data=None):
        def request(args, **kwargs):
            if data is not None:
                Path(args[args.index("-o") + 1]).write_bytes(data)
            return CompletedProcess(args, 0, stdout=f'{status}\n"new"\n')
        return self.enterContext(patch.object(manuals.subprocess, "run", side_effect=request))

    def test_not_modified(self):
        request = self.respond(304)
        with patch.object(manuals, "process") as process:
            self.assertEqual(manuals.update(self.source, {}), self.old)
            process.assert_not_called()
        self.assertIn('If-None-Match: "a,b"', request.call_args.args[0])
        self.assertEqual(manuals.load(self.cache), self.state)

    def test_last_modified_and_force(self):
        manuals.dump(self.cache, dict(self.state, etag=""))
        request = self.respond(304)
        with patch.object(manuals, "process", wraps=manuals.process) as process:
            manuals.update(self.source, {}, force=True)
            process.assert_called_once()
        self.assertIn("If-Modified-Since: " + self.state["lastModified"], request.call_args.args[0])

    def test_metadata_change_only(self):
        self.respond(200, self.previous.read_bytes())
        with patch.object(manuals, "process") as process:
            manuals.update(self.source, {})
            process.assert_not_called()
        self.assertEqual(manuals.load(self.cache)["etag"], '"new"')

    def test_new_content(self):
        data = self.make_pdf("Novo texto")
        self.respond(200, data)
        info = manuals.update(self.source, {})
        self.assertEqual(info["sha256"], manuals.digest(data))
        self.assertIn("Novo texto", (self.folder / info["chapters"][0]["path"]).read_text())
        self.assertEqual(manuals.load(self.cache)["sha256"], info["sha256"])

    def test_damaged_local_copy(self):
        request = self.respond(200, self.previous.read_bytes())
        self.previous.write_bytes(b"incompleto")
        manuals.update(self.source, {})
        self.assertNotIn('If-None-Match: "a,b"', request.call_args.args[0])
        self.assertEqual(manuals.verify(self.folder), self.old)

    def test_invalid_response_preserves_validator(self):
        self.respond(200, b"<html>erro</html>")
        with self.assertRaises(ValueError):
            manuals.update(self.source, {})
        self.assertEqual(manuals.load(self.cache), self.state)
        self.assertEqual(manuals.verify(self.folder), self.old)
