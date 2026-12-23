#!/usr/bin/env python3
"""Collects the refusal runs (mac-haiku, 23 December 2026, for mac-numbers) into results.tsv: one row for each of the 62 programs
(52 refusal forms, 3 controls, 7 type words) with the columns program, kind, exit, first message, named in batch, single run
agrees, note. Reads batches/manifest.tsv, the job folders build/mac-haiku/refusal/runs/job_<job>/ (their tool.out and product/),
the single-run folders named in SINGLE, and the run.sh lines kept beside each folder as <folder>.say. Prints the counts and finds.
    python3 -B dev/k3-work/mac-haiku/refusal-results/collect.py   (from the checkout root)"""
import collections
import pathlib
import re

ROOT = pathlib.Path.cwd()
HERE = ROOT / "dev/k3-work/mac-haiku/refusal-results"
RUNS = ROOT / "build/mac-haiku/refusal/runs"
MANIFEST = HERE / "batches/manifest.tsv"
RESULTS = HERE / "results.tsv"
EXPECTED = [
    ("no row for this sign and these TYPEs", "1 (no row for this sign)"),
    ("no row of the conversion table for these TYPEs", "2 (no row of the conversion table)"),
    ("no common TYPE in the table", "3 (no common TYPE)"),
]
CHECK = ["refused_add.lm2", "refused_if_decimal.lm2", "control_assign.lm2"]
SINGLE = {
    "refused_add.lm2": "check_refused_add",
    "refused_if_decimal.lm2": "check_single_refused_if_decimal",
    "control_assign.lm2": "check_single_control_assign",
    "control_pointer.lm2": "single_control_pointer",
    "control_return.lm2": "single_control_return",
}
KIND_ORDER = {"refusal": 0, "control": 1, "type-word": 2}


def clean(text):
    return " ".join(text.replace("\t", " ").split())


def head_of(place):
    """The module a refusal place belongs to. `Module\\method` names it; `the name l_<Module>_<...>` is the C name of a module's
    function; `the name <word>` names a method by a word (a type word, for check 4)."""
    if place.startswith("the name "):
        name = place[len("the name "):].strip()
        found = re.match(r"l_([A-Za-z][A-Za-z0-9]*)_", name)
        return found.group(1) if found else name
    return place.split("\\")[0]


def tool_out(folder):
    """The exit of the tool, the phrases it printed as (place head, phrase), and its note lines, from one folder's tool.out."""
    path = folder / "tool.out"
    if not path.exists():
        return None, [], []
    exit_code, phrases, words, notes = None, [], [], []
    for raw in path.read_text(encoding="utf-8", errors="replace").split("\n"):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("tool: exit "):
            exit_code = int(line.rsplit(" ", 1)[1])
        elif line.startswith("L1Unit prints"):
            notes.append(line)
        elif line.startswith(("in ", "at ")):
            place = line.split(" ", 1)[1].strip()
            phrases.append((head_of(place), " ".join(words + [line])))
            words = []
        else:
            words.append(line)
    if words:
        phrases.append(("", " ".join(words)))
    return exit_code, phrases, notes


def say_line(label):
    """The line run.sh printed for one run (kept beside the run's folder as <label>.say)."""
    path = RUNS / f"{label}.say"
    if not path.exists():
        return ""
    for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
        if re.search(r": (translated|not translated|not prepared)", line):
            return line.strip()
    return ""


def job_result(job, progs, programs):
    folder = RUNS / f"job_{job}"
    if not folder.exists():
        return {"missing": True}
    exit_code, phrases, notes = tool_out(folder)
    translated = (folder / "product" / "lmx.c").exists()
    if exit_code is None and translated:
        exit_code = 0
    owner = {}
    for program in progs:
        for module in programs[program]["modules"]:
            owner[module] = program
    named, unattributed = collections.defaultdict(list), []
    for head, phrase in phrases:
        program = owner.get(head)
        if program is None and f"type_words_{head}.lm2" in progs:
            program = f"type_words_{head}.lm2"
        if program is None:
            unattributed.append(phrase)
        else:
            named[program].append(phrase)
    return {"missing": False, "exit": exit_code, "translated": translated, "named": named,
            "unattributed": unattributed, "notes": notes, "say": say_line(f"job_{job}")}


def single_result(label):
    folder = RUNS / label
    if not folder.exists():
        return None
    exit_code, phrases, _ = tool_out(folder)
    translated = (folder / "product" / "lmx.c").exists()
    if exit_code is None and translated:
        exit_code = 0
    say = say_line(label)
    run = re.search(r"built, run: exit (\d+)", say)
    return {"exit": exit_code, "phrases": phrases, "translated": translated,
            "run": int(run.group(1)) if run else None, "say": say}


def tail(say):
    """The part of a run.sh line after the program's name."""
    return say.split(": ", 1)[1] if ": " in say else say


def main():
    manifest = [line.split("\t") for line in MANIFEST.read_text(encoding="utf-8").splitlines()[1:]]
    programs, members = {}, collections.defaultdict(list)
    for job, _driver, program, kind, top, modules in manifest:
        programs.setdefault(program, {"kind": kind, "top": top, "modules": modules.split(",")})
        members[program].append(job)
    jobs = {}
    for job in sorted({row[0] for row in manifest}):
        progs = [p for p in programs if job in members[p]]
        jobs[job] = job_result(job, progs, programs)
    rows, cats, finds, verdicts, other = [], [], [], [], []
    for program in sorted(programs, key=lambda p: (KIND_ORDER[programs[p]["kind"]], p)):
        info = programs[program]
        kind = info["kind"]
        regular = next(j for j in members[program] if j != "check")
        reg = jobs[regular]
        if reg["missing"]:
            other.append(f"{program}: job {regular} has no run folder")
            continue
        found = reg["named"].get(program, [])
        named = bool(found)
        single = single_result(SINGLE[program]) if program in SINGLE else None
        if single is not None and single["exit"] is not None:
            exit_text = str(single["exit"])
        elif named:
            exit_text = str(reg["exit"])
        else:
            exit_text = "-"
        notes, tag = [], None
        if named:
            tag = next((label for words, label in EXPECTED if words in found[0]), None)
            notes.append(f"word {tag}" if tag else "word not one of the three")
            if len(found) > 1:
                notes.append(f"{len(found)} refusals")
        if single is not None:
            if single["translated"]:
                notes.append("single run: " + tail(single["say"]))
            else:
                notes.append(f"single run: tool exit {single['exit']}")
        if kind == "refusal":
            if named:
                cat = "refusal: expected word" if tag else "refusal: another word"
            else:
                cat = "refusal: not named (find)"
                notes.append(f"not named in batch {regular}")
                finds.append(f"{program} (batch {regular}: not named; tool exit {reg['exit']})")
        elif kind == "control":
            if named:
                cat = "control: refused"
            elif single is not None and single["translated"] and single["run"] == 0:
                cat = "control: translated, built, run exit 0"
            else:
                cat = "control: other"
            notes.append(f"not named in batch {regular}" if not named else "named in batch")
        else:
            cat = "type-word: refused" if named else "type-word: not refused"
            if not named:
                notes.append(f"not named in batch {regular}")
        # the batch's verdict against its own single run (the check programs, and the two controls with their own runs)
        agrees = "not checked"
        if single is not None:
            compare = jobs["check"] if program in CHECK else reg
            seen = compare["named"].get(program, [])
            if single["phrases"]:
                same = bool(seen) and clean(seen[0]) == clean(single["phrases"][0][1]) and compare["exit"] == single["exit"]
                agrees = "yes" if same else "no"
            elif single["translated"]:
                agrees = "yes" if not seen else "no"
            else:
                agrees = "no"
            verdicts.append(f"{program} (vs {'check' if program in CHECK else regular}): batch exit {compare['exit']}, "
                            f"named {'yes' if seen else 'no'}; single exit {single['exit']}, "
                            f"{'named' if single['phrases'] else ('translated' if single['translated'] else 'not translated')}"
                            f" -> agrees {agrees}")
        cats.append(cat)
        rows.append([program, kind, exit_text, clean(found[0]) if named else "", "yes" if named else "no", agrees,
                     "; ".join(notes) or "-"])
    for job, result in jobs.items():
        if not result.get("missing"):
            for phrase in result["unattributed"]:
                other.append(f"job {job}: unattributed phrase: {clean(phrase)}")
    lines = ["program\tkind\texit\tfirst message\tnamed in batch\tsingle run agrees\tnote"]
    lines += ["\t".join(row) for row in rows]
    RESULTS.write_text("\n".join(lines) + "\n", encoding="utf-8")
    counts = collections.Counter(cats)
    print(f"rows: {len(rows)} written to results.tsv")
    for key in sorted(counts):
        print(f"  {key}: {counts[key]}")
    print("exit values:", dict(collections.Counter(row[2] for row in rows)))
    print("check and own single runs:")
    for line in verdicts:
        print("  " + line)
    print("finds (refusal forms not named in their batch):")
    for line in finds or ["  none"]:
        print("  " + line)
    print("other:")
    for line in other or ["  none"]:
        print("  " + line)


if __name__ == "__main__":
    main()
