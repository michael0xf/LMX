"""Run the former P0 parser over every kernel-draft module and test, and compare its refusals with the Python bootstrap.

    python -I old_p0_check.py --build2 /absolute/path/to/LMX/build2 [--rev REV] [--closure NAME|latest]
                              [--mode skip|blank] [--out DIR]

Steps:

1. Selects the closure (default ``latest``: the registered closure whose accepted revision is the newest commit in the
   LMX repository) and reads its pinned graph producer from ``build2/lmx_dev/config.json``. It only reads that file;
   it does not start the service, grants no permit and opens no compiler window.
2. Checks the producer's sha256 against the closure's pins manifest, as the service does.
3. Extracts ``lmx-dev/kernel-draft`` and ``lmx-dev/bootstrap`` at REV with ``git archive`` into a temporary folder.
4. Runs the producer with the argv of the service's ``check:syntax`` (``graph 0 entry 0 -- p0 FILE``), cwd
   ``<stage>/src`` and the closure environment. Exit 0 is a parse. A refusal is printed as
   ``P0 parse error CODE at LINE:COL: MESSAGE``; the old P0 stops at its first refusal.
5. Code 13 is the unclosed-level refusal (a source level decrease of more than one step without a tail cutter).

   ``--mode skip`` (the first pass, 7 Dec): such refusals are skipped (author: "such errors may be skipped"). A file
   that stopped on 13 is checked again as a temporary copy with ``---`` closers inserted at each intermediate level by
   the former rule (dev/leaf_writer/opus/l1/check_dedent.py --former-p0), so that the rest of the file is checked too.

   ``--mode blank`` (the pass on the draft with blank-line closers): nothing is skipped. Each code-13 refusal is a
   missed blank line. The tool records its original line and the dedent step there, inserts one blank line before it in
   a temporary copy, and goes on, so every missed place in the file is listed. A refusal at a single-level dedent is
   marked, since a blank line should not be needed there.

6. Tail probe: a file counts as checked whole only if the producer refuses an appended canary line
   ``"unterminated`` exactly on that line (code 19). Without this probe a silent stop at a tail cutter would pass.
7. Every other refusal is reported with the original file:line, the P0 message, and whether the Python bootstrap
   syntax phase (lmx-dev/bootstrap/syntax.py, parse_source) accepts the same original text.

Writes REPORT.md and results.json to --out. Nothing is written outside --out and a temporary folder that is removed.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REFUSAL = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): (.*)$")
UNCLOSED = 13
CANARY = '"unterminated'
CANARY_CODE = 19
SERVICE_CHECK_SYNTAX = ["0", "entry", "0", "--", "p0"]  # argv of check:syntax after the producer (config.json)
MAX_BLANKS = 300


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout.strip()


def choose_closure(config: dict, lmx_root: Path, requested: str) -> str:
    closures = config.get("closures", {})
    if requested != "latest":
        if requested not in closures:
            raise SystemExit(f"closure {requested!r} is not registered in the service configuration")
        return requested
    dated = []
    for name, entry in closures.items():
        revision = entry.get("acceptedRevision")
        if revision:
            dated.append((git(lmx_root, "log", "-1", "--format=%cI", revision), name))
    if not dated:
        raise SystemExit("no registered closure has an accepted revision")
    return max(dated)[1]


def depth(text: str) -> int | None:
    """Indentation depth in steps of four spaces; None for an empty or comment line (skipped by the rules)."""
    body = text.lstrip(" ")
    if not body or body.startswith("#"):
        return None
    return (len(text) - len(body)) // 4


def insert_closers(lines: list[str]) -> tuple[list[str], list[int | None]]:
    """Insert ``---`` at each intermediate level of a dedent of two or more steps (check_dedent.py --former-p0)."""
    out: list[str] = []
    origin: list[int | None] = []
    prev = 0
    for number, raw in enumerate(lines, 1):
        text = raw.rstrip("\r\n")
        current = depth(text)
        if current is None:
            out.append(raw)
            origin.append(number)
            continue
        body = text.lstrip(" ")
        if current <= prev - 2 and not body.startswith("---") and current != 0:
            for level in range(prev - 1, current, -1):
                out.append("    " * level + "---\n")
                origin.append(None)
        out.append(raw)
        origin.append(number)
        prev = current
    return out, origin


def step_before(lines: list[str], index: int) -> int | None:
    """The dedent step of the line at ``index`` against the previous code line (None when it is not a dedent)."""
    current = depth(lines[index].rstrip("\r\n"))
    if current is None:
        return None
    for back in range(index - 1, -1, -1):
        previous = depth(lines[back].rstrip("\r\n"))
        if previous is not None:
            return previous - current
    return None


def run_producer(graph: Path, stage_src: Path, env: dict, source: Path) -> tuple[int, str]:
    argv = [str(graph), *SERVICE_CHECK_SYNTAX, str(source)]
    run = subprocess.run(argv, cwd=str(stage_src), env=env, capture_output=True, timeout=300)
    return run.returncode, (run.stdout + run.stderr).decode("utf-8", "replace")


def first_refusal(output: str) -> tuple[int, int, int, str] | None:
    for line in output.splitlines():
        match = REFUSAL.search(line)
        if match:
            return int(match[1]), int(match[2]), int(match[3]), match[4]
    return None


def tail_probe(graph: Path, stage_src: Path, env: dict, lines: list[str], scratch: Path) -> dict:
    """Append the canary after the checked lines; the producer must refuse exactly that line with code 19.

    The canary sits at the depth of the last code line: a dedent before it would be refused as code 13 first.
    """
    body = "".join(line if line.endswith("\n") else line + "\n" for line in lines)
    canary_line = len(lines) + 1
    last = next((d for d in (depth(line.rstrip("\r\n")) for line in reversed(lines)) if d is not None), 0)
    probe = scratch / "tail.lm2"
    probe.write_text(body + "    " * last + CANARY + "\n", encoding="utf-8", newline="")
    code, output = run_producer(graph, stage_src, env, probe)
    refusal = first_refusal(output)
    ok = refusal is not None and refusal[0] == CANARY_CODE and refusal[1] == canary_line
    return {"checkedWhole": ok, "canaryLine": canary_line, "exitCode": code,
            "refusal": None if refusal is None else {"code": refusal[0], "line": refusal[1], "message": refusal[3]}}


def bootstrap_accepts(bootstrap_dir: Path, path: str, text: str) -> tuple[bool, str]:
    sys.path.insert(0, str(bootstrap_dir))
    try:
        from syntax import BootstrapError, parse_source
        try:
            parse_source(text, path)
            return True, ""
        except BootstrapError as error:
            return False, error.message
    finally:
        sys.path.remove(str(bootstrap_dir))


def check_file(graph, stage_src, env, path, relative, bootstrap_dir, scratch, mode) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    row = {"file": relative, "status": None, "exitCode": None, "refusal": None, "closers": 0,
           "blankLines": [], "tail": None, "bootstrapAccepts": None, "bootstrapMessage": ""}
    code, output = run_producer(graph, stage_src, env, path)
    row["exitCode"] = code
    if code == 0:
        row["status"] = "accepted"
        row["tail"] = tail_probe(graph, stage_src, env, lines, scratch)
        return row
    refusal = first_refusal(output)
    if refusal is None:
        row.update(status="unparsed", refusal={"message": output.strip()[-300:]})
    elif refusal[0] != UNCLOSED:
        row.update(status="refused", refusal={"code": refusal[0], "line": refusal[1], "column": refusal[2],
                                              "message": refusal[3]})
    elif mode == "skip":
        row.update(status="skipped-unclosed", refusal={"code": refusal[0], "line": refusal[1], "column": refusal[2],
                                                       "message": refusal[3]})
        closed, origin = insert_closers(lines)
        row["closers"] = sum(1 for item in origin if item is None)
        copy = scratch / "closed.lm2"
        copy.write_text("".join(closed), encoding="utf-8", newline="")
        code2, output2 = run_producer(graph, stage_src, env, copy)
        if code2 == 0:
            row["closedStatus"] = "accepted"
            row["tail"] = tail_probe(graph, stage_src, env, closed, scratch)
        else:
            second = first_refusal(output2) or (0, 0, 0, output2.strip()[-300:])
            mapped = origin[second[1] - 1] if 0 < second[1] <= len(origin) else None
            row["closedStatus"] = "refused"
            row["closedRefusal"] = {"code": second[0], "line": mapped, "copyLine": second[1], "column": second[2],
                                    "message": second[3]}
    else:  # blank
        current = list(lines)
        origin: list[int | None] = list(range(1, len(lines) + 1))
        for _ in range(MAX_BLANKS):
            copy = scratch / "blank.lm2"
            copy.write_text("".join(current), encoding="utf-8", newline="")
            code2, output2 = run_producer(graph, stage_src, env, copy)
            if code2 == 0:
                row["status"] = "blank-closed" if row["blankLines"] else "accepted"
                row["tail"] = tail_probe(graph, stage_src, env, current, scratch)
                break
            found = first_refusal(output2)
            if found is None:
                row.update(status="unparsed", refusal={"message": output2.strip()[-300:]})
                break
            if found[0] != UNCLOSED:
                mapped = origin[found[1] - 1] if 0 < found[1] <= len(origin) else None
                row.update(status="refused", refusal={"code": found[0], "line": mapped, "copyLine": found[1],
                                                      "column": found[2], "message": found[3]})
                break
            index = found[1] - 1
            original = origin[index]
            row["blankLines"].append({"line": original, "step": step_before(current, index),
                                      "singleLevel": step_before(current, index) == 1, "message": found[3]})
            current.insert(index, "\n")
            origin.insert(index, None)
        else:
            row.update(status="unparsed", refusal={"message": "more than %d blank lines needed" % MAX_BLANKS})
    if row["status"] is None:
        row["status"] = "unparsed"
    if row["status"] in ("refused", "skipped-unclosed", "unparsed", "blank-closed") or row["blankLines"]:
        accepts, message = bootstrap_accepts(bootstrap_dir, relative, text)
        row["bootstrapAccepts"], row["bootstrapMessage"] = accepts, message
    return row


def main() -> int:
    here = Path(__file__).resolve().parent
    repo = Path(git(here, "rev-parse", "--show-toplevel"))
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--build2", required=True, help="the build2 folder of the LMX checkout (lmx_dev/config.json)")
    parser.add_argument("--rev", default="HEAD", help="commit whose kernel draft is checked")
    parser.add_argument("--closure", default="latest", help="registered closure name, or latest")
    parser.add_argument("--mode", choices=["skip", "blank"], default="skip")
    parser.add_argument("--out", default=str(here), help="folder for REPORT.md and results.json")
    args = parser.parse_args()

    build2 = Path(args.build2).resolve()
    config = json.loads((build2 / "lmx_dev" / "config.json").read_text(encoding="utf-8"))
    name = choose_closure(config, build2.parent, args.closure)
    closure = config["closures"][name]
    graph = Path(closure["variables"]["graph"])
    stage_src = Path(closure["stage"]) / "src"
    if not graph.is_file() or not stage_src.is_dir():
        raise SystemExit(f"closure {name}: producer or stage source folder is missing")
    digest = sha256(graph)
    pinned = {}
    for line in Path(closure["pinsManifest"]).read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split(None, 1)
        if len(parts) == 2:
            pinned[os.path.normcase(os.path.abspath(parts[1].strip().lstrip("*")))] = parts[0].lower()
    if pinned.get(os.path.normcase(os.path.abspath(str(graph)))) != digest:
        raise SystemExit(f"closure {name}: producer {graph} does not match its pinned hash")
    env = dict(os.environ, **config.get("environment", {}))
    revision = git(repo, "rev-parse", args.rev)
    short = git(repo, "rev-parse", "--short", args.rev)

    work = Path(tempfile.mkdtemp(prefix="old-p0-"))
    try:
        archive = subprocess.run(["git", "-C", str(repo), "archive", revision, "lmx-dev/kernel-draft",
                                  "lmx-dev/bootstrap"], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(work)], input=archive, check=True)
        kernel = work / "lmx-dev" / "kernel-draft"
        bootstrap_dir = work / "lmx-dev" / "bootstrap"
        sources = sorted((kernel / "kernel").glob("*.lm2")) + sorted((kernel / "tests").glob("*.lm2"))
        scratch = work / "scratch"
        scratch.mkdir()
        results = []
        for path in sources:
            relative = path.relative_to(work).as_posix()
            row = check_file(graph, stage_src, env, path, relative, bootstrap_dir, scratch, args.mode)
            results.append(row)
            print(f"{row['status']} {relative} blank={len(row['blankLines'])} closers={row['closers']}", flush=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    count = lambda status: sum(r["status"] == status for r in results)  # noqa: E731
    checked_whole = sum(bool(r.get("tail") and r["tail"]["checkedWhole"]) for r in results)
    summary = {"revision": revision, "mode": args.mode, "closure": name,
               "acceptedRevision": closure.get("acceptedRevision"), "producer": str(graph),
               "producerSha256": digest, "pinned": True, "files": len(results),
               "accepted": count("accepted"), "blankClosed": count("blank-closed"),
               "skippedUnclosed": count("skipped-unclosed"),
               "skippedClosedAccepted": sum(r.get("closedStatus") == "accepted" for r in results),
               "missedBlankLines": sum(len(r["blankLines"]) for r in results),
               "singleLevelBlankLines": sum(item["singleLevel"] for r in results for item in r["blankLines"]),
               "otherRefusals": count("refused"), "unparsed": count("unparsed"),
               "checkedWhole": checked_whole,
               "generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    (out / "results.json").write_text(json.dumps({"summary": summary, "files": results}, indent=2,
                                                 ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    write_report(out / "REPORT.md", summary, results, short)
    print(json.dumps(summary, ensure_ascii=False))
    return 0


def write_report(path: Path, summary: dict, results: list[dict], short: str) -> None:
    head = [f"# Старый P0 на ядре черновика: `{short}` (режим `{summary['mode']}`)", "",
            f"- Коммит: `{summary['revision']}`",
            f"- Замыкание: `{summary['closure']}`, принятая ревизия `{summary['acceptedRevision']}`; продюсер "
            f"`{summary['producer']}`, sha256 `{summary['producerSha256']}` совпадает с закреплённым.",
            f"- Файлов: {summary['files']}. Принято без изменений: {summary['accepted']}. Принято после пустых "
            f"строк: {summary['blankClosed']}. Пропущено по незакрытому уровню (код 13): {summary['skippedUnclosed']}, "
            f"из них принято с закрывающими строками: {summary['skippedClosedAccepted']}. Пропущенных пустых строк: "
            f"{summary['missedBlankLines']}, из них одноуровневых: {summary['singleLevelBlankLines']}. Других отказов: "
            f"{summary['otherRefusals']}. Не разобрано: {summary['unparsed']}.",
            f"- Проверено целиком (канарейка на последней строке дала отказ 19): {summary['checkedWhole']} из "
            f"{summary['files']}.",
            f"- Сформировано: {summary['generated']}", ""]
    lines = head + ["## Другие отказы старого P0 (не код 13)", ""]
    others = [r for r in results if r["status"] in ("refused", "unparsed")]
    if not others:
        lines.append("Нет.")
    else:
        lines += ["| Файл | Строка | Сообщение старого P0 | Python-затравка принимает тот же текст |", "| --- | --- | --- | --- |"]
        for r in others:
            ref = r["refusal"]
            verdict = {True: "да", False: "нет"}.get(r.get("bootstrapAccepts"), "—")
            lines.append(f"| `{r['file']}` | {ref.get('line') or '—'} | {ref.get('message', '')} | {verdict} |")
    lines += ["", "## Пропущенные пустые строки (код 13; режим blank)", ""]
    blanks = [(r, item) for r in results for item in r["blankLines"]]
    if not blanks:
        lines.append("Нет.")
    else:
        lines += ["| Файл | Строка | Шаг спуска | Одноуровневый |", "| --- | --- | --- | --- |"]
        for r, item in blanks:
            lines.append(f"| `{r['file']}` | {item['line']} | {item['step']} | {'да' if item['singleLevel'] else 'нет'} |")
    lines += ["", "## Пропущенные отказы по незакрытому уровню (режим skip)", ""]
    skipped = [r for r in results if r["status"] == "skipped-unclosed"]
    if not skipped:
        lines.append("Нет.")
    else:
        lines += ["| Файл | Первая строка | Закрывающих строк | Проверено целиком | Python-затравка принимает |",
                  "| --- | --- | --- | --- | --- |"]
        for r in skipped:
            whole = "да" if r.get("tail") and r["tail"]["checkedWhole"] else "нет"
            accepts = {True: "да", False: "нет"}.get(r.get("bootstrapAccepts"), "—")
            lines.append(f"| `{r['file']}` | {r['refusal']['line']} | {r['closers']} | {whole} | {accepts} |")
    lines += ["", "## Принято старым P0 без изменений", ""]
    accepted = [r["file"] for r in results if r["status"] == "accepted"]
    lines += [f"- `{name}`" for name in accepted] or ["Нет."]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.exit(main())
