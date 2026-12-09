"""C sizes, alignments and member offsets by the explicit data model, from the written layout facts.

The translator computes the static values of sizeof, sys\\alignof and sys\\offsetof, so each must be the C value.  Where
the data model does not decide it, there is none: long double, the alignment of an 8-byte scalar on ilp32, and a C TYPE
without layout facts.  The generated C checks every such value a TYPE size used.
"""

from __future__ import annotations

from arrays import string_length
from model import SCALARS, Program, Type
from numeric import NumericABI, integer_bits


class Undecided(ValueError):
    """There is no static value; the message completes "a TYPE size ..."."""


def size_align(type_: Type, program: Program) -> tuple[int, int | None]:
    """The size and the alignment of a TYPE as the emitted C has them; an undecided alignment is None."""
    abi = program.abi
    word = abi.pointer_bits // abi.char_bits
    if type_.kind in ("pointer", "signature"):
        return word, word
    if type_.kind in ("record", "array"):
        return 3 * word, word   # the Structure header, struct Lmx { parent, length, storage }
    if type_.kind in ("scalar", "c") and type_.name in SCALARS:
        return _scalar(type_.name, abi)
    if type_.kind == "c" and type_.name in program.c_layouts and program.c_layouts[type_.name].header is not None:
        foreign = program.c_layouts[type_.name]
        if foreign.scalar is None:
            raise Undecided(f"needs the size of {type_.name!r}, which {foreign.header} defines")
        return _scalar(foreign.scalar.name, abi)
    if type_.kind == "c" and type_.name in program.c_layouts:
        end = alignment = 0
        for _, offset, size, align in _members(type_.name, program):
            end, alignment = offset + size, max(alignment, align)
        return (end + alignment - 1) // alignment * alignment, alignment
    raise Undecided(f"needs the layout of the TYPE {type_.name or type_.kind!r}, which is not written")


def member_offset(type_: Type, member: str, program: Program) -> int:
    """The offset of a field of a described C TYPE."""
    if type_.name not in program.c_layouts:
        raise Undecided(f"needs the layout of the TYPE {type_.name!r}, which is not written")
    if program.c_layouts[type_.name].header is not None:
        raise Undecided(f"needs the offset of {member!r} in {type_.name!r}, which its header defines")
    return next(offset for item, offset, _, _ in _members(type_.name, program) if item.name == member)


def literal_size(spelling: str, abi: NumericABI) -> int:
    """sizeof a literal as C reads it: a string with its NUL, a character constant of TYPE int (wchar_t after L)."""
    wide = spelling.startswith("L")
    if spelling.endswith('"'):
        unit = abi.wchar_bits // abi.char_bits if wide else 1
        return string_length(spelling, abi=abi, include_nul=True) * unit
    return (abi.wchar_bits if wide else abi.int_bits) // abi.char_bits


def _scalar(name: str, abi: NumericABI) -> tuple[int, int | None]:
    if name == "ldouble":
        raise Undecided("needs the size of long double, which the data model does not decide")
    if name in ("float", "double"):
        size = 4 if name == "float" else 8
    else:
        size = integer_bits(name, abi) // abi.char_bits
    # an 8-byte scalar of a 32-bit target is aligned to 4 or to 8, as the architecture says
    return size, None if size == 8 and abi.pointer_bits == 32 else size


def _members(name: str, program: Program):
    """(field, offset, size, alignment) of a described C record, in written order."""
    end = 0
    for item in program.c_layouts[name].fields:
        size, alignment = size_align(item.type, program)
        if alignment is None:
            raise Undecided(f"needs the alignment of {name}\\{item.name}, which the data model does not decide")
        offset = (end + alignment - 1) // alignment * alignment
        end = offset + size
        yield item, offset, size, alignment
