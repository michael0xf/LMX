"""Lower the closed bootstrap subset to ordinary C99 methods.

The compiler's trees exist only during translation. Generated code contains no
Python, opcode dispatcher, evaluator, or dependency on the former LMX runtime.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import re

from model import (Type, Scope, Field, Signature, Program, FOREIGN_TYPES, FOREIGN_MEMBERS, analyze, declaration,
                   match_actuals, method_parameters, parse_type, resolve)
from syntax import BootstrapError, Expr, Statement, Token, parse_expression
from runtime import PRELUDE
from numeric import NumericABI, literal_type, arithmetic_type, guard_c
from arrays import extent_count, initializer_elements, string_length, validate_count
from requirements import Requirements, validate_construction


INT = Type("scalar", "int")
CHAR = Type("scalar", "char")
DOUBLE = Type("scalar", "double")
SIZE = Type("scalar", "size_t")
VOID = Type("void", "void")
STATIC_BINARY = frozenset(("+", "-", "*", "/", "%", "<<", ">>", "&", "|", "^"))
C_RETURNS = {}
for _names, _type in (
    ("malloc calloc realloc memcpy memmove memset memchr bsearch", Type("pointer")),
    ("strdup strchr strrchr strstr strpbrk strtok strcpy strncpy strcat strncat strerror getenv fgets gets getcwd _getcwd", Type("pointer", "", CHAR)),
    ("strlen strspn strcspn fread fwrite strxfrm", SIZE),
    ("free exit _Exit abort rewind clearerr perror setbuf qsort srand", VOID),
    ("fopen freopen tmpfile", Type("pointer", "", Type("c", "FILE"))),
    ("printf fprintf sprintf snprintf vprintf vfprintf vsprintf vsnprintf puts putchar fputs fputc fgetc getc getchar ungetc feof ferror fclose fflush fseek fgetpos fsetpos remove rename setvbuf scanf fscanf sscanf vscanf vfscanf vsscanf strcmp strncmp strcoll memcmp atoi abs rand system atexit isalnum isalpha isblank iscntrl isdigit isgraph islower isprint ispunct isspace isupper isxdigit tolower toupper mblen mbtowc wctomb", INT),
    ("ftell atol labs strtol", Type("scalar", "long")),
    ("strtoul", Type("scalar", "ulong")),
    ("atoll llabs strtoll", Type("scalar", "longlong")),
    ("strtoull", Type("scalar", "ulonglong")),
    ("atof strtod", DOUBLE),
    ("strtof", Type("scalar", "float")),
    ("strtold", Type("scalar", "ldouble")),
):
    for _name in _names.split():
        C_RETURNS[_name] = _type
for _name in "acos asin atan atan2 cos sin tan acosh asinh atanh cosh sinh tanh exp exp2 expm1 log log10 log1p log2 logb sqrt cbrt hypot pow erf erfc tgamma lgamma ceil floor nearbyint rint round trunc fmod remainder copysign nan nextafter fdim fmax fmin fma fabs frexp ldexp modf scalbn scalbln".split():
    for _suffix, _type in (("", DOUBLE), ("f", Type("scalar", "float")), ("l", Type("scalar", "ldouble"))):
        C_RETURNS[_name + _suffix] = _type
C_CONSTANTS = {name: INT for name in "EOF SEEK_SET SEEK_CUR SEEK_END EXIT_SUCCESS EXIT_FAILURE BUFSIZ FILENAME_MAX TMP_MAX L_tmpnam RAND_MAX CHAR_BIT CHAR_MIN CHAR_MAX SCHAR_MIN SCHAR_MAX UCHAR_MAX SHRT_MIN SHRT_MAX USHRT_MAX INT_MIN INT_MAX UINT_MAX".split()}
C_CONSTANTS.update({"SIZE_MAX": SIZE, "NULL": Type("pointer"),
                    "stdin": Type("pointer", "", Type("c", "FILE")),
                    "stdout": Type("pointer", "", Type("c", "FILE")),
                    "stderr": Type("pointer", "", Type("c", "FILE"))})
C_ATOMIC = {"__atomic_load_n": 2, "__atomic_exchange_n": 3, "__atomic_store_n": 3,
            "__atomic_fetch_add": 3, "__atomic_fetch_sub": 3}
C_CONSTANTS.update({name: INT for name in ("__ATOMIC_RELAXED", "__ATOMIC_ACQUIRE", "__ATOMIC_RELEASE", "__ATOMIC_ACQ_REL", "__ATOMIC_SEQ_CST")})
# The foreign header supplies the platform layout and prototypes. These facts
# retain the actual return TYPE; an opaque pthread_t is never guessed to be int.
for _name in ("pthread_create pthread_join pthread_detach pthread_equal pthread_mutex_init pthread_mutex_destroy "
              "pthread_mutex_lock pthread_mutex_trylock pthread_mutex_unlock pthread_mutexattr_init "
              "pthread_mutexattr_destroy pthread_mutexattr_settype pthread_cond_init pthread_cond_destroy "
              "pthread_cond_wait pthread_cond_timedwait pthread_cond_signal pthread_cond_broadcast "
              "pthread_condattr_init pthread_condattr_destroy pthread_condattr_setclock "
              "clock_gettime nanosleep sched_yield").split():
    C_RETURNS[_name] = INT
C_RETURNS.update({"pthread_self": Type("c", "pthread_t"), "Sleep": VOID,
    "GetCurrentThreadId": Type("c", "DWORD"), "GetTickCount64": Type("c", "ULONGLONG"),
    "GetLastError": Type("c", "DWORD"), "WaitForSingleObject": Type("c", "DWORD"),
    "CloseHandle": Type("c", "BOOL"), "CreateThread": Type("c", "HANDLE"),
    "InitializeCriticalSection": VOID, "DeleteCriticalSection": VOID,
    "EnterCriticalSection": VOID, "LeaveCriticalSection": VOID,
    "InitializeConditionVariable": VOID, "SleepConditionVariableCS": Type("c", "BOOL"),
    "WakeConditionVariable": VOID, "WakeAllConditionVariable": VOID,
    "lmx_callback_release": VOID, "lmx_callback_status": INT, "lmx_callback_call": INT,
    "lmx_callback_result": Type("pointer")})
C_CONSTANTS.update({name: INT for name in ("CLOCK_REALTIME", "CLOCK_MONOTONIC", "ETIMEDOUT", "EBUSY", "EINTR", "errno", "PTHREAD_MUTEX_RECURSIVE")})
C_CONSTANTS.update({name: Type("c", "DWORD") for name in ("INFINITE", "WAIT_OBJECT_0", "WAIT_TIMEOUT")})
C_CONSTANTS.update({"lmx_callback_posix": Type("c", "LmxPosixCallback"),
                    "lmx_callback_win32": Type("c", "LmxWin32Callback")})
for _prefix, _type in (("UINT", "uint"), ("LONG", "long"), ("ULONG", "ulong"),
                        ("LLONG", "longlong"), ("ULLONG", "ulonglong")):
    C_CONSTANTS[_prefix + "_MAX"] = Type("scalar", _type)
    if not _prefix.startswith("U"):
        C_CONSTANTS[_prefix + "_MIN"] = Type("scalar", _type)
SCALAR_C = {
    "bool": "int", "byte": "unsigned char", "sbyte": "signed char",
    "schar": "signed char", "uchar": "unsigned char", "ushort": "unsigned short",
    "uint": "unsigned int", "ulong": "unsigned long", "longlong": "long long",
    "ulonglong": "unsigned long long", "ldouble": "long double",
    "ssize_t": "ptrdiff_t",
}


def ident(value: str) -> str:
    readable = re.sub(r"[^A-Za-z0-9_]", "_", value)[:45]
    return "l_" + readable + "_" + hashlib.sha256(value.encode()).hexdigest()[:12]


def quote(value: str) -> str:
    # Fixed octal escapes keep UTF-8 bytes independent of the C source locale.
    out = ['"']
    for byte in value.encode("utf-8"):
        if byte in (34, 92):
            out.append("\\" + chr(byte))
        elif 32 <= byte < 127:
            out.append(chr(byte))
        else:
            out.append("\\%03o" % byte)
    return "".join(out) + '"'


def expr_path(expr: Expr) -> str | None:
    if expr.kind == "name":
        return expr.value
    if expr.kind == "path":
        prefix = expr_path(expr.args[0])
        if prefix is not None:
            separator = "." if expr.token and expr.token.text == "." else "\\"
            return prefix + separator + expr.value
    if expr.kind == "unary" and expr.value == "@":
        return expr_path(expr.args[0])
    return None


def pointer_signature(typ: Type) -> Scope | None:
    if typ.kind == "pointer" and isinstance(typ.target, Type) and typ.target.kind == "signature":
        return typ.target.target
    if typ.kind == "signature":
        return typ.target
    return None


def record_scope(typ: Type) -> Scope | None:
    if typ.kind == "record":
        return typ.target
    if typ.kind == "pointer" and isinstance(typ.target, Type):
        return record_scope(typ.target)
    return None


@dataclass
class Value:
    code: str
    type: Type
    place: str | None = None
    field: Field | None = None
    scope: Scope | None = None


@dataclass
class ForeignMember:
    name: str
    type: Type


class Backend:
    def __init__(self, program: Program, abi: NumericABI):
        self.program = program
        self.abi = abi
        owners = set()
        for method in program.methods:
            owner = method.parent
            while owner is not None:
                owners.add(owner)
                owner = owner.parent
        self.groups = []
        self.sequence = 0
        self.top_statements = [statement for filename in program.files
                               for statement in program.source_statements[filename]]
        self.root_indices = {id(program.by_node[id(statement)]): index
                             for index, statement in enumerate(self.top_statements)
                             if id(statement) in program.by_node}
        self.signature_groups = []
        for signature in program.signatures.values():
            if signature.data not in self.signature_groups:
                self.signature_groups.append(signature.data)
        self.record_models = []
        self.callback_signatures = []
        self.uses_callbacks = False
        for field in program.fields_by_node.values():
            self.require_storage_type(field.type, field.node.tokens[0])
            if (field.type.kind == "c" and field.type.name in program.c_layouts
                    and field.scope not in program.c_registry_scopes and not field.scope.is_method):
                raise BootstrapError("native C layout DATA values use a typed pointer in this bootstrap slice", field.node.tokens[0])
            if field.type.kind == "record":
                if field.init is not None:
                    raise BootstrapError("record construction from another value is outside the bootstrap subset; pass a typed pointer", field.node.tokens[0])
                self.require_record_model(field.type.target, field.node.tokens[0])
        validate_construction(self.record_models)
        # Every source Scope remains in GraphEmitter. Runtime namespaces and
        # lazy getters belong only to DATA consumed by compiled methods (plus
        # constructed record models), not to every unconsumed written body.
        owners.update(self.record_models)
        self.groups = [scope for scope in program.scopes
                       if scope in owners and not scope.is_method and scope not in program.c_registry_scopes]
        self.requirements = Requirements(program)
        for method in program.methods:
            result = self.method_result(method)
            if result.kind == "c" and result.name in program.c_layouts:
                raise BootstrapError("native C layout results use a typed pointer in this bootstrap slice", method.node.tokens[0])

    def c_declarations(self) -> str:
        """Print foreign C records from the existing layout receiver's facts."""
        descriptions = self.program.c_layouts
        lines = [f"typedef struct {name} {name};" for name in descriptions]
        done = set()
        def emit(name):
            if name in done:
                return
            description = descriptions[name]
            for item in description.fields:
                if item.type.kind == "c":
                    emit(item.type.name)
            lines.append(f"struct {name} {{")
            for item in description.fields:
                lines.append(f"    {self.ctype(item.type)} {item.name};")
            lines.append("};")
            done.add(name)
        for name in descriptions:
            emit(name)
        if self.program.c_tls:
            lines += ["#ifdef _MSC_VER", "#define LMX_THREAD_LOCAL __declspec(thread)", "#else",
                      "#define LMX_THREAD_LOCAL __thread", "#endif"]
            for item in self.program.c_tls.values():
                lines.append(f"static LMX_THREAD_LOCAL {self.ctype(item.type)} {item.name} = 0;")
        return "\n".join(lines)

    def c_field(self, typ: Type, name: str, token: Token | None) -> Field | None:
        if typ.kind == "pointer" and isinstance(typ.target, Type):
            typ = typ.target
        if typ.kind != "c":
            return None
        description = self.program.c_layouts.get(typ.name)
        if description is None:
            if typ.name in FOREIGN_MEMBERS and name in FOREIGN_MEMBERS[typ.name]:
                return ForeignMember(name, FOREIGN_MEMBERS[typ.name][name])
            raise BootstrapError(f"C field access needs a layout description for {typ.name!r}", token)
        found = next((item for item in description.fields if item.name == name), None)
        if found is None:
            raise BootstrapError(f"C layout {typ.name!r} has no field {name!r}", token)
        return found

    def require_storage_type(self, typ: Type, token: Token):
        if typ.kind == "array":
            if typ.target.kind not in ("scalar", "pointer"):
                raise BootstrapError("the bootstrap dense Array element must be a scalar or pointer", token)
            extent_count(typ, max_count=(1 << self.abi.pointer_bits) - 1)
        if typ.kind == "pointer" and isinstance(typ.target, Type):
            self.require_storage_type(typ.target, token)

    def require_record_model(self, scope: Scope, token: Token):
        if scope in self.record_models:
            return
        if scope.is_method or scope.children or scope.signatures or scope.result is not None or len(scope.statements) != len(scope.fields):
            raise BootstrapError("bootstrap record instances require a plain field model; methods and nested named groups are outside this construction slice", token)
        self.record_models.append(scope)
        for field in scope.fields.values():
            if field.type.kind == "record":
                self.require_record_model(field.type.target, token)
            elif field.init is not None and field.type.kind != "array" and self.literal_expr(field.init) is None and self.static_pointer_target(field) is None:
                raise BootstrapError("computed record-model defaults are outside the bootstrap subset", field.node.tokens[0])

    def name(self, scope: Scope) -> str:
        return ident("\\".join(scope.path))

    def field_name(self, field: Field) -> str:
        return ident(field.name)

    def ctype(self, typ: Type) -> str:
        if typ.kind == "void":
            return "void"
        if typ.kind == "scalar":
            return SCALAR_C.get(typ.name, typ.name)
        if typ.kind == "c":
            return "struct timespec" if typ.name == "timespec" else typ.name
        if typ.kind in ("array", "record", "signature"):
            return "Lmx *"
        if typ.kind == "pointer":
            if typ.target is None:
                return "void *"
            if isinstance(typ.target, Type) and typ.target.kind in ("record", "array", "signature"):
                return "Lmx *"
            return self.ctype(typ.target) + " *"
        raise ValueError(f"unknown TYPE kind {typ.kind}")

    def type_name(self, typ: Type) -> str:
        if typ.kind == "pointer":
            return "@" + (self.type_name(typ.target) if isinstance(typ.target, Type) else "")
        if typ.kind == "array":
            return "".join("[" + (str(n) if n is not None else "") + "]" for n in typ.extent) + self.type_name(typ.target)
        if typ.kind in ("record", "signature") and isinstance(typ.target, Scope):
            return ("signature:" if typ.kind == "signature" else "record:") + "\\".join(typ.target.path)
        return typ.name

    def sizeof_type(self, typ: Type) -> str:
        return "sizeof(Lmx)" if typ.kind in ("record", "array") else f"sizeof({self.ctype(typ)})"

    def type_ref(self, typ: Type) -> str:
        spelling = self.type_name(typ)
        if typ.kind == "void":
            return f"lm_type(e, {quote(spelling)}, 0, 1)"
        native = self.ctype(typ)
        if typ.kind == "array":
            extents = typ.extent or (None,)
            shape = ", ".join("SIZE_MAX" if n is None else str(n) for n in extents)
            return f"lm_array_type(e, {self.type_ref(typ.target)}, {len(extents)}, (const size_t[]){{{shape}}})"
        size = "sizeof(Lmx)" if typ.kind in ("record", "array") else f"sizeof({native})"
        alignment = "LM_ALIGN(Lmx)" if typ.kind in ("record", "array") else f"LM_ALIGN({native})"
        if typ.kind == "pointer":
            target = typ.target if isinstance(typ.target, Type) else VOID
            return f"lm_type_target(e, \"pointer\", {size}, {alignment}, {self.type_ref(target)})"
        if typ.kind in ("record", "signature") and isinstance(typ.target, Scope):
            index = self.requirements.index(typ)
            return f"lm_type_target(e, {quote(typ.kind)}, {size}, {alignment}, (Lmx *)e->requirements->storage[{index}])"
        return f"lm_type(e, {quote(spelling)}, {size}, {alignment})"

    def requirement_graph(self) -> str:
        lines = ["static void lm_prepare_requirements(LmContext *e) {"]
        entries = self.requirements.entries
        lines.append(f"    e->requirements = lm_structure(e, e->structure_type, NULL, {len(entries)});")
        # Reserve every description before its TYPE edges; recursive pointer
        # requirements close through these same ordinary graph objects.
        for index, (kind, scope) in enumerate(entries):
            count = len(scope.fields) + int(kind == "signature")
            lines.append(f"    e->requirements->storage[{index}] = lm_structure(e, e->structure_type, e->requirements, {count});")
        for index, (kind, scope) in enumerate(entries):
            fields = list(scope.fields.values())
            if kind == "record":
                fields.sort(key=lambda field: field.name.encode("utf-8"))
            lines.extend(["    {", f"        Lmx *description = (Lmx *)e->requirements->storage[{index}];"])
            for position, field in enumerate(fields):
                lines.append(f"        description->storage[{position}] = (void *){self.type_ref(field.type)};")
                if kind == "record":
                    lines.append(f"        lm_name(e, &description->storage[{position}], {quote(field.name)});")
            if kind == "signature":
                lines.append(f"        description->storage[{len(fields)}] = (void *){self.type_ref(scope.result or VOID)};")
                lines.append(f"        lm_name(e, &description->storage[{len(fields)}], \"return\");")
            lines.append("    }")
        lines.append("}")
        return "\n".join(lines)

    def scope_ref(self, scope: Scope) -> str:
        chain = []
        current = scope
        while current.parent is not None:
            chain.append(current.index)
            current = current.parent
        expression = f"((Lmx *)e->root->storage[{self.root_indices[id(current)]}])"
        for index in reversed(chain):
            expression = f"((Lmx *){expression}->storage[{index}])"
        return expression

    def graph_place(self, field: Field) -> str:
        return f"(({self.ctype(field.type)} *){self.scope_ref(field.scope)}->storage[{field.index}])"

    def literal_expr(self, expr: Expr | None, typ: Type | None = None) -> str | None:
        if expr is None:
            return None
        if expr.kind in ("number", "string", "char"):
            if expr.kind == "number" and expr.value.lower().startswith("0b"):
                return str(int(expr.value[2:].rstrip("uUlL"), 2))
            return expr.value
        if expr.kind in ("unary", "binary"):
            return self.static_number(expr)
        if expr.kind == "group" and len(expr.args) == 1:
            return self.literal_expr(expr.args[0], typ)
        return None

    def static_number(self, expr: Expr) -> str | None:
        """A number written as an expression of numeric literals: C text of the constant expression.

        The translator does not evaluate it; the C compiler folds the same expression with the same C99 arithmetic,
        so a number may stand wherever a literal may.
        """
        if expr.kind in ("number", "char"):
            return self.literal_expr(expr)
        if expr.kind == "group" and len(expr.args) == 1:
            inner = self.static_number(expr.args[0])
            return f"({inner})" if inner is not None else None
        if expr.kind == "unary" and expr.value in ("+", "-", "~", "!"):
            operand = self.static_number(expr.args[0])
            return f"({expr.value}{operand})" if operand is not None else None
        if expr.kind == "binary" and expr.value in STATIC_BINARY:
            left, right = self.static_number(expr.args[0]), self.static_number(expr.args[1])
            return f"({left} {expr.value} {right})" if left is not None and right is not None else None
        return None

    def terminal(self, field: Field) -> bool:
        init = field.init
        while init is not None and init.kind == "group" and len(init.args) == 1:
            init = init.args[0]
        return field.type.kind in ("scalar", "pointer", "c") and (
            init is None or (self.literal_expr(init) is not None and init.kind != "string")
            or self.static_pointer_target(field) is not None
        )

    def static_pointer_target(self, field: Field) -> Scope | None:
        if field.type.kind != "pointer" or field.init is None:
            return None
        expression = field.init
        while expression.kind == "group" and len(expression.args) == 1:
            expression = expression.args[0]
        if expression.kind == "unary" and expression.value == "@":
            expression = expression.args[0]
        elif pointer_signature(field.type) is None:
            return None
        path = expr_path(expression)
        if path is None:
            return None
        try:
            target = self.lookup(field.scope, path, expression.token)
        except BootstrapError:
            return None
        if isinstance(target, Scope):
            value = Value(self.scope_ref(target), Type("pointer", "", Type("record", target.name, target)), scope=target)
            self.compatible(field.type, value, field.node.tokens[0])
            return target
        return None

    def lookup(self, scope: Scope, name: str, token: Token | None = None):
        try:
            return resolve(scope, name, self.program, token=token)
        except (KeyError, ValueError) as error:
            raise BootstrapError(f"unknown name {name!r}", token or scope.node.tokens[0]) from error

    def method_result(self, method: Scope) -> Type:
        return method.parent.result or VOID

    def parameters(self, method: Scope) -> str:
        parts = ["LmContext *e"]
        for field in method_parameters(method):
            name = self.field_name(field)
            parts.extend((f"int has_{name}", f"{self.ctype(field.type)} arg_{name}"))
        return ", ".join(parts)

    def initialize_frame(self, emitter, scope: Scope, pointer: str):
        emitter.line(f"memset({pointer}, 0, sizeof *({pointer}));")
        emitter.line(f"({pointer})->base.owner = {self.scope_ref(scope)};")
        for field in scope.fields.values():
            if field.init is not None and self.terminal(field):
                name = self.field_name(field)
                emitter.line(f"({pointer})->{name} = *{self.graph_place(field)};")
                emitter.line(f"({pointer})->ready_{name} = 1;")

    def method_target(self, scope: Scope, expr: Expr) -> tuple[Scope, Scope | None]:
        path = expr_path(expr)
        if path is None:
            raise BootstrapError("the bootstrap requires a statically described method target", expr.token)
        target = self.lookup(scope, path, expr.token)
        if isinstance(target, Scope):
            if not target.is_method:
                raise BootstrapError(f"{path!r} is DATA, not a supported method body", expr.token)
            return target, None
        if isinstance(target, Field):
            signature = pointer_signature(target.type)
            if signature is not None and target.init is not None:
                body_path = expr_path(target.init)
                body = self.lookup(target.scope, body_path, expr.token) if body_path else None
                if isinstance(body, Scope) and body.is_method:
                    return body, signature
        raise BootstrapError("call target has no supported method signature", expr.token)

    def compatible(self, expected: Type, actual: Value, token: Token | None):
        if expected == actual.type:
            return
        if expected.kind == "scalar" and actual.type.kind == "scalar":
            return
        if expected.kind == "pointer":
            signature = pointer_signature(expected)
            actual_signature = pointer_signature(actual.type)
            if signature is not None and actual_signature is not None:
                if ([f.type for f in signature.fields.values()] == [f.type for f in actual_signature.fields.values()]
                        and (signature.result or VOID) == (actual_signature.result or VOID)):
                    return
            if signature is not None and actual.scope is not None and actual.scope.is_method:
                if [f.type for f in signature.fields.values()] == [f.type for f in actual.scope.parent.fields.values()] and (signature.result or VOID) == self.method_result(actual.scope):
                    return
            if actual.type.kind == "pointer":
                if (expected.target is None or actual.type.target is None
                        or isinstance(expected.target, Type) and expected.target.kind == "void"
                        or isinstance(actual.type.target, Type) and actual.type.target.kind == "void"
                        or expected.target == actual.type.target
                        or record_scope(expected) is not None and record_scope(expected) is record_scope(actual.type)):
                    return
            if actual.type.kind == "record" and record_scope(expected) is record_scope(actual.type):
                return
            if actual.type.kind == "scalar" and actual.type.name not in ("float", "double", "ldouble"):
                # Native L2 numeric addresses have the ordinary address interpretation.
                return
        if expected.kind == "array" and actual.type.kind == "array" and expected.target == actual.type.target:
            if len(expected.extent) == len(actual.type.extent) and all(a is None or a == b for a, b in zip(expected.extent, actual.type.extent)):
                return
        if expected.kind == "record" and actual.type.kind == "record" and expected.target is actual.type.target:
            return
        raise BootstrapError(f"cannot supply {self.type_name(actual.type)} to {self.type_name(expected)}", token)

    def convert(self, expected: Type, actual: Value, token: Token | None) -> str:
        self.compatible(expected, actual, token)
        if expected.kind == "pointer" and actual.type.kind == "scalar":
            return f"(({self.ctype(expected)})(uintptr_t)({actual.code}))"
        return actual.code

    def frames(self) -> str:
        lines = []
        for scope in self.groups:
            name = self.name(scope)
            lines.append(f"typedef struct Frame_{name} {{ LmActivation base;")
            for field in scope.fields.values():
                fname = self.field_name(field)
                lines.append(f"    {self.ctype(field.type)} {fname}; unsigned char ready_{fname};")
            lines.append(f"}} Frame_{name};")
        for scope in self.groups:
            name = self.name(scope)
            lines.append(f"static Frame_{name} *frame_{name}(LmContext *e) {{")
            lines.append(f"    LmActivation *p = lm_bound(e, {self.scope_ref(scope)});")
            lines.append(f"    if (!p) p = lm_find(e, {self.scope_ref(scope)});")
            lines.append('    if (!p) lm_fail("inactive lexical DATA");')
            lines.append(f"    return (Frame_{name} *)p;\n}}")
            for field in scope.fields.values():
                lines.append(f"static {self.ctype(field.type)} get_{name}_{self.field_name(field)}(LmContext *e);")
            if scope in self.record_models:
                lines.append(f"static Lmx *instance_{name}(LmContext *e, Lmx *parent);")
        for method in self.program.methods:
            result = self.ctype(self.method_result(method))
            lines.append(f"static {result} call_{self.name(method)}({self.parameters(method)});")
            lines.append(f"static {result} body_{self.name(method)}(LmContext *e);")
        for signature in self.signature_groups:
            parts = ["LmContext *"]
            for field in signature.fields.values():
                parts.extend(("int", self.ctype(field.type)))
            name = self.name(signature)
            lines.append(f"typedef {self.ctype(signature.result or VOID)} (*Native_{name})({', '.join(parts)});")
            lines.append(f"static Native_{name} native_{name}(LmContext *e, Lmx *target);")
        for signature in self.callback_signatures:
            lines.append(f"static void invoke_callback_{self.name(signature)}(LmxCallback *packet);")
        return "\n".join(lines)

    def callback_entries(self):
        lines = []
        for signature in self.callback_signatures:
            name = self.name(signature)
            field = next(iter(signature.fields.values()))
            result = signature.result or VOID
            invocation = f"native_{name}(&packet->context, packet->target)(&packet->context, 1, ({self.ctype(field.type)})packet->argument)"
            lines.append(f"static void invoke_callback_{name}(LmxCallback *packet) {{")
            if result.kind == "pointer":
                lines.append(f"    packet->result = (void *){invocation};")
            else:
                lines.append(f"    packet->status = {invocation};")
            lines.append("}")
        return "\n".join(lines)

    def acquire(self, emitter, owner):
        emitter.line("LmActivation *saved = e->active;")
        for scope in (owner,):
            name = self.name(scope)
            emitter.line(f"Frame_{name} local_{name};")
            emitter.line(f"Frame_{name} *f_{name} = (Frame_{name} *)lm_find(e, {self.scope_ref(scope)});")
            emitter.line(f"if (!f_{name}) {{")
            emitter.indent += 1
            self.initialize_frame(emitter, scope, f"&local_{name}")
            emitter.line(f"f_{name} = &local_{name};")
            emitter.line(f"f_{name}->base.previous = e->active;")
            emitter.line(f"e->active = &f_{name}->base;")
            emitter.indent -= 1
            emitter.line("}")

    def alias_readers(self):
        output = []
        for scope in self.groups:
            name = self.name(scope)
            for field in scope.fields.values():
                if pointer_signature(field.type) is None:
                    continue
                fname = self.field_name(field)
                emitter = Body(self, scope)
                emitter.line(f"static Lmx *read_{name}_{fname}(LmContext *e) {{")
                emitter.indent += 1
                self.acquire(emitter, scope)
                emitter.line(f"Lmx *target = get_{name}_{fname}(e);")
                emitter.line("e->active = saved;")
                emitter.line("return target;")
                emitter.indent -= 1
                emitter.line("}")
                output.extend(emitter.lines)
        return "\n".join(output)

    def native_entries(self):
        lines = ["static void lm_register_methods(LmContext *e) {", "    (void)e;"]
        for method in self.program.methods:
            for signature in self.signature_groups:
                if [f.type for f in signature.fields.values()] != [f.type for f in method_parameters(method)] or (signature.result or VOID) != self.method_result(method):
                    continue
                name = self.name(signature)
                lines.extend([
                    "    {",
                    f"        Native_{name} entry = call_{self.name(method)};",
                    f"        Lmx *target = {self.scope_ref(method)};",
                    "        Lmx *row = lm_structure(e, e->structure_type, e->native, 2);",
                    "        row->storage[0] = lm_record(e, e->pointer_type, sizeof target, LM_ALIGN(Lmx *), &target);",
                    f"        row->storage[1] = lm_record(e, lm_type_target(e, {quote('native:' + name)}, sizeof entry, LM_ALIGN(Native_{name}), {self.scope_ref(signature)}), sizeof entry, LM_ALIGN(Native_{name}), &entry);",
                    "        lm_name(e, &row->storage[0], \"target\");",
                    "        lm_name(e, &row->storage[1], \"entry\");",
                    "        lm_append(e, e->native, row);",
                    "    }",
                ])
                # Equal ABI aliases can use the same compatible C function pointer.
                break
        lines.append("}")
        for signature in self.signature_groups:
            name = self.name(signature)
            lines.extend([
                f"static Native_{name} native_{name}(LmContext *e, Lmx *target) {{",
                "    size_t i;",
                "    for (i = 0; i < e->native->length; ++i) {",
                "        Lmx *row = (Lmx *)e->native->storage[i];",
                "        if (*(Lmx **)row->storage[0] == target)",
                f"            return *(Native_{name} *)row->storage[1];",
                "    }",
                '    lm_fail("method reference has no admitted native entry");',
                "    return NULL;",
                "}",
            ])
        return "\n".join(lines)

    def getters(self) -> str:
        output = []
        for scope in self.groups:
            name = self.name(scope)
            for field in scope.fields.values():
                fname = self.field_name(field)
                emitter = Body(self, scope)
                emitter.line(f"static {self.ctype(field.type)} get_{name}_{fname}(LmContext *e) {{")
                emitter.indent += 1
                emitter.line(f"Frame_{name} *f = frame_{name}(e);")
                if field.init is not None or field.type.kind in ("array", "record"):
                    emitter.line(f"if (!f->ready_{fname}) {{")
                    emitter.indent += 1
                    if self.terminal(field) and field.init is not None:
                        value = Value(f"*{self.graph_place(field)}", field.type)
                    elif field.type.kind == "record" and field.init is None:
                        value = Value(f"instance_{self.name(field.type.target)}(e, {self.scope_ref(scope)})", field.type)
                    elif field.type.kind == "array":
                        value = emitter.make_array(field.type, field.init, self.scope_ref(scope))
                    else:
                        value = emitter.expression(field.init, field.type)
                    emitter.line(f"f->{fname} = {self.convert(field.type, value, field.node.tokens[0])};")
                    emitter.line(f"f->ready_{fname} = 1;")
                    emitter.indent -= 1
                    emitter.line("}")
                emitter.line(f"return f->{fname};")
                emitter.indent -= 1
                emitter.line("}")
                output.extend(emitter.lines)
        return "\n".join(output)

    def instances(self) -> str:
        output = []
        for scope in self.record_models:
            emitter = Body(self, scope)
            emitter.line(f"static Lmx *instance_{self.name(scope)}(LmContext *e, Lmx *parent) {{")
            emitter.indent += 1
            typ = Type("record", scope.name, scope)
            emitter.line(f"Lmx *object = lm_structure(e, {self.type_ref(typ)}, parent, {len(scope.statements)});")
            for field in scope.fields.values():
                token = field.node.tokens[0]
                if field.type.kind == "array":
                    value = emitter.make_array(field.type, field.init, "object")
                    emitter.line(f"object->storage[{field.index}] = {value.code};")
                elif field.type.kind == "record":
                    emitter.line(f"object->storage[{field.index}] = instance_{self.name(field.type.target)}(e, object);")
                elif field.init is None:
                    emitter.line(f"object->storage[{field.index}] = lm_record(e, lm_absent_type(e, {self.type_ref(field.type)}), 0, 1, NULL);")
                else:
                    target = self.static_pointer_target(field)
                    value = Value(self.scope_ref(target), field.type) if target is not None else emitter.expression(field.init, field.type)
                    temp = emitter.temp(field.type, self.convert(field.type, value, token))
                    native = self.ctype(field.type)
                    emitter.line(f"object->storage[{field.index}] = lm_record(e, {self.type_ref(field.type)}, sizeof({native}), LM_ALIGN({native}), &{temp});")
                emitter.line(f"lm_name(e, &object->storage[{field.index}], {quote(field.name)});")
            emitter.line("return object;")
            emitter.indent -= 1
            emitter.line("}")
            output.extend(emitter.lines)
        return "\n".join(output)

    def wrappers(self) -> str:
        output = []
        for method in self.program.methods:
            emitter = Body(self, method)
            result = self.method_result(method)
            emitter.line(f"static {self.ctype(result)} call_{self.name(method)}({self.parameters(method)}) {{")
            emitter.indent += 1
            emitter.line("LmActivation *saved = e->active;")
            ancestors = []
            scope = method.parent
            ancestors.append(scope)
            for scope in reversed(ancestors):
                name = self.name(scope)
                emitter.line(f"Frame_{name} local_{name};")
                emitter.line(f"Frame_{name} *f_{name} = (Frame_{name} *)lm_find(e, {self.scope_ref(scope)});")
                emitter.line(f"if (!f_{name}) {{")
                emitter.indent += 1
                self.initialize_frame(emitter, scope, f"&local_{name}")
                emitter.line(f"f_{name} = &local_{name};")
                emitter.line(f"f_{name}->base.previous = e->active;")
                emitter.line(f"e->active = &f_{name}->base;")
                emitter.indent -= 1
                emitter.line("}")
            parent_name = self.name(method.parent)
            for field in method_parameters(method):
                fname = self.field_name(field)
                emitter.line(f"if (has_{fname}) {{")
                emitter.indent += 1
                if field.type.kind == "array":
                    emitter.line(f"if (f_{parent_name}->ready_{fname}) {{")
                    emitter.indent += 1
                    emitter.line(f"lm_array_copy(f_{parent_name}->{fname}, arg_{fname}, sizeof({self.ctype(field.type.target)}));")
                    emitter.indent -= 1
                    emitter.line("} else {")
                    emitter.indent += 1
                    value = emitter.array_from_value(field.type, Value(f"arg_{fname}", field.type), self.scope_ref(method.parent), field.node.tokens[0])
                    emitter.line(f"f_{parent_name}->{fname} = {value.code};")
                    emitter.indent -= 1
                    emitter.line("}")
                elif field.type.kind == "record":
                    emitter.line('lm_fail("record actual escaped static bootstrap admission");')
                else:
                    emitter.line(f"f_{parent_name}->{fname} = arg_{fname};")
                emitter.line(f"f_{parent_name}->ready_{fname} = 1;")
                emitter.indent -= 1
                emitter.line("}")
            if result.kind == "void":
                emitter.line(f"body_{self.name(method)}(e);")
                emitter.line("e->active = saved;")
            else:
                emitter.line(f"{self.ctype(result)} result = body_{self.name(method)}(e);")
                emitter.line("e->active = saved;")
                emitter.line("return result;")
            emitter.indent -= 1
            emitter.line("}")
            output.extend(emitter.lines)
        return "\n".join(output)

    def compile(self, entry: Scope, observations: list[str]) -> str:
        from graph import GraphEmitter
        bodies = []
        for method in self.program.methods:
            emitter = Body(self, method)
            result = self.method_result(method)
            emitter.line(f"static {self.ctype(result)} body_{self.name(method)}(LmContext *e) {{")
            emitter.indent += 1
            emitter.begin_bindings()
            emitter.statements(method.statements)
            if result.kind != "void":
                message = "method finished without a result: " + "\\".join(method.path)
                emitter.line(f"lm_fail({quote(message)});")
                emitter.line(f"return ({self.ctype(result)})0;")
            else:
                emitter.line("e->bindings = saved_bindings;")
            emitter.indent -= 1
            emitter.line("}")
            bodies.extend(emitter.lines)
        getters = self.getters()
        instances = self.instances()
        wrappers = self.wrappers()
        generated = ["/* Generated by the temporary LMX bootstrap; C99. */",
                     ("#define LMX_CALLBACKS 1\n" if self.uses_callbacks else "") + PRELUDE, guard_c(self.abi)]
        for header in sorted(set(self.program.includes)):
            generated.append("#include " + (header if header.startswith("<") else quote(header)))
        generated.append(self.c_declarations())
        generated.append(self.frames())
        generated.append(self.requirement_graph())
        generated.append(GraphEmitter(self.program, self).emit())
        generated.append(getters)
        generated.append(instances)
        generated.append(wrappers)
        generated.append(self.native_entries())
        generated.append(self.callback_entries())
        generated.append("\n".join(bodies))
        emitter = Body(self, entry)
        emitter.line("static int lm_R0(void) {")
        emitter.indent += 1
        emitter.line("LmContext context;")
        emitter.line("LmContext *e = &context;")
        emitter.line("lm_context_init(e);")
        emitter.line("lm_build_graph(e);")
        emitter.line("lm_register_methods(e);")
        invocation = self.empty_call(entry)
        if self.method_result(entry).kind == "void":
            emitter.line(invocation + ";")
            emitter.line("int result = 0;")
        else:
            emitter.line(f"int result = (int){invocation};")
        for path in observations:
            field = self.lookup(entry, path)
            if not isinstance(field, Field) or not self.terminal(field) or field.init is None:
                raise BootstrapError("--observe requires a ready scalar graph field", entry.node.tokens[0])
            if field.type.kind != "scalar":
                raise BootstrapError("--observe supports numeric graph fields", field.node.tokens[0])
            value = f"*{self.graph_place(field)}"
            if field.type.name in ("float", "double", "ldouble"):
                emitter.line(f'printf("%s=%.17Lg\\n", {quote(path)}, (long double)({value}));')
            elif field.type.name.startswith("u") or field.type.name in ("size_t", "byte"):
                emitter.line(f'printf("%s=%llu\\n", {quote(path)}, (unsigned long long)({value}));')
            else:
                emitter.line(f'printf("%s=%lld\\n", {quote(path)}, (long long)({value}));')
        emitter.line("lm_context_destroy(e);")
        emitter.line("return result;")
        emitter.indent -= 1
        emitter.line("}")
        emitter.line("int main(void) { return lm_R0(); }")
        generated.append("\n".join(emitter.lines))
        return "\n\n".join(generated) + "\n"

    def empty_call(self, method: Scope) -> str:
        arguments = ["e"]
        for field in method_parameters(method):
            arguments.extend(("0", f"({self.ctype(field.type)})0"))
        return f"call_{self.name(method)}({', '.join(arguments)})"


class Body:
    def __init__(self, backend: Backend, scope: Scope):
        self.b = backend
        self.scope = scope
        self.locals: dict[str, Value] = {}
        self.lines: list[str] = []
        self.indent = 0
        self.loop_depth = 0
        self.binding_scope = False

    def begin_bindings(self):
        self.binding_scope = True
        self.line("LmBinding *saved_bindings = e->bindings;")
        self.line("e->bindings = NULL;")
        ancestors = []
        owner = self.scope.parent
        while owner is not None:
            ancestors.append(owner)
            owner = owner.parent
        for owner in reversed(ancestors):
            name = self.b.name(owner)
            self.line(f"Frame_{name} fallback_{name};")
            self.line(f"Frame_{name} *lexical_{name} = (Frame_{name} *)lm_find(e, {self.b.scope_ref(owner)});")
            self.line(f"if (!lexical_{name}) {{")
            self.indent += 1
            self.b.initialize_frame(self, owner, f"&fallback_{name}")
            self.line(f"lexical_{name} = &fallback_{name};")
            self.indent -= 1
            self.line("}")
            self.line(f"LmBinding binding_{name} = {{ {self.b.scope_ref(owner)}, &lexical_{name}->base, e->bindings }};")
            self.line(f"e->bindings = &binding_{name};")

    def line(self, text: str):
        self.lines.append("    " * self.indent + text)

    def temp(self, typ: Type, code: str) -> str:
        self.b.sequence += 1
        name = f"v_{self.b.sequence}"
        self.line(f"{self.b.ctype(typ)} {name} = {code};")
        return name

    def saved(self, value: Value) -> Value:
        if value.type.kind == "void":
            raise BootstrapError("a procedure has no value", self.scope.node.tokens[0])
        return Value(self.temp(value.type, value.code), value.type, scope=value.scope)

    def field(self, field: Field, *, graph=False) -> Value:
        if graph:
            if not self.b.terminal(field) or field.init is None:
                raise BootstrapError("graph access requires a ready terminal value; an uninitialized or computed declaration has no such place", field.node.tokens[0])
            place = self.b.graph_place(field)
            return Value(f"*{place}", field.type, place, field)
        group = self.b.name(field.scope)
        fname = self.b.field_name(field)
        return Value(f"get_{group}_{fname}(e)", field.type,
                     f"&frame_{group}(e)->{fname}", field)

    def resolve_value(self, expr: Expr) -> Value:
        if expr.value in self.locals:
            value = self.locals[expr.value]
            if value.field is not None and expr.token is not None:
                self.b.program.record_resolution(expr.token, str(expr.value), value.field)
            return self.locals[expr.value]
        if expr.value == "node":
            owner = self.scope.parent if self.scope.is_method else self.scope
            return Value(self.b.scope_ref(owner), Type("record", owner.name, owner), scope=owner)
        target = self.b.lookup(self.scope, expr.value, expr.token)
        if isinstance(target, Field):
            return self.field(target)
        if isinstance(target, Scope):
            return Value(self.b.scope_ref(target), Type("record", target.name, target), scope=target)
        raise BootstrapError("a signature is a TYPE, not an ordinary runtime value", expr.token)

    def type_of(self, expr: Expr) -> Type:
        """Description inspection: never append evaluation code to self.lines."""
        if expr.kind == "number":
            return literal_type(expr.value, self.b.abi)
        if expr.kind == "string":
            return self.string_type(expr)
        if expr.kind == "char":
            return Type("scalar", "wchar_t") if expr.value.startswith("L") else INT
        if expr.kind == "name":
            if expr.value.startswith("c."):
                item = self.b.program.c_tls.get(expr.value[2:])
                typ = item.type if item is not None else C_CONSTANTS.get(expr.value[2:])
                if typ is None:
                    raise BootstrapError("C constant has no bootstrap ABI description", expr.token)
                return typ
            if expr.value in self.locals:
                return self.locals[expr.value].type
            if expr.value == "node":
                owner = self.scope.parent if self.scope.is_method else self.scope
                return Type("record", owner.name, owner)
            value = self.b.lookup(self.scope, expr.value, expr.token)
            if isinstance(value, Field):
                return value.type
            if isinstance(value, Scope):
                return Type("record", value.name, value)
        if expr.kind == "group" and len(expr.args) == 1:
            return self.type_of(expr.args[0])
        if expr.kind == "cast":
            return parse_type(expr.value, self.scope, self.b.program)
        if expr.kind == "unary":
            if expr.value == "@" and expr.args[0].kind == "group":
                raise BootstrapError("compact pointer declaration @(...) is outside the bootstrap subset", expr.token)
            inner = self.type_of(expr.args[0])
            if expr.value == "@":
                return Type("pointer", "", inner)
            if expr.value == "\\" and inner.kind == "pointer" and isinstance(inner.target, Type):
                return inner.target
            if expr.value in ("++", "--"):
                return inner
            return arithmetic_type(expr.value, inner, None, self.b.abi)
        if expr.kind == "postfix":
            return self.type_of(expr.args[0])
        if expr.kind == "binary":
            left = self.type_of(expr.args[0])
            if expr.value.endswith("=") and expr.value not in ("=", "==", "!=", "<=", ">="):
                return left
            right = self.type_of(expr.args[1])
            if expr.value in ("=", "==", "!=", "<", ">", "<=", ">=", "&&", "||"):
                if left.kind not in ("scalar", "pointer") or right.kind not in ("scalar", "pointer"):
                    raise BootstrapError("structural operators are outside the bootstrap subset", expr.token)
                if expr.value not in ("&&", "||"):
                    if left.kind == "pointer" and right.kind == "scalar":
                        self.b.compatible(left, Value("0", right), expr.token)
                    elif right.kind == "pointer" and left.kind == "scalar":
                        self.b.compatible(right, Value("0", left), expr.token)
                return INT
            if left.kind == "pointer" and expr.value in ("+", "-"):
                return left if right.kind == "scalar" else Type("scalar", "ptrdiff_t")
            return arithmetic_type(expr.value, left, right, self.b.abi)
        if expr.kind == "conditional":
            left, right = self.type_of(expr.args[1]), self.type_of(expr.args[2])
            if left == right:
                return left
            if left.kind == "pointer" and right.kind == "scalar":
                return left
            if right.kind == "pointer" and left.kind == "scalar":
                return right
            return arithmetic_type("?:", left, right, self.b.abi)
        if expr.kind == "path":
            path = expr_path(expr)
            if path and path.startswith("c."):
                if path[2:] in C_CONSTANTS:
                    return C_CONSTANTS[path[2:]]
                raise BootstrapError("C constant has no bootstrap ABI description", expr.token)
            base = self.type_of(expr.args[0])
            if expr.token and expr.token.text == "\\":
                field = self.b.c_field(base, str(expr.value), expr.token)
                if field is not None:
                    return field.type
            model = record_scope(base)
            if model is not None:
                if expr.value in model.fields:
                    return model.fields[expr.value].type
                if expr.value in model.children:
                    child = model.children[expr.value]
                    return Type("record", child.name, child)
        if expr.kind == "index":
            base_expr = expr
            while base_expr.kind == "index":
                base_expr = base_expr.args[0]
            base = self.type_of(base_expr)
            if base.kind == "array":
                return base.target
            if base.kind == "pointer" and isinstance(base.target, Type):
                return base.target.target if base.target.kind == "array" else base.target
        if expr.kind == "call":
            path = expr_path(expr.args[0])
            if path == "sys\\c\\zero":
                return self.foreign_zero_type(expr)
            if path == "sys\\c\\callback":
                return Type("pointer", "", Type("c", "LmxCallback"))
            if self.is_builtin(expr.args[0], "length"):
                return SIZE
            if path and path.startswith("c."):
                if path in ("c.sizeof", "c.offsetof"):
                    return SIZE
                if path[2:] in C_ATOMIC:
                    return self.atomic_type(expr)
                if path[2:] in C_RETURNS:
                    return C_RETURNS[path[2:]]
                raise BootstrapError(f"C function {path!r} needs an explicit bootstrap ABI description", expr.token)
            target = self.type_of(expr.args[0])
            signature = pointer_signature(target)
            if signature is not None:
                return signature.result or VOID
            if target.kind == "record" and target.target.is_method:
                return self.b.method_result(target.target)
        raise BootstrapError("cannot determine the expression TYPE without execution", expr.token)

    def expression(self, expr: Expr, expected: Type | None = None) -> Value:
        if expr.kind == "number":
            typ = literal_type(expr.value, self.b.abi)
            return Value(self.b.literal_expr(expr), typ)
        if expr.kind == "string":
            element = Type("scalar", "wchar_t") if expr.value.startswith("L") else CHAR
            if expected is not None and expected.kind == "pointer":
                return Value(expr.value, Type("pointer", "", element))
            return self.make_array(expected if expected is not None and expected.kind == "array" else self.string_type(expr), expr, "NULL")
        if expr.kind == "char":
            return Value(expr.value, Type("scalar", "wchar_t") if expr.value.startswith("L") else INT)
        if expr.kind == "name":
            if expr.value.startswith("c."):
                name = expr.value[2:]
                if name.startswith("lmx_callback_"):
                    self.b.uses_callbacks = True
                item = self.b.program.c_tls.get(name)
                typ = item.type if item is not None else C_CONSTANTS.get(name)
                if typ is None:
                    raise BootstrapError("C constant has no bootstrap ABI description", expr.token)
                return Value(name, typ, "&" + name if item is not None else None)
            return self.resolve_value(expr)
        if expr.kind == "group":
            if len(expr.args) != 1:
                raise BootstrapError("this value position requires one expression", expr.token)
            return self.expression(expr.args[0], expected)
        if expr.kind == "array":
            if expected is None or expected.kind != "array":
                raise BootstrapError("an Array literal needs a declared Array TYPE", expr.token)
            return self.make_array(expected, expr, "NULL")
        if expr.kind == "cast":
            typ = parse_type(expr.value, self.scope, self.b.program)
            value = self.saved(self.expression(expr.args[0]))
            return Value(f"(({self.b.ctype(typ)})({value.code}))", typ)
        if expr.kind == "unary":
            if expr.value == "@" and expr.args[0].kind == "group":
                raise BootstrapError("compact pointer declaration @(...) is outside the bootstrap subset", expr.token)
            value = self.expression(expr.args[0])
            if expr.value == "@":
                if value.scope is not None:
                    return Value(value.code, Type("pointer", "", value.type), scope=value.scope)
                if value.type.kind in ("record", "array"):
                    return Value(value.code, Type("pointer", "", value.type))
                if value.place is None:
                    raise BootstrapError("address requires an addressable place", expr.token)
                # A lazy own initializer must establish the selected place first.
                if value.field is not None and value.field.init is not None and value.place.startswith("&frame_"):
                    self.line(f"(void)({value.code});")
                return Value(value.place, Type("pointer", "", value.type))
            if expr.value == "\\":
                if value.type.kind != "pointer" or value.type.target is None:
                    raise BootstrapError("dereference requires a typed pointer", expr.token)
                if value.type.target.kind in ("record", "array"):
                    return Value(value.code, value.type.target, value.code)
                value = self.saved(value)
                return Value(f"*({value.code})", value.type.target, value.code)
            if expr.value in ("++", "--"):
                return self.increment(value, expr.value, False, expr.token)
            if value.type.kind != "scalar" and expr.value != "!":
                raise BootstrapError("numeric unary operator requires a scalar", expr.token)
            return Value(f"({expr.value}({value.code}))", arithmetic_type(expr.value, value.type, None, self.b.abi))
        if expr.kind == "postfix":
            return self.increment(self.expression(expr.args[0]), expr.value, True, expr.token)
        if expr.kind == "path":
            path = expr_path(expr)
            if path and path.startswith("c."):
                typ = C_CONSTANTS.get(path[2:])
                if typ is None:
                    raise BootstrapError("C constant has no bootstrap ABI description", expr.token)
                return Value(path[2:], typ)
            base = self.expression(expr.args[0])
            if expr.token and expr.token.text == "\\":
                field = self.b.c_field(base.type, str(expr.value), expr.token)
                if field is not None:
                    if base.type.kind == "pointer":
                        base = self.saved(base)
                        access = f"({base.code})->{field.name}"
                        return Value(access, field.type, f"&({access})")
                    access = f"({base.code}).{field.name}"
                    return Value(access, field.type, f"&({access})" if base.place else None)
            if base.scope is not None:
                target = (base.scope.children.get(expr.value) or base.scope.fields.get(expr.value)
                          or base.scope.signatures.get(expr.value))
                if isinstance(target, Scope):
                    return Value(self.b.scope_ref(target), Type("record", target.name, target), scope=target)
                if isinstance(target, Field):
                    return self.field(target, graph=True)
                raise BootstrapError("path does not select a runtime value", expr.token)
            record = record_scope(base.type)
            if record is not None:
                while base.type.kind == "pointer" and isinstance(base.type.target, Type) and base.type.target.kind == "pointer":
                    base = self.saved(base)
                    base = Value(f"*({base.code})", base.type.target)
                field = record.fields.get(expr.value)
                if field is None:
                    raise BootstrapError(f"record has no field {expr.value!r}", expr.token)
                if field.init is None and field.type.kind not in ("record", "array"):
                    raise BootstrapError("record field has no graph payload", expr.token)
                base = self.saved(base)
                pointer = f"(({self.b.ctype(field.type)} *)({base.code})->storage[{field.index}])"
                if field.type.kind in ("record", "array"):
                    return Value(f"((Lmx *)({base.code})->storage[{field.index}])", field.type)
                return Value(f"*{pointer}", field.type, pointer)
            raise BootstrapError("field path requires structural data", expr.token)
        if expr.kind == "index":
            return self.index(expr)
        if expr.kind == "call":
            return self.call(expr, expected)
        if expr.kind == "binary":
            operator = expr.value
            if operator in (":=", "+=", "-=", "*=", "/=", "%=", "&=", "|=", "^=", "<<=", ">>="):
                left = self.expression(expr.args[0])
                if left.place is None:
                    raise BootstrapError("assignment requires a writable place", expr.token)
                if operator == ":=":
                    hint = left.type.target if left.type.kind == "pointer" and isinstance(left.type.target, Type) and left.type.target.kind == "array" and expr.args[1].kind == "array" else left.type
                    right = self.saved(self.expression(expr.args[1], hint))
                else:
                    old = self.saved(left)
                    right = self.saved(self.expression(expr.args[1], left.type))
                    right = Value(f"({old.code} {operator[:-1]} {right.code})", left.type)
                self.store(left, right, expr.token)
                return Value(left.code, left.type, left.place, left.field)
            left = self.saved(self.expression(expr.args[0]))
            if operator in ("&&", "||"):
                self.require_condition(left, expr.token)
                variable = self.temp(INT, f"!!({left.code})")
                self.line(f"if ({'!' if operator == '||' else ''}{variable}) {{")
                self.indent += 1
                right = self.expression(expr.args[1])
                self.require_condition(right, expr.token)
                self.line(f"{variable} = !!({right.code});")
                self.indent -= 1
                self.line("}")
                return Value(variable, INT)
            right = self.saved(self.expression(expr.args[1]))
            if operator in ("=", "==", "!=", "<", ">", "<=", ">="):
                if left.type.kind not in ("scalar", "pointer") or right.type.kind not in ("scalar", "pointer"):
                    raise BootstrapError("structural comparisons are outside the bootstrap subset", expr.token)
                # Actuals have already been evaluated once in source order.
                # A numeric address remains an address after materialization:
                # its temporary is not a C null-pointer constant, even for 0.
                if left.type.kind == "pointer" and right.type.kind == "scalar":
                    right = Value(self.b.convert(left.type, right, expr.token), left.type)
                elif right.type.kind == "pointer" and left.type.kind == "scalar":
                    left = Value(self.b.convert(right.type, left, expr.token), right.type)
                result = INT
            elif left.type.kind == "pointer" and operator in ("+", "-"):
                if right.type.kind == "pointer" and operator != "-" or right.type.kind == "scalar" and right.type.name in ("float", "double", "ldouble"):
                    raise BootstrapError("pointer arithmetic requires an integer offset or a pointer difference", expr.token)
                result = left.type if right.type.kind == "scalar" else Type("scalar", "ptrdiff_t")
            elif left.type.kind == "scalar" and right.type.kind == "scalar":
                result = arithmetic_type(operator, left.type, right.type, self.b.abi)
            else:
                raise BootstrapError("operator has unsupported operand requirements", expr.token)
            return Value(f"({left.code} {'==' if operator == '=' else operator} {right.code})", result)
        if expr.kind == "conditional":
            condition = self.saved(self.expression(expr.args[0]))
            self.require_condition(condition, expr.token)
            typ = self.type_of(expr)
            variable = self.temp(typ, f"({self.b.ctype(typ)})0")
            self.line(f"if ({condition.code}) {{")
            self.indent += 1
            yes = self.expression(expr.args[1], typ)
            self.line(f"{variable} = {self.b.convert(typ, yes, expr.token)};")
            self.indent -= 1
            self.line("} else {")
            self.indent += 1
            no = self.expression(expr.args[2], typ)
            self.line(f"{variable} = {self.b.convert(typ, no, expr.token)};")
            self.indent -= 1
            self.line("}")
            return Value(variable, typ)
        raise BootstrapError(f"unsupported bootstrap expression {expr.kind!r}", expr.token)

    def require_condition(self, value: Value, token: Token):
        if value.type.kind not in ("scalar", "pointer"):
            raise BootstrapError("bootstrap conditions require a scalar or pointer value", token)

    def increment(self, value, operator, postfix, token):
        if value.place is None or value.type.kind not in ("scalar", "pointer"):
            raise BootstrapError("increment requires a scalar or pointer place", token)
        old = self.saved(value)
        self.store(value, Value(f"({old.code} {'+' if operator == '++' else '-'} 1)", value.type), token)
        return old if postfix else Value(f"*({value.place})", value.type)

    def store(self, left: Value, right: Value, token: Token):
        if left.type.kind == "record":
            raise BootstrapError("whole-record assignment is outside the bootstrap subset; use fields or a typed pointer", token)
        if left.type.kind == "pointer" and isinstance(left.type.target, Type) and left.type.target.kind == "array" and right.type.kind == "array":
            self.b.compatible(left.type.target, right, token)
            self.line(f"lm_array_copy({left.code}, {right.code}, sizeof({self.b.ctype(left.type.target.target)}));")
            return
        converted = self.b.convert(left.type, right, token)
        if left.type.kind == "array":
            self.line(f"lm_array_copy({left.code}, {converted}, sizeof({self.b.ctype(left.type.target)}));")
        else:
            self.line(f"*({left.place}) = {converted};")
        if left.field is not None and left.place.startswith("&frame_"):
            self.line(f"frame_{self.b.name(left.field.scope)}(e)->ready_{self.b.field_name(left.field)} = 1;")

    def string_type(self, expr: Expr) -> Type:
        element = Type("scalar", "wchar_t") if expr.value.startswith("L") else CHAR
        return Type("array", "", element, (string_length(expr.value, abi=self.b.abi),))

    def make_array(self, typ: Type, init: Expr | None, parent: str) -> Value:
        element = typ.target
        native = self.b.ctype(element)
        maximum = (1 << self.b.abi.pointer_bits) - 1
        values = []
        if init is not None and init.kind in ("array", "group"):
            for item in initializer_elements(typ, init, max_count=maximum):
                value = self.saved(self.expression(item, element))
                values.append(self.b.convert(element, value, item.token))
            count = len(values)
            data = "NULL"
            if values:
                self.b.sequence += 1
                data = f"array_values_{self.b.sequence}"
                self.line(f"{native} {data}[] = {{ {', '.join(values)} }};")
        elif init is not None and init.kind == "string":
            if element not in (CHAR, Type("scalar", "wchar_t")) or (element.name == "wchar_t") != init.value.startswith("L"):
                raise BootstrapError("string initializer requires its matching char Array TYPE", init.token)
            count = string_length(init.value, abi=self.b.abi)
            validate_count(typ, count, max_count=maximum, token=init.token)
            data = init.value
        elif init is not None:
            value = self.saved(self.expression(init, typ))
            return self.array_from_value(typ, value, parent, init.token)
        else:
            data = "NULL"
            count = extent_count(typ, max_count=maximum)
        dynamic = int(any(axis is None for axis in typ.extent))
        code = f"lm_array(e, {self.b.type_ref(typ)}, {parent}, {count}, sizeof({native}), LM_ALIGN({native}), {data}, {dynamic})"
        return Value(self.temp(typ, code), typ)

    def array_from_value(self, typ: Type, value: Value, parent: str, token: Token) -> Value:
        self.b.compatible(typ, value, token)
        if value.type.kind != "array":
            raise BootstrapError("Array construction needs an Array value", token)
        if all(axis is not None for axis in value.type.extent):
            validate_count(typ, extent_count(value.type), token=token)
        native = self.b.ctype(typ.target)
        dynamic = int(any(axis is None for axis in typ.extent))
        code = f"lm_array(e, {self.b.type_ref(typ)}, {parent}, {value.code}->length, sizeof({native}), LM_ALIGN({native}), {value.code}->storage, {dynamic})"
        return Value(self.temp(typ, code), typ)

    def index_value(self, expr: Expr, message: str) -> Value:
        """One index: the common expression analysis first, then the ordinary conversion to size_t."""
        value = self.expression(expr)
        if value.type.kind != "scalar" or value.type.name in ("float", "double", "ldouble"):
            raise BootstrapError(message, expr.token)
        return Value(self.temp(SIZE, self.b.convert(SIZE, value, expr.token)), SIZE)

    def index(self, expr: Expr) -> Value:
        coordinates = []
        root = expr
        while root.kind == "index":
            coordinates.append(root.args[1])
            root = root.args[0]
        coordinates.reverse()
        root_type = self.type_of(root)
        array_type = root_type.target if root_type.kind == "pointer" and isinstance(root_type.target, Type) and root_type.target.kind == "array" else root_type
        if array_type.kind == "array":
            base = self.saved(self.expression(root))
            indices = [self.index_value(item, "Array indices must be integers") for item in coordinates]
            rank = len(array_type.extent)
            if len(indices) == 1:
                flat = indices[0].code
            else:
                if len(indices) != rank:
                    raise BootstrapError("coordinate indexing requires every Array axis; one index is the flat form", expr.token)
                if sum(n is None for n in array_type.extent) > 1 or (None in array_type.extent and 0 in array_type.extent):
                    raise BootstrapError("Array coordinates need dimensions derivable from written TYPE and length", expr.token)
                flat = indices[0].code
                for axis, index in enumerate(indices[1:], 1):
                    extent = array_type.extent[axis]
                    dimension = str(extent) if extent is not None else f"lm_array_dimension(e, {base.code}, {axis})"
                    flat = f"(({flat}) * ({dimension}) + ({index.code}))"
            typ = array_type.target
            pointer = f"&(({self.b.ctype(typ)} *){base.code}->storage)[{flat}]"
        else:
            base = self.saved(self.expression(expr.args[0]))
            index = self.index_value(expr.args[1], "pointer index must be an integer")
            if base.type.kind != "pointer" or not isinstance(base.type.target, Type) or base.type.target.kind == "void":
                raise BootstrapError("index requires an Array or typed pointer", expr.token)
            typ = base.type.target
            pointer = f"&({base.code})[{index.code}]"
        return Value(f"*({pointer})", typ, pointer)

    def is_builtin(self, expression: Expr, name: str) -> bool:
        if expression.kind != "name" or expression.value != name or name in self.locals:
            return False
        try:
            self.b.lookup(self.scope, name, expression.token)
        except BootstrapError:
            return True
        return False

    def positional(self, expr: Expr, count: int | None, message: str) -> list[Expr]:
        """The written actuals of a form that takes only positional ones: the group is read once, the form is checked after."""
        actuals = expr.args[1:]
        if any(actual.kind == "named" for actual in actuals) or count is not None and len(actuals) != count:
            raise BootstrapError(message, expr.token)
        return actuals

    def atomic_type(self, expr: Expr) -> Type:
        name = expr_path(expr.args[0])[2:]
        self.positional(expr, C_ATOMIC[name], f"c.{name} takes {C_ATOMIC[name]} positional arguments")
        address = self.type_of(expr.args[1])
        target = address.target
        if (address.kind != "pointer" or not isinstance(target, Type)
                or target.kind not in ("scalar", "pointer")
                or target.kind == "scalar" and target.name in ("float", "double", "ldouble")):
            raise BootstrapError("atomic C operations need a typed integer or pointer place", expr.args[1].token)
        return VOID if name == "__atomic_store_n" else target

    def foreign_zero_type(self, expr: Expr) -> Type:
        if len(expr.args) != 2 or expr.args[1].kind != "name":
            raise BootstrapError("sys\\c\\zero takes one named foreign C TYPE", expr.token)
        typ = parse_type([expr.args[1].token], self.scope, self.b.program)
        if (typ.kind != "c" or typ.name not in FOREIGN_TYPES and typ.name not in self.b.program.c_layouts
                or typ.name in ("LmxCallback", "LmxPosixCallback", "LmxWin32Callback")):
            raise BootstrapError("sys\\c\\zero needs an admitted foreign object TYPE", expr.args[1].token)
        return typ

    def call(self, expr: Expr, expected: Type | None) -> Value:
        path = expr_path(expr.args[0])
        if path == "sys\\c\\zero":
            typ = self.foreign_zero_type(expr)
            return Value(f"({self.b.ctype(typ)}){{0}}", typ)
        if path == "sys\\c\\callback":
            self.positional(expr, 2, "sys\\c\\callback takes a typed method reference and one explicit pointer argument")
            target = self.saved(self.expression(expr.args[1]))
            signature = pointer_signature(target.type)
            if signature is None:
                raise BootstrapError("sys\\c\\callback needs a declared method signature", expr.args[1].token)
            fields = list(signature.fields.values())
            result = signature.result or VOID
            if (len(fields) != 1 or fields[0].type.kind != "pointer"
                    or pointer_signature(fields[0].type) is not None or record_scope(fields[0].type) is not None
                    or result != INT and result.kind != "pointer"
                    or pointer_signature(result) is not None or record_scope(result) is not None):
                raise BootstrapError("native callback signature has one native pointer input and int or native pointer result", expr.token)
            argument = self.saved(self.expression(expr.args[2], fields[0].type))
            if argument.type.kind != "pointer":
                raise BootstrapError("native callback payload must be an explicit pointer", expr.args[2].token)
            self.b.compatible(fields[0].type, argument, expr.args[2].token)
            if signature not in self.b.callback_signatures:
                self.b.callback_signatures.append(signature)
            self.b.uses_callbacks = True
            return Value(f"lm_callback_create(e, {target.code}, (void *)({argument.code}), invoke_callback_{self.b.name(signature)})",
                         Type("pointer", "", Type("c", "LmxCallback")))
        if self.is_builtin(expr.args[0], "length"):
            self.positional(expr, 1, "bootstrap length takes one Array value")
            value = self.saved(self.expression(expr.args[1]))
            if value.type.kind != "array":
                raise BootstrapError("bootstrap length takes an Array value", expr.token)
            return Value(f"{value.code}->length", SIZE)
        if path and path.startswith("c."):
            name = path[2:]
            if name.startswith("lmx_callback_"):
                self.b.uses_callbacks = True
            if name == "offsetof":
                if len(expr.args) != 3:
                    raise BootstrapError("c.offsetof takes a described C TYPE and a field name", expr.token)
                type_path = expr_path(expr.args[1])
                member = expr.args[2]
                if (type_path is None or not type_path.startswith("c.")
                        or member.kind != "name"):
                    raise BootstrapError("c.offsetof takes a described C TYPE and a field name", expr.token)
                typ = Type("c", type_path[2:])
                self.b.c_field(typ, str(member.value), member.token)
                return Value(f"offsetof({typ.name}, {member.value})", SIZE)
            if name == "sizeof":
                if len(expr.args) != 2:
                    raise BootstrapError("c.sizeof takes one TYPE or expression", expr.token)
                argument = expr.args[1]
                if argument.kind == "type_or_expression":
                    parsed = argument.args[0] if argument.args else None
                    expression_path = expr_path(parsed) if parsed is not None else None
                    known_constant = (expression_path is not None and expression_path.startswith("c.")
                                      and expression_path[2:] in C_CONSTANTS)
                    if not known_constant:
                        try:
                            typ = parse_type(argument.value, self.scope, self.b.program)
                        except BootstrapError:
                            pass
                        else:
                            self.b.require_storage_type(typ, argument.token)
                            return Value(self.b.sizeof_type(typ), SIZE)
                    # Reuse the common expression parser and unevaluated type
                    # analysis; a failed TYPE read never executes an operand.
                    argument = parsed if parsed is not None else parse_expression(argument.value)
                if argument.kind in ("string", "char"):
                    return Value(f"sizeof({argument.value})", SIZE)
                type_path = expr_path(argument)
                if type_path and type_path.startswith("c.") and type_path[2:] not in C_CONSTANTS:
                    return Value(self.b.sizeof_type(Type("c", type_path[2:])), SIZE)
                if argument.kind == "name":
                    try:
                        typ = parse_type([argument.token], self.scope, self.b.program)
                        return Value(self.b.sizeof_type(typ), SIZE)
                    except BootstrapError:
                        pass
                typ = self.type_of(argument)
                return Value(self.b.sizeof_type(typ), SIZE)
            typ = self.atomic_type(expr) if name in C_ATOMIC else C_RETURNS.get(name)
            if typ is None:
                raise BootstrapError(f"C function c.{name} needs an explicit bootstrap ABI description", expr.token)
            arguments = []
            for actual in self.positional(expr, None, "the C door takes positional arguments"):
                hint = Type("pointer", "", Type("scalar", "wchar_t") if actual.kind == "string" and actual.value.startswith("L") else CHAR) if actual.kind == "string" else None
                value = self.saved(self.expression(actual, hint))
                if value.type.kind == "array":
                    arguments.append(f"(({self.b.ctype(value.type.target)} *){value.code}->storage)")
                elif pointer_signature(value.type) is not None or value.scope is not None and value.scope.is_method:
                    raise BootstrapError("LMX method references need an explicit C callback bridge", actual.token)
                else:
                    arguments.append(value.code)
            return Value(f"{name}({', '.join(arguments)})", typ)
        target = None
        if path is not None and path not in self.locals:
            try:
                target = self.b.lookup(self.scope, path, expr.token)
            except BootstrapError:
                target = None
        dynamic_target = None
        if isinstance(target, Scope) and target.is_method:
            method = target
            signature = None
            fields = method_parameters(method)
            result_type = self.b.method_result(method)
        else:
            target_value = self.expression(expr.args[0])
            signature = pointer_signature(target_value.type)
            if signature is None:
                raise BootstrapError("call target requires a named method signature", expr.token)
            dynamic_target = self.temp(target_value.type, target_value.code)
            method = None
            fields = list(signature.fields.values())
            result_type = signature.result or VOID
        labels = list(signature.fields.values()) if signature is not None else fields
        if len(labels) != len(fields):
            raise BootstrapError("signature and actual DATA have different argument counts", expr.token)
        if signature is not None and method is not None:
            if (signature.result or VOID) != self.b.method_result(method):
                raise BootstrapError("signature and actual DATA have different results", expr.token)
            if any(a.type != b.type for a, b in zip(labels, fields)):
                raise BootstrapError("signature and actual DATA have different argument types", expr.token)
        mapping = []
        for index, value_expr, token in match_actuals([field.name for field in labels], len(fields), expr.args[1:]):
            if fields[index].type.kind == "record":
                raise BootstrapError("record DATA actuals are outside the bootstrap subset; use a typed pointer", token)
            mapping.append((index, value_expr, token))

        # DATA places exist before actuals are demanded. Each obtained actual
        # updates its place immediately, so a later actual sees that update.
        # The C argument list below contains no side effects and no second fill.
        result = None if result_type.kind == "void" else self.temp(result_type, f"({self.b.ctype(result_type)})0")
        self.line("{")
        self.indent += 1
        candidates = [method] if method is not None else [candidate for candidate in self.b.program.methods
            if [field.type for field in method_parameters(candidate)] == [field.type for field in fields]
            and self.b.method_result(candidate) == result_type]
        if method is not None:
            self.b.acquire(self, method.parent)
        else:
            self.line("LmActivation *saved = e->active;")
            ancestors: dict[Scope, list[Scope]] = {}
            for candidate in candidates:
                owner = candidate.parent
                ancestors.setdefault(owner, []).append(candidate)
            for owner in sorted(ancestors, key=lambda item: (len(item.path), self.b.program.scopes.index(item))):
                name = self.b.name(owner)
                self.line(f"Frame_{name} local_{name};")
                condition = " || ".join(f"{dynamic_target} == {self.b.scope_ref(candidate)}" for candidate in ancestors[owner])
                self.line(f"if ({condition}) {{")
                self.indent += 1
                self.line(f"Frame_{name} *f = (Frame_{name} *)lm_find(e, {self.b.scope_ref(owner)});")
                self.line("if (!f) {")
                self.indent += 1
                self.b.initialize_frame(self, owner, f"&local_{name}")
                self.line(f"local_{name}.base.previous = e->active;")
                self.line(f"e->active = &local_{name}.base;")
                self.indent -= 1
                self.line("}")
                self.indent -= 1
                self.line("}")
        for index, value_expr, token in mapping:
            value = self.expression(value_expr, fields[index].type)
            converted = self.b.convert(fields[index].type, value, token)
            actual = Value(self.temp(fields[index].type, converted), fields[index].type)
            if method is not None:
                self.receive(fields[index], actual, token)
            else:
                owners = dict.fromkeys(candidate.parent for candidate in candidates)
                for owner in owners:
                    condition = " || ".join(f"{dynamic_target} == {self.b.scope_ref(candidate)}" for candidate in candidates if candidate.parent is owner)
                    self.line(f"if ({condition}) {{")
                    self.indent += 1
                    self.receive(list(owner.fields.values())[index], actual, token)
                    self.indent -= 1
                    self.line("}")
        arguments = ["e"]
        for field in fields:
            arguments.extend(("0", f"({self.b.ctype(field.type)})0"))
        invocation = (f"native_{self.b.name(signature)}(e, {dynamic_target})" if dynamic_target is not None else f"call_{self.b.name(method)}") + f"({', '.join(arguments)})"
        self.line((f"{result} = " if result is not None else "") + invocation + ";")
        self.line("e->active = saved;")
        self.indent -= 1
        self.line("}")
        return Value(result if result is not None else "((void)0)", result_type)

    def receive(self, field: Field, value: Value, token: Token):
        owner = self.b.name(field.scope)
        name = self.b.field_name(field)
        frame = f"((Frame_{owner} *)lm_find(e, {self.b.scope_ref(field.scope)}))"
        if field.type.kind == "array":
            self.line(f"if ({frame}->ready_{name}) {{")
            self.indent += 1
            self.line(f"lm_array_copy({frame}->{name}, {value.code}, sizeof({self.b.ctype(field.type.target)}));")
            self.indent -= 1
            self.line("} else {")
            self.indent += 1
            initial = self.array_from_value(field.type, value, self.b.scope_ref(field.scope), token)
            self.line(f"{frame}->{name} = {initial.code};")
            self.indent -= 1
            self.line("}")
        else:
            self.line(f"{frame}->{name} = {self.b.convert(field.type, value, token)};")
        self.line(f"{frame}->ready_{name} = 1;")

    def statements(self, statements: list[Statement]):
        statements = [stmt for stmt in statements if id(stmt) not in self.b.program.semantic_closers]
        index = 0
        declarations = set()
        while index < len(statements):
            statement = statements[index]
            tokens = statement.tokens
            if not tokens:
                index += 1
                continue
            head = tokens[0].text
            if head == "return":
                rest = tokens[2:] if len(tokens) > 1 and tokens[1].text == ":" else tokens[1:]
                result = self.b.method_result(self.scope)
                if not rest:
                    if result.kind != "void":
                        raise BootstrapError("a result is required by DATA", tokens[0])
                    if self.binding_scope:
                        self.line("e->bindings = saved_bindings;")
                    self.line("return;")
                else:
                    if result.kind == "void":
                        raise BootstrapError("DATA declares no result", tokens[0])
                    value = self.expression(parse_expression(rest), result)
                    returned = self.temp(result, self.b.convert(result, value, tokens[0]))
                    if self.binding_scope:
                        self.line("e->bindings = saved_bindings;")
                    self.line(f"return {returned};")
            elif head in ("if", "while"):
                condition_tokens = tokens[2:] if len(tokens) > 1 and tokens[1].text == ":" else tokens[1:]
                if head == "while":
                    self.line("while (1) {")
                    self.indent += 1
                    condition = self.expression(parse_expression(condition_tokens))
                    self.require_condition(condition, tokens[0])
                    self.line(f"if (!({condition.code})) break;")
                else:
                    condition = self.expression(parse_expression(condition_tokens))
                    self.require_condition(condition, tokens[0])
                    self.line(f"if ({condition.code}) {{")
                    self.indent += 1
                saved = self.locals.copy()
                if head == "while":
                    self.loop_depth += 1
                self.statements(statement.children)
                if head == "while":
                    self.loop_depth -= 1
                self.locals = saved
                self.indent -= 1
                self.line("}")
                if head == "if" and index + 1 < len(statements) and statements[index + 1].tokens[0].text == "else":
                    index += 1
                    other = statements[index]
                    if len(other.tokens) != 2:
                        raise BootstrapError("else requires a block in the bootstrap", other.tokens[0])
                    self.line("else {")
                    self.indent += 1
                    self.statements(other.children)
                    self.locals = saved
                    self.indent -= 1
                    self.line("}")
            elif head in ("break", "continue"):
                if self.loop_depth == 0:
                    raise BootstrapError("loop control outside a loop", tokens[0])
                self.line(head + ";")
            elif head == "else":
                raise BootstrapError("else without a preceding if", tokens[0])
            else:
                call = self.b.program.code_calls.get(id(statement))
                if call is not None:
                    value = self.expression(call)
                    self.line(f"(void)({value.code});")
                    index += 1
                    continue
                field = self.b.program.fields_by_node.get(id(statement))
                if field is None:
                    field = declaration(statement, self.scope, self.b.program, index)
                if field is not None:
                    name = "local_" + ident(field.name + ":" + str(statement.line))
                    if field.name in declarations:
                        raise BootstrapError(f"duplicate local {field.name!r}", tokens[0])
                    declarations.add(field.name)
                    if field.type.kind == "array":
                        value = self.make_array(field.type, field.init, "NULL")
                    elif field.type.kind == "record" and field.init is None:
                        value = Value(f"instance_{self.b.name(field.type.target)}(e, NULL)", field.type)
                    elif field.init is not None:
                        value = self.expression(field.init, field.type)
                    else:
                        value = None
                    initializer = f" = {self.b.convert(field.type, value, tokens[0])}" if value is not None else ""
                    self.line(f"{self.b.ctype(field.type)} {name}{initializer};")
                    self.locals[field.name] = Value(name, field.type, "&" + name, field)
                else:
                    if statement.children:
                        raise BootstrapError("nested executable receiver is outside the bootstrap subset", tokens[0])
                    value = self.expression(parse_expression(tokens))
                    self.line(f"(void)({value.code});")
            index += 1
