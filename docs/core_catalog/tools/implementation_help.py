#!/usr/bin/env python3
"""Derived native implementation locations shared by all reference surfaces.

The retained help records remain inputs. This separate index records actual
source bodies and is never used to change native declarations or argument prose.
"""
from __future__ import annotations

from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import urlencode


FORMAT = "lmx.method-implementations.v1"
INDEX = Path("bindings/help/implementations.json.gz")
SOURCE_SUFFIXES = {".c", ".cpp", ".h", ".inc", ".inl"}
KINDS = {"c_source", "c_compatible_source", "c_macro_instantiation",
         "header_inline", "header_implementation", "header_macro"}


def digest(content):
    return hashlib.sha256(content).hexdigest()


def contract_digest(records):
    """Ignore rendered translations/types; bind locations to their C contracts."""
    contracts = {}
    for eid, record in sorted(records.items()):
        contracts[eid] = {
            "component": record["component"], "symbol": record["symbol"],
            "signature": record.get("signature"), "return_type": record.get("return_type"),
            "arguments": [(a.get("c_name"), a.get("c_type")) for a in record["arguments"]],
            "argument_contract": record.get("argument_contract"),
            "native_implementation": record.get("native_implementation"),
            "sources": sorted({(s["path"], s.get("line", 1))
                               for s in record.get("sources", []) if s.get("path")}),
        }
    return digest(json.dumps(contracts, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8"))


def repository_path(value):
    if not isinstance(value, str) or not value:
        raise ValueError("Invalid implementation repository path: " + repr(value))
    path = PurePosixPath(value)
    if ("\\" in value or path.is_absolute()
            or any(part in ("", ".", "..") for part in value.split("/"))):
        raise ValueError("Invalid implementation repository path: " + repr(value))
    return path


def source_path(value):
    path = repository_path(value)
    if (path.suffix.lower() not in SOURCE_SUFFIXES
            and not str(path).lower().endswith((".h.in", ".h.generic"))):
        raise ValueError("Invalid implementation source path: " + repr(value))
    return path


def is_header_source(path):
    return str(path).lower().endswith((".h", ".h.in", ".h.generic"))


def is_viewer_source(path):
    return (PurePosixPath(path).suffix.lower() in SOURCE_SUFFIXES | {".lmx", ".lm1", ".lm2", ".lm3"}
            or is_header_source(path))


def validate_location(location):
    source_path(location["path"])
    first, last = location.get("line"), location.get("end_line", location.get("line"))
    if (type(first) is not int or type(last) is not int or first < 1 or last < first
            or location.get("implementation_kind") not in KINDS
            or not isinstance(location.get("symbol"), str) or not location["symbol"]
            or not re.fullmatch(r"[0-9a-f]{64}", location.get("sha256", ""))):
        raise ValueError("Invalid implementation source location: " + repr(location))
    for proof in macro_bodies(location):
        source_path(proof["path"])
        if (type(proof.get("line")) is not int or proof["line"] < 1
                or not re.fullmatch(r"[0-9a-f]{64}", proof.get("sha256", ""))):
            raise ValueError("Invalid macro body source: " + repr(proof))


def macro_bodies(location):
    return [proof for proof in location.get("evidence", [])
            if proof.get("role") == "macro_body_definition"]


def published_locations(document):
    for locations in document["entries"].values():
        for location in locations:
            yield location
            yield from macro_bodies(location)


def coverage(entries):
    counts = Counter(methods=len(entries), methods_with_implementation=0,
                     methods_with_c_source=0, methods_with_header_fallback=0,
                     methods_with_c_compatible_source=0,
                     methods_with_c_macro_instantiation=0,
                     methods_with_source_variants=0, unresolved=0, locations=0)
    kinds = Counter()
    for locations in entries.values():
        counts["locations"] += len(locations)
        counts["methods_with_implementation"] += bool(locations)
        counts["methods_with_c_source"] += any(x["implementation_kind"] == "c_source" for x in locations)
        counts["methods_with_c_compatible_source"] += any(
            x["implementation_kind"] == "c_compatible_source" for x in locations)
        counts["methods_with_c_macro_instantiation"] += any(
            x["implementation_kind"] == "c_macro_instantiation" for x in locations)
        counts["methods_with_header_fallback"] += bool(locations) and all(
            x["implementation_kind"].startswith("header_") for x in locations)
        counts["methods_with_source_variants"] += len(locations) > 1
        counts["unresolved"] += not locations
        kinds.update(x["implementation_kind"] for x in locations)
    return {"counts": dict(counts), "location_kinds": dict(sorted(kinds.items())),
            "unresolved": [eid for eid, locations in sorted(entries.items()) if not locations],
            "execution": "NOT_RUN",
            "definition": "Locations identify retained source implementations. Platform variants are not a selected build profile. Header fallbacks contain an implementation, not merely a prototype. Unresolved methods are not assigned a guessed body."}


def prepare_index(project, records, components, revision):
    """Resolve once for a generation; consumers load the same captured result."""
    import source_implementations

    project = Path(project).resolve()
    resolver = source_implementations.SourceImplementationResolver(
        project, records, components=components, revision=revision)
    entries = {eid: resolver.resolve_entry(record) for eid, record in sorted(records.items())}
    for locations in entries.values():
        for location in locations:
            validate_location(location)
    files = dict(sorted(resolver.source_files.items()))
    snapshots = {}
    for name, expected in files.items():
        repository_path(name)
        path = project / name
        content = path.read_bytes()
        if digest(content) != expected:
            raise ValueError("Implementation source changed during resolution: " + name)
        snapshots[path] = content
    line_counts = {}
    for location in published_locations({"entries": entries}):
        name = location["path"]
        if name not in files or files[name] != location["sha256"]:
            raise ValueError("Implementation missing from its source manifest: " + name)
        if name not in line_counts:
            line_counts[name] = len(snapshots[project / name].splitlines())
        if location.get("end_line", location["line"]) > line_counts[name]:
            raise ValueError("Implementation line outside its source file: " + name)
    document = {"format": FORMAT, "records_sha256": contract_digest(records),
                "source_revision": revision, "entries": entries, "source_files": files,
                "methods": {eid: {"component": row["component"], "symbol": row["symbol"]}
                            for eid, row in sorted(records.items())},
                "resolver_sha256": digest(Path(source_implementations.__file__).read_bytes()),
                "coverage": coverage(entries), "resolution": resolver.report()}
    return document, snapshots


def load_index(catalog_root, records=None, *, required=False, verify_sources=True):
    root = Path(catalog_root).resolve()
    path = root / INDEX
    if not path.is_file():
        if required:
            raise ValueError("Implementation index needs generation: " + str(path))
        return None
    document = json.loads(gzip.decompress(path.read_bytes()))
    if document.get("format") != FORMAT:
        raise ValueError("Unsupported native implementation index")
    if records is not None and (document.get("records_sha256") != contract_digest(records)
                                or set(document["entries"]) != set(records)):
        raise ValueError("Implementation index does not match retained C contracts; regenerate method help")
    project = root.parents[1]
    for locations in document["entries"].values():
        for location in locations:
            validate_location(location)
    for location in published_locations(document):
        if document["source_files"].get(location["path"]) != location["sha256"]:
            raise ValueError("Implementation location differs from its source manifest: " + location["path"])
    if verify_sources:
        for name, expected in document["source_files"].items():
            repository_path(name)
            source = project / name
            if not source.is_file() or digest(source.read_bytes()) != expected:
                raise ValueError("Implementation source differs from its manifest: " + name)
    return document


def enrich_records(records, document):
    if document is None:
        return records
    if document["records_sha256"] != contract_digest(records) or set(records) != set(document["entries"]):
        raise ValueError("Implementation index does not match retained C contracts")
    return {eid: dict(record, implementation_locations=document["entries"][eid])
            for eid, record in records.items()}


def locations_for(document, record):
    """A selected library example must still identify the recorded operation."""
    eid = record["id"]
    if document["methods"].get(eid) != {"component": record["component"], "symbol": record["symbol"]}:
        raise ValueError("Implementation index does not match selected native method: " + eid)
    return document["entries"][eid]


def source_viewer_url(path, line, document_path, language="en", *, revision=None):
    """Source line N is viewer #line-N; page headings add no source offset."""
    candidate = repository_path(path)
    if candidate.suffix.lower() not in {".lmx", ".lm1", ".lm2", ".lm3"}:
        source_path(path)
    if type(line) is not int or line < 1:
        raise ValueError("Invalid source viewer line: " + repr(line))
    document = (document_path.as_posix() if hasattr(document_path, "as_posix")
                else str(document_path).replace("\\", "/"))
    reader = posixpath.relpath("html/read.html", posixpath.dirname(document))
    parameters = {"doc": path, "lang": "ru" if language.startswith("ru") else "en"}
    if revision is not None:
        if (not isinstance(revision, str) or not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]{0,199}", revision)
                or ".." in revision):
            raise ValueError("Invalid source viewer revision: " + repr(revision))
        parameters["ref"] = revision
    query = urlencode(parameters)
    return reader + "?" + query + "#line-" + str(line)


def viewer_url(location, document_path, language="en"):
    validate_location(location)
    return source_viewer_url(location["path"], location["line"], document_path, language)


def render_links(record, language="en", compact=False, *, adapter_link=""):
    if "implementation_locations" not in record:
        return ""
    locations = record["implementation_locations"]
    ru = language.startswith("ru")
    if not locations:
        return ""
    document = ("html/operators/method.md" if compact else
                "docs/core_catalog/" + record["help_file"])
    groups = [("c", [x for x in locations if x["implementation_kind"] == "c_source"]),
              ("cpp", [x for x in locations if x["implementation_kind"] == "c_compatible_source"]),
              ("macro", [x for x in locations if x["implementation_kind"] == "c_macro_instantiation"]),
              ("header", [x for x in locations if x["implementation_kind"].startswith("header_")])]
    lines = []

    def with_adapter(link, path):
        return link + (" · " + adapter_link if adapter_link and is_header_source(path) else "")

    for kind, rows in groups:
        if not rows:
            continue
        if kind == "header":
            title = "Реализация в заголовке" if ru else "Implementation in header"
        elif kind == "cpp":
            title = "Реализация C в исходном .cpp" if ru else "C implementation in original .cpp"
        elif kind == "macro":
            title = "Реализация через макрос" if ru else "Macro-generated implementation"
        else:
            title = "Реализация C" if ru else "C implementation"
        if len(rows) > 1:
            title += " — варианты исходников" if ru else " — source variants"
        paths = {PurePosixPath(row["path"]) for row in rows}
        links = []
        bodies = {}
        for location in rows:
            path = PurePosixPath(location["path"])
            for width in range(1, len(path.parts) + 1):
                suffix = path.parts[-width:]
                if sum(candidate.parts[-width:] == suffix for candidate in paths) == 1:
                    break
            name = "/".join(suffix)
            label = name.replace("[", "\\[").replace("]", "\\]") + ":" + str(location["line"])
            if location["symbol"] != record["symbol"]:
                original = location["symbol"].replace("[", "\\[").replace("]", "\\]")
                label += " (" + original + ")"
            if location["implementation_kind"] == "header_macro":
                label += " (макрос)" if ru else " (macro)"
            links.append(with_adapter("[" + label + "](" + viewer_url(location, document, language) + ")", path))
            for proof in macro_bodies(location):
                bodies.setdefault((proof["path"], proof["line"]), proof)
        for (path, line), proof in sorted(bodies.items()):
            label = ("тело макроса: " if ru else "macro body: ") + PurePosixPath(path).name + ":" + str(line)
            links.append(with_adapter("[" + label + "](" + source_viewer_url(path, line, document, language) + ")", path))
        if len(links) > 4:
            lines.append("<details>\n<summary>" + title + " (" + str(len(links)) + ")</summary>\n\n" +
                         "\n".join("- " + link for link in links) + "\n\n</details>")
        else:
            lines.append("**" + title + ":** " + " · ".join(links))
    return "\n\n".join(lines)
