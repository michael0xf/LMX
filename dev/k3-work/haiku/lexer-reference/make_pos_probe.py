"""make_pos_probe.py TAR (haiku, 28 December 2026): the per-position probe of the lexer answers for the six changed samples.

For each file of its list (the six copies of main's bytes under tests/probe-old, then the six graph1 files under
tests/parser/current) it prints one line per byte position: the path and the FNV-1a of the kernel's answers AT that position
alone (classes, then the slices of 0 to 3 bytes and the end of the file, as tests/lexer.lm2 folds them into one hash).
The per-position values show which positions of each file have changed answers. Nothing is compared here.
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
    start = "                    if: file\\source_hash() != source_hash\n"
    end = "                    Memory\\address\\free(text)\n"
    assert lex.count(start) == 1, lex.count(start)
    i = lex.index(start)
    j = lex.index(end, i)
    per_position = (
        "                    size_t: pos := 0U\n"
        "                    while: pos < count\n"
        "                        hash := 2166136261U\n"
        "                        classes :size_t position\\classes(pos)\n"
        "                        answer\\fold(classes)\n"
        "                        extent :size_t 0U\n"
        "                        while: extent < 4U\n"
        "                            pend :size_t (pos + extent)\n"
        "                            if: pend > count\n"
        "                                pend := count\n"
        "                            position_stop\\answers(pos pend)\n"
        "                            extent := extent + 1U\n"
        "                        position_stop\\answers(pos count)\n"
        "                        Platform\\text_code\\line(file_path (cast: (int) hash))\n"
        "                        pos := pos + 1U\n"
    )
    probe = lex[:i] + per_position + lex[j:]
    old_list = '"lmx-dev/kernel-3/tests/lexer-reference.txt"'
    assert probe.count(old_list) == 1
    probe = probe.replace(old_list, '"lmx-dev/kernel-3/tests/lexer_pos_list.txt"')
    rows = [f"00000000 00000000 tests/probe-old/{n}.lmx" for n in NAMES]
    rows += [f"00000000 00000000 tests/parser/current/{n}.lmx" for n in NAMES]
    files = {
        "lmx-dev/kernel-3/tests/lexer_pos_probe.lm2": probe.encode("utf-8"),
        "lmx-dev/kernel-3/tests/lexer_pos_list.txt": "".join(r + "\n" for r in rows).encode("utf-8"),
    }
    with tarfile.open(out_tar, "w") as archive:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            info.mode = 0o644
            archive.addfile(info, io.BytesIO(data))
    print("per-position probe ->", out_tar, "| files:", len(rows))


if __name__ == "__main__":
    main()
