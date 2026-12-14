"""Attach verified LMX catalogue locations to methods without a call body.

These are descriptions of retained C declarations, not executable adapters.
Resolve them before rendering, from the same captured catalogue bytes that
the caller records as publication inputs.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import re

from build_c_catalog import NativeReader, Pool, catalog_dir, ident, read_component
from lmx_declarations import metadata_inspection_text


@dataclass(frozen=True)
class _CapturedCatalogue:
    path: Path
    content: bytes

    def read_text(self):
        return self.content.decode("utf-8")

    def __str__(self):
        return str(self.path)


def enrich_source_catalogue(records, catalogue, snapshots=None):
    """Return records with exact source-only ``source_catalogue`` locations.

    Apply after typed-adapter projection: a real body always takes precedence.
    ``snapshots``, when supplied, receives absolute Path -> captured bytes for
    the schema and every component needed by the remaining source-only rows.
    """
    catalogue = Path(catalogue).resolve()
    project = catalogue.parents[1]
    output = {eid: dict(record) for eid, record in records.items()}
    pending = defaultdict(list)
    for eid, record in output.items():
        record.pop("source_catalogue", None)
        if not record["available"]:
            if record["id"] != eid:
                raise ValueError("Source catalogue record identity differs from its key: " + eid)
            pending[record["component"]].append(record)
    if not pending:
        return output

    def capture(path):
        content = path.read_bytes()
        if snapshots is not None:
            previous = snapshots.setdefault(path, content)
            if previous != content:
                raise ValueError("Catalogue input changed during preparation: " + str(path))
        return _CapturedCatalogue(path, content)

    schema = capture(catalog_dir(catalogue) / "schema.lmx")
    models = Pool()
    for line in metadata_inspection_text(schema.read_text()).splitlines():
        if match := re.fullmatch(r"        @: m[0-9]+ (.*)", line):
            models.rows.append(NativeReader(match[1]).read())
    if not models.rows:
        raise ValueError("Missing source catalogue models: " + str(schema))

    for component, wanted in pending.items():
        source = capture(catalog_dir(catalogue) / (ident(component) + ".lmx"))
        parsed = read_component(source, models)
        if parsed.cid != component:
            raise ValueError("Source catalogue component mismatch: " + str(source))
        positions = defaultdict(list)
        for number, line in enumerate(metadata_inspection_text(source.read_text()).splitlines(), 1):
            if match := re.match(r"^        @: (capi_[A-Za-z0-9_]+) ", line):
                positions[match[1]].append(number)
        for record in wanted:
            eid = record["id"]
            if eid not in parsed.entries or len(positions[eid]) != 1:
                raise ValueError("Missing or duplicated source catalogue entry: " + eid)
            entry, _ = parsed.decode_entry(eid, parsed.entries[eid])
            if entry["name"] != record["symbol"] or entry["component"] != record["component"]:
                raise ValueError("Source catalogue method identity mismatch: " + eid)
            primary = entry["source"]
            surfaces = [primary] + [variant["source"] for variant in entry.get("declarations", ())]
            retained = {(location["path"], location["line"]) for location in surfaces}
            declarations = {(source["path"], source["line"])
                            for source in record.get("sources", ())
                            if source.get("role") == "native_declaration"}
            if (primary["path"], primary["line"]) not in declarations or not declarations <= retained:
                raise ValueError("Source catalogue C declaration mismatch: " + eid)
            # Argument evidence can legitimately point to private object
            # layouts or supplied implementations in other headers. Only
            # declaration/documentation surfaces assert where this C API is
            # declared; their catalogue identity must still agree exactly.
            headers = {location["path"] for location in record.get("sources", ())
                       if location.get("role") in {"native_declaration", "declaration_documentation",
                                                   "macro_declaration_documentation"}
                       and location.get("path", "").endswith((".h", ".h.in", ".h.generic"))}
            if not headers <= {location["path"] for location in surfaces}:
                raise ValueError("Source catalogue header mismatch: " + eid)
            record["source_catalogue"] = {
                "path": source.path.relative_to(project).as_posix(),
                "line": positions[eid][0],
                "role": "description",
            }
    return output
