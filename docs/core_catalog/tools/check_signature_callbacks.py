#!/usr/bin/env python3
"""Bounded callback-declarator regressions, without compiling or running LMX.

Exercises the real Jansson getter/setter distinction and the C declarator
boundaries which caused incorrect source contracts: f() versus f(void),
unnamed callback parameters, return-of-callback factories and macro-shaped
non-functions. No native callback is registered by this check.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import build_c_catalog as catalog
import signature_callbacks as callbacks


# text, declarator name, is parameter, status, prototype, ordered C inputs,
# native result. These are C contracts, independent of emitted LMX spelling.
DECLARATORS = (
    ("typedef int (*F)(int x)", "F", False, "COMPLETE", "FIXED", ("int",), "int"),
    ("typedef void (*F)(void)", "F", False, "COMPLETE", "FIXED", (), "void"),
    ("typedef void (*F)()", "F", False, "PARTIAL", "UNSPECIFIED", (), "void"),
    ("typedef int (*F)(const char *s, ...)", "F", False, "PARTIAL", "VARIADIC", ("const char *", "..."), "int"),
    ("typedef int F(int x)", "F", False, "COMPLETE", "FIXED", ("int",), "int"),
    ("void (*)(void *)", None, True, "COMPLETE", "FIXED", ("void *",), "void"),
    ("extern int (*factory(int offset))(const void *a,const void *b)", "factory", False,
     "COMPLETE", "FIXED", ("int",), "int ( * ) ( const void * a , const void * b )"),
    ("void (*(*xDlSym)(sqlite3_vfs *,void *,const char *zSymbol))(void)", "zSymbol", False,
     "COMPLETE", "FIXED", ("sqlite3_vfs *", "void *", "const char *"), "void ( * ) ( void )"),
    ("typedef int (**F)(int x)", "F", False, "PARTIAL", "FIXED", ("int",), "int"),
    ("typedef struct CRYPTO_ALIGN(16) State", "CRYPTO_ALIGN", False, "NOT_CALLBACK", None, (), None),
    ("sizeof(uint64_t) == 2 * sizeof(uint32_t)", "sizeof", True, "NOT_CALLBACK", None, (), None),
)


def run(project):
    project = Path(project).resolve()
    root = project / "docs/core_catalog"
    checks = []
    for text, name, parameter, status, prototype, parameters, returned in DECLARATORS:
        result = callbacks._read_declarator(text, name, parameter=parameter)
        observed = {
            "status": result["status"], "prototype": result.get("prototype_kind"),
            "inputs": tuple(p.get("c_type") for p in result.get("parameters", ())),
            "result": result.get("return_type"),
        }
        expected = {"status": status, "prototype": prototype, "inputs": parameters, "result": returned}
        checks.append({"name": text, "status": "PASS" if observed == expected else "FAIL",
                       "expected": expected, "observed": observed})

    components, _ = catalog.read_catalog(root, "acoustic:jansson")
    component = components[0]
    lookup = {eid: component.decode_entry(eid, row) for eid, row in component.entries.items()}
    named = {entry["name"]: (entry, placement) for entry, placement in lookup.values()}
    for symbol, expected_kind, expected_indirection, expected_factory in (
        ("json_get_alloc_funcs", "callback_pointer_cell", 1, False),
        ("json_set_alloc_funcs", "direct_callback_value", 0, True),
    ):
        entry, placement = named[symbol]
        slots = callbacks.callback_slots(entry, placement, lookup, project=project)
        by_name = {slot["c_name"]: slot for slot in slots}
        for parameter in ("malloc_fn", "free_fn"):
            result = by_name.get(parameter, {})
            observed = {"kind": result.get("slot_kind"), "indirection": result.get("indirection"),
                        "factory": result.get("factory_eligible")}
            expected = {"kind": expected_kind, "indirection": expected_indirection, "factory": expected_factory}
            checks.append({"name": symbol + ":" + parameter,
                           "source_id": entry["id"],
                           "status": "PASS" if observed == expected else "FAIL",
                           "expected": expected, "observed": observed})

    sources = [Path(callbacks.__file__).resolve(), Path(catalog.__file__).resolve(),
               Path(callbacks.adapters.__file__).resolve(), Path(callbacks.census.__file__).resolve(),
               root / "types/c_abi_types.py", root / "bindings/source/catalog/acoustic_jansson.lmx", Path(__file__).resolve()]
    inputs = {path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest() for path in sources}
    return {"format": "lmx.signature-callback-boundaries.v1",
            "status": "PASS" if all(check["status"] == "PASS" for check in checks) else "FAIL",
            "checks": checks, "count": len(checks), "inputs": inputs,
            "parser": "NOT_RUN", "translator": "NOT_RUN", "runtime": "NOT_RUN",
            "native_registration": "NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.project_root)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "checks": report["count"]}))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
