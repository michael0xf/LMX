"""Shared, conservative C99 type plans for the LMX adapter drafts.

This classifies declarator text; it is not a C parser, a typedef resolver, an
LMX type checker or proof that an ABI is callable. Original spelling, pointer
levels and qualifications stay available. Unknown names remain component-
scoped unresolved types. No size or signedness is inferred from a typedef name.
"""
from __future__ import annotations

from collections import Counter
import re

SCHEMA_VERSION = 1
QUALIFIERS = ("const", "volatile", "restrict")
STORAGE = ("extern", "static", "inline", "register", "auto", "__inline", "__inline__")


def _row(c, lmx, family, header="", *, availability="C99", requirements=(), conversion="checked_native_scalar", recognized=True):
    return {"c_spelling": c, "lmx_type": lmx, "abi_family": family,
            "header": header, "availability": availability,
            "requirements": list(requirements), "conversion": conversion,
            "kernel_name_recognized": recognized}


BASE_TYPES = {
    "void": _row("void", "void", "void", conversion="no_value"),
    "char": _row("char", "char", "plain_char", requirements=("CHAR_BIT and CHAR_MIN from selected target; distinct from signed char",)),
    "signed char": _row("signed char", "schar", "signed_integer"),
    "unsigned char": _row("unsigned char", "uchar", "unsigned_integer"),
    "short": _row("short", "short", "signed_integer"),
    "unsigned short": _row("unsigned short", "ushort", "unsigned_integer"),
    "int": _row("int", "int", "signed_integer"),
    "unsigned int": _row("unsigned int", "unsigned", "unsigned_integer"),
    "long": _row("long", "long", "signed_integer"),
    "unsigned long": _row("unsigned long", "ulong", "unsigned_integer"),
    "long long": _row("long long", "llong", "signed_integer"),
    "unsigned long long": _row("unsigned long long", "ullong", "unsigned_integer"),
    "_Bool": _row("_Bool", "_Bool", "boolean", requirements=("value 0 or 1; sizeof(_Bool) is target-defined, not fixed8",)),
    "float": _row("float", "float", "binary_or_target_real", requirements=("FLT_RADIX, FLT_MANT_DIG, exponent range and exceptional values are target properties",)),
    "double": _row("double", "double", "binary_or_target_real", requirements=("no assumption that C double is IEEE binary64 without target admission",)),
    "long double": _row("long double", "flong", "extended_real", requirements=("preserve native long double; never narrow through double",)),
    "size_t": _row("size_t", "size_t", "unsigned_integer", "stddef.h", requirements=("SIZE_MAX; element count and byte count are distinct units",)),
    "ptrdiff_t": _row("ptrdiff_t", "@BridgeAbi\\Integer", "signed_integer", "stddef.h", recognized=False, conversion="canonical_integer_to_native", requirements=("PTRDIFF_MIN..PTRDIFF_MAX; difference is valid only for pointers in the same array",)),
    "intmax_t": _row("intmax_t", "@BridgeAbi\\Integer", "signed_integer", "stdint.h", recognized=False, conversion="canonical_integer_to_native", requirements=("INTMAX_MIN..INTMAX_MAX; may be wider than long long",)),
    "uintmax_t": _row("uintmax_t", "@BridgeAbi\\Integer", "unsigned_integer", "stdint.h", recognized=False, conversion="canonical_integer_to_native", requirements=("0..UINTMAX_MAX; may be wider than unsigned long long",)),
    "intptr_t": _row("intptr_t", "@BridgeAbi\\Integer", "signed_integer", "stdint.h", recognized=False, availability="OPTIONAL_C99", conversion="canonical_integer_to_native", requirements=("INTPTR_MAX must exist; integer does not grant pointer provenance or resource authority",)),
    "uintptr_t": _row("uintptr_t", "@BridgeAbi\\Integer", "unsigned_integer", "stdint.h", recognized=False, availability="OPTIONAL_C99", conversion="canonical_integer_to_native", requirements=("UINTPTR_MAX must exist; no portable round-trip guarantee for function pointers",)),
    "wchar_t": _row("wchar_t", "@BridgeAbi\\Integer", "wide_character_integer", "stddef.h", recognized=False, conversion="canonical_integer_to_native", requirements=("WCHAR_MIN..WCHAR_MAX; not automatically Unicode scalar, UTF-16 or UTF-32",)),
    "wint_t": _row("wint_t", "@BridgeAbi\\Integer", "wide_character_or_eof", "wchar.h", recognized=False, conversion="canonical_integer_to_native", requirements=("WINT_MIN..WINT_MAX; WEOF separate from an ordinary character",)),
    "sig_atomic_t": _row("sig_atomic_t", "@BridgeAbi\\Integer", "signal_integer", "signal.h", recognized=False, conversion="canonical_integer_to_native", requirements=("SIG_ATOMIC_MIN..SIG_ATOMIC_MAX; does not permit arbitrary actor access from signal handlers",)),
    "time_t": _row("time_t", "@BridgeAbi\\Scalar", "arithmetic_time", "time.h", recognized=False, requirements=("implementation-defined arithmetic type, epoch and resolution; use BridgeData Time conversion",)),
    "clock_t": _row("clock_t", "@BridgeAbi\\Scalar", "arithmetic_clock", "time.h", recognized=False, requirements=("implementation-defined arithmetic type; CLOCKS_PER_SEC and failure sentinel",)),
    "va_list": _row("va_list", "@BridgeAbi\\VaList", "opaque_varargs_state", "stdarg.h", recognized=False, conversion="scoped_native_varargs_only", requirements=("no graph copy or serialization; va_copy/va_end in one valid native activation",)),
    "FILE": _row("FILE", "@BridgeData\\Resource", "opaque_stream_type", "stdio.h", conversion="owner_bound_FILE_pointer", requirements=("FILE is not an independently copyable by-value stream; exact FILE* owner and fclose policy",)),
}

for bits in (8, 16, 32, 64):
    for unsigned in (False, True):
        prefix = "u" if unsigned else ""
        family = "unsigned_integer" if unsigned else "signed_integer"
        name = f"{prefix}int{bits}_t"
        BASE_TYPES[name] = _row(name, f"{'u' if unsigned else 'i'}{bits}", family, "stdint.h",
            availability="OPTIONAL_C99", requirements=(f"{prefix.upper()}INT{bits}_MAX must exist; exact-width type has no padding",))
        for speed in ("least", "fast"):
            name = f"{prefix}int_{speed}{bits}_t"
            BASE_TYPES[name] = _row(name, "@BridgeAbi\\Integer", family, "stdint.h", recognized=False,
                conversion="canonical_integer_to_native", requirements=(f"use {prefix.upper()}INT_{speed.upper()}{bits}_MAX; minimum width is not the actual width",))

for spelling in ("float _Complex", "double _Complex", "long double _Complex"):
    BASE_TYPES[spelling] = _row(spelling, "@BridgeData\\Complex", "complex", "complex.h",
        recognized=False, conversion="typed_complex_components", requirements=("components retain native scalar precision; no cast of a graph Structure to C complex",))

for spelling, header in (("fpos_t", "stdio.h"), ("mbstate_t", "wchar.h"), ("fenv_t", "fenv.h"),
                         ("fexcept_t", "fenv.h"), ("jmp_buf", "setjmp.h")):
    BASE_TYPES[spelling] = _row(spelling, "@BridgeAbi\\NativeValue", "opaque_native_state", header,
        recognized=False, conversion="exact_owner_bound_native_state",
        requirements=("exact selected implementation; no raw graph serialization or representation guess",))

for spelling in ("div_t", "ldiv_t", "lldiv_t"):
    BASE_TYPES[spelling] = _row(spelling, "@BridgeAbi\\NativeRecord", "native_record", "stdlib.h",
        recognized=False, conversion="fieldwise_typed_record", requirements=("quot and rem preserve native integer type; never memcpy graph fields",))


def normalize_base(spelling: str) -> str:
    """Normalize only unambiguous standard spellings; preserve unknown typedefs."""
    spelling = " ".join(spelling.split())
    if spelling == "bool":
        return "_Bool"
    tokens = spelling.split()
    if "complex" in tokens:
        tokens[tokens.index("complex")] = "_Complex"
    counts = Counter(tokens)
    if counts.get("_Complex") == 1:
        rest = [v for v in tokens if v != "_Complex"]
        value = normalize_base(" ".join(rest))
        if value in ("float", "double", "long double"):
            return value + " _Complex"
    if counts == Counter(("long", "double")):
        return "long double"
    if tokens and set(tokens) <= {"signed", "unsigned", "char", "short", "int", "long"}:
        if counts["signed"] > 1 or counts["unsigned"] > 1 or counts["signed"] + counts["unsigned"] > 1:
            return spelling
        if counts["char"]:
            if counts["char"] != 1 or counts["short"] or counts["int"] or counts["long"]:
                return spelling
            return ("unsigned " if counts["unsigned"] else "signed " if counts["signed"] else "") + "char"
        if counts["int"] > 1 or counts["short"] > 1 or counts["long"] > 2 or (counts["short"] and counts["long"]):
            return spelling
        base = "short" if counts["short"] else "long long" if counts["long"] == 2 else "long" if counts["long"] else "int"
        return ("unsigned " if counts["unsigned"] else "") + base
    return spelling


def classify_c_type(c_type: str, *, component: str, parameter: dict | None = None,
                    callback_shape: dict | None = None) -> dict:
    """Return a draft plan. Unknown is an explicit blocked state, never a cast."""
    parameter = parameter or {}
    source = " ".join((c_type or "").split())
    # Count only outer declarator pointers, never stars in a callback's
    # parameter list. This remains deliberately smaller than a C parser.
    first_paren = source.find("(")
    group = suffix = ""
    group_end = -1
    if first_paren >= 0:
        depth = 0
        for position in range(first_paren, len(source)):
            if source[position] == "(":
                depth += 1
            elif source[position] == ")":
                depth -= 1
                if depth == 0:
                    group_end = position
                    group = source[first_paren + 1:position]
                    suffix = source[position + 1:].strip()
                    break
    has_pointer_group = group_end >= 0 and bool(re.match(r"\s*\*", group)) and "(" not in group and ")" not in group
    function_pointer = has_pointer_group and suffix.startswith("(")
    pointer_to_array = has_pointer_group and suffix.startswith("[") and "[" not in group
    callback_array = function_pointer and "[" in group
    complex_nested = has_pointer_group and ("*" in source[:first_paren] or group.count("*") > 1)
    unresolved_nested = complex_nested or (first_paren >= 0 and not (has_pointer_group or parameter.get("callback")))
    declarator_prefix = source[:first_paren].strip() if has_pointer_group else source.split("[", 1)[0]
    outer_text = declarator_prefix + (" " + group if has_pointer_group else "")
    levels = outer_text.split("*")
    qualifications = [{"level": i, "tokens": [q for q in QUALIFIERS if re.search(r"\b" + q + r"\b", part)]}
                      for i, part in enumerate(levels)] if not unresolved_nested and not callback_array and not (parameter.get("callback") and not function_pointer) else None
    without_qualifiers = re.sub(r"\b(?:" + "|".join(QUALIFIERS + STORAGE) + r")\b", " ", declarator_prefix)
    base_text = re.split(r"[\*\[]", without_qualifiers, 1)[0].strip()
    # A parameter name is removed only when the extractor supplied that exact
    # name. An arbitrary unknown final word could be a typedef.
    parameter_name = parameter.get("name")
    if parameter_name and re.fullmatch(r"[A-Za-z_]\w*", parameter_name):
        base_text = re.sub(r"\b" + re.escape(parameter_name) + r"\s*$", "", base_text).strip()
    base = normalize_base(base_text)
    pointer_depth = None if unresolved_nested or callback_array or (parameter.get("callback") and not function_pointer) else outer_text.count("*")
    array_text = group if callback_array else "" if function_pointer else suffix if has_pointer_group else source
    array_bounds = re.findall(r"\[([^\]]*)\]", array_text) if not unresolved_nested else []
    plan = {"schema_version": SCHEMA_VERSION, "c_spelling": source,
            "component": component, "base_spelling": base,
            "qualifiers": qualifications, "pointer_depth": pointer_depth,
            "pointee": None if function_pointer or unresolved_nested else levels[0].strip() if pointer_depth else None,
            "array_bounds": array_bounds, "kind": "unresolved",
            "array_qualifiers": [{"bound": b, "tokens": [q for q in QUALIFIERS if re.search(r"\b" + q + r"\b", b)], "static_minimum": bool(re.search(r"\bstatic\b", b))} for b in array_bounds],
            "declarator_status": "REQUIRES_C_DECLARATOR_RESOLUTION" if unresolved_nested or callback_array else "OUTER_SHAPE_ONLY",
            "abi_family": "component_scoped_unresolved", "lmx_type": "@BridgeAbi\\NativeValue",
            "conversion": "resolve_exact_typedef_before_call", "status": "REQUIRES_TYPE_RESOLUTION",
            "requirements": ["selected compiler/header/build profile; exact source declaration remains authoritative"]}
    if parameter.get("variadic") or source == "...":
        plan.update(kind="variadic", abi_family="finite_varargs", lmx_type="[]lmx", conversion="finite_typed_specialization", status="REQUIRES_VARARGS_SPECIALIZATION")
        plan["requirements"].append("one ordinary []lmx array argument; native specialization consumes its typed elements in order")
        plan["requirements"].append("default argument promotions; exact fixed specialization; no generic va_list from graph")
        return plan
    if callback_shape is not None:
        # callback=True means callback-bearing, not necessarily a callable
        # value. The source resolver distinguishes a function typedef F from
        # a function-pointer typedef P: F* is direct, P* addresses a cell.
        shape = callback_shape.get("slot_kind")
        plan["callback_shape"] = callback_shape
        plan["declarator_status"] = "CALLBACK_SHAPE_SOURCE_EVIDENCE"
        plan["qualifiers"] = None
        if shape == "callback_pointer_cell":
            depth = callback_shape.get("indirection")
            if type(depth) is not int or depth < 1:
                raise ValueError("Callback cell requires a proved positive indirection")
            plan.update(kind="pointer", abi_family="callback_pointer_cell",
                        lmx_type="@BridgeAbi\\Pointer", pointer_depth=depth + 1,
                        conversion="admitted_callback_pointer_cell", status="REQUIRES_CALLBACK_SLOT_ADAPTER")
            plan["requirements"] += [
                "native slot stores the exact function-pointer type; never cast function pointers through void*, integers or graph storage",
                "bind target to an owner-bound ScalarCell; admit out/inout/in direction, nullability and indirection before allocating native temporaries",
                "pin each cell and retained function-pointer owner for the full foreign call; publish outputs only under the operation success/error contract",
                "out does not read an uninitialized cell; returned native function-pointer values retain exact ABI and library/trampoline lifetime; no automatic LMX trampoline replacement"]
            return plan
        if shape == "callback_array":
            plan.update(kind="array", abi_family="callback_array", lmx_type="@BridgeAbi\\NativeArray",
                        pointer_depth=None, conversion="typed_callback_array", status="REQUIRES_CALLBACK_ARRAY_ADAPTER")
            plan["requirements"] += [
                "exact function-pointer element type, array dimensions and parameter adjustment; no object-pointer array cast",
                "admit count/stride, input/output direction and writable disjoint or explicitly allowed overlapping cells",
                "retain array storage and each function-pointer owner until native use ends; publish authorized outputs only after conversion and operation status checks"]
            return plan
        if shape == "direct_callback_value":
            if callback_shape.get("indirection") != 0:
                raise ValueError("Direct callback requires zero additional indirection")
            plan.update(kind="callback", abi_family="function_pointer", lmx_type="@BridgeAbi\\Callback",
                        pointer_depth=1, pointee=None, conversion="exact_signature_trampoline", status="REQUIRES_CALLBACK_ADAPTER")
            plan["requirements"] += [
                "source-resolved direct function-pointer parameter; exact calling convention, signature and retained owner are still required",
                "ordinary C callback uses an admitted synchronous LMX callable and typed return; no implicit Message wait or callback stack suspension"]
            return plan
        if shape not in {"unresolved", "not_callback"}:
            raise ValueError("Unknown callback slot shape: " + repr(shape))
        plan.update(pointer_depth=None, pointee=None,
                    conversion="resolve_callback_declarator_before_call", status="REQUIRES_CALLBACK_SHAPE_RESOLUTION")
        plan["requirements"].append("callback-bearing source flag is insufficient; resolve exact typedef/declarator and selected profile before native lowering")
        return plan
    if unresolved_nested:
        plan["requirements"].append("nested declarator unresolved; pointer depth and qualifier levels intentionally unknown; source callback flag does not override outer-declarator ambiguity")
        return plan
    if callback_array:
        plan.update(kind="array", abi_family="callback_array", lmx_type="@BridgeAbi\\NativeArray", conversion="typed_callback_array", status="REQUIRES_CALLBACK_ARRAY_ADAPTER")
        plan["requirements"] += ["resolve array-of-function-pointer declarator, bounds and parameter adjustment", "each callback has exact calling convention, signature and lifetime"]
        return plan
    if parameter.get("callback") and not function_pointer:
        plan.update(pointer_depth=None, pointee=None, qualifiers=None,
                    conversion="resolve_callback_typedef_shape_before_call", status="REQUIRES_CALLBACK_SHAPE_RESOLUTION")
        plan["requirements"].append("resolve the source callback typedef before choosing direct value, pointer-to-callback cell or callback array; a star outside a typedef is not proof of which case applies")
        return plan
    if function_pointer:
        plan.update(kind="callback", abi_family="function_pointer", lmx_type="@BridgeAbi\\Callback", conversion="exact_signature_trampoline", status="REQUIRES_CALLBACK_ADAPTER")
        plan["requirements"] += ["calling convention, result/argument types and userdata lifetime", "ordinary C callback uses an admitted ordinary LMX call and typed return to C; owner/context/thread contract must be proved; Message occurs only when explicitly written by the program", "a future-result-only asynchronous action lacks this return contract and fails ordinary callable admission; no implicit awaiting or callback stack suspension"]
        return plan
    if pointer_to_array:
        plan.update(kind="pointer", abi_family="pointer_to_array", lmx_type="@BridgeAbi\\Pointer", conversion="admitted_pointer_to_array", status="REQUIRES_POINTER_ADAPTER")
        plan["requirements"] += ["native pointed-to array dimensions determine pointer stepping", "logical subregion, alignment, owner and retention; not a pointer-to-pointer"]
        return plan
    if array_bounds or parameter.get("array"):
        plan.update(kind="array", abi_family="native_array", lmx_type="@BridgeAbi\\NativeArray", conversion="admitted_typed_array", status="REQUIRES_ARRAY_ADAPTER")
        plan["requirements"] += ["declarator dimensions and parameter array adjustment", "actual element TypeRef, logical subregion, count/stride/alignment/owner and retention"]
        return plan
    if pointer_depth or parameter.get("pointer"):
        plan.update(kind="pointer", abi_family="object_pointer", lmx_type="@BridgeAbi\\Pointer", conversion="admitted_typed_pointer", status="REQUIRES_POINTER_ADAPTER")
        plan["requirements"] += ["pointer depth and qualifier level are not interchangeable", "nullability, direction, pointee extent, owner, retention and release must be explicit"]
        if "restrict" in source:
            plan["requirements"].append("selected call must satisfy restrict aliasing obligations")
        if "volatile" in source:
            plan["requirements"].append("use actual typed volatile access; no ordinary cached copy semantics")
        return plan
    row = BASE_TYPES.get(base)
    if row:
        plan.update(row)
        plan["c_spelling"] = source
        plan["requirements"] = ["selected compiler/header/build profile; exact source declaration remains authoritative"] + list(row["requirements"])
        plan["kind"] = "void" if base == "void" else "scalar" if row["abi_family"] not in {"native_record", "opaque_native_state", "opaque_varargs_state", "opaque_stream_type"} else row["abi_family"]
        plan["status"] = "DRAFT_NATIVE_PROFILE_REQUIRED"
        if row["availability"] == "OPTIONAL_C99":
            plan["requirements"].append("absence is UNSUPPORTED, never replacement by a different-width type")
        if base == "FILE":
            plan["status"] = "REQUIRES_POINTER_OR_HANDLE_CONTRACT"
        if base == "jmp_buf":
            plan["requirements"].append("longjmp may not cross active LMX finally/owner frames")
        return plan
    if re.match(r"(?:struct|union)\s+[A-Za-z_]\w*$", base):
        plan.update(kind="record", abi_family="native_record", lmx_type="@BridgeAbi\\NativeRecord", conversion="fieldwise_typed_record", status="REQUIRES_RECORD_LAYOUT")
        plan["requirements"] += ["exact fields and active union member; padding/bitfields/flexible members not graph layout"]
    elif re.match(r"enum\s+[A-Za-z_]\w*$", base):
        plan.update(kind="enum", abi_family="native_enum", lmx_type="@BridgeAbi\\Enum", conversion="checked_enum_domain", status="REQUIRES_ENUM_PROFILE")
        plan["requirements"].append("enum representation and accepted enumerators/flag combinations belong to selected API")
    return plan
