#!/usr/bin/env python3
"""Rewrite published package spellings in doc sources (not binding tree coordinates)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from package_notation import PACKAGE_ROOTS, package_code, package_path, rewrite_roots

ROOT = Path(__file__).resolve().parents[3]
LOG = ROOT / ".cursor/log"

# Examples that declare a local Structure whose name collides with a package root.
FILE_LOCAL_ROOTS: dict[str, tuple[str, ...]] = {
    "docs/core_catalog/examples/more_science_linear_neuron.lm3": ("net",),
    "docs/core_catalog/examples/more_science_two_stage_sigmoid.lm3": ("net",),
    "docs/core_catalog/examples/more_data_klib_string.lm3": ("text",),
    "docs/core_catalog/examples/more_data_stc_string_view.lm3": ("text",),
    "docs/core_catalog/examples/more_science_square_gradient.lm3": ("graph",),
    "docs/core_catalog/examples/more_systems_jpeg_blocks.lm3": ("io",),
    "docs/spec/LMX_semantics.ru.md": ("math",),
    "docs/spec/LMX_semantics.en.md": ("math",),
    "docs/spec/L2_L3_CODING_INSTRUCTION.md": ("math",),
    "docs/spec/L2_spec_ru.md": ("math",),
    "docs/spec/L2_spec_en.md": ("math",),
    "docs/spec/GENERIC_OPERATIONS.md": ("math",),
    "docs/spec/CORE.md": ("math",),
    "docs/spec/patterns/LMX_examples_and_analogies.ru.md": ("math", "result"),
    "docs/spec/patterns/LMX_regression_examples.to_fable.en.md": ("result", "control"),
    "docs/spec/comparision/haskell_comparision/R01_comparision.md": ("result",),
    "docs/spec/patterns/22_mediator_comparison.en.md": ("control",),
    "docs/spec/patterns/22_mediator_comparison.md": ("control",),
    "docs/spec/patterns/LMX_Design_Patterns19-23.en.md": ("control",),
    "docs/spec/patterns/LMX_Design_Patterns19-23.ru.md": ("control",),
    "docs/core_catalog/examples/more_data_gumbo_html.lm3": ("text",),
    "docs/core_catalog/bindings/help/documents_gumbo.md": ("text",),
    "docs/core_catalog/bindings/help/documents_gumbo.ru.md": ("text",),
    "docs/core_catalog/bindings/help/base_cmpfit.md": ("result",),
    "docs/core_catalog/bindings/help/base_cmpfit.ru.md": ("result",),
    "docs/core_catalog/bindings/help/graphics_msf_gif.md": ("result",),
    "docs/core_catalog/bindings/help/graphics_msf_gif.ru.md": ("result",),
    "docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md": ("message",),
    "docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md": ("message",),
    "docs/core_catalog/examples/more_data_dmtx_roundtrip.lm3": ("message",),
    "docs/core_catalog/examples/more_science_fit_calibration_line.lm3": ("result",),
    "docs/core_catalog/examples/more_systems_msf_gif_memory.lm3": ("result",),
}

JSON_STRING_KEYS = frozenset({
    "code", "symbol", "value_lmx", "valueNotation", "displayed", "path", "public_path",
    "alias_path", "binding_path",
})

FENCE = re.compile(r"^[ \t]{0,3}(\x60{3,}|~{3,})[ \t]*(lmx|lm2|lm3)(?:[ \t].*)?$", re.I)


def transform_text(text: str, *, local_roots: tuple[str, ...], shadow_toplevel: bool = True) -> str:
    return package_code(text, local_roots=local_roots, shadow_toplevel=shadow_toplevel)


def _adapter_package_file(rel: str) -> bool:
    return rel.startswith("docs/core_catalog/bindings/") and rel.endswith(".lm2") and "/help/" not in rel and not rel.endswith(".help.lm2")


def transform_markdown(text: str, *, local_roots: tuple[str, ...]) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    index = 0
    while index < len(lines):
        match = FENCE.match(lines[index].rstrip("\r\n"))
        if not match:
            out.append(lines[index])
            index += 1
            continue
        marker = match[1]
        out.append(lines[index])
        index += 1
        block: list[str] = []
        while index < len(lines):
            if re.fullmatch(
                r"[ \t]{0,3}" + re.escape(marker[0]) + "{" + str(len(marker)) + r",}[ \t]*[\r\n]*",
                lines[index],
            ):
                break
            block.append(lines[index])
            index += 1
        body = transform_text("".join(block), local_roots=local_roots)
        out.append(body)
        if index < len(lines):
            out.append(lines[index])
            index += 1
    return "".join(out)


def transform_json_value(key: str | None, value, local_roots: tuple[str, ...]):
    if isinstance(value, dict):
        roots = value.get("local_roots", local_roots)
        if isinstance(roots, list):
            roots = tuple(roots)
        return {k: transform_json_value(k, v, roots) for k, v in value.items()}
    if isinstance(value, list):
        return [transform_json_value(None, item, local_roots) for item in value]
    if isinstance(value, str) and key in JSON_STRING_KEYS:
        if key in {"binding_path", "public_path", "alias_path", "path", "symbol"}:
            return package_path(value)
        return package_code(value, local_roots=local_roots)
    return value


def collect_targets() -> list[Path]:
    patterns = [
        "docs/core_catalog/examples/**/*.lm3",
        "docs/spec/examples/**/*.lm3",
        "docs/core_catalog/signatures/examples/**/*",
        "docs/core_catalog/bindings/*.lm2",
        "docs/core_catalog/bindings/help/**/*.{md,lmx}",
        "docs/core_catalog/bindings/*.help.lm2",
        "docs/core_catalog/additions/**/*.md",
        "docs/core_catalog/*.md",
        "docs/short/**/*.md",
        "docs/spec/**/*.md",
        "docs/core_catalog/reading/content_b.json",
        "docs/core_catalog/help/group_examples.json",
        "docs/core_catalog/help/library_examples.json",
        "html/operators/**/*.{md,lmx}",
        "html/reading/**/*.{md,lmx}",
        "html/textbook/**/*.{md,lmx,lm2}",
    ]
    skip_parts = {
        "bindings/source",
        "bindings/index",
    }
    skip_names = frozenset()
    files: list[Path] = []
    for pattern in patterns:
        for path in ROOT.glob(pattern):
            if not path.is_file():
                continue
            rel = path.relative_to(ROOT).as_posix()
            if path.name in skip_names or any(part in rel for part in skip_parts):
                continue
            if rel.endswith("apply_package_notation_docs.py"):
                continue
            files.append(path)
    return sorted(set(files))


def _log_excerpt(before: str, after: str, *, limit: int = 40) -> str:
    import difflib

    lines = list(difflib.unified_diff(
        before.splitlines(keepends=True),
        after.splitlines(keepends=True),
        fromfile="before",
        tofile="after",
        n=2,
    ))
    if not lines:
        return "(no textual diff)\n"
    body = "".join(lines[2:]) if lines[:2] in (["--- before\n", "+++ after\n"],) else "".join(lines)
    trimmed = body.splitlines()
    if len(trimmed) > limit:
        body = "\n".join(trimmed[:limit]) + "\n... (truncated)\n"
    return body.strip() + "\n"


def migrate_typed_sources(catalog: Path) -> None:
    """Group the previous typed files by the first coordinate in the manifest."""
    directory = catalog / "bindings/typed"
    manifest = catalog / "help/typed_adapters.json"
    if not manifest.is_file():
        return
    rows = json.loads(manifest.read_text(encoding="utf-8"))
    files = {}
    for row in rows.values():
        package = row["path"].split("\\", 1)[0]
        name = row["file"]
        if files.setdefault(name, package) != package:
            raise ValueError("Multiple packages in " + name)
        row["file"] = package + ".lm2"
    if all(name == package + ".lm2" for name, package in files.items()):
        return
    headers, bodies = {}, {}
    # Retain the original package fields first when moving in another library.
    for name, package in sorted(files.items(), key=lambda pair: (Path(pair[0]).stem != pair[1], pair[0])):
        path = directory / name
        head, separator, body = path.read_text(encoding="utf-8").partition("\n" + package + ":\n")
        if not separator or any(not line.startswith("include: ") for line in head.strip().splitlines()):
            raise ValueError("Unexpected typed adapter header in " + name)
        if any(line.strip() and not line.startswith("    ") for line in body.splitlines()):
            raise ValueError("Unexpected typed adapter fields in " + name)
        headers.setdefault(package, set()).update(head.strip().splitlines())
        body = re.sub("^    ", "", body, flags=re.M)
        bodies.setdefault(package, []).append(rewrite_roots(body, {package: package}))
    targets = {package + ".lm2" for package in bodies}
    for name in targets - files.keys():
        if (directory / name).exists():
            raise ValueError("Typed adapter already exists: " + name)
    for package, fields in bodies.items():
        text = "\n".join(sorted(headers[package])) + "\n\n" + "---\n".join(fields)
        (directory / (package + ".lm2")).write_text(text, encoding="utf-8")
    manifest.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for name in files.keys() - targets:
        (directory / name).unlink()


def migrate_file_roots(catalog: Path) -> None:
    """Migrate authored sources. Generated packages are emitted by render_package.

    Capture extension names before removing wrappers. Fixture Structures are
    actual data and remain named fields of the file. Keep index coordinates
    separate from source expressions. A second run must leave them unchanged.
    """
    migrate_typed_sources(catalog)
    bindings = catalog / "bindings"
    extensions = bindings / "extensions"
    examples = catalog / "examples"
    names, files = {}, {}
    for path in [bindings / "standard.lm2", *sorted(extensions.glob("*.lm2"))]:
        text = path.read_text(encoding="utf-8")
        # Reads OLD text only: this one-time step strips the old wrappers named XNative: (--file-roots).
        # The Native suffix is not a rule for new roots; it is matched here and nowhere else.
        match = re.search(r"^(Standard|[A-Za-z0-9_]+Native):\n", text, re.M)
        if not match:
            continue
        root = match[1]
        if root in names:
            raise ValueError("Duplicate old adapter name " + root)
        names[root] = path.stem.lower()
        lines = text[match.end():].splitlines(keepends=True)
        if any(line.strip() and not line.startswith("    ") for line in lines):
            raise ValueError("Additional root declaration in " + str(path))
        files[path] = text[:match.start()] + "".join(line.removeprefix("    ") for line in lines)
    if not files:
        return

    old_names = {p.name: p.name.lower() for p in files if p.name != p.name.lower()}
    fixtures = {}
    for path in (examples / "fixtures").glob("*.lm3"):
        for root in re.findall(r"^(\w+):$", path.read_text(encoding="utf-8"), re.M):
            fixtures[root] = path.stem + "." + root + "\\"
    fixture_ref = re.compile(r"(?<![\w.\\])(" + "|".join(map(re.escape, fixtures)) + r")\\")
    for path in examples.glob("*.lm3"):
        files[path] = path.read_text(encoding="utf-8")
    for path, text in files.items():
        new = path.with_name(old_names.get(path.name, path.name))
        if new != path and new.exists() and not path.samefile(new):
            raise ValueError("Ambiguous file name " + str(new))
        for old, name in old_names.items():
            text = text.replace("/extensions/" + old, "/extensions/" + name)
        text = text.replace("L3 callers use Standard methods.", "L3 callers use standard.*.")
        text = rewrite_roots(text, names)
        text = fixture_ref.sub(lambda m: fixtures[m[1]], text)
        text = package_code(text, local_roots=FILE_LOCAL_ROOTS.get(path.relative_to(ROOT).as_posix(), ()))
        if new != path:
            path.rename(new)
        if text != new.read_text(encoding="utf-8"):
            new.write_text(text, encoding="utf-8")

    def update(value):
        if isinstance(value, list):
            for child in value:
                update(child)
        if not isinstance(value, dict):
            return
        for key, item in value.items():
            if key == "code":
                def spell(code):
                    code = fixture_ref.sub(lambda m: fixtures[m[1]], rewrite_roots(code, names))
                    return package_code(code, local_roots=value.get("local_roots", ()))
                value[key] = [spell(line) for line in item] if isinstance(item, list) else spell(item)
            elif key == "path" and isinstance(item, str) and item.startswith("docs/core_catalog/bindings/"):
                file = Path(item)
                if file.suffix == ".lm2" and file.parent.name in {"bindings", "extensions"}:
                    if value.get("line", 0) > 1:
                        value["line"] -= 1
                    value[key] = str(file.with_name(old_names.get(file.name, file.name)))
            else:
                update(item)

    for path in [catalog / "help/group_examples.json", *sorted((catalog / "reading").glob("content_*.json"))]:
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        update(data)
        if data != json.loads(original):
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    index = extensions / "README.ru.md"
    text = index.read_text(encoding="utf-8").replace("[Standard]", "[standard]")
    for old, new in old_names.items():
        text = text.replace(old, new).replace("[" + Path(old).stem + "]", "[" + Path(new).stem + "]")
    for old, new in names.items():
        text = text.replace("`" + old + "`", "`" + new + "`")
    index.write_text(text, encoding="utf-8")


def main() -> int:
    if sys.argv[1:] == ["--file-roots"]:
        migrate_file_roots(ROOT / "docs/core_catalog")
        return 0
    if sys.argv[1:]:
        raise SystemExit("usage: apply_package_notation_docs.py [--file-roots]")
    LOG.parent.mkdir(parents=True, exist_ok=True)
    changed: list[tuple[str, str]] = []
    for path in collect_targets():
        rel = path.relative_to(ROOT).as_posix()
        local_roots = FILE_LOCAL_ROOTS.get(rel, ())
        shadow_toplevel = not _adapter_package_file(rel)
        before = path.read_text(encoding="utf-8")
        after = before
        if path.suffix == ".json":
            data = json.loads(before)
            after = json.dumps(transform_json_value(None, data, local_roots), ensure_ascii=False, indent=2) + "\n"
        elif path.suffix in {".md", ".markdown"}:
            after = transform_markdown(before, local_roots=local_roots)
        else:
            after = transform_text(before, local_roots=local_roots, shadow_toplevel=shadow_toplevel)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed.append((rel, _log_excerpt(before, after)))
    if changed:
        import subprocess

        subprocess.run(
            [sys.executable, str(ROOT / "docs/core_catalog/tools/write_package_change_log.py")],
            cwd=ROOT,
            check=True,
        )
    print(f"changed {len(changed)} files; {LOG.relative_to(ROOT)} rewritten from git diff")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())