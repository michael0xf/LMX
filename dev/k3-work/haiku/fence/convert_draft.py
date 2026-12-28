#!/usr/bin/env python3
"""convert_draft.py [--apply] DRAFT.json   (haiku, 28 December 2026; Opus's order for the parser draft of Astra)

The raw-comment samples of Astra's parser draft (lmx-dev/redesign/astra/parser_stream_samples.pending.json) are written with the
sign of the author's order of 28 December: `#` instead of `*` (dev/k3-actors/fable/AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md, section 2;
grammar 2.7). The text rule is the one of apply_fence.py (the same scan): a pure line of N signs, 3 <= N <= 80, in column 0 opens a
raw block and the next equal line closes it; the star words of more than N inside it become the same number of `#`; `*` outside
a fence stays. One line is added to that rule for the sample refused_raw_long: a pure line of 81 or more signs is no fence, and
its signs become `#` (read by the general rules of the sign `#`; the expectation is what the reader says for that text).

Only the samples with a raw sign are read: raw*, refused_raw_*, zero_raw, comment_raw* (the sample `stars`, `** x`, is no raw sample
and stays). Each changed source gets its new sourceSha256 (UTF-8 of the source). The JavaScript parser's results in `syntax` were
given to the OLD text on 14 December and stay as they are: they are the record of that parser, not of the new text. The top-level
key `revision` (appended) says what changed.

Dry run by default. --apply writes the file (the same JSON layout: indent 2, UTF-8, LF). Exit 0 when every changed sample is clean,
3 when a sample was refused by the scan (it is then left as it is), 2 on usage errors.
"""
import hashlib
import importlib.util
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "apply_fence", os.path.join(HERE, "apply_fence.py"))
apply_fence = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(apply_fence)

RAW_NAME = re.compile(r"^(raw|refused_raw_|zero_raw|comment_raw)")
LONG_PURE = re.compile(r"^(\*{81,})$")
REVISION_DATE = "2026-12-28"


def has_raw_sign(name, source):
    return bool(RAW_NAME.match(name)) and "*" in source


def convert(source):
    """Returns (new_source, changed_line_count, fences, refusals, notes, star_words)."""
    lines = source.splitlines(keepends=True)
    apply_fence.CURRENT[0] = "sample"
    del apply_fence.NOTES[:]
    del apply_fence.CHANGED_WORDS[:]
    changes, fences, refusals = apply_fence.scan(lines)
    for index, line in enumerate(lines):
        body = line.rstrip("\r\n")
        end = line[len(body):]
        if index in changes:
            continue
        if LONG_PURE.match(body):
            changes[index] = "#" * len(body) + end
    for index, new_line in changes.items():
        lines[index] = new_line
    new_source = "".join(lines)
    return (new_source, len(changes), fences, list(refusals),
            list(apply_fence.NOTES), list(apply_fence.CHANGED_WORDS))


def main(argv):
    apply = "--apply" in argv
    paths = [a for a in argv if a != "--apply"]
    if len(paths) != 1:
        print("usage: convert_draft.py [--apply] DRAFT.json")
        return 2
    path = paths[0]
    raw_text = io.open(path, encoding="utf-8", newline="").read()
    draft = json.loads(raw_text)
    refused = 0
    changed_names = []
    for sample in draft["samples"]:
        name, source = sample["name"], sample["source"]
        if not has_raw_sign(name, source):
            continue
        new_source, lines_changed, fences, refusals, notes, words = convert(source)
        if refusals:
            refused += 1
            print("REFUSED %s: %s" % (name, "; ".join(refusals)))
            continue
        for note in notes:
            print("NOTE %s: %s" % (name, note))
        for word in words:
            print("   %s: word of %d signs changed to hashes" % (name, len(word)))
        if new_source == source:
            print("%s: no change" % name)
            continue
        print("%s: %d fence(s), %d line(s) changed; first line %r -> %r"
              % (name, fences, lines_changed, source.splitlines()[0][:30], new_source.splitlines()[0][:30]))
        sample["source"] = new_source
        sample["sourceSha256"] = hashlib.sha256(new_source.encode("utf-8")).hexdigest()
        changed_names.append(name)
    if refused:
        print("refused %d sample(s): nothing written" % refused)
        return 3
    draft["revision"] = {
        "by": "haiku",
        "date": REVISION_DATE,
        "order": "the author's order of 28 December 2026: the raw comment fence is written with `#` (grammar 2.7)",
        "rule": "apply_fence.py text rule; a pure line of 81 or more signs becomes `#` (refused_raw_long)",
        "changed": changed_names,
        "syntax": "the JavaScript parser results (14 December) stay for the old text of these samples",
    }
    print("changed %d sample(s): %s" % (len(changed_names), ", ".join(changed_names)))
    if apply:
        body = json.dumps(draft, ensure_ascii=False, indent=2) + "\n"
        io.open(path, "w", encoding="utf-8", newline="\n").write(body)
        print("written %s" % path)
    else:
        print("dry run: nothing written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
