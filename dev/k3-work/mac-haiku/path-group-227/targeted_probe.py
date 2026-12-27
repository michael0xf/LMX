#!/usr/bin/env python3
# targeted_probe.py (mac-haiku, 27 December 2026): one targeted program per structure, on one library snapshot, through the translation and
# the LM3 bodies of kernel_status.probe (the same tool, runner, recipe and ENTRY). The program creates the structure as the library does,
# merge(@X, ()), writes its members by path and reads one back. The library's own groups that the program names are taken from the
# snapshot (the closure of the names it uses): the group form on base, the single form on the edited copy, and on a mutant the same form
# with one declaration removed (the control: a program that reads the declaration must change its answer).
#   python3 -B targeted_probe.py LIBRARY TOOL RUNNER WORK > rows.tsv
import pathlib
import sys

LIB = pathlib.Path(sys.argv[1]).resolve()
TOOL = pathlib.Path(sys.argv[2]).resolve()
RUNNER = pathlib.Path(sys.argv[3]).resolve()
WORK = pathlib.Path(sys.argv[4]).resolve()
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402  (its ROOT is the library folder given)

assert pathlib.Path(ks.ROOT).resolve() == LIB, (ks.ROOT, LIB)
groups, dependencies = ks.declarations()
SNAP = LIB.parents[3].name  # .../<snapshot>/docs/spec/patterns/LMX_Fn_Receivers

INT_TEMPLATE = ks.PROBE                                             # return: int (kernel_status's own)
AT_TEMPLATE = "AstraKernelStatus:\n    return: @\n    run:\n{body}\n"  # return: @, for a member that is a place of @

PROGRAMS = [
    ("control_int", [], INT_TEMPLATE, "        return: 1\n"),
    ("control_at", [], AT_TEMPLATE, "        return: 7\n"),
    ("owner_pattern", ["RxPatternOwner"], AT_TEMPLATE,
     "        owner :@ (merge(@RxPatternOwner, ()))\n"
     "        owner\\engine := 7\n"
     "        owner\\config := 9\n"
     "        return: owner\\engine\n"),
    ("owner_cursor", ["RxCursorOwner"], AT_TEMPLATE,
     "        owner :@ (merge(@RxCursorOwner, ()))\n"
     "        owner\\engine := 7\n"
     "        owner\\state := 9\n"
     "        return: owner\\state\n"),
    ("retry_job", ["FxRetryPostJob"], AT_TEMPLATE,
     "        job :@ (merge(@FxRetryPostJob, ()))\n"
     "        job\\delay := 4\n"
     "        return: job\\delay\n"),
    ("array_defaults", ["FxArrayIndexDefaults"], INT_TEMPLATE,
     "        held :@ (merge(@FxArrayIndexDefaults, ()))\n"
     "        held\\hasReduction := 1\n"
     "        held\\hasStop := 2\n"
     "        ok :int (cast: (int) (held\\hasReduction = 1 && held\\hasStop = 2))\n"
     "        return: ok\n"),
]


def closure_many(roots):
    needed, pending = set(), list(roots)
    while pending:
        group = pending.pop()
        if group not in needed:
            needed.add(group)
            pending.extend(dependencies[group] - needed)
    return needed


def probe(name, roots, template, body):
    needed = closure_many(roots) if roots else set()
    graph = "\n".join(source for group, source in groups.items() if group in needed)
    root = WORK / SNAP / name
    (root / "examples").mkdir(parents=True, exist_ok=True)
    (root / "product").mkdir(parents=True, exist_ok=True)
    recipe = root / "recipe.lm2"
    recipe.write_text(ks.RECIPE, encoding="utf-8")
    program = root / "case.lm2"
    program.write_text(graph + "\n" + template.format(body=body) + ks.ENTRY, encoding="utf-8")
    code, log = ks.run([str(TOOL), str(recipe), str(root), str(program), str(root / "product")], root, 120)
    if code == "0":
        # the definition comment of the run method: "/*@ definition l_lm_program__AstraKernelStatus_<hash>" and, for some
        # methods, " graph" before "*/"; kernel_status.has_definition expects "*/" right after the symbol and misses those
        c_file = root / "product" / "lmx.c"
        text = c_file.read_text(encoding="utf-8") if c_file.is_file() else ""
        translation = "C" if "/*@ definition l_lm_program__AstraKernelStatus_" in text else "no matching C definition"
    else:
        translation = ks.first_refusal(log)
    script = root / "case.lm3"
    script.write_text(graph + "\n" + template.format(body=body), encoding="utf-8")
    interpreted, reply = ks.run([str(RUNNER)], root, 120, f"{script}\n")
    return code, translation, interpreted, ks.first_refusal(reply), len(needed)


print("\t".join(["snapshot", "program", "tool_status", "translation", "lm3_status", "lm3_result", "groups_in_program"]))
for name, roots, template, body in PROGRAMS:
    code, translation, interpreted, result, size = probe(name, roots, template, body)
    print("\t".join([SNAP, name, code, translation.replace("\t", " "), interpreted, result.replace("\t", " "), str(size)]), flush=True)
