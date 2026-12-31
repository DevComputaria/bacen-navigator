from __future__ import annotations

import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import export_normative_provenance as provenance
from build_site import build
from validate_bacen_data import validate

BASELINE_SNAPSHOTS = {
    "2025/normativos_52766": "c67577fad810d225d1feb0c269b17fc69ef01665c650b146bfa76fcb2ccefa77",
    "2025/normativos_52767": "c007bc4de5fba5a8153375b018201cb73c1e1ba382357070d9c69257a989cd9d",
}
# Hash of ordered [locator, normalized text] pairs from LexFlow REG-01
# (merge a95653c3500de79ee72a724deeea3b7eca729e4c).
LEXFLOW_TEXT_SHA = {
    52766: "d66435fdb528cdec7c27e4f106bca495e7f0f9d30bb379868d9c001bba6f18f4",
    52767: "17d41b4ebb0511ebbc996bdf3036f5beee373ffabba62be25b2ae9e83b83ce7a",
}
BASELINE = {
    52766: (173, "a40be9d7fd916f657c1b3f104e0dc4086a1073a52e824551fdc05794d5d3fde0"),
    52767: (47, "4cc1f600ec971ab403fca88f1f06a84ce771b8da2f1cffd2fad3090f2868553c"),
}


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.docs = Path(self.temp.name) / "docs"
        for key in provenance.KEYS:
            d = self.docs / key
            d.mkdir(parents=True)
            shutil.copyfile(ROOT / "docs/provenance/v1" / key / (BASELINE_SNAPSHOTS[key]+".snapshot.json"), d / "normativa.json")

    def doc(self, key=provenance.KEYS[0]):
        return self.docs / key / "normativa.json"

    def test_inventory_hash_spans_and_temporal_fields(self):
        for key in provenance.KEYS:
            with self.subTest(key=key):
                raw = self.doc(key).read_bytes()
                m = provenance.manifest(raw, key)
                d = json.loads(raw)
                count, digest = BASELINE[m["act"]["bcbId"]]
                self.assertEqual(m["fragmentCount"], count)
                self.assertEqual(hashlib.sha256("\n".join(f["id"] for f in m["fragments"]).encode()).hexdigest(), digest)
                self.assertEqual(provenance.sha(provenance.canonical([[f["id"], f["text"]] for f in m["fragments"]])),
                                 LEXFLOW_TEXT_SHA[m["act"]["bcbId"]])
                self.assertEqual(m["revision"]["snapshotSha256"], hashlib.sha256(raw).hexdigest())
                self.assertEqual(m["revision"]["gitBlobSha1"], hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest())
                self.assertEqual(m["act"]["actDate"], "2025-11-28")
                self.assertEqual(m["dates"]["publishedInDou"], "2025-12-01")
                self.assertEqual(m["dates"]["effectiveFrom"], "2025-12-01")
                self.assertNotEqual(m["source"]["capturedAt"][:10], m["dates"]["effectiveFrom"])
                seen = set()
                for f in m["fragments"]:
                    start, end = f["span"]
                    actual = d["conteudo"]["texto"][start:end]
                    self.assertEqual(provenance.sha(actual.encode()), f["raw_block_sha256"])
                    self.assertTrue(provenance.normalize(actual).endswith(f["text"]))
                    self.assertEqual(provenance.sha(f["text"].encode()), f["sha256"])
                    self.assertTrue(f["parent"] is None or f["parent"] in seen)
                    seen.add(f["id"])
                self.assertEqual(len(seen), count)

    def test_linked_norms_are_not_inferred_amendments(self):
        a, b = [provenance.manifest(self.doc(k).read_bytes(), k) for k in provenance.KEYS]
        self.assertEqual([(x["number"], x["year"]) for x in a["linkedNorms"]], [(754, 2026), (776, 2026)])
        self.assertEqual([(x["number"], x["year"]) for x in b["linkedNorms"]], [(4935, 2021)])
        self.assertTrue(all(x["relationship"] == "listed-by-bcb" for m in (a,b) for x in m["linkedNorms"]))

    def test_idempotent_and_versions_preserve_exact_old_snapshot(self):
        first = provenance.derive(self.docs, check=False)
        original = self.doc().read_bytes()
        key=provenance.KEYS[0]
        digest = first[key]["currentSnapshotSha256"]
        archive = self.docs / "provenance/v1" / key / f"{digest}.snapshot.json"
        old_manifest = self.docs / "provenance/v1" / key / f"{digest}.manifest.json"
        old_manifest_bytes = old_manifest.read_bytes()
        self.assertEqual(archive.read_bytes(), original)
        self.assertEqual(provenance.derive(self.docs, check=True), first)
        self.assertEqual(provenance.derive(self.docs, check=False), first)
        # Synthetic new reported version with an altered body but unchanged act identity.
        d = json.loads(original)
        d["extraido_em"] = "2026-12-31T12:00:00Z"
        d["conteudo"]["versao"] = 2.0
        d["conteudo"]["texto"] = d["conteudo"]["texto"].replace("legalmente estabelecida", "estabelecida", 1)
        self.assertNotEqual(d["conteudo"]["texto"], json.loads(original)["conteudo"]["texto"])
        self.doc().write_bytes(provenance.rendered(d))
        with self.assertRaisesRegex(ValueError, "absent or stale"):
            provenance.derive(self.docs, check=True)
        second = provenance.derive(self.docs, check=False)
        self.assertEqual(len(second[key]["revisions"]), 2)
        self.assertEqual(first[key]["actId"], second[key]["actId"])
        self.assertNotEqual(digest, second[key]["currentSnapshotSha256"])
        self.assertEqual(archive.read_bytes(), original)
        self.assertEqual(old_manifest.read_bytes(), old_manifest_bytes)
        self.assertEqual(provenance.derive(self.docs, check=True), second)
        # Loss of both historic files is detected by catalog, not silently removed.
        archive.unlink()
        old_manifest.unlink()
        with self.assertRaisesRegex(ValueError, "historical archive differs"):
            provenance.derive(self.docs, check=False)

    def test_capture_only_change_has_distinct_snapshot_not_content_hash(self):
        original = json.loads(self.doc().read_bytes())
        changed = copy.deepcopy(original)
        changed["extraido_em"] = "2026-12-31T12:00:00Z"
        a = provenance.manifest(provenance.rendered(original), provenance.KEYS[0])
        b = provenance.manifest(provenance.rendered(changed), provenance.KEYS[0])
        self.assertNotEqual(a["revision"]["id"], b["revision"]["id"])
        self.assertEqual(a["revision"]["contentSha256"], b["revision"]["contentSha256"])
        self.assertEqual(a["act"]["id"], b["act"]["id"])

    def test_reject_wrong_id_year_type_official_url_and_title(self):
        doc = json.loads(self.doc().read_bytes())
        for field, value in (("id", "normativos_52767"), ("ano", 2026),
                             ("link", "https://example.org/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o+Conjunta&numero=16")):
            bad = {**doc, field: value}
            with self.subTest(field=field), self.assertRaises(ValueError):
                provenance.manifest(provenance.rendered(bad), provenance.KEYS[0])
        for field, value in (("tipo", "Resolução BCB"), ("numero", 17), ("data", "2025-11-29T00:00:00Z"),
                             ("texto", doc["conteudo"]["texto"].replace("CONJUNTA Nº 16", "CONJUNTA Nº 99", 1))):
            bad = {**doc, "conteudo": {**doc["conteudo"], field: value}}
            with self.subTest(field=field), self.assertRaises(ValueError):
                provenance.manifest(provenance.rendered(bad), provenance.KEYS[0])

    def test_same_count_changed_locator_requires_review(self):
        key = provenance.KEYS[1]
        d = json.loads(self.doc(key).read_bytes())
        text = d["conteudo"]["texto"]
        changed = text.replace("III - o conglomerado prudencial", "IV - o conglomerado prudencial", 1)
        self.assertNotEqual(text, changed)
        d["conteudo"]["texto"] = changed
        with self.assertRaisesRegex(ValueError, "unexpected locator inventory"):
            provenance.manifest(provenance.rendered(d), key)

    def test_manifest_tamper_and_path_traversal_fail(self):
        records = provenance.derive(self.docs, check=False)
        key = provenance.KEYS[0]
        digest = records[key]["currentSnapshotSha256"]
        path=self.docs / "provenance/v1" / key / f"{digest}.manifest.json"
        path.write_text("{}")
        for check in (True, False):
            with self.assertRaisesRegex(ValueError, "manifest missing or changed"):
                provenance.derive(self.docs, check=check)
        for id_ in ("../escape", "a/b"):
            with self.assertRaises(ValueError):
                provenance.capture_key(2025,id_)

    def test_site_publishes_archive_and_legacy_documents(self):
        provenance.derive(self.docs, check=False)
        src = self.docs.parent / "src"
        src.mkdir()
        (src / "index.html").write_text("<html/>")
        (self.docs / "index.json").write_text(json.dumps({"items": {k: {"json_path": f"{k}/normativa.json"} for k in provenance.KEYS}}))
        dist = self.docs.parent / "dist"
        build(src, self.docs, dist)
        for key in provenance.KEYS:
            self.assertEqual((dist / "normativas" / key / "normativa.json").read_bytes(), self.doc(key).read_bytes())
        for p in (self.docs / "provenance/v1").rglob("*.json"):
            self.assertEqual((dist / p.relative_to(self.docs)).read_bytes(), p.read_bytes())

    def test_feed_year_collision_cannot_mask_missing_document(self):
        root = self.docs.parent
        sources = []
        for year in (2025, 2026):
            path = root / f"normativas_{year}.json"
            records = [{"id":"normativos_same","nome":"Norma histórica","descricao":"Histórico",
                        "data":"2025-11-28T00:00:00-03:00","link":"https://www.bcb.gov.br/x"}] if year==2025 else []
            path.write_text(json.dumps(records))
            sources.append(path)
        feed = root / "feed" / "2026"
        feed.mkdir(parents=True)
        (feed/"feed-20261231-000000.xml").write_text("""<feed xmlns="http://www.w3.org/2005/Atom">
           <entry><id>normativos_same</id><title>Nova norma</title><content>Nova</content>
           <updated>2026-12-31T00:00:00-03:00</updated>
           <link rel="alternate" href="https://www.bcb.gov.br/nova"/></entry></feed>""")
        (self.docs/"index.json").write_text(json.dumps({"items": {}}))
        errors = validate(sources, feed, self.docs)
        self.assertIn("item do feed mais recente ausente dos JSONs: 2026/normativos_same", errors)
        self.assertNotEqual(provenance.capture_key(2025,"normativos_same"), provenance.capture_key(2026,"normativos_same"))
        # A new feed year without the corresponding source must fail too.
        feed2027 = feed.parent / "2027"
        feed.rename(feed2027)
        self.assertIn("item do feed mais recente ausente dos JSONs: 2027/normativos_same", validate(sources, feed2027, self.docs))


if __name__ == "__main__":
    unittest.main()
