#!/usr/bin/env python3
"""Rewrite published package spellings in doc sources (not binding tree coordinates)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from package_notation import PACKAGE_ROOTS, package_code, package_path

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
        "bindings/extensions",
        "bindings/index",
        "bindings/standard.lm2",
    }
    skip_names = frozenset({
        "standard.lm2",
    })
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


def main() -> int:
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