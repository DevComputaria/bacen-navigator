"""Documenta a especificação pública do DICT sem chamar as operações da API."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.request import urlopen
from xml.etree import ElementTree as ET

URL = "https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html"
LOG = URL.rsplit("/", 1)[0] + "/changelog.html"
ROOT = Path(__file__).resolve().parents[2] / "data/dict"


def save(file, value):
    file.parent.mkdir(parents=True, exist_ok=True)
    if file.suffix == ".json":
        value = json.dumps(value, ensure_ascii=False, indent=2)
    if file.suffix == ".md":
        value = "\n".join(line.rstrip() for line in value.splitlines()).strip()
    file.write_text(value.rstrip("\n") + "\n", encoding="utf8")


def resolve(spec, node):
    if "$ref" not in node:
        return node
    _, components, group, name = node["$ref"].split("/")
    if components != "components":
        raise ValueError(node["$ref"])
    return spec[components][group][name]


def fields(spec, schema, path="", branch="", seen=()):
    ref = schema.get("$ref")
    if ref and ref in seen:
        raise ValueError(f"Referência circular em {path}")
    node = resolve(spec, schema)
    seen = seen + (ref,) if ref else seen
    for key in ("allOf", "oneOf", "anyOf"):
        for i, variant in enumerate(node.get(key, []), 1):
            label = branch if key == "allOf" else f"{branch} {key} {variant.get('title', i)}".strip()
            yield from fields(spec, variant, path, label, seen)
    for name, item in node.get("properties", {}).items():
        current = path + "/" + name
        yield dict(campo=current, obrigatorio=name in node.get("required", []),
                   variante=branch, esquema=item)
        yield from fields(spec, item, current, branch, seen)
    if "items" in node:
        yield from fields(spec, node["items"], path + "[]", branch, seen)


def xml_paths(element, parent=""):
    path = parent + "/" + element.tag.split("}")[-1]
    yield path
    for attr in element.attrib:
        yield path + "/@" + attr.split("}")[-1]
    for child in element:
        yield from xml_paths(child, path)


def policies(text):
    table = text.split("## Limitação de requisições")[1].split("### Regras de contagem")[0]
    result = {}
    for line in table.splitlines():
        if re.match(r"^\|\s*[A-Z_]+\s*\|", line):
            name, scope, ops, rate, capacity = (s.strip() for s in line.strip("| ").split("|"))
            result[name] = dict(escopo=scope, operacoes=[x.strip() for x in ops.split(",")],
                                reposicao=rate, capacidade=capacity)
    if not result:
        raise ValueError("Tabela de políticas ausente")
    return result


def changelog(source):
    text = source.split("<body>")[1].split("</body>")[0]
    text = re.sub(r"<h([123])[^>]*>", lambda m: "\n" + "#" * int(m[1]) + " ", text)
    return html.unescape(re.sub(r"<[^>]+>", "", text.replace("<li>", "- ")))


def table_cell(s):
    return html.escape(str(s), quote=False).replace("|", "&#124;").replace("\n", "<br>")


def operation(spec, folder, item, method, path, rules):
    op = item[method]
    key = op["operationId"]
    if not re.fullmatch("[a-zA-Z0-9_-]+", key):
        raise ValueError(key)
    directory = folder / "operacoes" / key
    params = {(p["in"], p["name"]): p for p in item.get("parameters", []) + op.get("parameters", [])}
    matches = [name for name, policy in rules.items() if key in policy["operacoes"]]
    record = dict(id=key, metodo=method.upper(), caminho=path, grupo=op["tags"][0],
                  obsoleto=op.get("deprecated", False), politicas=matches,
                  markdown=f"operacoes/{key}/README.md", contrato=f"operacoes/{key}/contrato.json")
    contract = dict(**record, servidores=op.get("servers", spec["servers"]),
                    parametros=list(params.values()), corpos={})
    lines = [f"# {op['summary']}", f"`{method.upper()} {path}` · [BCB]({URL}#operation/{key}) · [Contrato](contrato.json)",
             "**Operação obsoleta segundo o BCB.**" if record["obsoleto"] else "",
             op["description"], "## Servidores",
             "\n".join(f"- {srv['description']} · `{srv['url']}`" for srv in contract["servidores"]),
             "## Políticas", ", ".join(matches) or "Sem associação literal na tabela oficial. Consultar o backlog.",
             "[Regras e limites](../../politicas.md)", "## Parâmetros"]
    if not params:
        lines.append("Sem parâmetros declarados.")
    for (location, name), p in params.items():
        lines.append(f"- `{location}` · `{name}` · {'obrigatório' if p.get('required') else 'opcional'} · "
                     + p.get("description", "") + " `" + json.dumps(p.get("schema"), ensure_ascii=False) + "`")
    for status, raw in [("request", op.get("requestBody", {})), *op["responses"].items()]:
        body = resolve(spec, raw)
        lines.append("## Requisição" if status == "request" else f"## Resposta HTTP {status}")
        lines.append(body.get("description", ""))
        if not body.get("content"):
            lines.append("Sem corpo documentado.")
        entry = contract["corpos"][status] = dict(metadados={k: v for k, v in body.items() if k != "content"}, formatos={})
        for media, payload in body.get("content", {}).items():
            schema = payload["schema"]
            model = schema["$ref"].split("/")[-1]
            data = entry["formatos"][media] = dict(modelo=model, exemplos=[])
            lines.append(f"`{media}` · [Estrutura de {model}](../../modelos/{model}.md)")
            for i, (name, example) in enumerate(payload["examples"].items(), 1):
                xml = example["value"].strip()
                root = ET.fromstring(xml)
                file = f"{status}-{i}.xml"
                save(directory / file, xml)
                data["exemplos"].append(dict(nome=name, arquivo=file, raiz=root.tag,
                                              caminhos=sorted(set(xml_paths(root)))))
                lines.append(f"[Exemplo {name}]({file})\n\n```xml\n{xml}\n```")
    save(directory / "contrato.json", contract)
    save(directory / "README.md", "\n\n".join(lines))
    return record


def generate(spec, log, folder):
    save(folder / "openapi.json", spec)
    (folder / "changelog.html").write_text(log, encoding="utf8")
    save(folder / "historico.md", changelog(log))
    desc = spec["info"]["description"]
    rules = policies(desc)
    save(folder / "politicas.json", rules)
    save(folder / "politicas.md", desc.replace("(changelog.html)", "(historico.md)"))
    for tag in spec["tags"]:
        save(folder / "grupos" / (tag["name"] + ".md"), "# " + tag["name"] + "\n\n" + tag["description"])
    for name, schema in spec["components"]["schemas"].items():
        lines = [f"# {name}", "", schema.get("description", ""), "",
                 "Caminhos lógicos do OpenAPI. A obrigatoriedade se aplica ao objeto pai dentro de cada variante.", "",
                 "| Campo | Obrigatório | Variante | Tipo e restrições | Descrição |",
                 "| --- | --- | --- | --- | --- |"]
        for field in fields(spec, schema):
            prop = resolve(spec, field["esquema"])
            details = {k: v for k, v in prop.items() if k not in
                       ("properties", "description", "required", "example", "allOf", "oneOf", "items")}
            lines.append("| " + " | ".join(map(table_cell, [field["campo"], "Sim" if field["obrigatorio"] else "Não",
                         field["variante"], json.dumps(details, ensure_ascii=False), prop.get("description", "")])) + " |")
        lines.extend(["", "## Esquema original", "", "```json", json.dumps(schema, indent=2, ensure_ascii=False), "```"])
        save(folder / "modelos" / (name + ".md"), "\n".join(lines))
    records = [operation(spec, folder, item, method, path, rules)
               for path, item in spec["paths"].items() for method in item if method != "parameters"]
    ids = {r["id"] for r in records}
    if not records or len(ids) != len(records):
        raise ValueError("Operações ausentes ou duplicadas")
    missing = sorted({k for p in rules.values() for k in p["operacoes"]} - ids)
    pending = [r["id"] for r in records if not r["politicas"]]
    obsolete = [r["id"] for r in records if r["obsoleto"]]
    save(folder / "backlog.md", "\n".join([
        "# Backlog de revisão do Navigator", "",
        "A documentação consultada publica um [histórico](historico.md). As tarefas abaixo são do projeto.", "",
        "- [ ] Confirmar com o BCB os nomes da tabela de políticas sem operationId correspondente. " + ", ".join(missing) + ".",
        "- [ ] Verificar se POLICIES_READ e POLICIES_LIST correspondem a getPolicy e bucketStates. A associação ainda é uma hipótese.",
        "- [ ] Conferir os pares listInfractionReports/listInfractionReport e listRefunds/listRefund antes de associar limites.",
        "- [ ] Confirmar os limites das operações sem associação literal. A ausência na tabela não implica uso ilimitado.",
        *[f"  - [{k}](operacoes/{k}/README.md)" for k in pending],
        "- [ ] Revisar a migração das operações marcadas como obsoletas antes de modelar novos fluxos.",
        *[f"  - [{k}](operacoes/{k}/README.md)" for k in obsolete],
        "- [ ] Correlacionar FundsRecovery com o capítulo 20 do Manual Operacional do DICT e o art. 78-N do Regulamento do Pix."
    ]))
    save(folder / "manifest.json", dict(versao=spec["info"]["version"], fonte=URL, historico=LOG,
         sha256_openapi=hashlib.sha256((folder / "openapi.json").read_bytes()).hexdigest(),
         servidores=spec["servers"], operacoes=records, politicas_sem_operacao=missing))
    lines = ["# DICT " + spec["info"]["version"], "",
             f"[BCB]({URL}) · [OpenAPI](openapi.json) · [Manifesto](manifest.json) · [Políticas e erros](politicas.md) · [Histórico](historico.md) · [Backlog](backlog.md)", "",
             "Os contratos JSON listam parâmetros, respostas, exemplos e caminhos XML observados. Os modelos incluem campos opcionais e variantes da especificação.", ""]
    for tag in spec["tags"]:
        name = tag["name"]
        lines.extend([f"## [{tag.get('x-displayName', name)}](grupos/{name}.md)", ""])
        for r in records:
            if r["grupo"] == name:
                lines.append(f"- [{r['id']}]({r['markdown']}) · `{r['metodo']} {r['caminho']}`" +
                             (" · obsoleta" if r["obsoleto"] else ""))
        lines.append("")
    save(folder / "README.md", "\n".join(lines))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", type=Path, help="Diretório com openapi.json e changelog.html")
    args = parser.parse_args()
    if args.offline:
        spec = json.loads((args.offline / "openapi.json").read_text(encoding="utf8"))
        log = (args.offline / "changelog.html").read_text(encoding="utf8")
    else:
        page = urlopen(URL, timeout=60).read().decode()
        spec = json.JSONDecoder().raw_decode(re.split(r"__redoc_state\s*=\s*", page, 1)[1])[0]["spec"]["data"]
        log = urlopen(LOG, timeout=60).read().decode()
    version = spec["info"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:[-_][\w.-]+)?", version):
        raise ValueError(version)
    generate(spec, log, ROOT / version)
