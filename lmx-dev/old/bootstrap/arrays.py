"""Static validation of typed Array initializer regions.

The source Expr objects are retained.  Shapes derived below exist only while
checking rectangularity; neither a TYPE nor an instance shape is manufactured
from initializer rows.  See ARRAY_STORAGE.en.md, sections 4.1 and 4.3.
"""

from __future__ import annotations

from math import prod

from model import Field, Type, string_pointer_record
from numeric import NumericABI
from syntax import BootstrapError, Expr, Token, bare


def _extents(type_: Type) -> tuple[int | None, ...]:
    if type_.kind != "array":
        raise BootstrapError("Array initializer requires an Array TYPE")
    dimensions = type_.extent or (None,)
    if any(n is not None and (not isinstance(n, int) or n < 0) for n in dimensions):
        raise BootstrapError("Array extent must be an unspecified or nonnegative integer size")
    return dimensions


def extent_count(type_: Type, *, max_count: int | None = None) -> int:
    """Allocation length without an initializer; reserve policy is separate."""
    dimensions = _extents(type_)
    count = 0 if any(n is None for n in dimensions) else prod(dimensions)
    if max_count is not None and count > max_count:
        raise BootstrapError("Array extent product exceeds the target size_t range")
    return count


def _count_shape(dimensions: tuple[int | None, ...], count: int,
                 token: Token | None = None) -> tuple[int | None, ...]:
    known = prod(n for n in dimensions if n is not None)
    missing = sum(n is None for n in dimensions)
    if known == 0:
        if count != 0:
            raise BootstrapError("an Array with a zero written extent needs zero initializer elements", token)
        return dimensions
    if missing == 0:
        if count != known:
            raise BootstrapError(f"Array initializer has {count} elements; written extents require {known}", token)
        return dimensions
    if count % known:
        raise BootstrapError(f"Array initializer count {count} is not divisible by the written extent product {known}", token)
    if missing == 1:
        return tuple(count // known if n is None else n for n in dimensions)
    return dimensions


def validate_count(type_: Type, count: int, *, max_count: int | None = None,
                   token: Token | None = None) -> None:
    """Validate a flat initializer count without refining the written TYPE."""
    if count < 0 or (max_count is not None and count > max_count):
        raise BootstrapError("Array initializer count is outside the target size_t range", token)
    dimensions = _extents(type_)
    if max_count is not None:
        known = prod(n for n in dimensions if n is not None)
        if known > max_count:
            raise BootstrapError("Array extent product exceeds the target size_t range", token)
    _count_shape(dimensions, count, token)


def _region(expr: Expr) -> bool:
    return expr.kind in ("array", "group")


def _open_rank_one(expr: Expr) -> list[Expr]:
    if not _region(expr):
        return [expr]
    result: list[Expr] = []
    for item in expr.args:
        result.extend(_open_rank_one(item))
    return result


def _check(expr: Expr, dimensions: tuple[int | None, ...]) -> tuple[list[Expr], tuple[int | None, ...]]:
    if len(dimensions) == 1:
        elements = _open_rank_one(expr)
        return elements, _count_shape(dimensions, len(elements), expr.token)

    children = expr.args
    # Empty storage is a valid flat remainder even when a written leading size
    # is nonzero and another written axis is zero: [2][0]int: [].
    if not children or not any(_region(item) for item in children):
        elements = list(children)
        return elements, _count_shape(dimensions, len(elements), expr.token)
    if not all(_region(item) for item in children):
        raise BootstrapError("mixed row regions and scalar fields at one rank are outside the bootstrap subset", expr.token)

    first = dimensions[0]
    if first is not None and first != len(children):
        raise BootstrapError(f"Array initializer has {len(children)} explicit rows; the written axis requires {first}", expr.token)
    result: list[Expr] = []
    sibling_shape: tuple[int | None, ...] | None = None
    sibling_count: int | None = None
    for child in children:
        elements, shape = _check(child, dimensions[1:])
        if sibling_count is not None and sibling_count != len(elements):
            raise BootstrapError("Array initializer rows have different element counts", child.token)
        sibling_count = len(elements)
        if sibling_shape is None:
            sibling_shape = shape
        else:
            if any(a is not None and b is not None and a != b for a, b in zip(sibling_shape, shape)):
                raise BootstrapError("Array initializer rows have incompatible shapes", child.token)
            sibling_shape = tuple(a if a is not None else b for a, b in zip(sibling_shape, shape))
        result.extend(elements)
    _count_shape(dimensions, len(result), expr.token)
    return result, (len(children),) + (sibling_shape or dimensions[1:])


def initializer_elements(type_: Type, expr: Expr, *, max_count: int | None = None) -> list[Expr]:
    """Validate a literal initializer and return its original element Exprs.

    A ready Array expression is deliberately not accepted here: the backend
    obtains it once and follows ordinary Array admission/copying contracts.
    """
    if not _region(expr):
        raise BootstrapError("initializer_elements needs a literal Array/Structure region", expr.token)
    dimensions = _extents(type_)
    elements, _ = _check(expr, dimensions)
    validate_count(type_, len(elements), max_count=max_count, token=expr.token)
    return elements


_SIMPLE_ESCAPES = {"'", '"', "?", "\\", "a", "b", "f", "n", "r", "t", "v"}


def string_record_type(field: Field, abi: NumericABI | None) -> Type:
    """The TYPE of the record a declaration holds (design/stage-2-parser/PORT.md, the layout of 8 December).

    A string pointer record holds the description "string of n characters" over the declared pointer TYPE, one per n.
    A numeric address such as @char: p 4096 holds the declared TYPE itself, so the two records differ. Consumers keep
    the declared TYPE, @char; the projection and the printer read the description and take n characters at the address.
    """
    if field.init is None or not string_pointer_record(field.type, field.init):
        return field.type
    return Type("string", "", field.type, (string_length(bare(field.init).value, abi=abi),))


def string_length(spelling: str, wide: bool = False, abi: NumericABI | None = None,
                  *, include_nul: bool = False) -> int:
    """Count literal code units under the bootstrap UTF-8 profile.

    Ordinary text uses UTF-8 bytes.  Wide text uses the chosen wchar_t width
    (UTF-16 units for LLP64, Unicode scalar units for a 32-bit wchar_t). Numeric
    escapes each occupy one code unit; universal-character escapes are encoded
    like their Unicode character. LMX strings have exact length without a
    trailing NUL; include_nul=True is only for a C-door representation. No
    source expression is evaluated. See L2_spec_en.md#method-array.
    """
    if spelling.startswith('L"'):
        wide = True
        spelling = spelling[1:]
    if wide and abi is None:
        raise BootstrapError("a wide string literal needs the target data model")
    if len(spelling) < 2 or spelling[0] != '"' or spelling[-1] != '"':
        raise BootstrapError("string_length needs one C99 string literal")
    contents = spelling[1:-1]
    count, i = int(include_nul), 0

    def units(character: str) -> int:
        value = ord(character)
        if 0xD800 <= value <= 0xDFFF or value > 0x10FFFF:
            raise BootstrapError("invalid Unicode scalar in a string literal")
        if wide:
            if abi.wchar_bits == 16:
                return 2 if value > 0xFFFF else 1
            if abi.wchar_bits == 32:
                return 1
            raise BootstrapError("wide string encoding needs a 16- or 32-bit wchar_t")
        return len(character.encode("utf-8"))

    while i < len(contents):
        current = contents[i]
        if current != "\\":
            if current in ("\r", "\n", '"'):
                raise BootstrapError("invalid unescaped character in a C99 string literal")
            count += units(current)
            i += 1
            continue
        i += 1
        if i >= len(contents):
            raise BootstrapError("unfinished escape in a C99 string literal")
        escape = contents[i]
        if escape == "\n":
            i += 1
            continue
        if escape == "\r" and i + 1 < len(contents) and contents[i + 1] == "\n":
            i += 2
            continue
        if escape in _SIMPLE_ESCAPES:
            count += 1
            i += 1
        elif escape in "01234567":
            end = i + 1
            while end < len(contents) and end < i + 3 and contents[end] in "01234567":
                end += 1
            count += 1
            i = end
        elif escape == "x":
            end = i + 1
            while end < len(contents) and contents[end] in "0123456789abcdefABCDEF":
                end += 1
            if end == i + 1:
                raise BootstrapError("a hexadecimal string escape needs digits")
            count += 1
            i = end
        elif escape in ("u", "U"):
            digits = 4 if escape == "u" else 8
            text = contents[i + 1:i + 1 + digits]
            if len(text) != digits or any(c not in "0123456789abcdefABCDEF" for c in text):
                raise BootstrapError("invalid universal character escape")
            value = int(text, 16)
            if value > 0x10FFFF or 0xD800 <= value <= 0xDFFF:
                raise BootstrapError("invalid universal character value")
            count += units(chr(value))
            i += digits + 1
        else:
            raise BootstrapError(f"unsupported C99 string escape \\{escape}")
    return count
