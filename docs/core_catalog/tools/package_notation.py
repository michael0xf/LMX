r"""Spell published package names without changing source-tree coordinates.

The catalogue's placement plan and binding index describe physical tree paths.
Language examples use one dot at the package boundary, then ordinary backslash
steps: ``math.cephes\\sqrt``. A source path still locates the same declaration.

Use ``package_code`` for catalogue examples whose roots denote packages. An
ordinary user Structure called ``math`` or ``db`` keeps its field paths; list
such names in ``local_roots`` rather than treating them as package references.
"""
from __future__ import annotations

import re


# package_plan.lmx supplies the 26 C-library roots; core/README.ru.md supplies
# call, graph, maybe, message, pattern and result. Current language rules also
# name the sys, c and py service families.
PACKAGE_ROOTS = frozenset("""
archive astro audio c call code control crypto db document fs geo graph hash
image io math maybe message ml net number orbit os pattern py random result
sensor seq sys tensor text ui video
""".split())

# Extension adapters use their own root per file (e.g. ``documents_gumbo.lm2``
# publishes ``GumboNative:``, not ``document``).
_EXTENSION_NATIVE_ROOT_RE = re.compile(r"^[A-Z][A-Za-z0-9]*Native$")

# Foreign doors are one lexer atom (`c.sqrt`, `py.math.sqrt`), not ``c\…`` paths.
CODE_MIGRATION_ROOTS = PACKAGE_ROOTS - frozenset({"c", "py"})

# Names that collide with kernel roots in examples (locals, not package imports).
STRUCTURAL_LOCAL_ROOTS = frozenset({"result", "message"})

# A bound value, a nested structure, or a top-level structure in an example.
# ``import: <root>.*`` is only for a root that is itself written with a dot:
# a kernel package (``math.*``, ``sys.*``, ``crypto.*``, …) or another such
# root (``GumboNative.*``). An ordinary Structure import is not rewritten.
# The import opens short names as calls and does not dot later paths.
# ``copy`` binds a local receiver even when its source is not in this fragment.
# Kernel operators stay bare calls.
_HEADER = re.compile(r"^([ \t]*)([A-Za-z_][\w]*)\s*:\s*$")
_BINDING = re.compile(r"(?<![\w.`\\])([A-Za-z_][\w]*)\s*(?::@|:=|:(?!:))")
_GROUP_BIND = re.compile(r"\(([^()\n]*)\)\s*:=")
_PORTS = re.compile(r"(?<![\w])@:\s*([A-Za-z_][\w]*(?:\s+[A-Za-z_][\w]*)*)")
_QUOTED = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`')

_ROOT_MIGRATE = "(?:" + "|".join(sorted(CODE_MIGRATION_ROOTS)) + "|[A-Z][A-Za-z0-9]*Native)"
_REFERENCE = re.compile(r"(?<![\w.\\/])" + _ROOT_MIGRATE + r"\\(?=[A-Za-z_*])")
# C doors are a leading atom ``c.name``. A path step ``...\c\field`` is not a door.
_C_DOOR_BACKSLASH = re.compile(r"(?<![\w.`/\\])c\\([A-Za-z_*][\w]*)")
_CODE = re.compile(
    r'''(?P<literal>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)'''
    r"|(?P<comment>\#(?:[ \t]|$)[^\n]*)"
    r"|(?P<reference>" + _REFERENCE.pattern + r")", re.MULTILINE)


def is_public_package_root(root: str) -> bool:
    return root in PACKAGE_ROOTS or bool(_EXTENSION_NATIVE_ROOT_RE.match(root))


def package_path(path):
    """Format one indexed package path; an already public name is unchanged."""
    root, separator, rest = path.partition("\\")
    return root + "." + rest if separator and is_public_package_root(root) else path


def published_text(text):
    """Spell kernel-package references in one line the way adapter text does.

    Index coordinates stay ``archive\\lzma_sdk\\case\\...``. The same reference
    written in a source line is ``archive.lzma_sdk\\case\\...``. A path step
    named ``c`` is left alone.
    """
    return _REFERENCE.sub(lambda match: match.group(0)[:-1] + ".", text)


def source_path(path):
    """Resolve a public package spelling to the index's physical tree path."""
    root, separator, rest = path.partition(".")
    return root + "\\" + rest if separator and is_public_package_root(root) else path


def package_type(requirement):
    """Format package references within an already selected TYPE expression."""
    return _REFERENCE.sub(lambda match: match[0][:-1] + ".", requirement)


def _interesting(name: str) -> bool:
    return name in CODE_MIGRATION_ROOTS or name in STRUCTURAL_LOCAL_ROOTS or name in {"c", "py"} or bool(
        _EXTENSION_NATIVE_ROOT_RE.match(name)
    )


def _scan_line(line: str) -> str:
    blanked = _QUOTED.sub('""', line)
    mark = blanked.find("#")
    return blanked if mark < 0 else blanked[:mark]


def declared_local_roots(code: str, *, shadow_toplevel: bool = True) -> frozenset[str]:
    """Names this fragment binds, so their paths stay structural."""
    found: set[str] = set()
    for raw in code.splitlines():
        line = _scan_line(raw)
        header = _HEADER.match(line)
        if header:
            indent, name = header.group(1), header.group(2)
            if _interesting(name) and (shadow_toplevel or indent or name not in PACKAGE_ROOTS):
                found.add(name)
        for match in _BINDING.finditer(line):
            name = match.group(1)
            if _interesting(name):
                found.add(name)
        for match in _GROUP_BIND.finditer(line):
            for name in re.findall(r"[A-Za-z_][\w]*", match.group(1)):
                if _interesting(name):
                    found.add(name)
        for match in _PORTS.finditer(line):
            for name in match.group(1).split():
                if _interesting(name):
                    found.add(name)
    return frozenset(found)


def _assignment_lhs(code: str, start: int, root: str) -> bool:
    line_start = code.rfind("\n", 0, start) + 1
    line_end = code.find("\n", start)
    if line_end == -1:
        line_end = len(code)
    suffix = code[start:line_end]
    assign = suffix.find(":=")
    if assign == -1:
        return False
    lhs = suffix[:assign].strip()
    return lhs.startswith(root + "\\") or lhs == root


def restore_foreign_door_atoms(code: str, *, local_roots: frozenset[str]) -> str:
    if "c" in local_roots:
        return code

    def repl(match: re.Match[str]) -> str:
        if _assignment_lhs(code, match.start(), "c"):
            return match.group(0)
        return "c." + match.group(1)

    return _C_DOOR_BACKSLASH.sub(repl, code)


def unpackage_local_roots(code, *, repair_roots: frozenset[str]):
    """Restore ``local.field`` only for names this fragment actually binds."""
    for root in repair_roots:
        if root in {"c", "py"}:
            continue
        code = re.sub(
            r"(?<![\w.`/])" + re.escape(root) + r"\.([A-Za-z_*][\w]*)",
            root + r"\\\1",
            code,
        )
    return code


def included_package_roots(code: str) -> frozenset[str]:
    """Roots whose source file is inserted here, so their fields stay structural.

    ``include: "../math.lm2"`` declares ``math`` in this text. An example include
    of ``../bindings/math.lm2`` is a caller of the published package and keeps
    the dot.
    """
    found: set[str] = set()
    for match in re.finditer(r'include:\s*"([^"]+)"', code):
        target = match.group(1).replace("\\", "/")
        if "/bindings/" in f"/{target}" or target.startswith("bindings/"):
            continue
        name = target.rsplit("/", 1)[-1]
        if not name.endswith(".lm2"):
            continue
        root = name[:-4]
        if root in CODE_MIGRATION_ROOTS:
            found.add(root)
    return frozenset(found)


def package_code(code, *, local_roots=(), shadow_toplevel=True):
    """Format known packages, preserving literals, comments and local roots."""
    declared = declared_local_roots(code, shadow_toplevel=shadow_toplevel) | included_package_roots(code)
    # File-level hints suppress a dot. They do not rewrite ``math.sdl`` in a
    # fragment that does not itself declare ``math``.
    keep = frozenset(local_roots) | declared | STRUCTURAL_LOCAL_ROOTS
    repair = declared | STRUCTURAL_LOCAL_ROOTS
    code = restore_foreign_door_atoms(code, local_roots=keep)
    code = unpackage_local_roots(code, repair_roots=repair)
    roots = keep

    def rewrite(match: re.Match[str]) -> str:
        if match.lastgroup != "reference":
            return match[0]
        root = match[0][:-1]
        if root in roots:
            return match[0]
        if _assignment_lhs(code, match.start(), root):
            return match[0]
        return root + "."

    return _CODE.sub(rewrite, code)
