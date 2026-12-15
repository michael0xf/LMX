"""The negative controls of the control-byte allowance of the docs check, in a private clone (the author's files of
the main checkout are not touched): the Python rule (check_eol + check_ctrl of the copy of tools/check_docs.py) and
the L2 gate (the tool's `docs check` on the clone).

    python ctrl_controls.py CLONE TOOL CHECK_DOCS_PY LOCK_DIR OUT_DIR

Controls, each expected to be a finding in both checkers, the file restored after each:
  a  a form feed on a neighbouring path that is not allowed (third_party/lmx_c99_compact/CMakeLists.txt);
  b  a byte 0x1B after the allowed form feed of the same line in a Cephes .c file;
  b2 a form feed on an allowed path that allows only 0x1B (libsodium/build-aux/ltmain.sh);
  c  CRLF line endings in an affected Cephes .c file (a finding of the line-ending rule).
The baseline (nothing modified) must be green in both.
"""
import os
import shutil
import subprocess
import sys
import time

PY = (
    "import sys; sys.path.insert(0, 'tools'); import check_docs\n"
    "try:\n"
    "    print('PYTHON OK', check_docs.check_eol())\n"
    "except AssertionError as e:\n"
    "    print('PYTHON FINDING', str(e)[:600])\n"
)


def py(clone):
    out = subprocess.run([sys.executable, "-c", PY], cwd=clone, capture_output=True, text=True, errors="replace")
    return (out.stdout + out.stderr).strip().splitlines()[-1] if (out.stdout + out.stderr).strip() else "PYTHON no output"


def l2(clone, tool, lock, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    while True:
        try:
            os.mkdir(lock)
            break
        except FileExistsError:
            time.sleep(5)
    try:
        log = os.path.join(out_dir, "docs.log")
        with open(log, "wb") as handle:
            code = subprocess.run([tool, "0", "entry", "0", "--", "docs", "check", clone, clone + "/provenance/semantics-sources/l1.txt",
                                   clone + "/provenance/semantics-sources/older.txt", "C:/Git/cmd/git.exe", out_dir],
                                  cwd=out_dir, stdout=handle, stderr=subprocess.STDOUT).returncode
    finally:
        os.rmdir(lock)
    text = open(log, encoding="utf-8", errors="replace").read()
    findings = [line for line in text.splitlines() if line.startswith("DOCS-EOL ") or line.startswith("DOCS-CTRL ")]
    tail = [line for line in text.splitlines() if line.strip()][-1]
    return "L2 exit %d | %s | %s" % (code, (findings[0] if findings else "no finding line"), tail[:110])


def restore(clone, rel):
    subprocess.run(["git", "-C", clone, "checkout", "--", rel], check=True)


def read(clone, rel):
    return open(os.path.join(clone, rel), "rb").read()


def write(clone, rel, data):
    open(os.path.join(clone, rel), "wb").write(data)


def main():
    clone, tool, checker, lock, out = sys.argv[1:6]
    shutil.copyfile(checker, os.path.join(clone, "tools", "check_docs.py"))
    bundle = "third_party/lmx_c99_compact/"
    cephes = bundle + "vendor/cephes/"
    results = []

    def both(label):
        p = py(clone)
        l = l2(clone, tool, lock, os.path.join(out, label))
        results.append((label, p, l))
        print("[%s]\n   %s\n   %s" % (label, p[:500], l))

    both("0-baseline")

    # a: a form feed on a neighbouring path
    rel = bundle + "CMakeLists.txt"
    keep = read(clone, rel)
    write(clone, rel, keep + b"\n\x0c\n")
    both("a-neighbouring-path")
    write(clone, rel, keep)

    # b: byte 0x1B right after the allowed form feed of a line that has one
    rel = cephes + "bessel/i1.c"
    keep = read(clone, rel)
    lines = keep.split(b"\n")
    index = next(i for i, line in enumerate(lines) if b"\x0c" in line)
    at = lines[index].index(b"\x0c") + 1
    lines[index] = lines[index][:at] + b"\x1b" + lines[index][at:]
    write(clone, rel, b"\n".join(lines))
    both("b-foreign-byte-after-allowed")
    write(clone, rel, keep)

    # b2: a form feed on a path that allows only 0x1B
    rel = bundle + "vendor/libsodium/build-aux/ltmain.sh"
    keep = read(clone, rel)
    write(clone, rel, keep + b"\n\x0c\n")
    both("b2-other-byte-on-allowed-path")
    write(clone, rel, keep)

    # c: CRLF in an affected Cephes file
    rel = cephes + "bessel/airy.c"
    keep = read(clone, rel)
    write(clone, rel, keep.replace(b"\n", b"\r\n"))
    both("c-crlf-in-affected-text")
    write(clone, rel, keep)

    status = subprocess.run(["git", "-C", clone, "status", "--short"], capture_output=True, text=True).stdout.strip()
    print("clone status after the controls: " + (status.replace("\n", "; ") or "clean"))
    bad = 0
    for label, p, l in results:
        base = label.startswith("0-")
        ok_p = p.startswith("PYTHON OK") if base else p.startswith("PYTHON FINDING")
        ok_l = l.startswith("L2 exit 0") if base else l.startswith("L2 exit 1")
        if not (ok_p and ok_l):
            bad += 1
            print("UNEXPECTED: %s" % label)
    print("controls %d, unexpected %d" % (len(results), bad))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
