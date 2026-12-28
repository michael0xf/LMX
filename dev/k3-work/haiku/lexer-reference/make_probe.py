"""make_probe.py TAR (haiku, 28 December 2026): builds the probe of the lexer check and the tar it runs from.

The probe is tests/lexer.lm2 of refs/opus/graph1 with its comparison replaced by two printed values per file: the FNV-1a
hash of the file's bytes and the kernel's answers hash (the same functions the check uses). It reads its own list,
tests/lexer_probe_list.txt: the reference of the same ref, then six copies of the samples as main has them (the bytes the
reference was written for, checked by their source hash). Nothing is compared here: the values are read by the caller.
"""
import io
import subprocess
import sys
import tarfile

GIT = "C:/Nyasha_Planet/LMX"
REF = "refs/opus/graph1"
NAMES = [
    "blank_08b_blank_inside_raw_comment",
    "parts_constructs",
    "parts_unterminated_fence",
    "quotes_raw_n3",
    "quotes_raw_n4",
    "quotes_raw_n80",
]


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True, cwd=GIT)
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)}: {result.stderr.decode(errors='replace')}")
    return result.stdout


def main():
    out_tar = sys.argv[1]
    lex = git("show", f"{REF}:lmx-dev/kernel-3/tests/lexer.lm2").decode("utf-8")
    ref = git("show", f"{REF}:lmx-dev/kernel-3/tests/lexer-reference.txt").decode("utf-8")
    start = "                    if: file\\source_hash() != source_hash\n"
    end = "                    Memory\\address\\free(text)\n"
    assert lex.count(start) == 1, lex.count(start)
    i = lex.index(start)
    j = lex.index(end, i)
    printed = (
        "                    uint: now_source := 0U, now_answers := 0U\n"
        "                    now_source := file\\source_hash()\n"
        "                    now_answers := file\\answers_hash()\n"
        "                    Platform\\text_code\\line(file_path (cast: (int) now_source))\n"
        "                    Platform\\text_code\\line(file_path (cast: (int) now_answers))\n"
    )
    probe = lex[:i] + printed + lex[j:]
    old_list = '"lmx-dev/kernel-3/tests/lexer-reference.txt"'
    assert probe.count(old_list) == 1
    probe = probe.replace(old_list, '"lmx-dev/kernel-3/tests/lexer_probe_list.txt"')
    rows = [line for line in ref.splitlines() if line.strip()]
    rows += [f"00000000 00000000 tests/probe-old/{name}.lmx" for name in NAMES]
    files = {
        "lmx-dev/kernel-3/tests/lexer_probe.lm2": probe.encode("utf-8"),
        "lmx-dev/kernel-3/tests/lexer_probe_list.txt": "".join(r + "\n" for r in rows).encode("utf-8"),
    }
    for name in NAMES:
        files[f"tests/probe-old/{name}.lmx"] = git("show", f"HEAD:tests/parser/current/{name}.lmx")
    with tarfile.open(out_tar, "w") as archive:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            info.mode = 0o644
            archive.addfile(info, io.BytesIO(data))
    print("probe list rows", len(rows), "->", out_tar)


if __name__ == "__main__":
    main()
