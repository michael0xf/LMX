"""Comparison of docs/tools/normalize_lmx_closers.py (reference, git archive c01683c94) with the L2 port on copies.

Usage (inside the application sandbox):
    python -I -B p10_matrix.py <reference script> <port exe> <work dir>

Every case is a small tree written to two copies (one per side). Four runs per case, on the same arguments:
  preview   : case --report r.json                      (no change of the files)
  check     : case --check                              (exit status and stdout)
  write     : case --write --relative-to case --report w.json   (files and report changed)
  write2    : the same write again                      (second run must change nothing)
The stdout bytes, the exit status and the report bytes must be equal on both sides; the file bytes after write and
after write2 must be equal. Tracebacks of the reference are compared by the exit status only.
"""
import json
import os
import random
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REF = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
WORK = Path(sys.argv[3]).resolve()
assert REF.is_file() and EXE.is_file()
PY = sys.executable
TRACE = re.compile(rb"Traceback \(most recent call last\):.*", re.S)

CASES = {}


def add(name, files, markdown=False, extra=()):
    CASES[name] = (dict(files), markdown, list(extra))


# the sources of the reference regression checks (docs/tools/test_normalize_lmx_closers.py)
add("one_level", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n    ---\n    Next:\n        int: y 2\n"})
add("multilevel_stays", {"t/a.lmx": "Root:\n    Item:\n        Inner:\n            int: x 1\n    ---\n    Next:\n        int: y 2\n"})
add("anon_group_stays", {"t/a.lmx": "Root:\n    ---\n        int: x 1\n"})
add("eof_closes", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n---\n"})
add("blank_closes", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n---\n\nNext:\n    int: y 2\n"})
add("unicode_separators", {"t/a.lmx": "Root:\n    []char: text \"a\u2028b\"\n--- # a\u0085b\x0cc\n"})
add("root_cutter_comments_blank", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n--- # root cutter\n# retained comment\n\n# next root field\nNext:\n    int: y 2\n"})
add("root_cutter_comments_eof", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n---\n# final comment\n"})
add("comment_without_blank", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n---\n# not an empty text line\nNext:\n    int: y 2\n"})
add("named_close_checked", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n    end: Item\n    Next:\n        int: y 2\n"})
add("unknown_end_stays", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n    end: Wrong\n"})
add("literals_are_payload", {"t/a.lmx": "Root:\n    []char: text \"--- end: Root\"\n"})
add("triple_literal_payload", {"t/a.lmx": "Root:\n    []char: text \"\"\"\n---\nend: Root\n\"\"\"\n"})
add("backtick_payload", {"t/a.lmx": "Root:\n    `name\n---\nend: Root`: 1\n"})
add("raw_block_payload", {"t/a.lmx": "===\n---\nend: Root\n===\n"})
add("star_block_payload", {"t/a.lmx": "***\n---\nend: Root\n***\n"})
add("comment_survives", {"t/a.lmx": "Root:\n    int: x 1\n--- # explanation\n"})
add("cascaded_eof", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n    ---\n---\n"})
add("multilevel_named_stays", {"t/a.lmx": "Root:\n    Item:\n        Inner:\n            int: x 1\n    end: Item\n    Next:\n        int: y 2\n"})
add("paired_form_preserved", {"t/a.lmx": "Root: (\n    Item:\n        int: x 1\n    ---\n)\n"})
add("comment_not_blank_boundary", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n    ---\n    # note\n    Next:\n        int: y 2\n"})
add("crlf_preserved", {"t/a.lmx": "Root:\r\n    int: x 1\r\n---\r\n"})
add("mix_left_to_parser", {"t/a.lmx": "Root:\n    print: {value}\n---\n"})
add("column_zero_dot_token", {"t/a.lmx": ".+ a b\n---\n", "t/b.lmx": ".: a b\n---\n"})
add("canonical_dotted_cut", {"t/a.lmx": "Root:\n. Item:\n.. int: x 1\n.---\n"})
add("markdown_rules_and_languages", {"t/a.md": "# Header\n\n---\n\n```python\n---\n```\n\n```lmx\nRoot:\n    int: x 1\n---\n```\n"}, markdown=True)
add("markdown_nonlmx_outer_fence", {"t/a.md": "````markdown\n```lmx\nRoot:\n    int: x 1\n---\n```\n````\n"}, markdown=True)
add("markdown_unicode_line_separator", {"t/a.md": "intro\u2028```lmx\nRoot:\n---\n```\n"}, markdown=True)
add("markdown_unclosed_fence", {"t/a.md": "```lmx\nRoot:\n    int: x 1\n---\n"}, markdown=True)
add("markdown_indented_fence_untouched", {"t/a.md": "  ```lmx\n  Root:\n  ---\n  ```\n"}, markdown=True)

# the queue's extreme inputs: CRLF/CR/LF mixed, whitespace classes, no final newline, empty, BOM, NUL, tabs, Mix
add("eol_mixed", {"t/a.lmx": "Root:\r\n)\n(\r)\n\r\n x"})
add("no_final_newline", {"t/a.lmx": "a: ("})
add("empty_file", {"t/a.lmx": ""})
add("only_blank_lines", {"t/a.lmx": "\n\n  \n\t\n"})
add("bom_first_line", {"t/a.lmx": "\ufeff(\n    )\n"})
add("nul_inside", {"t/a.lmx": "Root:\n    a: 1\x00\n---\n"})
add("tab_layout", {"t/a.lmx": "Root:\n\tItem:\n\t\tint: x 1\n---\n"})
add("unknown_dedent", {"t/a.lmx": "Root:\n    A:\n        B:\n      C:\n---\n"})
add("unclosed_string_eof", {"t/a.lmx": "a: \"x\nb: 'y\n(\n"})
add("backslash_continuation", {"t/a.lmx": "a: \"x\\\ny\"\n---\n"})
add("delims_unmatched", {"t/a.lmx": "( [ { } ] )\n) ] }\n([{\n"})
add("protected_dirs", {"t/negative/a.lmx": "Root:\n    Item:\n        int: x 1\n---\n", "t/LMX_grammar.x.lmx": "Root:\n---\n", "t/LMX_INTERPRETER_JIT.md": "```lmx\nRoot:\n---\n```\n"}, markdown=True)
add("lm2_c_outside_l2", {"t/a.lm2": "c.y (1)\n", "t/b.lmx": "c.z\n"})
add("lm1_and_suffix_case", {"t/a.lm1": "Root:\n    int: x 1\n---\n", "t/A.LMX": "Root:\n---\n"})
add("explicit_non_source_ignored", {"t/notes.txt": "Root:\n---\n", "t/ok.lmx": "Root:\n---\n"})
add("dotted_names", {"t/..lm2": "c.x\n", "t/..a.lm3": "(\n", "t/a..lmx": "Root:\n---\n"})


def random_source(rng):
    tokens = ["a", "b", "c.x", "L2:", "---", "end:", "(", ")", "[", "]", "'", '"', "`", "\\", "#", " ", "\t",
              "\u00a0", "\u2028", "1", ":", "x:", "--", "\u00e9", "\x00", "{", "}", "return:", "else:", "~"]
    terms = ["\n", "\n", "\r\n", "\r"]
    lines = []
    for _ in range(rng.randint(2, 18)):
        if rng.random() < 0.15:
            lines.append(rng.choice(["", "   ", "\t", " \u00a0"]))
            continue
        pad = " " * (4 * rng.randint(0, 4)) if rng.random() < 0.8 else " " * rng.randint(0, 7)
        lines.append(pad + " ".join(rng.choice(tokens) for _ in range(rng.randint(1, 5))))
    return "".join(line + rng.choice(terms) for line in lines)


rng = random.Random(20261129)
for k in range(24):
    text = random_source(rng)
    add("random_%02d" % k, {"t/r%02d.lmx" % k: text.encode("utf-8", "surrogatepass")})
    add("random_md_%02d" % k, {"t/m%02d.md" % k: "```lmx\n" + text + "```\n"}, markdown=True)


def clear(func, path, _exc):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def build(root, files):
    if root.exists():
        shutil.rmtree(root, onexc=clear)
    root.mkdir(parents=True)
    for rel, data in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def run(side, root, args):
    if side == "ref":
        cmd = [PY, "-X", "utf8", "-B", str(REF)] + args
    else:
        cmd = [str(EXE)] + args
    r = subprocess.run(cmd, cwd=root, capture_output=True, timeout=900)
    return r


def tree_bytes(root):
    out = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            out[p.relative_to(root).as_posix()] = p.read_bytes()
    return out


results = []
bad = []
for name, (files, markdown, extra) in CASES.items():
    sides = {}
    for side in ("ref", "port"):
        root = WORK / name / side
        build(root, files)
        md = ["--markdown"] if markdown else []
        rec = {}
        r = run(side, root, ["t"] + md + ["--report", "r.json"])
        rec["preview"] = (r.returncode, r.stdout, (root / "r.json").read_bytes() if (root / "r.json").is_file() else None, TRACE.sub(b"TRACE", r.stderr))
        r = run(side, root, ["t"] + md + ["--check"])
        rec["check"] = (r.returncode, r.stdout, None, TRACE.sub(b"TRACE", r.stderr))
        before = tree_bytes(root)
        r = run(side, root, ["t"] + md + ["--write", "--relative-to", "t", "--report", "w.json"])
        rec["write"] = (r.returncode, r.stdout, (root / "w.json").read_bytes() if (root / "w.json").is_file() else None, TRACE.sub(b"TRACE", r.stderr))
        after1 = tree_bytes(root)
        rec["write_files_changed"] = [k for k in set(before) | set(after1) if before.get(k) != after1.get(k)]
        r = run(side, root, ["t"] + md + ["--write", "--relative-to", "t", "--report", "w2.json"])
        rec["write2"] = (r.returncode, r.stdout, (root / "w2.json").read_bytes() if (root / "w2.json").is_file() else None, TRACE.sub(b"TRACE", r.stderr))
        after2 = tree_bytes(root)
        rec["write2_files_changed"] = [k for k in set(after1) | set(after2) if after1.get(k) != after2.get(k)]
        rec["final_files"] = {k: v.hex() for k, v in after2.items()}
        sides[side] = rec
    diffs = []
    for mode in ("preview", "check", "write", "write2"):
        a, b = sides["ref"][mode], sides["port"][mode]
        if a[0] != b[0]:
            diffs.append(mode + ":rc")
        if a[1] != b[1]:
            diffs.append(mode + ":stdout")
        if a[2] != b[2]:
            diffs.append(mode + ":report")
    if sides["ref"]["write_files_changed"] != sides["port"]["write_files_changed"]:
        diffs.append("write:changed_files")
    if sides["ref"]["write2_files_changed"] != sides["port"]["write2_files_changed"]:
        diffs.append("write2:changed_files")
    if sides["ref"]["final_files"] != sides["port"]["final_files"]:
        diffs.append("final_bytes")
    verdict = "SAME" if not diffs else "DIFF " + " ".join(diffs)
    if diffs:
        bad.append(name)
    print(f"{name:34} rc {sides['ref']['preview'][0]}|{sides['port']['preview'][0]} "
          f"check {sides['ref']['check'][0]}|{sides['port']['check'][0]} {verdict}")
    results.append({"case": name, "verdict": verdict, "ref_rc": [sides["ref"][m][0] for m in ("preview", "check", "write", "write2")],
                    "port_rc": [sides["port"][m][0] for m in ("preview", "check", "write", "write2")]})

(WORK / "p10-matrix-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("cases", len(results), "different", len(bad), bad)
