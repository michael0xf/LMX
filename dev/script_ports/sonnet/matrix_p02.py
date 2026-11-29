"""Throwaway acceptance comparison for queue item 2: the Python static check against the port on copied inputs."""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
TEMPLATE = M / "template"
PKG = Path("docs/com.mtk.map")
REPORT = PKG / "validation/static_report.json"
STAMP = re.compile(rb'"generated_utc": "([^"]*)"')
FORMAT = re.compile(rb"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d{6})?\+00:00$")


def put(rel, data):
    def go(d):
        p = d / PKG / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
    return go


def append(rel, data):
    def go(d):
        p = d / PKG / rel
        p.write_bytes(p.read_bytes() + (data if isinstance(data, bytes) else data.encode("utf-8")))
    return go


def both(*steps):
    def go(d):
        for s in steps:
            s(d)
    return go


def storage_missing(d):
    p = d / PKG / "PORT_COVERAGE_STORAGE.md"
    t = p.read_bytes()
    assert b"examples/storage_cases.lmx" in t
    p.write_bytes(t.replace(b"examples/storage_cases.lmx", b"examples/missing.lmx", 1))


CHAIN = "MapZZA::\n    MapZZB: 1\nMapZZB::\n    x: 1\nMapZZC:\n    MapZZA\\MapZZB\\nofield\n"
cases = [
    ("ok", None),
    ("storage_missing", storage_missing),
    ("upper_ext_lmx", put("src/zz_upper.LMX", "\tx\n")),
    ("upper_ext_md", put("validation/ZZ_EXTRA.MD", "[a](zz_absent.md)\n")),
    ("source_case_order", both(put("src/Zz_B.lmx", "\ta\n"), put("src/zz_a.lmx", "\tb\n"))),
    ("md_order", both(put("src.md", "[a](zz_one)\n"), put("src/zz.md", "[b](zz_two)\n"),
                      put("p0-x.md", "[c](zz_three)\n"), put("p0/zz.md", "[d](zz_four)\n"))),
    ("chain_steps", put("src/zz_chain.lmx", CHAIN)),
    ("missing_step", put("src/zz_step.lmx", "MapZZD::\n    x: 1\nMapZZE:\n    MapZZD\\nofield\n")),
    ("two_unknown", put("src/zz_unknown.lmx", "MapQqB\nMapQqA\n")),
    ("trailing_slash_file", put("zz_slash.md", "[a](README.md/)\n")),
    ("trailing_slash_dir", put("zz_slashdir.md", "[a](src/)\n")),
    ("double_slash", put("zz_double.md", "[a](src//api.lmx) [b](./README.md) [c](nope/../README.md)\n")),
    ("percent_invalid", put("zz_percent.md", "[b](a%FF.md)\n")),
    ("percent_utf8", put("zz_percent8.md", "[c](a%D0%AF.md)\n")),
    ("percent_nul", put("zz_percentnul.md", "[c](a%00b.md)\n")),
    ("link_multiline", put("zz_multi.md", "[a\nb](zz_missing_multi.md)\n[x](zz\nbreak.md)\n")),
    ("link_space", put("zz_space.md", "[a](zz my file.md)\n[b](README.md \"title\")\n")),
    ("link_cyrillic", put("zz_cyr.md", "[а](нет такого.md)\n")),
    ("link_only_hash_query", put("zz_hq.md", "[a](?x) [b](#y) [c](./) [d](mailto:x)\n")),
    ("lmx_formfeed", put("src/zz_ff.lmx", "a:\n    b:\n        c: 1\x0cd: 2\n")),
    ("lmx_fs_space", put("src/zz_fs.lmx", "a:\n\x1c   b: 1\n")),
    ("lmx_nbsp_blank", put("src/zz_nbsp.lmx", "a:\n    b: 1\n\u00a0\n    c: 2\n")),
    ("lmx_cyr_root", put("src/zz_cyrroot.lmx", "Map\u042f::\n    x: 1\n")),
    ("lmx_bom", put("src/zz_bom.lmx", "\ufeffMapZZBom::\n    x: 1\n")),
    ("lmx_lone_cr", put("src/zz_cr.lmx", "a:\r    b: 1\r\r    c: 2\r")),
    ("lmx_dedent_terminal", put("src/zz_term.lmx", "a:\n    b:\n        return\nc: 1\n")),
    ("lmx_unfinished_and_tab", put("src/zz_two.lmx", "\ta: 'x\n")),
    ("lmx_delims", put("src/zz_delim.lmx", "a: ( [ {\nb: ) ) )\n")),
    ("lmx_badutf8", put("src/zz_bad.lmx", b"a: \xff\n")),
    ("md_badutf8", put("zz_bad.md", b"a \xff\n")),
    ("manifest_bad_json", put("validation/java_original_manifest.json", "{")),
    ("no_manifest", lambda d: (d / PKG / "validation/java_original_manifest.json").unlink()),
    ("java_extra_hidden", put("java_original/.zz", "x")),
    ("report_readonly", lambda d: os.chmod(d / REPORT, stat.S_IREAD)),
    ("percent_overlong", put("zz_p1.md", "[a](a%C0%AF.md) [b](b%E2%82.md) [c](c%ED%A0%80.md) [d](d%F4%90%80.md)\n")),
    ("percent_mixed", put("zz_p2.md", "[a](%C3\u00a9%A9.md) [b](x%F0%9F%98%80.md)\n")),
    ("percent_literal", put("zz_p3.md", "[a](100%.md) [b](a%zz.md) [c](a%4.md) [d](%)\n")),
    ("slashes", put("zz_s.md", "[a](README.md//) [b](src//) [c](nofile/) [d](README.md\\) [e](/) [f](./)\n")),
    ("upper_md_mixed", put("validation/zz_Mixed.Md", "[a](zz_absent2.md)\n")),
    ("case_parts", both(put("Zz_dir/b.md", "[a](zz_q1)\n"), put("zz_dir-a.md", "[b](zz_q2)\n"),
                        put("zz_dir.md", "[c](zz_q3)\n"), put("zZ_a.md", "[d](zz_q4)\n"))),
    ("sep_all", put("src/zz_sep.lmx", "a:\n    b:\n        c: 1\x0bd: 2\x1ce:\n        f\u0085g:\n        h\u2028i: 1\u2029j\n")),
    ("sep_in_comment", put("src/zz_sepc.lmx", "a:\n    # x\x0cy\n    b: 1\n    c: 'q\x0bw'\n")),
    ("nbsp_indent", put("src/zz_ni.lmx", "a:\n\u00a0\u00a0\u00a0\u00a0b: 1\n\u2003\u2003c: 2\n")),
    ("nbsp_terminal", put("src/zz_nt.lmx", "a:\n    b:\n        return\u00a0x\nc: 1\n")),
    ("nbsp_sync", put("src/zz_ns.lmx", "a: synchronized\u3000(x)\n")),
    ("nbsp_root", put("src/zz_nr.lmx", "MapZZN\u00a0::\n    x: 1\nMapZZM:\u00a0\n    y: 1\n")),
    ("nbsp_child", put("src/zz_nc.lmx", "MapZZK::\n    int:\u00a0field: 1\nMapZZL:\n    MapZZK\\field\n")),
    ("nbsp_nil", put("src/zz_nn.lmx", "const:\u00a0@:\u202fMapNil\n")),
    ("trailing_ws_blank", put("src/zz_tw.lmx", "a:\n    b: 1\n \u00a0 \n    c: 2\n")),
    ("owner_inside_word", put("src/zz_ow.lmx", "xMapQ\\y\nP0MixZ1\\w\n_Map\\z\n")),
    ("path_nonalpha_field", put("src/zz_pf.lmx", "MapZZP::\n    x: 1\nMapZZR:\n    MapZZP\\1 MapZZP\\\\x MapZZP\\x\\y\n")),
    ("no_sources", lambda d: [p.unlink() for p in sorted((d / PKG).glob("*/*.lmx"))]),
    ("empty_source", put("src/zz_empty.lmx", b"")),
    ("crlf_source", lambda d: (d / PKG / "src/api.lmx").write_bytes(
        (d / PKG / "src/api.lmx").read_bytes().replace(b"\n", b"\r\n"))),
    ("java_changed", lambda d: sorted((d / PKG / "java_original").rglob("*.java"))[0].write_bytes(b"x")),
    ("manifest_empty", put("validation/java_original_manifest.json", '{"files": []}')),
]


def run(side, d):
    if side == "new":
        shutil.copy2(EXE, d / PKG / "validation/static_check.exe")
        exe = d / PKG / "validation/static_check.exe"
        return subprocess.run([(PKG / "validation/static_check.exe").as_posix()], executable=str(exe), cwd=d,
                              capture_output=True, timeout=120)
    return subprocess.run([sys.executable, "-X", "utf8", "-B", (PKG / "validation/static_check.py").as_posix()],
                          cwd=d, capture_output=True, timeout=120)


bad = []
for name, mut in cases:
    res = {}
    for side in ("old", "new"):
        d = M / name / side
        shutil.copytree(TEMPLATE, d)
        if mut:
            mut(d)
        r = run(side, d)
        report = (d / REPORT).read_bytes()
        stamp = STAMP.search(report)
        res[side] = (r.returncode, r.stdout, STAMP.sub(b'"generated_utc": "T"', report),
                     stamp.group(1) if stamp else b"", r.stderr)
        (M / name / (side + ".stdout")).write_bytes(r.stdout)
        (M / name / (side + ".stderr")).write_bytes(r.stderr)
    o, n = res["old"], res["new"]
    diffs = [w for w, same in (("rc", o[0] == n[0]), ("stdout", o[1] == n[1]), ("report", o[2] == n[2])) if not same]
    note = ""
    if n[3] and not FORMAT.match(n[3]):
        diffs.append("stamp-format")
    try:
        json.loads(n[2].decode("utf-8"))
    except ValueError:
        diffs.append("new-report-not-json")
    verdict = "SAME" if not diffs else "DIFF " + " ".join(diffs)
    if o[0] != 0 and not o[1]:
        note = "  old=%s | new=%s" % ((o[4].strip().split(b"\n") or [b""])[-1][:60], n[4].strip()[:80])
    print(f"{name:24} rc {o[0]}|{n[0]} out {len(o[1]):>5}|{len(n[1]):<5} {verdict}{note}")
    if "stdout" in diffs:
        ol = o[1].decode("utf-8", "replace").split("\r\n")
        nl = n[1].decode("utf-8", "replace").split("\r\n")
        only_old = [x for x in ol if x not in nl][:3]
        only_new = [x for x in nl if x not in ol][:3]
        print("      only old:", only_old)
        print("      only new:", only_new)
    if diffs:
        bad.append(name)
if len(sys.argv) > 3:
    # Invocation forms from other directories on one more copy.
    odd = M / "каталог с пробелом"
    shutil.copytree(TEMPLATE, odd)
    shutil.copy2(EXE, odd / PKG / "validation/static_check.exe")
    exe = odd / PKG / "validation/static_check.exe"
    want = STAMP.sub(b'"generated_utc": "T"', (M / "ok" / "old" / REPORT).read_bytes())
    for label, argv0, cwd in (("full-path-other-cwd", str(exe), M), ("bare-name-other-cwd", "static_check.exe", M),
                              ("no-extension", "static_check", exe.parent)):
        r = subprocess.run([argv0, "ignored"], executable=str(exe), cwd=cwd, capture_output=True, timeout=120)
        got = STAMP.sub(b'"generated_utc": "T"', (odd / REPORT).read_bytes())
        print(label, "rc", r.returncode, "stdout", len(r.stdout), "report-equals-reference", got == want)
last = json.loads((M / "ok" / "new" / REPORT).read_bytes().decode("utf-8"))
print("new stamp of ok:", last["generated_utc"])
print("cases", len(cases), "different", len(bad), bad)
