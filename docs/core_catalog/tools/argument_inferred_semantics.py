#!/usr/bin/env python3
"""Propose bilingual argument meanings from native names, types and operations.

These are explicitly labelled inferences, not quotations from upstream manuals.
Only missing descriptions are proposed. Every row retains the exact native
declaration evidence, checked against the pinned source tree. Anonymous argN
formals may borrow names from a definition only after its complete ordered C
parameter vector matches; conflicting definitions remain anonymous.

The role data is deliberately readable and component-scoped. No rule infers
ownership, nullability, direction or measurement units from a pointer alone.
The ordinary help renderer never runs this collector or accesses the network.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re

from argument_documentation import _declarations, _pinned_files, _same_signature, _source_data, _substitute
from argument_help import enrich_argument_meanings
from argument_object_semantics import CONTRACTS, native_object_type


ROLE_DATA = Path(__file__).with_name("argument_inference_roles.json")
EXCLUDED_COMPONENTS = {"media:miniaudio"}
ANONYMOUS = re.compile(r"arg[1-9][0-9]*\Z")
QUALIFIERS = re.compile(r"\b(?:const|volatile|restrict|__restrict|__restrict__|XXH_RESTRICT)\b")


def rows(records):
    return records.values() if isinstance(records, dict) else records


def read_json(path):
    data = Path(path).read_bytes()
    return json.loads(gzip.decompress(data) if str(path).endswith(".gz") else data)


def clean_name(name):
    """Keep native words; strip only ordinary leading underscores."""
    return name.lstrip("_")


def type_base(ctype):
    return native_object_type(QUALIFIERS.sub(" ", ctype))


def name_words(value):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", value).strip("_").lower().split("_")


class Evidence:
    """Read only immutable vendored sources from the recorded source revision."""
    def __init__(self, project, revision):
        self.project = Path(project).resolve()
        if not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("An exact pinned source revision is required")
        self.revision = revision
        self.pinned = _pinned_files(self.project, revision)
        self.cache = {}

    def verify(self, relative):
        if relative not in self.cache:
            if relative not in self.pinned:
                raise ValueError("Inference evidence is absent from the pinned tree: " + relative)
            raw = (self.project / relative).read_bytes()
            blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
            if blob != self.pinned[relative]:
                raise ValueError("Inference evidence changed since pinned revision: " + relative)
            self.cache[relative] = hashlib.sha256(raw).hexdigest()
        return self.cache[relative]

    def source(self, relative, line, role, expected=None):
        digest = self.verify(relative)
        if expected and digest != expected:
            raise ValueError("Retained declaration digest no longer matches: " + relative)
        return {"path": relative, "line": line, "sha256": digest,
                "revision": self.revision, "role": role}

    def declaration(self, record):
        candidates = [source for source in record.get("sources", [])
                      if source.get("role") == "native_declaration"]
        if not candidates:
            return None
        original = candidates[0]
        result = self.source(original["path"], original["line"],
                             "inferred_role_native_declaration", original.get("sha256"))
        # Retained upstream commit URLs are already tied to this file's hash.
        if original.get("url"):
            result["url"] = original["url"]
        return result


def component_roots(record):
    result = set()
    for source in record.get("sources", []):
        path = source.get("path", "")
        match = re.match(r"(third_party/lmx_c99_compact/(?:vendor|extensions)/[^/]+/)", path)
        if match:
            result.add(match[1])
    return result


def pcre_substitutions(evidence, width, symbol):
    """Follow the actual PCRE2 width macros, not similarly named typedefs."""
    relative = "third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.generic"
    evidence.verify(relative)
    text = (evidence.project / relative).read_text()
    expected = "#define PCRE2_SUFFIX(a) PCRE2_GLUE(a,PCRE2_LOCAL_WIDTH)"
    if expected not in text or not re.search(r"#define\s+" + re.escape(symbol) +
                                            r"\s+PCRE2_SUFFIX\(" + re.escape(symbol) + r"_\)", text):
        return None
    replacements = {name: stem + width for name, stem in re.findall(
        r"#define\s+(pcre2_\w+)\s+PCRE2_SUFFIX\((pcre2_\w+_)\)", text)}
    for token, expression in (("PCRE2_UCHAR", "uint" + width + "_t"),
                              ("PCRE2_SPTR", "const uint" + width + "_t *"),
                              ("PCRE2_SIZE", "size_t")):
        replacements[token] = expression
    replacements["PCRE2_UCHAR" + width] = "uint" + width + "_t"
    replacements["PCRE2_SPTR" + width] = "const uint" + width + "_t *"
    if not re.search(r"typedef\s+uint" + width + r"_t\s+PCRE2_UCHAR" + width + r"\s*;", text):
        return None
    if not re.search(r"typedef\s+const\s+PCRE2_UCHAR" + width + r"\s*\*PCRE2_SPTR" + width + r"\s*;", text):
        return None
    if not re.search(r"#define\s+PCRE2_SIZE\s+size_t\b", text):
        return None
    proof = evidence.source(relative, 1 + text.count("\n", 0, text.index(expected)),
                            "verified_definition_width_macros")
    return replacements, proof


def recover_definition_names(records, evidence):
    """Return positional names only for a unique complete native definition."""
    groups = defaultdict(list)
    for record in rows(records):
        if record["component"] in EXCLUDED_COMPONENTS:
            continue
        if any(not arg.get("description") and ANONYMOUS.fullmatch(arg["c_name"])
               for arg in record.get("arguments", [])):
            groups[record["component"]].append(record)
    found = defaultdict(list)
    scanned = 0
    for component, records_in_component in sorted(groups.items()):
        targets = defaultdict(list)
        roots = set()
        for record in records_in_component:
            symbol, substitutions, extra = record["symbol"], {}, []
            if component == "knowledge_extra:pcre2":
                match = re.fullmatch(r"(pcre2_\w+)_(8|16|32)", symbol)
                if match:
                    mapping = pcre_substitutions(evidence, match[2], match[1])
                    if mapping:
                        symbol = match[1]
                        substitutions, proof = mapping
                        extra = [proof]
            targets[symbol].append((record, substitutions, extra))
            roots.update(component_roots(record))
        if not roots:
            continue
        symbol_bytes = re.compile(rb"\b(?:" + b"|".join(re.escape(s.encode()) for s in targets) + rb")\s*\(")
        for relative in sorted(evidence.pinned):
            if not any(relative.startswith(root) for root in roots):
                continue
            if not relative.endswith((".c", ".h", ".h.in", ".h.generic")):
                continue
            if re.search(r"/(?:test[^/]*|examples?|bench[^/]*)/", relative, re.I):
                continue
            data = (evidence.project / relative).read_bytes()
            if not symbol_bytes.search(data):
                continue
            evidence.verify(relative)
            scanned += 1
            for declaration in _declarations(_source_data(data), targets):
                if declaration["body"] is None:
                    continue
                for record, substitutions, extra in targets[declaration["symbol"]]:
                    comparable = [{**argument, "c_type": _substitute(argument["c_type"], substitutions)}
                                  for argument in record["arguments"]]
                    shapes = _same_signature(declaration["parts"], comparable, substitutions)
                    if not shapes or not all(name for name, _ in shapes):
                        continue
                    names = tuple(name for name, _ in shapes)
                    proof = evidence.source(relative, declaration["line"], "verified_named_definition")
                    found[record["id"]].append((names, proof, extra))
    recovered, conflicts = {}, []
    for entry_id, candidates in found.items():
        if len({item[0] for item in candidates}) != 1:
            conflicts.append(entry_id)
            continue
        names, proof, extra = candidates[0]
        recovered[entry_id] = {"names": names, "source": proof, "related_sources": extra}
    return recovered, {"files_scanned": scanned, "methods": len(recovered), "conflicts": sorted(conflicts)}


def compile_rules(data):
    if data.get("format") != "lmx.inferred-argument-roles.v1":
        raise ValueError("Unsupported inference role data")
    ids, compiled = set(), []
    for source in data["rules"]:
        rule = dict(source)
        if rule["id"] in ids:
            raise ValueError("Duplicate inference rule: " + rule["id"])
        ids.add(rule["id"])
        for language in ("en", "ru"):
            if not rule.get(language) or len(rule[language]) < 12:
                raise ValueError("A semantic rule requires substantive bilingual prose")
        for key in ("component", "symbol", "name", "base_type", "c_type"):
            if key in rule:
                rule[key + "_rx"] = re.compile(rule[key])
        if not any(key in rule for key in ("name", "base_type", "c_type")):
            raise ValueError("A semantic rule needs an argument selector")
        if rule.get("kind", "inferred_parameter_role").startswith("inferred_") is False:
            raise ValueError("Name/type rules must be labelled as inferences")
        compiled.append(rule)
    return compiled


def rule_meaning(record, argument, name, rules):
    values = {"component": record["component"], "symbol": record["symbol"],
              "name": clean_name(name), "base_type": type_base(argument["c_type"]) or "",
              "c_type": re.sub(r"\s+", " ", argument["c_type"]).strip()}
    for rule in rules:
        if all(key not in rule or rule[key + "_rx"].fullmatch(value)
               for key, value in values.items()):
            if rule["id"].startswith("pointer-name-") and "(" in argument["c_type"]:
                continue
            # A const pointee is not result storage. A double pointer may
            # legitimately receive a pointer to const data, so keep that
            # distinct from a pointer to a const scalar/array.
            if rule["id"] == "pointer-name-output":
                typ = argument["c_type"]
                if typ.count("*") == 1 and "const" in typ.split("*", 1)[0].split():
                    continue
                bare = re.sub(r"[\s*]+", " ", QUALIFIERS.sub("", typ)).strip()
                if not re.fullmatch(r"(?:(?:unsigned|signed) )?(?:(?:long )?(?:long|int|short|char|double)|"
                                    r"void|float|size_t|ptrdiff_t|u?int(?:8|16|32|64)_t|"
                                    r"u?int_(?:fast|least)(?:8|16|32|64)_t|u?[i]?\d+|"
                                    r"GL(?:u?byte|u?short|u?int|float|double)|q(?:7|15|31)_t)", bare):
                    continue
            return {"description": rule["en"], "description_ru": rule["ru"],
                    "meaning_kind": rule.get("kind", "inferred_parameter_role"),
                    "inference_rule": rule["id"],
                    **({"inference_evidence": rule["evidence"]} if rule.get("evidence") else {})}
    return None


def existing_object_contracts(evidence):
    """Reuse reviewed object facts, without changing the existing collector."""
    result = {}
    for component, types, relative, marker, en, ru in CONTRACTS:
        if component in EXCLUDED_COMPONENTS:
            continue
        relative = "third_party/lmx_c99_compact/" + relative
        evidence.verify(relative)
        text = (evidence.project / relative).read_text(errors="replace")
        if text.count(marker) != 1:
            raise ValueError("Reviewed object evidence changed: " + relative)
        source = evidence.source(relative, 1 + text.count("\n", 0, text.index(marker)),
                                 "reviewed_native_object_contract")
        for native_type in types:
            result[(component, native_type)] = {
                "description": en, "description_ru": ru,
                "meaning_kind": "inferred_native_type_role",
                "inference_rule": "reviewed-object:" + component + ":" + native_type,
                "related_sources": [source]}
    return result


def relational_meaning(record, argument, name, names):
    """Use an actual named relation in this signature, not an ordinal guess."""
    clean = clean_name(name)
    symbol, component = record["symbol"], record["component"]
    arguments = record["arguments"]
    position = next((i for i, item in enumerate(arguments) if item is argument), None)

    def meaning(en, ru, rule):
        return {"description": en, "description_ru": ru,
                "meaning_kind": "inferred_operation_role", "inference_rule": rule}

    # These two-argument DOM accessors have an object and one property value.
    # Multi-argument queries (namespaces, selectors, ranges) are not accessors.
    if component == "netsurf_extra:libdom" and len(arguments) == 2 and position == 1:
        match = re.search(r"_(get|set)_([a-z][a-z0-9_]+)$", symbol)
        if match and "_by_" not in match[2] and (type_base(arguments[0]["c_type"]) or "").startswith("dom_"):
            prop, action = match[2], match[1]
            if action == "get":
                return meaning(f"Value of the DOM `{prop}` property retrieved by this operation.",
                               f"Значение свойства DOM `{prop}`, получаемое операцией.", "dom-property-get")
            return meaning(f"Value assigned to the DOM `{prop}` property.",
                           f"Значение, присваиваемое свойству DOM `{prop}`.", "dom-property-set")
    if component == "databases:mongo_c_driver":
        if clean in {"key", "key_length", "keylen"} and symbol.startswith("bson_"):
            return meaning("Name of the BSON document field." if clean == "key" else "Length of the BSON field name.",
                           "Имя поля документа BSON." if clean == "key" else "Длина имени поля BSON.", "bson-field-key")
        if clean in {"value", "val"} and re.match(r"bson_(?:append_|array_builder_append_|vector_.*set)", symbol):
            return meaning("Value stored in the BSON field or vector element by this operation.",
                           "Значение, записываемое операцией в поле BSON или элемент вектора.", "bson-written-value")
        match = re.fullmatch(r"mcd_rpc_message_(?:set|(?:get)_)?(.+)", symbol)
        if match and clean in {"value", "length", "size"} and "rpc" in names:
            return meaning(f"Value for the MongoDB wire-message `{match[1]}` field.",
                           f"Значение поля `{match[1]}` сетевого сообщения MongoDB.", "mongo-wire-field")

    # Explicit source-name pair, e.g. src/srcSize or key/key_length. The C
    # pointer establishes no unit, direction or ownership; the names provide
    # the extent relation and units are intentionally unspecified.
    normalized = {re.sub(r"_", "", clean_name(n)).lower(): i for i, n in enumerate(names)}
    compact = re.sub(r"_", "", clean).lower()
    peer = None
    kind = None
    for suffix in ("capacity", "length", "count", "size", "len"):
        if compact.endswith(suffix) and len(compact) > len(suffix):
            stem = compact[:-len(suffix)]
            if stem in normalized and normalized[stem] != position:
                peer, kind = normalized[stem], suffix
                break
    if peer is None:
        for prefix in ("num", "count", "n"):
            if compact.startswith(prefix) and len(compact) > len(prefix) + 1:
                stem = compact[len(prefix):]
                choices = [stem, stem + "s", stem[:-1] if stem.endswith("s") else ""]
                matches = {normalized[item] for item in choices if item in normalized}
                if len(matches) == 1:
                    peer, kind = matches.pop(), "count"
                    break
    if peer is not None and kind:
        other = arguments[peer]
        # Limit size inference to actual arrays/buffers, never struct scalar
        # members or a same-spelled numeric variable.
        if "(" not in other["c_type"] and ("*" in other["c_type"] or "[" in other["c_type"]):
            other_name = names[peer]
            if kind == "capacity":
                return meaning(f"Available capacity of the `{other_name}` buffer.",
                               f"Доступная вместимость буфера `{other_name}`.", "named-buffer-capacity")
            if kind == "count":
                return meaning(f"Number of entries in `{other_name}`.",
                               f"Количество элементов `{other_name}`.", "named-entry-count")
            return meaning(f"Length or extent of the data referenced by `{other_name}`.",
                           f"Длина или размер данных, на которые ссылается `{other_name}`.", "named-data-length")
    return None


def infer_one(record, argument, name, rules, object_facts, names=None):
    # Specific operation/argument rules precede neutral object-kind fallbacks.
    contextual = relational_meaning(record, argument, name, names or [a["c_name"] for a in record["arguments"]])
    if contextual:
        return contextual
    result = rule_meaning(record, argument, name, rules)
    if result:
        return result
    return deepcopy(object_facts.get((record["component"], type_base(argument["c_type"]))))


def collect_inferred_meanings(project_root, records, revision, data=None, *, recover_names=True):
    evidence = Evidence(project_root, revision)
    rules = compile_rules(data or read_json(ROLE_DATA))
    objects = existing_object_contracts(evidence)
    recovery, recovery_report = recover_definition_names(records, evidence) if recover_names else ({}, {})
    output, counts, rule_counts, kinds, unresolved = {}, Counter(), Counter(), Counter(), []
    recovered_arguments = 0
    for record in rows(records):
        if record["component"] in EXCLUDED_COMPONENTS:
            continue
        missing = [(i, arg) for i, arg in enumerate(record.get("arguments", [])) if not arg.get("description")]
        if not missing:
            continue
        source = None
        named = recovery.get(record["id"])
        names = [named["names"][i] if named and ANONYMOUS.fullmatch(argument["c_name"])
                 else argument["c_name"] for i, argument in enumerate(record["arguments"])]
        for index, argument in missing:
            original = argument["c_name"]
            use_definition = bool(named and ANONYMOUS.fullmatch(original))
            name = named["names"][index] if use_definition else original
            meaning = infer_one(record, argument, name, rules, objects, names)
            if not meaning:
                unresolved.append({"id": record["id"], "component": record["component"],
                                   "symbol": record["symbol"], "c_name": original,
                                   "resolved_name": name, "c_type": argument["c_type"]})
                continue
            if source is None:
                source = evidence.declaration(record)
            if source is None:
                continue
            meaning["source"] = {**source, "inference_rule": meaning["inference_rule"],
                                 "inference_name": name}
            meaning["inference_name"] = name
            for hint in meaning.pop("inference_evidence", []):
                evidence.verify(hint["path"])
                text = (evidence.project / hint["path"]).read_text(errors="replace")
                if text.count(hint["marker"]) != 1:
                    raise ValueError("Inferred role evidence is missing or ambiguous: " + hint["path"])
                proof = evidence.source(hint["path"], 1 + text.count("\n", 0, text.index(hint["marker"])),
                                        "inferred_role_implementation_evidence")
                meaning.setdefault("related_sources", []).append(proof)
            if use_definition:
                related = meaning.setdefault("related_sources", [])
                related.extend([named["source"], *named["related_sources"]])
                meaning["meaning_kind"] = "inferred_definition_role"
                recovered_arguments += 1
            output.setdefault(record["id"], {})[original] = meaning
            counts[record["component"]] += 1
            rule_counts[meaning["inference_rule"]] += 1
            kinds[meaning["meaning_kind"]] += 1
    report = {"format": "lmx.inferred-argument-help-report.v1", "source_revision": revision,
              "methods": len(output), "arguments": sum(counts.values()),
              "by_component": dict(sorted(counts.items())), "by_rule": dict(sorted(rule_counts.items())),
              "by_meaning_kind": dict(sorted(kinds.items())), "rules": len(rules),
              "definition_recovery": {**recovery_report, "used_arguments": recovered_arguments},
              "remaining": len(unresolved), "excluded_components": sorted(EXCLUDED_COMPONENTS),
              "source_files": len(evidence.cache),
              "role_data_sha256": hashlib.sha256(json.dumps(data or read_json(ROLE_DATA), sort_keys=True).encode()).hexdigest()}
    return output, report, unresolved, recovery


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--skip-definition-recovery", action="store_true")
    options = parser.parse_args()
    project = options.project_root.resolve()
    root = project / "docs/core_catalog/bindings"
    records = read_json(root / "help/index.json.gz")["entries"]
    records = enrich_argument_meanings(records, read_json(root / "argument_help_sources.json.gz"))
    revision = read_json(root / "method_help_sources.json")["source_revision"]
    result, report, unresolved, recovery = collect_inferred_meanings(
        project, records, revision, recover_names=not options.skip_definition_recovery)
    report["input_sha256"] = {str(path.relative_to(project)): hashlib.sha256(path.read_bytes()).hexdigest()
                               for path in (root / "help/index.json.gz", root / "argument_help_sources.json.gz",
                                            root / "method_help_sources.json", ROLE_DATA)}
    options.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, document in (("proposal.json", result), ("report.json", report),
                               ("remaining.json", unresolved), ("definition-names.json", recovery)):
        (options.output_dir / filename).write_text(json.dumps(document, ensure_ascii=False,
                                                              sort_keys=True, indent=2) + "\n")
    print(f"Inferred argument meanings: {report['arguments']} in {report['methods']} methods; "
          f"{report['remaining']} gaps remain outside excluded components")


if __name__ == "__main__":
    main()
