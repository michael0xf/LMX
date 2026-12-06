#!/usr/bin/env python3
"""Count direct C type spellings in the pinned canonical source catalogue.

These are primary return/parameter positions, not all typedef expansions or
all conditional variants. The per-adapter source resolver supplies those.
"""
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import re

from c_abi_types import BASE_TYPES, classify_c_type

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT.parent
PROJECT = CATALOG.parent.parent


def main():
    spec = importlib.util.spec_from_file_location("c_catalog_source", CATALOG / "tools/build_c_catalog.py")
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    components, _ = reader.read_catalog(CATALOG)
    counts = Counter()
    examples = {}
    entries_count = 0
    positions_count = 0
    for component in components:
        for key, row in component.entries.items():
            entry, _ = component.decode_entry(key, row)
            entries_count += 1
            positions = [("return", entry.get("return_type") or "", {})]
            positions += [("argument:" + str(i), p.get("c_type") or "", p)
                          for i, p in enumerate(entry.get("parameters") or [])]
            for position, spelling, parameter in positions:
                if not spelling:
                    continue
                positions_count += 1
                plan = classify_c_type(spelling, component=component.cid, parameter=parameter)
                base = plan["base_spelling"]
                if base in BASE_TYPES:
                    counts[base] += 1
                    sample = examples.setdefault(base, [])
                    if len(sample) < 3:
                        sample.append({"id": key, "component": component.cid,
                                       "symbol": entry["name"], "position": position,
                                       "c_spelling": spelling, "source": entry["source"]})
    primitive_path = PROJECT / "selfbuild/src/l2src/primitive.lm2"
    primitives = []
    for line in primitive_path.read_text().splitlines():
        match = re.match(r"\s+(\w+)\s+[01]\s+", line)
        if match:
            primitives.append(match[1])
    report = {"status": "SOURCE_AUDIT_COMPLETE", "scope": __doc__.strip(),
              "entries": entries_count, "primary_type_positions": positions_count,
              "direct_standard_type_positions": sum(counts.values()),
              "kernel_primitive_names": primitives,
              "missing_simple_aliases": [n for n in ("ptrdiff_t", "intmax_t", "uintmax_t", "intptr_t", "uintptr_t", "wchar_t", "wint_t", "va_list", "time_t", "clock_t") if n not in primitives],
              "normative_machine_contract": "docs/spec/L2_spec_en.md#lowlevel-scope",
              "normative_type_identity": "docs/spec/TYPE_REFERENCES.md",
              "legacy_table_review": [
                  "char row has signed=1; normative L2 contract uses actual target C char signedness",
                  "bool row says fixed8 while _Bool row says profile; C ABI adapters select _Bool and actual sizeof",
                  "f32/f64 spelling alone does not prove IEEE encoding; target admission remains required",
                  "FILE recognition is not permission to copy a live FILE object by value"],
              "types": [{"c_spelling": name, "positions": counts[name], "examples": examples[name]} for name in sorted(counts)],
              "source_sha256": {"selfbuild/src/l2src/primitive.lm2": hashlib.sha256(primitive_path.read_bytes()).hexdigest(),
                                "docs/core_catalog/bindings/source/catalog/schema.lmx": hashlib.sha256((CATALOG / "bindings/source/catalog/schema.lmx").read_bytes()).hexdigest()},
              "execution_claim": "No LMX, native target library, or production kernel execution is inferred"}
    (ROOT / "abi_source_audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"entries": entries_count, "positions": positions_count, "standard_positions": sum(counts.values()),
                      "primitive_names": len(primitives), "observed_standard_types": len(counts)}))


if __name__ == "__main__":
    main()
