#!/usr/bin/env python3
"""Run the exact current numeric-span body through the scalar recovery hop.

The stage is read only. A fresh private directory holds the projected body,
its literal C99 typedef, generated L1/C, a strict C ABI caller and receipts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

import scalar_aliases
from seed_spelling import normalize, tokens
from prepare_scalar_seed import STRICT_FLAGS


EXTRA = r'''fn: seed_u_identity (ullong: value) ullong
    return: value
end: seed_u_identity
fn: seed_u_step (ullong: acc; int: digit; int: base) ullong
    ullong: next (cast: (ullong) 0)
    next := acc * (cast: (ullong) base) + (cast: (ullong) digit)
    return: next
end: seed_u_step
fn: seed_u_bare (ullong: value) ullong
    ullong: local
    local := value
    return: local
end: seed_u_bare
fn: seed_u_store (ullong@: out; ullong: value) int
    \\out := value
    return: (cast: (int) (1))
end: seed_u_store
fn: seed_u_fits (ullong: acc; int: digit; int: base) int
    if: acc > ((cast: (ullong) c.ULLONG_MAX) - (cast: (ullong) digit)) / (cast: (ullong) base)
        return: (cast: (int) (0))
    return: (cast: (int) (1))
end: seed_u_fits
fn: seed_u_size () size_t
    return: sizeof(ullong)
end: seed_u_size
'''.replace("\\\\out", "\\out")

DRIVER = r'''#include "probe.lm1.h"
#include <limits.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>

static int check_text(char *text, unsigned long long expected, int admit) {
    LmP0Text span;
    unsigned long long value = 123ULL;
    int actual;
    span.data = text;
    span.length = strlen(text);
    actual = lm_compiler_num_value_span(&span, 0, span.length, &value);
    return actual == admit && (admit ? value == expected : value == 123ULL);
}

int main(void) {
    char text[3 * sizeof(unsigned long long) * CHAR_BIT + 16];
    unsigned long long value = 0;
    const unsigned long long high = 1ULL << (sizeof(unsigned long long) * CHAR_BIT - 1);
    /* Passing unsigned long long* checks the C kind, even on LP64 where
       unsigned long happens to have the same storage width. */
    if (!seed_u_store(&value, ULLONG_MAX) || value != ULLONG_MAX) return 11;
    if (seed_u_identity(ULLONG_MAX) != ULLONG_MAX) return 12;
    if (seed_u_identity(high) != high || seed_u_bare(high) != high) return 13;
    if (seed_u_step((ULLONG_MAX - 5ULL) / 10ULL, 5, 10) != ULLONG_MAX) return 14;
    if (!seed_u_fits((ULLONG_MAX - 5ULL) / 10ULL, 5, 10)) return 15;
    if (seed_u_fits(ULLONG_MAX, 1, 10)) return 16;
    if (seed_u_size() != sizeof(unsigned long long)) return 17;
    if (!check_text("0", 0, 1) || !check_text("17", 17, 1)) return 21;
    if (!check_text("077", 63, 1) || !check_text("0xFE", 254, 1)) return 22;
    snprintf(text, sizeof(text), "%llu", ULLONG_MAX);
    if (!check_text(text, ULLONG_MAX, 1)) return 23;
    snprintf(text, sizeof(text), "0x%llx", ULLONG_MAX);
    if (!check_text(text, ULLONG_MAX, 1)) return 24;
    snprintf(text, sizeof(text), "%llu", high);
    if (!check_text(text, high, 1)) return 25;
    snprintf(text, sizeof(text), "%llu0", ULLONG_MAX);
    if (!check_text(text, 0, 0)) return 26;
    if (!check_text("0x", 0, 0) || !check_text("08", 0, 0)) return 27;
    if (!check_text("", 0, 0) || !check_text("1z", 0, 0)) return 28;
    if (lm_compiler_num_value_span(0, 0, 1, &value) != 0) return 29;
    return 0;
}
'''


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def function(source: str, name: str) -> str:
    signature = "fn: " + name + " "
    close = "end: " + name + "\n"
    if source.count(signature) != 1 or source.count(close) != 1:
        raise ValueError("probe function boundaries are not unique")
    start = source.index(signature)
    stop = source.index(close, start) + len(close)
    return source[start:stop]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=Path, required=True)
    parser.add_argument("--producer", type=Path, required=True)
    parser.add_argument("--b0", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    stage, producer, b0, out = args.stage.resolve(strict=True), args.producer.resolve(strict=True), args.b0.resolve(strict=True), args.out.resolve()
    if out.exists() or out.is_relative_to(stage):
        parser.error("probe output must be new and outside the maintained stage")
    source = stage / "src/l2src/l2_frontend_helpers.lm2"
    raw = source.read_bytes()
    original = raw.decode("utf-8")
    projected, aliases = scalar_aliases.project(original, source)
    name = "lm_compiler_num_value_span"
    current_body, projected_body = function(original, name), function(projected, name)
    preamble = ('predef: "l1src/p0.h.lm1"\npredef: "' + scalar_aliases.RELATIVE_SUPPORT
                + '"\ninclude: "<limits.h>"\ninclude: "<stddef.h>"\n')
    extra_parts, at = [], 0
    for token in tokens(EXTRA):
        if token.kind == "name" and token.text == "ullong":
            extra_parts.extend((EXTRA[at:token.start], "c.LmxRecoveryUllong"))
            at = token.end
    extra_parts.append(EXTRA[at:])
    tables = [stage / "src/l2src" / name for name in ("primitive.lm2", "convert.lm2")]
    table_bytes = {str(path): path.read_bytes() for path in tables}
    table_text = "\n" + "\n".join(data.decode("utf-8") for data in table_bytes.values())
    projected_input, spelling = normalize(preamble + projected_body + "".join(extra_parts) + table_text, "scalar-witness")
    out.mkdir(parents=True, exist_ok=False)
    (out / "src/l1src").mkdir(parents=True)
    (out / "src/l2src").mkdir(parents=True)
    (out / "headers/l1src").mkdir(parents=True)
    (out / "headers/l2src").mkdir(parents=True)
    abi = stage / "src/l1src/p0.h.lm1"
    abi_bytes = abi.read_bytes()
    (out / "src/l1src/p0.h.lm1").write_bytes(abi_bytes)
    (out / "src" / scalar_aliases.RELATIVE_SUPPORT).write_bytes(scalar_aliases.SUPPORT_BYTES)
    (out / "source.lm2").write_text(preamble + current_body + EXTRA + table_text)
    (out / "src/projected.lm2").write_text(projected_input)
    (out / "driver.c").write_text(DRIVER)
    record = {"status": "PREPARING", "source": str(source), "source_sha256": sha(raw),
              "actual_function": name, "actual_function_sha256": sha(current_body.encode()),
              "projected_function_sha256": sha(projected_body.encode()),
              "canonical_projection": aliases, "spelling": spelling,
              "original_abi": {"path": str(abi), "sha256": sha(abi_bytes)},
              "tables": [{"path": name, "sha256": sha(data)} for name, data in table_bytes.items()],
              "canonical_or_stage_modified": False, "commands": []}
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "astra"))
    from build_recovery_tool import run_recorded, write_receipt
    def publish() -> None:
        write_receipt(out / "receipt.json", record)
    exports = [name, "seed_u_identity", "seed_u_step", "seed_u_bare", "seed_u_store", "seed_u_fits", "seed_u_size"]
    translate = [str(producer), "--library"]
    for export in exports:
        translate.extend(["--machine", export])
    translate.extend(["--header", str(out / "src/probe.h.lm1"), str(out / "src/projected.lm2"), str(out / "src/probe.lm1")])
    commands = [
        ("translate", translate),
        ("typedef-header", [str(b0), scalar_aliases.RELATIVE_SUPPORT, str(out / "headers/l2src/lmx_recovery_scalar_types.lm1.h")]),
        ("p0-header", [str(b0), "l1src/p0.h.lm1", str(out / "headers/l1src/p0.lm1.h")]),
        ("header", [str(b0), "probe.h.lm1", str(out / "headers/probe.lm1.h")]),
        ("c", [str(b0), "probe.lm1", str(out / "probe.c")]),
        ("compile", ["gcc", *STRICT_FLAGS, "-I", str(out / "headers"),
                     str(out / "probe.c"), str(out / "driver.c"), "-o", str(out / "probe")]),
        ("run", [str(out / "probe")]),
    ]
    try:
        publish()
        for step, command in commands:
            item = {"step": step}
            record["commands"].append(item)
            inputs = [source, abi, *tables, Path(__file__).resolve(), scalar_aliases.INVENTORY,
                      *[p for folder in (out / "src", out / "headers") for p in folder.rglob("*") if p.is_file()]]
            if step in ("compile", "run"):
                inputs.extend([out / "probe.c", out / "driver.c"])
            result = run_recorded(command, cwd=out / "src", env=os.environ.copy(), log=out / (step + ".log"),
                                  note=item, publish=publish, inputs=inputs, timeout=30)
            print(step + ": " + str(result), flush=True)
            if result != 0:
                raise RuntimeError(step + " failed; inspect " + str(out / (step + ".log")))
        if "LmxRecoveryUllong local;" not in (out / "probe.c").read_text():
            raise ValueError("bare local did not retain an initializer-free native declaration")
        if source.read_bytes() != raw or abi.read_bytes() != abi_bytes:
            raise ValueError("maintained stage inputs changed during the witness")
        if any(Path(path).read_bytes() != data for path, data in table_bytes.items()):
            raise ValueError("maintained primitive/convert tables changed during the witness")
        record.update(status="ACTUAL_NUMERIC_SPAN_AND_ULLONG_C_KIND_PASS", high_bit_and_max_checked=True,
                      overflow_and_invalid_text_checked=True, bare_local_initializer_preserved=True)
        record["outputs_sha256"] = {str(p.relative_to(out)): sha(p.read_bytes()) for p in sorted(out.rglob("*"))
                                    if p.is_file() and p != out / "receipt.json"}
    except BaseException as error:
        record.update(status="FAILED", error_type=type(error).__name__, error=str(error))
        raise
    finally:
        publish()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
