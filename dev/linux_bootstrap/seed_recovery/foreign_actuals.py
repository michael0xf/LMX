"""Fixed foreign scalar actuals and pointer offsets for the historical seed.

The maintained source stays unchanged. This projection runs before
seed_spelling.normalize on a staged source path, whose sibling l1src contains
the generated ABI of the same stage. Only the reviewed source and contract
hashes are admitted: 31 direct actuals, 25 nested actuals, one size_t sum,
and three size_t pointer offsets. This is not a general cast rewrite.
"""
from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path
import re


P0_PARSER_SHA256 = "51b2bca31b1ad8be102b9596953db9e305b97cc10f4aad63945621dcc62684fd"
CONTRACT = Path(__file__).with_name("foreign_actuals_contract.json")
CONTRACT_SHA256 = "77afc85a207830d9828923f4331fb813ebb55849cccf9d93ed5e4c1626b1ca60"
SITE_COUNT = 31
NESTED_SITE_COUNT = 25
NESTED_SUM_COUNT = 1
POINTER_OFFSET_COUNT = 3
SCALARS = frozenset(("size_t", "int", "unsigned", "char", "long", "ulong"))


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _field_declaration(abi: str, record: str, field: str) -> str:
    # The current ABI emits each struct as one explicitly closed L1 block.
    # Match its declaration, excluding comments, rather than a word occurring
    # elsewhere in the file or another record's field with the same name.
    pattern = r"^struct:\s+" + re.escape(record) + r"\s*\n(.*?)^end:\s+" + re.escape(record) + r"\s*$"
    blocks = re.findall(pattern, abi, flags=re.M | re.S)
    if len(blocks) != 1:
        raise ValueError(f"foreign actual projection needs exactly one {record} ABI record")
    declarations = [line.split("#", 1)[0].strip() for line in blocks[0].splitlines()]
    selected = [line for line in declarations if re.search(r"\b" + re.escape(field) + r"\b", line)]
    if len(selected) != 1:
        raise ValueError(f"foreign actual projection needs exactly one {record}.{field} ABI field")
    return selected[0]


def _field_premise(abi: str, record: str, field: str, scalar: str) -> None:
    if re.fullmatch(re.escape(scalar) + r":\s+" + re.escape(field), _field_declaration(abi, record, field)) is None:
        raise ValueError(f"foreign actual projection needs {record}.{field} declared as {scalar}")


def _excerpt(source: bytes, note: dict) -> str:
    start, length = note["offset"], note["length"]
    text = source[start:start + length].decode("utf-8")
    if text != note["text"]:
        raise ValueError("foreign actual contract differs from its source excerpt")
    return text


def _nested_premise(abi: str, actual: str, variable: str, record: str, scalar: str,
                    chain: list[dict], checked_fields: set) -> None:
    parts = actual.split("\\")
    if parts[0] != variable or len(parts) != len(chain) + 1 or len(chain) < 2:
        raise ValueError("nested foreign actual differs from its reviewed complete member path")
    expected_record = record
    for index, item in enumerate(chain):
        field = parts[index + 1]
        if item["abi"] != "l1src/p0.h.lm1" or item["record"] != expected_record or item["field"] != field:
            raise ValueError("nested foreign actual does not follow its reviewed ABI record chain")
        if index + 1 == len(chain):
            if item["type"] != scalar or item["pointer_depth"] != 0 or item["declaration"] != scalar + ": " + field:
                raise ValueError("nested foreign actual leaf is not the original formal's scalar type")
            premise = (expected_record, field, scalar)
            if premise not in checked_fields:
                _field_premise(abi, expected_record, field, scalar)
                checked_fields.add(premise)
        else:
            expected_declaration = "@: " + item["type"] + " " + field
            if item["pointer_depth"] != 1 or item["declaration"] != expected_declaration:
                raise ValueError("nested foreign actual intermediate is not one declared record pointer")
            premise = (expected_record, field, "@" + item["type"])
            if premise not in checked_fields:
                if _field_declaration(abi, expected_record, field) != expected_declaration:
                    raise ValueError("nested foreign actual intermediate ABI pointer declaration changed")
                checked_fields.add(premise)
            expected_record = item["type"]


def project(source_text: str, source_path: str | Path) -> tuple[str, dict]:
    path = Path(source_path)
    if path.name != "p0_parser.lm2":
        return source_text, {}
    source_bytes = source_text.encode("utf-8")
    source_hash = _sha(source_bytes)
    if source_hash != P0_PARSER_SHA256:
        raise ValueError("p0_parser source differs from the reviewed foreign-actual projection")
    path = path.resolve(strict=True)
    if path.parent.name != "l2src" or path.parent.parent.name != "src":
        raise ValueError("foreign actual projection needs the staged src/l2src/p0_parser.lm2 path")
    if _sha(path.read_bytes()) != source_hash:
        raise ValueError("supplied parser text differs from its staged source file")
    abi_path = path.parent.parent / "l1src/p0.h.lm1"
    abi_bytes = abi_path.read_bytes()
    abi_text, abi_hash = abi_bytes.decode("utf-8"), _sha(abi_bytes)
    contract_bytes = CONTRACT.read_bytes()
    if _sha(contract_bytes) != CONTRACT_SHA256:
        raise ValueError("foreign scalar contract differs from the reviewed fixed inventory")
    contract = json.loads(contract_bytes)
    if (contract["source_sha256"] != source_hash or len(contract["sites"]) != SITE_COUNT
            or len(contract["nested_actuals"]) != NESTED_SITE_COUNT
            or len(contract["nested_sums"]) != NESTED_SUM_COUNT
            or len(contract["pointer_offsets"]) != POINTER_OFFSET_COUNT):
        raise ValueError("foreign scalar contract is not the reviewed 31-direct/25-nested/1-sum/3-offset inventory")
    sites = [dict(site, kind="scalar_actual") for site in contract["sites"]]
    sites += [dict(site, kind="nested_scalar_actual") for site in contract["nested_actuals"]]
    sites += [dict(site, kind="nested_scalar_sum") for site in contract["nested_sums"]]
    sites += [dict(site, kind="pointer_offset") for site in contract["pointer_offsets"]]
    sites.sort(key=lambda site: site["actual"]["offset"])
    parts, changes, reverse = [], [], []
    cursor, adjustment = 0, 0
    checked_fields = set()
    for site in sites:
        actual = site["actual"]
        record, variable, scalar = (site[key] for key in ("record_type", "record_variable", "field_type"))
        field = site.get("field")
        if scalar not in SCALARS:
            raise ValueError("foreign scalar contract is not an approved scalar conversion")
        declaration = _excerpt(source_bytes, site["record_declaration"])
        if re.fullmatch(r"c\." + re.escape(record) + r"@:\s+" + re.escape(variable), declaration) is None:
            raise ValueError("foreign actual contract needs an explicit one-level pointer to its ABI record")
        before = _excerpt(source_bytes, actual)
        nested = site["kind"] in ("nested_scalar_actual", "nested_scalar_sum")
        if not nested and before != variable + "\\" + field:
            raise ValueError("foreign actual contract is not a whole direct field actual")
        if site["kind"] != "pointer_offset":
            formal = site["formal"]
            if formal["type"] != scalar or formal["pointer_depth"] != 0:
                raise ValueError("foreign actual contract is not an identity scalar conversion")
            formal_text = _excerpt(source_bytes, formal["declaration"])
            if re.fullmatch(re.escape(scalar) + r":\s+" + re.escape(formal["name"]), formal_text) is None:
                raise ValueError("foreign actual contract differs from the callee's scalar formal")
        else:
            base = site["pointer_base"]
            if scalar != "size_t" or base["type"] != "char" or base["pointer_depth"] != 1 or site["operator"] != "+":
                raise ValueError("pointer offset contract needs char pointer plus its declared size_t field")
            base_text = _excerpt(source_bytes, base["declaration"])
            if re.fullmatch(r"char@:\s+" + re.escape(base["name"]), base_text) is None:
                raise ValueError("pointer offset contract differs from its explicit pointer declaration")
            expression = _excerpt(source_bytes, site["pointer_expression"])
            if re.fullmatch(re.escape(base["name"]) + r"\s+\+\s+" + re.escape(before), expression) is None:
                raise ValueError("pointer offset contract is not the selected pointer-plus-field expression")
            if actual["offset"] != site["pointer_expression"]["offset"] + len(expression.encode("utf-8")) - actual["length"]:
                raise ValueError("pointer offset contract does not select its expression's right operand")
        if site["kind"] == "nested_scalar_actual":
            _nested_premise(abi_text, before, variable, record, scalar, site["field_chain"], checked_fields)
        elif site["kind"] == "nested_scalar_sum":
            terms = site["terms"]
            if scalar != "size_t" or site["operator"] != "+" or len(terms) != 2:
                raise ValueError("nested sum contract is not the reviewed sum of two size_t fields")
            left, right = (_excerpt(source_bytes, term["actual"]) for term in terms)
            if before != left + " + " + right or terms[0]["actual"]["offset"] != actual["offset"]:
                raise ValueError("nested sum contract no longer selects exactly its two member operands")
            if terms[1]["actual"]["offset"] != actual["offset"] + len((left + " + ").encode()):
                raise ValueError("nested sum right operand position differs")
            for term, text in zip(terms, (left, right)):
                _nested_premise(abi_text, text, variable, record, scalar, term["field_chain"], checked_fields)
        else:
            premise = (record, field, scalar)
            if premise not in checked_fields:
                _field_premise(abi_text, record, field, scalar)
                checked_fields.add(premise)
        start, length = actual["offset"], actual["length"]
        if start < cursor:
            raise ValueError("foreign actual contract sites overlap or are out of order")
        wrapped = "(" + before + ")" if site["kind"] == "nested_scalar_sum" else before
        after = "(cast: (" + scalar + ") " + wrapped + ")"
        after_bytes = after.encode("utf-8")
        parts.extend((source_bytes[cursor:start], after_bytes))
        reverse.append((start + adjustment, after_bytes, before.encode("utf-8")))
        adjustment += len(after_bytes) - length
        cursor = start + length
        change = {"kind": site["kind"], "offset": start, "length": length, "line": actual["line"], "column": actual["column"],
                  "before": before, "after": after, "caller": site["caller"],
                  "record_declaration": site["record_declaration"],
                  "reason": "the frozen seed cannot infer this same-type foreign scalar value"}
        if nested:
            change["abi_sha256"] = abi_hash
            if site["kind"] == "nested_scalar_actual":
                change["abi_field_chain"] = site["field_chain"]
            else:
                change.update(terms=site["terms"], operator="+", field_type=scalar)
        else:
            change["abi_premise"] = {"record": record, "field": field, "type": scalar, "sha256": abi_hash}
        if site["kind"] != "pointer_offset":
            change.update(callee=site["callee"], argument=site["argument"], formal=site["formal"])
        else:
            change.update(pointer_base=site["pointer_base"], pointer_expression=site["pointer_expression"], operator=site["operator"])
        changes.append(change)
    parts.append(source_bytes[cursor:])
    projected_bytes = b"".join(parts)
    restored = bytearray(projected_bytes)
    for start, after, before in reversed(reverse):
        if restored[start:start + len(after)] != after:
            raise ValueError("foreign actual reverse projection lost a selected site")
        restored[start:start + len(after)] = before
    projected = projected_bytes.decode("utf-8")
    if bytes(restored) != source_bytes or projected.count("\n") != source_text.count("\n"):
        raise ValueError("foreign actual projection changed unrelated source bytes")
    receipt = {
        "scope": "one historical seed hop; fixed 31 direct/25 nested/1 sum scalar actuals and 3 pointer offsets in p0_parser",
        "source": str(path), "source_sha256": source_hash,
        "projected_sha256": _sha(projected_bytes),
        "contract": {"path": str(CONTRACT), "sha256": _sha(contract_bytes)},
        "abi": {"path": str(abi_path), "sha256": abi_hash, "verified_field_premises": len(checked_fields)},
        "offset_unit": "UTF-8 byte",
        "changes": changes,
        "all_other_bytes_unchanged": True, "line_count_equal": True,
        "canonical_source_modified": False,
        "patch": "".join(difflib.unified_diff(source_text.splitlines(True), projected.splitlines(True),
                                               "a/recovery-input/p0_parser.lm2", "b/recovery-input/p0_parser.lm2")),
    }
    return projected, receipt
