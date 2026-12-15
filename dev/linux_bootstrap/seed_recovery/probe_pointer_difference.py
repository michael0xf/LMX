#!/usr/bin/env python3
"""Small real L2/L1/C witness for the recovery pointer-difference doors."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import time

from seed_spelling import normalize


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--producer", type=Path, required=True)
    parser.add_argument("--backend", type=Path, required=True)
    parser.add_argument("--abi-root", type=Path, required=True, help="generated stage src directory")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cc", default="gcc")
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    src, headers = out / "src", out / "headers"
    src.mkdir()
    headers.mkdir()
    producer, backend = args.producer.resolve(strict=True), args.backend.resolve(strict=True)
    abi_root = args.abi_root.resolve(strict=True)
    receipt = {"scope": "real generated pointer difference, header path and aggregate predef dedup",
               "result": "RUNNING", "commands": [], "inputs": {}}
    sha = lambda data: hashlib.sha256(data).hexdigest()

    def publish():
        (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")

    def run(name: str, command: list[str], expected: int = 0):
        start = time.monotonic()
        result = subprocess.run(command, cwd=src, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=45)
        log = out / (name + ".log")
        log.write_bytes(result.stdout)
        receipt["commands"].append({"name": name, "argv": command, "cwd": str(src), "exit": result.returncode,
                                     "expected_exit": expected, "seconds": round(time.monotonic() - start, 3),
                                     "log_sha256": sha(result.stdout)})
        publish()
        if result.returncode != expected:
            raise RuntimeError(f"{name}: exit {result.returncode}, expected {expected}; see {log}")

    try:
        for executable in (producer, backend):
            receipt["inputs"][str(executable)] = sha(executable.read_bytes())
        for relative in ("l1src/p0.h.lm1", "l2src/l2_application.h.lm1"):
            target = src / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            source = abi_root / relative
            shutil.copyfile(source, target)
            receipt["inputs"][str(source)] = sha(source.read_bytes())
        for kind in ("char", "actual"):
            artifact = Path(__file__).with_name("lmx_recovery_" + kind + "_ptrdiff.lm1")
            target = src / "l2src" / artifact.name
            shutil.copyfile(artifact, target)
            receipt["inputs"][str(artifact)] = sha(artifact.read_bytes())
        declarations = ('predef: "l2src/lmx_recovery_actual_ptrdiff.lm1"\n'
                        'predef: "l2src/lmx_recovery_char_ptrdiff.lm1"\n'
                        'predef: "l1src/p0.h.lm1"\n'
                        'predef: "l2src/l2_application.h.lm1"\n')
        template = '''fn: seed_actual_difference_SUFFIX (const: (c.L2ApplicationActual@: actual); c.L2ApplicationActuals@: arguments) int
    return: (cast: (int) (EXPRESSION))
end: seed_actual_difference_SUFFIX
fn: seed_char_difference_SUFFIX (const: (char@: left); const: (char@: right)) size_t
    return: (cast: (size_t) (CHAR_EXPRESSION))
end: seed_char_difference_SUFFIX
fn: seed_grouped_difference_SUFFIX (const: (char@: left); const: (char@: source); size_t: line_start) size_t
    return: ((cast: (size_t) (OFFSET_EXPRESSION)) + 1U)
end: seed_grouped_difference_SUFFIX
'''
        grouped_original = declarations + '''fn: seed_grouped_original (const: (char@: left); const: (char@: source); size_t: line_start) size_t
    return: ((cast: (size_t) (left - (source + line_start))) + 1U)
end: seed_grouped_original
'''
        grouped_path = src / "grouped_original.lm2"
        grouped_text, _ = normalize(grouped_original, str(grouped_path))
        grouped_path.write_text(grouped_text)
        run("translate_grouped_original", [str(producer), "--library", "--machine", "seed_grouped_original",
                                           str(grouped_path), str(src / "grouped_original.lm1")], expected=1)
        if "reference where a number is asked" not in (out / "translate_grouped_original.log").read_text():
            raise RuntimeError("computed original failed for a reason other than the diagnosed pointer subtraction")
        for suffix in ("original", "a", "b"):
            expression = "actual - (cast: (c.L2ApplicationActual@) (arguments\\actuals))"
            char_expression = "left - right"
            offset_expression = "left - (source + line_start)"
            if suffix != "original":
                expression = "c.lmx_recovery_actual_ptrdiff(actual, (cast: (c.L2ApplicationActual@) (arguments\\actuals)))"
                char_expression = "c.lmx_recovery_char_ptrdiff(left, right)"
                offset_expression = "c.lmx_recovery_char_ptrdiff(left, (source + line_start))"
            source_text = declarations + template.replace("SUFFIX", suffix).replace("OFFSET_EXPRESSION", offset_expression).replace("CHAR_EXPRESSION", char_expression).replace("EXPRESSION", expression)
            source_path = src / (suffix + ".lm2")
            text, projection = normalize(source_text, str(source_path))
            source_path.write_text(text)
            (out / (suffix + "-spelling.json")).write_text(json.dumps(projection, indent=2) + "\n")
            run("translate_" + suffix, [str(producer), "--library", "--machine", "seed_actual_difference_" + suffix,
                                       "--machine", "seed_char_difference_" + suffix,
                                       "--machine", "seed_grouped_difference_" + suffix,
                                       "--header", str(src / (suffix + ".h.lm1")), str(source_path), str(src / (suffix + ".lm1"))],
                expected=1 if suffix == "original" else 0)
        if "reference where a number is asked" not in (out / "translate_original.log").read_text():
            raise RuntimeError("original fixture failed for a reason other than the diagnosed pointer subtraction")
        (src / "aggregate.lm1").write_text('predef: "a.lm1"\npredef: "b.lm1"\n')
        run("aggregate_to_c", [str(backend), "aggregate.lm1", str(out / "aggregate.c")])
        done, pending = set(), [out / "aggregate.c"]
        while pending:
            cfile = pending.pop()
            for name in re.findall(r'^\s*#\s*include\s+"([^"\n]+)"', cfile.read_text(), re.M):
                if name in done:
                    continue
                done.add(name)
                if not name.endswith(".lm1.h"):
                    raise RuntimeError(f"unexpected generated include {name}")
                logical = name[:-len(".lm1.h")] + ".h.lm1"
                destination = headers / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                run("header_" + name.replace("/", "_"), [str(backend), logical, str(destination)])
                pending.append(destination)
        generated = (out / "aggregate.c").read_text()
        for kind in ("char", "actual"):
            pattern = r"^ptrdiff_t lmx_recovery_" + kind + r"_ptrdiff\([^\n]*\)\n\{"
            if len(re.findall(pattern, generated, re.M)) != 1:
                raise RuntimeError(f"aggregate did not contain exactly one {kind} helper implementation")
        caller = out / "caller.c"
        caller.write_text('''#include <stddef.h>
#include <stdio.h>
#include "a.lm1.h"
#include "b.lm1.h"
ptrdiff_t lmx_recovery_char_ptrdiff(const char *, const char *);
ptrdiff_t lmx_recovery_actual_ptrdiff(const L2ApplicationActual *, const L2ApplicationActual *);
int main(void) {
    L2ApplicationActual records[17] = {0};
    L2ApplicationActuals arguments = {0};
    char bytes[17] = {0};
    const size_t pairs[][2] = {{9, 2}, {7, 7}, {2, 9}, {17, 0}, {0, 17}};
    if (sizeof(records[0]) <= 1) return 10;
    for (size_t i = 0; i < sizeof(pairs) / sizeof(pairs[0]); ++i) {
        size_t left = pairs[i][0], right = pairs[i][1];
        ptrdiff_t expected = (records + left) - (records + right);
        arguments.actuals = records + right;
        if (lmx_recovery_actual_ptrdiff(records + left, records + right) != expected) return 20;
        if (seed_actual_difference_a(records + left, &arguments) != (int)expected) return 21;
        if (seed_actual_difference_b(records + left, &arguments) != (int)expected) return 22;
        expected = (bytes + left) - (bytes + right);
        if (lmx_recovery_char_ptrdiff(bytes + left, bytes + right) != expected) return 30;
        if (seed_char_difference_a(bytes + left, bytes + right) != (size_t)expected) return 31;
        if (seed_char_difference_b(bytes + left, bytes + right) != (size_t)expected) return 32;
        if (seed_grouped_difference_a(bytes + left, bytes, right) != (size_t)expected + 1U) return 33;
        if (seed_grouped_difference_b(bytes + left, bytes, right) != (size_t)expected + 1U) return 34;
    }
    puts("PTRDIFF_TYPED_GENERATED_AGGREGATE_PASS");
    return 0;
}
''')
        run("compile", [args.cc, "-std=c99", "-O2", "-fstrict-aliasing", "-Wall", "-Wextra", "-Wpedantic",
                        "-Werror=implicit-function-declaration", "-Werror=implicit-int", "-Werror=incompatible-pointer-types",
                        "-Werror=discarded-qualifiers", "-I", str(headers), "-I", str(src),
                        str(out / "aggregate.c"), str(caller), "-o", str(out / "probe")])
        run("run", [str(out / "probe")])
        receipt.update(result="PASS", cases=["positive7", "zero", "negative7", "positive17 one-past", "negative17 one-past"],
                       element_scaling="complete current L2ApplicationActual record", aggregate_helper_definitions={"char": 1, "actual": 1},
                       computed_right_operand="original grouped char pointer plus size_t offset and outer +1 retained")
        return 0
    except BaseException as exc:
        receipt.update(result="FAILED", error_type=type(exc).__name__, error=str(exc))
        raise
    finally:
        receipt["outputs"] = {str(path.relative_to(out)): sha(path.read_bytes()) for path in out.rglob("*")
                              if path.is_file() and path != out / "receipt.json"}
        publish()


if __name__ == "__main__":
    raise SystemExit(main())
