"""Point the lmx-dev catalogue at the English sections wherever a Russian source has an English counterpart.

    python -I -B catalogue_english.py --plan
    python -I -B catalogue_english.py --apply
    python -I -B catalogue_english.py --roundtrip

coder, 5 December 2026. The author's requirement of that day (verbatim): «MCP должен отдавать только англ информацию»
and «если какие-то документы только в русской версии есть -- оставляйте так
но при возможности выбора лучше английскую». The catalogue (tools/lmx_dev/catalogue.json) decides what get_spec_rule
answers; the service has no language logic of its own.

What moves: a rule whose source is a Russian document with an English counterpart (PAIRS) takes the English section; a
related link to a Russian section of such a document takes the English section; the Russian document leaves the
catalogue when nothing points to it any more. What stays: every document that exists in Russian only (the short rules,
the plan, the expression documents, the runtime server pages, ...), its rules and links; the aliases (search synonyms
are input, not the answer).

Pairing of sections: an explicit anchor (<a id="x"></a>) pairs by its id; a heading section pairs with the heading
section at the same place between the neighbouring explicit anchors (same count from the preceding anchor). Every
pairing is checked by the identifiers of its texts (words of Latin letters, digits and underscores of length 3 and
more): a pair without a common identifier is marked «?» and is not applied.

--plan prints the table; --apply rewrites the catalogue in its own style (documents with indent 2, one rule per line,
no spaces after the colons, the letters as they are) and prints what moved; --roundtrip rewrites the text from the
loaded JSON and compares it with the file (a check of the style before any change).
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
CATALOGUE = ROOT / "tools/lmx_dev/catalogue.json"
PAIRS = {
    "docs/spec/LMX_semantics.ru.md": "docs/spec/LMX_semantics.en.md",
    "docs/spec/kernel-implementation.ru.md": "docs/spec/kernel-implementation.en.md",
    "tests/parser/README.ru.md": "tests/parser/README.en.md",
}
IDENT = re.compile("[A-Za-z_][A-Za-z0-9_]{2,}")


def load_spec():
    spec = importlib.util.spec_from_file_location("lmx_spec", ROOT / "tools/lmx_dev/spec.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sections_of(spec, relative):
    data = (ROOT / relative).read_bytes()
    return spec.sections(ROOT / relative, relative, "x", data)


def identifiers(text):
    return set(m.group(0) for m in IDENT.finditer(text)) - {"the", "and", "for", "not", "with", "int", "char", "void",
                                                           "true", "false", "null", "data", "code", "type", "name"}


class Pairing:
    def __init__(self, spec, ru, en):
        self.ru, self.en = ru, en
        self.ru_sections = sections_of(spec, ru)
        self.en_sections = sections_of(spec, en)
        self.en_by_anchor = {s["source"]["anchor"]: s for s in self.en_sections}
        self.cache = {}

    def english(self, anchor):
        """(anchor, title, note) of the English twin of the Russian section `anchor`, or None."""
        if anchor in self.cache:
            return self.cache[anchor]
        ru_at = [i for i, s in enumerate(self.ru_sections) if s["source"]["anchor"] == anchor]
        result = None
        if ru_at:
            i = ru_at[0]
            ru = self.ru_sections[i]
            is_explicit = lambda s: s["text"].lstrip().startswith("<a ")
            if is_explicit(ru):
                # An explicit anchor pairs by its id.
                if anchor in self.en_by_anchor:
                    en = self.en_by_anchor[anchor]
                    result = (en["source"]["anchor"], en["title"], "explicit")
            else:
                # A heading section: the headings between the nearest preceding explicit anchor and it, counted
                # from that anchor (or from the start of the file when no explicit anchor precedes it).
                j = i
                while j > 0 and not is_explicit(self.ru_sections[j - 1]):
                    j -= 1
                back = i - j
                anchor_ru = self.ru_sections[j - 1]["source"]["anchor"] if j > 0 else None
                if anchor_ru is None or anchor_ru in self.en_by_anchor:
                    k = 0
                    if anchor_ru is not None:
                        k = [n for n, s in enumerate(self.en_sections) if s["source"]["anchor"] == anchor_ru][0] + 1
                    headings = []
                    while k < len(self.en_sections) and not is_explicit(self.en_sections[k]):
                        headings.append(self.en_sections[k])
                        k += 1
                    if len(headings) > back:
                        en = headings[back]
                        result = (en["source"]["anchor"], en["title"], "heading %d after %s" % (back, anchor_ru or "start"))
        if result is None and len(self.ru_sections) == 1 and len(self.en_sections) == 1:
            # Two files of one section each are counterparts whatever their anchors.
            en = self.en_sections[0]
            result = (en["source"]["anchor"], en["title"], "single section")
        if result:
            common = identifiers(self.ru_sections[ru_at[0]]["text"]) & identifiers(self.en_by_anchor[result[0]]["text"])
            if not common:
                result = (result[0], result[1], result[2] + " — NO COMMON IDENTIFIER")
        self.cache[anchor] = result
        return result


def render(config):
    lines = ["{", '  "documents": {']
    docs = list(config["documents"].items())
    for n, (path, role) in enumerate(docs):
        lines.append('    %s: %s%s' % (json.dumps(path, ensure_ascii=False), json.dumps(role), "," if n < len(docs) - 1 else ""))
    lines.append("  },")
    lines.append('  "rules": [')
    rules = config["rules"]
    for n, rule in enumerate(rules):
        item = {"id": rule["id"], "source": rule["source"], "aliases": rule.get("aliases", []), "related": rule.get("related", [])}
        lines.append("    " + json.dumps(item, ensure_ascii=False, separators=(",", ":")) + ("," if n < len(rules) - 1 else ""))
    lines.append("  ]")
    lines.append("}")
    return "\n".join(lines)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--plan"
    raw = CATALOGUE.read_bytes()
    text = raw.decode("utf-8")
    config = json.loads(text)
    if mode == "--roundtrip":
        again = render(config)
        print("roundtrip", "IDENTICAL" if again == text else "DIFFERS",
              "(file ends with newline: %s; rendered length %d, file length %d)" % (text.endswith("\n"), len(again), len(text)))
        if again != text:
            for n, (a, b) in enumerate(zip(again.splitlines(), text.splitlines())):
                if a != b:
                    print("first difference at line", n + 1)
                    print("  rendered:", a[:160])
                    print("  file:    ", b[:160])
                    break
        return 0
    spec = load_spec()
    pairings = {ru: Pairing(spec, ru, en) for ru, en in PAIRS.items()}
    rules_by_id = {rule["id"]: rule for rule in config["rules"]}
    known = set(config["documents"]) | {rule["source"] for rule in config["rules"]} | {rule["id"] for rule in config["rules"]}
    moves = []  # (what, old, new, note)
    blocked = []
    new_rules = []
    for rule in config["rules"]:
        file, _, anchor = rule["source"].partition("#")
        rule = dict(rule)
        if file in pairings:
            twin = pairings[file].english(anchor)
            if twin is None:
                blocked.append(rule["source"])
            elif "NO COMMON" in twin[2]:
                blocked.append(rule["source"] + "  «" + twin[2] + "»")
            else:
                moves.append(("rule", rule["id"], rule["source"], "%s#%s" % (PAIRS[file], twin[0]), twin[2], twin[1]))
                rule["source"] = "%s#%s" % (PAIRS[file], twin[0])
        related = []
        for rel in rule.get("related", []):
            rfile, _, ranchor = rel.partition("#")
            if rfile in pairings and rel not in rules_by_id and rfile in config["documents"]:
                twin = pairings[rfile].english(ranchor)
                if twin is not None and "NO COMMON" not in twin[2]:
                    moves.append(("related", rule["id"], rel, "%s#%s" % (PAIRS[rfile], twin[0]), twin[2], twin[1]))
                    related.append("%s#%s" % (PAIRS[rfile], twin[0]))
                    continue
            related.append(rel)
        if "related" in rule:
            rule["related"] = related
        new_rules.append(rule)
    # Which Russian documents are still needed?
    needed = set()
    for rule in new_rules:
        needed.add(rule["source"].partition("#")[0])
        for rel in rule.get("related", []):
            needed.add(rel.partition("#")[0])
    leaving = [ru for ru in PAIRS if ru in config["documents"] and ru not in needed]
    staying = [ru for ru in PAIRS if ru in config["documents"] and ru in needed]
    print("rules: %d; moves: %d (rules %d, related %d); blocked: %d" % (
        len(config["rules"]), len(moves), sum(1 for m in moves if m[0] == "rule"), sum(1 for m in moves if m[0] == "related"), len(blocked)))
    for kind, ident, old, new, note, title in moves:
        print("  %-7s %-34s %s\n          -> %s\n          (%s) %s" % (kind, ident, old, new, note, title[:70]))
    for item in blocked:
        print("  BLOCKED %s" % item)
    print("documents leaving the catalogue: %s" % (leaving or "none"))
    print("paired documents staying (something still needs them): %s" % (staying or "none"))
    if mode == "--apply":
        if blocked:
            print("NOT APPLIED: resolve the blocked lines first")
            return 1
        # The change goes into the TEXT of the file: the rule lines keep their own spacing, only the sources and
        # the related links that move are replaced; the document lines of the leaving files are replaced by their
        # English counterparts (the same role and place) or removed when the counterpart is indexed already.
        text_new = text
        replaced = 0
        done = set()
        for kind, ident, old, new, note, title in moves:
            if old in done:
                continue
            done.add(old)
            needle = '"%s"' % old
            count = text_new.count(needle)
            if count == 0:
                print("NOT APPLIED: %s %s is not in the file as a whole word" % (kind, old))
                return 1
            text_new = text_new.replace(needle, '"%s"' % new)
            replaced += count
        entering = []
        for ru in leaving:
            en = PAIRS[ru]
            role = config["documents"][ru]
            lines = text_new.split("\n")
            kept = []
            done = False
            for line in lines:
                if line.strip() in ('"%s": %s,' % (ru, json.dumps(role)), '"%s": %s' % (ru, json.dumps(role))):
                    if en not in config["documents"] and not done:
                        kept.append(line.replace('"%s"' % ru, '"%s"' % en, 1))
                        entering.append(en)
                        done = True
                    continue
                kept.append(line)
            text_new = "\n".join(kept)
        after = json.loads(text_new)
        expected = dict(config)
        expected["rules"] = new_rules
        expected["documents"] = dict(config["documents"])
        for ru in leaving:
            en = PAIRS[ru]
            if en not in config["documents"]:
                expected["documents"][en] = config["documents"][ru]
            del expected["documents"][ru]
        if after != expected:
            print("NOT APPLIED: the text edit and the structural edit disagree")
            if after["documents"] != expected["documents"]:
                print("  documents differ: only in text:", sorted(set(after["documents"]) - set(expected["documents"])),
                      "only in structure:", sorted(set(expected["documents"]) - set(after["documents"])))
            for a, b in zip(after["rules"], expected["rules"]):
                if a != b:
                    print("  first rule that differs:", a.get("id"))
                    print("    text:     ", json.dumps(a, ensure_ascii=False)[:400])
                    print("    structure:", json.dumps(b, ensure_ascii=False)[:400])
                    break
            return 1
        CATALOGUE.write_bytes(text_new.encode("utf-8"))
        print("written", CATALOGUE, ": %d replacements; documents leaving: %s; entering: %s" % (replaced, leaving, entering or "none"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
