"""Render existing documentation producers in an isolated process without writes.

The semantic producer's outputs are captured in memory. Its own renderer and
source checks are used; this is not a second implementation of the document.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
from unittest.mock import patch


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def render(root: Path, kind: str) -> dict:
    if kind == "grammar":
        module = load(root / "tools/build_docs.py", "lmx_document_grammar")
        data = json.loads((root / "provenance/grammar.json").read_text(encoding="utf-8"))
        return {f"docs/spec/LMX_grammar.{language}.md": module.render(data, language)
                for language in ("ru", "en")}
    module = load(root / "tools/build_semantics.py", "lmx_document_semantics")
    module.ROOT = root
    module.SOURCE_PATHS = {name: root / "provenance/semantics-sources" / f"{name}.txt"
                           for name in ("l1", "older")}
    outputs = {}

    def text_write(path, data, *args, **kwargs):
        relative = path.resolve().relative_to(root).as_posix()
        outputs[relative] = data
        return len(data)

    def bytes_write(path, data, *args, **kwargs):
        path.resolve().relative_to(root)
        return len(data)

    with patch.object(Path, "write_text", text_write), patch.object(Path, "write_bytes", bytes_write), \
            patch.object(Path, "mkdir", lambda *args, **kwargs: None):
        module.build(check=False)
    return {name: text for name, text in outputs.items()
            if name in {"docs/spec/LMX_semantics.ru.md", "docs/spec/LMX_semantics.en.md"}}


def main() -> int:
    root, kind, output = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()
    if not output.is_relative_to(root / "build2/lmx_dev"):
        raise ValueError("Document render output must be under build2/lmx_dev")
    try:
        result = {"result": "passed", "outputs": render(root, kind)}
    except Exception as error:
        result = {"result": "rejected", "message": str(error), "outputs": {}}
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return 0 if result["result"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
