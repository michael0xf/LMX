#!/usr/bin/env python3
# dev/k3-work/mac-haiku/sljit/make_cases.py (mac-haiku, 25 December 2026): writes the cases of the silent limits of
# lmx-dev/kernel-3/tests/sljit_emit.lm2 into cases/ and their rows into ROWS.tsv (the rows of rows_tool.sh).
#   python3 -B dev/k3-work/mac-haiku/sljit/make_cases.py
# A case is a kernel test of the sljit kind (as sljit_int.lm2): the Probe group is written as text, lowered by sys.translate,
# its method is compiled by SljitEmit\method\compile, the code is called and the answer is compared with the expected value.
# Exit codes of a case: 0 green; 2..5 the graph and its lowering; 6..8 a name not found; 40 + fault when the method is not
# compiled (fault 15 is the refusal of the emitter); 60 a wrong answer.
# A case stands in the tests folder of the tool's sources beside sljit_emit.lm2 (the closure of a case reaches its own folder):
# the step runner copies cases/ there before the rows run.
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
CASES = HERE / "cases"
ROWS = HERE / "ROWS.tsv"
# the rows of the table that run the same emitter and are kept as they are (the commit's acceptance_cases.tsv, by name)
EXISTING = ["catch_break", "catch_break_control", "sljit_int", "sljit_wide", "bigint_method_local"]
TABLE = HERE.parents[3] / "build" / "mac-haiku" / "exp-b7561ab83" / "tools" / "lmx_dev" / "acceptance_cases.tsv"


def literal(lines):
    """A C string of the source text: one line each, a newline between them, no quote and no backslash in it."""
    text = "\n".join(lines) + "\n"
    if '"' in text or "\\" in text:
        raise SystemExit("the source text has a quote or a backslash")
    return '"' + text.replace("\n", "\\n") + '"'


def case_text(mod, note, source, chain, method, args, expected):
    """The LMX file of one case. chain: the group names from Probe down to the group of the method."""
    names = ["Probe"] + chain
    body = [
        'include: "<stddef.h>"',
        "",
        f"# {note}",
        f"SljitLimit{mod}:",
        "    import: @layout",
        "    return: int",
        "    run:",
        r"        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())",
        f"        source :@char {literal(source)}",
        r"        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))",
        r"        graph :@KernelLmx sys.fromLmx(arena text)",
        "        if: graph = 0",
        "            return: 2",
        r"        made :@KernelLmx sys.translate(graph)",
        "        if: made = 0",
        "            return: 3",
        r"        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\storage)",
        r"        if: length(answer\errors) != 0U || answer\l1 = 0",
        "            return: 4",
        r"        lowered :@KernelLmx sys.fromLmx(arena answer\l1)",
        "        if: lowered = 0",
        "            return: 5",
        f'        n0 :@KernelLmx SljitEmit\\node_word\\named(lowered "{names[0]}")',
        "        if: n0 = 0",
        "            return: 6",
    ]
    for k, name in enumerate(names[1:], start=1):
        body += [
            f'        n{k} :@KernelLmx SljitEmit\\node_word\\named(n{k - 1} "{name}")',
            f"        if: n{k} = 0",
            "            return: 6",
        ]
    last = len(names) - 1
    body += [
        f'        method :@KernelLmx SljitEmit\\node_word\\named(n{last} "{method}")',
        "        if: method = 0",
        "            return: 7",
        "        fault :int 0",
        f"        code :@ SljitEmit\\method\\compile(n{last}, method, @fault)",
        "        if: code = 0 || fault != 0",
        "            return: 40 + fault",
        "        f :@S code",
        f"        if: f({args}) != {expected}",
        "            return: 60",
        "        return: 0",
        f"end: SljitLimit{mod}",
        "",
    ]
    return "\n".join(body)


def layers_case(n_layers):
    """for: with its advance clause in n_layers parentheses (the group layers of clause\\write, limit 32)."""
    source = [
        "Probe:",
        "    g_loop:",
        "        int: n",
        "        return: int",
        "        summed:",
        "            s :int 0",
        "            for: (i :int 0) (i < n) " + "(" * n_layers + "i := i + 1" + ")" * n_layers,
        "                s := s + i",
        "            return: s",
    ]
    return source, ["g_loop"], "summed", "5", "10"


def formals_case(k):
    """A method of k int formals (the limit of formals in method.compile: four)."""
    names = "abcdefghi"[:k]
    total = " + ".join(names)
    source = [
        "Probe:",
        "    g_sum:",
        f"        int: {' '.join(names)}",
        "        return: int",
        "        total:",
        f"            return: {total}",
    ]
    args = ", ".join(str(i + 1) for i in range(k))
    return source, ["g_sum"], "total", args, str(k * (k + 1) // 2)


def array_case(extents):
    """A local Array declared with `extents` axes (the limits of the axes, 63, and of the head cells, 65)."""
    source = [
        "Probe:",
        "    g_arr:",
        "        return: int",
        "        arr:",
        "            a :" + "[1]" * extents + "int",
        "            return: 7",
    ]
    return source, ["g_arr"], "arr", "", "7"


def deep_case(levels):
    """A local Array of a Structure declared `levels` Structures below Probe (the upward walk of the model find: 64 levels)."""
    source = ["Probe:", "    Leaf:", "        v :int 3", "    ---"]
    chain = []
    for k in range(1, levels + 1):
        source.append("    " * k + f"L{k}:")
        chain.append(f"L{k}")
    depth = levels + 1
    source += [
        "    " * depth + "g_x:",
        "    " * (depth + 1) + "return: int",
        "    " * (depth + 1) + "x:",
        "    " * (depth + 2) + "arr :[2]Leaf",
        "    " * (depth + 2) + "return: 7",
    ]
    return source, chain + ["g_x"], "x", "", "7"


def main():
    cases = [
        # name, note, (source, chain, method, args, expected)
        ("layers32", "for: with the advance in 32 parentheses: the control (old limit 32, the 33rd layer is refused)", layers_case(32)),
        ("layers33", "for: with the advance in 33 parentheses: one layer more than the old limit 32", layers_case(33)),
        ("layers100", "for: with the advance in 100 parentheses: far past the old limit", layers_case(100)),
        ("formals4", "a method of four int formals: the control (the old limit of formals is four)", formals_case(4)),
        ("formals5", "a method of five int formals: one formal more than the old limit four", formals_case(5)),
        ("formals9", "a method of nine int formals: far past the old limit", formals_case(9)),
        ("arr63", "a local Array of 63 axes: the control (old limit of axes is 63)", array_case(63)),
        ("arr64", "a local Array of 64 axes: one axis more than the old limit 63", array_case(64)),
        ("arr65", "a local Array of 65 axes: 65 extents make 66 head cells, past the old limit 65", array_case(65)),
        ("deep0", "a local Array of a Structure at the Probe level: the control of the model find", deep_case(0)),
        ("deep61", "a local Array of a Structure 61 levels below Probe: under the old 64-level walk", deep_case(61)),
        ("deep62", "a local Array of a Structure 62 levels below Probe: under the old 64-level walk", deep_case(62)),
        ("deep63", "a local Array of a Structure 63 levels below Probe: the walk reaches Probe at the 65th owner", deep_case(63)),
        ("deep64", "a local Array of a Structure 64 levels below Probe: past the old 64-level walk", deep_case(64)),
    ]
    CASES.mkdir(parents=True, exist_ok=True)
    rows = ["# case\tfile\tentry\texpected\tnote  (written by make_cases.py; expected 0 for every case: a red row is a refusal or a wrong answer)"]
    for name, note, (source, chain, method, args, expected) in cases:
        mod = "".join(part.capitalize() for part in name.replace("_", " ").split())
        mod = mod[0].upper() + mod[1:]
        path = CASES / f"sljit_limit_{name}.lm2"
        path.write_text(case_text(mod, note, source, chain, method, args, expected), encoding="utf-8")
        rows.append(f"limit_{name}\tsljit_limit_{name}.lm2\tSljitLimit{mod}\\run\t0\tpackages: sljit; {note}")
    if not TABLE.exists():
        raise SystemExit(f"no commit table at {TABLE}: export b7561ab83 first")
    existing = {line.split("\t")[0]: line for line in TABLE.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")}
    for name in EXISTING:
        if name not in existing:
            raise SystemExit(f"the table has no row {name}")
        rows.append(existing[name])
    ROWS.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"wrote {len(cases)} cases into {CASES} and {len(EXISTING)} existing rows into {ROWS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
