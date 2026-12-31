"""Registra diariamente os documentos e prazos publicados na página do BCB."""

import json
import re
import subprocess
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
PAGE = "https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados"
API = PAGE.replace("/estabilidadefinanceira/", "/api/paginasite/sitebcb/estabilidadefinanceira/")
ZONE = ZoneInfo("America/Sao_Paulo")


def clean(value):
    return " ".join(re.sub(r"[\u200b-\u200d\ufeff\xad]", "", value).split())


class Communications(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headings = {}
        self.buffers = {}
        self.documents = []
        self.notices = []
        self.href = ""

    def handle_starttag(self, tag, attrs):
        if tag in ("h2", "h3", "h4", "li", "a"):
            self.buffers[tag] = []
        if tag == "a":
            self.href = urljoin(PAGE, dict(attrs).get("href") or "")
        if tag == "br":
            self.handle_data(" ")

    def handle_data(self, data):
        for parts in self.buffers.values():
            parts.append(data)

    def handle_endtag(self, tag):
        if tag not in self.buffers:
            return
        text = clean("".join(self.buffers.pop(tag)))
        if tag.startswith("h"):
            level = int(tag[1])
            self.headings = {k: v for k, v in self.headings.items() if k < level}
            self.headings[level] = text
        elif tag == "a":
            url = urlsplit(self.href)
            if (url.scheme == "https" and url.netloc in ("www.bcb.gov.br", "bcb.gov.br")
                    and url.path.startswith("/content/") and text):
                self.documents.append(dict(group=self.group(), name=text, url=self.href))
        elif tag == "li" and text and self.version() and not re.search(r"revogad|cancelad", self.headings[4], re.I):
            self.add_notice(text)

    def version(self):
        return re.match(r"Versão\s+([\d.]+)", self.headings.get(4, ""), re.I)

    def group(self):
        if self.version():
            return "Catálogo SFN · " + self.version()[1]
        if self.headings.get(3, "").startswith("Pix"):
            return "Pix e SPI"
        return self.headings.get(4) or self.headings.get(3) or self.headings.get(2, "Outros")

    def add_notice(self, text):
        match = re.search(r":\s*(\d{1,2}/\d{1,2}/\d{4})\b", text)
        if not match and not re.search(r"a definir|oportunamente", text, re.I):
            return
        date = datetime.strptime(match[1], "%d/%m/%Y").date().isoformat() if match else None
        label = clean(text[:match.start()] + " " + text[match.end():]) if match else text
        self.notices.append(dict(kind="Catálogo SFN", version=self.version()[1],
                                 date=date, name=label, reference=self.headings[4], url=PAGE))


def parse_page(html):
    parser = Communications()
    parser.feed(html)
    parser.close()
    groups = {doc["group"] for doc in parser.documents}
    if ("Pix e SPI" not in groups or not any(g.startswith("Catálogo SFN") for g in groups)
            or not any(n["date"] for n in parser.notices)):
        raise ValueError("Página incompleta ou estrutura do BCB alterada. Captura anterior preservada.")
    return {"documents": parser.documents, "notices": parser.notices}


def changes(previous, current):
    result = []
    for field in ("documents", "notices"):
        for action, left, right in (("Removido", previous, current), ("Incluído", current, previous)):
            for item in left[field]:
                if item not in right[field]:
                    result.append({"action": action, **item})
    return result


def save(html, now, root=ROOT):
    parsed = parse_page(html)
    day = now.astimezone(ZONE).date().isoformat()
    latest = root / "src/communications.json"
    history = root / "data/communications" / day[:4] / f"{day}.json"
    previous = json.loads(latest.read_text(encoding="utf-8")) if latest.exists() else {}
    delta = changes(previous, parsed) if previous else []
    snapshot = {"date": day, "source": PAGE, **parsed}
    last_change = {"date": day, "items": delta} if delta else previous.get("lastChange")
    for path, data in [(history, snapshot), (latest, dict(snapshot, lastChange=last_change))]:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return delta


if __name__ == "__main__":
    response = subprocess.run(["curl", "-fsS", "--max-time", "60", "--retry", "3", API],
                              capture_output=True, check=True)
    delta = save(json.loads(response.stdout)["conteudo"], datetime.now(ZONE))
    if delta:
        print(f"::warning::Página de comunicação do BCB alterada. {len(delta)} diferenças no Navigator.")
