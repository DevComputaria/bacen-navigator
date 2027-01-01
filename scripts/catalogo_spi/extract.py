"""Materializa o pacote SPI 5.13.2 a partir do ZIP oficial ou de uma cópia local."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import openpyxl
import pymupdf
import yaml

VERSION = "5.13.2"
BASE = Path(__file__).resolve().parents[2] / "data/spi" / VERSION
URL = f"https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/spi.{VERSION}.zip"
KEYS = "nivel elemento nome_br mult_iso mult_br ou_br tipo tamanho_br definicao comentarios regra_br".split()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=115), encoding="utf8")


def rows(sheet):
    return [dict(linha=i, valores=list(row)) for i, row in enumerate(sheet.values, 1)
            if any(v is not None for v in row)]


def resolve(fields, suffix):
    # A planilha omite o atributo monetário e abrevia o ramo de identificação REDA.
    attr = "/@Ccy" if suffix.endswith("/Ccy") else ""
    suffix = suffix.removesuffix("/Ccy")
    paths = [f["xml"] + attr for f in fields if ("/" + f["caminho"]).endswith("/" + suffix)]
    if not paths and suffix.endswith("/PrtryId/Issr"):
        expanded = suffix.replace("/PrtryId/", "/Id/Id/PrtryId/")
        paths = [f["xml"] for f in fields if f["caminho"].endswith("/" + expanded)]
    if len(paths) != 1:
        raise ValueError((suffix, paths))
    return paths


def parse(book, code, groups=()):
    keys = KEYS if code != "head.001" else KEYS[:3] + ["mult"] + KEYS[6:]
    fields, domains, path = [], [], []
    sheet = book[code]
    if sheet.max_column != len(keys):
        raise ValueError(code)
    for n, row in enumerate(list(sheet.values)[1:], 2):
        field = dict(zip(keys, row, strict=True))
        level = field["nivel"] = int(row[0])
        if level > len(path):
            raise ValueError((code, n))
        tag = re.search(r"<([^>]+)>", row[1])[1]
        path = path[:level] + [tag]
        xml = "/".join(t for t in path if t not in groups) if tag not in groups else None
        fields.append(dict(linha=n, caminho="/".join(path), xml=xml, **field))
    if "Tabela de Domínios" in book:
        parent = None
        for n, row in enumerate(list(book["Tabela de Domínios"].values)[2:], 3):
            ref, value, name, description, comment, source = row
            if ref:
                parent = ref
            suffix = "/".join(re.findall(r"<([^>]+)>", parent))
            paths = resolve(fields, suffix)
            domains.append(dict(linha=n, elemento=parent, caminhos=paths, codigo=value, nome=name,
                                descricao=description, comentarios=comment, fonte=source))
    other = {s.title: rows(s) for s in book if s.title not in (code, "Tabela de Domínios")}
    return dict(campos=fields, dominios=domains, outras_abas=other)


def extract(raw, root):
    manifest = dict(catalogo=VERSION, publicado="2026-10-02", origem=URL,
                    sha256=sha256(raw).hexdigest(), arquivos={}, mensagens={})
    schemas = {}
    with ZipFile(BytesIO(raw)) as archive:
        for member in sorted(archive.namelist()):
            if member.endswith("/"):
                continue
            name = member.removeprefix(f"v{VERSION}/")
            file = root / name
            if not file.resolve().is_relative_to(root.resolve()) or name == member:
                raise ValueError(member)
            data = archive.read(member)
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
            manifest["arquivos"][name] = sha256(data).hexdigest()
            if name.endswith(".xsd"):
                schema = ET.fromstring(data)
                code, version = file.stem.split(".spi.")
                schemas[code] = dict(versao_spi=version, xsd=name, namespace=schema.attrib["targetNamespace"])
                for el in schema.findall(".//{*}element"):
                    if el.get("name") in ("Document", "AppHdr") and el.get("type", "").startswith("SPI."):
                        iso = el.get("type")[4:]
                        key = iso[:8]
                        info = schemas.setdefault(key, {})
                        if info.setdefault("iso20022", iso) != iso:
                            raise ValueError(iso)
    manifest["assinatura"] = schemas.pop("xmldsig")
    for key, meta in sorted(schemas.items()):
        slug = key.replace(".", "")
        src = f"xlsx/{slug.upper()}.xlsx"
        book = openpyxl.load_workbook(root / src)
        if "xsd" in meta:
            schema = ET.parse(root / meta["xsd"])
            meta["grupos_xsd"] = [g.get("name") for g in schema.findall("{*}group")]
        parsed = parse(book, key, meta.get("grupos_xsd", []))
        out = f"mensagens/{key}.yaml"
        examples = [n for n in manifest["arquivos"] if n.startswith(f"exemplos/{slug}/")]
        manifest["mensagens"][key] = dict(**meta, planilha=src, yaml=out, exemplos=examples,
                                         campos=len(parsed["campos"]), dominios=len(parsed["dominios"]))
        write(root / out, dict(id=f"spi:{VERSION}:{key}", planilha=src, **meta, **parsed))
    diff, = root.glob("notasVersaoDiff/*.xlsx")
    changes = openpyxl.load_workbook(diff)
    write(root / "alteracoes.yaml", {s.title: rows(s) for s in changes})
    with pymupdf.open(root / "NotasDeVersao.pdf") as doc:
        pages = [f"## Página {p.number + 1}\n\n" + "\n".join(
            line.rstrip() for line in p.get_text().splitlines()).strip() for p in doc]
    (root / "historico.md").write_text("\n\n".join(pages) + "\n", encoding="utf8")
    manifest["historico"] = dict(pdf="NotasDeVersao.pdf", markdown="historico.md",
                                 comparativo=diff.relative_to(root).as_posix(), yaml="alteracoes.yaml",
                                 anterior="5.13.1", mensagens=changes.sheetnames[1:])
    write(root / "manifest.yaml", manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", type=Path)
    args = parser.parse_args()
    extract(args.zip.read_bytes() if args.zip else urlopen(URL, timeout=90).read(), BASE)
