"""C99 literal types and arithmetic conversions for an explicit target ABI.

The C compiler still performs the arithmetic.  These functions determine the
correct types of generated temporaries, so saving an operand never narrows it to
the type of an unrelated operand or to an assumed universal integer.
"""

from __future__ import annotations

from dataclasses import dataclass
import operator
import re

from model import Type
from syntax import BootstrapError, Number


@dataclass(frozen=True)
class NumericABI:
    name: str
    int_bits: int
    long_bits: int
    pointer_bits: int
    short_bits: int = 16
    long_long_bits: int = 64
    char_bits: int = 8
    char_signed: bool = True
    wchar_bits: int = 32
    wchar_signed: bool = True

    @classmethod
    def for_model(cls, name: str) -> "NumericABI":
        """The ABI of an explicitly named target data model; the translator host never decides it."""
        if name == "lp64":
            return cls(name, 32, 64, 64)
        if name == "llp64":
            return cls(name, 32, 32, 64, wchar_bits=16, wchar_signed=False)
        if name == "ilp32":
            return cls(name, 32, 32, 32)
        raise BootstrapError(f"unknown C data model {name!r}")

    @property
    def pointer_integer(self) -> str:
        if self.pointer_bits == self.int_bits:
            return "int"
        if self.pointer_bits == self.long_bits:
            return "long"
        return "longlong"


def _scalar(name: str) -> Type:
    return Type("scalar", name)


INT = _scalar("int")
_FLOAT_RANK = {"float": 1, "double": 2, "ldouble": 3}
_UNSIGNED = {"schar": "uchar", "short": "ushort", "int": "uint",
             "long": "ulong", "longlong": "ulonglong"}
_SIGNED = {value: key for key, value in _UNSIGNED.items()}


def _integer_info(name: str, abi: NumericABI) -> tuple[str, int, int, bool]:
    """Return canonical spelling, rank, width and signedness."""
    aliases = {
        "sbyte": "schar", "byte": "uchar", "bool": "int",
        "size_t": _UNSIGNED[abi.pointer_integer],
        "ptrdiff_t": abi.pointer_integer, "ssize_t": abi.pointer_integer,
        "intptr_t": abi.pointer_integer, "uintptr_t": _UNSIGNED[abi.pointer_integer],
    }
    for width, signed_name in ((8, "schar"), (16, "short"), (32, "int"),
                               (64, "long" if abi.long_bits == 64 else "longlong")):
        aliases[f"int{width}_t"] = signed_name
        aliases[f"uint{width}_t"] = _UNSIGNED[signed_name]
    if name == "char":
        name = "schar" if abi.char_signed else "uchar"
    if name == "wchar_t":
        if abi.wchar_bits == abi.short_bits:
            name = "short" if abi.wchar_signed else "ushort"
        elif abi.wchar_bits == abi.int_bits:
            name = "int" if abi.wchar_signed else "uint"
        else:
            raise BootstrapError("unsupported wchar_t width in the selected C data model")
    name = aliases.get(name, name)
    types = {
        "schar": (1, abi.char_bits, True), "uchar": (1, abi.char_bits, False),
        "short": (2, abi.short_bits, True), "ushort": (2, abi.short_bits, False),
        "int": (3, abi.int_bits, True), "uint": (3, abi.int_bits, False),
        "long": (4, abi.long_bits, True), "ulong": (4, abi.long_bits, False),
        "longlong": (5, abi.long_long_bits, True), "ulonglong": (5, abi.long_long_bits, False),
    }
    if name not in types:
        raise BootstrapError(f"{name!r} is not a supported C arithmetic TYPE")
    rank, bits, signed = types[name]
    return name, rank, bits, signed


def integer_bits(name: str, abi: NumericABI) -> int:
    """The width of an integer TYPE under the data model."""
    return _integer_info(name, abi)[2]


def promote(type_: Type, abi: NumericABI) -> Type:
    if type_.kind != "scalar":
        raise BootstrapError("integer promotion needs a scalar TYPE")
    if type_.name in _FLOAT_RANK:
        return type_
    name, rank, bits, signed = _integer_info(type_.name, abi)
    if rank < 3:
        return INT if signed or bits < abi.int_bits else _scalar("uint")
    return _scalar(name)


def _usual(left: Type, right: Type, abi: NumericABI) -> Type:
    if left.kind != "scalar" or right.kind != "scalar":
        raise BootstrapError("usual arithmetic conversions need scalar operands")
    if left.name in _FLOAT_RANK or right.name in _FLOAT_RANK:
        for operand in (left, right):
            if operand.name not in _FLOAT_RANK:
                _integer_info(operand.name, abi)
        return max((left, right), key=lambda type_: _FLOAT_RANK.get(type_.name, 0))
    left, right = promote(left, abi), promote(right, abi)
    ln, lr, lb, ls = _integer_info(left.name, abi)
    rn, rr, rb, rs = _integer_info(right.name, abi)
    if ls == rs:
        return left if lr >= rr else right
    unsigned, ur, ub, signed, sr, sb = (left, lr, lb, right, rr, rb) if not ls else (right, rr, rb, left, lr, lb)
    if ur >= sr:
        return unsigned
    if sb > ub:
        return signed
    return _scalar(_UNSIGNED[signed.name])


def arithmetic_type(op: str, left: Type, right: Type | None,
                    abi: NumericABI) -> Type:
    """Return the C99 result type for a scalar operation.

    Unary callers pass right=None and op='unary+', 'unary-', '~' or '!'.
    The conditional operator uses the same scalar conversions via op='?:'.
    """
    if op == "!":
        return INT
    if right is None:
        if op not in ("unary+", "unary-", "+", "-", "~"):
            raise BootstrapError(f"unsupported unary numeric operation {op!r}")
        if op == "~" and left.name in _FLOAT_RANK:
            raise BootstrapError("bitwise complement needs an integer operand")
        return promote(left, abi)
    if op in ("&&", "||"):
        return INT
    if op in ("<<", ">>"):
        if left.name in _FLOAT_RANK or right.name in _FLOAT_RANK:
            raise BootstrapError("a shift needs integer operands")
        promote(right, abi)
        return promote(left, abi)
    if op in ("%", "&", "|", "^") and (left.name in _FLOAT_RANK or right.name in _FLOAT_RANK):
        raise BootstrapError("integer operator received a floating operand")
    result = _usual(left, right, abi)
    if op in ("=", "==", "!=", "<", ">", "<=", ">="):
        return INT
    if op not in ("+", "-", "*", "/", "%", "&", "|", "^", "?:"):
        raise BootstrapError(f"unsupported numeric operation {op!r}")
    return result


# Static values of integer constant expressions, by the machine contract of the emitted C: a TYPE size and the same
# expression in CODE have one value and one TYPE.  (The interpreter's refusal of an inexact result is L3's contract.)
_STATIC_COMPARISONS = {"=": operator.eq, "==": operator.eq, "!=": operator.ne, "<": operator.lt, ">": operator.gt,
                       "<=": operator.le, ">=": operator.ge}
_STATIC_ARITHMETIC = {"+": operator.add, "-": operator.sub, "*": operator.mul, "&": operator.and_,
                      "|": operator.or_, "^": operator.xor}
# the binary operators static_binary evaluates; && and || are evaluated where the operand order is known
STATIC_OPERATORS = frozenset(_STATIC_COMPARISONS) | frozenset(_STATIC_ARITHMETIC) | {"/", "%", "<<", ">>"}


class StaticError(ValueError):
    """An operation that C does not define for these values; the message completes "a TYPE size ..."."""


def static_convert(value: int, type_: Type, abi: NumericABI) -> int:
    """`value` converted to an integer TYPE as the emitted C converts it: modulo 2**width, two's complement for a
    signed TYPE (the implementation-defined conversion of gcc and MSVC)."""
    _, _, bits, signed = _integer_info(type_.name, abi)
    value &= (1 << bits) - 1
    return value - (1 << bits) if signed and value >> (bits - 1) else value


def _representable(value: int, type_: Type, abi: NumericABI) -> int:
    """Unsigned arithmetic wraps; a signed result outside its TYPE is undefined in C and has no static value."""
    _, _, bits, signed = _integer_info(type_.name, abi)
    if signed and not -(1 << (bits - 1)) <= value < 1 << (bits - 1):
        raise StaticError("overflows a signed C integer")
    return static_convert(value, type_, abi)


def static_unary(op: str, value: int, type_: Type, abi: NumericABI) -> tuple[int, Type]:
    """The value and TYPE of a unary operation on a static integer, by C99 promotion."""
    if op == "!":
        return int(value == 0), INT
    result = arithmetic_type(op, type_, None, abi)
    value = static_convert(value, result, abi)
    if op == "~":
        value = static_convert(~value, result, abi)
    elif op == "-":
        value = _representable(-value, result, abi)
    return value, result


def static_binary(op: str, left: tuple[int, Type], right: tuple[int, Type], abi: NumericABI) -> tuple[int, Type]:
    """The value and TYPE of a binary operation on static integers, by the usual arithmetic conversions."""
    (a, a_type), (b, b_type) = left, right
    if op in ("<<", ">>"):
        result = arithmetic_type(op, a_type, b_type, abi)
        a, b = static_convert(a, result, abi), static_convert(b, promote(b_type, abi), abi)
        if b < 0:
            raise StaticError("shifts by a negative count")
        if b >= _integer_info(result.name, abi)[2]:
            raise StaticError("shifts by its TYPE width or more")
        if op == ">>":
            return a >> b, result
        if a < 0:
            raise StaticError("left-shifts a negative value")
        return _representable(a << b, result, abi), result
    common = _usual(a_type, b_type, abi)
    a, b = static_convert(a, common, abi), static_convert(b, common, abi)
    if op in _STATIC_COMPARISONS:
        return int(_STATIC_COMPARISONS[op](a, b)), INT
    if op in ("/", "%"):
        if b == 0:
            raise StaticError("divides by zero")
        quotient = abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1)
        # C99 6.5.5: when the quotient is not representable, both operations are undefined
        _representable(quotient, common, abi)
        return static_convert(quotient if op == "/" else a - quotient * b, common, abi), common
    return _representable(_STATIC_ARITHMETIC[op](a, b), common, abi), common


def literal_type(number: Number, abi: NumericABI) -> Type:
    """Choose the first C99 candidate type that represents a numeric literal the lexer read."""
    if number.floating:
        return _scalar({"f": "float", "l": "ldouble", "": "double"}[number.float_suffix])
    value, suffix, hexadecimal, octal = number.value, number.suffix, number.hexadecimal, number.octal
    nondecimal = hexadecimal or octal
    if suffix == "":
        candidates = ["int", "uint", "long", "ulong", "longlong", "ulonglong"] if nondecimal else ["int", "long", "longlong"]
    elif suffix == "u":
        candidates = ["uint", "ulong", "ulonglong"]
    elif suffix == "l":
        candidates = ["long", "ulong", "longlong", "ulonglong"] if nondecimal else ["long", "longlong"]
    elif suffix == "ul":
        candidates = ["ulong", "ulonglong"]
    elif suffix == "ll":
        candidates = ["longlong", "ulonglong"] if nondecimal else ["longlong"]
    else:
        candidates = ["ulonglong"]
    for name in candidates:
        _, _, width, signed = _integer_info(name, abi)
        maximum = (1 << (width - int(signed))) - 1
        if value <= maximum:
            return _scalar(name)
    raise BootstrapError(f"integer literal {number.spelling!r} is outside the selected C99 data model")


def literal_exact(value: int, type_: Type, abi: NumericABI) -> bool:
    """Whether the integer literal `value` is exactly a value of the scalar TYPE `type_` (the author's Р137: an inexact
    result is refused, so the declaration of it is a tree and the translator refuses it). `bool` holds 0 and 1; an integer
    TYPE holds its own range, with the signedness of the target (plain char follows abi.char_signed). Floating TYPEs and
    other kinds are not checked here."""
    if type_.kind != "scalar":
        return True
    if type_.name == "bool":
        return value in (0, 1)
    if type_.name in ("float", "double", "ldouble"):
        return True
    _, _, bits, signed = _integer_info(type_.name, abi)
    if signed:
        return -(1 << (bits - 1)) <= value < (1 << (bits - 1))
    return 0 <= value < (1 << bits)


def guard_c(abi: NumericABI) -> str:
    """C99 compile-time rejection of a compiler that uses another data model."""
    checks = {
        "char_bits": f"CHAR_BIT == {abi.char_bits}",
        "short_width": f"sizeof(short) * CHAR_BIT == {abi.short_bits}",
        "int_width": f"sizeof(int) * CHAR_BIT == {abi.int_bits}",
        "long_width": f"sizeof(long) * CHAR_BIT == {abi.long_bits}",
        "long_long_width": f"sizeof(long long) * CHAR_BIT == {abi.long_long_bits}",
        "pointer_width": f"sizeof(void *) * CHAR_BIT == {abi.pointer_bits}",
        "size_t_width": f"sizeof(size_t) * CHAR_BIT == {abi.pointer_bits}",
        "ptrdiff_width": f"sizeof(ptrdiff_t) * CHAR_BIT == {abi.pointer_bits}",
        "plain_char_sign": f"(CHAR_MIN < 0) == {int(abi.char_signed)}",
        "wchar_width": f"sizeof(wchar_t) * CHAR_BIT == {abi.wchar_bits}",
        "wchar_sign": f"(WCHAR_MIN < 0) == {int(abi.wchar_signed)}",
        "short_range": f"SHRT_MAX == {(1 << (abi.short_bits - 1)) - 1}ULL",
        "int_range": f"INT_MAX == {(1 << (abi.int_bits - 1)) - 1}ULL",
        "long_range": f"LONG_MAX == {(1 << (abi.long_bits - 1)) - 1}ULL",
        "long_long_range": f"LLONG_MAX == {(1 << (abi.long_long_bits - 1)) - 1}ULL",
    }
    lines = ["#include <limits.h>", "#include <stddef.h>", "#include <stdint.h>",
             f"/* Bootstrap target data model: {abi.name}. */"]
    for name, condition in checks.items():
        lines.append(f"typedef char lm_abi_{name}[({condition}) ? 1 : -1];")
    return "\n".join(lines)
