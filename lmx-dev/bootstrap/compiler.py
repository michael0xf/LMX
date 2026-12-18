"""Lower the closed bootstrap subset to ordinary C99 methods.

The compiler's trees exist only during translation. Generated code contains no
Python, opcode dispatcher, evaluator, or dependency on the former LMX runtime.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

from model import (Type, Scope, Field, Signature, Program, UNSIGNED_SCALARS, _member, analyze, declaration,
                   member_owner, method_parameters, parse_type, pointer_depth, pointer_signature, record_pointee,
                   record_through, resolve, string_pointer_record, unqualified)
from syntax import BootstrapError, Expr, Statement, Token, bare, destination_root, expr_path, literal_value
from runtime import core_prelude, thread_local_declarations
from numeric import NumericABI, guard_c, integer_bits, literal_exact
from semantic import (ASSIGNMENTS, COMPARISONS, LOGICAL, Callee, Measure, Result, analyse, analyse_elements,
                      array_reference_actual, c_member, condition_refusal, converted, door_callee, place_of, refused,
                      require_storage_type)
from ctables import (C_ATOMIC, C_ATOMIC_ADAPTER, C_CONSTANTS, C_RETURNS, CALLBACK_TYPES, CHAR, DOUBLE, FOREIGN_TYPES, INT, SIZE,
                     STRUCT_TAGS, STRUCTURE_REFERENCE, VOID)
from arrays import extent_count, initializer_elements, string_length, validate_count
from requirements import Requirements, validate_construction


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


def structure_reference(typ: Type) -> bool:
    """A value that refers to a Structure: an Array, record or method value, a pointer to one, or @lmx."""
    if lmx_reference(typ):
        return True
    if typ.kind == "pointer" and isinstance(typ.target, Type):
        typ = typ.target
    return typ.kind in ("array", "record", "signature")


def lmx_reference(typ: Type) -> bool:
    return typ.kind == "pointer" and typ.target == STRUCTURE_REFERENCE.target


def record_scope(typ: Type) -> Scope | None:
    if typ.kind == "record":
        return typ.target
    if typ.kind == "pointer" and isinstance(typ.target, Type):
        return record_scope(typ.target)
    return None


# the written const record stays in the clean graph, so D\x does not select a declaration under const:
CONST_FIELD_PATH = ("a const declaration is reached through its const record (D\\const\\x), "
                    "which is outside the bootstrap subset")


@dataclass
class Receiver:
    """A logical place of the receiving call: the method's own field, or a position in a referenced method's entry.

    The call binds its places only after every actual is evaluated. Until then a supplied value waits in a temporary,
    and a place an assignment inside an actual writes (semantics 6.1.3) is held in variables of the call's own."""
    type: Type
    field: Field | None = None
    frame: str | None = None  # the direct call's unpublished activation
    call: str | None = None   # the C variable of the entry; with no field and no entry nothing can receive
    position: int = 0
    count: int = 0
    at: tuple[int, int] | None = None   # the line and indent where the call declares its variables
    token: Token | None = None
    supplied: str | None = None   # the temporary of an actual that supplies the place
    pending: str | None = None    # the call's own variable of the place, once an assignment writes it
    flag: str | None = None       # whether that variable holds the place's value
    own: str | None = None        # for an Array, whether the variable holds a copy of the call's own
    owners: tuple[Scope, ...] = ()  # owners admitted by the typed descriptor's existing shape


@dataclass
class Value:
    code: str
    type: Type
    place: str | None = None
    field: Field | None = None
    scope: Scope | None = None
    ready: str | None = None   # the ready mark of a place in a DATA frame
    address_origin: Field | None = None  # enclosing by-value native record place
    address_owners: tuple[Scope, ...] = ()  # typed receiving place's possible owners


class Backend:
    def __init__(self, program: Program, abi: NumericABI):
        self.program = program
        self.abi = abi
        self.deferred_graph_fields = {}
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
        # a typed reference has the shape of its signature: parameter TYPEs and result
        self.shapes: list[tuple] = list(dict.fromkeys(self.shape_of(signature) for signature in self.signature_groups))
        self.entries = [method for method in program.methods if self.method_shape(method) in self.shapes]
        shape_owners = {shape: {} for shape in self.shapes}
        for method in self.entries:
            shape_owners[self.method_shape(method)][method.parent] = None
        self.shape_owners = {shape: tuple(owners) for shape, owners in shape_owners.items()}
        self.entry_capacity = 8
        while self.entry_capacity < 4 * len(self.entries):
            self.entry_capacity *= 2
        self.record_models = []
        self.callback_signatures = []
        self.uses_callbacks = False
        for field in program.all_fields():
            self.require_storage_type(field.type, field.node.tokens[0])
            if (field.type.kind == "c" and field.type.name in program.c_layouts
                    and field.scope not in program.c_registry_scopes and not field.scope.is_method):
                raise BootstrapError("native C layout DATA values use a typed pointer in this bootstrap slice", field.node.tokens[0])
        validate_construction(program.scopes)
        # Every source Scope remains in GraphEmitter. Runtime namespaces and
        # lazy getters belong only to DATA consumed by compiled methods (plus
        # constructed record models), not to every unconsumed written body.
        owners.update(self.record_models)
        self.groups = [scope for scope in program.scopes
                       if scope in owners and not scope.is_method and scope not in program.c_registry_scopes]
        self.cells = {scope: index for index, scope in enumerate(self.groups)}
        self.requirements = Requirements(program, include_record_models=False)
        # TYPE descriptions and canonical strings of the closure: construction -> C static, filled once at the start.
        self.static_types: dict[str, str] = {}
        self.static_names: dict[str, int] = {}
        self.owner_names: dict[int, tuple[Scope, str]] = {}
        self.initialized_frames: set[Scope] = set()
        self.method_owners: dict[Scope, tuple[Scope, ...]] = {}
        self.method_facts: dict[Scope, tuple[set[Field], set[Scope], set[Scope]]] = {}
        self.initializer_facts: dict[Field, tuple[set[Field], set[Scope], set[Scope]]] = {}
        self.escaping_scopes: set[Scope] = set()
        self.escape_reasons: dict[Scope, list[dict]] = {}
        self.addressed_code_locals: dict[int, dict] = {}
        self.frame_proof = False
        # set when emitted code reads the entry table (lm_entry); the graph keeps the owners the reached code takes
        self.entry_reads = False
        self.graph_scopes = None
        for method in program.methods:
            result = self.method_result(method)
            if result.kind == "c" and result.name in program.c_layouts:
                raise BootstrapError("native C layout results use a typed pointer in this bootstrap slice", method.node.tokens[0])
        ensure_typed(program)

    def shape_of(self, signature: Scope) -> tuple:
        return tuple(field.type for field in signature.fields.values()), signature.result or VOID

    def method_shape(self, method: Scope) -> tuple:
        return tuple(field.type for field in method_parameters(method)), self.method_result(method)

    def cell(self, scope: Scope) -> str:
        """The cell of the activation context that holds the running DATA frame of `scope`."""
        if scope not in self.cells:
            raise BootstrapError("lexical TYPE-head frame binding is not supported", scope.node.tokens[0])
        return f"e->cells[{self.cells[scope]}]"

    def chain(self, scope: Scope | None) -> list[Scope]:
        """The DATA owners of the lexical chain of `scope`, itself first: where its names live."""
        owners = []
        while scope is not None:
            if scope in self.cells:
                owners.append(scope)
            scope = scope.parent
        return owners

    def chain_parameters(self, owners: list[Scope], *, first_materialized=False) -> str:
        return "".join(f", {('Frame_' + self.name(owner)) if first_materialized and depth == 0 else 'LmActivation'} *c{depth}"
                       for depth, owner in enumerate(owners))

    def defaulted(self, field: Field) -> bool:
        """A field that a read may first have to fill: it has a default, or it is constructed."""
        return field.init is not None or field.type.kind == "array"

    def entry_of(self, target: str) -> str:
        """The entry of the method at `target`: one hash access."""
        self.entry_reads = True
        return f"lm_entry(lm_entry_table, {self.entry_capacity - 1}u, {target})"

    def c_declarations(self) -> str:
        """Print the layout receiver's facts. A described record is printed as its struct. A foreign record is defined by
        its header, which the program includes, so it has no body and no typedef; a foreign scalar is checked by the C
        compiler, so a platform where the fact is false fails at compilation (CORE §0.5)."""
        descriptions = self.program.c_layouts
        lines = [f"typedef struct {name} {name};" for name, item in descriptions.items() if item.header is None]
        done = set()
        def emit(name):
            if name in done:
                return
            description = descriptions[name]
            if description.header is None:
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
        for name, description in descriptions.items():
            if description.scalar is not None:
                ctype = self.ctype(Type("c", name))
                size = integer_bits(description.scalar.name, self.abi) // self.abi.char_bits
                lines.append(f"typedef char lm_{name}_size[(sizeof({ctype}) == {size}) ? 1 : -1];")
                if description.scalar.name in UNSIGNED_SCALARS:
                    lines.append(f"typedef char lm_{name}_unsigned[(({ctype})-1 > ({ctype})0) ? 1 : -1];")
                else:
                    lines.append(f"typedef char lm_{name}_signed[(({ctype})-1 < ({ctype})0) ? 1 : -1];")
        return "\n".join(lines)

    def c_field(self, typ: Type, name: str, token: Token | None) -> Field | None:
        return c_member(self.program, typ, name, token)

    def require_storage_type(self, typ: Type, token: Token):
        require_storage_type(typ, self.abi, token)

    def measured(self, operator: str, measure: Measure) -> str:
        """The C spelling of sizeof, sys\\alignof or sys\\offsetof of what the analysis measured."""
        if measure.member is not None:
            return f"offsetof({self.ctype(measure.type)}, {measure.member})"
        if measure.literal is not None:
            return f"sizeof({measure.literal})"
        return self.alignof_type(measure.type) if operator == "alignof" else self.sizeof_type(measure.type)

    def layout_checks(self) -> list[str]:
        """The C compiler confirms every static operator value a TYPE size used."""
        return [f"typedef char lm_layout_{index}[({self.measured(operator, measure)} == {value}) ? 1 : -1];"
                for index, ((operator, measure), value) in enumerate(self.program.layout_checks.items())]

    def require_record_model(self, scope: Scope, token: Token):
        if scope in self.record_models:
            return
        if any(field.type.const for field in scope.fields.values()):
            raise BootstrapError("const record fields are outside the bootstrap subset", token)
        if scope.is_method or scope.children or scope.signatures or scope.result is not None or len(scope.statements) != len(scope.fields):
            raise BootstrapError("bootstrap record instances require a plain field model; methods and nested named groups are outside this construction slice", token)
        self.record_models.append(scope)
        for field in scope.fields.values():
            if field.type.kind == "record":
                self.require_record_model(field.type.target, token)
            elif (field.init is not None and field.type.kind != "array" and not literal_value(field.init)
                  and self.static_pointer_target(field) is None):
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
            if typ.name in CALLBACK_TYPES:
                self.uses_callbacks = True     # a declared callback TYPE needs the runtime that defines it
            return "struct " + typ.name if typ.name in STRUCT_TAGS else typ.name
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
        if typ.const:
            return "const " + self.type_name(unqualified(typ))
        if typ.kind == "pointer":
            return "@" + (self.type_name(typ.target) if isinstance(typ.target, Type) else "")
        if typ.kind == "array":
            return "".join("[" + (str(n) if n is not None else "") + "]" for n in typ.extent) + self.type_name(typ.target)
        if typ.kind in ("record", "signature") and isinstance(typ.target, Scope):
            return ("signature:" if typ.kind == "signature" else "record:") + "\\".join(typ.target.path)
        return typ.name

    def sizeof_type(self, typ: Type) -> str:
        return "sizeof(Lmx)" if typ.kind in ("record", "array") else f"sizeof({self.ctype(typ)})"

    def alignof_type(self, typ: Type) -> str:
        return "LM_ALIGN(Lmx)" if typ.kind in ("record", "array") else f"LM_ALIGN({self.ctype(typ)})"

    def static_type(self, construction: str) -> str:
        """The C static holding the TYPE description that `construction` makes; the inner types are made before it."""
        name = self.static_types.get(construction)
        if name is None:
            name = self.static_types[construction] = f"lm_t_{len(self.static_types)}"
        return name

    def name_index(self, text: str) -> int:
        return self.static_names.setdefault(text, len(self.static_names))

    def static_name(self, text: str) -> str:
        return f"lm_names[{self.name_index(text)}]"

    def statics(self) -> str:
        """The statics and their one filling: names before the graph, TYPEs once the requirement Structures exist."""
        lines = [f"static TypeRef {name};" for name in self.static_types.values()]
        lines += [f"static char *lm_names[{max(1, len(self.static_names))}];", "static void lm_names_init(LmContext *e) {"]
        if self.static_names:
            lines.append("    static const char *const spelling[] = {")
            lines.extend(f"        {quote(text)}," for text in self.static_names)
            lines += ["    };", "    for (size_t i = 0; i < sizeof spelling / sizeof *spelling; ++i)",
                      "        lm_names[i] = lm_intern(e, spelling[i]);"]
        else:
            lines.append("    (void)e;")
        lines += ["}", "static void lm_types_init(LmContext *e) {", "    (void)e;"]
        lines += [f"    {name} = {construction};" for construction, name in self.static_types.items()]
        lines.append("}")
        return "\n".join(lines)

    def requirement_ref(self, typ: Type) -> str:
        """The TYPE description a requirement names: a const one is a distinct description over that of its value."""
        value = self.type_ref(typ)
        if not typ.const or typ.kind == "void":
            return value
        return self.static_type(f"lm_type_target(e, \"const\", {self.sizeof_type(typ)}, {self.alignof_type(typ)}, {value})")

    def type_ref(self, typ: Type) -> str:
        """The TYPE description of a value of TYPE `typ`; a written qualifier belongs to a place (requirement_ref)."""
        typ = unqualified(typ)
        spelling = self.type_name(typ)
        if typ.kind == "void":
            return self.static_type(f"lm_type(e, {quote(spelling)}, 0, 1)")
        if typ.kind == "array":
            extents = typ.extent or (None,)
            shape = ", ".join("SIZE_MAX" if n is None else str(n) for n in extents)
            element = self.type_ref(typ.target)
            return self.static_type(f"lm_array_type(e, {element}, {len(extents)}, (const size_t[]){{{shape}}})")
        size = self.sizeof_type(typ)
        alignment = self.alignof_type(typ)
        if typ.kind == "pointer":
            target = self.type_ref(typ.target if isinstance(typ.target, Type) else VOID)
            return self.static_type(f"lm_type_target(e, \"pointer\", {size}, {alignment}, {target})")
        if typ.kind == "record" and isinstance(typ.target, Scope):
            return self.scope_ref(typ.target)
        if typ.kind == "signature" and isinstance(typ.target, Scope):
            index = self.requirements.index(typ)
            return self.static_type(f'lm_type_target(e, "signature", {size}, {alignment}, (Lmx *)e->requirements->storage[{index}])')
        return self.static_type(f"lm_type(e, {quote(spelling)}, {size}, {alignment})")

    def requirement_graph(self) -> str:
        lines = ["static void lm_prepare_requirements(LmContext *e) {"]
        entries = self.requirements.entries
        lines.append(f"    e->requirements = lm_structure(e, e->structure_type, NULL, {len(entries)});")
        # Reserve every description before its TYPE edges; recursive pointer
        # requirements close through these same ordinary graph objects.
        for index, (_, scope) in enumerate(entries):
            count = len(scope.fields) + 1
            lines.append(f"    e->requirements->storage[{index}] = lm_structure(e, e->structure_type, e->requirements, {count});")
        lines.append("    lm_types_init(e);")
        for index, (_, scope) in enumerate(entries):
            fields = list(scope.fields.values())
            lines.extend(["    {", f"        Lmx *description = (Lmx *)e->requirements->storage[{index}];"])
            for position, field in enumerate(fields):
                lines.append(f"        description->storage[{position}] = (void *){self.requirement_ref(field.type)};")
            lines.append(f"        description->storage[{len(fields)}] = (void *){self.requirement_ref(scope.result or VOID)};")
            lines.append(f"        lm_name_at(e, &description->storage[{len(fields)}], {self.static_name('return')});")
            lines.append("    }")
        lines.append("}")
        return "\n".join(lines)

    def scope_ref(self, scope: Scope) -> str:
        """The C static holding the owner Structure of `scope`, filled once the graph's Structures are made."""
        entry = self.owner_names.get(id(scope))
        if entry is None:
            entry = self.owner_names[id(scope)] = (scope, f"lm_o_{len(self.owner_names)}")
        return entry[1]

    def owners(self) -> str:
        """The statics of the owner Structures and their one filling, from the source Structures the graph build makes."""
        scopes = self.graph_scopes if self.graph_scopes is not None else self.program.scopes
        position = {id(scope): index for index, scope in enumerate(scopes)}
        missing = [scope for scope, _ in self.owner_names.values() if id(scope) not in position]
        if missing:
            raise BootstrapError("a node of the reached code is outside the kept graph", missing[0].node.tokens[0])
        lines = [f"static Lmx *{name};" for _, name in self.owner_names.values()]
        lines.append(f"static Lmx *lm_graph_scopes[{max(1, len(scopes))}];")
        lines += ["static void lm_owners_init(LmContext *e) {", "    (void)e;"]
        lines += [f"    {name} = lm_graph_scopes[{position[id(scope)]}];" for scope, name in self.owner_names.values()]
        lines.append("}")
        return "\n".join(lines)

    def graph_place(self, field: Field) -> str:
        if field.type.const and field.init is not None and not self.terminal(field):
            # The written initializer occupies a Structure in the source graph;
            # its value and address are supplied by the executing activation.
            raise BootstrapError("nonterminal graph field access is not supported", field.node.tokens[0])
        if (field.init is not None and bare(field.init).kind == "name"
                and field.type.kind == "scalar"):
            # Its graph value is a deferred Structure, not an int record.
            # A graph path must not reinterpret that Structure as scalar bytes.
            raise BootstrapError("nonterminal graph field access is not supported", field.node.tokens[0])
        place = field.physical_place
        if field.occurrence is not None and place is None:
            if not field.type.const or not field.occurrence.owner.const:
                raise BootstrapError("physical TYPE-head field place is not bound", field.node.tokens[0])
            return self.reserve_const_graph_place(field)
        base = self.scope_ref(place.owner if place is not None else field.scope)
        index = place.field_slot if place is not None else field.index
        if place is not None and place.container_slot is not None:
            base = f"((Lmx *){base}->storage[{place.container_slot}])"
        if field.type.kind == "array":
            # an Array field's graph slot holds the Array node itself (GraphEmitter.array_terminal), not a record of it
            return f"((Lmx **)&{base}->storage[{index}])"
        return f"(({self.ctype(field.type)} *){base}->storage[{index}])"

    def reserve_const_graph_place(self, field: Field) -> str:
        key = (id(field.occurrence.owner), field.occurrence.ordinal)
        previous = self.deferred_graph_fields.get(key)
        if previous is not None and previous[0] is not field:
            raise BootstrapError("const TYPE-head field identity is ambiguous", field.node.tokens[0])
        if previous is None:
            self.scope_ref(field.scope)
            previous = (field, f"LM_CONST_GRAPH_PLACE_{len(self.deferred_graph_fields)}")
            self.deferred_graph_fields[key] = previous
        return previous[1]

    def deferred_graph_definitions(self, result) -> str:
        lines = []
        for key, (field, name) in self.deferred_graph_fields.items():
            path = result.nested_field_paths.get(key)
            if (path is None or path.owner is not field.scope or path.occurrence is not field.occurrence
                    or not path.slots):
                raise BootstrapError("physical TYPE-head field place is not bound", field.node.tokens[0])
            base = self.scope_ref(path.owner)
            for slot in path.slots[:-1]:
                base = f"((Lmx *){base}->storage[{slot}])"
            index = path.slots[-1]
            if field.type.kind == "array":
                place = f"((Lmx **)&{base}->storage[{index}])"
            else:
                place = f"(({self.ctype(field.type)} *){base}->storage[{index}])"
            lines.append(f"#define {name} {place}")
        return "\n".join(lines)

    def literal_expr(self, expr: Expr | None) -> str | None:
        """The C text of a literal value (syntax.literal_value); None for any call or other expression."""
        if not literal_value(expr):
            return None
        node = bare(expr)
        return f"(-{bare(node.args[0]).value})" if node.kind == "unary" else node.value

    def terminal(self, field: Field) -> bool:
        """The field is a {type value} record of the graph (the record rule of 8 December, PORT.md): a value the translator
        admits as a value of the field's TYPE. A scalar takes a literal number or character, and a C field a literal; a
        pointer takes a numeric address (decision 7); an Array takes a literal region or a string that it admits
        (array_record). Any other value keeps its tree: a name, `@name`, a call, a negative number, and a value the
        translator refuses."""
        if field.init is not None and field.init.kind in ("binary", "group"):
            from graph import folded_field_value
            if folded_field_value(field) is not None:
                return True
        if field.type.kind == "record" and field.init is None:
            return True
        if field.type.kind == "array":
            return field.init is not None and self.array_record(field)
        if field.type.kind not in ("scalar", "pointer", "c"):
            return False
        init = None if field.init is None else bare(field.init)
        if init is None:
            return True
        if field.type.kind == "pointer":
            return self.address_value(init) is not None or self.string_record(field, init)
        return bool(literal_value(init)) and init.kind != "string" and self.literal_admitted(field.type, init)

    def literal_admitted(self, typ: Type, init: Expr) -> bool:
        """A literal given to a scalar TYPE is admitted only when it is exactly a value of that TYPE (numeric.literal_exact,
        the author's Р137). An integer literal, or one minus before it, is checked; a floating or character literal and any
        other value are admitted as before."""
        if typ.kind != "scalar":
            return True
        node = bare(init)
        negative = node.kind == "unary" and node.value == "-"
        if negative:
            node = bare(node.args[0])
        if node.kind != "number" or node.token is None or node.token.number is None or node.token.number.floating:
            return True
        value = node.token.number.value
        if value is None:
            return True
        return literal_exact(-value if negative else value, typ, self.abi)

    def string_record(self, field: Field, init: Expr) -> bool:
        """A string given to a pointer is a record when the pointer's target is the string's element TYPE (the translator's
        admission of the string as a pointer to its characters). GraphEmitter.string_pointer builds the [n]char array."""
        return string_pointer_record(field.type, init)

    def array_record(self, field: Field) -> bool:
        """An Array with a literal initializer is a record when the translator admits the literal as its TYPE, with the
        checks of make_array: a string for a char Array of its own element TYPE and a count the written extents admit, or a
        region whose every element is a literal that the element TYPE admits. A name or call element, a mixed region and a
        count mismatch stay trees. An Array of pointers stays a tree for now: its string elements are not arena records yet
        (the open point of the report of 8 December)."""
        typ, init = field.type, bare(field.init)
        element = typ.target
        maximum = (1 << self.abi.pointer_bits) - 1
        try:
            if init.kind == "string":
                if element not in (CHAR, Type("scalar", "wchar_t")) or (element.name == "wchar_t") != init.value.startswith("L"):
                    return False
                validate_count(typ, string_length(init.value, abi=self.abi), max_count=maximum)
                return True
            if init.kind not in ("array", "group") or not isinstance(element, Type) or element.kind == "pointer":
                return False
            for item in initializer_elements(typ, init, max_count=maximum):
                analysis = self.program.result(item)
                if self.literal_expr(item) is None or analysis.refusal is not None or analysis.type is None:
                    return False
                if not self.literal_admitted(element, item):
                    return False
                self.compatible(element, Value("", analysis.type), None)
        except BootstrapError:
            return False
        return True

    def address_value(self, init: Expr) -> int | None:
        """The integer of a value given to a pointer that makes the declaration a record: a numeric literal, not negative,
        that fits the bytes of a pointer. None for any other value (PORT.md decision 7): a name, `@name`, a call, a negative
        number, a number outside the pointer range, a character or string literal. A character literal would print as its
        number and a string has no address text: the text of a declaration is recovered from the type, the value and the
        name (RECORD-OR-TREE)."""
        node = bare(init)
        if node.kind != "number" or node.token is None or node.token.number is None:
            return None
        number = node.token.number.value
        if number is None or number < 0 or number >= 1 << self.abi.pointer_bits:
            return None
        return number

    def static_pointer_target(self, field: Field) -> Scope | None:
        if field.type.kind != "pointer" or field.init is None:
            return None
        expression = field.init
        while expression.kind == "group" and len(expression.args) == 1:
            expression = expression.args[0]
        if expression.kind == "unary" and expression.value == "@":
            # the parentheses of `@(p\field)` only delimit the operand of the prefix @ (01-LMX-rules section 7: the address of the
            # result of the whole path), so the operand is read as the path inside them
            expression = bare(expression.args[0])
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
            # only the TYPE and the Structure are asked about: no C text, so the analysis needs no layout here
            value = Value("", Type("pointer", "", Type("record", target.name, target)), scope=target)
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

    def complete_parameters(self, method: Scope) -> str:
        parts = ["LmContext *e"]
        for field in method_parameters(method):
            parts.append(f"{self.ctype(field.type)} arg_{self.field_name(field)}")
        return ", ".join(parts)

    def stack_safe(self, scope: Scope) -> bool:
        return self.frame_proof and scope not in self.escaping_scopes

    def mark_escape(self, scope: Scope, token: Token | None, reason: str) -> None:
        self.escaping_scopes.add(scope)
        item = {"reason": reason, "source": token.source if token else None,
                "line": token.line if token else None, "column": token.column if token else None}
        reasons = self.escape_reasons.setdefault(scope, [])
        if item not in reasons:
            reasons.append(item)

    def frame_storage_report(self) -> dict:
        stack = ["\\".join(scope.path) for scope in self.groups if self.stack_safe(scope)]
        arena = [{"owner": "\\".join(scope.path),
                  "reasons": self.escape_reasons.get(scope, []) if self.frame_proof
                  else [{"reason": "entry flow proof unavailable"}]}
                 for scope in self.groups if not self.stack_safe(scope)]
        return {"stack_count": len(stack), "arena_count": len(arena), "stack": stack, "arena": arena,
                "addressed_code_locals": len(self.addressed_code_locals),
                "code_local_places": list(self.addressed_code_locals.values())}

    def initialize_frame(self, emitter, scope: Scope, pointer: str):
        self.initialized_frames.add(scope)
        emitter.line(f"lm_init_{self.name(scope)}({pointer});")

    def frame_initializers(self) -> str:
        """One initializer per used DATA owner. Each activation still reads its current source graph values."""
        lines = []
        called = {method.parent for method in self.program.methods}
        for scope in self.groups:
            if scope not in self.initialized_frames:
                continue
            owner = self.name(scope)
            lines.extend([f"static void lm_init_{owner}(Frame_{owner} *frame) {{",
                          "    memset(frame, 0, sizeof *frame);",
                          f"    frame->base.owner = {self.scope_ref(scope)};"])
            for field in scope.fields.values():
                if field.init is not None and field.type.kind != "array" and self.terminal(field):
                    name = self.field_name(field)
                    lines.extend([f"    frame->{name} = *{self.graph_place(field)};",
                                  f"    frame->ready_{name} = 1;"])
            lines.append("}")
            if scope in called or scope in self.initialized_frames:
                cell = self.cell(scope)
                lines.extend([f"static LmActivation *lm_prepare_{owner}(LmContext *e, void *local) {{",
                              f"    Frame_{owner} *frame = local ? (Frame_{owner} *)local : (Frame_{owner} *)lm_backing(e, sizeof(Frame_{owner}), LM_ALIGN(Frame_{owner}), NULL);",
                              f"    lm_init_{owner}(frame);",
                              "    return &frame->base;",
                              "}"])
                lines.extend([f"static void lm_seed_{owner}(LmContext *e, LmActivation *prepared, LmActivation *saved, LmActivation *const *outer, unsigned depth) {{",
                              f"    Frame_{owner} *frame = (Frame_{owner} *)prepared;",
                              "    (void)e; (void)frame; (void)saved; (void)outer; (void)depth;"])
                owners = self.chain(scope)
                for field in scope.fields.values():
                    if not self.defaulted(field):
                        continue
                    fname = self.field_name(field)
                    fact = f"Fact_{owner}_{fname}"
                    lines.extend([f"    if (!frame->ready_{fname}) {{",
                                  f"        {fact} *pending = &frame->fact_{fname};",
                                  "        pending->c0 = frame;"])
                    for depth, ancestor in enumerate(owners[1:], 1):
                        position = len(owners) - 1 - depth
                        lines.append(f"        pending->c{depth} = lm_outer(e, outer, depth, {position}u, {self.scope_ref(ancestor)}, {self.cells[ancestor]}u);")
                    lines.append("    }")
                lines.append("}")
        return "\n".join(lines)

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
        # a value carries no qualifier; a pointer's target keeps one, so the address of a const cell is not supplied
        # to a pointer that would write it
        expected, got = unqualified(expected), unqualified(actual.type)
        if expected == got:
            return
        if expected.kind == "scalar" and got.kind == "scalar":
            return
        if expected.kind == "pointer":
            signature = pointer_signature(expected)
            actual_signature = pointer_signature(got)
            if signature is not None and actual_signature is not None:
                if ([f.type for f in signature.fields.values()] == [f.type for f in actual_signature.fields.values()]
                        and (signature.result or VOID) == (actual_signature.result or VOID)):
                    return
            if signature is not None and actual.scope is not None and actual.scope.is_method:
                if [f.type for f in signature.fields.values()] == [f.type for f in actual.scope.parent.fields.values()] and (signature.result or VOID) == self.method_result(actual.scope):
                    return
            if got.kind == "pointer":
                if (expected.target is None or got.target is None
                        or isinstance(expected.target, Type) and expected.target.kind == "void"
                        or isinstance(got.target, Type) and got.target.kind == "void"
                        or expected.target == got.target
                        or record_through(expected) is not None and record_through(expected) is record_through(got)
                        and pointer_depth(expected) == pointer_depth(got)):
                    return
            if got.kind == "record" and record_pointee(expected) is not None and record_pointee(expected) is record_scope(got):
                return
            if got.kind == "scalar" and got.name not in ("float", "double", "ldouble"):
                # Native L2 numeric addresses have the ordinary address interpretation.
                return
        if expected.kind == "array" and got.kind == "array" and expected.target == got.target:
            if len(expected.extent) == len(got.extent) and all(a is None or a == b for a, b in zip(expected.extent, got.extent)):
                return
        if expected.kind == "record" and got.kind == "record" and expected.target is got.target:
            return
        if (expected.kind == "record" and got.kind == "pointer" and pointer_depth(got) == 1
                and isinstance(got.target, Type) and not got.target.const
                and record_pointee(got) is expected.target):
            return
        raise BootstrapError(f"cannot supply {self.type_name(got)} to {self.type_name(expected)}", token)

    def convert(self, expected: Type, actual: Value, token: Token | None) -> str:
        self.compatible(expected, actual, token)
        if expected.kind == "pointer" and actual.type.kind == "scalar":
            return f"(({self.ctype(expected)})(uintptr_t)({actual.code}))"
        return actual.code

    def frames(self) -> str:
        lines = ["typedef struct LmPreparedLink { unsigned cell; LmActivation *saved; LmActivation *working; } LmPreparedLink;",
                 "typedef struct LmPrepared { LmActivation *frame; LmActivation *saved; unsigned count; LmPreparedLink *links; } LmPrepared;",
                 "static void lm_publish_links(LmContext *e, LmPrepared *p) { unsigned i; for (i = 0; i < p->count; ++i) e->cells[p->links[i].cell] = p->links[i].working; }",
                 "static void lm_restore_links(LmContext *e, LmPrepared *p) { unsigned i = p->count; while (i) { --i; e->cells[p->links[i].cell] = p->links[i].saved; } }"]
        for scope in self.groups:
            lines.append(f"typedef struct Frame_{self.name(scope)} Frame_{self.name(scope)};")
        for scope in self.groups:
            name, owners = self.name(scope), self.chain(scope)
            for field in scope.fields.values():
                if not self.defaulted(field):
                    continue
                fname = self.field_name(field)
                lines.append(f"typedef struct Fact_{name}_{fname} {{")
                lines.append(f"    unsigned char ready; {self.ctype(field.type)} value;")
                for depth, owner in enumerate(owners):
                    typ = f"Frame_{self.name(owner)}" if depth == 0 else "LmActivation"
                    lines.append(f"    {typ} *c{depth};")
                lines.append(f"}} Fact_{name}_{fname};")
        for scope in self.groups:
            name = self.name(scope)
            lines.append(f"struct Frame_{name} {{ LmActivation base;")
            for field in scope.fields.values():
                fname = self.field_name(field)
                lines.append(f"    {self.ctype(field.type)} {fname}; unsigned char ready_{fname};")
                if self.defaulted(field):
                    lines.append(f"    Fact_{name}_{fname} fact_{fname}; Fact_{name}_{fname} *pending_{fname};")
            lines.append("};")
        for method in self.program.methods:
            name, owner = self.name(method), method.parent
            ancestors = list(reversed(self.chain(owner)[1:]))
            needed = set(self.method_owners.get(method, ()))
            lines.append(f"typedef struct Storage_{name} {{")
            lines.append(f"    LmPrepared call; LmPreparedLink links[{max(1, len(needed))}];")
            if self.stack_safe(owner):
                lines.append(f"    Frame_{self.name(owner)} frame;")
            for position, ancestor in enumerate(ancestors):
                if ancestor in needed and self.stack_safe(ancestor):
                    lines.append(f"    LmLazyActivation marker_{position}; Frame_{self.name(ancestor)} fallback_{position};")
                    lines.append(f"    LmActivation *outer_{position}[{max(1, position)}];")
            lines.append(f"}} Storage_{name};")
        for scope in self.groups:
            name, owners = self.name(scope), self.chain(scope)
            for field in scope.fields.values():
                if self.defaulted(field):
                    lines.append(f"static {self.ctype(field.type)} *fill_{name}_{self.field_name(field)}"
                                 f"(LmContext *e{self.chain_parameters(owners, first_materialized=True)});")
            if scope in self.record_models:
                lines.append(f"static Lmx *instance_{name}(LmContext *e, Lmx *parent{self.chain_parameters(owners)});")
        for method in self.program.methods:
            result = self.ctype(self.method_result(method))
            lines.append(f"static {result} call_{self.name(method)}({self.parameters(method)});")
            lines.append(f"static {result} prepared_{self.name(method)}({self.parameters(method)}, LmActivation *prepared);")
            lines.append(f"static {result} prepared_complete_{self.name(method)}({self.complete_parameters(method)}, LmActivation *prepared);")
            lines.append(f"static LmPrepared *prepare_{self.name(method)}(LmContext *, void *, LmActivation *const *, unsigned);")
            lines.append(f"static {result} invoke_{self.name(method)}({self.parameters(method)}, LmPrepared *prepared);")
            lines.append(f"static {result} invoke_complete_{self.name(method)}({self.complete_parameters(method)}, LmPrepared *prepared);")
            lines.append(f"static {result} body_{self.name(method)}(LmContext *e);")
        for signature in self.signature_groups:
            parts = ["LmContext *"]
            for field in signature.fields.values():
                parts.extend(("int", self.ctype(field.type)))
            name = self.name(signature)
            lines.append(f"typedef {self.ctype(signature.result or VOID)} (*Native_{name})({', '.join(parts)});")
        for index, (parameters, result) in enumerate(self.shapes):
            arguments = ", ".join(["LmContext *", *(part for typ in parameters for part in ("int", self.ctype(typ))), "LmPrepared *"])
            complete_arguments = ", ".join(["LmContext *", *(self.ctype(typ) for typ in parameters), "LmPrepared *"])
            lines.append(f"typedef struct LmShape_{index} {{")
            lines.append(f"    {self.ctype(result)} (*entry)({arguments});")
            lines.append(f"    {self.ctype(result)} (*complete)({complete_arguments});")
            lines.append("    LmPrepared *(*open)(LmContext *e, void *storage, LmActivation *const *outer, unsigned depth);")
            lines.append("    size_t storage_size; size_t storage_align;")
            lines.append("    unsigned cell;")
            lines.append("    void (*seed)(LmContext *, LmActivation *, LmActivation *, LmActivation *const *, unsigned);")
            lines.append("    void (*inherit)(LmContext *, LmActivation *, LmActivation *, const unsigned char *);")
            for position, typ in enumerate(parameters):
                lines.append(f"    {self.ctype(typ)} *(*place_{position})(LmContext *e, LmActivation *prepared, LmActivation *const *outer, unsigned depth, int demand);")
                lines.append(f"    void (*mark_{position})(LmActivation *prepared);")
            lines.append(f"}} LmShape_{index};")
        if self.shapes and self.entry_reads:
            lines.append(f"static LmEntry lm_entry_table[{self.entry_capacity}];")
        for signature in self.callback_signatures:
            lines.append(f"static void invoke_callback_{self.name(signature)}(LmxCallback *packet);")
        return "\n".join(lines)

    def callback_entries(self):
        lines = []
        for signature in self.callback_signatures:
            name = self.name(signature)
            field = next(iter(signature.fields.values()))
            result = signature.result or VOID
            shape = self.shapes.index(self.shape_of(signature))
            invocation = f"entry->complete(e, ({self.ctype(field.type)})packet->argument, prepared)"
            lines.append(f"static void invoke_callback_{name}(LmxCallback *packet) {{")
            lines.append("    LmContext *e = &packet->context;")
            lines.append(f"    const LmShape_{shape} *entry = (const LmShape_{shape} *)packet->call;")
            lines.append("    LmCallMark mark;")
            lines.append("    void *storage = lm_call_push(e, entry->storage_size, entry->storage_align, &mark);")
            lines.append("    LmPrepared *prepared = entry->open(e, storage, NULL, 0u);")
            if result.kind == "pointer":
                lines.append(f"    packet->result = (void *){invocation};")
            else:
                lines.append(f"    packet->status = {invocation};")
            lines.append("    lm_call_pop(e, &mark);")
            lines.append("}")
        return "\n".join(lines)

    def entry_descriptors(self) -> str:
        """For each method a typed reference can hold: its wrapper, the opening of its DATA frame and the receiving of
        each argument. The method's Structure finds the descriptor (lm_entry)."""
        output, places, inherited = [], set(), set()
        for method in self.entries:
            owner = method.parent
            name = self.name(owner)
            storage = f"Storage_{self.name(method)}"
            members = [f"invoke_{self.name(method)}", f"invoke_complete_{self.name(method)}", f"prepare_{self.name(method)}",
                       f"sizeof({storage})", f"LM_ALIGN({storage})", str(self.cells[owner]), f"lm_seed_{name}", f"lm_inherit_{name}"]
            if owner not in inherited:
                inherited.add(owner)
                inherit = Body(self, owner)
                inherit.line(f"static void lm_inherit_{name}(LmContext *e, LmActivation *prepared, LmActivation *saved, const unsigned char *supplied) {{")
                inherit.indent += 1
                inherit.line("(void)e; (void)prepared; (void)supplied;")
                fields = method_parameters(method)
                complete = " && ".join(f"supplied[{position}]" for position in range(len(fields))) or "1"
                inherit.line(f"if (!saved || ({complete})) return;")
                inherit.line(f"Frame_{name} *destination = (Frame_{name} *)prepared;")
                inherit.line(f"Frame_{name} *source = (Frame_{name} *)lm_data(e, saved);")
                inherit.line("(void)destination; (void)source;")
                for position, field in enumerate(method_parameters(method)):
                    fname = self.field_name(field)
                    inherit.line(f"if (!supplied[{position}] && source->ready_{fname}) {{")
                    inherit.indent += 1
                    if field.type.kind == "array":
                        copied = inherit.array_from_value(field.type, Value(f"source->{fname}", field.type),
                                                          self.scope_ref(owner), field.node.tokens[0])
                        inherit.line(f"destination->{fname} = {copied.code};")
                    else:
                        inherit.line(f"destination->{fname} = source->{fname};")
                    inherit.line(f"destination->ready_{fname} = 1;")
                    if self.defaulted(field):
                        inherit.line(f"destination->pending_{fname} = NULL;")
                    inherit.indent -= 1
                    inherit.line("}")
                    if self.defaulted(field):
                        inherit.line(f"else if (!supplied[{position}]) {{")
                        inherit.indent += 1
                        inherit.line(f"if (!source->pending_{fname}) source->pending_{fname} = &source->fact_{fname};")
                        inherit.line(f"destination->ready_{fname} = 0;")
                        inherit.line(f"destination->pending_{fname} = source->pending_{fname};")
                        inherit.indent -= 1
                        inherit.line("}")
                inherit.indent -= 1
                inherit.line("}")
                output.extend(inherit.lines)
            for field in method_parameters(method):
                fname = self.field_name(field)
                members.extend((f"lm_place_{name}_{fname}", f"lm_mark_{name}_{fname}"))
                if field in places:
                    continue
                places.add(field)
                native = self.ctype(field.type)
                emitter = Body(self, owner)
                emitter.line(f"static {native} *lm_place_{name}_{fname}(LmContext *e, LmActivation *prepared, LmActivation *const *outer, unsigned depth, int demand) {{")
                emitter.indent += 1
                emitter.line(f"Frame_{name} *f = (Frame_{name} *)prepared;")
                if self.defaulted(field):
                    emitter.line("if (demand) {")
                    emitter.indent += 1
                    # the default reads the caller's frames of the owners the two chains share
                    for at, ancestor in enumerate(reversed(self.chain(owner)[1:])):
                        emitter.line(f"LmActivation *a{at} = lm_outer(e, outer, depth, {at}u, "
                                     f"{self.scope_ref(ancestor)}, {self.cells[ancestor]}u);")
                        emitter.frames[ancestor] = (f"a{at}", False)
                    emitter.obtain(field, "f")
                    emitter.indent -= 1
                    emitter.line("}")
                else:
                    emitter.line("(void)e; (void)outer; (void)depth; (void)demand;")
                emitter.line(f"return &f->{fname};")
                emitter.indent -= 1
                emitter.line("}")
                emitter.line(f"static void lm_mark_{name}_{fname}(LmActivation *prepared) {{")
                emitter.indent += 1
                emitter.line(f"((Frame_{name} *)prepared)->ready_{fname} = 1;")
                if self.defaulted(field):
                    emitter.line(f"((Frame_{name} *)prepared)->pending_{fname} = NULL;")
                emitter.indent -= 1
                emitter.line("}")
                output.extend(emitter.lines)
            output.append(f"static const LmShape_{self.shapes.index(self.method_shape(method))} lm_call_{self.name(method)} = "
                          f"{{ {', '.join(members)} }};")
        return "\n".join(output)

    def native_entries(self):
        """The native table of the graph, and the entry table the typed calls read."""
        lines = ["static void lm_register_methods(LmContext *e) {", "    (void)e;"]
        for method in self.entries:
            signature = next(item for item in self.signature_groups if self.shape_of(item) == self.method_shape(method))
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
                f"        lm_entry_put(lm_entry_table, {self.entry_capacity - 1}u, target, &lm_call_{self.name(method)});",
                "    }",
            ])
        lines.append("}")
        return "\n".join(lines)

    def target_preparations(self) -> str:
        """Prepare one call's own frame and its proven lexical links without publishing them."""
        output = []
        for method in self.program.methods:
            owner = method.parent
            name = self.name(method)
            ancestors = list(reversed(self.chain(owner)[1:]))
            needed = set(self.method_owners.get(method, ()))
            self.initialized_frames.add(owner)
            self.initialized_frames.update(needed)
            emitter = Body(self, method)
            emitter.line(f"static LmPrepared *prepare_{name}(LmContext *e, void *storage, LmActivation *const *outer, unsigned depth) {{")
            emitter.indent += 1
            emitter.line(f"Storage_{name} *local = (Storage_{name} *)storage;")
            emitter.line("LmPrepared *prepared = &local->call;")
            emitter.line("prepared->links = local->links;")
            emitter.line("prepared->count = 0;")
            emitter.line(f"prepared->saved = {self.cell(owner)};")
            emitter.line(f"prepared->frame = lm_prepare_{self.name(owner)}(e, {'&local->frame' if self.stack_safe(owner) else 'NULL'});")
            if ancestors:
                emitter.line(f"LmActivation *anchors[{len(ancestors)}] = {{0}};")
            else:
                emitter.line("(void)outer; (void)depth;")
            for position, ancestor in enumerate(ancestors):
                index = self.cells[ancestor]
                aname = self.name(ancestor)
                emitter.line(f"anchors[{position}] = lm_outer(e, outer, depth, {position}u, {self.scope_ref(ancestor)}, {index}u);")
                if ancestor not in needed:
                    continue
                emitter.line(f"if (!anchors[{position}]) {{")
                emitter.indent += 1
                local_marker = f"&local->marker_{position}" if self.stack_safe(ancestor) else "NULL"
                local_frame = f"&local->fallback_{position}" if self.stack_safe(ancestor) else "NULL"
                local_outer = f"local->outer_{position}" if self.stack_safe(ancestor) else "NULL"
                emitter.line(f"anchors[{position}] = lm_lazy_activation(e, {local_marker}, {local_frame}, {local_outer}, {self.scope_ref(ancestor)}, lm_prepare_{aname}, lm_seed_{aname}, {'anchors' if position else 'NULL'}, {position}u);")
                emitter.indent -= 1
                emitter.line("}")
                emitter.line(f"if (anchors[{position}] != e->cells[{index}]) {{")
                emitter.indent += 1
                emitter.line("LmPreparedLink *link = &prepared->links[prepared->count++];")
                emitter.line(f"link->cell = {index}u; link->saved = e->cells[{index}]; link->working = anchors[{position}];")
                emitter.indent -= 1
                emitter.line("}")
            emitter.line(f"lm_seed_{self.name(owner)}(e, prepared->frame, prepared->saved, {'anchors' if ancestors else 'NULL'}, {len(ancestors)}u);")
            emitter.line("return prepared;")
            emitter.indent -= 1
            emitter.line("}")
            output.extend(emitter.lines)
        return "\n".join(output)

    def resolve_target_owners(self) -> None:
        """Propagate already-emitted field and call facts; do not revisit source graphs."""
        facts = {**self.method_facts, **self.initializer_facts}
        owners = {node: {owner for owner in referenced if not owner.is_method}
                  for node, (_, _, referenced) in facts.items()}
        dependents = {node: set() for node in facts}
        for node, (fields, calls, _) in facts.items():
            dependencies = {item for item in fields if item in self.initializer_facts}
            dependencies.update(method for method in calls if method in self.method_facts)
            for dependency in dependencies:
                dependents[dependency].add(node)
        pending = list(facts)
        queued = set(pending)
        while pending:
            node = pending.pop()
            queued.remove(node)
            for dependent in dependents[node]:
                before = len(owners[dependent])
                owners[dependent].update(owners[node])
                if len(owners[dependent]) != before and dependent not in queued:
                    pending.append(dependent)
                    queued.add(dependent)
        for method in self.program.methods:
            demanded = owners.get(method, set())
            self.method_owners[method] = tuple(owner for owner in reversed(self.chain(method.parent)[1:])
                                                if owner in demanded)

    def fills(self) -> str:
        """For each field with a default: the fill of a DATA frame (c0), given the frames of its owner's lexical chain."""
        output = []
        for scope in self.groups:
            name, owners = self.name(scope), self.chain(scope)
            for field in scope.fields.values():
                if not self.defaulted(field):
                    continue
                fname = self.field_name(field)
                emitter = Body(self, scope)
                emitter.frames = {owner: (f"c{depth}", depth == 0) for depth, owner in enumerate(owners)}
                emitter.line(f"static {self.ctype(field.type)} *fill_{name}_{fname}(LmContext *e{self.chain_parameters(owners, first_materialized=True)}) {{")
                emitter.indent += 1
                emitter.line(f"Frame_{name} *destination = c0;")
                emitter.line(f"Fact_{name}_{fname} *fact = c0->pending_{fname};")
                emitter.line(f"if (!fact) {{ fact = &c0->fact_{fname}; c0->pending_{fname} = fact; }}")
                emitter.line("if (fact && fact->ready) {")
                emitter.indent += 1
                if field.type.kind == "array":
                    ready = emitter.array_from_value(field.type, Value("fact->value", field.type),
                                                     self.scope_ref(scope), field.node.tokens[0])
                    emitter.line(f"destination->{fname} = {ready.code};")
                else:
                    emitter.line(f"destination->{fname} = fact->value;")
                emitter.line(f"destination->ready_{fname} = 1;")
                emitter.line(f"destination->pending_{fname} = NULL;")
                emitter.line(f"return &destination->{fname};")
                emitter.indent -= 1
                emitter.line("}")
                for depth, owner in enumerate(owners):
                    emitter.line(f"LmActivation *fact_saved_{depth} = {self.cell(owner)};")
                emitter.line("if (fact) {")
                emitter.indent += 1
                for depth, owner in enumerate(owners):
                    emitter.line(f"c{depth} = fact->c{depth};")
                    emitter.line(f"{self.cell(owner)} = (LmActivation *)c{depth};")
                emitter.indent -= 1
                emitter.line("}")
                if self.terminal(field) and field.init is not None:
                    value = Value(f"*{self.graph_place(field)}", field.type)
                elif field.type.kind == "array":
                    value = emitter.make_array(field.type, field.init, self.scope_ref(scope))
                else:
                    # a pointer whose value names a Structure or a method takes that reference, as the instance code does
                    target = self.static_pointer_target(field)
                    value = (Value(self.scope_ref(target), field.type) if target is not None
                             else emitter.expression(field.init, field.type))
                resolved = emitter.temp(field.type, self.convert(field.type, value, field.node.tokens[0]))
                emitter.line("if (fact) {")
                emitter.indent += 1
                for depth, owner in enumerate(owners):
                    emitter.line(f"{self.cell(owner)} = fact_saved_{depth};")
                emitter.line(f"fact->value = {resolved};")
                emitter.line("fact->ready = 1;")
                emitter.indent -= 1
                emitter.line("}")
                emitter.line(f"if (fact && destination->ready_{fname} && destination->pending_{fname} != fact)")
                emitter.line(f"    return &destination->{fname};")
                if field.type.kind == "array":
                    own = emitter.array_from_value(field.type, Value(resolved, field.type),
                                                   self.scope_ref(scope), field.node.tokens[0])
                    emitter.line(f"destination->{fname} = {own.code};")
                else:
                    emitter.line(f"destination->{fname} = {resolved};")
                emitter.line(f"destination->ready_{fname} = 1;")
                emitter.line(f"destination->pending_{fname} = NULL;")
                emitter.line(f"return &destination->{fname};")
                emitter.indent -= 1
                emitter.line("}")
                self.initializer_facts[field] = (emitter.demanded_fields, emitter.called_methods, emitter.referenced_owners)
                output.extend(emitter.lines)
        return "\n".join(output)

    def instances(self) -> str:
        output = []
        for scope in self.record_models:
            owner_layout = self.program.owner_layouts.get(id(scope))
            if owner_layout is not None and owner_layout.contains_qualified:
                raise BootstrapError('qualified TYPE head in an instance layout is not supported', scope.node.tokens[0])
            emitter, owners = Body(self, scope), self.chain(scope)
            emitter.frames = {owner: (f"c{depth}", False) for depth, owner in enumerate(owners)}
            emitter.line(f"static Lmx *instance_{self.name(scope)}(LmContext *e, Lmx *parent{self.chain_parameters(owners)}) {{")
            emitter.indent += 1
            typ = Type("record", scope.name, scope)
            emitter.line(f"Lmx *object = lm_structure(e, {self.type_ref(typ)}, parent, {len(scope.statements)});")
            for field in scope.fields.values():
                token = field.node.tokens[0]
                if field.type.kind == "array":
                    value = emitter.make_array(field.type, field.init, "object")
                    emitter.line(f"object->storage[{field.index}] = {value.code};")
                elif field.type.kind == "record":
                    if field.init is not None:
                        raise BootstrapError("record model references are outside the instance subset", token)
                    absent = self.static_type(f"lm_absent_type(e, {self.type_ref(field.type)})")
                    emitter.line(f"object->storage[{field.index}] = lm_record(e, {absent}, 0, 1, NULL);")
                elif field.init is None:
                    absent = self.static_type(f"lm_absent_type(e, {self.type_ref(field.type)})")
                    emitter.line(f"object->storage[{field.index}] = lm_record(e, {absent}, 0, 1, NULL);")
                else:
                    target = self.static_pointer_target(field)
                    value = Value(self.scope_ref(target), field.type) if target is not None else emitter.expression(field.init, field.type)
                    temp = emitter.temp(field.type, self.convert(field.type, value, token))
                    native = self.ctype(field.type)
                    emitter.line(f"object->storage[{field.index}] = lm_record(e, {self.type_ref(field.type)}, sizeof({native}), LM_ALIGN({native}), &{temp});")
                emitter.line(f"lm_name_at(e, &object->storage[{field.index}], {self.static_name(field.name)});")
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
            emitter.line(f"static {self.ctype(result)} prepared_{self.name(method)}({self.parameters(method)}, LmActivation *prepared) {{")
            emitter.indent += 1
            parent_name, cell = self.name(method.parent), self.cell(method.parent)
            fields = method_parameters(method)
            if fields:
                emitter.line(f"Frame_{parent_name} *f_{parent_name} = (Frame_{parent_name} *)prepared;")
            else:
                emitter.line("(void)prepared;")
            for field in fields:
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
                    emitter.line(f"f_{parent_name}->{fname} = arg_{fname};")
                else:
                    emitter.line(f"f_{parent_name}->{fname} = arg_{fname};")
                emitter.line(f"f_{parent_name}->ready_{fname} = 1;")
                if self.defaulted(field):
                    emitter.line(f"f_{parent_name}->pending_{fname} = NULL;")
                emitter.indent -= 1
                emitter.line("}")
            if result.kind == "void":
                emitter.line(f"body_{self.name(method)}(e);")
            else:
                emitter.line(f"{self.ctype(result)} result = body_{self.name(method)}(e);")
                emitter.line("return result;")
            emitter.indent -= 1
            emitter.line("}")
            emitter.line(f"static {self.ctype(result)} prepared_complete_{self.name(method)}({self.complete_parameters(method)}, LmActivation *prepared) {{")
            emitter.indent += 1
            if fields:
                emitter.line(f"Frame_{parent_name} *f_{parent_name} = (Frame_{parent_name} *)prepared;")
            else:
                emitter.line("(void)prepared;")
            for field in fields:
                fname = self.field_name(field)
                if field.type.kind == "array":
                    emitter.line(f"if (f_{parent_name}->ready_{fname}) {{")
                    emitter.indent += 1
                    emitter.line(f"lm_array_copy(f_{parent_name}->{fname}, arg_{fname}, sizeof({self.ctype(field.type.target)}));")
                    emitter.indent -= 1
                    emitter.line("} else {")
                    emitter.indent += 1
                    value = emitter.array_from_value(field.type, Value(f"arg_{fname}", field.type),
                                                     self.scope_ref(method.parent), field.node.tokens[0])
                    emitter.line(f"f_{parent_name}->{fname} = {value.code};")
                    emitter.indent -= 1
                    emitter.line("}")
                else:
                    emitter.line(f"f_{parent_name}->{fname} = arg_{fname};")
                emitter.line(f"f_{parent_name}->ready_{fname} = 1;")
                if self.defaulted(field):
                    emitter.line(f"f_{parent_name}->pending_{fname} = NULL;")
            if result.kind == "void":
                emitter.line(f"body_{self.name(method)}(e);")
            else:
                emitter.line(f"return body_{self.name(method)}(e);")
            emitter.indent -= 1
            emitter.line("}")
            emitter.line(f"static {self.ctype(result)} invoke_{self.name(method)}({self.parameters(method)}, LmPrepared *call_state) {{")
            emitter.indent += 1
            emitter.line("LmActivation *saved = call_state->saved;")
            emitter.line(f"Frame_{parent_name} *local = (Frame_{parent_name} *)call_state->frame;")
            emitter.line("lm_publish_links(e, call_state);")
            missing = " || ".join(f"!has_{self.field_name(field)}" for field in fields) or "0"
            emitter.line(f"if (saved && ({missing})) {{")
            emitter.indent += 1
            emitter.line(f"Frame_{parent_name} *source = (Frame_{parent_name} *)lm_data(e, saved);")
            emitter.line("(void)source;")
            for field in fields:
                fname = self.field_name(field)
                emitter.line(f"if (!has_{fname} && source->ready_{fname}) {{")
                emitter.indent += 1
                if field.type.kind == "array":
                    copied = emitter.array_from_value(field.type, Value(f"source->{fname}", field.type),
                                                      self.scope_ref(method.parent), field.node.tokens[0])
                    emitter.line(f"local->{fname} = {copied.code};")
                else:
                    emitter.line(f"local->{fname} = source->{fname};")
                emitter.line(f"local->ready_{fname} = 1;")
                if self.defaulted(field):
                    emitter.line(f"local->pending_{fname} = NULL;")
                emitter.indent -= 1
                emitter.line("}")
                if self.defaulted(field):
                    emitter.line(f"else if (!has_{fname}) {{")
                    emitter.indent += 1
                    emitter.line(f"if (!source->pending_{fname}) source->pending_{fname} = &source->fact_{fname};")
                    emitter.line(f"local->ready_{fname} = 0;")
                    emitter.line(f"local->pending_{fname} = source->pending_{fname};")
                    emitter.indent -= 1
                    emitter.line("}")
            emitter.indent -= 1
            emitter.line("}")
            emitter.line(f"{cell} = &local->base;")
            restore = f"{cell} = saved;"
            args = ["e"]
            for field in fields:
                name = self.field_name(field)
                args.extend((f"has_{name}", f"arg_{name}"))
            args.append("&local->base")
            call = f"prepared_{self.name(method)}({', '.join(args)})"
            if result.kind == "void":
                emitter.line(call + ";")
                emitter.line(restore)
                emitter.line("lm_restore_links(e, call_state);")
            else:
                emitter.line(f"{self.ctype(result)} result = {call};")
                emitter.line(restore)
                emitter.line("lm_restore_links(e, call_state);")
                emitter.line("return result;")
            emitter.indent -= 1
            emitter.line("}")
            emitter.line(f"static {self.ctype(result)} invoke_complete_{self.name(method)}({self.complete_parameters(method)}, LmPrepared *call_state) {{")
            emitter.indent += 1
            emitter.line("lm_publish_links(e, call_state);")
            emitter.line(f"{cell} = call_state->frame;")
            complete_args = ["e", *(f"arg_{self.field_name(field)}" for field in fields), "call_state->frame"]
            complete_call = f"prepared_complete_{self.name(method)}({', '.join(complete_args)})"
            if result.kind == "void":
                emitter.line(complete_call + ";")
                emitter.line(f"{cell} = call_state->saved;")
                emitter.line("lm_restore_links(e, call_state);")
            else:
                emitter.line(f"{self.ctype(result)} result = {complete_call};")
                emitter.line(f"{cell} = call_state->saved;")
                emitter.line("lm_restore_links(e, call_state);")
                emitter.line("return result;")
            emitter.indent -= 1
            emitter.line("}")
            # Native callers keep their ABI and use the same target protocol.
            emitter.line(f"static {self.ctype(result)} call_{self.name(method)}({self.parameters(method)}) {{")
            emitter.indent += 1
            emitter.line(f"Storage_{self.name(method)} call_storage;")
            emitter.line(f"LmPrepared *call_state = prepare_{self.name(method)}(e, &call_storage, NULL, 0u);")
            args = ["e"]
            for field in fields:
                fname = self.field_name(field)
                args.extend((f"has_{fname}", f"arg_{fname}"))
            args.append("call_state")
            invocation = f"invoke_{self.name(method)}({', '.join(args)})"
            if result.kind == "void":
                emitter.line(invocation + ";")
            else:
                emitter.line(f"return {invocation};")
            emitter.indent -= 1
            emitter.line("}")
            output.extend(emitter.lines)
        return "\n".join(output)

    @classmethod
    def for_typing(cls, program: Program, abi: NumericABI) -> "Backend":
        """A Backend that only answers the analysis: no layout, so no check of the emission runs early."""
        backend = cls.__new__(cls)
        backend.program, backend.abi = program, abi
        backend.record_models = record_model_scopes(program)
        return backend

    def type_program(self) -> None:
        """The one analysis of every written expression, before the flow check and the emission: DATA initializers and
        every method, the unreached ones included (rule 9).  Refusals are stored, not raised; the consumer of a node
        raises them in its own order, and an error of a whole statement is left for that consumer too."""
        program = self.program
        program.typed = True
        for scope in program.scopes:
            if not scope.is_method and scope not in program.c_registry_scopes:
                typing = Typing(self, scope, {})
                for item in scope.fields.values():
                    self.type_initializer(typing, item)
        for scope in [*program.methods, *(scope for scope in program.scopes if scope in program.code_only)]:
            self.type_block(scope, scope.statements, {})

    def type_initializer(self, typing: "Typing", item: Field) -> None:
        if item.init is None:
            return
        if item.type.kind == "array" and item.init.kind in ("array", "group"):
            for element in item.init.args:
                analyse_elements(typing, element)
        else:
            analyse(typing, item.init)

    def type_block(self, method: Scope, statements: list[Statement], local_names: dict) -> None:
        program = self.program
        typing = Typing(self, method, local_names)
        for index, statement in enumerate(statements):
            if id(statement) in program.semantic_closers or not statement.tokens:
                continue
            head = statement.tokens[0].text
            if head in ("break", "continue"):
                continue
            try:
                if head in ("else", "return", "if", "while"):
                    written = program.statement_expression(statement)
                    if written is not None:
                        analyse(typing, written)
                    self.type_block(method, statement.children, dict(local_names))
                    continue
                if id(statement) in program.code_calls:
                    analyse(typing, program.code_calls[id(statement)])
                    continue
                steps = program.code_steps(statement)
                if not steps:
                    item = declaration(statement, method, program, index)
                    steps = () if item is None else (("field", item, item.init),)
                if not steps:
                    analyse(typing, program.statement_expression(statement))
                else:
                    for kind, item, expression in steps:
                        if kind == "write":
                            analyse(typing, expression)
                        else:
                            self.type_initializer(typing, item)
                            local_names[item.name] = Value("", item.type, "&", item)
            except BootstrapError:
                continue   # the consumer of this statement raises it

    def compile(self, entry: Scope, observations: list[str], *, capture_graph=False) -> str:
        from graph import GraphEmitter
        self.graph_result = None
        self.reached_sources = None
        self.deferred_graph_fields = {}
        self.entry_reads = False
        self.graph_scopes = None
        bodies = []
        self.uses_atomic_adapter = False
        self.frame_proof = entry in self.program.frame_proof_entries
        for method in self.program.methods:
            emitter = Body(self, method)
            result = self.method_result(method)
            emitter.line(f"static {self.ctype(result)} body_{self.name(method)}(LmContext *e) {{")
            emitter.indent += 1
            emitter.begin_lexicals()
            emitter.statements(method.statements)
            if result.kind != "void":
                message = "method finished without a result: " + "\\".join(method.path)
                emitter.line(f"lm_fail({quote(message)});")
                emitter.line(f"return ({self.ctype(result)})0;")
            emitter.indent -= 1
            emitter.line("}")
            emitter.end_lexicals()
            emitter.finish_locals()
            self.method_facts[method] = (emitter.demanded_fields, emitter.called_methods, emitter.referenced_owners)
            bodies.extend(emitter.lines)
        fills = self.fills()
        instances = self.instances()
        self.resolve_target_owners()
        preparations = self.target_preparations()
        wrappers = self.wrappers()
        cells = f"#define LM_CELLS {max(1, len(self.groups))}\n"
        generated = ["/* Generated by the temporary LMX bootstrap; C99. */", None, guard_c(self.abi)]
        for header in sorted(set(self.program.includes)):
            generated.append("#include " + (header if header.startswith("<") else quote(header)))
        generated.append(self.c_declarations())
        generated.append(thread_local_declarations([
            (self.ctype(item.type), item.name) for item in self.program.c_tls.values()
        ]))
        generated.extend(self.layout_checks())
        owners_at = len(generated)
        generated.append(self.frames())
        statics_at = len(generated)
        generated.append(self.requirement_graph())
        # Observations are consumed after graph construction. Resolve each
        # once here, retaining any refusal for its original late position.
        observed = []
        for path in observations:
            try:
                value = self.lookup(entry, path)
            except BootstrapError as error:
                observed.append(error)
                continue
            observed.append(value)
            if (isinstance(value, Field) and value.physical_place is None and value.occurrence is not None
                    and value.type.const and value.occurrence.owner.const):
                self.reserve_const_graph_place(value)
        # Everything that names a graph node is generated before the graph is chosen: the owners of the reached code.
        entry_tables = [self.entry_descriptors(), self.native_entries()] if self.entry_reads else []
        callbacks = self.callback_entries()
        frame_inits = self.frame_initializers()
        observed_lines = self.observed_lines(entry, observations, observed)
        graph_text, graph_emitter, deferred = self.emit_graph(entry, capture_graph)
        generated.append(graph_text)
        generated.append(fills)
        generated.append(instances)
        generated.append(preparations)
        generated.append(wrappers)
        generated.extend(entry_tables)
        generated.append(callbacks)
        generated.append("\n".join(bodies))
        emitter = Body(self, entry)
        emitter.line("static int lm_R0(void) {")
        emitter.indent += 1
        emitter.line("LmContext context;")
        emitter.line("LmContext *e = &context;")
        emitter.line("lm_context_init(e);")
        emitter.line("lm_build_graph(e);")
        if self.entry_reads:
            emitter.line("lm_register_methods(e);")
        # the start is over: the canonical TYPE and string tables are only read from here on
        emitter.line("e->sealed = 1;")
        invocation = self.empty_call(entry)
        if self.method_result(entry).kind == "void":
            emitter.line(invocation + ";")
            emitter.line("int result = 0;")
        else:
            emitter.line(f"int result = (int){invocation};")
        for text in observed_lines:
            emitter.line(text)
        emitter.line("lm_context_destroy(e);")
        emitter.line("return result;")
        emitter.indent -= 1
        emitter.line("}")
        emitter.line("int main(void) {")
        emitter.indent += 1
        emitter.line("int result = lm_R0();")
        emitter.line("lm_release_thread_storage();")
        emitter.line("return result;")
        emitter.indent -= 1
        emitter.line("}")
        generated.append("\n".join(emitter.lines))
        # every section has registered the statics it reads; their declarations and filling stand before the first of them
        generated.insert(statics_at, frame_inits)
        generated.insert(statics_at, self.statics())
        generated.insert(owners_at, self.owners() + ("\n" + deferred if deferred else ""))
        # decided last: any section may be the first to name a callback TYPE
        generated[1] = cells + ("#define LMX_CALLBACKS 1\n" if self.uses_callbacks else "") + core_prelude(graph_emitter.uses_structural_names, atomics=self.uses_atomic_adapter or self.uses_callbacks)
        result = "\n\n".join(generated) + "\n"
        self.graph_result = graph_emitter.graph_result
        self.reached_sources = sorted(graph_emitter.reached_sources)
        # Optional diagnostics are compile-time only and do not alter generated C.
        report_directory = os.environ.get("LMX_BOOTSTRAP_FRAME_REPORT_DIR")
        if report_directory:
            report = self.frame_storage_report()
            report.update(entry="\\".join(entry.path), data_model=self.abi.name, target_os=self.program.target_os,
                          output_sha256=hashlib.sha256(result.encode("utf-8")).hexdigest())
            directory = Path(report_directory)
            directory.mkdir(parents=True, exist_ok=True)
            name = hashlib.sha256(report["entry"].encode("utf-8")).hexdigest() + ".json"
            temporary = None
            try:
                with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=directory,
                                                 prefix="." + name + ".", delete=False) as output:
                    temporary = Path(output.name)
                    json.dump(report, output, ensure_ascii=False, indent=2)
                    output.write("\n")
                os.replace(temporary, directory / name)
            finally:
                if temporary is not None:
                    temporary.unlink(missing_ok=True)
        return result

    def observed_lines(self, entry: Scope, observations: list[str], observed: list) -> list[str]:
        """The printf lines of the --observe paths: checked and placed before the graph is chosen, so that
        every node they read is kept."""
        lines: list[str] = []
        for path, field in zip(observations, observed):
            if isinstance(field, BootstrapError):
                raise field
            if not isinstance(field, Field) or not self.terminal(field) or field.init is None:
                raise BootstrapError("--observe requires a ready scalar graph field", entry.node.tokens[0])
            if field.type.kind != "scalar":
                raise BootstrapError("--observe supports numeric graph fields", field.node.tokens[0])
            value = f"*{self.graph_place(field)}"
            if field.type.name in ("float", "double", "ldouble"):
                lines.append(f'printf("%s=%.17Lg\\n", {quote(path)}, (long double)({value}));')
            elif field.type.name.startswith("u") or field.type.name in ("size_t", "byte"):
                lines.append(f'printf("%s=%llu\\n", {quote(path)}, (unsigned long long)({value}));')
            else:
                lines.append(f'printf("%s=%lld\\n", {quote(path)}, (long long)({value}));')
        return lines

    def emit_graph(self, entry: Scope, capture_graph: bool):
        """The graph text, its emitter and the deferred TYPE-head places. The emitter keeps the Structures the
        emitted code takes, with their ancestors and the top-level statements (GraphEmitter._emit_once)."""
        from graph import GraphEmitter
        emitter = GraphEmitter(self.program, self, capture_graph=capture_graph, entry=entry, reach=True)
        text = emitter.emit()
        deferred = self.deferred_graph_definitions(emitter.graph_result)
        return text, emitter, deferred

    def empty_call(self, method: Scope) -> str:
        arguments = ["e"]
        for field in method_parameters(method):
            arguments.extend(("0", f"({self.ctype(field.type)})0"))
        return f"call_{self.name(method)}({', '.join(arguments)})"


def structure(scope: Scope) -> Result:
    """A node that denotes a graph Structure."""
    return Result(Type("record", scope.name, scope), scope=scope)


def record_model_scopes(program: Program) -> list:
    """The Structures that are the TYPE of a record field, and the Structures of the record fields inside them: the
    record models whose instances are built as records (the set Backend.require_record_model collects)."""
    models: list = []
    pending = [field.type.target for field in program.all_fields() if field.type.kind == "record"]
    while pending:
        scope = pending.pop()
        if scope in models:
            continue
        models.append(scope)
        pending.extend(field.type.target for field in scope.fields.values() if field.type.kind == "record")
    return models


def ensure_typed(program: Program) -> None:
    """The one analysis of the program (Backend.type_program), once, before its first reader."""
    if not program.typed:
        Backend.for_typing(program, program.abi).type_program()


class Typing:
    """The compiler's environment of semantic.analyse: a scope, its locals and the Backend's lookups.

    The compiler refuses what it cannot type, as the admission of the node.  Its results are the program's.
    """

    def __init__(self, backend: Backend, scope: Scope, locals: dict):
        self.b = backend
        self.scope = scope
        self.locals = locals
        self.abi = backend.abi
        self.program = backend.program
        self.results = backend.program.results

    def name(self, expr: Expr) -> Result:
        if expr.kind == "lexical":
            return structure(self.scope.parent if self.scope.is_method else self.scope)
        if expr.value.startswith("c."):
            item = self.b.program.c_tls.get(expr.value[2:])
            if item is not None:
                return Result(item.type, place=True)
            typ = C_CONSTANTS.get(expr.value[2:])
            if typ is None:
                return refused("C constant has no bootstrap ABI description", expr.token)
            return Result(typ)
        local = self.locals.get(expr.value)
        if local is not None:
            return place_of(local.type, place=local.place is not None, scope=local.scope)
        try:
            target = self.b.lookup(self.scope, expr.value, expr.token)
        except BootstrapError as error:
            return Result(refusal=error)
        if isinstance(target, Field):
            return place_of(target.type)
        if isinstance(target, Scope):
            return structure(target)
        return refused("a signature is a TYPE, not an ordinary runtime value", expr.token)

    def path(self, expr: Expr, base) -> Result:
        path = expr_path(expr)
        if path and path.startswith("c."):
            if path[2:] in C_CONSTANTS:
                return Result(C_CONSTANTS[path[2:]])
            return refused("C constant has no bootstrap ABI description", expr.token)
        left = base()
        if left.refusal is not None:
            return Result(refusal=left.refusal)
        if left.type is None:
            return refused("cannot determine the expression TYPE without execution", expr.args[0].token)
        member = str(expr.value)
        if expr.token and expr.token.text == "\\":
            try:
                field = self.b.c_field(left.type, member, expr.token)
            except BootstrapError as error:
                return Result(refusal=error)
            if field is not None:
                return Result(field.type, place=left.type.kind == "pointer" or left.place)
        if left.scope is not None:
            try:
                target = _member(left.scope, member)
            except BootstrapError as error:
                return Result(refusal=error)
            if isinstance(target, Scope):
                return structure(target)
            if not isinstance(target, Field):
                return refused("path does not select a runtime value", expr.token)
            if target.type.const:
                return refused(CONST_FIELD_PATH, expr.token)
            if target.init is not None and target.scope not in self.b.record_models and self.b.static_pointer_target(target) is not None:
                return Result(target.type)   # a static reference of a group is a constant of its type: no graph place
            if not self.b.terminal(target) or target.init is None:
                return refused("graph access requires a ready terminal value; an uninitialized or computed declaration has no such place", target.node.tokens[0])
            return Result(target.type, place=True)
        record = member_owner(left.type)
        if record is None:
            if record_scope(left.type) is not None:
                return refused("a field path removes one pointer level; write a prefix \\ for each extra level", expr.token)
            return refused("field path requires structural data", expr.token)
        field = record.fields.get(member)
        if field is None:
            return refused(f"record has no field {member!r}", expr.token)
        if field.type.const:
            return refused(CONST_FIELD_PATH, expr.token)
        if field.init is None and field.type.kind not in ("record", "array"):
            return refused("record field has no graph payload", expr.token)
        if field.type.kind in ("scalar", "pointer", "c") and not self.b.terminal(field) and record not in self.b.record_models:
            # a field of a group is a graph node: a static reference is its constant, any other computed value is refused;
            # a field of a record model is built into each instance as a record, so it stays a place
            if self.b.static_pointer_target(field) is None:
                return refused("graph access requires a ready terminal value; an uninitialized or computed declaration has no such place", expr.token)
            return Result(field.type)
        return Result(field.type, place=field.type.kind not in ("record", "array"))

    def callee(self, expr: Expr) -> Callee | None:
        return door_callee(expr, self.b.program, lambda node: not self.is_builtin(node, node.value))

    def door(self, expr: Expr, name: str, env) -> Result:
        try:
            return Result(self.door_type(expr, name, env))
        except BootstrapError as error:
            return Result(refusal=error)

    def type_from(self, tokens) -> Type:
        return parse_type(tokens, self.scope, self.b.program)

    def admits(self, expected: Type, result: Result) -> str | None:
        try:
            self.b.compatible(expected, Value("", result.type, scope=result.scope), None)
        except BootstrapError as error:
            return error.message
        return None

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

    def door_type(self, expr: Expr, name: str, env) -> Type:
        """The result TYPE of a door call, admitting its actuals in env; nothing is evaluated."""
        def actual(node: Expr) -> Result:
            result = analyse(env, node)
            if result.refusal is not None:
                raise result.refusal
            return result

        if name == "sys\\c\\zero":
            return self.foreign_zero_type(expr)
        if name == "sys\\c\\callback":
            self.positional(expr, 2, "sys\\c\\callback takes a typed method reference and one explicit pointer argument")
            reference = actual(expr.args[1]).type
            signature = None if reference is None else pointer_signature(reference)
            if signature is None:
                raise BootstrapError("sys\\c\\callback needs a declared method signature", expr.args[1].token)
            fields = list(signature.fields.values())
            result = signature.result or VOID
            if (len(fields) != 1 or fields[0].type.kind != "pointer"
                    or pointer_signature(fields[0].type) is not None or record_scope(fields[0].type) is not None
                    or result != INT and result.kind != "pointer"
                    or pointer_signature(result) is not None or record_scope(result) is not None):
                raise BootstrapError("native callback signature has one native pointer input and int or native pointer result", expr.token)
            # the payload is received by the pointer parameter as by any pointer place: a number is an address
            message = converted(env, fields[0].type, expr.args[2], actual(expr.args[2]))
            if message is not None:
                raise BootstrapError(message, expr.args[2].token)
            return Type("pointer", "", Type("c", "LmxCallback"))
        if name in ("length", "parent"):
            self.positional(expr, 1, f"{name} takes one Structure reference")
            typ = actual(expr.args[1]).type
            if typ is not None and not structure_reference(typ):
                raise BootstrapError(f"{name} takes a Structure reference or an Array value", expr.token)
            if name == "length":
                return SIZE
            if "KernelLmx" not in self.b.program.c_layouts:
                raise BootstrapError("parent in this bootstrap ABI needs an explicit KernelLmx layout", expr.token)
            return STRUCTURE_REFERENCE
        if name == "sys\\bindNatives":
            # the loader of the program: it binds the native entries of the methods a lowered program refers to in the tables of an arena; the bootstrap
            # refers to none (its typed references are the descriptors of its own runtime), so the receiver reads its arena and does nothing
            self.positional(expr, 1, "sys\\bindNatives takes the arena whose tables it binds")
            actual(expr.args[1])
            return VOID
        if name == "sys\\changeParent":
            self.positional(expr, 2, "sys\\changeParent takes a Structure reference and its new parent or 0")
            subject, parent = actual(expr.args[1]).type, actual(expr.args[2]).type
            if subject is not None and not structure_reference(subject):
                raise BootstrapError("sys\\changeParent changes the parent of a Structure reference", expr.args[1].token)
            if parent is not None and not structure_reference(parent):
                # the new parent takes the admission of an assignment to a Structure reference (semantics 8.1: address zero
                # is null through the same mechanism); no spelling of 0 is compared
                refusal = self.admits(STRUCTURE_REFERENCE, actual(expr.args[2]))
                if refusal is not None:
                    raise BootstrapError("the new parent is a Structure reference or a pointer value: " + refusal,
                                         expr.args[2].token)
            return VOID
        if name in C_ATOMIC:
            returned = self.atomic_type(expr, env)
        elif name in C_ATOMIC_ADAPTER:
            self.positional(expr, C_ATOMIC_ADAPTER[name], f"c.{name} takes {C_ATOMIC_ADAPTER[name]} positional arguments")
            returned = VOID
        elif name in C_RETURNS:
            returned = C_RETURNS[name]
        else:
            raise BootstrapError(f"C function c.{name} needs an explicit bootstrap ABI description", expr.token)
        for node in expr.args[1:]:
            value = actual(node)
            if (value.type is not None and value.type.kind != "array"
                    and (pointer_signature(value.type) is not None or value.scope is not None and value.scope.is_method)):
                raise BootstrapError("LMX method references need an explicit C callback bridge", node.token)
        return returned

    def atomic_type(self, expr: Expr, env) -> Type:
        name = bare(expr.args[0]).value[2:]
        self.positional(expr, C_ATOMIC[name], f"c.{name} takes {C_ATOMIC[name]} positional arguments")
        result = analyse(env, expr.args[1])
        if result.refusal is not None:
            raise result.refusal
        address = result.type
        target = None if address is None else address.target
        if (address is None or address.kind != "pointer" or not isinstance(target, Type)
                or target.kind not in ("scalar", "pointer")
                or target.kind == "scalar" and target.name in ("float", "double", "ldouble")):
            raise BootstrapError("atomic C operations need a typed integer or pointer place", expr.args[1].token)
        return VOID if name == "__atomic_store_n" else target

    def foreign_zero_type(self, expr: Expr) -> Type:
        if len(expr.args) != 2 or expr.args[1].kind != "name":
            raise BootstrapError("sys\\c\\zero takes one named foreign C TYPE", expr.token)
        typ = parse_type([expr.args[1].token], self.scope, self.b.program)
        if (typ.kind != "c" or typ.name not in FOREIGN_TYPES and typ.name not in self.b.program.c_layouts
                or typ.name in CALLBACK_TYPES):
            raise BootstrapError("sys\\c\\zero needs an admitted foreign object TYPE", expr.args[1].token)
        return typ


class Body:
    def __init__(self, backend: Backend, scope: Scope):
        self.b = backend
        self.scope = scope
        self.locals: dict[str, Value] = {}
        self.local_declarations = []
        self.addressed_locals = set()
        self.lines: list[str] = []
        self.indent = 0
        self.loop_depth = 0
        self.frames: dict = {}               # owner -> (the C pointer of its frame, whether it is never null)
        self.named: set = set()              # the owners whose pointers the code read
        self.demanded_fields: set[Field] = set()
        self.called_methods: set[Scope] = set()
        self.referenced_owners: set[Scope] = set()
        self.write_only_field = False
        self.lexical_at = 0
        self.receivers: dict | None = None   # inside an actual: the receiving places by name
        self.rooted: dict = {}               # destination roots bound to a receiving place

    def analysed(self, expr: Expr) -> Result:
        """The stored analysis of the node; its refusal is raised."""
        result = self.b.program.result(expr)
        if result.refusal is not None:
            raise result.refusal
        return result

    def begin_lexicals(self):
        """A body holds the frame of each lexical owner: the running one, else a reserve of its own that callees do not
        see. end_lexicals sets up, at the body's start, the owners the code named."""
        for owner in self.b.chain(self.scope.parent):
            self.frames[owner] = (f"lexical_{self.b.name(owner)}", True)
        self.lexical_at = len(self.lines)

    def finish_locals(self):
        # Decide after emitting the body: an address may occur after the declaration.
        declarations = {}
        replacements = {}
        for field, name, typ, initializer, marker, token in self.local_declarations:
            if not self.b.frame_proof or id(field) in self.addressed_locals:
                pointer = name + "_place"
                declaration = (f"{typ} *{pointer} = ({typ} *)lm_backing(e, "
                               f"sizeof({typ}), LM_ALIGN({typ}), NULL);")
                if initializer is not None:
                    declaration += f" *{pointer} = {initializer};"
                replacement = f"(*{pointer})"
            else:
                declaration = f"{typ} {name}" + (f" = {initializer}" if initializer is not None else "") + ";"
                replacement = name
            declarations[marker] = declaration
            replacements[token] = replacement
        pattern = re.compile(r"__lm_(?:declaration|local)_\d+__")
        def replace(match):
            return declarations.get(match.group(), replacements.get(match.group(), match.group()))
        # A declaration may contain a reference to an earlier local.
        self.lines = [pattern.sub(replace, pattern.sub(replace, line)) for line in self.lines]

    def end_lexicals(self):
        setup = Body(self.b, self.scope)
        setup.indent = 1
        for owner in reversed(self.b.chain(self.scope.parent)):
            if owner not in self.named:
                continue
            name = self.b.name(owner)
            setup.line(f"LmActivation *lexical_{name} = {self.b.cell(owner)};")
        self.lines[self.lexical_at:self.lexical_at] = setup.lines

    def frame(self, owner: Scope) -> str:
        """The DATA frame of `owner` as this code sees it: its own pointer, else the owner's running frame, if any."""
        held = self.frames.get(owner)
        if held is None:
            return self.b.cell(owner)
        self.named.add(owner)
        return held[0]

    def data(self, owner: Scope) -> str:
        """The frame in which a name of `owner` is read or written; code that has none fails."""
        held = self.frames.get(owner)
        if held is not None and held[1]:
            self.named.add(owner)
        return f"((Frame_{self.b.name(owner)} *)lm_data(e, (LmActivation *){self.frame(owner)}))"

    def fill_call(self, field: Field, frame: str) -> str:
        """The fill of the default of `field` in `frame`, with the frames of its owner's chain that this code sees."""
        arguments = ["e", frame, *(f"(LmActivation *){self.frame(owner)}" for owner in self.b.chain(field.scope)[1:])]
        return f"fill_{self.b.name(field.scope)}_{self.b.field_name(field)}({', '.join(arguments)})"

    def instance_call(self, model: Scope, parent: str) -> str:
        arguments = ["e", parent, *(f"(LmActivation *){self.frame(owner)}" for owner in self.b.chain(model))]
        return f"instance_{self.b.name(model)}({', '.join(arguments)})"

    def outer_frames(self) -> str:
        """The lexical frames of this code, outermost first, for the default that a callee's place fills."""
        scope = self.scope.parent if self.scope.is_method else self.scope
        owners = list(reversed(self.b.chain(scope)))
        if not owners:
            return "NULL, 0u"
        frames = ", ".join(f"(LmActivation *){self.frame(owner)}" for owner in owners)
        return f"(LmActivation *const[]){{{frames}}}, {len(owners)}u"

    def line(self, text: str):
        self.lines.append("    " * self.indent + text)

    def temp(self, typ: Type, code: str) -> str:
        self.b.sequence += 1
        name = f"v_{self.b.sequence}"
        self.line(f"{self.b.ctype(typ)} {name} = {code};")
        return name

    def saved(self, value: Value) -> Value:
        if value.type.kind == "void":
            word = "a void place has no value" if value.place else "a procedure has no value"
            raise BootstrapError(word, self.scope.node.tokens[0])
        return Value(self.temp(value.type, value.code), value.type, scope=value.scope)

    def field(self, field: Field, *, graph=False) -> Value:
        if graph:
            place = self.b.graph_place(field)
            return Value(f"*{place}", field.type, place, field)
        self.referenced_owners.add(field.scope)
        if not self.write_only_field:
            self.demanded_fields.add(field)
        frame, fname = self.data(field.scope), self.b.field_name(field)
        code = f"{frame}->{fname}"
        if self.b.defaulted(field):
            # a default not yet filled is filled where the field is read
            code = f"(*({frame}->ready_{fname} ? &{frame}->{fname} : {self.fill_call(field, frame)}))"
        return Value(code, field.type, f"&{frame}->{fname}", field, ready=f"{frame}->ready_{fname}")

    def resolve_value(self, expr: Expr) -> Value:
        if expr.kind == "lexical":
            owner = self.scope.parent if self.scope.is_method else self.scope
            return Value(self.b.scope_ref(owner), Type("record", owner.name, owner), scope=owner)
        if id(expr) in self.rooted:
            return self.rooted[id(expr)]
        if expr.value in self.locals:
            value = self.locals[expr.value]
            if value.field is not None and expr.token is not None:
                self.b.program.record_resolution(expr.token, str(expr.value), value.field)
            return self.locals[expr.value]
        target = self.b.lookup(self.scope, expr.value, expr.token)
        if isinstance(target, Field):
            return self.field(target)
        return Value(self.b.scope_ref(target), Type("record", target.name, target), scope=target)

    def expression(self, expr: Expr, expected: Type | None = None) -> Value:
        analysis = self.analysed(expr)
        if expected is not None and expected.kind == "scalar" and literal_value(expr) and not self.b.literal_admitted(expected, expr):
            raise BootstrapError(f"inexact literal {self.b.literal_expr(expr)} is not a value of {self.b.type_name(expected)}",
                                 expr.token)
        if expr.kind == "number":
            return Value(self.b.literal_expr(expr), analysis.type)
        if expr.kind == "string":
            element = Type("scalar", "wchar_t") if expr.value.startswith("L") else CHAR
            if expected is not None and expected.kind == "pointer":
                return Value(expr.value, Type("pointer", "", element))
            return self.make_array(expected if expected is not None and expected.kind == "array" else self.string_type(expr), expr, "NULL")
        if expr.kind == "char":
            return Value(expr.value, analysis.type)
        if expr.kind in ("name", "lexical"):
            if expr.value.startswith("c."):
                name = expr.value[2:]
                if name.startswith("lmx_callback_"):
                    self.b.uses_callbacks = True
                if name in self.b.program.c_tls:
                    place = f"LMX_TLS_PLACE({name})"
                    return Value(place, analysis.type, "&" + place)
                return Value(name, analysis.type)
            return self.resolve_value(expr)
        if expr.kind == "group":
            return self.expression(expr.args[0], expected)
        if expr.kind == "array":
            if expected is None or expected.kind != "array":
                raise BootstrapError("an Array literal needs a declared Array TYPE", expr.token)
            return self.make_array(expected, expr, "NULL")
        if expr.kind == "cast":
            value = self.saved(self.expression(expr.args[0]))
            return Value(f"(({self.b.ctype(analysis.type)})({value.code}))", analysis.type)
        if expr.kind == "unary":
            value = self.expression(expr.args[0])
            if expr.value == "@":
                if value.scope is not None:
                    return Value(value.code, Type("pointer", "", value.type), scope=value.scope)
                if value.type.kind in ("record", "array"):
                    return Value(value.code, Type("pointer", "", value.type))
                origin = value.field or value.address_origin
                place = bare(expr.args[0])
                if origin is not None:
                    self.b.mark_escape(origin.scope, expr.token, "address of " + origin.name)
                    if origin.scope.is_method:
                        self.addressed_locals.add(id(origin))
                        self.b.addressed_code_locals[id(origin)] = {"owner": "\\".join(origin.scope.path),
                                                                   "name": origin.name,
                                                                   "source": expr.token.source if expr.token else None,
                                                                   "line": expr.token.line if expr.token else None}
                elif value.address_owners:
                    for owner in value.address_owners:
                        self.b.mark_escape(owner, expr.token, "address of typed receiving place")
                elif (place.kind == "index" or place.kind == "postfix" and place.value == "@"
                      or place.kind == "unary" and place.value == "\\"
                      or place.kind == "name" and place.value.startswith("c.")
                      or place.kind == "path" and self.analysed(place.args[0]).type.kind in ("pointer", "record", "array")):
                    # The place is in an existing record, array, pointer target, or native object.
                    pass
                else:
                    scope = self.scope.parent if self.scope.is_method else self.scope
                    for owner in self.b.chain(scope):
                        self.b.mark_escape(owner, expr.token, "unproved place in lexical chain")
                    for local in self.locals.values():
                        if local.field is not None and local.field.scope.is_method:
                            self.addressed_locals.add(id(local.field))
                            self.b.addressed_code_locals[id(local.field)] = {"owner": "\\".join(local.field.scope.path),
                                                                            "name": local.field.name,
                                                                            "source": expr.token.source if expr.token else None,
                                                                            "line": expr.token.line if expr.token else None}
                # A lazy own initializer must establish the selected place first.
                if value.ready is not None and value.field.init is not None:
                    self.line(f"(void)({value.code});")
                return Value(value.place, Type("pointer", "", value.type))
            if expr.value == "\\":
                if value.type.target.kind in ("record", "array"):
                    return Value(value.code, value.type.target, value.code)
                value = self.saved(value)
                return Value(f"*({value.code})", value.type.target, value.code)
            if expr.value in ("++", "--"):
                return self.increment(value, expr.value, False, expr.token)
            return Value(f"({expr.value}({value.code}))", analysis.type)
        if expr.kind == "postfix":
            if expr.value == "@":
                value = self.expression(expr.args[0])
                if value.type.target.kind in ("record", "array"):
                    return Value(value.code, value.type.target, value.code)
                value = self.saved(value)
                return Value(f"*({value.code})", value.type.target, value.code)
            return self.increment(self.expression(expr.args[0]), expr.value, True, expr.token)
        if expr.kind == "path":
            path = expr_path(expr)
            if path and path.startswith("c."):
                return Value(path[2:], analysis.type)
            base = self.expression(expr.args[0])
            if expr.token and expr.token.text == "\\":
                field = self.b.c_field(base.type, str(expr.value), expr.token)
                if field is not None:
                    if base.type.kind == "pointer":
                        base = self.saved(base)
                        access = f"({base.code})->{field.name}"
                        return Value(access, field.type, f"&({access})")
                    access = f"({base.code}).{field.name}"
                    return Value(access, field.type, f"&({access})" if base.place else None,
                                 address_origin=base.field or base.address_origin,
                                 address_owners=base.address_owners)
            if base.scope is not None:
                target = _member(base.scope, expr.value)
                if isinstance(target, Scope):
                    return Value(self.b.scope_ref(target), Type("record", target.name, target), scope=target)
                if (isinstance(target, Field) and target.scope not in self.b.record_models
                        and self.b.static_pointer_target(target) is not None):
                    return Value(self.b.scope_ref(self.b.static_pointer_target(target)), target.type)
                return self.field(target, graph=True)
            owner = member_owner(base.type)
            field = owner.fields[expr.value]
            owner_layout = self.b.program.owner_layouts.get(id(owner))
            if owner in self.b.record_models and owner_layout is not None and owner_layout.contains_qualified:
                raise BootstrapError('qualified TYPE head in an instance layout is not supported', expr.token)
            base = self.saved(base)
            container, slot = f"({base.code})", field.index
            place = field.physical_place
            if place is not None:
                if place.owner is not owner:
                    raise BootstrapError("record member physical owner does not match TYPE", expr.token)
                slot = place.field_slot
                if place.container_slot is not None:
                    container = f"((Lmx *)({base.code})->storage[{place.container_slot}])"
            if field.type.kind in ("record", "array"):
                return Value(f"((Lmx *){container}->storage[{slot}])", field.type)
            if (field.type.kind == "pointer" and owner not in self.b.record_models
                    and self.b.static_pointer_target(field) is not None):
                return Value(self.b.scope_ref(self.b.static_pointer_target(field)), field.type)
            pointer = f"(({self.b.ctype(field.type)} *){container}->storage[{slot}])"
            return Value(f"*{pointer}", field.type, pointer)
        if expr.kind == "index":
            return self.index(expr)
        if expr.kind == "call":
            return self.call(expr, expected)
        if expr.kind == "binary":
            operator = expr.value
            if operator in ASSIGNMENTS:
                if self.receivers is not None:
                    root = destination_root(expr.args[0])
                    if bare(expr.args[0]) is root:
                        return self.received_assignment(expr)
                    self.rooted[id(root)] = self.received(self.receivers[root.value])
                previous_write_only = self.write_only_field
                self.write_only_field = operator == ":=" and bare(expr.args[0]).kind == "name"
                try:
                    left = self.expression(expr.args[0])
                finally:
                    self.write_only_field = previous_write_only
                if left.field is not None and left.type.kind == "array":
                    self.demanded_fields.add(left.field)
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
            if operator in LOGICAL:
                variable = self.temp(INT, f"!!({left.code})")
                self.line(f"if ({'!' if operator == '||' else ''}{variable}) {{")
                self.indent += 1
                right = self.expression(expr.args[1])
                self.line(f"{variable} = !!({right.code});")
                self.indent -= 1
                self.line("}")
                return Value(variable, INT)
            right = self.saved(self.expression(expr.args[1]))
            if operator in COMPARISONS:
                # Actuals have already been evaluated once in source order.
                # A numeric address remains an address after materialization:
                # its temporary is not a C null-pointer constant, even for 0.
                if left.type.kind == "pointer" and right.type.kind == "scalar":
                    right = Value(self.b.convert(left.type, right, expr.token), left.type)
                elif right.type.kind == "pointer" and left.type.kind == "scalar":
                    left = Value(self.b.convert(right.type, left, expr.token), right.type)
            return Value(f"({left.code} {'==' if operator == '=' else operator} {right.code})", analysis.type)
        if expr.kind == "conditional":
            condition = self.saved(self.expression(expr.args[0]))
            typ = analysis.type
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
        message = condition_refusal(value.type)
        if message is not None:
            raise BootstrapError(message, token)

    def increment(self, value, operator, postfix, token):
        old = self.saved(value)
        self.store(value, Value(f"({old.code} {'+' if operator == '++' else '-'} 1)", value.type), token)
        return old if postfix else Value(f"*({value.place})", value.type)

    def store(self, left: Value, right: Value, token: Token):
        if left.type.kind == "pointer" and isinstance(left.type.target, Type) and left.type.target.kind == "array" and right.type.kind == "array":
            self.b.compatible(left.type.target, right, token)
            self.line(f"lm_array_copy({left.code}, {right.code}, sizeof({self.b.ctype(left.type.target.target)}));")
            return
        code = self.b.convert(left.type, right, token)
        if left.type.kind == "array":
            self.line(f"lm_array_copy({left.code}, {code}, sizeof({self.b.ctype(left.type.target)}));")
        else:
            self.line(f"*({left.place}) = {code};")
        if left.ready is not None:
            self.line(f"{left.ready} = 1;")
            if left.field is not None and self.b.defaulted(left.field):
                frame = left.ready.rsplit("->ready_", 1)[0]
                self.line(f"{frame}->pending_{self.b.field_name(left.field)} = NULL;")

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

    def index_value(self, expr: Expr) -> Value:
        """One index: the common expression analysis first, then the ordinary conversion to size_t."""
        value = self.expression(expr)
        return Value(self.temp(SIZE, self.b.convert(SIZE, value, expr.token)), SIZE)

    def index(self, expr: Expr) -> Value:
        coordinates = []
        root = expr
        while root.kind == "index":
            coordinates.append(root.args[1])
            root = root.args[0]
        coordinates.reverse()
        root_type = self.analysed(root).type
        array_type = root_type.target if root_type.kind == "pointer" and isinstance(root_type.target, Type) and root_type.target.kind == "array" else root_type
        if array_type.kind == "array":
            base = self.saved(self.expression(root))
            indices = [self.index_value(item) for item in coordinates]
            if len(indices) == 1:
                flat = indices[0].code
            else:
                flat = indices[0].code
                for axis, index in enumerate(indices[1:], 1):
                    extent = array_type.extent[axis]
                    dimension = str(extent) if extent is not None else f"lm_array_dimension(e, {base.code}, {axis})"
                    flat = f"(({flat}) * ({dimension}) + ({index.code}))"
            typ = array_type.target
            pointer = f"&(({self.b.ctype(typ)} *){base.code}->storage)[{flat}]"
        else:
            base = self.saved(self.expression(expr.args[0]))
            index = self.index_value(expr.args[1])
            typ = base.type.target
            pointer = f"&({base.code})[{index.code}]"
        return Value(f"*({pointer})", typ, pointer)

    def call(self, expr: Expr, expected: Type | None) -> Value:
        analysis = self.analysed(expr)
        if analysis.callee is None:
            raise BootstrapError("call target requires a named method signature", expr.token)
        if analysis.callee.kind == "operator":
            return Value(self.b.measured(analysis.callee.name, analysis.measure), SIZE)
        if analysis.callee.kind == "door":
            return self.door(expr, analysis)
        return self.invoke(expr, analysis)

    def door(self, expr: Expr, analysis: Result) -> Value:
        name = analysis.callee.name
        if name == "sys\\c\\zero":
            return Value(f"({self.b.ctype(analysis.type)}){{0}}", analysis.type)
        if name == "sys\\c\\callback":
            target = self.saved(self.expression(expr.args[1]))
            signature = pointer_signature(target.type)
            parameter = list(signature.fields.values())[0].type
            argument = self.saved(self.expression(expr.args[2], parameter))
            payload = self.b.convert(parameter, argument, expr.args[2].token)
            if signature not in self.b.callback_signatures:
                self.b.callback_signatures.append(signature)
            self.b.uses_callbacks = True
            return Value(f"lm_callback_create(e, {self.b.entry_of(target.code)}, (void *)({payload}), "
                         f"invoke_callback_{self.b.name(signature)})", analysis.type)
        if name == "length":
            value = self.saved(self.expression(expr.args[1]))
            return Value(f"{value.code}->length", SIZE)
        if name == "parent":
            value = self.saved(self.expression(expr.args[1]))
            code = f"{value.code}->parent"
            return Value(code if lmx_reference(value.type) else f"((KernelLmx *){code})", STRUCTURE_REFERENCE)
        if name == "sys\\bindNatives":
            arena = self.saved(self.expression(expr.args[1]))
            return Value(f"((void)({arena.code}))", VOID)
        if name == "sys\\changeParent":
            subject = self.saved(self.expression(expr.args[1]))
            parent = self.saved(self.expression(expr.args[2]))
            cast = "(KernelLmx *)" if lmx_reference(subject.type) else "(Lmx *)"
            return Value(f"((void)({subject.code}->parent = {cast}(uintptr_t)({parent.code})))", VOID)
        if name.startswith("lmx_callback_"):
            self.b.uses_callbacks = True
        if name in C_ATOMIC_ADAPTER:
            self.b.uses_atomic_adapter = True
        arguments = []
        for actual in expr.args[1:]:
            hint = Type("pointer", "", Type("scalar", "wchar_t") if actual.kind == "string" and actual.value.startswith("L") else CHAR) if actual.kind == "string" else None
            value = self.saved(self.expression(actual, hint))
            if value.type.kind == "array":
                arguments.append(f"(({self.b.ctype(value.type.target)} *){value.code}->storage)")
            else:
                arguments.append(value.code)
        return Value(f"{name}({', '.join(arguments)})", analysis.type)

    def invoke(self, expr: Expr, analysis: Result) -> Value:
        """A call of a method, or of a typed reference whose method is chosen at run time."""
        callee = analysis.callee
        method = callee.scope if callee.kind == "method" else None
        if method is not None:
            self.called_methods.add(method)
        else:
            scope = self.scope.parent if self.scope.is_method else self.scope
            self.referenced_owners.update(self.b.chain(scope)[1:])
        dynamic_target = None
        if method is None:
            target_value = self.expression(bare(expr.args[0]))
            dynamic_target = self.temp(target_value.type, target_value.code)
        fields = callee.places()
        result_type = callee.result()

        # DATA places exist before actuals are demanded. Every actual is evaluated first, in written order, and only then
        # do the places take them (kernel-implementation.en.md#retained-data-frame; the grouper evaluates the group of
        # arguments before it hands it over): a later actual may call the same method, whose places are these.
        # The C argument list below contains no side effects and no second fill.
        result = None if result_type.kind == "void" else self.temp(result_type, f"({self.b.ctype(result_type)})0")
        self.line("{")
        self.indent += 1
        at = (len(self.lines), self.indent)
        restore = None
        if method is not None:
            owner = method.parent
            owner_name, cell = self.b.name(owner), self.b.cell(owner)
            self.line(f"Storage_{self.b.name(method)} call_storage;")
            self.line(f"LmPrepared *call_state = prepare_{self.b.name(method)}(e, &call_storage, {self.outer_frames()});")
            self.line("LmActivation *saved = call_state->saved;")
            self.line(f"Frame_{owner_name} *local = (Frame_{owner_name} *)call_state->frame;")
            receivers = {field.name: Receiver(field.type, field=field, frame="local", at=at) for field in fields}
        else:
            # Find the typed entry once and prepare its unpublished frame.
            shape = self.b.shapes.index((tuple(field.type for field in fields), result_type))
            self.b.sequence += 1
            call = f"call_entry_{self.b.sequence}"
            self.line(f"const LmShape_{shape} *{call} = (const LmShape_{shape} *){self.b.entry_of(dynamic_target)};")
            self.line("LmCallMark call_mark;")
            self.line(f"void *call_storage = lm_call_push(e, {call}->storage_size, {call}->storage_align, &call_mark);")
            self.line(f"LmPrepared *call_state = {call}->open(e, call_storage, {self.outer_frames()});")
            self.line("LmActivation *saved = call_state->saved;")
            self.line("LmActivation *local = call_state->frame;")
            receivers = {field.name: Receiver(field.type, call=call,
                                              frame="local", position=position, count=len(fields), at=at,
                                              owners=self.b.shape_owners[self.b.shapes[shape]])
                         for position, field in enumerate(fields)}
        for index, value_expr, token in analysis.actuals:
            # an assignment inside the actual writes the receiving places
            outer, self.receivers = self.receivers, receivers
            if index is None:
                # an assignment that is no named supply: it writes its place and supplies nothing
                self.line(f"(void)({self.expression(value_expr).code});")
                self.receivers = outer
                continue
            formal_type = fields[index].type
            reference_array = array_reference_actual(formal_type, value_expr, self.analysed(value_expr))
            hint = formal_type.target if reference_array else formal_type
            value = self.expression(value_expr, hint)
            if reference_array:
                # The address has the source Array TYPE and carries its descriptor without a copy.
                addressed = Value(value.code, Type("pointer", "", value.type))
                code = self.b.convert(formal_type, addressed, token)
            else:
                code = self.b.convert(formal_type, value, token)
            self.receivers = outer
            self.supply(receivers[fields[index].name], self.temp(fields[index].type, code), token)
        arguments = ["e"]
        for field in fields:
            arguments.extend(self.actual_argument(receivers[field.name]))
        complete = all(receivers[field.name].supplied is not None for field in fields)
        if complete:
            arguments = [arguments[0], *arguments[2::2]]
        arguments.append("call_state")
        invocation = ((f"{call}->complete" if complete else f"{call}->entry") if method is None else
                      (f"invoke_complete_{self.b.name(method)}" if complete else f"invoke_{self.b.name(method)}")) + f"({', '.join(arguments)})"
        self.line((f"{result} = " if result is not None else "") + invocation + ";")
        if method is None:
            self.line("lm_call_pop(e, &call_mark);")
        self.indent -= 1
        self.line("}")
        return Value(result if result is not None else "((void)0)", result_type)

    def received(self, receiver: Receiver) -> Value:
        """The receiving place as an lvalue in the call's own variable, which first takes the value the place holds:
        the actual that supplies it, else what it holds, its initial value obtained."""
        if receiver.field is None and receiver.call is None:
            # no method can hold this reference, so nothing receives; the value is still computed
            return Value(self.temp(receiver.type, f"({self.b.ctype(receiver.type)})0"), receiver.type)
        self.hold(receiver)
        self.line(f"if (!{receiver.flag}) {{")
        self.indent += 1
        if receiver.supplied is not None:
            current = receiver.supplied
        elif receiver.field is not None:
            field = receiver.field
            frame = receiver.frame or f"((Frame_{self.b.name(field.scope)} *){self.b.cell(field.scope)})"
            if receiver.frame is not None:
                name = self.b.field_name(field)
                owner = self.b.name(field.scope)
                self.line(f"Frame_{owner} *receive_source = saved ? (Frame_{owner} *)lm_data(e, saved) : NULL;")
                self.line(f"if (receive_source && receive_source->ready_{name}) {{")
                self.indent += 1
                self.line(f"{frame}->{name} = receive_source->{name};")
                self.line(f"{frame}->ready_{name} = 1;")
                self.indent -= 1
                if self.b.defaulted(field):
                    self.line("} else if (receive_source) {")
                    self.indent += 1
                    self.line(f"if (!receive_source->pending_{name}) receive_source->pending_{name} = &receive_source->fact_{name};")
                    self.line(f"{frame}->pending_{name} = receive_source->pending_{name};")
                    self.line(f"{frame}->ready_{name} = 0;")
                    self.indent -= 1
                self.line("}")
            self.obtain(field, frame)
            current = f"{frame}->{self.b.field_name(field)}"
        else:
            self.b.sequence += 1
            flags = f"receive_flags_{self.b.sequence}"
            values = ", ".join("0" if i == receiver.position else "1" for i in range(receiver.count))
            self.line(f"const unsigned char {flags}[] = {{ {values} }};")
            self.line(f"{receiver.call}->inherit(e, {receiver.frame}, saved, {flags});")
            current = f"*{receiver.call}->place_{receiver.position}(e, {receiver.frame}, {self.outer_frames()}, 1)"
        self.line(f"{receiver.pending} = {current};")
        self.line(f"{receiver.flag} = 1;")
        self.publish_received(receiver)
        self.indent -= 1
        self.line("}")
        if receiver.own is not None:
            # a write into the elements goes into a copy of the call's own, never into another Array
            self.line(f"if (!{receiver.own}) {{")
            self.indent += 1
            parent = self.b.scope_ref(receiver.field.scope) if receiver.field is not None else "NULL"
            copy = self.array_from_value(receiver.type, Value(receiver.pending, receiver.type), parent, receiver.token)
            self.line(f"{receiver.pending} = {copy.code};")
            self.line(f"{receiver.own} = 1;")
            self.publish_received(receiver)
            self.indent -= 1
            self.line("}")
        if receiver.frame is not None and receiver.field is not None:
            name = self.b.field_name(receiver.field)
            place = f"&{receiver.frame}->{name}"
            return Value(f"{receiver.frame}->{name}", receiver.type, place, address_origin=receiver.field)
        if receiver.frame is not None and receiver.call is not None:
            place = f"{receiver.call}->place_{receiver.position}(e, {receiver.frame}, {self.outer_frames()}, 0)"
            return Value(f"(*{place})", receiver.type, place, address_owners=receiver.owners)
        return Value(receiver.pending, receiver.type, f"&{receiver.pending}")

    def publish_received(self, receiver: Receiver):
        """Store a receiving value in the prepared place, never a temporary alias."""
        if receiver.frame is not None and receiver.field is not None:
            name = self.b.field_name(receiver.field)
            self.line(f"{receiver.frame}->{name} = {receiver.pending};")
            self.line(f"{receiver.frame}->ready_{name} = 1;")
            if self.b.defaulted(receiver.field):
                self.line(f"{receiver.frame}->pending_{name} = NULL;")
        elif receiver.frame is not None and receiver.call is not None:
            self.line(f"*{receiver.call}->place_{receiver.position}(e, {receiver.frame}, {self.outer_frames()}, 0) = {receiver.pending};")
            self.line(f"{receiver.call}->mark_{receiver.position}({receiver.frame});")

    def hold(self, receiver: Receiver):
        """Declare, where the call opens its block, the variables that hold a place of the call until it binds."""
        if receiver.pending is not None:
            return
        self.b.sequence += 1
        receiver.pending, receiver.flag = f"place_{self.b.sequence}", f"placed_{self.b.sequence}"
        declared = [f"{self.b.ctype(receiver.type)} {receiver.pending} = {{0}};", f"unsigned char {receiver.flag} = 0;"]
        if receiver.type.kind == "array":
            receiver.own = f"copied_{self.b.sequence}"
            declared.append(f"unsigned char {receiver.own} = 0;")
        line, indent = receiver.at
        self.lines[line:line] = ["    " * indent + text for text in declared]

    def obtain(self, field: Field, frame: str):
        """A computed or constructed field obtains its initial value before it is read as a receiving place."""
        if self.b.defaulted(field):
            self.line(f"if (!{frame}->ready_{self.b.field_name(field)}) (void){self.fill_call(field, frame)};")

    def deliver(self, receiver: Receiver, value: Value, token: Token):
        """An assignment inside an actual writes the receiving place, which the call takes when it binds."""
        if receiver.field is None and receiver.call is None:
            return
        self.hold(receiver)
        receiver.token = token
        self.line(f"{receiver.pending} = {value.code};")
        self.line(f"{receiver.flag} = 1;")
        self.publish_received(receiver)
        if receiver.own is not None:
            self.line(f"{receiver.own} = 0;")

    def supply(self, receiver: Receiver, value: str, token: Token):
        """The value of an actual that supplies a place: it waits until every actual is evaluated."""
        if receiver.field is None and receiver.call is None:
            return
        if receiver.pending is not None:
            self.deliver(receiver, Value(value, receiver.type), token)
        receiver.supplied, receiver.token = value, token

    def actual_argument(self, receiver: Receiver) -> tuple[str, str]:
        """Pass evaluated temporaries to the entry, which binds each supplied place once in declaration order."""
        value = receiver.pending
        if receiver.frame is not None and receiver.field is not None:
            value = f"{receiver.frame}->{self.b.field_name(receiver.field)}"
        elif receiver.frame is not None and receiver.call is not None:
            value = f"*{receiver.call}->place_{receiver.position}(e, {receiver.frame}, {self.outer_frames()}, 0)"
        if receiver.supplied is not None:
            supplied = receiver.supplied
            if receiver.pending is not None:
                supplied = f"({receiver.flag} ? {value} : {supplied})"
            return "1", supplied
        if receiver.pending is not None:
            return receiver.flag, value
        return "0", f"({self.b.ctype(receiver.type)})0"

    def received_assignment(self, expr: Expr) -> Value:
        """An assignment inside an actual writes the receiving call's place (semantics 6.1.3); the expression takes the
        value it stored."""
        root = destination_root(expr.args[0])
        receiver = self.receivers[root.value]
        field_type = receiver.type
        old = self.saved(self.received(receiver)) if expr.value != ":=" else None
        hint = field_type.target if (field_type.kind == "pointer" and isinstance(field_type.target, Type)
                                     and field_type.target.kind == "array" and expr.args[1].kind == "array") else field_type
        right = self.saved(self.expression(expr.args[1], hint))
        if old is not None:
            right = Value(f"({old.code} {expr.value[:-1]} {right.code})", field_type)
        value = Value(self.temp(field_type, self.b.convert(field_type, right, expr.token)), field_type)
        self.deliver(receiver, value, expr.token)
        return value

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
                written = self.b.program.statement_expression(statement)
                result = self.b.method_result(self.scope)
                if written is None:
                    if result.kind != "void":
                        raise BootstrapError("a result is required by DATA", tokens[0])
                    self.line("return;")
                else:
                    if result.kind == "void":
                        raise BootstrapError("DATA declares no result", tokens[0])
                    value = self.expression(written, result)
                    returned = self.temp(result, self.b.convert(result, value, tokens[0]))
                    self.line(f"return {returned};")
            elif head in ("if", "while"):
                written = self.b.program.statement_expression(statement)
                if head == "while":
                    self.line("while (1) {")
                    self.indent += 1
                    condition = self.expression(written)
                    self.require_condition(condition, tokens[0])
                    self.line(f"if (!({condition.code})) break;")
                else:
                    condition = self.expression(written)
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
                steps = self.b.program.code_steps(statement)
                if not steps:
                    field = declaration(statement, self.scope, self.b.program, index)
                    steps = () if field is None else (("field", field, field.init),)
                if steps:
                    for kind, field, expression in steps:
                        if kind == "write":
                            value = self.expression(expression)
                            self.line(f"(void)({value.code});")
                            continue
                        name = "local_" + ident(field.name + ":" + str(statement.line))
                        if field.name in declarations:
                            raise BootstrapError(f"duplicate local {field.name!r}", tokens[0])
                        declarations.add(field.name)
                        if field.type.kind == "array":
                            value = self.make_array(field.type, field.init, "NULL")
                        elif field.type.kind == "record" and field.init is None:
                            raise BootstrapError("uninitialized CODE record local is outside the bootstrap subset", tokens[0])
                        elif field.init is not None:
                            value = self.expression(field.init, field.type)
                        else:
                            value = None
                        initializer = self.b.convert(field.type, value, tokens[0]) if value is not None else None
                        token = f"__lm_local_{id(field)}__"
                        marker = f"__lm_declaration_{id(field)}__"
                        self.local_declarations.append((field, name, self.b.ctype(field.type), initializer, marker, token))
                        self.line(marker)
                        self.locals[field.name] = Value(token, field.type, "&" + token, field)
                else:
                    if statement.children:
                        raise BootstrapError("nested executable receiver is outside the bootstrap subset", tokens[0])
                    value = self.expression(self.b.program.statement_expression(statement))
                    self.line(f"(void)({value.code});")
            index += 1
