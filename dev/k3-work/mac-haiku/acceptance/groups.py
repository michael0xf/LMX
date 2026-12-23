#!/usr/bin/env python3
"""The two groups of the table of mac-sonnet on d91c2a732 (mac-haiku, 23 December 2026, by mac-opus's word): one line for the seven rows that
1cf999044 added with expected exit 0, and one line for haiku's eight programs (c.lmx_thread_current, for fifth), each with its outcome, and the
refusal words where a case stops. Appends the section `## Two groups` to the table written by run_cases.py; an earlier section is replaced.
    python3 -B dev/k3-work/mac-haiku/acceptance/groups.py <table.md>
"""
import re
import sys
from collections import Counter
from pathlib import Path

SEVEN = ["array_block_copy", "mail_admit_ends", "mail_admit_posts", "mail_admit_takes", "mail_admit_skips", "turn_lent", "translate_asked"]
EIGHT = ["parser_service", "running", "executor", "executor_mail", "executor_close_deferred", "enter_probe", "branch_copy", "service_text"]
ROW = re.compile(r"^\| (?P<case>[^|]+?) \| (?P<entry>.+?) \| (?P<outcome>same|note|different|crash|hang|not-run) \| (?P<words>.*) \|$")
SHOW_WORDS = {"note", "different", "crash", "hang", "not-run"}


def read_rows(text):
    found = {}
    for line in text.splitlines():
        match = ROW.match(line)
        if match:
            found[match.group("case").strip()] = (match.group("outcome"), match.group("words").strip("` "))
    return found


def group_line(title, names, found):
    parts, counts = [], Counter()
    for name in names:
        if name not in found:
            parts.append(f"`{name}` is not in the table")
            counts["missing"] += 1
            continue
        outcome, words = found[name]
        counts[outcome] += 1
        if outcome in SHOW_WORDS and words:
            parts.append(f"`{name}` {outcome} «{words}»")
        else:
            parts.append(f"`{name}` {outcome}" + (f" {words}" if words else ""))
    summary = ", ".join(f"{word} {count}" for word, count in sorted(counts.items()))
    return f"- {title}: " + "; ".join(parts) + f". Counts: {summary}."


def main(path):
    table = Path(path)
    text = table.read_text(encoding="utf-8")
    head = text.split("\n## Two groups")[0].rstrip("\n")
    found = read_rows(text)
    section = ("\n\n## Two groups\n\n"
               + group_line("the seven rows that 1cf999044 added with expected 0", SEVEN, found) + "\n"
               + group_line("haiku's eight programs (c.lmx_thread_current, for fifth), expected 0", EIGHT, found) + "\n")
    table.write_text(head + section, encoding="utf-8")
    print(section.strip())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
