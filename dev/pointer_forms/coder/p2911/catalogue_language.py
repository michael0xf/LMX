"""What of the lmx-dev catalogue is not English: documents, rules, related links, aliases.

    python -I -B catalogue_language.py [--json OUT.json]

coder, 5 December 2026. The author's requirement of that day: the MCP must return ENGLISH information only. The
catalogue (tools/lmx_dev/catalogue.json: documents and rules) decides what get_spec_rule can answer. The tool reads
every indexed document and rule source, measures the share of Cyrillic letters among letters of the text, and prints
the documents and rules that are not English, the related links to them, and the aliases in Cyrillic. --json writes
the same as a table (path, kind, cyrillic_share) for the transformation step.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
CATALOGUE = ROOT / "tools/lmx_dev/catalogue.json"
CYRILLIC = re.compile("[\\u0400-\\u04FF]")
LATIN = re.compile("[A-Za-z]")


def share(text):
    cyr = len(CYRILLIC.findall(text))
    lat = len(LATIN.findall(text))
    if cyr + lat == 0:
        return 0.0
    return cyr / (cyr + lat)


def main():
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    rows = []
    print("== documents (%d)" % len(data["documents"]))
    not_english = []
    for path, role in sorted(data["documents"].items()):
        file = ROOT / path
        if not file.is_file():
            print("   MISSING FILE  %-62s %s" % (path, role))
            rows.append({"path": path, "kind": "document", "role": role, "cyrillic_share": None, "state": "missing"})
            continue
        text = file.read_text(encoding="utf-8", errors="replace")
        part = share(text[:20000])
        flag = "NOT ENGLISH" if part > 0.05 else ""
        print("   %-62s %-14s cyrillic %.2f %s" % (path, role, part, flag))
        rows.append({"path": path, "kind": "document", "role": role, "cyrillic_share": round(part, 4)})
        if part > 0.05:
            not_english.append(path)
    print("== rules (%d)" % len(data["rules"]))
    by_id = {rule["id"]: rule for rule in data["rules"]}
    ru_rules = []
    for rule in data["rules"]:
        source = rule.get("source", "")
        file = source.split("#")[0]
        file = by_id.get(file, {}).get("source", file).split("#")[0]
        title = rule.get("title", "")
        text = ""
        if (ROOT / file).is_file():
            text = (ROOT / file).read_text(encoding="utf-8", errors="replace")[:20000]
        part = share(text)
        title_part = share(title)
        foreign = part > 0.05 or title_part > 0.2 or file in not_english
        if foreign:
            ru_rules.append(rule["id"])
        rows.append({"id": rule["id"], "path": file, "kind": "rule", "title": title,
                     "cyrillic_share": round(part, 4), "title_cyrillic_share": round(title_part, 4),
                     "state": "not english" if foreign else "english"})
    for rule_id in ru_rules:
        rule = by_id[rule_id]
        print("   NOT ENGLISH  %-46s %s | %s" % (rule_id, rule.get("source", ""), rule.get("title", "")[:60]))
    print("== related links to documents or rules that are not English")
    links = 0
    for rule in data["rules"]:
        for rel in rule.get("related", []):
            target_file = by_id.get(rel, {}).get("source", rel).split("#")[0]
            if rel in ru_rules or target_file in not_english:
                links += 1
                print("   %s -> %s" % (rule["id"], rel))
    print("   links: %d" % links)
    print("== aliases in Cyrillic")
    aliases = 0
    for rule in data["rules"]:
        for alias in rule.get("aliases", []):
            if share(alias) > 0.2:
                aliases += 1
                print("   %s: %s" % (rule["id"], alias))
    print("   aliases: %d" % aliases)
    print("SUMMARY: documents not english %d of %d; rules not english %d of %d; related links %d; cyrillic aliases %d" % (
        len(not_english), len(data["documents"]), len(ru_rules), len(data["rules"]), links, aliases))
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        Path(out).write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print("wrote", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
