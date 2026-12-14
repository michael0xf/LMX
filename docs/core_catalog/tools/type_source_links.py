"""Resolve type documentation to retained C declarations and matching LMX.

The table's ``source`` field also serves compiler tooling, so it is not a
reader-facing implementation location.  Most publication links can instead be
derived from the native method index.  The few types without a public method
use reviewed C contexts below; system headers themselves belong to the target
toolchain and are never replaced by a vendor's platform compatibility typedef.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import gzip
import json
from pathlib import Path
import re

from native_type_table import normalize, split_public_type


TABLE = "docs/core_catalog/types/type_table.lmx"
ABI_HEADER = "docs/core_catalog/types/abi_value_bridge.h"
ADAPTERS = "docs/core_catalog/types/native_adapters"
VENDOR = "third_party/lmx_c99_compact/vendor/"


@dataclass(frozen=True)
class Location:
    path: str
    line: int
    role: str


@dataclass(frozen=True)
class TypeSources:
    description: Location
    kind: str
    native: tuple[Location, ...] = ()
    adapter: Location | None = None
    profile: Location | None = None


@dataclass(frozen=True)
class TypeUse:
    method_id: str
    role: str
    name: str | None
    public_type: str
    native_type: str


# These are real conversion APIs, not definitions of the system typedefs.
ABI_NAMES = {
    "_Bool": "bool",
    "size_t": "size", "ptrdiff_t": "ptrdiff", "ssize_t": "ptrdiff",
    "wchar_t": "wchar", "wint_t": "wint", "sig_atomic_t": "sig_atomic",
    "intptr_t": "intptr", "uintptr_t": "uintptr",
    **{f"{sign}int{bits}_t": f"{sign or 'i'}{bits}"
       for sign in ("", "u") for bits in (8, 16, 32, 64)},
    **{f"{sign}int_{kind}{bits}_t": f"{sign}{kind}{bits}"
       for sign in ("", "u") for kind in ("least", "fast")
       for bits in (8, 16, 32, 64)},
}

# Each pattern points to actual code, not a comment or a replacement typedef.
# A system type's declaration still comes from the header named in type_table.
C_CONTEXTS = {
    "clock_t": ("mint/mint.h", r"^\s*clock_t begin = clock\(\);"),
    "mbstate_t": ("dr_libs/dr_wav.h", r"^\s*mbstate_t mbs;"),
    "fenv_t": ("hdf5/src/H5Tinit_float.c", r"^\s*fenv_t\s+saved_fenv;"),
    "jmp_buf": ("libtess2/Source/tess.h", r"^\s*jmp_buf env;"),
    "lconv": ("cjson/cJSON.c", r"^\s*struct lconv \*lconv = localeconv\(\);"),
    "pid_t": ("apr/include/apr_thread_proc.h", r"^\s*pid_t pid;"),
    "uid_t": ("sqlite3/sqlite3.c", r"^static int robustFchown\(int fd, uid_t uid, gid_t gid\)"),
    "gid_t": ("sqlite3/sqlite3.c", r"^static int robustFchown\(int fd, uid_t uid, gid_t gid\)"),
    "socklen_t": ("libevent/bufferevent_sock.c", r"^\s*socklen_t len = sizeof\(bev_p->conn_address\);"),
}


class TypeSourceResolver:
    def __init__(self, root, table):
        self.root = Path(root)
        self.table = table
        self._files = {}
        self._resolved = {}
        self.table_lines = {
            match[1]: number
            for number, line in enumerate(self.lines(TABLE), 1)
            if (match := re.fullmatch(r"(?: {8}| {12})([A-Za-z_]\w*):", line)) and match[1] != "case"
        }
        with gzip.open(self.root / "docs/core_catalog/bindings/index.json.gz", "rt") as stream:
            self.methods = json.load(stream)["entries"]
        self.uses = defaultdict(dict)
        self.native_uses = defaultdict(list)
        for method in self.methods.values():
            for name in [method.get("return")] + [p["type"] for p in method["data"]]:
                if name:
                    self.uses[split_public_type(name)[2]][method["id"]] = method
            mappings = {p["name"]: p for p in method.get("parameter_mapping", ())}
            for parameter in method["data"]:
                mapping = mappings.get(parameter["name"])
                if mapping and mapping.get("c_type"):
                    native_type = normalize(mapping["c_type"])
                    self.native_uses[native_type].append(TypeUse(
                        method["id"], "parameter", parameter["name"], parameter["type"], native_type))
            if method.get("return") and method.get("native_return_source"):
                native_type = normalize(method["native_return_source"])
                self.native_uses[native_type].append(TypeUse(
                    method["id"], "result", None, method["return"], native_type))

    def lines(self, path):
        if path not in self._files:
            self._files[path] = (self.root / path).read_text(encoding="utf-8", errors="replace").splitlines()
        return self._files[path]

    def find(self, path, pattern, role, *, occurrence=0):
        matches = [i for i, line in enumerate(self.lines(path), 1) if re.search(pattern, line)]
        if not matches or occurrence >= len(matches):
            raise ValueError(f"Missing {role} in {path}: {pattern}")
        return Location(path, matches[occurrence], role)

    def method_pair(self, method, use=None):
        """Validate the call, then open its corresponding DATA declaration."""
        native = Location(method["source"]["path"], method["source"]["line"], "declaration")
        if not native.path.endswith((".c", ".h", ".h.in", ".h.generic")):
            raise ValueError("A C type link needs a retained C declaration: " + native.path)
        lines = self.lines(native.path)
        symbol = method["symbol"]
        context = "\n".join(lines[native.line - 1:native.line + 30])
        # Some headers wrap the name in an export macro, e.g. H3_EXPORT(name).
        if not re.search(r"\b" + re.escape(symbol) + r"\b", context):
            raise ValueError(f"Stale C declaration for {symbol}: {native.path}:{native.line}")
        adapter = Location("docs/core_catalog/" + method["adapter_file"], method["body_line"], "adapter")
        body = self.lines(adapter.path)
        name = method["body_path"].rsplit("\\", 1)[-1]
        if (not 0 < adapter.line <= len(body)
                or body[adapter.line - 1].strip() != name + ":"
                or "c." + method["native_symbol"] not in "\n".join(body[adapter.line:adapter.line + 5])):
            raise ValueError(f"Stale LMX adapter for {symbol}: {adapter.path}:{adapter.line}")
        if use is not None:
            data_line = method["data_line"]
            data_name = method["data_path"].rsplit("\\", 1)[-1]
            if (not 0 < data_line < adapter.line
                    or body[data_line - 1].strip() != data_name + ":"):
                raise ValueError(f"Stale LMX DATA for {symbol}: {adapter.path}:{data_line}")
            indent = len(body[data_line - 1]) - len(body[data_line - 1].lstrip()) + 4
            declaration = ("return: " + use.public_type if use.role == "result"
                           else use.public_type + ": " + use.name)
            matches = []
            for number in range(data_line + 1, adapter.line):
                line = body[number - 1]
                if use.role == "result":
                    matched = line == " " * indent + declaration
                else:
                    prefix = " " * indent + use.public_type + ": "
                    names = line[len(prefix):].split() if line.startswith(prefix) else []
                    from lmx_declarations import single
                    matched = (line == " " * indent + single(use.name, use.public_type)
                               or use.name in names and all(name.isidentifier() for name in names))
                if matched:
                    matches.append(number)
            if len(matches) != 1:
                raise ValueError(f"Stale LMX type declaration for {symbol}: "
                                 f"{adapter.path}: {declaration}")
            adapter = Location(adapter.path, matches[0], "adapter")
        return native, adapter

    def indexed_pair(self, row):
        # Different native qualifiers/array contracts may share one ordinary
        # LMX form. The written C declaration and its role select the use;
        # public spelling alone cannot establish that relationship.
        spellings = {normalize(value) for value in row["cSpellings"].split("|") if value}
        spellings.add(normalize(row["cType"]))
        roles = {"parameter", "result"} if row["cRole"] == "any" else {row["cRole"]}

        def eligible(uses):
            return [use for use in uses if use.role in roles and
                    self.methods[use.method_id]["source"]["path"].endswith((".c", ".h", ".h.in", ".h.generic"))]

        candidates = eligible(use for source in spellings for use in self.native_uses[source])
        name = row["lmxType"]
        if not candidates and name in {"FILE", "tm", "timespec"}:
            # FILE/tm/timespec are used through pointers in retained APIs. A
            # pointer to that exact declared type is evidence of its use, but
            # a different const level or an array declarator is not.
            candidates = eligible(use for source, uses in self.native_uses.items()
                                  if any(source.startswith(value + " ") and
                                         re.fullmatch(r"(?:\s*\*)+", source[len(value):])
                                         for value in spellings)
                                  for use in uses)
        if not candidates:
            return None
        preferred = {
            # These headers use the standard type directly. Other candidates
            # introduce same-spelled compatibility types in their own header.
            "native_ssize_t": ("klib/kurl.h", "kurl_read"),
            "timespec": ("minmea/minmea.h", "minmea_gettime"),
        }
        if name in preferred:
            header, symbol = preferred[name]
            candidates = [use for use in candidates
                          if self.methods[use.method_id]["symbol"] == symbol
                          and self.methods[use.method_id]["source"]["path"] == VENDOR + header]
            if not candidates:
                raise ValueError(f"Missing {name} context in {header}")
        # Prefer a short public header declaration; sorting is reproducible.
        def order(use):
            method = self.methods[use.method_id]
            parameter_order = {p["name"]: i for i, p in enumerate(method["data"])}
            return (method["source"]["path"].endswith(".c"), len(method["source_signature"]),
                    method["source"]["path"], method["source"]["line"], method["id"],
                    use.role == "result", parameter_order.get(use.name, len(parameter_order)))

        use = min(candidates, key=order)
        return self.method_pair(self.methods[use.method_id], use)

    def abi_result(self, alias, native_type):
        """Show the bridge's actual result type, not only its DATA heading."""
        path = f"{ADAPTERS}/abi_{alias}.lm2"
        heading = self.find(path, r"^BridgeAbi\w+Read:$", "adapter")
        lines = self.lines(path)
        for number in range(heading.line + 1, len(lines) + 1):
            line = lines[number - 1]
            if line == "    return: " + native_type:
                return Location(path, number, "adapter")
            if line == "    read:" or (line.strip() and not line.startswith(" ")):
                break
        raise ValueError(f"Stale LMX ABI result: {path}: return: {native_type}")

    def polynomial_pair(self, name):
        """Use the retained complex-output C function and its LMX wrapper."""
        scalar = name.removesuffix("_complex")
        symbol = "poly" + ("f" if scalar == "float" else "") + "_findroots_durandkerner"
        native_symbol = "lmx_" + symbol
        header = "docs/core_catalog/bindings/typed/roots.h"
        adapter = "bindings/typed/polynomial.lm2"
        native = self.find(header, r"^LMX_DK_ADAPTER\(" + native_symbol + r", " + scalar + r", " +
                           scalar + r" complex, (?:FLT|DBL)_MAX\)$", "declaration")
        data = self.find("docs/core_catalog/" + adapter,
                         r"^            roots_from_" + scalar + r":$", "adapter")
        body = self.find(data.path, r"^                " + symbol + r":$", "adapter")
        method = {
            "symbol": native_symbol, "native_symbol": native_symbol,
            "source": {"path": native.path, "line": native.line},
            "adapter_file": adapter, "data_line": data.line, "data_path": "roots_from_" + scalar,
            "body_line": body.line, "body_path": symbol,
        }
        use = TypeUse(native_symbol, "parameter", "roots", "@[]" + name,
                      normalize(scalar + " _Complex *"))
        return self.method_pair(method, use)

    def resolve(self, name):
        if name in self._resolved:
            return self._resolved[name]
        row = self.table.rows[name]
        description = Location(TABLE, self.table_lines[name], "description")
        if row["binding"] == "language_type":
            result = TypeSources(description, "language")
        elif row["binding"] == "bootstrap_scalar" and not row["header"]:
            result = TypeSources(description, "builtin")
        elif row["binding"] == "numeric_provider":
            folder = "docs/core_catalog/new_primitives/"
            header = folder + row["header"].split("|")[0]
            declaration = self.find(header, r"^typedef struct " + re.escape(row["cType"]) + r"\s*\{", "declaration")
            operation = row["operations"].split("|")[0]
            body = self.find(row["source"], r"^LmxRefStatus " + re.escape(operation) + r"\(", "implementation")
            profile = self.find(row["profile"], r"^\s+" + re.escape(name) + ":$", "profile")
            result = TypeSources(description, "numeric", (declaration, body), profile=profile)
        elif name in ABI_NAMES:
            alias = ABI_NAMES[name]
            native = self.find(ABI_HEADER, r"^LMX_ABI_DECLARE\(" + re.escape(alias) + r",", "declaration")
            adapter = self.abi_result(alias, row["cType"])
            result = TypeSources(description, "native", (native,), adapter)
        elif name in ("intmax_t", "uintmax_t"):
            alias = name[:-2]
            native = self.find(ABI_HEADER, r"^LmxAbiStatus lmx_abi_parse_" + alias + r"\(", "declaration")
            adapter = self.abi_result(alias, row["cType"])
            result = TypeSources(description, "native", (native,), adapter)
        elif name in ("float_complex", "double_complex"):
            native, adapter = self.polynomial_pair(name)
            result = TypeSources(description, "native", (native,), adapter)
        elif name == "ldouble_complex":
            native = self.find(ABI_HEADER, r"^void lmx_abi_complex_flong_pack\(", "declaration")
            result = TypeSources(description, "native", (native,))
        elif name in C_CONTEXTS:
            path, pattern = C_CONTEXTS[name]
            native = self.find(VENDOR + path, pattern, "use")
            result = TypeSources(description, "native", (native,))
        elif name == "const_uchar_array_32_ptr":
            path = VENDOR + "mbedtls/library/sha256.c"
            alias = self.find(path, r"^typedef const unsigned char \(sha_test_sum_t\)\[32\];", "typedef")
            use = self.find(path, r"^\s*sha_test_sum_t \*sha_test_sum =", "use")
            result = TypeSources(description, "native", (use, alias))
        elif name in ("fpos_t", "fexcept_t"):
            result = TypeSources(description, "system_header")
        elif pair := self.indexed_pair(row):
            result = TypeSources(description, "native", (pair[0],), pair[1])
        else:
            raise ValueError("No reviewed C/LMX source mapping for type " + name)
        self._resolved[name] = result
        return result

    def library_example(self, name, header):
        """Link a library typedef and its actual native_alias descriptor."""
        candidates = [method for method in self.uses[name].values()
                      if method["source"]["path"] == header]
        if not candidates:
            raise ValueError("Missing library type example: " + name)
        method = min(candidates, key=lambda m: m["id"])
        adapter = "docs/core_catalog/" + method["adapter_file"]
        return (
            self.find(header, r"^typedef\b.*\b" + re.escape(name) + r"\b", "declaration"),
            self.find(adapter, r"^\s+" + re.escape(name) + r":$", "description"),
        )
