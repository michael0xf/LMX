"""Restore the source range fields of the grammar's verbatim excerpts in provenance/grammar.json.

    python repair_grammar_provenance.py [--write]

The port of the edition rewrote every example of the grammar source into the explicit form (label per language,
origin text, text); that form renders the same lines but carries no `start`/`end`, so the documentation check
compares no excerpt with the snapshot any more (it counted 40 before, 0 after). Every example whose text is
unchanged since HEAD gets HEAD's object back; the examples the author changed or added keep their new form.
The file is json.dumps(indent=2, ensure_ascii=False) and a final newline; the rewrite keeps that form.
"""
import io
import json
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PATH = REPO / "provenance/grammar.json"


def main():
    old_text = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:provenance/grammar.json"], capture_output=True, check=True).stdout.decode("utf-8")
    raw = PATH.read_bytes().decode("utf-8")
    old, new = json.loads(old_text), json.loads(raw)
    assert raw == json.dumps(new, indent=2, ensure_ascii=False) + "\n", "the file is not in the json.dumps form"
    old_by = {}
    for section in old["sections"]:
        for example in section.get("examples", []):
            if "start" in example:
                old_by.setdefault((section["id"], example["text"]), []).append(example)
    restored, kept = 0, 0
    for section in new["sections"]:
        for number, example in enumerate(section.get("examples", [])):
            if "start" in example:
                continue
            match = old_by.get((section["id"], example["text"]))
            if match:
                section["examples"][number] = match[0]
                restored += 1
            else:
                kept += 1
                print("   kept in the new form: %s — %s | %s" % (section["id"], example.get("origin"), example["text"][:50].replace("\n", " | ")))
    text = json.dumps(new, indent=2, ensure_ascii=False) + "\n"
    print("examples with their source range restored: %d; examples kept as issued: %d; file %d -> %d bytes" % (
        restored, kept, len(raw.encode("utf-8")), len(text.encode("utf-8"))))
    if "--write" in sys.argv:
        PATH.write_bytes(text.encode("utf-8"))
        print("written")


if __name__ == "__main__":
    main()
