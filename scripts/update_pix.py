"""Catálogo temático da página Normas sobre o Pix, separado do feed anual."""

import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.parse import urlencode, urljoin, urlsplit

if __package__:
    from . import extract_bacen_texts as norms
else:
    import extract_bacen_texts as norms

PAGE = "https://www.bcb.gov.br/estabilidadefinanceira/pix-normas"
API = PAGE.replace("/estabilidadefinanceira/", "/api/paginasite/sitebcb/estabilidadefinanceira/")
ROOT = Path(__file__).resolve().parents[1] / "data/pix"
TYPES = {"Resolução BCB": "resolucao-bcb", "Instrução Normativa BCB": "in-bcb"}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.url = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.url = urljoin(PAGE, dict(attrs).get("href", ""))
            self.label = []

    def handle_data(self, data):
        if self.url:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.url:
            self.rows.append((" ".join("".join(self.label).replace("\u200b", "").split()), self.url))
            self.url = None


class PixPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.docs = {}
        self.acts = {}
        self.shared = []

    def handle_starttag(self, tag, attrs):
        if tag != "bcb-accordion-page":
            return
        fields = dict(attrs)
        group = fields["[card_header]"].strip("'")
        links = Links()
        links.feed(fields["[card_body]"].strip("'").replace('\\"', '"'))
        for name, url in links.rows:
            parsed = urlsplit(url)
            if parsed.scheme != "https" or parsed.netloc not in ("www.bcb.gov.br", "bcb.gov.br"):
                raise ValueError(f"Origem não reconhecida: {url}")
            if parsed.path.startswith("/content/") and parsed.path.lower().endswith(".pdf"):
                self.docs[url] = dict(name=name, group=f"Pix · {group}", url=url)
            elif parsed.path == "/estabilidadefinanceira/comunicacaodados":
                self.shared.append(dict(name=name, url=url))
            elif parsed.path == "/estabilidadefinanceira/exibenormativo":
                kind, number = norms.api_parameters({"link": url})
                if kind not in TYPES or not re.fullmatch("[0-9]+", number):
                    raise ValueError(f"Tipo ou número não reconhecido: {url}")
                key = f"{TYPES[kind]}-{number}"
                link = urljoin(PAGE, parsed.path) + "?" + urlencode({"tipo": kind, "numero": number})
                item = self.acts.setdefault(key, dict(id=key, nome=name, link=link, groups=[]))
                if group not in item["groups"]:
                    item["groups"].append(group)
            else:
                raise ValueError(f"Verificar novo link: {url}")


def catalog(html):
    page = PixPage()
    page.feed(html)
    page.close()
    if not page.docs or "resolucao-bcb-1" not in page.acts or not any(k.startswith("in-bcb-") for k in page.acts):
        raise ValueError("Catálogo Pix incompleto")
    return dict(source=PAGE, documents=list(page.docs.values()), shared=page.shared, acts=list(page.acts.values()))


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def archive_act(row, root):
    kind, number = norms.api_parameters(row)
    doc = norms.extract_item(row, 0, "", 45, 3)
    content = doc["conteudo"]
    if not content["texto"].strip():
        raise ValueError(f"Texto ausente para {row['id']}")
    if content["tipo"] != kind or str(content["numero"]) not in (number, number + ".0"):
        raise ValueError(f"Identidade divergente para {row['id']}")
    doc["ano"] = int(content["data"][:4])
    for key in ("data_feed", "extraido_em", "verificado_em"):
        doc.pop(key)
    md = norms.markdown_document(doc)
    directory = root / "normas" / row["id"]
    save(directory / "normativa.json", doc)
    (directory / "normativa.md").write_text(md, encoding="utf-8")
    return dict(**row, year=doc["ano"], version=content["versao"], revoked=content["revogado"],
                cancelled=content["cancelado"], markdown=f"normas/{row['id']}/normativa.md",
                json=f"normas/{row['id']}/normativa.json", sha256=hashlib.sha256(md.encode()).hexdigest())


def main():
    data = catalog(norms.fetch_json(API, 45, 3)["conteudo"])
    for i, row in enumerate(data["acts"]):
        print(row["id"], flush=True)
        data["acts"][i] = archive_act(row, ROOT)
        time.sleep(0.5)
    save(ROOT / "index.json", data)


if __name__ == "__main__":
    main()
