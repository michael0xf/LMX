"""Read the compact collection's explicit CMake symbol namespaces.

These routes are evidence for a name correspondence, not a CMake interpreter
or proof of a selected build. A caller must still find an actual compatible
function definition in one of the retained, explicitly selected source files.
"""
from __future__ import annotations

from pathlib import Path, PurePosixPath
import re
import shlex

from extract_inventory import clean_comments


PREFIX = "third_party/lmx_c99_compact/"
IDENTIFIER = re.compile(r"[A-Za-z_]\w*\Z")
CMAKE_COMMENTS = re.compile(
    r'"(?:\\[\s\S]|[^"\\])*"'
    r'|(?P<block_comment>#\[(?P<ce>=*)\[[\s\S]*?\](?P=ce)\])'
    r'|\[(?P<se>=*)\[[\s\S]*?\](?P=se)\]'
    r'|(?P<line_comment>#[^\r\n]*)')


def _cmake_comments(text):
    return CMAKE_COMMENTS.sub(
        lambda m: re.sub(r"[^\r\n]", " ", m[0])
        if m.group("block_comment") or m.group("line_comment") else m[0], text)


def _line(text, position):
    return text.count("\n", 0, position) + 1


def _values(text, name):
    """Only literal CMake lists are accepted, with physical evidence lines."""
    match = re.search(r"\bset\s*\(\s*" + re.escape(name) + r"\b(?P<items>[^()]*)\)", text)
    if not match:
        return []
    start = _line(text, match.start("items"))
    values = []
    for offset, row in enumerate(match["items"].splitlines()):
        for value in shlex.split(row, comments=True):
            if any(char in value for char in "$;\\"):
                return []  # An expression is not a literal list of names.
            values.append((value, start + offset))
    return values


def _direct_rename(text, target):
    """A literal foreach/list -> target_compile_definitions name mapping."""
    pattern = (
        r"\bforeach\s*\(\s*(?P<var>\w+)\s+IN\s+LISTS\s+(?P<list>\w+)\s*\)\s*"
        r"(?P<rename>target_compile_definitions\s*\(\s*" + re.escape(target)
        + r'\s+PRIVATE\s+"\$\{(?P=var)\}=(?P<prefix>[A-Za-z_]\w*)\$\{(?P=var)\}"\s*\))'
    )
    return re.search(pattern, text)


def _item_loop(text, read_template):
    """Find the literal module list whose body reads the named source template."""
    pattern = r"\bforeach\s*\(\s*_lmx_module\s+IN\s+ITEMS\s+(?P<items>[^()]*)\)(?P<body>.*?)\bendforeach\s*\(\s*\)"
    for match in re.finditer(pattern, text, re.S):
        needle = 'file(READ "' + read_template + '"'
        at = match["body"].find(needle)
        items = shlex.split(match["items"], comments=True)
        if at >= 0 and items and all(IDENTIFIER.fullmatch(item) for item in items):
            return items, _line(text, match.start("body") + at), match
    return None


def namespace_routes(project, read_source):
    """Return verified build-name routes; read_source records each input hash.

    Every returned source path already exists. The resolver, not this helper,
    verifies the function body and parameter correspondence at that path.
    Unsupported or absent build rules do not yield a guessed namespace.
    """
    project = Path(project)
    cache, routes = {}, []

    def read_path(path):
        if path not in cache:
            cache[path] = (read_source(path).decode("utf-8")
                           if (project / path).is_file() else "")
            if path.endswith((".cmake", "CMakeLists.txt")):
                cache[path] = _cmake_comments(cache[path])
        return path, cache[path]

    def read(name):
        return read_path(PREFIX + "cmake/" + name)

    def retained(base, names):
        paths = []
        for name in names:
            relative = PurePosixPath(name)
            if relative.is_absolute() or ".." in relative.parts or relative.suffix != ".c":
                continue
            path = PREFIX + "vendor/" + base + "/" + name
            if (project / path).is_file():
                paths.append(path)
        return sorted(set(paths))

    def add(component, prefix, symbols, source_paths, list_path, evidence, note=None):
        if not source_paths:
            return
        for symbol, line in symbols:
            if not IDENTIFIER.fullmatch(symbol):
                continue
            route = {
                "component": component,
                "symbol": prefix + symbol,
                "source_symbol": symbol,
                "source_paths": source_paths,
                "evidence": [
                    {"path": list_path, "line": line, "role": "build_symbol_list"},
                    *evidence,
                ],
                "match_kind": "build_namespace_rename",
            }
            if note:
                route["note"] = note
            routes.append(route)

    scientific_path, scientific = read("Scientific.cmake")
    cephes_path, cephes = read("ScientificCephesSources.cmake")
    renamed = _direct_rename(scientific, "lmx_cephes")
    copied = re.search(
        r'configure_file\s*\(\s*"\$\{_lmx_science_vendor\}/cephes/\$\{_lmx_cephes_source\}"'
        r'\s*"\$\{_lmx_science_generated\}/cephes/\$\{_lmx_cephes_basename\}"\s+COPYONLY\s*\)',
        scientific)
    selected = re.search(
        r"foreach\s*\(\s*_lmx_cephes_source\s+IN\s+LISTS\s+_lmx_cephes_rel_sources\s*\)", scientific)
    if renamed and copied and selected:
        files = retained("cephes", [value for value, _ in _values(cephes, "_lmx_cephes_rel_sources")])
        add("base:cephes", renamed["prefix"], _values(cephes, renamed["list"]), files, cephes_path, [
            {"path": scientific_path, "line": _line(scientific, renamed.start("rename")),
             "role": "build_namespace_rename"},
            {"path": scientific_path, "line": _line(scientific, copied.start()),
             "role": "build_source_selection"},
        ], "The link identifies the retained upstream source before CMake preparation and symbol renaming.")

    quadrature_path, quadrature = read("Quadrature.cmake")
    symbols_path, symbols = read("QuadratureSymbols.cmake")
    renamed = _direct_rename(quadrature, "lmx_quadpack")
    source_loop = _item_loop(quadrature, "${_lmx_quad_vendor}/cquadpack/src/${_lmx_module}.c")
    if renamed and source_loop:
        modules, source_line, _ = source_loop
        files = retained("cquadpack/src", [module + ".c" for module in modules])
        add("base:cquadpack", renamed["prefix"], _values(symbols, renamed["list"]), files, symbols_path, [
            {"path": quadrature_path, "line": _line(quadrature, renamed.start("rename")),
             "role": "build_namespace_rename"},
            {"path": quadrature_path, "line": source_line, "role": "build_source_selection"},
        ], "The link identifies the retained upstream source before CMake preparation and symbol renaming.")

    source_loop = _item_loop(quadrature, "${_lmx_quad_vendor}/${_lmx_module}/${_lmx_module}.c")
    renamed = re.search(
        r"foreach\s*\(\s*_lmx_symbol\s+IN\s+LISTS\s+_lmx_quad_\$\{_lmx_module\}_symbols\s*\)\s*"
        r'(?P<rename>target_compile_definitions\s*\(\s*\$\{_lmx_target\}\s+PRIVATE\s+'
        r'"\$\{_lmx_symbol\}=\$\{_lmx_prefix\}\$\{_lmx_symbol\}"\s*\))', quadrature)
    selected_prefix = re.search(
        r'if\s*\(\s*_lmx_module\s+STREQUAL\s+"stroud_rule"\s*\)\s*'
        r'(?P<stroud_set>set\s*\(\s*_lmx_prefix\s+(?P<stroud>[A-Za-z_]\w*)\s*\))'
        r'.*?\belse\s*\(\s*\)\s*'
        r'(?P<sparse_set>set\s*\(\s*_lmx_prefix\s+(?P<sparse>[A-Za-z_]\w*)\s*\))', quadrature, re.S)
    if source_loop and renamed and selected_prefix:
        modules, source_line, _ = source_loop
        # These are the two literal branches of the source selection above.
        if set(modules) == {"stroud_rule", "sparse_grid_hw"}:
            for module, component, key in (("stroud_rule", "base:stroud_rule", "stroud"),
                                           ("sparse_grid_hw", "base:sparse_grid_hw", "sparse")):
                files = retained(module, [module + ".c"])
                add(component, selected_prefix[key], _values(symbols, "_lmx_quad_" + module + "_symbols"),
                    files, symbols_path, [
                        {"path": quadrature_path, "line": _line(quadrature, selected_prefix.start(key + "_set")),
                         "role": "build_namespace_selection"},
                        {"path": quadrature_path, "line": _line(quadrature, renamed.start("rename")),
                         "role": "build_namespace_rename"},
                        {"path": quadrature_path, "line": source_line, "role": "build_source_selection"},
                    ], "The link identifies the retained upstream source before CMake preparation and symbol renaming.")
    # Embedded Artistry libc uses an explicitly included rename header in
    # generated wrappers. The link still targets a retained original .c file.
    bundle = PREFIX + "extensions/bundles_extra/"
    build_path, build = read_path(bundle + "CMakeLists.txt")
    ea_path, ea_sources = read_path(bundle + "ea_sources.cmake")
    namespace_path, namespace = read_path(bundle + "src/ea_namespace.h")
    namespace = clean_comments(namespace)
    selection = re.search(r"foreach\s*\(\s*source\s+IN\s+LISTS\s+LMX_EA_SOURCES\s*\)", build)
    input_selection = re.search(
        r'set\s*\(\s*input\s+"\$\{LMX_BUNDLES_VENDOR_DIR\}/ea_libc/src/\$\{source\}"\s*\)', build)
    wrapper_text = r'#include \"ea_namespace.h\"\n#include \"${input}\"\n'
    wrapper = build.find(wrapper_text)
    if selection and input_selection and wrapper >= 0:
        files = retained("ea_libc/src", [value for value, _ in _values(ea_sources, "LMX_EA_SOURCES")])
        # The preparation script identifies the retained inputs for a handful
        # of corrected copies. It is provenance, never a source-file substitute.
        preparation_path, preparation = read_path(bundle + "prepare_bundles.cmake")
        for match in re.finditer(r"(?m)^\s*#\s*define[ \t]+(?P<source>[A-Za-z_]\w*)[ \t]+(?P<public>[A-Za-z_]\w*)[ \t]*$", namespace):
            if not files:
                break
            proof = [
                {"path": namespace_path, "line": _line(namespace, match.start("source")),
                 "role": "build_namespace_rename"},
                {"path": build_path, "line": _line(build, wrapper),
                 "role": "build_namespace_include"},
                {"path": build_path, "line": _line(build, input_selection.start()),
                 "role": "build_source_selection"},
                {"path": ea_path, "line": 1, "role": "build_source_list"},
            ]
            if preparation:
                proof.append({"path": preparation_path, "line": 1,
                              "role": "build_source_preparation"})
            routes.append({
                "component": "bundles_extra:ea_libc", "symbol": match["public"],
                "source_symbol": match["source"], "source_paths": files,
                "evidence": proof, "match_kind": "build_namespace_rename",
                "note": "The link identifies the retained upstream source before wrapper preparation and symbol renaming.",
            })
    return routes
