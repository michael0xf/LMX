"""compare_cases.py OUT_A OUT_B (haiku, 28 December 2026): the per-source results of two runs of the pair test on ONE tree and ONE
corpus. OUT_A is the reference run (j231a), OUT_B the other (jg1). Each source is printed as `=== case N` in the run, under the file
it belongs to (`=== file` and the path). Its result is the block after its header: a refusal of the Reader (with the message), a
refusal of the written text, a Builder refusal, a quoted name refused by the writer, a failure of toLmx, a graph that differs, or
a source that reads: its one-line graph and its verdict (alike or not).

Writes to stdout: the number of sources and of differing results; a TSV (tab-separated) of the sources whose result differs, with
their kind, the two results and a candidate cause (fence / mark / letters / other) and the source's text; then the messages whose
counts move, with the sources that moved them.

Nothing is written to a file; redirect stdout where it is wanted.
"""
import re
import sys
from collections import defaultdict

FILE_PATHS = ("lmx-dev/kernel-3/tests/pair-sources.txt", "lmx-dev/kernel-3/tests/pair-corpus.txt")
REFUSED = re.compile(r"^--- the Reader refuses a source: passed over:\d+: (.*)$")
WRITTEN = re.compile(r"^--- the Reader refuses the written text: passed over:\d+: (.*)$")
FENCE_LINE = re.compile(r"^(\*{3,}|#{3,})\s*$")
STAR_LED = re.compile(r"^(\*{3,}|#{3,})\S")
NON_ASCII_LETTER = re.compile(r"[^\x00-\x7f]")


def parse(path):
    """Return {(file, case): (signature, block_lines)} for one run."""
    results = {}
    current_file = None
    expect_path = False
    case_key = None
    block = []

    def close():
        if case_key is not None:
            results[case_key] = (signature(block), block)

    with open(path, encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.rstrip("\r\n")
            if line.startswith("=== case "):
                close()
                number = int(line[len("=== case "):].strip())
                case_key = (current_file, number)
                block = []
                continue
            if line == "=== file":
                close()
                case_key = None
                block = []
                expect_path = True
                continue
            if expect_path:
                current_file = line
                expect_path = False
                continue
            if line.startswith("census atoms") or line.startswith("--- census") or line.startswith("Pair refused check"):
                close()
                case_key = None
                block = []
                continue
            if case_key is not None:
                block.append(line)
    close()
    return results


def signature(block):
    for line in block:
        m = REFUSED.match(line)
        if m:
            return "REF:" + m.group(1)
    for line in block:
        m = WRITTEN.match(line)
        if m:
            return "WREF:" + m.group(1)
    for line in block:
        if line.startswith("--- refused by the Builder"):
            return "BUILDER"
        if line.startswith("--- a name in quotes"):
            return "QUOTE"
        if line.startswith("--- toLmx fails"):
            return "TOLMX"
        if line.startswith("--- the written text is refused by the Builder"):
            return "WBUILDER"
        if line.startswith("--- the graphs differ"):
            return "DIFFER"
        if line.startswith("--- the first text is refused") or line.startswith("--- the second text is refused"):
            return "TEXT-REFUSED"
    graph = next((line for line in block if line.startswith("   <")), "")
    verdict = next((line for line in block if line.startswith("--- alike") or line.startswith("--- the comparer")), "")
    if graph or verdict:
        return "ACC:" + graph.strip() + "|" + verdict
    return "OTHER:" + " / ".join(block)[:120]


def source_texts(path):
    """The sources of a corpus file by the test's own rule: a `== ` line starts a source, `=+ ` lines continue it."""
    texts = {}
    number = 0
    current = None
    with open(path, encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.rstrip("\r\n")
            if line.startswith("== "):
                number += 1
                current = [line[3:]]
                texts[number] = current
            elif line.startswith("=+ ") and current is not None:
                current.append(line[3:])
            else:
                current = None
    return {n: "\n".join(parts) for n, parts in texts.items()}


def cause(text, sig_a, sig_b):
    fence = any(FENCE_LINE.match(line) or STAR_LED.match(line) for line in text.split("\n"))
    if fence:
        return "fence"
    if "mark" in sig_a.lower() or "mark" in sig_b.lower():
        return "mark"
    if NON_ASCII_LETTER.search(text):
        return "letters"
    return "other"


def main():
    run_a = parse(sys.argv[1])
    run_b = parse(sys.argv[2])
    texts = {}
    for path in FILE_PATHS:
        if path.endswith("pair-corpus.txt") and len(sys.argv) > 3:
            texts[path] = source_texts(sys.argv[3])
        elif path.endswith("pair-sources.txt") and len(sys.argv) > 4:
            texts[path] = source_texts(sys.argv[4])
    keys = sorted(set(run_a) | set(run_b), key=lambda k: (str(k[0]), k[1]))
    differing = []
    for key in keys:
        sa = run_a.get(key, ("MISSING", []))[0]
        sb = run_b.get(key, ("MISSING", []))[0]
        if sa != sb:
            differing.append((key, sa, sb))
    print(f"sources in A: {len(run_a)}, in B: {len(run_b)}, differing: {len(differing)}")
    print("file\tcase\tkind\tA (reference)\tB\tcause\tsource text")
    moved = defaultdict(list)
    for (file, number), sa, sb in differing:
        text = texts.get(file, {}).get(number, "")
        kind = "corpus" if str(file).endswith("pair-corpus.txt") else "sources"
        candidate = cause(text, sa, sb)
        shown = text.replace("\\", "\\\\").replace("\n", "\\n").replace("\t", "\\t")[:300]
        print(f"{file}\t{number}\t{kind}\t{sa[:200]}\t{sb[:200]}\t{candidate}\t{shown}")
        for label in (sa, sb):
            if label.startswith("REF:") or label.startswith("WREF:"):
                moved[label].append((file, number))
    print("-- messages of the refusals that move (message: the sources, by side):")
    for label, where in sorted(moved.items()):
        print(f"   {label[:120]}: {len(where)} {where[:8]}")


if __name__ == "__main__":
    main()
