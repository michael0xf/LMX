#!/usr/bin/env python3
"""convert_pair_corpus.py INPUT OUTPUT [--apply]  (haiku, 28 December 2026)

The corpus of the pair test (lmx-dev/kernel-3/tests/pair-corpus.txt) was written when the raw comment fence was `*`. Each source
begins at a `== name` line; its text is the `=+ ` lines (a `=+` line with no text is an empty text line). Every source is converted
by the rule of apply_fence.py, which this file loads and does not change: a pure column-zero line of 3 to 80 signs `*` opens a raw
block, an equally long pure line closes it, and every `*` of a fence and of the lines inside it becomes `#`, the lengths kept.
A star line that is no fence (an indent, text after the signs, 1 or 2 signs, more than 80 signs) stays as it is, and the reader
judges it as the sign `*`. A star line inside a block string (a `=` fence) is text: it is reported and kept.
Dry run unless --apply; with --apply OUTPUT is written with the line endings kept.
"""
import collections
import importlib.util
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("apply_fence", os.path.join(HERE, "..", "fence", "apply_fence.py"))
af = importlib.util.module_from_spec(spec)
spec.loader.exec_module(af)

EQ = re.compile(r"^(={3,80})[ \t]*$")
STAR_LED = re.compile(r"^\*")


def main(argv):
    apply = "--apply" in argv
    args = [a for a in argv if a != "--apply"]
    if len(args) != 2:
        print("usage: convert_pair_corpus.py INPUT OUTPUT [--apply]")
        return 2
    src_path, out_path = args
    lines = io.open(src_path, encoding="utf-8", newline="").read().splitlines(keepends=True)
    out = list(lines)
    starts = [i for i, line in enumerate(lines) if line.startswith("== ")]
    bounds = list(zip(starts, starts[1:] + [len(lines)]))
    stats = collections.Counter()
    words = collections.Counter()
    notconv = []
    for s, e in bounds:
        name = lines[s][3:].rstrip("\r\n")
        idx, pref, content = [], [], []
        for k in range(s + 1, e):
            line = lines[k]
            if line.startswith("=+ "):
                idx.append(k)
                pref.append("=+ ")
                content.append(line[3:])
            elif line.rstrip("\r\n") == "=+":
                idx.append(k)
                pref.append("=+")
                content.append(line[2:])
        if not content:
            continue
        stats["sources"] += 1
        inside_eq = None
        in_eq = set()
        for j, c in enumerate(content):
            body = c.rstrip("\r\n")
            m = EQ.match(body)
            if inside_eq is None:
                if m:
                    inside_eq = len(m.group(1))
                continue
            if m and len(m.group(1)) == inside_eq:
                inside_eq = None
                continue
            in_eq.add(j)
        del af.NOTES[:]
        del af.CHANGED_WORDS[:]
        af.CURRENT[0] = name
        changes, fences, refusals = af.scan(content)
        for j in sorted(changes):
            if j in in_eq:
                stats["star_inside_block_string_kept"] += 1
                print("KEPT inside a block string: %s line %d" % (name, idx[j] + 1))
                del changes[j]
        for r in refusals:
            stats["refusals"] += 1
            print("REFUSED %s: %s" % (name, r))
        for note in af.NOTES:
            stats["unclosed"] += 1
            print("NOTE " + note)
        if fences:
            stats["sources_with_fences"] += 1
            stats["fences"] += fences
        for j, new in changes.items():
            out[idx[j]] = pref[j] + new
            stats["lines_changed"] += 1
        for w in af.CHANGED_WORDS:
            words[len(w)] += 1
        for j, c in enumerate(content):
            body = c.rstrip("\r\n")
            if STAR_LED.match(body) and j not in changes:
                if re.match(r"^\*{3,80}$", body):
                    kind = "pure 3..80 kept (inside a block string)" if j in in_eq else "pure outside 3..80"
                elif re.match(r"^\*+$", body):
                    kind = "pure of %d signs" % len(body) if len(body) <= 2 or len(body) > 80 else "pure other"
                else:
                    kind = "star run with text after it"
                notconv.append((kind, name, idx[j] + 1, body[:48]))
                stats["star_led_not_converted"] += 1
    print("sources %d; sources with fences %d; fences %d; lines changed %d; refusals %d; unclosed %d; kept inside block strings %d"
          % (stats["sources"], stats["sources_with_fences"], stats["fences"], stats["lines_changed"], stats["refusals"],
             stats["unclosed"], stats["star_inside_block_string_kept"]))
    print("star words of more than N signs changed inside fences, by length: %s" % dict(sorted(words.items())))
    kinds = collections.Counter(k for k, _n, _l, _t in notconv)
    print("star-led lines left as they are: %d; by kind: %s" % (len(notconv), dict(kinds)))
    for kind, name, lineno, text in notconv[:40]:
        print("   %-34s %s line %d: %s" % (kind, name, lineno, text))
    if apply and stats["refusals"] == 0:
        io.open(out_path, "w", encoding="utf-8", newline="").write("".join(out))
        print("written %s" % out_path)
    elif apply:
        print("not written: refusals present")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
