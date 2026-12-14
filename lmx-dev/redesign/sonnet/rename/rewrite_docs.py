#!/usr/bin/env python3
"""Rewrite the old qualified group paths written in the docs next to the draft (Module\\group\\method) to the new names.

Reads the report written by rename_groups.py (group_new, merged_into, mname). A path is rewritten only when its first
segment is a module of the draft and the path (or a prefix of it) names a renamed group or a method of one.
"""
import json
import re
import sys
from pathlib import Path


def load(report: Path):
    data = json.loads(report.read_text(encoding="utf-8"))
    group_new = {tuple(k.split("\\")): tuple(v.split("\\")) for k, v in data["group_new"].items()}
    mname = {}
    for key, value in data["mname"].items():
        group, method = key.split("::")
        mname[(tuple(group.split("\\")), method)] = value
    return group_new, mname


def make_renamer(group_new, mname):
    modules = {p[0] for p in group_new}

    def rename(path):
        if path in group_new:
            return group_new[path]
        if len(path) >= 2 and path[:-1] in group_new:
            return group_new[path[:-1]] + (mname.get((path[:-1], path[-1]), path[-1]),)
        return path

    def rename_tokens(segments):
        if segments[0] not in modules:
            return segments
        for n in range(len(segments), 1, -1):
            prefix = tuple(segments[:n])
            new = rename(prefix)
            if new != prefix:
                return list(new) + segments[n:]
        return segments

    return rename_tokens


def rewrite(text, rename_tokens, separator):
    sep = re.escape(separator)
    pattern = re.compile(r"(?<![\w\\])[A-Za-z_]\w*(?:" + sep + r"[A-Za-z_]\w*)+")
    count = 0

    def replace(match):
        nonlocal count
        segments = match.group(0).split(separator)
        new = rename_tokens(segments)
        if list(new) != segments:
            count += 1
            return separator.join(new)
        return match.group(0)

    return pattern.sub(replace, text), count


def main():
    report = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    targets = [Path(p) for p in sys.argv[2:] if not p.startswith("--")]
    group_new, mname = load(report)
    rename_tokens = make_renamer(group_new, mname)
    for target in targets:
        text = target.read_text(encoding="utf-8")
        separator = "\\\\" if target.suffix == ".json" else "\\"
        new, count = rewrite(text, rename_tokens, separator)
        print(target.name, "paths rewritten:", count)
        if apply and new != text:
            target.write_bytes(new.encode("utf-8"))


if __name__ == "__main__":
    main()
