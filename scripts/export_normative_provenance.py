#!/usr/bin/env python3
"""Export append-only provenance v1 for the RC16/RC17 snapshots.

No network calls, no mutation of legacy documents. The archive is addressed by
the SHA-256 of the exact stored JSON bytes, not the reported BCB version.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qs, urlparse

VERSION = "bacen-provenance/v1"
KEYS = ("2025/normativos_52766", "2025/normativos_52767")
EXPECTED = {16: (52766, 25, 173), 17: (52767, 14, 47)}
# Ordered locator inventory verified against LexFlow REG-01. Structural changes
# require explicit reviewed expansion of this narrow v1 profile.
LOCATOR_SHA = {
    16: "a40be9d7fd916f657c1b3f104e0dc4086a1073a52e824551fdc05794d5d3fde0",
    17: "4cc1f600ec971ab403fca88f1f06a84ce771b8da2f1cffd2fad3090f2868553c",
}
MONTHS = dict(zip("janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(), range(1, 13)))
CHAPTER = re.compile(r"^CAPÍTULO ([IVXLCDM]+) (.+)$")
LABELS = (
    ("caput", re.compile(r"^Art\.\s*(\d+)[º.]\s+(.*)$")),
    ("par", re.compile(r"^§\s*(\d+)[ºo]?\s+(.*)$")),
    ("par", re.compile(r"^Parágrafo único\.\s+(.*)$")),
    ("inc", re.compile(r"^([IVXLCDM]+)\s*-\s+(.*)$")),
    ("al", re.compile(r"^([a-z])\)\s+(.*)$")),
    ("item", re.compile(r"^(\d+)\.\s+(.*)$")),
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))).encode("utf-8")


def rendered(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def normalize(text: str) -> str:
    # Only display whitespace/invisible format characters, not punctuation or connectors.
    return " ".join("".join(c for c in text if unicodedata.category(c) != "Cf").split())


def folded(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if unicodedata.category(c) != "Mn")


def capture_key(year, id_) -> str:
    if not re.fullmatch(r"20\d{2}", str(year)) or not re.fullmatch(r"[A-Za-z0-9_-]+", str(id_)):
        raise ValueError("invalid archive year or feed id")
    return f"{year}/{id_}"


def check_url(url, number, api=False):
    parsed = urlparse(url)
    p1, p2 = ("p1", "p2") if api else ("tipo", "numero")
    expected_path = "/api/conteudo/app/normativos/exibenormativo" if api else "/estabilidadefinanceira/exibenormativo"
    query = parse_qs(parsed.query)
    if (parsed.scheme != "https" or parsed.hostname not in {"bcb.gov.br", "www.bcb.gov.br"}
            or parsed.username or parsed.password or parsed.port not in (None, 443)
            or parsed.path != expected_path
            or len(query.get(p1, [])) != 1 or folded(query[p1][0]) != "resolucao conjunta"
            or query.get(p2) != [str(number)]):
        raise ValueError("official URL identity mismatch")


def fragment_inventory(text, number):
    """Parse labelled paragraph blocks from the stored plain-text representation.

    The original text (with source line breaks) remains in the archived snapshot.
    Each fragment has a half-open span in Unicode code points selecting its
    complete labelled block. The normalized text excludes its leading label.
    """
    article = par = inc = al = chapter = None
    fragments, chapters, article_numbers, seen = [], [], [], set()
    signature = False
    # A regex over paragraph stretches reports offsets into the unmodified source.
    for match in re.finditer(r"\S(?:(?!\n\s*\n).)*", text, re.S):
        # The negative lookahead stops at blank lines; strip trailing whitespace.
        block = match.group().rstrip()
        value = normalize(block)
        end = match.start() + len(block)
        if ch := CHAPTER.fullmatch(value):
            if signature:
                raise ValueError("chapter after signature")
            chapter = ch[1]
            if chapter in [c["id"] for c in chapters]:
                raise ValueError("duplicate chapter")
            chapters.append({"id": chapter, "title": ch[2]})
            article = par = inc = al = None
            continue
        if chapter is None:
            continue
        if value.startswith("GABRIEL MURICCA GALÍPOLO") and "Presidente do Banco Central do Brasil" in value:
            signature = True
            continue
        if signature:
            if any(pattern.match(value) for _, pattern in LABELS):
                raise ValueError("labelled provision after signature")
            continue
        for kind, pattern in LABELS:
            if m := pattern.match(value):
                break
        else:
            raise ValueError(f"unlabelled paragraph in body: {value[:80]}")
        label = "unico" if kind == "par" and len(m.groups()) == 1 else m[1]
        body = m[len(m.groups())]
        if kind == "caput":
            article = "art-" + label
            article_numbers.append(int(label))
            par = inc = al = None
            parent, fid = None, article+"-caput"
        elif article is None:
            raise ValueError("fragment without article")
        elif kind == "par":
            parent, fid = article+"-caput", article+"-par-"+label
            par, inc, al = fid, None, None
        elif kind == "inc":
            parent = par or article+"-caput"
            fid = (par or article)+"-inc-"+label
            inc, al = fid, None
        elif kind == "al":
            if inc is None:
                raise ValueError("alinea without inciso")
            parent, fid = inc, inc+"-al-"+label
            al = fid
        else:
            if al is None:
                raise ValueError("item without alinea")
            parent, fid = al, al+"-item-"+label
        if fid in seen or not body:
            raise ValueError("duplicate or empty fragment: "+fid)
        seen.add(fid)
        fragments.append({"id": fid, "kind": kind, "chapter": chapter, "parent": parent,
                          "span": [match.start(), end], "text": body,
                          "sha256": sha(body.encode("utf-8")),
                          "raw_block_sha256": sha(block.encode("utf-8"))})
    _, num_articles, num_fragments = EXPECTED[number]
    if not signature or article_numbers != list(range(1, num_articles+1)) or len(fragments) != num_fragments:
        raise ValueError("unexpected article/fragment inventory or signature; review source revision")
    if len(chapters) != {16: 8, 17: 7}[number]:
        raise ValueError("unexpected chapter inventory")
    if sha("\n".join(f["id"] for f in fragments).encode("utf-8")) != LOCATOR_SHA[number]:
        raise ValueError("unexpected locator inventory; review source revision")
    return chapters, fragments


def parse_links(value):
    links = []
    for raw in (value or "").split(";#"):
        if not raw.strip():
            continue
        m = re.fullmatch(r"(.+);@(\d+);@(\d{4})", raw.strip())
        if not m:
            raise ValueError("unrecognized BCB linked norm metadata: "+raw)
        links.append({"relationship": "listed-by-bcb", "type": m[1], "number": int(m[2]),
                      "year": int(m[3]), "raw": raw})
    return links


def manifest(raw: bytes, key: str) -> dict:
    try:
        doc = json.loads(raw)
        content = doc["conteudo"]
        if capture_key(doc["ano"], doc["id"]) != key:
            raise ValueError("archive identity does not match supplied path")
        number = int(content["numero"])
        if number not in EXPECTED or float(content["numero"]) != number:
            raise ValueError("unsupported act number")
        bcb_id = EXPECTED[number][0]
        if (int(content["id_bcb"]) != bcb_id or key != f"2025/normativos_{bcb_id}"
                or folded(content["tipo"]) != "resolucao conjunta"):
            raise ValueError("act identity does not match supported RC16/17")
        act_date = date.fromisoformat(content["data"][:10])
        # Publication/date/issuer validated independently against original preamble.
        text = content["texto"]
        prefix = normalize(text.split("CAPÍTULO", 1)[0])
        m = re.search(r"RESOLUÇÃO CONJUNTA Nº (\d+), DE (\d+) DE ([A-ZÇÃÉÊ]+) DE (\d{4})", prefix)
        if not m:
            raise ValueError("official act heading not found")
        declared = date(int(m[4]), MONTHS[m[3].lower()], int(m[2]))
        if (int(m[1]) != number or declared != act_date or act_date != date(2025, 11, 28)
                or "Conselho Monetário Nacional" not in prefix or "Banco Central do Brasil" not in prefix
                or "Diretoria Colegiada" not in prefix):
            raise ValueError("act date/issuer/heading mismatch")
        check_url(doc["link"], number)
        check_url(doc["api_url"], number, api=True)
        captured = datetime.fromisoformat(doc["extraido_em"].replace("Z", "+00:00"))
        if captured.tzinfo is None:
            raise ValueError("capture must have timezone")
        chapters, fragments = fragment_inventory(text, number)
        pub = re.search(r"Publicada no DOU de (\d+)º?/(\d+)/(\d{4})", content.get("dou") or "")
        publication = date(int(pub[3]), int(pub[2]), int(pub[1])).isoformat() if pub else None
        last = fragments[-1]
        starts_on_publication = last["text"] == "Esta Resolução Conjunta entra em vigor na data de sua publicação."
        effective = publication if starts_on_publication else None
        digest = sha(raw)
        return {
            "schemaVersion": VERSION,
            "act": {"id": f"br/bcb-cmn/resolucao-conjunta/{act_date.year}/{number}/{act_date.isoformat()}",
                    "jurisdiction": "BR", "issuers": ["BCB", "CMN"], "type": content["tipo"],
                    "number": number, "actYear": act_date.year, "actDate": act_date.isoformat(),
                    "bcbId": bcb_id},
            "source": {"documentKey": key, "archiveYear": doc["ano"], "feedId": doc["id"],
                       "officialUrl": doc["link"], "apiUrl": doc["api_url"],
                       "feedTimestamp": doc.get("data_feed"), "capturedAt": doc["extraido_em"],
                       "legacyPath": f"docs/{key}/normativa.json",
                       "representation": "navigator-archived-plain-text",
                       "textField": "conteudo.texto"},
            "revision": {"id": "sha256:"+digest, "snapshotSha256": digest,
                         "gitBlobSha1": hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest(),
                         "snapshotBytes": len(raw), "contentSha256": sha(canonical(content)),
                         "textSha256": sha(text.encode("utf-8")), "bcbReportedVersion": content.get("versao"),
                         "snapshotFile": f"{digest}.snapshot.json"},
            "dates": {"publishedInDou": publication, "douRaw": content.get("dou"),
                      "effectiveFrom": effective,
                      "effectiveFromEvidence": last["id"] if effective else None,
                      "effectiveFromBasis": "publication-explicit-in-text" if effective else "unresolved"},
            "reportedStatus": {"revoked": content.get("revogado"), "cancelled": content.get("cancelado"),
                               "updatesRaw": content.get("atualizacoes")},
            "linkedNorms": parse_links(content.get("normas_vinculadas")),
            "referencesRaw": content.get("referencias"),
            "fragmentTextNormalization": "collapse-whitespace-remove-format-characters-v1",
            "spanConvention": "half-open-unicode-code-points-in-conteudo.texto",
            "chapters": chapters, "articleCount": EXPECTED[number][1],
            "fragmentCount": len(fragments), "fragments": fragments,
        }
    except (KeyError, TypeError, AttributeError, IndexError) as err:
        raise ValueError(f"invalid snapshot: {err}") from err


def write_new(path: Path, data: bytes):
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f"immutable artifact mismatch: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    # Do not overwrite a concurrently created immutable file.
    try:
        with path.open("xb") as f:
            f.write(data)
    except FileExistsError:
        if path.read_bytes() != data:
            raise ValueError(f"immutable artifact mismatch: {path}")


def derive(docs: Path, check: bool):
    root = docs / "provenance" / "v1"
    catalog_path = root / "catalog.json"
    previous = None
    if catalog_path.exists():
        previous = json.loads(catalog_path.read_bytes())
        if previous.get("schemaVersion") != VERSION or set(previous.get("records", {})) != set(KEYS):
            raise ValueError("unknown or incomplete previous provenance catalog")
    pending = {}
    records = {}
    for key in KEYS:
        path = docs / key / "normativa.json"
        current_bytes = path.read_bytes()
        current = manifest(current_bytes, key)
        current_sha = current["revision"]["snapshotSha256"]
        folder = root / key
        revisions = {}
        for snapshot in sorted(folder.glob("*.snapshot.json")):
            old_bytes = snapshot.read_bytes()
            old = manifest(old_bytes, key)
            digest = old["revision"]["snapshotSha256"]
            if snapshot.name != f"{digest}.snapshot.json":
                raise ValueError(f"snapshot digest mismatch: {snapshot}")
            old_manifest = folder / f"{digest}.manifest.json"
            if not old_manifest.is_file() or old_manifest.read_bytes() != rendered(old):
                raise ValueError(f"historic manifest missing or changed: {old_manifest}")
            revisions[digest] = old
        if set(folder.glob("*.manifest.json")) != {folder/f"{d}.manifest.json" for d in revisions}:
            raise ValueError(f"orphan manifest in {folder}")
        if previous:
            prior = previous["records"][key]
            listed = [r["snapshotSha256"] for r in prior["revisions"]]
            # If interrupted after writing a complete new pair but before the
            # catalog replacement, recover only that exact current revision.
            if (len(set(listed)) != len(listed) or not set(listed).issubset(revisions)
                    or set(revisions) - set(listed) - {current_sha}):
                raise ValueError(f"historical archive differs from previous catalog: {key}")
            if prior["actId"] != current["act"]["id"] or prior["currentSnapshotSha256"] not in revisions:
                raise ValueError(f"invalid previous identity or current pointer: {key}")
            for row in prior["revisions"]:
                d = row["snapshotSha256"]
                rev = revisions[d]
                if row != {"snapshotSha256": d, "capturedAt": rev["source"]["capturedAt"],
                           "bcbReportedVersion": rev["revision"]["bcbReportedVersion"],
                           "manifestPath": f"{key}/{d}.manifest.json",
                           "snapshotPath": f"{key}/{d}.snapshot.json"}:
                    raise ValueError(f"historical catalog entry differs: {key}/{d}")
        for suffix, data in (("snapshot", current_bytes), ("manifest", rendered(current))):
            target = folder / f"{current_sha}.{suffix}.json"
            if target.exists() and target.read_bytes() != data:
                raise ValueError(f"immutable artifact mismatch: {target}")
            if not target.exists():
                pending[target] = data
        revisions[current_sha] = current
        records[key] = {
            "actId": current["act"]["id"], "currentSnapshotSha256": current_sha,
            "revisions": [{"snapshotSha256": d, "capturedAt": rev["source"]["capturedAt"],
                           "bcbReportedVersion": rev["revision"]["bcbReportedVersion"],
                           "manifestPath": f"{key}/{d}.manifest.json",
                           "snapshotPath": f"{key}/{d}.snapshot.json"}
                          for d, rev in sorted(revisions.items())],
        }
    catalog = rendered({"schemaVersion": VERSION, "scope": "RC 16 and RC 17 of 2025",
                        "currentMeans": "byte identity of current legacy snapshot, not legal validity",
                        "records": records})
    if check:
        if pending or not catalog_path.is_file() or catalog_path.read_bytes() != catalog:
            raise ValueError("provenance artifacts are absent or stale; regenerate")
    else:
        for path, data in pending.items():
            write_new(path, data)
        if not catalog_path.exists() or catalog_path.read_bytes() != catalog:
            tmp = catalog_path.with_suffix(".tmp")
            tmp.write_bytes(catalog)
            tmp.replace(catalog_path)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs-dir", type=Path, default=Path("docs"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        records = derive(args.docs_dir, args.check)
    except (OSError, ValueError) as err:
        print(f"Provenance error: {err}", file=sys.stderr)
        return 1
    print(f"Provenance {'verified' if args.check else 'exported'}: {len(records)} acts, "
          f"{sum(len(r['revisions']) for r in records.values())} revisions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
