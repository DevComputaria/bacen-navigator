"""Coleta a série pública Informe SPI e preserva as revisões no Git."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "scripts/spi"
ARCHIVE = ROOT / "src/informes-spi"
BASE = "https://www.bcb.gov.br/content/estabilidadefinanceira/informesspi/"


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


def extract(pdf, number, year):
    output = pdf.with_suffix(".txt")
    subprocess.run([TOOLS / "node_modules/.bin/lit", "parse", pdf, "--no-ocr",
                    "--format", "text", "-o", output], check=True, timeout=90)
    text = output.read_text(encoding="utf-8")
    match = re.search(r"Informe\s+SPI\s*[-–—]?\s*(\d+)\s*/\s*(\d{4}),?\s+de\s+(\d{1,2}/\d{1,2}/(?:\d{4}|\d{2}))\b",
                      text[:1200], re.I)
    if not match or (int(match[1]), int(match[2])) != (number, year):
        raise ValueError("Identificação do informe ausente ou divergente")
    fmt = "%d/%m/%Y" if len(match[3].split("/")[-1]) == 4 else "%d/%m/%y"
    date = datetime.strptime(match[3], fmt).date()
    if date.year != year:
        raise ValueError("Ano da data divergente")
    text = "\n".join(line.rstrip() for line in text.splitlines())
    return date.isoformat(), re.sub(r"\n{3,}", "\n\n", text.strip()) + "\n"


def collect(year, limit=None, archive=ARCHIVE, pause=0.6):
    directory = archive / str(year)
    index = directory / "index.json"
    items = {item["number"]: item for item in json.loads(index.read_text())} if index.exists() else {}
    links = json.loads((TOOLS / "links.json").read_text()).get(str(year), {})
    last = max([0, *items, *map(int, links)])
    end = limit or max(30, last + 8)
    errors = []
    for number in range(1, end + 1):
        name = f"InformeSPI-{number:03d}-{year}"
        url = links.get(str(number), BASE + name + ".pdf")
        old = items.get(number)
        time.sleep(pause)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                pdf = Path(tmp) / (name + ".pdf")
                if not download(url, pdf):
                    if old or str(number) in links:
                        raise ValueError("PDF anteriormente conhecido indisponível")
                    continue
                digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
                target = directory / pdf.name
                txt = target.with_suffix(".txt")
                if (old and old["sha256"] == digest and old["url"] == url and txt.is_file()
                        and target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == digest):
                    continue
                date, text = extract(pdf, number, year)
                directory.mkdir(parents=True, exist_ok=True)
                target.write_bytes(pdf.read_bytes())
                txt.write_text(text, encoding="utf-8")
                items[number] = dict(number=number, title=f"Informe SPI {number:03d}/{year}",
                                     date=date, url=url, pdf=target.name, text=txt.name, sha256=digest)
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            errors.append(f"{name}: {exc}")
    archive.mkdir(parents=True, exist_ok=True)
    if items:
        records = sorted(items.values(), key=lambda item: (item["date"], item["number"]), reverse=True)
        index.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n")
    years = sorted(int(p.parent.name) for p in archive.glob("20??/index.json"))
    (archive / "years.json").write_text(json.dumps(years) + "\n")
    print(f"{year}: {len(items)} informes arquivados, {len(errors)} erros")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", type=int)
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    current = datetime.now(ZoneInfo("America/Sao_Paulo")).year
    years = [args.year] if args.year else [current, current - 1]
    failures = []
    for year in years:
        failures.extend(collect(year, args.limit))
    if failures:
        raise SystemExit("\n".join(failures))
