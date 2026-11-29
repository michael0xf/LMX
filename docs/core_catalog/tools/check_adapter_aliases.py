#!/usr/bin/env python3
"""Boundary fixtures for conservative source typedef facts, not a C parser."""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import argparse
import json

import build_adapter_drafts as adapter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    outcomes = []

    def check(name, condition):
        outcomes.append({"name": name, "pass": bool(condition)})

    with TemporaryDirectory(prefix="lmx-typedef-fixtures-") as temporary:
        root = Path(temporary)
        root.joinpath("api.h").write_text('''
typedef unsigned long Count;
typedef Count Size;
extern "C" { typedef int Shared; }
static void worker(void) { typedef float Count; typedef int Local; }
static const char *example = "typedef signed char Spoof;";
#define DECLARE_BAD typedef float MacroSpoof;
typedef struct Thing { int field; } Thing;
#if PROFILE_A
typedef unsigned int Choice;
#else
typedef unsigned long Choice;
#endif
typedef Two One;
typedef One Two;
''')
        aliases = adapter.scalar_aliases(SimpleNamespace(info={"headers": ["api.h"]}), root)
        check("file_scope_and_C_linkage_only", set(aliases) == {"Count", "Size", "Shared", "Choice", "One", "Two"})
        spelling, proof = adapter.resolve_alias("const Size * const", aliases)
        check("chain_preserves_qualifier_levels", spelling == "const unsigned long * const" and len(proof) == 2)
        check("local_typedef_does_not_shadow_public_alias", aliases["Count"][0]["target"] == "unsigned long" and len(aliases["Count"]) == 1)
        spelling, proof = adapter.resolve_alias("Choice", aliases)
        check("conditional_alternatives_require_profile", spelling == "Choice" and proof[0]["status"] == "PROFILE_DEPENDENT")
        spelling, proof = adapter.resolve_alias("One", aliases)
        check("cycle_does_not_invent_type", spelling == "One" and proof[-1]["status"] == "CYCLIC_ALIAS")
        spelling, proof = adapter.resolve_alias("Missing", aliases)
        check("unknown_remains_unknown", spelling == "Missing" and proof == [])
        spelling, proof = adapter.resolve_alias("\\", aliases)
        check("metadata_punctuation_is_not_regex_replacement", spelling == "\\" and proof == [])
        spelling, proof = adapter.resolve_alias("void (*)(Count)", aliases)
        check("callback_signature_not_rewritten_by_scalar_scanner", spelling == "void (*)(Count)" and proof == [])
        check("source_provenance_and_conditions_retained", all("source" in row and "conditions" in row for rows in aliases.values() for row in rows))
        definition = {"name": "f", "classification": "function", "publish_candidate": True, "parameters": []}
        check("C99_empty_parentheses_do_not_prove_zero_arity", adapter.parameter_contract({**definition, "signature": "int f ( )"}) == "UNSPECIFIED_C99_REQUIRES_DEFINITION")
        check("C99_void_parameter_is_a_zero_argument_prototype", adapter.parameter_contract({**definition, "signature": "int f ( void )"}) == "SOURCE_PROTOTYPE_REQUIRES_SELECTED_ABI")
    result = {"status": "ALIAS_BOUNDARY_FIXTURES_PASS" if all(x["pass"] for x in outcomes) else "FAIL", "cases": outcomes,
              "scope": "host scanner boundary checks; not C AST, ABI or LMX execution"}
    if args.report:
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(result["status"] == "FAIL")


if __name__ == "__main__":
    main()
