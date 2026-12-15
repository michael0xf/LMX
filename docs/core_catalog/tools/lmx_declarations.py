"""Spelling helpers for the restricted generated catalogue DATA.

These helpers render known declarations or read that generated subset. They are
not an LMX parser, a runtime table, or proof that an example executes.
"""
from __future__ import annotations
from pathlib import Path
import re
import sys

_ROOT = Path(__file__).resolve().parents[3]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from tools.astra_mcp.documentation_migration import _initializer

_NON_TYPES = frozenset(("return", "throws", "required", "if", "else", "while",
                       "for", "copy", "merge", "import", "include", "case",
                       "print", "append", "assert"))

def single(name, typ, value=None):
    """Render one already-resolved generated formal or storage field."""
    modifier = ""
    if typ.startswith("const: "):
        modifier, typ = "const: ", typ[len("const: "):]
    return modifier + name + " :" + typ + (
        " " + _initializer(value) if value is not None else "")

def single_from_old(typ, field):
    """Convert a generator's one name/default pair; keep a multi-field group."""
    match = re.fullmatch(r"([A-Za-z_]\w*)(?: := (.*))?", field)
    if not match or typ in _NON_TYPES:
        return typ + ": " + field
    return single(match[1], typ, match[2])

def inspection_line(line):
    """Normalize one generated single into the historical audit tuple notation.

    This is an audit-only view; the source graph is never rewritten by it.
    It lets existing bounded metadata checks inspect both archived and current
    spelling while keeping field order, type, default and indentation.
    """
    match = re.fullmatch(r"( *)(const: )?([A-Za-z_]\w*) :(?![=:])([^ \t]+)(?: (.*))?", line)
    if not match:
        return line
    indent, modifier, name, typ, value = match.groups()
    return indent + (modifier or "") + typ + ": " + name + (
        " := " + value if value is not None else "")

def metadata_text(text):
    """Render known single-field metadata rows, without touching packed values.

    The caller guarantees this is a generated table, not user CODE or a group
    of uninitialized formals. The rest of each row is one initializer.
    """
    def convert(line):
        match = re.fullmatch(r"( *)(int|\[\]char|\[\]int|@): ([A-Za-z_]\w*) (.*)", line)
        if not match:
            return line
        indent, typ, name, value = match.groups()
        if value.startswith(":= "):
            value = value[3:]
        return indent + single(name, typ, value)
    return "\n".join(convert(line) for line in text.splitlines()) + ("\n" if text.endswith("\n") else "")


def metadata_inspection_text(text):
    """Audit tuples for current and archived generated metadata spelling."""
    def convert(line):
        line = inspection_line(line)
        return re.sub(r"^(( *)(?:int|\[\]char|\[\]int|@): [A-Za-z_]\w*) := ", r"\1 ", line)
    return "\n".join(convert(line) for line in text.splitlines()) + ("\n" if text.endswith("\n") else "")
