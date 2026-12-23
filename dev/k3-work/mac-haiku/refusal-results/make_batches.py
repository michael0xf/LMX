#!/usr/bin/env python3
"""Writes the batch files of the refusal runs (mac-haiku, 23 December 2026, for mac-numbers) into batches/<job>/<job>.lm2: the
modules of the programs of one job, concatenated (each keeps its own name; one include line per distinct include), and a driver
unit that calls the run of each program once. Also writes batches/manifest.tsv: job, driver, program file, kind, top module, and
every column-0 module the program defines. Nothing is translated here.
    python3 -B dev/k3-work/mac-haiku/refusal-results/make_batches.py   (from the checkout root)"""
import pathlib
import re

ROOT = pathlib.Path.cwd()
HERE = ROOT / "dev/k3-work/mac-haiku/refusal-results"
REFUSED = ROOT / "dev/k3-work/mac-haiku/decimal-type/refused"
WORDS = ROOT / "dev/k3-work/mac-haiku/type-words"
OUT = HERE / "batches"
MODULE = re.compile(r"^([A-Z][A-Za-z0-9_]*):\s*$")
INCLUDE = re.compile(r"^include:")
CHECK = ["refused_add.lm2", "refused_if_decimal.lm2", "control_assign.lm2"]


def modules(text):
    """The modules a text defines at column 0, in order."""
    return [found.group(1) for found in (MODULE.match(line) for line in text.split("\n")) if found]


def kind_of(name):
    if name.startswith("control_"):
        return "control"
    if name.startswith("type_words_"):
        return "type-word"
    return "refusal"


def top_of(name, names):
    """The module that holds run: the file's first module, or NumbersWords<Cap> for a type word."""
    if kind_of(name) == "type-word":
        return next(one for one in names if one.startswith("NumbersWords"))
    return names[0]


def driver(name, tops):
    lines = [f"# {name}: calls the run of each program of this job once, in order. A refused program stops the translation; the tool",
             "# names each refused method with its words, and no product is made.",
             f"{name}:",
             "    import: @layout",
             "    return: int",
             "    run:",
             "        code :int 0"]
    lines += [f"        code := {top}\\run()" for top in tops]
    lines += ["        return: 0"]
    return "\n".join(lines) + "\n"


def assemble(job, driver_name, sources):
    """sources: [(file name, folder, text)]. Returns the job's text and the manifest rows."""
    includes, bodies, tops, rows, seen = [], [], [], [], set()
    for name, folder, text in sources:
        kept = []
        for line in text.split("\n"):
            if INCLUDE.match(line):
                if line not in includes:
                    includes.append(line)
                continue
            kept.append(line)
        body = "\n".join(kept).strip("\n")
        names = modules(body)
        for one in names:
            assert one not in seen, f"{job}: module {one} is defined twice"
            seen.add(one)
        top = top_of(name, names)
        tops.append(top)
        rows.append((job, driver_name, name, kind_of(name), top, ",".join(names)))
        bodies.append(f"# from {folder}/{name}\n" + body)
    text = "\n".join(includes) + ("\n\n" if includes else "")
    text += f"# {job} of the refusal runs (mac-haiku, 23 December 2026, for mac-numbers): {len(sources)} programs, concatenated by make_batches.py.\n\n"
    text += "\n\n".join(bodies) + "\n\n" + driver(driver_name, tops)
    return text, rows


def main():
    refusal = sorted(REFUSED.glob("*.lm2"))
    assert len(refusal) == 55, len(refusal)
    words = sorted(WORDS.glob("type_words_*.lm2"))
    assert len(words) == 7, len(words)
    plan = [
        ("check", "DriverRefusalCheck", [(name, REFUSED, (REFUSED / name).read_text(encoding="utf-8")) for name in CHECK]),
        ("batch1", "DriverRefusal1", [(p.name, REFUSED, p.read_text(encoding="utf-8")) for p in refusal[0:18]]),
        ("batch2", "DriverRefusal2", [(p.name, REFUSED, p.read_text(encoding="utf-8")) for p in refusal[18:36]]),
        ("batch3", "DriverRefusal3", [(p.name, REFUSED, p.read_text(encoding="utf-8")) for p in refusal[36:55]]),
        ("typewords", "DriverTypeWords", [(p.name, WORDS, p.read_text(encoding="utf-8")) for p in words]),
    ]
    manifest = ["job\tdriver\tprogram\tkind\ttop module\tmodules"]
    for job, driver_name, sources in plan:
        folder = OUT / job
        folder.mkdir(parents=True, exist_ok=True)
        text, rows = assemble(job, driver_name, sources)
        (folder / f"{job}.lm2").write_text(text, encoding="utf-8")
        manifest += ["\t".join(row) for row in rows]
        print(f"{job}: {len(sources)} programs, driver {driver_name}, file {(folder / (job + '.lm2')).relative_to(ROOT)}")
    (OUT / "manifest.tsv").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"manifest: {len(manifest) - 1} rows")


if __name__ == "__main__":
    main()
