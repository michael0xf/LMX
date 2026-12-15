#!/usr/bin/env python3
"""Differential argument-boundary witnesses for the historical recovery hop."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

from prepare_scalar_seed import STRICT_FLAGS
from seed_spelling import normalize


SOURCES = {
    "own": r'''fn: slot (int: mi; int: part) int
    return: (cast: (int) (mi * 10 + part))
end: slot
fn: probe (int: mi; int@: out_part) int
    return: (cast: (int) (slot(mi, ACTUAL)))
end: probe
''',
    "foreign": r'''predef: "native.h.lm1"
fn: probe (int: mi; int@: out_part) int
    return: (cast: (int) (c.native_slot(mi, ACTUAL)))
end: probe
''',
    "variadic": r'''include: "<stdio.h>"
fn: probe (c.FILE@: stream; int@: out_part; int: usuf; int: neg) int
    return: (cast: (int) (c.fprintf(stream, "%d,%d,%d,%d", \out_part, usuf, ACTUAL, neg)))
end: probe
''',
}
NATIVE = '''prototype:
    fn: native_slot (int: mi; int: part) int
end: prototype
'''
DRIVER = '''#include "probe.lm1.h"
static int calls;
int native_slot(int mi, int part) { calls++; return mi * 10 + part; }
int main(void) {
    int part = 3;
    if (probe(4, &part) != 43 || part != 3) return 11;
    part = -7;
    if (probe(-2, &part) != -27 || part != -7) return 12;
    REQUIRE_CALLS
    return 0;
}
'''
VARIADIC_DRIVER = '''#include "probe.lm1.h"
#include <stdio.h>
#include <string.h>
int main(void) {
    FILE *stream = tmpfile();
    char text[32] = {0};
    int part = 3;
    if (!stream) return 20;
    if (probe(stream, &part, 5, 7) != 7 || part != 3) return 21;
    rewind(stream);
    if (fread(text, 1, sizeof(text)-1, stream) != 7) return 22;
    fclose(stream);
    if (strcmp(text, "3,5,3,7") != 0) return 23;
    return 0;
}
'''


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--producer", type=Path, required=True)
    parser.add_argument("--b0", type=Path, required=True)
    parser.add_argument("--source-dir", type=Path, required=True, help="canonical/staged l2src containing primitive and convert")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    producer, b0, source_dir, out = (args.producer.resolve(strict=True), args.b0.resolve(strict=True),
                                    args.source_dir.resolve(strict=True), args.out.resolve())
    if out.exists() or out.is_relative_to(source_dir):
        parser.error("witness output must be a new private directory")
    tables = [source_dir / name for name in ("primitive.lm2", "convert.lm2")]
    table_hashes = {str(path): digest(path) for path in tables}
    table_text = "\n" + "\n".join(path.read_bytes().decode("utf-8") for path in tables)
    out.mkdir(parents=True, exist_ok=False)
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "astra"))
    from build_recovery_tool import run_recorded, write_receipt
    receipt = {"status": "RUNNING", "scope": "six tiny differential programs; unchanged producer",
               "producer": str(producer), "producer_sha256": digest(producer),
               "b0": str(b0), "b0_sha256": digest(b0), "tables": table_hashes, "cases": []}
    def publish() -> None:
        write_receipt(out / "receipt.json", receipt)
    try:
        for kind, source_template in SOURCES.items():
            for grouped in (False, True):
                label = kind + ("-grouped" if grouped else "-bare")
                place = out / label
                place.mkdir()
                actual = r"(\out_part)" if grouped else r"\out_part"
                source = source_template.replace("ACTUAL", actual) + table_text
                projected, spelling = normalize(source, label)
                (place / "source.lm2").write_text(source)
                (place / "projected.lm2").write_text(projected)
                (place / "native.h.lm1").write_text(NATIVE)
                driver = (VARIADIC_DRIVER if kind == "variadic" else DRIVER.replace(
                    "REQUIRE_CALLS", "if (calls != 2) return 13;" if kind == "foreign" else ""))
                (place / "driver.c").write_text(driver)
                case = {"case": label, "actual": actual, "spelling": spelling, "commands": []}
                receipt["cases"].append(case)
                exports = ["slot", "probe"] if kind == "own" else ["probe"]
                translate = [str(producer), "--library"]
                for export in exports:
                    translate.extend(["--machine", export])
                translate.extend(["--header", str(place / "probe.h.lm1"),
                                  str(place / "projected.lm2"), str(place / "probe.lm1")])
                commands = [
                    ("translate", translate),
                    ("native-header", [str(b0), "native.h.lm1", str(place / "native.lm1.h")]),
                    ("header", [str(b0), "probe.h.lm1", str(place / "probe.lm1.h")]),
                    ("c", [str(b0), "probe.lm1", str(place / "probe.c")]),
                    ("compile", ["gcc", *STRICT_FLAGS, "-Werror=format", "-I", str(place),
                                 str(place / "probe.c"), str(place / "driver.c"), "-o", str(place / "probe")]),
                    ("run", [str(place / "probe")]),
                ]
                failed = None
                for step, command in commands:
                    item = {"step": step}
                    case["commands"].append(item)
                    inputs = [*tables, place / "source.lm2", place / "projected.lm2",
                              place / "native.h.lm1", place / "driver.c"]
                    inputs.extend(path for path in (place / "probe.lm1", place / "probe.h.lm1", place / "probe.c")
                                  if path.is_file())
                    code = run_recorded(command, cwd=place, env=os.environ.copy(), log=place / (step + ".log"),
                                        note=item, publish=publish, inputs=inputs, timeout=30)
                    if code:
                        failed = step
                        break
                if grouped:
                    if failed is not None:
                        raise ValueError(label + " unexpectedly failed at " + failed)
                    c_text = (place / "probe.c").read_text()
                    if kind == "own" and len(re.findall(r"\(\*\s*l2_t[0-9]+\)", c_text)) != 1:
                        raise ValueError("own grouped witness did not emit exactly one native dereference")
                    case.update(status="STRICT_C_EXECUTION_PASS", exact_pointer_value_and_results_checked=True)
                else:
                    if failed is None:
                        raise ValueError(label + " unexpectedly passed: reassess the claimed historical boundary")
                    case.update(status="HISTORICAL_BOUNDARY_REPRODUCED", failed_step=failed)
                print(label + ": " + case["status"] + (" at " + failed if failed else ""), flush=True)
                case["artifacts_sha256"] = {p.name: digest(p) for p in sorted(place.iterdir()) if p.is_file()}
                publish()
        if digest(producer) != receipt["producer_sha256"] or digest(b0) != receipt["b0_sha256"]:
            raise ValueError("a producer changed during the witness")
        if any(digest(Path(path)) != expected for path, expected in table_hashes.items()):
            raise ValueError("a canonical table changed during the witness")
        receipt.update(status="DEREFERENCE_ACTUAL_OWN_FOREIGN_VARIADIC_DIFFERENTIAL_PASS",
                       canonical_or_stage_modified=False, producer_modified=False)
    except BaseException as error:
        receipt.update(status="FAILED", error_type=type(error).__name__, error=str(error))
        raise
    finally:
        publish()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
