#!/usr/bin/env python3
"""Reads one attempt of a driver (examples batch, 23 December 2026): the work folder run_batch.sh filled and the names the driver
holds. Prints one JSON object: the status; for each name the number its driver line gives (null when the run printed no such
line, MULTI when it printed more than one); the refusals, each with its words (the lines before `in <place>`, joined as the
single runner joins them) and the name its place belongs to (its run, or the one group it names); the refusals that name no
program; the TinyCC's first line; the tool's exit.
    python3 -B dev/k3-work/mac-haiku/examples-batch/read_attempt.py <work folder> <name> ...
From the root of the checkout."""
import json
import pathlib
import re
import sys

PROGRAMS = pathlib.Path("dev/k3-work/examples/programs")
GROUP = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$")


def groups(name):
    found = set()
    for line in (PROGRAMS / f"{name}.lm2").read_text(encoding="utf-8", errors="replace").split("\n"):
        one = GROUP.match(line)
        if one and one.group(1) != "include":
            found.add(one.group(1))
    return found


def text_of(path):
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def main():
    work = pathlib.Path(sys.argv[1])
    names = sys.argv[2:]
    owners = {}
    for name in names:
        for group in groups(name):
            owners.setdefault(group, []).append(name)
    status_file = text_of(work / "status").strip()
    result = {"status": status_file, "lines": {}, "refused": {}, "unattributed": [], "tcc": "", "tool_exit": None}
    if status_file.startswith("REFUSED") or status_file.startswith("RAN"):
        tool_out = text_of(work / "tool.out")
        match = re.search(r"tool: exit (\d+)", tool_out)
        result["tool_exit"] = int(match.group(1)) if match else None
    if status_file.startswith("REFUSED"):
        lines = [line.strip() for line in (tool_out + "\n" + text_of(work / "tool.err")).split("\n")
                 if line.strip() and not line.strip().startswith(("tool: exit", "L1Unit prints"))]
        words = []
        for line in lines:
            if line.startswith(("in ", "at ")):
                place = line.split(" ", 1)[1].strip()
                phrase = " ".join(words + [line])
                head = place.split("\\")[0]
                name = next((n for n in names if n.upper() == head), None)
                if name is None and len(owners.get(head, [])) == 1:
                    name = owners[head][0]
                if name is None:
                    result["unattributed"].append(phrase)
                elif name in result["refused"]:
                    result["refused"][name] += " | " + phrase
                else:
                    result["refused"][name] = phrase
                words = []
            else:
                words.append(line)
        if words:
            result["unattributed"].append(" ".join(words))
    elif status_file == "TCC":
        first = [line for line in text_of(work / "cc.out").split("\n") if line.strip() and not line.startswith("tool: exit")]
        result["tcc"] = first[0].strip() if first else ""
    elif status_file.startswith("RAN"):
        out = text_of(work / "run.out")
        for name in names:
            hits = re.findall(r"^" + re.escape(name) + r"\s+(-?[0-9]+)\s*$", out, re.M)
            result["lines"][name] = int(hits[0]) if len(hits) == 1 else (None if not hits else "MULTI " + ",".join(hits))
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
