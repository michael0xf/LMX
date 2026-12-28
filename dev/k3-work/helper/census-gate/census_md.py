#!/usr/bin/env python3
"""census_md.py OUT TREE TOOL (helper, 28 December 2026; sonnet's task: the census's result as markdown, for opus).

Reads the chunks of census.sh (OUT/chunk-NNN.d/results/t_NAME/result.tsv and run.out) and the table of TREE, and prints the markdown:
  1. the table of the words of refusal, by count (the most first), with the number of programs each;
  2. the list of WRONG answers (the answer the entry gave, and the one the row expects);
  3. every program: its outcome and its words.
The three outcomes are the same answer (PASS), a refusal (the words), and WRONG (the answer differs). A crash (the program's own end, exit >= 128),
a case the preparation refused, and a translator's own fault are counted apart, so no program is lost from the count.
"""
import glob
import hashlib
import os
import re
import sys
from collections import Counter
from datetime import date

out, tree, tool = sys.argv[1], sys.argv[2], sys.argv[3]

expected = {}
for line in open(tree + "/tools/lmx_dev/acceptance_cases.tsv", encoding="utf-8"):
    cells = line.rstrip("\n").split("\t")
    if len(cells) >= 4 and not line.startswith("#"):
        expected[cells[0]] = cells[3]


def first_line(path):
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return ""


def harness_words(run_out):
    """The words the harness printed when it stopped: its own refusal, or the answer it gave."""
    for line in run_out.splitlines():
        line = line.strip()
        if line.startswith("SLJIT-REFUSED"):
            return "the translator refused the text while running: " + line[len("SLJIT-REFUSED"):].strip()
        if line.startswith("SLJIT-NOCODE"):
            return "SLJIT builds no code (fault " + line[len("SLJIT-NOCODE"):].strip() + ")"
    return ""


EXIT_WORDS = {
    2: "the text is not read while running",
    3: "sys.translate gives no unit",
    4: "the translator refused the text while running",
    5: "the unit's text does not read back",
    6: "SLJIT builds no code",
}


def classify(folder):
    """(outcome, words) of one program: outcome is same, WRONG, refused, not prepared, translator fault, not built, crash or other."""
    result = first_line(os.path.join(folder, "result.tsv"))
    if "\t" in result:
        result = result.split("\t", 1)[1]
    run_out = open(os.path.join(folder, "run.out"), encoding="utf-8", errors="replace").read() if os.path.exists(os.path.join(folder, "run.out")) else ""
    if result.startswith("PASS"):
        return "same", ""
    match = re.match(r"FAIL exit (\d+), expected (\S+)", result)
    if match:
        code = int(match.group(1))
        if code == 7:
            answer = re.search(r"SLJIT-OTHER (-?\d+)", run_out)
            return "WRONG", answer.group(1) if answer else "?"
        if code >= 128:
            return "crash", "exit %d" % code
        if code in EXIT_WORDS:
            return "refused", harness_words(run_out) or EXIT_WORDS[code]
        return "other", result
    if result.startswith("REFUSED"):
        match = re.search(r"exit \d+: (.*)$", result)
        return "refused", (match.group(1) if match else result)
    if result.startswith("PREPARE"):
        return "not prepared", result[len("PREPARE"):].strip()
    if result.startswith("TCC"):
        return "not built", result[len("TCC"):].strip()
    if result.startswith("FAIL the translator's own fault"):
        return "translator fault", result
    return "other", result


rows = {}
for folder in sorted(glob.glob(os.path.join(out, "chunk-*.d", "results", "t_*"))):
    name = os.path.basename(folder)[2:]
    rows[name] = classify(folder)

names = [line.strip() for line in open(os.path.join(out, "names.txt"), encoding="utf-8") if line.strip()] if os.path.exists(os.path.join(out, "names.txt")) else sorted(rows)
missing = [name for name in names if name not in rows]

counts = Counter(outcome for outcome, _ in rows.values())
words = Counter()
for name, (outcome, text) in rows.items():
    if outcome in ("refused", "not prepared", "not built", "translator fault", "crash", "other") and text:
        words[re.sub(r"\s+", " ", text)[:140]] += 1

skipped = []
for path in sorted(glob.glob(os.path.join(out, "chunk-*.d", "run_whole.out"))):
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("sample "):
            skipped.append(line.strip())

digest = hashlib.sha256(open(tool, "rb").read()).hexdigest()[:16] if os.path.exists(tool) else "no tool file"
kernel = os.environ.get("CENSUS_KERNEL", os.path.basename(os.path.normpath(tree)))
print("# Перепись sys.translate по строкам таблицы приёмки")
print()
print("Дата: %s. Ядро: %s. Инструмент: %s (sha256 %s). Дерево: %s." % (os.environ.get("CENSUS_DATE", date.today().isoformat()), kernel, tool, digest, tree))
print()
print("Имён: %d. Исходы: тот же ответ %d; НЕВЕРНО %d; отказ %d; не подготовлена %d; не собрана TinyCC %d; сбой переводчика %d; падение %d; прочее %d; без результата %d." % (
    len(names), counts["same"], counts["WRONG"], counts["refused"], counts["not prepared"], counts["not built"],
    counts["translator fault"], counts["crash"], counts["other"], len(missing)))
if skipped:
    print()
    print("Не записаны обвязкой (run_whole.py): " + " | ".join(skipped))
print()
print("## Слова отказа (по убыванию)")
print()
print("| слова | программ |")
print("|---|---|")
for text, number in words.most_common():
    print("| " + text.replace("|", "\\|") + " | " + str(number) + " |")
print()
print("## НЕВЕРНО (ответ входа, ожидалось по строке)")
print()
wrong = sorted(name for name, (outcome, _) in rows.items() if outcome == "WRONG")
if not wrong:
    print("нет")
for name in wrong:
    print("- %s: ответ %s, ожидалось %s" % (name, rows[name][1], expected.get(name, "?")))
print()
print("## Программы")
print()
print("| программа | исход | слова или ответ |")
print("|---|---|---|")
for name in names:
    if name in rows:
        outcome, text = rows[name]
        print("| %s | %s | %s |" % (name, "тот же ответ" if outcome == "same" else outcome, text.replace("|", "\\|")[:200]))
    else:
        print("| %s | без результата | — |" % name)
