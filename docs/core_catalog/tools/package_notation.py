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

_ROOT = "(?:" + "|".join(sorted(PACKAGE_ROOTS)) + ")"
_REFERENCE = re.compile(r"(?<![\w.\\/])" + _ROOT + r"\\(?=[A-Za-z_*])")
_CODE = re.compile(
    r'''(?P<literal>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)'''
    r"|(?P<comment>\#(?:[ \t]|$)[^\n]*)"
    r"|(?P<reference>" + _REFERENCE.pattern + r")", re.MULTILINE)


def package_path(path):
    """Format one indexed package path; an already public name is unchanged."""
    root, separator, rest = path.partition("\\")
    return root + "." + rest if separator and root in PACKAGE_ROOTS else path


def source_path(path):
    """Resolve a public package spelling to the index's physical tree path."""
    root, separator, rest = path.partition(".")
    return root + "\\" + rest if separator and root in PACKAGE_ROOTS else path


def package_type(requirement):
    """Format package references within an already selected TYPE expression."""
    return _REFERENCE.sub(lambda match: match[0][:-1] + ".", requirement)


def package_code(code, *, local_roots=()):
    """Format known packages, preserving literals, comments and local roots."""
    local_roots = frozenset(local_roots)
    return _CODE.sub(lambda match: match[0][:-1] + "."
                     if match.lastgroup == "reference" and match[0][:-1] not in local_roots
                     else match[0], code)
