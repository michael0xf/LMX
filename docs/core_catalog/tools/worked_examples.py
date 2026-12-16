#!/usr/bin/env python3
"""Authored C99/LMX scenarios shared by both languages and reference layouts.

Code belongs to the standalone source files. Registries contain only prose,
method associations and reproducible native build instructions.
"""
from __future__ import annotations

from collections import defaultdict
import gzip
import json
from pathlib import Path
from package_notation import package_path
import re

from implementation_help import repository_path, source_viewer_url


REGISTRIES = (
    "help/worked_data.json", "help/worked_systems.json", "help/worked_science.json",
    "help/worked_more_data.json", "help/worked_more_systems.json", "help/worked_more_science.json",
)
SOURCE_ROOT = Path("docs/core_catalog/examples")


def lmx_support(project, path, read):
    """Read authored adapters/fixtures, without treating generated C doors as calls.

    A library binding contains every native symbol in that library. Counting it
    as evidence would hide a missing call in the example. Only explicitly
    included, handwritten extensions and data fixtures belong to this closure.
    """
    project = Path(project).resolve()
    pending = [path]
    seen = {path.resolve()}
    sources = {}
    while pending:
        source = pending.pop()
        text = read(source).decode("utf-8")
        for line in text.splitlines():
            if not line.lstrip().startswith("include:"):
                continue
            for name in re.findall(r'"([^"\n]+)"', line):
                if Path(name).suffix not in (".lm2", ".lm3", ".lmx"):
                    continue
                target = (source.parent / name).resolve()
                if not target.is_relative_to(project) or not target.is_file():
                    raise ValueError("Missing or outside LMX include: " + str(target))
                relative = target.relative_to(project)
                authored = (relative == Path("docs/core_catalog/bindings/standard.lm2")
                            or relative.is_relative_to("docs/core_catalog/bindings/extensions")
                            or relative.is_relative_to(SOURCE_ROOT / "fixtures"))
                if authored and target not in seen:
                    seen.add(target)
                    sources[relative.as_posix()] = read(target).decode("utf-8")
                    pending.append(target)
    return sources


def load_examples(catalog_root, records=None, snapshots=None, *, verify_native_sources=True):
    root = Path(catalog_root).resolve()
    project = root.parents[1]
    seen = set()
    examples = []
    bindings_path = root / "bindings/index.json.gz"
    bindings = (json.loads(gzip.decompress(bindings_path.read_bytes())).get("entries", {})
                if records is not None and bindings_path.is_file() else {})

    def read(path):
        content = path.read_bytes()
        if snapshots is not None:
            snapshots[path] = content
        return content

    for registry in REGISTRIES:
        path = root / registry
        if not path.is_file():
            continue
        rows = json.loads(read(path))
        if not isinstance(rows, list):
            raise ValueError("Expected a list of worked examples: " + registry)
        for row in rows:
            ident = row.get("id")
            if not isinstance(ident, str) or not re.fullmatch(r"[a-z0-9]+(?:[-_][a-z0-9]+)*", ident) or ident in seen:
                raise ValueError("Invalid or repeated worked example ID: " + repr(ident))
            seen.add(ident)
            for language in ("ru", "en"):
                prose = row.get(language)
                title = row.get("title", {}).get(language)
                if (not isinstance(prose, list) or len(prose) != 2
                        or any(not isinstance(s, str) or not s.strip() for s in prose)
                        or not isinstance(title, str) or not title.strip()):
                    raise ValueError("Missing bilingual example prose: " + ident)
            source_bytes = {}
            source_paths = {}
            for key, suffix in (("c99", ".c"), ("lmx", ".lm3")):
                relative = Path(repository_path(row.get(key)))
                if relative.parent != SOURCE_ROOT or relative.suffix != suffix or relative.stem != ident:
                    raise ValueError("Unexpected worked example source: " + str(relative))
                data = read(project / relative)
                if not data.endswith(b"\n") or b"\r" in data or b"\x00" in data:
                    raise ValueError("Expected UTF-8 source with LF endings: " + str(relative))
                source_bytes[key] = data.decode("utf-8")
                source_paths[key] = (project / relative).resolve()
            support = lmx_support(project, source_paths["lmx"], read)
            for name, content in [(row["lmx"], source_bytes["lmx"]), *support.items()]:
                if Path(name).suffix != ".lm3":
                    continue
                # Ignore quoted text and comments: these are ordinary L3 data.
                code = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|(?m:#(?:[ \t]|$)[^\n]*)', "", content)
                if re.search(r"(?<!\w)(?:c|py)\.", code):
                    raise ValueError("L3 example must use LMX adapters: " + name)
            if not re.search(r"\bmain\s*\(\s*void\s*\)", source_bytes["c99"]):
                raise ValueError("C99 example has no complete main(void): " + ident)
            if not re.search(r"\bassert\s*\(", source_bytes["c99"]):
                raise ValueError("C99 example must check its result: " + ident)
            method = row.get("method")
            methods = list(dict.fromkeys([method, *row.get("methods", [])]))
            if records is not None:
                for eid in methods:
                    record = records.get(eid)
                    if not record or not record.get("available"):
                        raise ValueError("Example needs an available adapter: " + ident + " " + str(eid))
                    binding = bindings.get(eid)
                    candidates = ([record.get("binding_path")] if record.get("typed_adapter") or not binding else
                                  [binding.get(key) for key in ("public_path", "alias_path", "body_path")])
                    called = any(path and re.search(re.escape(package_path(path)) + r"\s*\(", source_bytes["lmx"]) for path in candidates)
                    callback = eid != method and any(
                        re.search(r"(?<!\w)c\." + re.escape(record["symbol"]) + r"(?!\w)", content)
                        and any(re.search(re.escape(namespace) + r"(?:\\|\.)", source_bytes["lmx"])
                                for namespace in re.findall(r"(?m)^([A-Za-z_]\w*):", content))
                        for name, content in support.items()
                        if Path(name).is_relative_to("docs/core_catalog/bindings/extensions"))
                    if not called and not callback:
                        raise ValueError("Example does not call its recorded adapter: " + ident + " " + str(candidates))
                if records[method]["component"] != row.get("component"):
                    raise ValueError("Example component differs from its primary method: " + ident)
            build = row.get("build", {})
            if "compiler" in build and (not isinstance(build["compiler"], str)
                    or not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.+-]*", build["compiler"])):
                raise ValueError("Invalid native compiler command: " + ident)
            if "run_environment" in build:
                environment = build["run_environment"]
                if not isinstance(environment, dict) or any(
                        not isinstance(key, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key)
                        or not isinstance(value, str) or "\0" in value
                        for key, value in environment.items()):
                    raise ValueError("Invalid native runtime environment: " + ident)
            if "cmake" in build:
                profile = build["cmake"]
                if not isinstance(profile, dict):
                    raise ValueError("Expected a CMake build profile: " + ident)
                source = project / str(repository_path(profile.get("source_dir")))
                if verify_native_sources and not (source / "CMakeLists.txt").is_file():
                    raise ValueError("Missing CMake profile: " + str(source))
                for name in ("options", "targets", "include_dirs", "archives"):
                    value = profile.get(name, [])
                    if not isinstance(value, list) or any(not isinstance(s, str) or not s for s in value):
                        raise ValueError("Invalid CMake field: " + ident + " " + name)
                    if name == "options" and any(not item.startswith("-D") for item in value):
                        raise ValueError("CMake options must be definitions: " + ident)
                    if name == "targets" and any(not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.+-]*", item) for item in value):
                        raise ValueError("Invalid CMake target: " + ident)
                    if name in ("include_dirs", "archives"):
                        for item in value:
                            path = Path(item)
                            if path.is_absolute() or ".." in path.parts or "\\" in item:
                                raise ValueError("CMake output path must stay inside its build: " + ident)
                if not profile.get("include_dirs") and not profile.get("archives"):
                    raise ValueError("CMake profile has no requested outputs: " + ident)
            for name in ("sources", "include_dirs", "system_include_dirs", "defines", "libraries", "cflags", "ldflags"):
                value = build.get(name, [])
                if not isinstance(value, list) or any(not isinstance(s, str) or not s for s in value):
                    raise ValueError("Invalid native build field: " + ident + " " + name)
                if name in ("sources", "include_dirs", "system_include_dirs"):
                    for item in value:
                        resolved = project / str(repository_path(item))
                        if verify_native_sources and not (resolved.is_file() if name == "sources" else resolved.is_dir()):
                            raise ValueError("Missing native build input: " + item)
            if not isinstance(row.get("stdout"), str):
                raise ValueError("Expected output is missing: " + ident)
            examples.append(dict(row, code=source_bytes["lmx"].splitlines(), support=list(support)))
    return sorted(examples, key=lambda example: example["id"])


def by_method(examples):
    result = defaultdict(list)
    for example in examples:
        result[example["method"]].append(example)
    return result


def render_example(example, language, document_path):
    lang = "ru" if language.startswith("ru") else "en"
    lead, result = example[lang]
    # A patch cannot know the receiver's future commit SHA. Explicitly select
    # main in the existing viewer; its Git button retains that requested ref.
    # Immutable implementation citations keep their separate manifest policy.
    links = [source_viewer_url(example[key], 1, document_path, lang, revision="main")
             for key in ("c99", "lmx")]
    labels = ("Прототип C99", "Пример LMX") if lang == "ru" else ("C99 prototype", "LMX source")
    footer = " · ".join("[" + label + "](" + url + ")" for label, url in zip(labels, links))
    return ['<a id="scenario-' + example["id"] + '"></a>',
            "**" + example["title"][lang] + "**", "", lead, "", "```lm3",
            *example["code"], "```", "", result, "", footer, ""]


def index_links(examples, language, prefix=""):
    lang = "ru" if language.startswith("ru") else "en"
    return ["[" + example["title"][lang] + "](" + prefix + "#scenario-" + example["id"] + ")"
            for example in examples]


def check_rendered(project, examples):
    """Require identical inline code and both viewer links in all four displays."""
    project = Path(project)
    operator_pages = {}
    for path in (project / "html/operators").glob("*.md"):
        content = path.read_text(encoding="utf-8")
        if 'id="scenario-' in content:
            operator_pages[path.relative_to(project)] = content
    for example in examples:
        slug = re.sub(r"[^A-Za-z0-9_]", "_", example["component"])
        anchor = '<a id="scenario-' + example["id"] + '"></a>'
        compact = {path: content for path, content in operator_pages.items() if anchor in content}
        if not compact:
            raise ValueError("Worked example is missing from function groups: " + example["id"])
        names = {path.name.rsplit(".", 2)[0] for path in compact}
        for name in names:
            if any(Path("html/operators/" + name + "." + lang + ".md") not in compact for lang in ("ru", "en")):
                raise ValueError("Worked example is missing from a translated group: " + example["id"])
        pages = dict(compact)
        for language, suffix in (("ru", ".ru.md"), ("en", ".md")):
            path = Path("docs/core_catalog/bindings/help/" + slug + suffix)
            pages[path] = (project / path).read_text(encoding="utf-8")
        for path, content in pages.items():
            language = "ru" if path.name.endswith(".ru.md") else "en"
            expected = "\n".join(render_example(example, language, path)).rstrip()
            if path.parts[:2] == ("html", "operators"):
                expected = "\n".join("  " + line if line else "" for line in expected.splitlines())
            if content.count(anchor) != 1 or expected not in content:
                raise ValueError("Worked example or viewer links differ from their source: " + str(path) + " " + example["id"])
    return {"examples": len(examples), "components": len({e["component"] for e in examples}),
            "operator_pages": len(operator_pages)}
