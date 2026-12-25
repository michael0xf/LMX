"""census_tables.py CORPUS_JSON OUT_PREFIX (haiku, 24 December 2026; sonnet's census).

Writes, from the corpus records of census_corpus.py:
- OUT_PREFIX-acceptance.tsv and OUT_PREFIX-kernel.tsv: one line per text: name, its methods, written, fault 15, fault 16, other faults, the
  text's refusal (if its census was refused), and the first refused form of each method that gave 15 (a list, `;` between methods).
- OUT_PREFIX-forms-acceptance.tsv and OUT_PREFIX-forms-kernel.tsv: counters per form: how many methods had this form as their first
  unwritten form. A call of a method of the translator (a label `l_...`) is counted as `call (translator label)`, with its cell kind.

The first line of each table is the measure, verbatim: «мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз),
это не дорога работающего приложения».
"""
import collections
import json
import re
import sys

MEASURE = "мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз), это не дорога работающего приложения"


def shown_path(path):
    """The L1 graph holds a module's group under the module's own name: `A\\A\\run` is the method `A\\run` (one segment is shown once)."""
    parts = path.split("\\")
    if len(parts) >= 3 and parts[0] == parts[1]:
        parts = parts[1:]
    return "\\".join(parts)


def normal_form(form):
    if form is None:
        return "(none)"
    match = re.match(r"^(l_\S+) kind (\d+)$", form)
    if match:
        return "call (translator label) kind " + match.group(2)
    match = re.match(r"^(\S+) kind (\d+)$", form)
    if match:
        return match.group(1) + " kind " + match.group(2)
    return form


def main(corpus_path, prefix):
    records = json.load(open(corpus_path, encoding="utf-8"))
    for kind in ("acceptance", "kernel"):
        rows = [r for r in records if r["kind"] == kind]
        table = [MEASURE, "name\tmethods\twritten\tfault15\tfault16\tother_faults\tcensus_refused\tfirst_forms\tnot_called"]
        forms = collections.Counter()
        totals = collections.Counter()
        for record in rows:
            methods = record["methods"]
            written = sum(1 for m in methods if m["result"] == "written")
            f15 = sum(1 for m in methods if m["result"] == "fault 15")
            f16 = sum(1 for m in methods if m["result"] == "fault 16")
            other = len(methods) - written - f15 - f16
            refused = "; ".join(record["refused"])
            firsts = []
            for m in methods:
                if m["result"] == "fault 15":
                    key = normal_form(m["form"])
                    forms[key] += 1
                    firsts.append(shown_path(m["path"]) + " = " + key)
            totals["texts"] += 1
            totals["methods"] += len(methods)
            totals["written"] += written
            totals["f15"] += f15
            totals["f16"] += f16
            totals["other"] += other
            if refused:
                totals["refused_texts"] += 1
            skipped = "; ".join(record.get("skipped", []))
            totals["skipped"] += len(record.get("skipped", []))
            table.append("\t".join([record["name"], str(len(methods)), str(written), str(f15), str(f16), str(other),
                                    refused, "; ".join(firsts), skipped]))
        table.append("# totals: " + ", ".join("%s %d" % (k, v) for k, v in sorted(totals.items())))
        open("%s-%s.tsv" % (prefix, kind), "w", encoding="utf-8", newline="\n").write("\n".join(table) + "\n")
        forms_table = [MEASURE, "form\tmethods"]
        for form, count in forms.most_common():
            forms_table.append("%s\t%d" % (form, count))
        open("%s-forms-%s.tsv" % (prefix, kind), "w", encoding="utf-8", newline="\n").write("\n".join(forms_table) + "\n")
        print(kind, dict(totals), "forms", len(forms))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: census_tables.py CORPUS_JSON OUT_PREFIX")
    main(sys.argv[1], sys.argv[2])
