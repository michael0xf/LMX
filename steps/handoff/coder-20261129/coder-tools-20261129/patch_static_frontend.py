"""Hosted CHECK-only entry of the frontend: `--check-only`, the last option word before the source (task 338, decision 343).

    python patch_static_frontend.py <package-root>

Only selfbuild/src/l2src/l2_frontend_emit.lm2 of the package changes:
  - lm_compiler_translate_mode and lm_compiler_translate_program_mode take `check_only`; after
    lm_compiler_translation_failed a check runs the rules of a machine module by the same predicate and routine the
    emission begins with (lm_compiler_machine_module, lm_compiler_machine_validate), then the common cleanup, and
    writes nothing;
  - lm_compiler_cli_main reads `--check-only` after the other options; the context of a translation (library, machine,
    construct, provider, parts) is taken and validated as a translation takes it; --primitive-profile, --walk-methods,
    --header and --snap-touch are refused with it;
  - the invariant guard never removes the last word of a check (it is the source or a part there).
The exported signatures and the normal translation keep their behaviour.
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "out/selfbuild/src/l2src/l2_frontend_emit.lm2"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("anchor found %d times: %r" % (text.count(old), old[:90]))
        text = text.replace(old, new)

    if "--check-only" in text or "check_only" in text:
        raise SystemExit("already patched")

    # 1. The mode takes the flag.
    rep(r'''# Both modes share parsing and source tables. A profile projection stops before translating program bodies.
fn: lm_compiler_translate_mode (const: (char@: in_path); const: (char@: out_path); int: primitive_profile) int
''', r'''# Both modes share parsing and source tables. A profile projection stops before translating program bodies. With
# check_only the translation stops where the common semantic analysis ends (the hosted CHECK of a source,
# `--check-only`): that analysis runs as a translation begins with it, the rules of a machine module run by the same
# predicate and routine its output begins with, and nothing is written: no COUNT, no emission.
fn: lm_compiler_translate_mode (const: (char@: in_path); const: (char@: out_path); int: primitive_profile; int: check_only) int
''')

    # 2. The exit of a check, after the last check a translation makes before its emission.
    rep(r'''    # A conversion's receiver is a method of the program from the start (Q33; §8): one translation, where a
''', r'''    # The check alone: the common semantic analysis ran. A machine module's own rules are checked where its output
    # begins (lm_compiler_emit_machine_module): the same predicate and the same routine, here before any publication;
    # no file is opened, nothing of the backend runs.
    if: check_only != 0
        status := 0
        if: c.lm_compiler_machine_module() != 0 && c.lm_compiler_machine_validate() != 0
            status := 1
        ---
        if: alloc_err_cell[0] != 0 && diag_n_cell[0] = 0
            c.lm_compiler_alloc_or(in_path, here_node_cell[0], "translation failed")
        # Drop compiler-owned shells while their borrowed source is still live:
        # the procedures' bodies, then the binding's projections.
        c.lm_compiler_ns_procs_free()
        c.lm_compiler_ns_def_free()
        c.lm_compiler_bound_free()
        lm_compiler_emit_doc_destroy((cast: (c.LmP0Document@) (document)))
        tok_cell[0] := 0
        return: (cast: (int) status)
    ---
    # A conversion's receiver is a method of the program from the start (Q33; §8): one translation, where a
''')

    # 3. The established entries keep their signatures: a translation is no check.
    rep(r'''fn: lm_compiler_translate (const: (char@: in_path); const: (char@: out_path)) int
    return: lm_compiler_translate_mode(in_path, out_path, 0)
end: lm_compiler_translate
''', r'''fn: lm_compiler_translate (const: (char@: in_path); const: (char@: out_path)) int
    return: lm_compiler_translate_mode(in_path, out_path, 0, 0)
end: lm_compiler_translate
''')
    rep(r'''fn: lm_compiler_translate_program_mode (const: (char@: in_path); const: (char@: out_path); int: primitive_profile) int
    int@: os_select_cell (cast: (int@) (@ c.l2_os_select))
    int@: os_mask_cell (cast: (int@) (@ c.l2_os_mask))
    int: r
    os_select_cell[0] := 0
    os_mask_cell[0] := 0
    r := lm_compiler_translate_mode(in_path, out_path, primitive_profile)
''', r'''fn: lm_compiler_translate_program_mode (const: (char@: in_path); const: (char@: out_path); int: primitive_profile; int: check_only) int
    int@: os_select_cell (cast: (int@) (@ c.l2_os_select))
    int@: os_mask_cell (cast: (int@) (@ c.l2_os_mask))
    int: r
    os_select_cell[0] := 0
    os_mask_cell[0] := 0
    r := lm_compiler_translate_mode(in_path, out_path, primitive_profile, check_only)
''')
    rep(r'''fn: lm_compiler_translate_program (const: (char@: in_path); const: (char@: out_path)) int
    return: lm_compiler_translate_program_mode(in_path, out_path, 0)
end: lm_compiler_translate_program
''', r'''fn: lm_compiler_translate_program (const: (char@: in_path); const: (char@: out_path)) int
    return: lm_compiler_translate_program_mode(in_path, out_path, 0, 0)
end: lm_compiler_translate_program
''')

    # 4. The command line.
    rep(r'''    int: r
    int: a 1
    int: primitive_profile 0
    c.FILE@: af
''', r'''    int: r
    int: a 1
    int: primitive_profile 0
    int: check_only 0
    int: snap_touch_given 0
    c.FILE@: af
''')
    rep(r'''    if: argc >= a + 4 && c.strcmp(argv[a], "--snap-touch") = 0
        snap_touch_cell[0] := c.atoi(argv[a + 1])
        a := a + 2
    ---
    if: argc < a + 2
        c.fputs("usage: l2trans.exe [--primitive-profile | --walk-methods] [--library (--construct NAME | --machine NAME ... [--header FILE])] [--provider NAME ...] [--snap-touch FILE] <source.lm2> [<part.lm2> ...] <output.lm1>\n", c.l1_stderr())
        return: (cast: (int) (1))
''', r'''    if: argc >= a + 4 && c.strcmp(argv[a], "--snap-touch") = 0
        snap_touch_cell[0] := c.atoi(argv[a + 1])
        snap_touch_given := 1
        a := a + 2
    ---
    # The check alone (the hosted CHECK of a source): the last option word, right before the source, and no output.
    # The context is taken as a translation takes it --library with --construct or --machine, --provider, the parts
    # after the source--; what asks for an output, a projection, walking or test instrumentation is refused below.
    if: argc >= a + 1 && c.strcmp(argv[a], "--check-only") = 0
        check_only := 1
        a := a + 1
    ---
    if: check_only != 0 && argc < a + 1
        c.fputs("usage: l2trans.exe [--library (--construct NAME | --machine NAME ...)] [--provider NAME ...] --check-only <source.lm2> [<part.lm2> ...]\n", c.l1_stderr())
        return: (cast: (int) (1))
    if: argc < a + 2 - check_only
        c.fputs("usage: l2trans.exe [--primitive-profile | --walk-methods] [--library (--construct NAME | --machine NAME ... [--header FILE])] [--provider NAME ...] [--snap-touch FILE] <source.lm2> [<part.lm2> ...] <output.lm1>\n", c.l1_stderr())
        return: (cast: (int) (1))
    if: check_only != 0 && (primitive_profile != 0 || walk_methods_cell[0] != 0 || header_path_cell[0] != 0 || snap_touch_given != 0)
        c.fputs("l2trans error: --check-only checks a source and writes nothing: it takes neither --primitive-profile, --walk-methods, --header nor --snap-touch\n", c.l1_stderr())
        return: (cast: (int) (1))
    # Nor an environment that asks the translator for a file or for a fault: the check writes nothing and injects nothing.
    if: check_only != 0 && (c.getenv("L2_ALLOC_TRACE") != 0 || c.getenv("L2_ALLOC_LOG") != 0 || c.getenv("L2_COLON_WRITES") != 0 || c.getenv("L2_EXPR_PLACES_OUT") != 0 || c.getenv("L2_PATH_FACTS") != 0 || c.getenv("L2_FAIL_MALLOC") != 0)
        c.fputs("l2trans error: --check-only writes nothing and injects nothing: unset L2_ALLOC_TRACE, L2_ALLOC_LOG, L2_COLON_WRITES, L2_EXPR_PLACES_OUT, L2_PATH_FACTS and L2_FAIL_MALLOC\n", c.l1_stderr())
        return: (cast: (int) (1))
''')
    rep(r'''    part_path_cell[0] := argv + a + 1
    part_n_cell[0] := argc - a - 2
''', r'''    part_path_cell[0] := argv + a + 1
    part_n_cell[0] := argc - a - 2 + check_only
''')
    rep(r'''    r := lm_compiler_translate_program_mode(argv[a], argv[argc - 1], primitive_profile)
''', r'''    if: check_only != 0
        # A check has no output: the last word is the source or one of its parts.
        r := lm_compiler_translate_program_mode(argv[a], 0, primitive_profile, 1)
    else:
        r := lm_compiler_translate_program_mode(argv[a], argv[argc - 1], primitive_profile, 0)
    ---
''')
    rep(r'''        c.fprintf(c.l1_stderr(), "l2trans error: %s: internal: a diagnostic was said and the translation went on\n", argv[a])
        c.remove(argv[argc - 1])
        r := 3
''', r'''        c.fprintf(c.l1_stderr(), "l2trans error: %s: internal: a diagnostic was said and the translation went on\n", argv[a])
        # A check wrote nothing, and its last word is the source or a part: never removed.
        if: check_only = 0
            c.remove(argv[argc - 1])
        r := 3
''')

    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("l2_frontend_emit.lm2 patched (--check-only)")


if __name__ == "__main__":
    main()
