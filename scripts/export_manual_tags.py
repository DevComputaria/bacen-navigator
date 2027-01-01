"""Exporta evidências dos manuais para correlação no LexFlow, sem alterar o Markdown."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import unicodedata

ARCHIVE = Path(__file__).resolve().parents[1] / "data/manuals"
EXPORT = ARCHIVE / "lexflow/v1"
# Famílias explícitas evitam confundir volumes ou DRTs de assuntos diferentes.
FAMILIES = {
    "manual-das-interfaces-de-comunicacao": "interfaces-comunicacao",
    "manual-de-seguranca-do-sfn-vol-i": "seguranca-sfn-i",
    "manual-de-seguranca-do-sfn-vol-ii": "seguranca-sfn-ii",
    "manual-de-redes-do-sfn": "redes-sfn",
    "drt-redes-aprovados": "drt-redes",
    "drt-alteracao-de-manual-sftp": "drt-sftp",
    "drt-alteracao-de-manual": "drt-seguranca",
}


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


PIX_FAMILIES = {
    "guia-pix-automatico": "pix-automatico-guia",
    "pix-automatico-faq-participantes": "pix-automatico-faq",
    "i-manual-uso-marca-pix": "pix-marca",
    "ii-manualdepadroesparainiciacaodopix": "pix-iniciacao",
    "iii-manualdefluxosdoprocessodeefetivacaodopix": "pix-fluxos",
    "iv-requisitosminimosparaexperienciadousuario": "pix-experiencia",
    "ix-manualdetemposdopix": "pix-tempos",
    "x-manualoperacionaldodict": "pix-dict",
    "xi-manual-de-resolucao-de-disputa": "pix-disputas",
}


def family(key):
    base = re.sub(r"(-versao[0-9-]+)?-[a-f0-9]{8}$", "", key)
    if base in PIX_FAMILIES:
        return PIX_FAMILIES[base]
    volume = re.fullmatch(r"catalogo-de-servicos-do-sfn-volume-([ivx]+)-versao-\d+-[a-f0-9]{8}", key)
    if volume:
        return "catalogo-sfn-" + volume[1]
    for prefix, name in FAMILIES.items():
        if re.fullmatch(re.escape(prefix) + r"-(?:ver-|v-?)?\d+(?:-\d+)*-[a-f0-9]{8}", key):
            return name
    return "documento-" + key


def slug(title):
    title = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", title)
    ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub("[^a-z0-9]+", "-", ascii_title.lower()).strip("-") or sha(title)[:20]


def normalized(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def chapter_records(chapter, md, document_id):
    if sha(md) != chapter["sha256"]:
        raise ValueError(f"Markdown divergente: {chapter['path']}")
    pages = {row["line"]: row["page"] for row in chapter["pages"]}
    headings = {s["line"]: s for s in chapter["sections"]}
    stack = []
    page = chapter["start"]
    line = 1
    offset = 0
    for match in re.finditer(r"[^\n]+(?:\n[^\n]+)*", md):
        line += md.count("\n", offset, match.start())
        offset = match.start()
        raw = match[0]
        if line in pages:
            page = pages[line]
            continue
        if line == 1 or line in headings:
            section = headings[line] if line != 1 else dict(level=1, title=chapter["title"])
            while stack and stack[-1][0] >= section["level"]:
                stack.pop()
            parent = stack[-1][1] if stack else document_id
            tag = parent + ("#" if not stack else "/") + slug(section["title"])
            kind = "section" if stack else "chapter"
            stack.append((section["level"], tag, section["title"]))
        else:
            if raw.startswith(("```", "![", "_Diagrama interpretativo.", "_Página sem texto")):
                continue
            if normalized(raw) == normalized(stack[-1][2]):
                continue
            kind = "paragraph"
            parent = stack[-1][1]
            tag = parent + "/p-" + sha(normalized(raw))[:24]
        yield dict(tag=tag, kind=kind, parent=parent, chapter=chapter["id"], page=page,
                   line=line, span=[match.start(), match.end()], sha256=sha(raw))


def records(info, folder, document_id):
    rows = []
    for chapter in info["chapters"]:
        text = (folder / chapter["path"]).read_bytes().decode("utf-8")
        rows.extend(chapter_records(chapter, text, document_id))
    counts = Counter(row["tag"] for row in rows)
    seen = Counter()
    for row in rows:
        tag = row["tag"]
        if counts[tag] > 1:
            seen[tag] += 1
            row["occurrence"] = seen[tag]
            row["ambiguous"] = True
        yield row


def export(check=False):
    def write(path, text):
        if check:
            if not path.exists() or path.read_bytes() != text.encode():
                raise ValueError(f"Exportação desatualizada: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())

    catalog = []
    for entry in json.loads((ARCHIVE / "index.json").read_text())["documents"]:
        folder = ARCHIVE / entry["id"]
        info = json.loads((folder / "index.json").read_text())
        document_id = "bcb:manual:" + family(info["id"])
        name = info["id"] + ".jsonl"
        lines = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
                 for row in records(info, folder, document_id)]
        content = "".join(lines)
        write(EXPORT / name, content)
        catalog.append(dict(documentId=document_id, documentKey=info["id"],
                            revision=info["sha256"], index="../../" + entry["index"],
                            fragments=name, fragmentsSha256=sha(content), count=len(lines)))
    write(EXPORT / "catalog.json", json.dumps(dict(version=1, documents=catalog), indent=2) + "\n")
    print(f"{len(catalog)} documentos, {sum(d['count'] for d in catalog)} referências")


def resolve(tag, revision=None, occurrence=None):
    catalog = json.loads((EXPORT / "catalog.json").read_text())
    for entry in catalog["documents"]:
        if entry["documentId"] != tag.partition("#")[0] or (revision and entry["revision"] != revision):
            continue
        index = EXPORT / entry["index"]
        info = json.loads(index.read_text())
        chapters = {c["id"]: c for c in info["chapters"]}
        data = (EXPORT / entry["fragments"]).read_bytes()
        if hashlib.sha256(data).hexdigest() != entry["fragmentsSha256"] or info["sha256"] != entry["revision"]:
            raise ValueError("Índice de correlação divergente")
        if hashlib.sha256((index.parent / "original.pdf").read_bytes()).hexdigest() != info["sha256"]:
            raise ValueError("Revisão do PDF divergente")
        for line in data.splitlines():
            row = json.loads(line)
            if row["tag"] != tag or (occurrence is not None and row.get("occurrence", 1) != occurrence):
                continue
            chapter = chapters[row["chapter"]]
            md = (index.parent / chapter["path"]).read_bytes().decode("utf-8")
            a, b = row["span"]
            if sha(md) != chapter["sha256"] or sha(md[a:b]) != row["sha256"]:
                raise ValueError("Evidência divergente")
            yield dict(**row, documentKey=info["id"], revision=info["sha256"], url=info["url"],
                       markdown=chapter["path"], chapterSha256=chapter["sha256"], text=md[a:b])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true")
    group.add_argument("--tag")
    parser.add_argument("--revision")
    parser.add_argument("--occurrence", type=int)
    args = parser.parse_args()
    if args.occurrence is not None and (not args.revision or args.occurrence < 1):
        parser.error("--occurrence requer um número positivo e --revision")
    if args.tag:
        matches = list(resolve(args.tag, args.revision, args.occurrence))
        if not matches:
            raise SystemExit("Referência não encontrada nesta versão do acervo")
        print(json.dumps(matches, ensure_ascii=False, indent=2))
    elif args.revision:
        parser.error("--revision requer --tag")
    else:
        export(args.check)
