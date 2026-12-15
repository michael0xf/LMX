# How many times a Graph producer calls the scanners of the common P0 while reading one source: every function
# named in FUNCTIONS that the executable holds gets a breakpoint whose commands continue at once; after the run
# `info breakpoints` gives the number of hits. Two producers are counted on every source of the directories given,
# with the observer off (`p0 FILE`) and on (`p0 FILE boundaries`); the answer of the program is printed too.
# The counter of the controls of a slice: which looks disappeared. Working tool of coder (2026-11-28).
#   python -I gdb_counts.py GDB_EXE GRAPH_A GRAPH_B OUT_DIR DIR [DIR ...]
import glob
import io
import os
import re
import subprocess
import sys

FUNCTIONS = ["lm_p0_count_line_breaks", "lm_p0_single_line_from", "lm_p0_body_spans_lines",
             "lm_p0_find_matching_paren", "lm_p0_find_matching_bracket", "lm_p0_probe_group", "lm_p0_probe_body"]
HIT = re.compile(r"breakpoint already hit (\d+) times?")
ROW = re.compile(r"^(\d+)\s+breakpoint\s+keep\s+y\s+0x[0-9a-f]+ (?:in (\S+)|<(\S+?)[+>])")
ANSWER = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): (.*)")


def held(gdb, graph):
    commands = os.path.join(os.environ.get("TEMP", "."), "lmx_coder_assemble", "gdb_info_one.txt")
    with io.open(commands, "w", encoding="ascii", newline="\n") as handle:
        handle.write("set pagination off\nset confirm off\n")
        for name in FUNCTIONS:
            handle.write("info functions %s\n" % name)
        handle.write("quit\n")
    done = subprocess.run([gdb, "-batch", "-x", commands, graph], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = done.stdout.decode("utf-8", "replace")
    return [name for name in FUNCTIONS if re.search(r"^0x[0-9a-f]+\s+%s$" % re.escape(name), text, re.M)]


def count(gdb, graph, path, words, names):
    commands = os.path.join(os.environ.get("TEMP", "."), "lmx_coder_assemble", "gdb_count_one.txt")
    with io.open(commands, "w", encoding="ascii", newline="\n") as handle:
        handle.write("set pagination off\nset confirm off\n")
        for name in names:
            handle.write("break %s\ncommands\nsilent\ncontinue\nend\n" % name)
        handle.write("run\ninfo breakpoints\nquit\n")
    done = subprocess.run([gdb, "-batch", "-x", commands, "--args", graph, "0", "entry", "0", "--", "p0", path, *words],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
    text = done.stdout.decode("utf-8", "replace")
    hits = {}
    lines = text.split("\n")
    for index, line in enumerate(lines):
        found = ROW.match(line)
        if not found:
            continue
        amount = 0
        if index + 1 < len(lines):
            hit = HIT.search(lines[index + 1])
            if hit:
                amount = int(hit.group(1))
        hits[found.group(2) or found.group(3)] = hits.get(found.group(2) or found.group(3), 0) + amount
    found = [ANSWER.search(line) for line in lines]
    found = [item for item in found if item]
    if found:
        return hits, "exit ? | %s@%s:%s %s" % found[0].groups()
    tree = [line.strip() for line in lines if line.startswith(("structure", "frame", "atom", "Square", "  ")) and "silent" not in line and "continue" not in line]
    return hits, "tree: %s" % " ; ".join(tree)


def short(hits, names):
    return " ".join("%s=%d" % (name.replace("lm_p0_", ""), hits.get(name, 0)) for name in names)


def main():
    gdb, graph_a, graph_b, out = sys.argv[1:5]
    folders = sys.argv[5:]
    os.makedirs(out, exist_ok=True)
    held_a, held_b = held(gdb, graph_a), held(gdb, graph_b)
    names = sorted(set(held_a) | set(held_b))
    print("functions held: base %s | candidate %s" % (", ".join(held_a), ", ".join(held_b)))
    equal_answers = 0
    total = 0
    with io.open(os.path.join(out, "counts.tsv"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("source\tobserver\tanswer\tbase counters\tcandidate counters\n")
        for folder in folders:
            for path in sorted(glob.glob(os.path.join(folder, "*.lmx"))):
                for words in ((), ("boundaries",)):
                    total += 1
                    ha, aa = count(gdb, graph_a, path, words, held_a)
                    hb, ab = count(gdb, graph_b, path, words, held_b)
                    equal_answers += aa == ab
                    line = "%s\t%s\t%s\t%s\t%s" % (os.path.basename(path), "on" if words else "off", aa, short(ha, names), short(hb, names))
                    handle.write(line + "\n")
                    print("%s%s | %s | base: %s | candidate: %s" % (os.path.basename(path)[:-4], " [observer]" if words else "", aa, short(ha, names), short(hb, names)))
    print("GDB-COUNTS runs %d | answers equal %d" % (total, equal_answers))


if __name__ == "__main__":
    main()
