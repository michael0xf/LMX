"""Compare the native pass over the fence corpus with the JavaScript baseline, fence by fence.

Usage: python compare_fences.py <corpus-dir> <js-rows.json>
Reads <corpus-dir>/index.tsv and <corpus-dir>/results.txt (written by run_fences.sh); the JavaScript rows are the
output of documentation_backend.check_examples over the same corpus (one row per fence, keyed by source).
Writes <corpus-dir>/compare.txt and prints the same report.
"""
import collections
import json
import re
import sys
from pathlib import Path


def js_class(row):
    if row.get("errors"):
        return "refused"
    if row.get("unsupported"):
        return "unsupported"
    return "accepted"


def native_class(code):
    if code == 0:
        return "accepted"
    if code == 2:
        return "refused"
    return "unavailable"


def main() -> int:
    corpus = Path(sys.argv[1]).resolve()
    js_rows = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    by_source = {row["source"]: row for row in js_rows}
    index = [line.split("\t") for line in (corpus / "index.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    results = {}
    for line in (corpus / "results.txt").read_text(encoding="utf-8").splitlines():
        parts = line.split(" ", 2)
        results[parts[0]] = (int(parts[1]), parts[2] if len(parts) > 2 else "")
    out = [f"fences in index {len(index)}; native results {len(results)}; without a result "
           f"{sum(1 for row in index if row[0] not in results)}"]
    cross, intent, reasons, js_only_examples, native_only_examples = (collections.Counter(), collections.Counter(),
                                                                     collections.Counter(), [], [])
    for label, source, line_no, intentional, _size in index:
        if label not in results:
            continue
        code, first = results[label]
        js = js_class(by_source[source]) if source in by_source else "missing"
        native = native_class(code)
        cross[(js, native)] += 1
        if intentional == "1":
            intent[(js, native)] += 1
        if native == "refused":
            reasons[re.sub(r"^\d+:\d+: ", "", first)[:120]] += 1
        if js == "accepted" and native != "accepted" and len(js_only_examples) < 25:
            js_only_examples.append(f"{source} | native {native} exit {code}: {first[:150]}")
        if js == "refused" and native == "accepted" and len(native_only_examples) < 25:
            native_only_examples.append(f"{source} | JS refused, native accepted")
    out.append("crosstab JS class x native class:")
    for (js, native), count in sorted(cross.items()):
        out.append(f"   JS {js:12s} native {native:12s} {count}")
    out.append("intentional-marked fences by (JS, native):")
    for (js, native), count in sorted(intent.items()):
        out.append(f"   JS {js:12s} native {native:12s} {count}")
    out.append("native refusal reasons (top 25):")
    out += [f"   {count} {text}" for text, count in reasons.most_common(25)]
    out.append("examples: JS accepted, native not accepted:")
    out += ["   " + item for item in js_only_examples]
    out.append("examples: JS refused, native accepted:")
    out += ["   " + item for item in native_only_examples]
    text = "\n".join(out) + "\n"
    (corpus / "compare.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
