#!/usr/bin/env python3
# dev/k3-work/mac-haiku/mix/make_table.py (mac-haiku, 23 December 2026, for opus's READ-BY-THE-KERNEL-20261223.md): reads the out file of
# syntax_commit.sh (the native checker of kernel 539cefe6e run on the Mix files of that commit) and prints a markdown table: file, lines,
# result, place (line:column of a refusal), the words of the refusal, and the line of the source as it stands. The sources are read from
# the work folder of syntax_commit.sh, where the commit's files were extracted, never from the working tree. Then the refusals grouped by
# their words, so that the grouping by cause can be read off. Changes no file it reads.
#   python3 -B dev/k3-work/mac-haiku/mix/make_table.py build/mac-haiku/mix/syntax539.out <the work folder of syntax_commit.sh>
# From the root of the checkout.
import collections
import pathlib
import re
import sys

out_path = pathlib.Path(sys.argv[1])
base = pathlib.Path(sys.argv[2])
raw = out_path.read_text(encoding="utf-8", errors="replace").splitlines()

files = []
in_files = False
records = {}
current = None
for line in raw:
    match = re.match(r"^### (\d+) (-?\d+)\s*$", line)
    if match:
        in_files = False
        current = int(match.group(1))
        records[current] = {"code": int(match.group(2)), "detail": []}
        continue
    if line.startswith("# files") and "in this order:" in line:
        in_files = True
        continue
    if in_files and line.startswith("# "):
        files.append(line[2:].strip())
        continue
    if line.startswith("# ") or line == "#":
        in_files = False
        continue
    in_files = False
    if current is not None and line.strip():
        records[current]["detail"].append(line)


def place_and_words(detail):
    place, words = "", ""
    for item in detail:
        found = re.match(r"^(\d+):(\d+): (.*)$", item.strip())
        if found:
            place = f"{found.group(1)}:{found.group(2)}"
            words = found.group(3)
    return place, words


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


RESULT = {0: "read", 2: "refused", 3: "refused: a form the Reader does not write yet (code 3)", 1: "not checked"}
rows = []
for index, name in enumerate(files, start=1):
    path = base / name
    source = path.read_text(encoding="utf-8", errors="replace").splitlines() if path.is_file() else []
    record = records.get(index)
    code = record["code"] if record else None
    detail = record["detail"] if record else []
    place, words = place_and_words(detail)
    source_line = ""
    if place:
        number = int(place.split(":")[0])
        if 0 < number <= len(source):
            source_line = source[number - 1]
    rows.append({
        "file": name,
        "lines": len(source),
        "code": code,
        "result": RESULT.get(code, "no line in the output") if code is not None else "no line in the output",
        "place": place,
        "words": words,
        "source": source_line,
        "detail": detail,
    })

print("| file | lines | result | place | words | the line of the source as it stands |")
print("| --- | ---: | --- | --- | --- | --- |")
for row in rows:
    source = f"`{row['source']}`" if row["source"] else ""
    print(f"| {cell(row['file'])} | {row['lines']} | {cell(row['result'])} | {row['place']} | {cell(row['words'])} | {cell(source)} |")

counts = collections.Counter(row["code"] for row in rows)
print()
print(f"counts: read {counts.get(0, 0)}, refused {counts.get(2, 0)}, code 3 {counts.get(3, 0)}, "
      f"not checked {counts.get(1, 0)}, no line {counts.get(None, 0)}; files {len(rows)}")

print()
print("refusals by words (code 2 and 3):")
by_words = collections.defaultdict(list)
for row in rows:
    if row["code"] in (2, 3):
        by_words[row["words"] or "(no words on its line)"].append(row["file"])
for words, names in sorted(by_words.items(), key=lambda item: (-len(item[1]), item[0])):
    print(f"- {len(names)} x {words}")
    for name in names:
        print(f"    - {name}")

print()
print("other lines of the output, for a check of the parsing:")
for row in rows:
    extra = [item for item in row["detail"] if not re.match(r"^\d+:\d+: ", item.strip())]
    if extra:
        print(f"- {row['file']}: " + " | ".join(item.strip() for item in extra)[:300])
