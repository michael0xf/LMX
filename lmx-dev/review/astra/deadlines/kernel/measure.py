#!/usr/bin/env python3
"""Time L2 calls on Linux. Instrument a disposable copy and keep the tool's C intact."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def instrument(src):
    calls = [
        ("Tool_arena_launch_run", "launch", "0"),
        ("Tool_arena_recipe_sources_program_produc", "product", "0"),
        ("Tool_arena_root_made_compile", "compile", "0"),
        ("L1Graph_arena_bytes_count_refusal_read", "read", "count"),
        ("Builder_arena_root_bytes_count_refusal_c", "continue", "count"),
    ]
    if "l_Tool_input_next_" in src:
        calls += [
            ("Turn_item_now_body_status_finish", "boundary", "0"),
            ("Tool_input_next", "next", "limit"),
            ("Tool_count_text_begin", "input", "count"),
            ("Tool_timed_sources_read", "sources", "whole->used"),
        ]
    else:
        calls.append(("Tool_arena_components_folder_path_whole_", "sources", "whole->used"))
    for prefix, label, size in calls:
        pattern = re.compile(r"^(static [a-zA-Z *]+ )(l_" + prefix + r"_[a-f0-9]{16})(\(.*\))$", re.M)
        matches = list(pattern.finditer(src))
        if len(matches) != 1:
            raise ValueError(f"{prefix} expected once, got {len(matches)}")
        m = matches[0]
        ret, name, args = m.groups()
        params = ", ".join(arg.strip().split()[-1] for arg in args[1:-1].split(","))
        code = f"""{ret}profile_{name}{args};
{ret}{name}{args}
{{
    struct timespec before, after;
    clock_gettime(CLOCK_MONOTONIC, &before);
    {ret[7:]} answer = profile_{name}({params});
    clock_gettime(CLOCK_MONOTONIC, &after);
    fprintf(stderr, "sample\\t{label}\\t%zu\\t%.4f\\n", (size_t)({size}),
        (after.tv_sec - before.tv_sec) * 1000. + (after.tv_nsec - before.tv_nsec) / 1.e6);
    return answer;
}}
{ret}profile_{name}{args}"""
        src = src[:m.start()] + code + src[m.end():]
    return src


def check_turns(tool, label, log):
    rows = [line.split("\t") for line in log.splitlines() if line.startswith("sample\t")]
    if not any(row[1] == "input" for row in rows):
        return  # An unmodified tool gives the reference timings only.
    sizes = [int(row[2]) for row in rows if row[1] == "input" and int(row[2])]
    expected_count = 1 if label == "small" else 2
    if len(sizes) != expected_count:
        raise ValueError(f"{label}: expected {expected_count} texts, got {sizes}")
    limits = []
    for k, row in enumerate(rows):
        if row[1] == "next":
            if not k or rows[k - 1][1] != "boundary":
                raise ValueError(f"{label}: deadline without a turn boundary")
            limits.append(int(row[2]))
    allowance = 1500 if label == "small" else 0
    expected = [max(1000, allowance + (n * 5 + 999) // 1000) for n in sizes]
    total = sum(sizes)
    if label == "small" and "written by another kernel" in log:
        total += (tool / "lmx.lmx").stat().st_size
    expected.append(5000 + (total * 30 + 999) // 1000)
    if limits != expected:
        raise ValueError(f"{label}: expected {expected}, got {limits}")
    print(f"PASS {label} boundaries and limits {limits}", flush=True)


def main():
    mode = sys.argv[3] if len(sys.argv) == 4 else "both"
    if len(sys.argv) not in (3, 4) or mode not in ("small", "kernel", "both"):
        sys.exit("usage: python3 measure.py TOOL PREPARED_TREE [small|kernel|both]")
    tool = Path(sys.argv[1]).resolve().parent
    tree = Path(sys.argv[2]).resolve() / "lmx-dev/kernel-3"
    repo = Path(__file__).resolve().parents[5]
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        for ext in ("c", "lmx", "build"):
            name = f"lmx.{ext}"
            (folder / name).symlink_to(tool / name)
        (folder / "instrument.c").write_text(instrument((tool / "lmx.c").read_text()))
        subprocess.run(["bash", "-ec", """
            source "$1/tools/lmx_dev/target_row.sh"
            lmx_target lmx.build
            gcc $CFLAGS -I"$1/third_party/sljit/sljit_src" -o lmx instrument.c $LIBS
        """, "compile", repo], cwd=work, check=True)
        (folder / "recipe.lm2").write_text('recipe:\n    product: "lmx.c"\n    checks:\n')
        for label, src, program in [
            ("small", folder, tree / "programs/canonical_conditional.lm2"),
            ("kernel", tree, tree / "tool-program.lm2"),
        ]:
            if mode not in ("both", label):
                continue
            print(label, flush=True)
            out = folder / label
            out.mkdir()
            result = subprocess.run([folder / "lmx", src / "recipe.lm2", src, program, out],
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            print(result.stdout, end="")
            result.check_returncode()
            check_turns(tool, label, result.stdout)


if __name__ == "__main__":
    main()
