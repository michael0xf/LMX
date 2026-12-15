"""Record a narrow reading-link projection without claiming a full help render.

The native binding contracts, retained help index and previous source-scan
evidence remain unchanged. This module prepares bytes; it never writes files.
Its independent validator checks current projection inputs, published output
hashes and the preserved metadata boundary. The ordinary full-render checker
keeps its stricter, different meaning and is not bypassed by this receipt.
"""
from __future__ import annotations

from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath


CATALOG = "docs/core_catalog/"
INDEX = CATALOG + "bindings/index.json.gz"
REPORT = CATALOG + "bindings/verification/help_translations.json"
RECEIPT = CATALOG + "bindings/verification/reading_projection.json"
RETAINED_HELP = CATALOG + "bindings/help/index.json.gz"
NATIVE_REPORT = CATALOG + "bindings/verification/generation.json"
FORMAT = "lmx.reading-projection-receipt.v1"
STATUS = "HELP_HASHES_AFTER_SCOPED_READING_PROJECTION"
INPUT_PATHS = (
    CATALOG + "reading/topics.json",
    CATALOG + "tools/reading_links.py",
    CATALOG + "tools/reading_routes.py",
    CATALOG + "tools/reading_metadata.py",
    CATALOG + "tools/method_help.py",
    CATALOG + "tools/build_method_help.py",
    "tools/build_site_index.py",
)
_REPORT_MUTATIONS = {"status", "inputs", "outputs", "scope", "bilingual_generation", "reading_projection"}


def _digest(content):
    return hashlib.sha256(content).hexdigest()


def _json_bytes(value, *, pretty=False):
    options = {"ensure_ascii": False, "sort_keys": True}
    options.update({"indent": 2} if pretty else {"separators": (",", ":")})
    return (json.dumps(value, **options) + ("\n" if pretty else "")).encode("utf-8")


def _semantic_digest(value):
    return _digest(_json_bytes(value))


def _path(value):
    if (not isinstance(value, str) or not value or value.startswith("/") or
            any(part in {"", ".", ".."} for part in value.split("/")) or
            any(char in value for char in "\\?#%:\n\r\0")):
        raise ValueError("Expected a canonical repository-relative path: " + repr(value))
    return value


def _help_path(name):
    return name.startswith(CATALOG + "bindings/help/") and name.endswith(".md") and len(PurePosixPath(name).parts) == 5


def _compact_path(name):
    return name.startswith("html/operators/") and name.endswith(".md") and len(PurePosixPath(name).parts) == 3


def _document_bytes(files):
    result = {}
    for name, content in files.items():
        name = _path(name)
        if not (_help_path(name) or _compact_path(name)):
            raise ValueError("Reading metadata accepts only full-help or compact Markdown: " + name)
        if isinstance(content, str):
            content = content.encode("utf-8")
        if not isinstance(content, bytes):
            raise TypeError("Projected document must be bytes or text: " + name)
        result[name] = content
    return result


def _contracts(binding):
    return _semantic_digest({key: value for key, value in binding.items() if key != "generated_files"})


def _non_help_hashes(binding):
    return {name: digest for name, digest in binding["generated_files"].items()
            if not _help_path(CATALOG + name)}


def _report_key(name):
    return name[len(CATALOG):] if name.startswith(CATALOG) else "project:" + name


def _stable_report_fields(report):
    return {key: value for key, value in report.items() if key not in _REPORT_MUTATIONS}


def _restored_inputs(report, retained):
    values = dict(report["inputs"])
    for key, before in retained["input_overrides_before"].items():
        if before is None:
            values.pop(key, None)
        else:
            values[key] = before
    return values


def _restored_outputs(report, retained):
    values = dict(report["outputs"])
    values.update(retained["help_hashes"])
    values["bindings/index.json.gz"] = retained["binding_index_sha256"]
    return values


def _check_retained_boundary(binding, report, retained):
    if _contracts(binding) != retained["binding_contracts_sha256"]:
        raise ValueError("Reading projection cannot change binding contracts")
    if _semantic_digest(_non_help_hashes(binding)) != retained["non_help_generated_hashes_sha256"]:
        raise ValueError("Reading projection cannot change non-help generated hashes")
    if _semantic_digest(_stable_report_fields(report)) != retained["report_fields_sha256"]:
        raise ValueError("Previous translation coverage or preserved evidence changed")
    if _semantic_digest(_restored_inputs(report, retained)) != retained["report_inputs_sha256"]:
        raise ValueError("A retained input hash changed outside the reading projection")
    if _semantic_digest(_restored_outputs(report, retained)) != retained["report_outputs_sha256"]:
        raise ValueError("A retained output hash changed outside the reading projection")
    help_hashes = {name: digest for name, digest in binding["generated_files"].items()
                   if _help_path(CATALOG + name)}
    if help_hashes.keys() != retained["help_hashes"].keys():
        raise ValueError("Reading projection cannot add or remove full-help files")
    if any(report["outputs"].get(name) != digest for name, digest in help_hashes.items()):
        raise ValueError("Binding index and translation report disagree on a full-help hash")


def _retired_input_hashes(receipt):
    values = receipt.get("retired_inputs", {})
    if not isinstance(values, dict):
        raise ValueError("Retired projection inputs must retain their prior hashes")
    result = {}
    for name, digest in values.items():
        name = _path(name)
        if (not isinstance(digest, str) or len(digest) != 64 or
                any(character not in "0123456789abcdef" for character in digest)):
            raise ValueError("Invalid retired projection input hash: " + name)
        result[name] = digest
    if "retired_inputs" in receipt or "retired_inputs_sha256" in receipt:
        if receipt.get("retired_inputs_sha256") != _semantic_digest(result):
            raise ValueError("Retired projection input ledger hash differs")
    return result


def _check_retired_inputs(retirements, active_inputs, report, retained, exists):
    for name in retirements:
        if name in INPUT_PATHS or name in active_inputs or name in {INDEX, REPORT, RECEIPT}:
            raise ValueError("Retired projection input is still required: " + name)
        if exists(name):
            raise ValueError("Retired projection input still exists: " + name)
        key = _report_key(name)
        if key not in retained["input_overrides_before"]:
            raise ValueError("Retired input was not a prior projection input: " + name)
        before = retained["input_overrides_before"][key]
        if ((before is None and key in report["inputs"]) or
                (before is not None and report["inputs"].get(key) != before)):
            raise ValueError("Retired projection input does not restore its retained value: " + name)


def prepare_reading_metadata(project_root, replacements, *, additional_inputs=(), retired_inputs=()):
    """Return index/report/receipt bytes after a scoped Markdown projection.

    ``replacements`` maps repository paths to bytes or UTF-8 strings. It can
    include unchanged full-help and compact pages. On a subsequent invocation,
    the first retained render remains the baseline; the result is idempotent
    after the caller publishes both documents and these metadata outputs.
    ``retired_inputs`` explicitly removes absent prior projection inputs.
    Required inputs cannot retire. Their previous hashes remain in the receipt
    so a subsequent invocation can repeat or omit the same retirement list.
    """
    project = Path(project_root).resolve()
    documents = _document_bytes(replacements)
    index_bytes = (project / INDEX).read_bytes()
    report_bytes = (project / REPORT).read_bytes()
    binding = json.loads(gzip.decompress(index_bytes))
    report = json.loads(report_bytes)
    if report.get("format") != "lmx.method-help-translations-report.v2":
        raise ValueError("Unsupported retained method-help report")
    if report["outputs"].get("bindings/index.json.gz") != _digest(index_bytes):
        raise ValueError("Translation report does not identify the current binding index")
    contracts = _contracts(binding)
    if (report["inputs"].get("bindings/index.json.gz:contracts") != contracts or
            report["preserved"].get("bindings_index_except_generated_files_sha256") != contracts):
        raise ValueError("Translation report does not identify the retained binding contracts")
    previous_files = {}
    previous_inputs = {}
    retirements = {}

    def exists(name):
        path = project / name
        return path.exists() or path.is_symlink()

    if report.get("status") == STATUS:
        previous = json.loads((project / RECEIPT).read_bytes())
        if previous.get("format") != FORMAT:
            raise ValueError("Unsupported reading projection receipt")
        if previous["metadata_outputs"].get(REPORT) != _digest(report_bytes):
            raise ValueError("Previous reading receipt does not identify the translation report")
        if previous["metadata_outputs"].get(INDEX) != _digest(index_bytes):
            raise ValueError("Previous reading receipt does not identify the binding index")
        retained = deepcopy(previous["retained_render"])
        _check_retained_boundary(binding, report, retained)
        previous_files = dict(previous["projected_files"])
        previous_inputs = {_path(name): digest for name, digest in previous["inputs"].items()}
        retirements = _retired_input_hashes(previous)
        _check_retired_inputs(retirements, previous_inputs, report, retained, exists)
    elif report.get("status") == "HELP_OUTPUTS_MATCH_RETAINED_INPUTS":
        retained = {
            "translation_report_sha256": _digest(report_bytes),
            "binding_index_sha256": _digest(index_bytes),
            "binding_contracts_sha256": contracts,
            "non_help_generated_hashes_sha256": _semantic_digest(_non_help_hashes(binding)),
            "retained_help_index_sha256": report["inputs"]["bindings/help/index.json.gz"],
            "native_generation_report_sha256": report["preserved"].get("native_generation_report_sha256"),
            "help_hashes": {name: digest for name, digest in binding["generated_files"].items()
                            if _help_path(CATALOG + name)},
            "report_fields_sha256": _semantic_digest(_stable_report_fields(report)),
            "report_inputs_sha256": _semantic_digest(report["inputs"]),
            "report_outputs_sha256": _semantic_digest(report["outputs"]),
            "input_overrides_before": {},
            "status": report["status"],
            "bilingual_generation": deepcopy(report["bilingual_generation"]),
            "scope": deepcopy(report["scope"]),
        }
        _check_retained_boundary(binding, report, retained)
    else:
        raise ValueError("Unknown translation report status; reading projection cannot replace its evidence")

    required_inputs = set(INPUT_PATHS) | {_path(name) for name in additional_inputs}
    if required_inputs & {INDEX, REPORT, RECEIPT}:
        raise ValueError("Reading metadata outputs cannot be their own inputs")
    requested_retirements = {_path(name) for name in retired_inputs}
    if forbidden := (requested_retirements | set(retirements)) & required_inputs:
        raise ValueError("Retired projection input is still required: " + sorted(forbidden)[0])
    for name in sorted(requested_retirements):
        if name not in previous_inputs and name not in retirements:
            raise ValueError("Retired input was not a prior projection input: " + name)
        if exists(name):
            raise ValueError("Retired projection input still exists: " + name)
        key = _report_key(name)
        if key not in retained["input_overrides_before"]:
            raise ValueError("Retired input has no retained input boundary: " + name)
        if name in previous_inputs:
            retirements[name] = previous_inputs[name]
        before = retained["input_overrides_before"][key]
        if before is None:
            report["inputs"].pop(key, None)
        else:
            report["inputs"][key] = before
    input_names = sorted((required_inputs | set(previous_inputs)) - set(retirements))
    _check_retired_inputs(retirements, input_names, report, retained, exists)
    current_inputs = {name: _digest((project / name).read_bytes()) for name in input_names}
    for name, digest in current_inputs.items():
        key = _report_key(name)
        retained["input_overrides_before"].setdefault(key, report["inputs"].get(key))
        report["inputs"][key] = digest

    projected_files = dict(previous_files)
    projected_files.update({name: _digest(content) for name, content in documents.items()})
    projected_binding = deepcopy(binding)
    for name, digest in projected_files.items():
        if _help_path(name):
            key = name[len(CATALOG):]
            if key not in retained["help_hashes"]:
                raise ValueError("Cannot add an untracked full-help file through reading metadata: " + name)
            projected_binding["generated_files"][key] = digest
            report["outputs"][key] = digest
    projected_index_bytes = gzip.compress(_json_bytes(projected_binding), mtime=0)
    report["outputs"]["bindings/index.json.gz"] = _digest(projected_index_bytes)
    report["status"] = STATUS
    report["bilingual_generation"] = {
        **retained["bilingual_generation"],
        "status": "PREVIOUS_RENDER_RETAINED_WITH_SCOPED_READING_PROJECTION",
        "previous_status": retained["bilingual_generation"]["status"],
    }
    report["scope"] = {
        **retained["scope"],
        "implementation_lookup": "NOT_RUN_PREVIOUS_SOURCE_SCAN_EVIDENCE_RETAINED",
        "full_help_regeneration": "NOT_RUN",
        "reading_projection": "FULL_HELP_AND_COMPACT_READING_LINKS",
        "coverage": "PREVIOUS_RENDER_COUNTS_RETAINED_NOT_RECOUNTED",
    }
    report["reading_projection"] = {
        "receipt": RECEIPT[len(CATALOG):],
        "format": FORMAT,
        "validation": "SCOPED_HASHES_AND_UNCHANGED_CONTRACTS",
        "ordinary_full_render_check": "SEPARATE_NOT_CLAIMED",
    }
    _check_retained_boundary(projected_binding, report, retained)
    projected_report_bytes = _json_bytes(report, pretty=True)
    receipt = {
        "format": FORMAT,
        "status": "SCOPED_READING_METADATA_PROJECTED",
        "scope": {
            "full_help_regeneration": "NOT_RUN", "header_extraction": "NOT_RUN",
            "implementation_scan": "NOT_RUN", "native_compilation": "NOT_RUN", "runtime": "NOT_RUN",
            "binding_contracts": "UNCHANGED", "retained_help_index": "UNCHANGED",
            "coverage": "PREVIOUS_RENDER_EVIDENCE_RETAINED",
            "verification": "PROJECTION_INPUT_OUTPUT_HASHES_AND_PRESERVED_METADATA",
        },
        "retained_render": retained,
        "inputs": current_inputs,
        "retired_inputs": dict(sorted(retirements.items())),
        "retired_inputs_sha256": _semantic_digest(retirements),
        "projected_files": dict(sorted(projected_files.items())),
        "metadata_outputs": {INDEX: _digest(projected_index_bytes), REPORT: _digest(projected_report_bytes)},
        "counts": {
            "full_help_files": sum(_help_path(name) for name in projected_files),
            "compact_files": sum(_compact_path(name) for name in projected_files),
            "full_help_hashes_changed_from_retained_render": sum(
                projected_binding["generated_files"][name] != digest
                for name, digest in retained["help_hashes"].items()),
        },
    }
    return {INDEX: projected_index_bytes, REPORT: projected_report_bytes,
            RECEIPT: _json_bytes(receipt, pretty=True)}


def validate_reading_metadata(project_root, *, overlays=None):
    """Validate published or prepared bytes without rerunning historical scans.

    Overlay paths are repository-relative. The ordinary full-render check is
    deliberately unchanged: this validator proves only the receipt's stated
    boundary, while checking every current generated-file hash used by the
    adapter consistency gate.
    """
    project = Path(project_root).resolve()
    overlays = {_path(name): value.encode("utf-8") if isinstance(value, str) else value
                for name, value in (overlays or {}).items()}

    def read(name):
        name = _path(name)
        return overlays[name] if name in overlays else (project / name).read_bytes()

    def check(name, expected):
        if _digest(read(name)) != expected:
            raise ValueError("Reading projection hash differs: " + name)

    receipt = json.loads(read(RECEIPT))
    if receipt.get("format") != FORMAT:
        raise ValueError("Unsupported reading projection receipt")
    if set(receipt["metadata_outputs"]) != {INDEX, REPORT}:
        raise ValueError("Reading receipt has unexpected or recursive metadata outputs")
    if set(receipt["inputs"]) & {INDEX, REPORT, RECEIPT}:
        raise ValueError("Reading metadata outputs cannot be their own inputs")
    for name, expected in {**receipt["inputs"], **receipt["metadata_outputs"]}.items():
        check(name, expected)
    for name, expected in receipt["projected_files"].items():
        if not (_help_path(name) or _compact_path(name)):
            raise ValueError("Reading receipt includes an out-of-scope document: " + name)
        check(name, expected)
    binding = json.loads(gzip.decompress(read(INDEX)))
    report = json.loads(read(REPORT))
    if (report.get("status") != STATUS or
            report.get("reading_projection", {}).get("receipt") != RECEIPT[len(CATALOG):] or
            report.get("scope", {}).get("full_help_regeneration") != "NOT_RUN"):
        raise ValueError("Translation report does not declare the scoped reading projection")
    retained = receipt["retained_render"]
    _check_retained_boundary(binding, report, retained)
    retirements = _retired_input_hashes(receipt)
    _check_retired_inputs(
        retirements, receipt["inputs"], report, retained,
        lambda name: name in overlays or (project / name).exists() or (project / name).is_symlink())
    for name, expected in receipt["inputs"].items():
        if report["inputs"].get(_report_key(name)) != expected:
            raise ValueError("Translation report does not pin the projection input: " + name)
    check(RETAINED_HELP, retained["retained_help_index_sha256"])
    if retained["native_generation_report_sha256"] is not None:
        check(NATIVE_REPORT, retained["native_generation_report_sha256"])
    for name, expected in binding["generated_files"].items():
        check(CATALOG + name, expected)
    for name, expected in report["outputs"].items():
        check(CATALOG + name, expected)
    return {"status": "SCOPED_READING_METADATA_PASS", **receipt["counts"],
            "projection_inputs_checked": len(receipt["inputs"]),
            "generated_file_hashes_checked": len(binding["generated_files"]),
            "translation_output_hashes_checked": len(report["outputs"]),
            "binding_contracts": "UNCHANGED", "historical_source_scans": "NOT_RERUN",
            "ordinary_full_render_check": "NOT_CLAIMED"}
