"""Make convert_impl.lm2 for selfbuild from the tables primitive.convert and primitive.description.

Run from anywhere: python -I -B dev/leaf_writer/sonnet/convert/make_convert_impl.py
Writes convert_impl.lm2 and COVERAGE.tsv next to this file. Standard library only. Before writing, it checks the
generated conditions on a Python model of two C profiles (the checks are modelled, the L2 text is not built or run)
and compares the eight bodies of l2src/convert_impl.lm2 with the generated ones.
"""
import re
import shlex
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TYPE_TABLE = ROOT / "selfbuild/src/l2src/primitive.lm2"
CONVERT_TABLE = ROOT / "selfbuild/src/l2src/convert.lm2"
OLD_BODIES = ROOT / "l2src/convert_impl.lm2"
TEMPLATE_KINDS = ("identity", "widen", "narrow", "sign", "float", "trunc", "flag")
INFINITE = 1 << 200


def table(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    first = next(i for i, line in enumerate(lines) if line.strip() == "rows:") + 1
    found = []
    for number, line in enumerate(lines[first:], first + 1):
        if line.startswith("end:"):
            return found
        if line.strip():
            found.append((number, shlex.split(line)))
    sys.exit("no end of the table in " + str(path))


types = {}
for _, cells in table(TYPE_TABLE):
    assert len(cells) == 15, cells
    types[cells[0]] = {"cell": cells[1], "semantic": cells[2], "width": cells[11], "range": cells[12],
                       "spelling": cells[13], "fields": cells[1:]}

# The width the active profile (MinGW x86-64) gives to a "profile" row, by the C spelling of the rows compared.
PROFILE_WIDTH = {"char": 8, "float": 32, "double": 64, "_Bool": 8}


def description(name):
    """The fields of a primitive description (the row's name is not one), the width as the profile resolves it."""
    fields = list(types[name]["fields"])
    width = types[name]["width"]
    if width.startswith("fixed"):
        fields[10] = int(width[5:])
    elif types[name]["spelling"] in PROFILE_WIDTH:
        fields[10] = PROFILE_WIDTH[types[name]["spelling"]]
    return tuple(fields)


def integral(name):
    return types[name]["semantic"] in ("integer", "count", "flag")


def floating(name):
    return types[name]["semantic"] == "float"


# ---- limits of a destination row: the range column ----
BY_SPELLING = {"char": ("CHAR_MIN", "CHAR_MAX"), "short": ("SHRT_MIN", "SHRT_MAX"), "int": ("INT_MIN", "INT_MAX"),
               "signed": ("INT_MIN", "INT_MAX"), "long": ("LONG_MIN", "LONG_MAX"),
               "long long": ("LLONG_MIN", "LLONG_MAX"), "unsigned": ("0", "UINT_MAX"), "float": (None, "FLT_MAX")}


def limits(name):
    """(low, high) tokens of the row: numbers as written or C macro names."""
    text = types[name]["range"]
    if text.startswith("C99-"):
        return BY_SPELLING[types[name]["spelling"]]
    low, high = re.sub(r"\(profile\)$", "", text).split("..")
    return low, high


def written(token):
    if re.fullmatch(r"-\d+", token):
        return "(0 - %s)" % token[1:]
    return token if re.fullmatch(r"\d+", token) else "c." + token


# ---- which values a type may hold on any C99 profile (may) and holds on every one (must); CHAR_BIT is 8 ----
def span(bits, signed):
    return (-(1 << (bits - 1)), (1 << (bits - 1)) - 1) if signed else (0, (1 << bits) - 1)


MAY, MUST, RANK = {}, {}, {}
for names, bits, signed, rank, unbounded in (
        (("schar",), 8, True, 1, False), (("uchar",), 8, False, 1, False), (("short",), 16, True, 2, True),
        (("ushort",), 16, False, 2, True), (("int", "signed"), 16, True, 3, True),
        (("unsigned", "uint"), 16, False, 3, True), (("long",), 32, True, 4, True), (("ulong",), 32, False, 4, True),
        (("llong",), 64, True, 5, True), (("ullong",), 64, False, 5, True), (("size_t",), 16, False, None, True),
        (("i8", "int8"), 8, True, None, False), (("u8", "uint8"), 8, False, None, False),
        (("i16",), 16, True, None, False), (("u16",), 16, False, None, False), (("i32",), 32, True, None, False),
        (("u32",), 32, False, None, False), (("i64",), 64, True, None, False), (("u64",), 64, False, None, False)):
    for name in names:
        MUST[name] = span(bits, signed)
        MAY[name] = ((-INFINITE if signed else 0), INFINITE) if unbounded else span(bits, signed)
        RANK[name] = (rank, signed)
MAY["char"], MUST["char"] = (-128, 255), (0, 127)
MAY["Boolean"], MUST["Boolean"] = (-128, 127), (-1, 1)
MAY["bool"] = MUST["bool"] = MAY["_Bool"] = MUST["_Bool"] = (0, 1)


def rank_fits(source, target):
    """A basic C type holds every value of a basic type of the same signedness and no higher rank; an unsigned one
    holds every nonnegative value of a signed one of no higher rank."""
    first, second = RANK.get(source, (None, None)), RANK.get(target, (None, None))
    if first[0] is None or second[0] is None or first[0] > second[0]:
        return False
    return first[1] == second[1] or (first[1] and not second[1])


def upper_needed(source, target):
    return not (MAY[source][1] <= MUST[target][1] or rank_fits(source, target))


def lower_needed(source, target):
    if MAY[source][0] >= MUST[target][0]:
        return False
    signed_target = limits(target)[0] != "0"
    return not (signed_target and rank_fits(source, target))


# ---- the checks: each is (L2 condition, model(value, profile) -> refuse) ----
def wrap_llong(value):
    return (value + (1 << 63)) % (1 << 64) - (1 << 63)


def wrap_ullong(value):
    return value % (1 << 64)


def number(token, profile):
    return int(token) if re.fullmatch(r"-?\d+", token) else profile[token]


def integer_checks(source, target):
    low, high = limits(target)
    signed_source = MAY[source][0] < 0
    found = []
    if low == "0":
        if signed_source and lower_needed(source, target):
            found.append(("n < 0", lambda v, p: v < 0))
        if upper_needed(source, target):
            found.append(("(cast: (ullong) n) > %s" % written(high),
                          lambda v, p, h=high: wrap_ullong(v) > number(h, p)))
    elif signed_source:
        parts = []
        if lower_needed(source, target):
            parts.append(("(cast: (llong) n) < %s" % written(low),
                          lambda v, p, l=low: wrap_llong(v) < number(l, p)))
        if upper_needed(source, target):
            parts.append(("(cast: (llong) n) > %s" % written(high),
                          lambda v, p, h=high: wrap_llong(v) > number(h, p)))
        if parts:
            found.append((" || ".join(text for text, _ in parts),
                          lambda v, p, both=parts: any(model(v, p) for _, model in both)))
    elif upper_needed(source, target):
        # The source is unsigned: through llong a large value would wrap to a negative one and pass.
        found.append(("(cast: (ullong) n) > (cast: (ullong) %s)" % written(high),
                      lambda v, p, h=high: wrap_ullong(v) > wrap_ullong(number(h, p))))
    return found


def past_the_maximum(token, unsigned):
    """The first value past an integer maximum, exact in any binary floating type: (max / 2 + 1) * 2."""
    mark = "U" if unsigned else ""
    return ("(cast: (flong) (%s / 2%s + 1%s)) * (cast: (flong) 2)" % (written(token), mark, mark),
            lambda p, t=token: (number(t, p) // 2 + 1) * 2)


def to_float32(value):
    if value != value or value in (float("inf"), float("-inf")):
        return value
    try:
        return struct.unpack("f", struct.pack("f", value))[0]
    except OverflowError:
        return float("inf") if value > 0 else float("-inf")


def as_target(value, target):
    return to_float32(float(value)) if types[target]["spelling"] == "float" else float(value)


def int_to_float_checks(source, target):
    low, high = limits(source)
    text, past = past_the_maximum(high, low == "0")
    there = "(cast: (%s) n)" % target
    return [("(cast: (flong) %s) >= %s" % (there, text), lambda v, p: as_target(v, target) >= past(p)),
            ("(cast: (%s) %s) != n" % (source, there), lambda v, p: int(as_target(v, target)) != v)]


def float_to_int_checks(source, target):
    low, high = limits(target)
    text, past = past_the_maximum(high, low == "0")
    there = "(cast: (%s) n)" % target
    return [("n - n != (cast: (%s) 0)" % source, lambda v, p: v - v != 0),
            ("(cast: (flong) n) < (cast: (flong) %s)" % written(low), lambda v, p, l=low: v < number(l, p)),
            ("(cast: (flong) n) >= %s" % text, lambda v, p: v >= past(p)),
            ("(cast: (%s) %s) != n" % (source, there), lambda v, p: float(int(v)) != v)]


def float_to_float_checks(source, target):
    if types[target]["spelling"] != "float" or types[source]["spelling"] == "float":
        return []  # C99: the destination holds every value of the source.
    largest = "(cast: (%s) %s)" % (source, written(limits(target)[1]))
    finite = "n - n = (cast: (%s) 0)" % source
    return [("%s && n > %s" % (finite, largest), lambda v, p: v - v == 0 and v > p["FLT_MAX"]),
            ("%s && n < (cast: (%s) 0) - %s" % (finite, source, largest),
             lambda v, p: v - v == 0 and v < -p["FLT_MAX"]),
            ("(cast: (%s) (cast: (%s) n)) != n" % (source, target), lambda v, p: to_float32(v) != v)]


def checks(source, target):
    if integral(source) and integral(target):
        return integer_checks(source, target)
    if integral(source) and floating(target):
        return int_to_float_checks(source, target)
    if floating(source) and integral(target):
        return float_to_int_checks(source, target)
    return float_to_float_checks(source, target)


def body(receiver, source, target, found):
    """The one shape of a converter. The declaration form is the one the template names and the translator reads."""
    lines = ["fn: %s (%s: n) %s" % (receiver, source, target)]
    if found:
        lines.append("    throws: range")
    for condition, _ in found:
        lines += ["    if: " + condition, "        throw: range"]
    # a final return outdented closes a body of other lines; a body of the return alone is indented, or the
    # translator sees no body
    lines.append(("return: (cast: (%s) n)" if found else "    return: (cast: (%s) n)") % target)
    return "\n".join(lines) + "\n"


# ---- the model: two C profiles, boundary samples ----
def profile(long_bits):
    found = {"CHAR_MIN": -128, "CHAR_MAX": 127, "SCHAR_MIN": -128, "SCHAR_MAX": 127, "UCHAR_MAX": 255,
             "SHRT_MIN": -32768, "SHRT_MAX": 32767, "USHRT_MAX": 65535, "FLT_MAX": (2 - 2.0 ** -23) * 2.0 ** 127}
    for bits, signed, unsigned in ((32, ("INT", "INT32"), ("UINT", "UINT32")), (long_bits, ("LONG",), ("ULONG",)),
                                   (64, ("LLONG", "INT64"), ("ULLONG", "UINT64", "SIZE"))):
        for name in signed:
            found[name + "_MIN"], found[name + "_MAX"] = span(bits, True)
        for name in unsigned:
            found[name + "_MAX"] = span(bits, False)[1]
    for bits in (8, 16):
        found["INT%d_MIN" % bits], found["INT%d_MAX" % bits] = span(bits, True)
        found["UINT%d_MAX" % bits] = span(bits, False)[1]
    return found


PROFILES = {"long 32 (MinGW x86-64)": profile(32), "long 64 (LP64)": profile(64)}


def held(name, p):
    """The values the source row holds on the profile (a Boolean source is its C type int8_t)."""
    if name == "Boolean":
        return span(8, True)
    low, high = limits(name)
    return number(low, p), number(high, p)


def samples(source, target, p):
    if floating(source):
        found = [0.0, -0.0, 0.5, -0.5, 1.0, -1.0, 1.5, float("inf"), float("-inf"), float("nan"), 0.1, 1e300, -1e300,
                 p["FLT_MAX"], -p["FLT_MAX"], p["FLT_MAX"] * 2, 16777217.0]
        for bits in (7, 8, 15, 16, 31, 32, 63, 64):
            for centre in (2.0 ** bits, -(2.0 ** bits)):
                found += [centre, centre - 1, centre + 1, centre - 0.5, centre + 0.5]
        if types[source]["spelling"] == "float":
            found = [to_float32(v) for v in found]
        return found
    low, high = held(source, p)
    found = {low, low + 1, -1, 0, 1, 2, high - 1, high, (1 << 24) + 1, (1 << 53) + 1}
    if integral(target):
        for edge in held(target, p):
            found |= {edge - 1, edge, edge + 1}
    return sorted(v for v in found if low <= v <= high)


def expected_refusal(value, source, target, p):
    if integral(target):
        if floating(source) and (value - value != 0 or float(int(value)) != value):
            return True
        low, high = (number(t, p) for t in limits(target))
        return not low <= value <= high
    there = as_target(value, target)
    if floating(source):
        narrowing = types[target]["spelling"] == "float" and types[source]["spelling"] != "float"
        return narrowing and there != value  # NaN differs from itself: refused by the round trip.
    return there != value


def refuses(found, value, p):
    return any(model(value, p) for _, model in found)  # The ifs run in order; the first that holds refuses.


# ---- the table ----
rows, receivers, coverage, verified = table(CONVERT_TABLE), {}, [], 0
for line, cells in rows:
    assert len(cells) == 6, cells
    source, target, forbidden, kind, receiver = cells[:5]
    missing = [t for t in (source, target) if t not in types or types[t]["cell"] != "1"]
    note = ""
    if forbidden == "1":
        status = "no body: forbidden row, kind %s" % kind
    elif kind not in TEMPLATE_KINDS:
        status = "no body: kind %s" % kind  # outside the template's kinds
        if missing:
            note = "no type row: " + ", ".join(missing)
    elif kind == "identity":
        assert receiver == "None", cells
        status = "identity, no method"
    elif missing:
        status = "no body: no type row " + ", ".join(missing)
    else:
        assert receiver != "None" and all(integral(t) or floating(t) for t in (source, target)), cells
        status = "body"
        found = checks(source, target)
        for label, p in PROFILES.items():
            for value in samples(source, target, p):
                got, want = refuses(found, value, p), expected_refusal(value, source, target, p)
                assert got == want, (receiver, source, target, label, value, got, want)
                verified += 1
        if receiver in receivers:
            # One receiver serves two rows only when both pairs are equal by fields: one description for admission
            # (Fable 12.2). Otherwise the table is defective and no method is invented.
            first = receivers[receiver]
            alike = all(description(a) == description(b)
                        for a, b in ((first["source"], source), (first["target"], target)))
            note = "shared receiver, declared (%s) %s" % (first["source"], first["target"])
            if not alike:
                status = "no body: table defect"
                note = "receiver of unequal rows, declared (%s) %s" % (first["source"], first["target"])
        else:
            receivers[receiver] = {"source": source, "target": target, "found": found, "line": line}
            if not found:
                note = "no check: all values fit"
    coverage.append({"line": line, "from": source, "to": target, "kind": kind, "receiver": receiver,
                     "status": status, "note": note})
for row in coverage:
    if row["status"].startswith("no body") and row["receiver"] in receivers:
        row["note"] = "receiver generated for %s -> %s" % (
            receivers[row["receiver"]]["source"], receivers[row["receiver"]]["target"])


# ---- the eight old bodies ----
def old_bodies():
    found, current = {}, None
    for line in OLD_BODIES.read_text(encoding="utf-8").split("\n"):
        head = re.match(r"fn: (\w+) \((\w+): n\) (\w+)", line)
        if head:
            current = found[head.group(1)] = {"source": head.group(2), "target": head.group(3), "atoms": []}
        elif line.strip().startswith("if: "):
            for atom in line.strip()[4:].split("||"):
                match = re.fullmatch(r"n (<|>) (\d+)U?", atom.strip())
                assert match, line
                current["atoms"].append((match.group(1), int(match.group(2))))
    return found


old = old_bodies()
assert len(old) == 8, sorted(old)
differences = {}
for receiver, was in old.items():
    new = receivers[receiver]
    assert (was["source"], was["target"]) == (new["source"], new["target"]), receiver
    report = set()
    for label, p in PROFILES.items():
        low, high = held(was["source"], p)
        points = set(samples(was["source"], was["target"], p)) | {v for v in (-129, -128, -1, 0, 127, 128, 255, 256)
                                                                  if low <= v <= high}
        report |= {v for v in points
                   if any(v < n if op == "<" else v > n for op, n in was["atoms"]) != refuses(new["found"], v, p)}
    differences[receiver] = ", ".join(str(v) for v in sorted(report))
    verdict = "old body DIFFERS at " + differences[receiver] if report else "old body: same (modelled)"
    row = next(r for r in coverage if r["receiver"] == receiver and r["status"] == "body")
    row["note"] = (row["note"] + "; " if row["note"] else "") + verdict

# ---- the product ----
header = OLD_BODIES.read_text(encoding="utf-8").split("\n")[:6]
assert all(line.startswith("#") for line in header), header
product = "\n".join(header) + "\n"
product += "# Generated by dev/leaf_writer/sonnet/convert/make_convert_impl.py from convert.lm2 and primitive.lm2.\n"
product += "# Do not edit by hand.\n\n"
product += 'include: "<float.h>" "<limits.h>" "<stdint.h>"\n'
for receiver, made in receivers.items():
    product += "\n" + body(receiver, made["source"], made["target"], made["found"])
assert all(len(line) <= 120 for line in product.split("\n"))
assert not [c for c in product if ord(c) < 32 and c != "\n"]
(HERE / "convert_impl.lm2").write_text(product, encoding="utf-8", newline="\n")
columns = ("line", "from", "to", "kind", "receiver", "status", "note")
covered = "convert.lm2 line\tfrom\tto\tkind\treceiver\tbody or reason\tnote\n"
covered += "".join("\t".join(str(row[c]) for c in columns) + "\n" for row in coverage)
assert all(len(line) <= 120 for line in covered.split("\n")), max(covered.split("\n"), key=len)
(HERE / "COVERAGE.tsv").write_text(covered, encoding="utf-8", newline="\n")

counts = {}
for row in coverage:
    key = row["status"]
    if key.startswith("no body: no type row"):
        key = "no body: a type outside the table"
    counts[key] = counts.get(key, 0) + 1
print("table rows", len(coverage), "methods", len(receivers))
for key in sorted(counts):
    print(" %3d  %s" % (counts[key], key))
print("methods with a check", sum(bool(m["found"]) for m in receivers.values()),
      "without", sum(not m["found"] for m in receivers.values()))
print("modelled outcomes", verified)
for receiver in old:
    print("old", receiver, differences[receiver] or "same")
