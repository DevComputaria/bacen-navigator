"""Coleta os Informes SPI e STR e preserva as revisões no Git."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "scripts/spi"
ARCHIVE = ROOT / "src/informes-spi"
LISTS = {
    "SPI": "2ce7ab01-23d2-46bd-8f8e-e14888661cd5",
    "STR": "acc99ae3-5bc8-417a-a505-c9818d4486a5",
}


def catalog(series, year):
    url = ("https://www.bcb.gov.br/api/servico/sitebcb/cronologicodados"
           f"?tronco=estabilidadefinanceira&guidLista={LISTS[series]}&ano={year}"
           "&ordem=DataReferencia%20desc,%20Title%20asc")
    result = subprocess.run(["curl", "-fsS", "--retry", "2", "--max-time", "45", url],
                            capture_output=True, check=True)
    return parse_catalog(json.loads(result.stdout)["conteudo"], series, year)


def parse_catalog(records, series, year):
    links = {}
    for record in records:
        path = record["Url"]
        if not path.lower().endswith(".pdf"):
            continue
        # O título do STR 021/2025 traz 2005. Confira o arquivo e o cabeçalho.
        match = re.search(rf"Informe[ _-]*{series}[ _-]*(\d+)[ _-]+{year}\b", path, re.I)
        if not match:
            raise ValueError(f"Nome inesperado no catálogo: {path}")
        number = int(match[1])
        reference = datetime.fromisoformat(record["dataReferencia"]).date()
        if reference.year != year:
            raise ValueError(f"Data divergente para {path}")
        links.setdefault(number, ("https://www.bcb.gov.br" + quote(path), reference.isoformat()))
    return links


def download(url, target):
    if not re.fullmatch(r"https://(?:www\.)?bcb\.gov\.br/content/[\w./%-]+\.pdf", url, re.I):
        raise ValueError("URL fora do acervo público do BCB")
    result = subprocess.run([
        "curl", "--silent", "--show-error", "--retry", "2", "--max-time", "45",
        "--max-filesize", "20971520", "--output", str(target), "--write-out", "%{http_code}", url
    ], capture_output=True, text=True, check=True)
    if result.stdout == "404":
        return False
    if result.stdout != "200" or not target.read_bytes().startswith(b"%PDF-"):
        raise ValueError(f"Resposta inválida do BCB (HTTP {result.stdout})")
    return True


def extract_assets(pdf):
    """Preserva imagens raster e suas transparências, agrupadas por página."""
    from pypdf import PdfReader

    assets = {}
    for page_no, page in enumerate(PdfReader(pdf).pages, 1):
        for index, image in enumerate(page.images, 1):
            path = Path("assets") / pdf.stem / f"p{page_no:03d}-{index:03d}.png"
            output = pdf.parent / path
            output.parent.mkdir(parents=True, exist_ok=True)
            image.image.convert("RGBA").save(output, "PNG")
            assets[path.as_posix()] = f"Página {page_no}, imagem {index}"
    return assets


def markdown_document(name, date, url, body, assets, ocr):
    lines = [f"# {name}", "", f"{date} · [PDF no BCB]({url})", ""]
    if ocr:
        lines.extend(["> Texto obtido por OCR. Confira os dados no PDF original.", ""])
    lines.append(body.strip())
    if assets:
        lines.extend(["", "## Imagens do informe"])
        for path, label in assets.items():
            lines.extend(["", f"![{label}]({path})"])
    return "\n".join(lines) + "\n"


def extract(pdf, number, year, series="SPI", reference=None):
    output = pdf.with_suffix(".md")
    def parse(*flags):
        subprocess.run([TOOLS / "node_modules/.bin/lit", "parse", pdf, *flags,
                        "--format", "markdown", "--keep-headers-footers",
                        "--image-mode", "off", "-o", output], check=True, timeout=90)
        return output.read_text(encoding="utf-8")

    text = parse("--no-ocr")
    ocr = len(re.sub(r"--- Page \d+ ---", "", text).strip()) < 40
    if ocr:
        text = parse("--ocr-backend", "tesseract", "--ocr-language", "por")
    header = re.sub(r"[*_#]|<[^>]+>", "", text[:1600])
    match = re.search(r"Informe\s+" + series + r"\s*[-–—]?\s*(\d+)\s*/\s*(\d{4}),?\s+de\s+(\d{1,2}/\d{1,2}/(?:\d{4}|\d{2}))\b",
                      header, re.I)
    text = "\n".join(line.rstrip() for line in text.splitlines())
    text = re.sub(r"\n{3,}", "\n\n", text.strip()) + "\n"
    if not match and series == "STR" and reference and "Banco Central do Brasil" in header:
        if not re.search(r"Informe\s*(?:SPI|STR)\s*[-–—]?\s*\d+", header, re.I):
            return reference, text, ocr
    if not match or (int(match[1]), int(match[2])) != (number, year):
        raise ValueError("Identificação do informe ausente ou divergente")
    fmt = "%d/%m/%Y" if len(match[3].split("/")[-1]) == 4 else "%d/%m/%y"
    date = datetime.strptime(match[3], fmt).date()
    if date.year != year:
        raise ValueError("Ano da data divergente")
    return date.isoformat(), text, ocr


def collect(year, limit=None, archive=None, pause=0.6, series="SPI"):
    archive = archive or ROOT / "src" / f"informes-{series.lower()}"
    directory = archive / str(year)
    index = directory / "index.json"
    items = {item["number"]: item for item in json.loads(index.read_text())} if index.exists() else {}
    links = catalog(series, year)
    if series == "SPI":
        extra = json.loads((TOOLS / "links.json").read_text()).get(str(year), {})
        links.update({int(k): (v, None) for k, v in extra.items()})
    errors = []
    for number, (url, reference) in sorted(links.items()):
        if limit and number > limit:
            continue
        name = f"Informe{series}-{number:03d}-{year}"
        old = items.get(number)
        time.sleep(pause)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                pdf = Path(tmp) / (name + ".pdf")
                if not download(url, pdf):
                    raise ValueError("PDF listado indisponível")
                digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
                target = directory / pdf.name
                md = target.with_suffix(".md")
                if (old and old["sha256"] == digest and old["url"] == url and md.is_file()
                        and old.get("text") == md.name and "assets" in old
                        and all((directory / path).is_file() for path in old["assets"])
                        and target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == digest):
                    continue
                date, text, ocr = extract(pdf, number, year, series, reference)
                try:
                    assets = extract_assets(pdf)
                except Exception as exc:
                    raise ValueError(f"Erro ao extrair imagens: {exc}") from exc
                title = f"Informe {series} {number:03d}/{year}"
                document = markdown_document(title, date, url, text, assets, ocr)
                directory.mkdir(parents=True, exist_ok=True)
                for path in assets:
                    (directory / path).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(pdf.parent / path, directory / path)
                target.write_bytes(pdf.read_bytes())
                md.write_text(document, encoding="utf-8")
                for stale in set((old or {}).get("assets", [])) - assets.keys():
                    if re.fullmatch(rf"assets/{name}/p[0-9]+-[0-9]+\.png", stale):
                        (directory / stale).unlink(missing_ok=True)
                target.with_suffix(".txt").unlink(missing_ok=True)
                items[number] = dict(number=number, title=title,
                                     date=date, url=url, pdf=target.name, text=md.name, assets=list(assets), sha256=digest)
                if ocr:
                    items[number]["ocr"] = True
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            errors.append(f"{name}: {exc}")
    archive.mkdir(parents=True, exist_ok=True)
    if items:
        records = sorted(items.values(), key=lambda item: (item["date"], item["number"]), reverse=True)
        index.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n")
    years = sorted(int(p.parent.name) for p in archive.glob("20??/index.json"))
    (archive / "years.json").write_text(json.dumps(years) + "\n")
    print(f"{series} {year}: {len(items)} informes arquivados, {len(errors)} erros")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", type=int)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--series", choices=LISTS)
    args = parser.parse_args()
    current = datetime.now(ZoneInfo("America/Sao_Paulo")).year
    years = [args.year] if args.year else [current, current - 1]
    failures = []
    for year in years:
        for series in [args.series] if args.series else LISTS:
            try:
                failures.extend(collect(year, args.limit, series=series))
            except (KeyError, TypeError, ValueError, OSError, subprocess.SubprocessError) as exc:
                failures.append(f"{series} {year}: {exc}")
    if failures:
        raise SystemExit("\n".join(failures))
