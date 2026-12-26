"""Compare the LM3 line-ending and control-byte checks with check_docs.py."""
from pathlib import Path
import argparse
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_docs

CHECK = Path(__file__).with_name("check_docs_eol.sh").resolve()
TEXT = b"ordinary text and enough printable characters for Git " * 4 + b"\n"


def git(root, *args):
    return subprocess.check_output(
        ["git", "-C", str(root), "-c", "core.autocrlf=false", *args],
        stderr=subprocess.PIPE,
    )


def write(root, name, data):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def compare(name, root, product, expected_code, expected_text):
    check_docs.ROOT = root
    start = time.perf_counter()
    try:
        text, code = f"{check_docs.check_eol()}\n", 0
    except AssertionError as error:
        text, code = f"{error}\n", 1
    python_time = time.perf_counter() - start
    assert code == expected_code and expected_text in text, (name, code, text)

    start = time.perf_counter()
    result = subprocess.run(
        ["sh", CHECK, product, root], capture_output=True, timeout=180,
    )
    lm3_time = time.perf_counter() - start
    assert result.returncode == code and result.stdout == text.encode() and not result.stderr, (
        name, code, text, result.returncode, result.stdout, result.stderr,
    )
    print(f"{name}: output and exit {code} match (Python {python_time:.3f}s, LM3 {lm3_time:.3f}s)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("product", type=Path)
    product = parser.parse_args().product.resolve()
    with tempfile.TemporaryDirectory(prefix="lmx-doc-eol-") as tmp:
        root = Path(tmp) / "tree with space"
        root.mkdir()
        git(root, "init", "-q")
        git(root, "config", "core.autocrlf", "false")
        compare("empty", root, product, 0, "0\n")

        entries = {
            ".gitattributes": b"*.raw -text\n",
            "текст UTF-8.md": "Одна строка\n".encode(),
            "control.md": TEXT,
            "index.md": TEXT,
            "mixed.md": TEXT,
            "work.md": TEXT,
            "binary-index.md": TEXT,
            "binary-work.md": TEXT,
            "empty.md": b"",
            "vendor.raw": b"\0\r\n",
            "dev/mixa_sandbox/known.md": TEXT + b"\x07\n",
            "src/tests/mark_byte.lm2": TEXT + b"\x01\n",
            "third_party/lmx_c99_compact/vendor/cephes/test.c": TEXT + b"\x0c\n",
            "third_party/lmx_c99_compact/vendor/libsodium/build-aux/ltmain.sh": TEXT + b"\x1b\n",
            "third_party/lmx_c99_compact/vendor/libsodium/test/default/Makefile.in": TEXT + b"\x1b\n",
            "third_party/lmx_c99_compact/vendor/libsodium/configure": TEXT + b"\x07\n",
            "third_party/lmx_c99_compact/vendor/postgresql/configure": TEXT + b"\x07\n",
        }
        for name, data in entries.items():
            write(root, name, data)
        git(root, "add", "--", ".")
        compare("clean and exempt bytes", root, product, 0, f"{len(entries)}\n")

        write(root, "index.md", b"staged CRLF\r\n")
        write(root, "binary-index.md", TEXT + b"\x00\n")
        git(root, "add", "--", "index.md", "binary-index.md")
        write(root, "mixed.md", b"LF\nCRLF\r\n")
        write(root, "work.md", b"working CRLF\r\n")
        write(root, "binary-work.md", TEXT + b"\x00\n")
        compare("index and working-tree endings", root, product, 1, "w/mixed")
        for name in ("index.md", "binary-index.md", "mixed.md", "work.md", "binary-work.md"):
            write(root, name, entries[name])
        git(root, "add", "--", ".")

        write(root, "control.md", TEXT + b"x\x07\x08\n" + (TEXT[:-1] + b"\x1b\n") * 12)
        exempt = "third_party/lmx_c99_compact/vendor/cephes/test.c"
        write(root, exempt, entries[exempt] + TEXT[:-1] + b"\x07\n")
        compare("control bytes, exemptions and truncation", root, product, 1, " ... 14")
        write(root, "control.md", entries["control.md"])
        write(root, exempt, entries[exempt])
        (root / "work.md").unlink()
        compare("removed working copy", root, product, 0, f"{len(entries)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
