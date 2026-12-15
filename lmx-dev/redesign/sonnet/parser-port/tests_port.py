r"""Records of the old parsers' tests for the author's parser set (design/stage-2-parser/PARSER-LEVELS.md, the tests section). A development
script. It reads the sources the old suites hold, has the former P0 (win-s5-19) and the new parser read them, and for each one the two read
alike (the tree of the former P0 converted as the set converts its records, the short form after `:=` written as atoms, a trailer as the Frame
the new parser reads; or the same refusal) it writes the file into the set and a record after the author's records. The others are listed
with the class they are in, for the person who judges them.

usage: python -I -B tests_port.py PROBE_EXE WORKDIR REPO_ROOT PLAN_TSV [--apply]
Without --apply nothing is written but the plan.
"""
import collections
import os
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import level_compare as lc  # noqa: E402
import level_corpora as corpora  # noqa: E402
import level_tests as lt  # noqa: E402

OLD_CONFIGURED = os.environ.get("LMX_PREVIOUS_REPO", "")
OLD_WORKED = pathlib.Path(OLD_CONFIGURED)
AUTHORITY = ("the former P0 (win-s5-19 graph tool, `0 entry 0 -- p0 FILE`), run on 10 Dec 2026 by Sonnet for design/stage-2-parser/PARSER-LEVELS.md; "
             "the tree as the set converts its records (the spellings the graph does not keep dropped, a string as its value, a square as a Square){extra}")


def digest(data):
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def retired(repo):
    """The imports a recorded revision retired (provenance/parser-tests.json, removed_by): the check of the documents forbids their return; their
    counterparts are the pending cohort of tests/parser/current/imported_revision_2026-12-01."""
    inventory = json.loads((repo / "provenance/parser-tests.json").read_text(encoding="utf-8"))
    return {item["sha256"] for item in inventory["files"] if item.get("removed_by")}


def candidates(repo):
    """(origin, name for the file, source text, where the file is) of every source to port."""
    if not OLD_CONFIGURED or not OLD_WORKED.is_dir():
        raise RuntimeError("UNAVAILABLE: set LMX_PREVIOUS_REPO for this historical comparison")
    found = []
    gone = retired(repo)
    # the old worked version's lmx tests: the contract of its tree, its tests, its fixtures; those the imported suite holds are read there
    imported = repo / "tests/parser/imported"
    held = {}
    for path in imported.rglob("*"):
        if path.is_file():
            held.setdefault(digest(path.read_bytes()), path)
    for path in sorted(list((OLD_WORKED / "tests").glob("*.lmx")) + list((OLD_WORKED / "tests/p0_tree_contract").glob("*.lmx"))
                       + list((OLD_WORKED / "tests/fixtures").glob("*.lmx"))):
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() in gone:
            continue
        here = held.get(digest(data))
        relative = path.relative_to(OLD_WORKED / "tests").as_posix()
        target = here if here is not None else imported / "01-old-worked/tests" / relative
        found.append(("old worked version tests/" + relative, "ow__" + relative.replace("/", "__"), data.decode("utf-8"), target, here is None))
    # the imported suites' own lmx sources the old tests above do not repeat
    seen = {digest(item[2].encode("utf-8")) for item in found}
    for path in sorted(imported.rglob("*.lmx")):
        data = path.read_bytes()
        if digest(data) in seen:
            continue
        seen.add(digest(data))
        found.append(("imported " + path.relative_to(imported).as_posix(), "im__" + path.relative_to(imported).as_posix().replace("/", "__"),
                      data.decode("utf-8", "replace"), path, False))
    return found


def curated(repo):
    """The cases written for PARSER-LEVELS.md: the level cases of the author's pair and its variants, the Mix placements, the lines that begin
    with a `;` under a short form with a tail (the case the port was wrong in), a mark after a fence. They stand in tests/parser/current."""
    found = []
    current = repo / "tests/parser/current"
    for corpus, only in (("hand", None), ("mix", None), ("mix_fence", None), ("colon", None)):
        for name, text in getattr(corpora, corpus)().items():
            # a source this one reads unlike where only the spaces differ would need an entry in the no-space catalogue: the refusal 17 of a
            # column that is no level stays in the corpus of the comparison
            if (corpus, name) in (("mix", "mark_block_string_payload"), ("hand", "author_in_block_between"), ("hand", "short_in_short_deeper_second")):
                continue
            found.append((f"level_corpora.{corpus}.{name}", f"levels_{corpus}_{name}.lmx", text, current / f"levels_{corpus}_{name}.lmx", True))
    for name, text in corpora.semicolon_lines().items():
        lines = text.rstrip("\n").split("\n")
        if len(lines) == 2 and lines[0].startswith(("f: a", "g: f: a", "x: 5")) and lines[1].startswith("    ") and lines[1].strip().startswith(";"):
            found.append((f"level_corpora.semicolon_lines.{name}", f"levels_{name}.lmx", text, current / f"levels_{name}.lmx", True))
    return found


def main():
    probe, workdir, repo, plan = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]), sys.argv[4]
    apply = "--apply" in sys.argv
    if apply:
        raise SystemExit("PENDING_KERNEL3: historical P0 output cannot be installed as current expectations; port reviewed sources and record a pending expectation instead")
    current = repo / "tests/parser/current"
    held = {digest(path.read_bytes()) for path in current.rglob("*") if path.is_file()}
    pool = candidates(repo) + (curated(repo) if "--curated" in sys.argv else [])
    items, seen_here = [], set()
    for item in pool:
        key = digest(item[2].encode("utf-8"))
        if key in held or key in seen_here:
            continue
        seen_here.add(key)
        items.append(item)
    sources = {name: text for _, name, text, _, _ in items}
    names = lc.write_sources(workdir, sources)
    news = lc.new_trees(probe, str(workdir), names)
    records, rows = [], []
    classes = collections.Counter()
    recorded = {record["path"] for record in json.loads((current / "expectations.json").read_text(encoding="utf-8"))}
    for (origin, name, text, target, copy), file in zip(items, names):
        path = workdir / file
        plain = lc.old_tree(lc.OLD, path)
        flags = lc.old_tree(lc.OLD, path, flags=True)
        new = lc.normal(news.get(file, ""))
        old = lt.converted(plain)
        extra = ""
        # the tree the new parser prints is the one a record may hold; a glued square read as the word and a Square is another representation
        kind = "SAME" if old == new else None
        if kind is None and re.search(r"\bASSIGN\b", flags):
            derived = lt.converted(lt.assign_as_atoms(flags))
            if derived == new:
                kind, old = "SAME after := as an atom", derived
                extra = "; a short form after `:=` is written as the atoms the new parser reads (`:=` is an atom: author, 9 Dec 2026)"
        if not new.startswith("REFUSED") and "<<" not in new:
            try:
                new = "\n".join(lt.unglued(new.split("\n")))
            except Exception:
                pass
        if kind is None:
            if re.search(r"P0 parse error (13|21|22) ", plain):
                kind = "documented: refusal accepted now"
            elif "," in text:
                kind = "layer: comma"
            elif lt.loose(old) == lt.loose(new):
                kind = "representation: squares, composite heads"
            else:
                kind = "UNEXPLAINED"
        classes[kind] += 1
        rows.append((origin, str(target.relative_to(repo)).replace("\\", "/"), kind, "yes" if str(target.relative_to(repo)).replace("\\", "/") in recorded else "no"))
        if not kind.startswith("SAME"):
            continue
        record = {"path": str(target.relative_to(repo)).replace("\\", "/")}
        if old.startswith("REFUSED"):
            _, code, place = old.split(" ")[:3]
            record.update({"exit": 1, "diagnostic": f"{code}@{place}"})
        else:
            record["exit"] = 0
            record["stdout_exact"] = old.rstrip("\n") + "\n"
        record["authority"] = AUTHORITY.format(extra=extra)
        record["history"] = f"added by Sonnet, 10 Dec 2026, from {origin} (PARSER-LEVELS.md, the tests section)"
        records.append((record, text, target, copy))
    pathlib.Path(plan).write_text("origin\tfile\tclass\thas a record\n" + "".join("\t".join(row) + "\n" for row in rows), encoding="utf-8", newline="\n")
    for kind, count in sorted(classes.items()):
        print(f"{count:5d}  {kind}")
    print(len(items), "sources;", len(records), "records to write")
    if not apply:
        return
    expectations = current / "expectations.json"
    data = json.loads(expectations.read_text(encoding="utf-8"))
    paths = {record["path"] for record in data}
    added = 0
    for record, text, target, copy in records:
        if record["path"] in paths:
            continue
        if copy:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(text.encode("utf-8"))
        data.append(record)
        added += 1
    expectations.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("records added:", added)


if __name__ == "__main__":
    main()
