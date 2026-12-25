r"""Spell published package names without changing source-tree coordinates.

The catalogue's placement plan and binding index describe physical tree paths.
Language examples use one dot at the package boundary, then ordinary backslash
steps: ``math.cephes\\sqrt``. A source path still locates the same declaration.

Use ``package_code`` for catalogue examples whose roots denote packages. An
ordinary user Structure called ``math`` or ``db`` keeps its field paths; list
such names in ``local_roots`` rather than treating them as package references.
"""
from __future__ import annotations

from pathlib import Path
import re


# package_plan.lmx supplies the 26 C-library roots; core/README.ru.md supplies
# call, graph, maybe, message, pattern and result. Current language rules also
# name the sys, c and py service families.
_LIBRARY_ROOTS = frozenset("""
archive astro audio c call code control crypto db document fs geo graph hash
image io math maybe message ml net number orbit os pattern py random result
sensor seq sys tensor text ui video standard catalogue door mcp wwm
""".split())

# Foreign doors are one lexer atom (`c.sqrt`, `py.math.sqrt`), not ``c\…`` paths.
_CATALOGUE = Path(__file__).resolve().parents[1]


def _catalogue_file_roots() -> frozenset[str]:
    """File names of bindings/ and bindings/extensions/: a package is a connected file."""
    names = set()
    for folder in (_CATALOGUE / "bindings", _CATALOGUE / "bindings" / "extensions"):
        names.update(path.stem for path in folder.glob("*.lm2"))
    return frozenset(name for name in names if name.isidentifier())


# The one set of known file roots: the library roots and the file names above.
# Every road of package_code reads it at call time; a caller may pass its own set.
PACKAGE_ROOTS = _LIBRARY_ROOTS | _catalogue_file_roots()

# Names that collide with kernel roots in examples (locals, not package imports).
STRUCTURAL_LOCAL_ROOTS = frozenset({"result", "message"})

# A bound value, a nested structure, or a top-level structure in an example.
# ``import: <root>.*`` is only for a root that is itself written with a dot:
# a kernel package (``math.*``, ``sys.*``, ``crypto.*``, …) or another such
# root (``documents_gumbo.*``). An ordinary Structure import is not rewritten.
# The import opens short names as calls and does not dot later paths.
# ``copy`` binds a local receiver even when its source is not in this fragment.
# Kernel operators stay bare calls.
_HEADER = re.compile(r"^([ \t]*)([A-Za-z_][\w]*)\s*:\s*$")
_BINDING = re.compile(r"(?<![\w.`\\])([A-Za-z_][\w]*)\s*(?::@|:=|:(?!:))")
_GROUP_BIND = re.compile(r"\(([^()\n]*)\)\s*:=")
_PORTS = re.compile(r"(?<![\w])@:\s*([A-Za-z_][\w]*(?:\s+[A-Za-z_][\w]*)*)")
_QUOTED = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`')

_PATTERNS: dict = {}


def _reference_pattern(roots):
    """Package references of one set of known file roots; the foreign door atoms c and py are not migrated."""
    key = frozenset(roots)
    if key not in _PATTERNS:
        names = "|".join(re.escape(name) for name in sorted(key - {"c", "py"}))
        _PATTERNS[key] = re.compile(r"(?<![\w.\\/])(?:" + names + r")\\(?=[A-Za-z_*])")
    return _PATTERNS[key]


def _code_pattern(roots):
    return re.compile(
        r'''(?P<literal>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)'''
        r"|(?P<comment>\#(?:[ \t]|$)[^\n]*)"
        r"|(?P<reference>" + _reference_pattern(roots).pattern + r")", re.MULTILINE)
# C doors are a leading atom ``c.name``. A path step ``...\c\field`` is not a door.
_C_DOOR_BACKSLASH = re.compile(r"(?<![\w.`/\\])c\\([A-Za-z_*][\w]*)")


def is_public_package_root(root: str) -> bool:
    return root in PACKAGE_ROOTS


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
    return _reference_pattern(PACKAGE_ROOTS).sub(lambda match: match.group(0)[:-1] + ".", text)


def source_path(path):
    """Resolve a public package spelling to the index's physical tree path."""
    root, separator, rest = path.partition(".")
    return root + "\\" + rest if separator and is_public_package_root(root) else path


def package_type(requirement):
    """Format package references within an already selected TYPE expression."""
    return _reference_pattern(PACKAGE_ROOTS).sub(lambda match: match[0][:-1] + ".", requirement)


_PREFIX_BINDING = re.compile(
    r"^\s*(?:bool|byte|char|short|int|long|float|double|lmx|uint|ulong|ushort)"
    r"(?:\[[^]]*\]|@)*:\s*([A-Za-z_]\w*)(?![\w.\\])"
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
            indent, name = header.groups()
            if shadow_toplevel or indent or name not in PACKAGE_ROOTS:
                found.add(name)
            continue
        # Any basename can now designate an included file. Collect ordinary
        # local declarations even if they do not match a kernel root.
        found.update(_BINDING.findall(line))
        found.update(_PREFIX_BINDING.findall(line))
        for group in _GROUP_BIND.findall(line):
            found.update(re.findall(r"[A-Za-z_]\w*", group))
        for ports in _PORTS.findall(line):
            found.update(ports.split())
    return frozenset(found)


def _assignment_lhs(code: str, start: int, root: str) -> bool:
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


def included_package_roots(code: str) -> frozenset[str]:
    """Source imports use the filename. C headers stay in the c family."""
    roots = set()
    for line in code.splitlines():
        if not re.match(r"^\s*include\s*:", line):
            continue
        for name in re.findall(r'"([^"]+)"', line):
            leaf = name.replace("\\", "/").rsplit("/", 1)[-1]
            root, _, suffix = leaf.rpartition(".")
            if suffix in {"lm2", "lm3", "lmx"} and root.isidentifier():
                roots.add(root)
    return frozenset(roots)


def rewrite_roots(code, names):
    """Rename explicit package references without touching quoted text or fields."""
    if not names:
        return code
    reference = (r"(?<![\w.`\\/])(" + "|".join(map(re.escape, sorted(names))) +
                 r")[.\\](?=[A-Za-z_*])")
    tokens = re.compile(_QUOTED.pattern + r"|\#[^\n]*|" + reference)
    def spell(match):
        root = match[1]
        if not root or (names[root] == root and _assignment_lhs(code, match.start(), root)):
            return match[0]
        return names[root] + "."

    return tokens.sub(spell, code)


def package_code(code, *, local_roots=(), shadow_toplevel=True, known_roots=None):
    """Migrate legacy paths. A declared local has no effect on dotted names.

    known_roots is the set of file roots to migrate; the default is PACKAGE_ROOTS, read at call time.
    """
    roots = PACKAGE_ROOTS if known_roots is None else frozenset(known_roots)
    declared = declared_local_roots(code, shadow_toplevel=shadow_toplevel)
    keep = frozenset(local_roots) | declared | STRUCTURAL_LOCAL_ROOTS
    code = restore_foreign_door_atoms(code, local_roots=keep)
    # A file can have any name, independently of the kernel package list.
    included = included_package_roots(code) - keep
    if included:
        code = rewrite_roots(code, {root: root for root in included})

    def rewrite(match: re.Match[str]) -> str:
        if match.lastgroup != "reference":
            return match[0]
        root = match[0][:-1]
        if root in keep or _assignment_lhs(code, match.start(), root):
            return match[0]
        return root + "."

    return _code_pattern(roots).sub(rewrite, code)
