"""Typing and admission of expression nodes: one analysis, whose result of each node the passes read.

The compiler's environment (compiler.Typing) analyses the whole program once and stores the results at the nodes
(Program.results); the flow check and the emission read them.  DATA completion runs before the DATA is complete, and TYPE
sizes are constants: they analyse in environments of their own.

`analyse(env, node)` gives every node one Result: its TYPE before any contextual conversion, whether it identifies a
place, the graph Structure it denotes, its static value, and its admission: the first refusal of its operands in
evaluation order, else its own.  Operators are read from one table of template sides (semantics 6.2.3): a VALUE side,
a PLACE side that identifies a destination, a CONDITION side whose VALUE is converted to a condition; every side is
analysed whatever its evaluation.  Contextual conversions follow the analysis (`converted`).  Nothing is emitted and no
program code runs; a static expression has the value of the target's arithmetic.

The environment of one analysis:
    name(node)             -> Result        a written name, by the pass's scopes and locals
    path(node, base)       -> Result        a member path; base() analyses the written left side on demand
    callee(node)           -> Callee | None a door of the translator written as the callee, if it is one
    door(node, name, env)  -> Result        a door call: its result TYPE and the admission of its actuals in env
    type_from(tokens)      -> Type | None   the common TYPE reader applied to written tokens; None: it reads no TYPE
    program                -> Program       the layout facts, for the operators
    admits(expected, r)    -> str | None    why the value of Result r cannot be supplied to TYPE `expected`
    abi                    -> NumericABI    the explicit target
    results                -> dict | None   where the results are kept by node: each node is analysed once
An unknown TYPE (None) is not judged: a pass that cannot type a node gets no refusal from it.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable

from arrays import extent_count, string_length
from ctables import C_CONSTANTS, CHAR, FOREIGN_MEMBERS, INT, SIZE, VOID
from layout import Undecided, literal_size, member_offset, size_align
from model import (Field, Program, Scope, Type, c_member_base, match_actuals, method_parameters, pointer_depth_message,
                   pointer_signature, unqualified)
from numeric import (NumericABI, StaticError, arithmetic_type, literal_type, static_binary, static_convert,
                     static_unary)
from syntax import (ASSIGNMENT_OPERATORS, BootstrapError, Expr, Token, bare, destination_root, expr_path,
                    is_destination, region_segments, written_actuals)

PTRDIFF = Type("scalar", "ptrdiff_t")
FLOATING = frozenset(("float", "double", "ldouble"))

# LMX writes equality as `=`; the logical operators give an int like the comparisons
COMPARISONS = frozenset(("=", "!=", "<", ">", "<=", ">="))
LOGICAL = frozenset(("&&", "||"))

# The roles of a template side (semantics 6.2.3: VALUE, PLACE, DATA or a retained expression).  CONDITION is not a mode
# of its own: it is a VALUE side whose value is converted to a condition after the analysis.
VALUE, PLACE, CONDITION = "VALUE", "PLACE", "CONDITION"

# why an expression has no static value; the text completes "a TYPE size ..."
NOT_STATIC = ("must be a static integer expression in the bootstrap set; a size that depends on a run-time value is "
              "outside it")
NOT_INTEGER = "is an integer expression"


@dataclass(frozen=True)
class Static:
    """The value of a static expression by the target's arithmetic, or why it has none (`reason`, arising at `token`).

    Only NOT_STATIC means that the expression is not static; any other reason keeps the TYPE the expression has.
    """
    type: Type | None = None
    value: int | None = None
    reason: str | None = None
    token: Token | None = None


@dataclass(frozen=True)
class Callee:
    """What the callee of a call denotes: a method, a typed reference by its signature, a door of the translator or an
    operator of the language."""
    kind: str                    # "method", "reference", "door" or "operator"
    scope: Scope | None = None   # the method, or the signature of a reference
    name: str = ""               # a door: sqrt (c.sqrt), length, sys\c\zero; an operator: sizeof, alignof, offsetof

    def places(self) -> list[Field]:
        """The receiving call's logical places, in argument order; a door has none."""
        if self.kind == "method":
            return method_parameters(self.scope)
        return list(self.scope.fields.values()) if self.kind == "reference" else []

    def result(self) -> Type:
        """The TYPE of the value a call of the method or reference gives: its declared result, unqualified."""
        declared = self.scope.parent.result if self.kind == "method" else self.scope.result
        return unqualified(declared) or VOID


@dataclass(frozen=True)
class Measure:
    """What sizeof, sys\\alignof or sys\\offsetof measures: a TYPE, a literal as written, or a field of a described
    C TYPE."""
    type: Type | None = None
    literal: str | None = None
    member: str | None = None


@dataclass(frozen=True)
class Result:
    """The analysis of one node."""
    type: Type | None = None               # before any contextual conversion; None: unknown to this pass
    place: bool = False                    # it identifies a destination
    scope: Scope | None = None             # the graph Structure it denotes
    refusal: BootstrapError | None = None  # why it is not admitted; the consumer raises it
    static: Static | None = None           # the value of a static expression
    callee: Callee | None = None           # a call: what it calls
    # a method or reference call: the one pairing (index or None, node, token); None when the pairing failed
    actuals: tuple | None = ()
    measure: Measure | None = None         # an operator: what it measures
    const: bool = False                    # the destination is a const place, which is not written


UNKNOWN = Result()


def refused(message: str, token: Token | None) -> Result:
    return Result(refusal=BootstrapError(message, token))


def place_of(type_: Type, place: bool = True, scope: Scope | None = None) -> Result:
    """The analysis of a node naming a place of TYPE `type_`: a const qualifier is the place's, not its value's."""
    return Result(unqualified(type_), place=place, scope=scope, const=type_.const)


def condition_refusal(type_: Type) -> str | None:
    """A condition is a scalar or a pointer: the conversion of a CONDITION side and of the if and while receivers."""
    if type_.kind not in ("scalar", "pointer"):
        return "bootstrap conditions require a scalar or pointer value"
    return None


def converted(env, expected: Type, node: Expr, result: Result) -> str | None:
    """Why the node's value cannot be supplied to a place of TYPE `expected`: the conversion after the analysis.

    A string literal supplied to a pointer is a pointer to its characters; an Array literal takes the Array TYPE of its
    place, and its elements are admitted one by one where the Array is built.
    """
    written = bare(node)
    if written.kind == "array":
        return None if expected.kind == "array" else "an Array literal needs a declared Array TYPE"
    if result.type is None:
        return None
    if written.kind == "string" and expected.kind == "pointer":
        result = replace(result, type=Type("pointer", "", result.type.target))
    return env.admits(expected, result)


def array_reference_actual(expected: Type, node: Expr, result: Result) -> bool:
    """An Array VALUE supplied to a pointer-to-Array formal denotes that same Array.

    A literal receives its Array TYPE from the formal; a ready VALUE keeps its actual TYPE. Already-typed pointers
    follow ordinary pointer admission and are never addressed again.
    """
    return (expected.kind == "pointer" and isinstance(expected.target, Type)
            and expected.target.kind == "array"
            and (bare(node).kind == "array" or result.type is not None and result.type.kind == "array"))


# --- static values --------------------------------------------------------------------------------------------------

def _evaluated(node: Expr, result: Type, compute: Callable) -> Static:
    try:
        value, _ = compute()
    except StaticError as error:
        return Static(result, reason=str(error), token=node.token)
    return Static(result, value)


def _not_static(*statics: Static) -> Static | None:
    return next((static for static in statics if static.reason == NOT_STATIC), None)


def _static_binary(abi: NumericABI, node: Expr, left: Static, right: Static) -> Static:
    failed = _not_static(left, right) or next((side for side in (left, right) if side.reason is not None), None)
    if failed is not None:
        return failed
    return _evaluated(node, arithmetic_type(node.value, left.type, right.type, abi),
                      lambda: static_binary(node.value, (left.value, left.type), (right.value, right.type), abi))


def _retaining(decisive: bool) -> Callable:
    """The static value of an operator that retains its right side: the right value is demanded only when the left one
    is not `decisive` (&& stops at a false left side, || at a true one)."""
    def evaluate(abi: NumericABI, node: Expr, left: Static, right: Static) -> Static:
        if _not_static(left, right) is not None:
            return _not_static(left, right)
        decided = left.reason is None and bool(left.value) == decisive
        needed = (left,) if decided else (left, right)
        failed = next((side for side in needed if side.reason is not None), None)
        return replace(failed, type=INT) if failed else Static(INT, int(bool(needed[-1].value)))
    return evaluate


def _static_unary(abi: NumericABI, node: Expr, inner: Static) -> Static:
    if inner.reason is not None:
        return inner
    return _evaluated(node, arithmetic_type(node.value, inner.type, None, abi),
                      lambda: static_unary(node.value, inner.value, inner.type, abi))


def _static_cast(abi: NumericABI, inner: Static, target: Type | None) -> Static | None:
    if inner.reason == NOT_STATIC or target is None or target.kind != "scalar" or target.name in FLOATING:
        return None
    if inner.reason is not None:
        return replace(inner, type=target)
    return Static(target, static_convert(inner.value, target, abi))


def _static_conditional(abi: NumericABI, node: Expr, condition: Static, yes: Static, no: Static) -> Static:
    if _not_static(condition, yes, no) is not None:
        return _not_static(condition, yes, no)
    if condition.reason is not None:
        return condition
    chosen = yes if condition.value else no
    if chosen.reason is not None:
        return chosen
    result = arithmetic_type("?:", yes.type, no.type, abi)
    if result.name in FLOATING:
        return Static(result, reason=NOT_INTEGER, token=node.token)
    return Static(result, static_convert(chosen.value, result, abi))


# --- operators ------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Operator:
    """One operator template: the role of each side, the admission of the operation, whether its result identifies the
    destination, and how its static value follows from the static values of its sides (None: never static)."""
    sides: tuple[str, ...]
    admit: Callable        # (env, operator, node, *results) -> (TYPE | None, message | None)
    place: bool = False
    static: Callable | None = None   # (abi, node, *statics) -> Static
    writes: bool = False             # it writes its PLACE side


def _known(*results: Result) -> bool:
    return all(result.type is not None for result in results)


def _arithmetic(env, operator, node, left, right):
    if not _known(left, right):
        return None, None
    if left.type.kind != "scalar" or right.type.kind != "scalar":
        return None, "operator has unsupported operand requirements"
    try:
        return arithmetic_type(operator, left.type, right.type, env.abi), None
    except BootstrapError as error:
        return None, error.message


def _additive(env, operator, node, left, right):
    if not _known(left, right) or left.type.kind != "pointer":
        return _arithmetic(env, operator, node, left, right)
    if right.type.kind == "scalar" and right.type.name not in FLOATING:
        return left.type, None
    if right.type.kind == "pointer" and operator == "-":
        return PTRDIFF, None
    return None, "pointer arithmetic requires an integer offset or a pointer difference"


def _comparison(env, operator, node, left, right):
    if not _known(left, right):
        return INT, None
    if left.type.kind not in ("scalar", "pointer") or right.type.kind not in ("scalar", "pointer"):
        return INT, "structural comparisons are outside the bootstrap subset"
    # a number compared with an address is an address
    if left.type.kind == "pointer" and right.type.kind == "scalar":
        return INT, env.admits(left.type, right)
    if right.type.kind == "pointer" and left.type.kind == "scalar":
        return INT, env.admits(right.type, left)
    return INT, None


def _logical(env, operator, node, left, right):
    return INT, None


def _assignment(env, operator, node, left, right):
    """The assignment keeps the TYPE of its place and converts the right value to it."""
    if left.type is None:
        return None, None
    target = left.type
    if target.kind == "record":
        return target, "whole-record assignment is outside the bootstrap subset; use fields or a typed pointer"
    if (target.kind == "pointer" and isinstance(target.target, Type) and target.target.kind == "array"
            and (bare(node.args[1]).kind == "array" or right.type is not None and right.type.kind == "array")):
        target = target.target
    return left.type, converted(env, target, node.args[1], right)


def _compound(base: str) -> Operator:
    def admit(env, operator, node, left, right):
        _, message = BINARY[base].admit(env, base, node, left, right)
        return left.type, message
    return Operator((PLACE, VALUE), admit, place=True, writes=True)


BINARY: dict[str, Operator] = {
    "&&": Operator((CONDITION, CONDITION), _logical, static=_retaining(False)),
    "||": Operator((CONDITION, CONDITION), _logical, static=_retaining(True)),
    "+": Operator((VALUE, VALUE), _additive, static=_static_binary),
    "-": Operator((VALUE, VALUE), _additive, static=_static_binary),
    **{name: Operator((VALUE, VALUE), _comparison, static=_static_binary) for name in COMPARISONS},
    **{name: Operator((VALUE, VALUE), _arithmetic, static=_static_binary)
       for name in ("*", "/", "%", "&", "|", "^", "<<", ">>")},
    ":=": Operator((PLACE, VALUE), _assignment, place=True, writes=True),
}
BINARY.update({name: _compound(name[:-1]) for name in ASSIGNMENT_OPERATORS if name != ":="})
ASSIGNMENTS = ASSIGNMENT_OPERATORS


def _address(env, operator, node, side):
    # the address of a const cell keeps the qualifier on its target; @ of a Structure or an Array denotes that object,
    # not the binding, so it carries none
    structural = side.type.kind in ("record", "array")
    pointer = Type("pointer", "", side.type if structural else replace(side.type, const=side.const))
    if side.scope is not None or structural or side.place:
        return pointer, None
    return pointer, "address requires an addressable place"


def _dereference(env, operator, node, side):
    if side.type.kind != "pointer" or side.type.target is None:
        return None, "dereference requires a typed pointer"
    return side.type.target, None


def _update(env, operator, node, side):
    if not side.place or side.type.kind not in ("scalar", "pointer"):
        return side.type, "increment requires a scalar or pointer place"
    return side.type, None


def _numeric(env, operator, node, side):
    if side.type.kind != "scalar":
        return None, "numeric unary operator requires a scalar"
    try:
        return arithmetic_type(operator, side.type, None, env.abi), None
    except BootstrapError as error:
        return None, error.message


def _negation(env, operator, node, side):
    return INT, None


UNARY: dict[str, Operator] = {
    "@": Operator((PLACE,), _address),
    "\\": Operator((VALUE,), _dereference, place=True),
    "++": Operator((PLACE,), _update, writes=True),
    "--": Operator((PLACE,), _update, writes=True),
    "+": Operator((VALUE,), _numeric, static=_static_unary),
    "-": Operator((VALUE,), _numeric, static=_static_unary),
    "~": Operator((VALUE,), _numeric, static=_static_unary),
    "!": Operator((VALUE,), _negation, static=_static_unary),
}


CONST_WRITE = "a const place is not written"


def void_refusal(operand: Result) -> str:
    """The word for an operand of type void: a void place has no value; a procedure, which a call names, has none either."""
    return "a void place has no value" if operand.place else "a procedure has no value"


def _side_refusal(role: str, node: Expr, side: Result, writes: bool = False) -> BootstrapError | None:
    """A side's own refusal, else what its role requires of it; `writes`: the operator writes its PLACE side."""
    if side.refusal is not None or side.type is None:
        return side.refusal
    if role == PLACE:
        # `@` and the updates name their requirement in their admission
        if node.kind == "binary" and not side.place:
            return BootstrapError("assignment requires a writable place", node.token)
        if writes and side.const:
            return BootstrapError(CONST_WRITE, node.token)
        return None
    if side.type.kind == "void":
        return BootstrapError(void_refusal(side), node.token)
    if role == CONDITION:
        message = condition_refusal(side.type)
        return BootstrapError(message, node.token) if message else None
    return None


def _apply(env, operator: Operator, node: Expr, sides: list[Result]) -> Result:
    refusal = None
    for role, side in zip(operator.sides, sides):
        refusal = _side_refusal(role, node, side, operator.writes)
        if refusal is not None:
            break
    type_ = message = None
    # a binary admission judges only the sides it knows; a unary one needs its side
    if node.kind == "binary" or _known(*sides):
        type_, message = operator.admit(env, node.value, node, *sides)
    if refusal is None and message is not None:
        refusal = BootstrapError(message, node.token)
    if operator.place and isinstance(type_, Type):
        return replace(place_of(type_), refusal=refusal)
    return Result(type_, place=operator.place, refusal=refusal)


# --- the analysis ---------------------------------------------------------------------------------------------------

def _number(env, node):
    number = node.token.number
    try:
        type_ = literal_type(number, env.abi)
    except BootstrapError as error:
        return refused(error.message, node.token)
    static = Static(type_, reason=NOT_INTEGER, token=node.token) if number.floating else Static(type_, number.value)
    return Result(type_, static=static)


def _string(env, node):
    element = Type("scalar", "wchar_t") if node.value.startswith("L") else CHAR
    return Result(Type("array", "", element, (string_length(node.value, abi=env.abi),)))


def _char(env, node):
    return Result(Type("scalar", "wchar_t") if node.value.startswith("L") else INT)


def _group(env, node):
    if len(node.args) != 1:
        return refused("this value position requires one expression", node.token)
    return analyse(env, node.args[0])


def analyse_elements(env, node: Expr) -> None:
    """The elements of an Array initializer, through its rows, which are Array literals or groups of several fields."""
    if node.kind == "array" or node.kind == "group" and len(node.args) != 1:
        for item in node.args:
            analyse_elements(env, item)
    else:
        analyse(env, node)


def _array(env, node):
    # an Array literal has no TYPE of its own; the Array TYPE of its place admits its elements (converted)
    analyse_elements(env, node)
    return Result()


def _cast(env, node):
    inner = analyse(env, node.args[0])
    try:
        target = env.type_from(node.value)
    except BootstrapError as error:
        return Result(refusal=inner.refusal or error)
    refusal = inner.refusal
    if refusal is None and inner.type is not None and inner.type.kind == "void":
        refusal = BootstrapError(void_refusal(inner), node.token)
    target = unqualified(target)
    return Result(target, refusal=refusal, static=_static_cast(env.abi, inner.static, target))


def _index(env, node):
    coordinates = []
    root = node
    while root.kind == "index":
        coordinates.append(root.args[1])
        root = root.args[0]
    coordinates.reverse()
    base = analyse(env, root)
    if base.refusal is not None or base.type is None:
        return Result(refusal=base.refusal)
    array = base.type
    if array.kind == "pointer" and isinstance(array.target, Type) and array.target.kind == "array":
        array = array.target
    if array.kind != "array":
        # a pointer: each step indexes the pointer the step below gives
        base, coordinates = analyse(env, node.args[0]), [node.args[1]]
        if base.refusal is not None or base.type is None:
            return Result(refusal=base.refusal)
    message = "Array indices must be integers" if array.kind == "array" else "pointer index must be an integer"
    for coordinate in coordinates:
        index = analyse(env, coordinate)
        if index.refusal is not None:
            return Result(refusal=index.refusal)
        if index.type is not None and (index.type.kind != "scalar" or index.type.name in FLOATING):
            return refused(message, coordinate.token)
    if array.kind == "array":
        if len(coordinates) > 1:
            if len(coordinates) != len(array.extent):
                return refused("coordinate indexing requires every Array axis; one index is the flat form", node.token)
            if sum(n is None for n in array.extent) > 1 or (None in array.extent and 0 in array.extent):
                return refused("Array coordinates need dimensions derivable from written TYPE and length", node.token)
        return place_of(array.target)
    if base.type.kind != "pointer" or not isinstance(base.type.target, Type) or base.type.target.kind == "void":
        return refused("index requires an Array or typed pointer", node.token)
    return place_of(base.type.target)


def _unary(env, node):
    operator = UNARY[node.value]
    if node.value == "@" and node.args[0].kind == "group":
        return refused("compact pointer declaration @(...) is outside the bootstrap subset", node.token)
    side = analyse(env, node.args[0])
    result = _apply(env, operator, node, [side])
    if node.value == "@":
        result = replace(result, scope=side.scope)
    if operator.static is not None:
        result = replace(result, static=operator.static(env.abi, node, side.static))
    return result


def _postfix(env, node):
    return _apply(env, UNARY[node.value], node, [analyse(env, node.args[0])])


def _binary(env, node):
    operator = BINARY.get(node.value)
    if operator is None:
        return refused(f"unsupported bootstrap operator {node.value!r}", node.token)
    if operator.place and isinstance(env, Receiving) and is_destination(node.args[0]):
        root = destination_root(node.args[0])
        if root.kind != "name":
            return refused(RECEIVING_DESTINATION, node.token)
        env.roots.add(id(root))
    left, right = (analyse(env, arg) for arg in node.args)
    result = _apply(env, operator, node, [left, right])
    if operator.static is not None:
        result = replace(result, static=operator.static(env.abi, node, left.static, right.static))
    return result


def _conditional(env, node):
    condition, yes, no = (analyse(env, arg) for arg in node.args)
    refusal = _side_refusal(CONDITION, node, condition) or yes.refusal or no.refusal
    type_ = None
    if _known(yes, no):
        if yes.type == no.type:
            type_ = yes.type
        elif yes.type.kind == "pointer" and no.type.kind == "scalar":
            type_ = yes.type
        elif no.type.kind == "pointer" and yes.type.kind == "scalar":
            type_ = no.type
        else:
            try:
                type_ = arithmetic_type("?:", yes.type, no.type, env.abi)
            except BootstrapError as error:
                refusal = refusal or BootstrapError(error.message, node.token)
    if refusal is None and type_ is not None:
        for branch, result in ((node.args[1], yes), (node.args[2], no)):
            message = converted(env, type_, branch, result)
            if message is not None:
                refusal = BootstrapError(message, node.token)
                break
    static = _static_conditional(env.abi, node, condition.static, yes.static, no.static)
    return Result(type_, refusal=refusal, static=static)


def require_storage_type(type_: Type, abi: NumericABI, token: Token) -> None:
    """A TYPE that can be stored: a dense Array of scalars or pointers with a representable extent."""
    if type_.kind == "array":
        if type_.target.kind not in ("scalar", "pointer"):
            raise BootstrapError("the bootstrap dense Array element must be a scalar or pointer", token)
        extent_count(type_, max_count=(1 << abi.pointer_bits) - 1)
    if type_.kind == "pointer" and isinstance(type_.target, Type):
        require_storage_type(type_.target, abi, token)


@dataclass
class ForeignMember:
    name: str
    type: Type


def c_member(program: Program, type_: Type, name: str, token: Token | None):
    """The field of a C record, described or known, behind its TYPE or one pointer to it; None: not a C TYPE."""
    type_ = c_member_base(type_)
    if type_ is None:
        return None
    description = program.c_layouts.get(type_.name)
    if description is None:
        if type_.name in FOREIGN_MEMBERS and name in FOREIGN_MEMBERS[type_.name]:
            return ForeignMember(name, FOREIGN_MEMBERS[type_.name][name])
        raise BootstrapError(f"C field access needs a layout description for {type_.name!r}", token)
    found = next((item for item in description.fields if item.name == name), None)
    if found is None:
        raise BootstrapError(f"C layout {type_.name!r} has no field {name!r}", token)
    return found


def operator_callee(node: Expr) -> Callee | None:
    """sizeof by its bare name, which no declaration may take, and the sys operators sys\\alignof and sys\\offsetof.
    c.sizeof is no operator: it is an ordinary C door, as c.name is (the author, 9 December)."""
    path = written_path(node)
    if node.kind == "name" and path == "sizeof":
        return Callee("operator", name="sizeof")
    if path in ("sys\\alignof", "sys\\offsetof"):
        return Callee("operator", name=path[4:])
    return None


def _operator(env, node, name: str) -> Result:
    """sizeof, sys\\alignof and sys\\offsetof: their operands are read and never evaluated (C99 6.5.3.4)."""
    return {"sizeof": _sizeof, "alignof": _alignof, "offsetof": _offsetof}[name](env, node)


def _operand_region(node: Expr) -> list[Token]:
    """The written region of an operand, without a closing separator."""
    segments = region_segments(node.written or [])
    region = segments[0][0] if len(segments) == 1 else node.written
    return region[:-1] if region and region[-1].text == "," else region


def _one_operand(region: list[Token], missing: str, token: Token) -> Expr | Result:
    """The one expression written as an operand: the common matching admits one actual.  The operand is no named supply,
    so an assignment in it is an assignment."""
    try:
        written = written_actuals(region)
        match_actuals([], 1, [Expr("group", None, [item], item.token) for item in written])
    except BootstrapError as error:
        return Result(refusal=error)
    return written[0] if written else refused(missing, token)


def _sizeof(env, node):
    region = _operand_region(node)
    constant = len(region) == 1 and region[0].text.startswith("c.") and region[0].text[2:] in C_CONSTANTS
    if region and not constant:
        try:
            type_ = env.type_from(region)
        except BootstrapError:
            pass
        else:
            return _stored_type(env, node, "sizeof", type_, region[0])
    written = _one_operand(region, "sizeof takes one TYPE or expression", node.token)
    if isinstance(written, Result):
        return written
    if bare(written).kind in ("string", "char"):
        return _measured(env, node, "sizeof", Measure(literal=bare(written).value))
    path = expr_path(written)
    if path is not None and path.startswith("c.") and path[2:] not in C_CONSTANTS:
        return _measured(env, node, "sizeof", Measure(Type("c", path[2:])))
    if written.kind == "name":
        try:
            type_ = env.type_from([written.token])
        except BootstrapError:
            pass
        else:
            return _measured(env, node, "sizeof", Measure(type_))
    result = analyse(env, written)   # an expression where the operator stands: typed and admitted, never evaluated
    if result.refusal is not None:
        return Result(refusal=result.refusal)
    if result.type is None:
        return refused("cannot determine the expression TYPE without execution", written.token)
    return _measured(env, node, "sizeof", Measure(result.type))


def _alignof(env, node):
    region = _operand_region(node)
    missing = "sys\\alignof takes one TYPE"
    try:
        type_ = env.type_from(region)
    except BootstrapError:
        written = _one_operand(region, missing, node.token)
        return written if isinstance(written, Result) else refused(missing, written.token)
    return _stored_type(env, node, "alignof", type_, region[0])


def _stored_type(env, node, operator: str, type_: Type | None, token: Token):
    """The measure of a written TYPE, which must be one that can be stored."""
    if type_ is None:
        return Result(SIZE)   # a pass that reads no TYPE
    try:
        require_storage_type(type_, env.abi, token)
    except BootstrapError as error:
        return Result(refusal=error)
    return _measured(env, node, operator, Measure(type_))


def _offsetof(env, node):
    wrong = refused("sys\\offsetof takes a described C TYPE and a field name", node.token)
    operands = node.args[1:]
    if operands and operands[0].kind == "unread":
        return Result(refusal=operands[0].value)
    try:
        match_actuals([], 2, operands)
    except BootstrapError as error:
        return Result(refusal=error)
    if len(operands) != 2 or any(operand.kind != "name" for operand in operands):
        return wrong
    record, member = operands
    try:
        type_ = env.type_from([record.token])   # a record of the layout registry by its bare name, or behind c.
    except BootstrapError:
        return wrong
    if type_ is None:
        return Result(SIZE)
    if type_.kind != "c":
        return wrong
    try:
        c_member(env.program, type_, str(member.value), member.token)
    except BootstrapError as error:
        return Result(refusal=error)
    return _measured(env, node, "offsetof", Measure(type_, member=str(member.value)))


def _measured(env, node, operator: str, measure: Measure) -> Result:
    """The operator's result: size_t, what it measures, and its static value by the data model."""
    try:
        if measure.member is not None:
            value = member_offset(measure.type, measure.member, env.program)
        elif measure.literal is not None:
            value = literal_size(measure.literal, env.abi)
        else:
            value = size_align(measure.type, env.program)[1 if operator == "alignof" else 0]
            if value is None:
                raise Undecided(f"needs an alignment that the data model {env.abi.name} does not decide")
    except Undecided as error:
        return Result(SIZE, measure=measure, static=Static(SIZE, reason=str(error), token=node.token))
    return Result(SIZE, measure=measure, static=Static(SIZE, value))


RECEIVING_DESTINATION = "an assignment in an actual writes a place of the receiving call, named first in its destination"


def written_path(node: Expr) -> str | None:
    """The written name or \\ path of a node."""
    if node.kind == "name":
        return str(node.value)
    if node.kind == "path" and node.token is not None and node.token.text == "\\":
        head = written_path(node.args[0])
        return head + "\\" + str(node.value) if head is not None else None
    return None


def door_callee(node: Expr, program, shadows: Callable) -> Callee | None:
    """The one recognition of a door written as a callee: sys\\c\\zero, sys\\c\\callback, sys\\changeParent and
    sys\\bindNatives (the loader of the program: a no-op where no graph of references is lowered, P5-LOWERING 7.1), a C
    function behind c. (a thread variable behind c. is a place), and the header queries length and parent where no
    declaration shadows them."""
    path = written_path(node)
    if path in ("sys\\c\\zero", "sys\\c\\callback", "sys\\changeParent", "sys\\bindNatives"):
        return Callee("door", name=path)
    if node.kind == "name" and path.startswith("c.") and path[2:] not in program.c_tls:
        return Callee("door", name=path[2:])
    if node.kind == "name" and path in ("length", "parent") and not shadows(node):
        return Callee("door", name=path)
    return None


class Receiving:
    """The environment of an actual's expression: the destination of an assignment written in it is a logical place of
    the receiving call (semantics 6.1.3), and everything else is read as the caller reads it."""

    def __init__(self, env, places: list[Field]):
        self.base = getattr(env, "base", env)
        self.places = {field.name: field for field in places}
        self.roots: set[int] = set()   # the nodes destinations are written through
        self.results = getattr(self.base, "results", None)
        self.abi = self.base.abi
        self.program = getattr(self.base, "program", None)

    def name(self, node):
        if id(node) not in self.roots:
            return self.base.name(node)
        field = self.places.get(node.value)
        if field is None:
            return refused(f"unknown named argument {node.value!r}", node.token)
        return place_of(field.type)

    def path(self, node, base):
        return self.base.path(node, base)

    def callee(self, node):
        return self.base.callee(node)

    def door(self, node, name, env):
        return self.base.door(node, name, env)

    def type_from(self, tokens):
        return self.base.type_from(tokens)

    def admits(self, expected, result):
        return self.base.admits(expected, result)


def _denotes_method(env, node: Expr) -> bool:
    result = analyse(env, bare(node))
    return result.scope is not None and result.scope.is_method


def _call(env, node):
    base = getattr(env, "base", env)
    written = bare(node.args[0])
    callee = operator_callee(written)
    if callee is not None:
        return replace(_operator(env, node, callee.name), callee=callee)
    callee = base.callee(written)
    if node.args[1:] and node.args[1].kind == "unread":
        return Result(refusal=node.args[1].value, callee=callee)
    if callee is None and written.kind == "conditional" and all(_denotes_method(env, arm) for arm in written.args[1:]):
        return refused("a call head choosing between methods by name is outside the bootstrap subset; choose between "
                       "typed references", node.token)
    if callee is None:
        value = analyse(env, written)
        if value.refusal is not None:
            return Result(refusal=value.refusal)
        signature = None if value.type is None else pointer_signature(value.type)
        if signature is not None:
            callee = Callee("reference", signature)
        elif value.scope is not None and value.scope.is_method:
            callee = Callee("method", value.scope)
        elif value.type is None:
            return UNKNOWN
        else:
            return refused("a number cannot be a call head" if value.type.kind == "scalar"
                           else "call target requires a named method signature", node.token)
    if callee.kind == "door":
        named = next((actual for actual in node.args[1:] if actual.kind == "named"), None)
        if named is not None:
            return replace(refused(f"unknown named argument {named.value!r}", named.token), callee=callee)
        return replace(base.door(node, callee.name, Receiving(base, [])), callee=callee)
    places = callee.places()
    try:
        pairs = match_actuals([field.name for field in places], len(places), node.args[1:])
    except BootstrapError as error:
        return Result(callee.result(), refusal=error, callee=callee, actuals=None)
    receiving = Receiving(base, places)
    refusal = None
    for index, value, token in pairs:
        parameter = None if index is None else places[index]
        if parameter is not None and parameter.type.kind == "record":
            refusal = BootstrapError("record DATA actuals are outside the bootstrap subset; use a typed pointer", token)
        else:
            actual = analyse(receiving, value)
            refusal = actual.refusal
            if refusal is None and parameter is not None:
                if array_reference_actual(parameter.type, value, actual):
                    if bare(value).kind == "array":
                        message = converted(base, parameter.type.target, value, actual)
                    else:
                        addressed = replace(actual, type=Type("pointer", "", actual.type))
                        message = base.admits(parameter.type, addressed)
                else:
                    message = converted(base, parameter.type, value, actual)
                refusal = BootstrapError(message, token) if message else None
        if refusal is not None:
            break
    return Result(callee.result(), refusal=refusal, callee=callee, actuals=tuple(pairs))


_KINDS: dict[str, Callable] = {
    "number": _number, "string": _string, "char": _char, "group": _group, "array": _array, "cast": _cast,
    "index": _index, "unary": _unary, "postfix": _postfix, "binary": _binary, "conditional": _conditional,
    "name": lambda env, node: env.name(node),
    "path": lambda env, node: env.path(node, lambda: analyse(env, node.args[0])),
    # Syntax retains the selected occurrence separately; neither lookup nor native lowering implements it yet.
    "occurrence": lambda env, node: refused("occurrence-indexed paths are outside the bootstrap subset", node.token),
    "reference_index": lambda env, node: refused("reference-indexed paths are outside the bootstrap subset", node.token),
    "call": _call,
}


def analyse(env, node: Expr) -> Result:
    """The one analysis of a node in an environment."""
    results = getattr(env, "results", None)
    if results is not None:
        found = results.get(id(node))
        if found is not None and found[0] is node:
            return found[1]
    kind = _KINDS.get(node.kind)
    result = kind(env, node) if kind else refused(f"unsupported bootstrap expression {node.kind!r}", node.token)
    if result.static is None:
        result = replace(result, static=Static(reason=NOT_STATIC, token=node.token))
    if results is not None:
        results[id(node)] = (node, result)
    return result


class Constants:
    """The environment of a TYPE size: constant expressions, where no name has a value."""

    def __init__(self, program: Program, type_from: Callable):
        self.program = program
        self.abi = program.abi
        self.type_from = type_from
        self.results: dict = {}

    def name(self, node):
        return UNKNOWN

    def path(self, node, base):
        return UNKNOWN

    def callee(self, node):
        return None

    def door(self, node, name, env):
        return UNKNOWN

    def admits(self, expected, result):
        return pointer_depth_message(expected, result.type)
