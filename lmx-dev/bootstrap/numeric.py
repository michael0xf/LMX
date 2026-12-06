"""C99 literal types and arithmetic conversions for an explicit target ABI.

The C compiler still performs the arithmetic.  These functions determine the
correct types of generated temporaries, so saving an operand never narrows it to
the type of an unrelated operand or to an assumed universal integer.
"""

from __future__ import annotations

import ctypes
from dataclasses import dataclass
import re

from model import Type
from syntax import BootstrapError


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
    def for_model(cls, name: str = "auto") -> "NumericABI":
        if name == "auto":
            observed = (ctypes.sizeof(ctypes.c_int) * 8,
                        ctypes.sizeof(ctypes.c_long) * 8,
                        ctypes.sizeof(ctypes.c_void_p) * 8)
            models = {(32, 64, 64): "lp64", (32, 32, 64): "llp64", (32, 32, 32): "ilp32"}
            if observed not in models:
                raise BootstrapError("host data model is not one of lp64, llp64, ilp32")
            name = models[observed]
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


_DECIMAL_FLOAT = re.compile(r"(?:(?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?|[0-9]+[eE][+-]?[0-9]+)([fFlL]?)\Z")
_HEX_FLOAT = re.compile(r"0[xX](?:[0-9a-fA-F]+(?:\.[0-9a-fA-F]*)?|\.[0-9a-fA-F]+)[pP][+-]?[0-9]+([fFlL]?)\Z")
_INTEGER = re.compile(r"(0[xX][0-9a-fA-F]+|[0-9]+)([uUlL]*)\Z")


def literal_type(spelling: str, abi: NumericABI) -> Type:
    """Choose the first C99 candidate type that represents a numeric literal."""
    floating = _HEX_FLOAT.fullmatch(spelling) or _DECIMAL_FLOAT.fullmatch(spelling)
    if floating:
        suffix = floating.group(1).lower()
        return _scalar({"f": "float", "l": "ldouble", "": "double"}[suffix])
    match = _INTEGER.fullmatch(spelling)
    if match is None:
        raise BootstrapError(f"invalid C99 numeric literal {spelling!r}")
    digits, suffix = match.groups()
    suffix = suffix.lower()
    if suffix not in ("", "u", "l", "ul", "lu", "ll", "ull", "llu"):
        raise BootstrapError(f"invalid C99 integer suffix in {spelling!r}")
    hexadecimal = digits.lower().startswith("0x")
    octal = not hexadecimal and len(digits) > 1 and digits.startswith("0")
    if octal and any(c in "89" for c in digits):
        raise BootstrapError(f"invalid C99 octal literal {spelling!r}")
    value = int(digits, 16 if hexadecimal else 8 if octal else 10)
    nondecimal = hexadecimal or octal
    if suffix == "":
        candidates = ["int", "uint", "long", "ulong", "longlong", "ulonglong"] if nondecimal else ["int", "long", "longlong"]
    elif suffix == "u":
        candidates = ["uint", "ulong", "ulonglong"]
    elif suffix == "l":
        candidates = ["long", "ulong", "longlong", "ulonglong"] if nondecimal else ["long", "longlong"]
    elif suffix in ("ul", "lu"):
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
    raise BootstrapError(f"integer literal {spelling!r} is outside the selected C99 data model")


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
