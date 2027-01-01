"""Acervo técnico do BCB, independente do site publicado."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data/manuals"
TOOLS = ROOT / "scripts/manuals"
CATALOG = ROOT / "src/communications.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sources(catalog):
    result = {}
    for row in catalog["documents"]:
        url = row["url"]
        u = urlsplit(url)
        if not u.path.lower().endswith(".pdf"):
            continue
        if u.scheme != "https" or u.netloc not in {"www.bcb.gov.br", "bcb.gov.br"} or not u.path.startswith("/content/"):
            raise ValueError(f"Origem inválida: {url}")
        key = digest(url.encode())[:16]
        name = unicodedata.normalize("NFKD", unquote(Path(u.path).stem)).encode("ascii", "ignore").decode()
        slug = re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")[:75]
        item = result.setdefault(key, dict(id=f"{slug}-{key[:8]}", url=url, references=[]))
        item["references"].append(dict(group=row["group"], name=row["name"]))
    if not result:
        raise ValueError("Catálogo sem PDFs")
    return result


def clean(s):
    return " ".join(s.replace("\u200b", "").split())


def pix_sections(doc, key):
    if key.startswith("i-manual-uso-marca-pix-"):
        links = {a["page"] + 1: clean(doc[1].get_textbox(a["from"]))
                 for a in doc[1].get_links() if 0 < a.get("page", 0) < len(doc)}
        return [dict(page=n, level=1, title=t, y=0) for n, t in sorted(links.items()) if t]
    if key.startswith("iv-requisitosminimosparaexperienciadousuario-"):
        # O índice é um mosaico sem links. As faixas estão fora da ordem de leitura.
        text = clean(doc[2].get_text())
        titles = [
            "Introdução", "Obrigações e Recomendações Gerais", "Pix com chave Pix",
            "Pix com inserção manual dos dados de conta transacional", "Geração de QR Code estático",
            "Pagamento através de QR Code estático",
            "Pagamento imediato ou com vencimento através de QR Code dinâmico", "Extrato",
            "Devolução", "Minhas Chaves", "Meus Limites Pix", "Pix Agendado", "Pix Copia e Cola",
            "Pix Saque e Pix Troco", "Pix Automático", "Autoatendimento MED",
            "Oferta de crédito durante a iniciação de transações Pix",
            "Serviços de iniciação de transação de pagamento no Pix", "Integração com Lista de Contatos",
            "Pix em Internet Banking", "Acessibilidade no Pix", "Anexo I", "Histórico de revisão",
        ]
        titles = [t for t in titles if t in text]
        ranges = sorted((int(a), int(b)) for a, b in re.findall(r"(\d+) - (\d+)", text))
        pages = [4] + [a for a, b in ranges]
        if (len(titles) < 22 or len(pages) != len(titles) or pages[1] != 5
                or ranges[-1][1] > len(doc) or "Introdução 04" not in text
                or any(b + 1 != n for (_, b), n in zip(ranges, pages[2:]))):
            raise ValueError("Revisar índice de experiência do usuário Pix")
        return [dict(page=n, level=1, title=t, y=0) for n, t in zip(pages, titles)]
    return []


def contents(doc):
    """Usa os destinos internos e a posição vertical, inclusive em páginas compartilhadas."""
    entries = {}
    for page in doc.pages(0, min(15, len(doc))):
        text = clean(page.get_text()).upper()
        if re.search(r"ÍNDICE DE (FIGURAS|TABELAS)", text[:250]):
            continue
        links = [a for a in page.get_links() if a["kind"] == pdf.LINK_GOTO and 0 <= a["page"] < len(doc)]
        if not links or not re.search(r"\.{4,}|-{8,}", text):
            continue
        words = page.get_text("words")
        margin = min(a["from"].x0 for a in links)
        for link in links:
            rect = link["from"]
            title = clean(" ".join(w[4] for w in words if rect.y0 <= (w[1]+w[3])/2 < rect.y1))
            title = re.sub(r"(?:\.{2,}|-{8,}).*$", "", title).strip()
            if not title or title.startswith("•"):
                continue
            point = (link["page"] + 1, round(link["to"].y))
            if point in entries:
                title = re.sub(rf"\s+{point[0]}$", "", title)
            level = 1 + round((rect.x0 - margin) / 11)
            number = re.match(r"^(\d+(?:\.\d+)*)\.?\s", title)
            if number:
                level = 1 + number[1].count(".")
            if point in entries:
                if title not in entries[point]["title"]:
                    entries[point]["title"] += " " + title
            else:
                entries[point] = dict(title=title, level=max(1, level), page=point[0], y=point[1])
    if not entries:
        for level, title, page, dest in doc.get_toc(simple=False):
            if 1 <= page <= len(doc):
                y = round(dest["to"].y) if "to" in dest else 0
                entries[page, y] = dict(title=clean(title), level=level, page=page, y=y)
    return [entries[p] for p in sorted(entries)]


def image_record(doc, xref, mask, folder, diagrams):
    pix = pdf.Pixmap(doc, xref)
    if not pix.colorspace:
        return None
    if pix.colorspace.n > 3:
        pix = pdf.Pixmap(pdf.csRGB, pix)
    if mask:
        if pix.alpha:
            pix = pdf.Pixmap(pix, 0)
        pix = pdf.Pixmap(pix, pdf.Pixmap(doc, mask))
    return store_image(pix, folder, diagrams)


def store_image(pix, folder, diagrams):
    key = digest(pix.samples)
    path = f"assets/{key}.png"
    (folder / path).write_bytes(pix.tobytes("png"))
    record = dict(path=path, width=pix.width, height=pix.height, pixel_sha256=key)
    if key in diagrams:
        diagram = f"diagrams/{key}.md"
        (folder / diagram).write_text("# Diagrama interpretativo · conferir o original\n\n```mermaid\n" +
            diagrams[key]["mermaid"] + "\n```\n\n![Original](../" + path + ")\n", encoding="utf-8")
        record["diagram"] = diagram
        record["diagram_status"] = "transcricao_resumida"
    return record


def page_content(page, folder, cache, diagrams):
    events = []
    for block in page.get_text("blocks", sort=True):
        text = "\n".join(s.strip() for s in block[4].splitlines() if s.strip())
        if text and block[6] == 0:
            events.append((round(block[1]), "text", text))
    masks = {i[0]: i[1] for i in page.get_images()}
    images = page.get_image_info(xrefs=True)
    seen = set()
    for pos, info in enumerate(images):
        ref = info["xref"]
        if not ref or ref in seen:
            continue
        # Em algumas páginas o PDF mantém uma figura antiga sob a substituta.
        rect = pdf.Rect(info["bbox"])
        if any(not masks.get(a["xref"]) and (rect & pdf.Rect(a["bbox"])).get_area() > .90 * rect.get_area()
               for a in images[pos+1:]):
            continue
        seen.add(ref)
        if ref not in cache:
            cache[ref] = image_record(page.parent, ref, masks.get(ref), folder, diagrams)
        if cache[ref]:
            events.append((round(info["bbox"][1]), "image", cache[ref]))
    # Diagramas vetoriais também incluem caixas e setas que não são imagens raster.
    text = " ".join(value for _, kind, value in events if kind == "text")
    if re.search(r"Fluxo de (?:Operação|Evento)|Diagrama \d+", text, re.I) and len(page.get_drawings()) >= 5:
        pix = page.get_pixmap(matrix=pdf.Matrix(1.6, 1.6))
        record = store_image(pix, folder, diagrams)
        record["origin"] = "pagina_vetorial"
        cache[record["pixel_sha256"]] = record
        events.append((0, "image", record))
    return events


def process(folder, source, diagrams):
    for sub in ("chapters", "assets", "diagrams"):
        (folder / sub).mkdir(exist_ok=True)
    source_pdf = folder / "original.pdf"
    index = dict(**source, sha256=digest(source_pdf.read_bytes()), chapters=[], images=[])
    cache = {}
    with pdf.open(source_pdf) as doc:
        index["pages"] = len(doc)
        sections = pix_sections(doc, source.get("id", "")) or contents(doc)
        index["review"] = [] if sections else ["Sem sumário reconhecido. Revisar segmentação."]
        if not sections or sections[0]["page"] != 1:
            sections.insert(0, dict(page=1, y=0, level=1, title="Elementos iniciais" if sections else "Documento"))
        by_page = {}
        for section in sections:
            by_page.setdefault(section["page"], []).append(section)
        lines = []
        chapters = index["chapters"]
        last_page = 0
        def finish():
            if not chapters:
                return
            body = "\n".join(lines).rstrip() + "\n"
            chapter = chapters[-1]
            chapter["sha256"] = digest(body.encode())
            (folder / chapter["path"]).write_text(body, encoding="utf-8")

        for page in doc:
            n = page.number + 1
            events = page_content(page, folder, cache, diagrams)
            if not any(kind == "text" for _, kind, _ in events):
                index["review"].append(f"Página {n} sem texto nativo")
            if not events:
                events.append((0, "text", "_Página sem texto ou imagem detectável. Consultar o PDF._"))
            boundaries = by_page.get(n, [])
            for i, section in enumerate(boundaries):
                y = section["y"]
                if i == 0 and (not chapters or (section["level"] == 1 and y < 220)):
                    y = float("-inf")
                events.append((y - 4, "heading", section))
            for _, kind, value in sorted(events, key=lambda e: e[0]):
                if kind == "heading" and (value["level"] == 1 or not chapters):
                    finish()
                    ident = f"ch-{len(chapters)+1:03d}"
                    chapters.append(dict(id=ident, title=value["title"], path=f"chapters/{ident}.md",
                                         start=n, end=n, sections=[], pages=[]))
                    lines = ["# " + value["title"], ""]
                    last_page = 0
                chapter = chapters[-1]
                if n != last_page:
                    chapter["end"] = n
                    chapter["pages"].append(dict(page=n, line=len(lines)+1, assets=[]))
                    lines.extend([f"[Página {n}](../original.pdf#page={n})", ""])
                    last_page = n
                if kind == "heading":
                    if value["level"] > 1:
                        chapter["sections"].append(dict(**value, line=len(lines)+1))
                        lines.extend(["#" * min(value["level"], 6) + " " + value["title"], ""])
                elif kind == "text":
                    if source.get("id", "").startswith("pix-automatico-faq-participantes-"):
                        value = re.sub(r"(?m)^(\d+\.\d+)\.\s+", r"\n## Pergunta \1\n\n", value)
                    lines.extend([*value.replace("<", "&lt;").splitlines(), ""])
                else:
                    chapter["pages"][-1]["assets"].append(value["path"])
                    lines.extend([f"![Imagem da página {n}](../{value['path']})", ""])
                    if "diagram" in value:
                        lines.extend(["_Diagrama interpretativo. Conferir a figura original._", "", "```mermaid", *diagrams[value["pixel_sha256"]]["mermaid"].splitlines(), "```", ""])
        finish()
        assets = {}
        for chapter in chapters:
            for page in chapter["pages"]:
                for asset in page["assets"]:
                    assets.setdefault(asset, set()).add(page["page"])
        for item in {a["path"]: a for a in cache.values() if a}.values():
            pages = sorted(assets[item["path"]])
            if "diagram" not in item and item["width"] >= 300 and item["height"] >= 160:
                item["diagram_status"] = "revisar" if len(pages) < 4 else "recorrente"
            index["images"].append(dict(**item, pages=pages))
    dump(folder / "index.json", index)
    return index


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify(folder):
    info = load(folder / "index.json")
    if digest((folder / "original.pdf").read_bytes()) != info["sha256"]:
        raise ValueError("PDF divergente")
    pages = set()
    for chapter in info["chapters"]:
        body = (folder / chapter["path"]).read_bytes()
        if digest(body) != chapter["sha256"]:
            raise ValueError(f"Capítulo divergente: {chapter['id']}")
        lines = body.decode("utf-8").splitlines()
        for section in chapter["sections"]:
            if section["title"] not in lines[section["line"] - 1]:
                raise ValueError("Referência de seção inválida")
        for page in chapter["pages"]:
            if not lines[page["line"] - 1].startswith(f"[Página {page['page']}]"):
                raise ValueError("Referência de página inválida")
            pages.add(page["page"])
            for path in page["assets"]:
                if not (folder / path).is_file() or path.encode() not in body:
                    raise ValueError(f"Imagem ausente: {path}")
    if pages != set(range(1, info["pages"] + 1)):
        raise ValueError("Cobertura de páginas incompleta")
    for image in info["images"]:
        if image.get("diagram") and not (folder / image["diagram"]).is_file():
            raise ValueError("Diagrama ausente")
    return info


def fetch_pdf(url, target, previous, old, local_hash):
    """Só envia o validador se a cópia local corresponder à resposta que o originou."""
    state_path = previous.with_name("http.json")
    state = load(state_path) if state_path.is_file() else {}
    headers = []
    if (old and local_hash and url == old["url"] == state.get("url")
            and state.get("sha256") == old["sha256"] == local_hash):
        if state.get("etag"):
            headers = ["-H", "If-None-Match: " + state["etag"]]
        elif state.get("lastModified"):
            headers = ["-H", "If-Modified-Since: " + state["lastModified"]]
    result = subprocess.run(
        ["curl", "-fsS", "--retry", "2", "--max-time", "120", "--max-filesize", "95000000",
         "-H", "Cache-Control: no-cache", *headers, "-o", target,
         "-w", "%{http_code}\n%header{etag}\n%header{last-modified}", url],
        check=True, capture_output=True, text=True)
    status, etag, modified = result.stdout.split("\n")
    if status == "304" and headers:
        return state, False
    if status != "200":
        raise ValueError(f"Resposta HTTP inesperada: {status}")
    return dict(url=url, etag=etag, lastModified=modified, sha256=digest(target.read_bytes())), True


def update(source, diagrams, offline=False, force=False):
    folder = ARCHIVE / source["id"]
    previous = folder / "original.pdf"
    old = load(folder / "index.json") if (folder / "index.json").exists() else None
    local_hash = digest(previous.read_bytes()) if previous.is_file() else None
    with tempfile.TemporaryDirectory(dir=ARCHIVE) as temp:
        staging = Path(temp) / "new"
        staging.mkdir()
        target = staging / "original.pdf"
        if offline:
            state = load(folder / "http.json") if (folder / "http.json").is_file() else None
            downloaded = False
        else:
            state, downloaded = fetch_pdf(source["url"], target, previous, old, local_hash)
        checksum = state["sha256"] if downloaded else local_hash
        if not offline:
            if not downloaded:
                print("HTTP 304 · PDF local reutilizado")
            elif old and checksum == old["sha256"]:
                print("HTTP 200 · SHA-256 inalterado")
            else:
                print("HTTP 200 · PDF novo ou alterado")
        if old and not force and local_hash == checksum:
            same_maps = all((img["pixel_sha256"] in diagrams) == ("diagram" in img)
                            for img in old["images"])
            if (same_maps and old["sha256"] == checksum and old["references"] == source["references"]
                    and old["url"] == source["url"]):
                info = verify(folder)
                if downloaded:
                    dump(folder / "http.json", state)
                return info
        if not downloaded:
            shutil.copyfile(previous, target)
        if state and state["sha256"] == checksum:
            dump(staging / "http.json", state)
        with target.open("rb") as stream:
            signature = stream.read(5)
        if signature != b"%PDF-":
            raise ValueError("Resposta não é um PDF")
        process(staging, source, diagrams)
        info = verify(staging)
        backup = Path(temp) / "old"
        if folder.exists():
            folder.rename(backup)
        try:
            staging.rename(folder)
        except OSError:
            if backup.exists():
                backup.rename(folder)
            raise
        return info


def summary(info):
    return dict(id=info["id"], index=f"{info['id']}/index.json", sha256=info["sha256"],
                references=info["references"], pages=info["pages"], chapters=len(info["chapters"]),
                images=len(info["images"]), diagrams=sum("diagram" in i for i in info["images"]),
                review=info["review"])


PIX = ROOT / "data/pix"


def future_versions(info):
    with pdf.open(ARCHIVE / info["id"] / "original.pdf") as doc:
        for link in doc[0].get_links():
            url = link.get("uri", "")
            if "/versoes_futuras/" in url and url.lower().endswith(".pdf"):
                version = re.search(r"versao([0-9-]+).pdf$", url, re.I)
                label = version[1].replace("-", ".") if version else Path(url).stem
                yield dict(url=url, group="Pix · Versões futuras",
                           name=info["references"][0]["name"] + " · " + label)


def pix_index(results, pix, future):
    shared = {"Manual de Redes do SFN": "manual-de-redes-do-sfn-",
              "Manual de Segurança do SFN": "manual-de-seguranca-do-sfn-",
              "Catálogo de Serviços do SFN": "catalogo-de-servicos-do-sfn-volume-",
              "Manual das Interfaces de Comunicação": "manual-das-interfaces-de-comunicacao-"}
    refs = {}
    for row in pix["shared"]:
        prefix = shared[row["name"]]
        refs[row["name"]] = ["../manuals/" + r["index"] for r in results if r["id"].startswith(prefix)]
    if set(refs) != set(shared) or not all(refs.values()):
        raise ValueError("Verificar referências compartilhadas do Pix")
    for row in sources(pix).values():
        refs[row["references"][0]["name"]] = ["../manuals/" + row["id"] + "/index.json"]
    penalties = next(a for a in pix["acts"] if a["id"] == "resolucao-bcb-507")
    refs["Manual de Penalidades"] = [penalties["markdown"]]
    versions = [dict(**r, index="../manuals/" + r["id"] + "/index.json")
                for r in sources(dict(documents=future)).values()] if future else []
    dump(PIX / "manuals.json", dict(manuals=refs, future=versions))


def full_markdown(info):
    folder = ARCHIVE / info["id"]
    parts = ["# " + info["references"][0]["name"], f"[Fonte oficial]({info['url']})"]
    for chapter in info["chapters"]:
        body = (folder / chapter["path"]).read_text(encoding="utf8")
        body = re.sub(r"(?m)^(#+) ", r"#\1 ", body)
        parts.append(body.replace("](../", "](").strip())
    (folder / "completo.md").write_text("\n\n".join(parts) + "\n", encoding="utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Usa os PDFs locais")
    parser.add_argument("--force", action="store_true", help="Refaz a conversão mesmo sem alteração do PDF")
    args = parser.parse_args()
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    diagrams = load(TOOLS / "diagrams.json")
    results = []
    failures = []
    pix = load(PIX / "index.json")
    direct = {r["url"] for r in pix["documents"]}
    automatico = load(PIX / "automatico.json")["documents"]
    documents = load(CATALOG)["documents"] + pix["documents"] + automatico
    queue = list(sources(dict(documents=documents)).values())
    seen = {r["url"] for r in queue}
    future = []
    for source in queue:
        try:
            info = update(source, diagrams, args.offline, args.force)
            if any(row["url"] == source["url"] for row in automatico):
                full_markdown(info)
            print(source["id"], info["pages"], flush=True)
            if source["url"] in direct:
                for row in future_versions(info):
                    if row["url"] not in seen:
                        queue.extend(sources(dict(documents=[row])).values())
                        seen.add(row["url"])
                        future.append(row)
        except Exception as error:
            failures.append(f"{source['id']}: {error}")
            print(failures[-1], flush=True)
            if not (ARCHIVE / source["id"] / "index.json").exists():
                continue
            info = verify(ARCHIVE / source["id"])
        results.append(summary(info))
    if failures:
        raise SystemExit("\n".join(failures))
    pix_index(results, pix, future)
    dump(ARCHIVE / "index.json", {"documents": results})
    pending = []
    for entry in results:
        for image in load(ARCHIVE / entry["index"])["images"]:
            if image.get("diagram_status") == "revisar":
                pending.append(dict(document=entry["id"], **image))
    dump(ARCHIVE / "review.json", pending)


if __name__ == "__main__":
    main()
