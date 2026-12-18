"""Generate the construction of the one retained source graph.

The emitter does not evaluate initializers.  A Frame's physical projection is an
ordinary two-field Lmx: its written head expression and its written body.  Round
groups, square groups and paths have ordinary Lmx projections as well.  The C
holds the construction as data, a stream of operations and the constants and
TYPEs they take, which lm_graph_run reads once at the start; method bodies are
native code and nothing executes the graph.
"""

from __future__ import annotations

from bisect import bisect_right
from collections import deque
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import chain, islice
import re

from model import Field, Program, Scope, Type
from arrays import extent_count, initializer_elements, string_length, validate_count
from numeric import literal_type
from graph_fold import FoldState, fold_expr
from syntax import (SCALARS, BootstrapError, Expr, SourceComment, Statement, Token,
                    bare, closing, single_declaration, head_colon, head_end, region_segments, short_body)


# the C spelling of each byte of a quoted text
_QUOTED = tuple('\\' + chr(byte) if byte in (34, 92) else chr(byte) if 32 <= byte < 127 else '\\%03o' % byte
                for byte in range(256))


@lru_cache(maxsize=1 << 16)
def _quote(text: str) -> str:
    return '"' + ''.join(map(_QUOTED.__getitem__, text.encode('utf-8'))) + '"'


_NATIVE_NAME = {'int': 'int', 'uint': 'unsigned int', 'long': 'long', 'ulong': 'unsigned long',
                'longlong': 'long long', 'ulonglong': 'unsigned long long',
                'float': 'float', 'double': 'double', 'ldouble': 'long double'}


@dataclass
class _Item:
    kind: str
    value: str | Token | '_Folded' | None = None
    children: list['_Item'] = field(default_factory=list)
    first: Token | None = None   # a Frame: the first token of its head, which is its declaration's
    bounds: tuple[Token, Token] | None = None  # original enclosing delimiters, for source coordinates


@dataclass(frozen=True)
class _Folded:
    value: int
    written: tuple[Token, ...]
    type: Type
    node: Expr


def _cast_type(tokens):
    """Only the already-written primitive TYPE subset, without evaluating a head."""
    if (not isinstance(tokens, list) or len(tokens) != 1 or tokens[0].kind != 'name'
            or tokens[0].text not in SCALARS):
        return None
    return Type('scalar', tokens[0].text)


def _integer_c_literal(value: int, type_: Type) -> str:
    """An integer constant large enough before the caller's explicit TYPE cast."""
    if type_ == Type('scalar', 'int'):
        return str(value)
    if value >= 0:
        return f'{value}ULL'
    if value == -(1 << 63):
        return '(-9223372036854775807LL - 1LL)'
    return f'(-{-value}LL)'


def _head_items(tokens: list[Token]) -> list[_Item]:
    # Syntax punctuation determines structure, never a canonical identifier row.
    result: list[_Item] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token.text in ('\\', '.'):
            if not result or index + 1 >= len(tokens):
                raise BootstrapError('unfinished composed source head', token)
            left = result.pop()
            result.append(_Item('Path' if token.text == '\\' else 'ForeignPath',
                                children=[left, _Item('atom', tokens[index + 1])]))
            index += 2
        elif token.text in ('[', '('):
            end = closing(tokens, index)
            result.append(_Item('Square' if token.text == '[' else 'Group',
                                children=_items(tokens[index + 1:end]), bounds=(token, tokens[end])))
            index = end + 1
        else:
            result.append(_Item('atom', token))
            index += 1
    return result


def written_body(stmt: Statement) -> list[Statement]:
    """The body as written: const: gives the analysis its declarations in the body's place (model.expand_const)."""
    return stmt.children if stmt.written_children is None else stmt.written_children


_SKIPPED = 'skipped source fields are outside the bootstrap subset'


def _items(tokens: list[Token]) -> list[_Item]:
    """The fields of a bounded or vertical region in the segments grammar 2.3 divides it into."""
    parts = region_segments(tokens)
    if any(not part for part, _ in parts):
        raise BootstrapError(_SKIPPED, tokens[0])
    result: list[_Item] = []
    for part, wrapped in parts:
        fields = _fields(part)
        result.extend([_Item('Group', children=fields)] if wrapped else fields)
    return result


def _body_fields(tokens: list[Token]) -> list[_Item]:
    """The body of a short form: the segments that a nested form's `;` divides, one after another."""
    parts, _ = short_body(tokens, 0)
    if len(parts) > 1 and any(not part for part in parts):
        raise BootstrapError(_SKIPPED, tokens[0])
    return [item for part in parts for item in _fields(part)]


def _fields(tokens: list[Token]) -> list[_Item]:
    """The fields of one segment, which ends with the short form it opens."""
    result: list[_Item] = []
    index = 0
    pending = 0   # questions of this region whose colon has not come (grammar 3.5)
    while index < len(tokens):
        token = tokens[index]
        if token.text == ',':
            index += 1
            continue
        if token.text == '?' or pending and token.text == ':':
            # a conditional keeps both marks as written atoms: its colon makes no Frame
            pending += 1 if token.text == '?' else -1
            result.append(_Item('atom', token))
            index += 1
            continue
        end = head_end(tokens, index)
        claimed = pending and end < len(tokens) and tokens[end].text == ':'
        if end > index and end < len(tokens) and tokens[end].text in (':', '(') and not claimed:
            head = _Item('Head', children=_head_items(tokens[index:end]))
            if tokens[end].text == ':':
                body = _Item('Body', children=_body_fields(tokens[end + 1:]))
                result.append(_Item('Frame', children=[head, body], first=token))
                return result
            close = closing(tokens, end)
            body = _Item('Body', children=_items(tokens[end + 1:close]))
            result.append(_Item('Frame', children=[head, body], first=token))
            index = close + 1
            continue
        if token.text == ':=':
            result.append(_Item('Frame', children=[_Item('Head', children=[_Item('atom', token)]),
                                                 _Item('Body', children=_items(tokens[index + 1:]))]))
            return result
        if end > index + 1:
            result.extend(_head_items(tokens[index:end]))
            index = end
            continue
        if token.text in ('(', '['):
            close = closing(tokens, index)
            result.append(_Item('Group' if token.text == '(' else 'Square',
                                children=_items(tokens[index + 1:close]), bounds=(token, tokens[close])))
            index = close + 1
            continue
        if token.text in (')', ']', ':', '{', '}'):
            raise BootstrapError(f'unsupported source graph boundary {token.text!r}', token)
        result.append(_Item('atom', token))
        index += 1
    return result


def statement_item(stmt: Statement, fields: list[_Item]) -> _Item:
    """The one item of a statement without a block: a segment with no short form is an anonymous Structure."""
    if stmt.grouped:
        return _Item('Group', children=fields)
    return fields[0] if len(fields) == 1 else _Item('Expression', children=fields)


def bound_head_write(program: Program, key):
    """Return the unique proven DATA or CODE write for an occurrence."""
    data = program.data_head_writes.get(key)
    code = program.code_head_writes.get(key)
    if data is not None and code is not None:
        raise BootstrapError('conflicting DATA and CODE head write bindings')
    return data if data is not None else code


def simple_head_name(stmt: Statement) -> str | None:
    """A bare head, contiguous @ chain or @-prefixed word, never a grouped head."""
    colon = head_colon(stmt.tokens)
    if colon is None or colon == 0:
        return None
    parts = stmt.tokens[:colon]
    if len(parts) == 1:
        return parts[0].text
    if not (all(token.text == '@' for token in parts)
            or (parts[-1].kind == 'name' and all(token.text == '@' for token in parts[:-1]))):
        return None
    for left, right in zip(parts, parts[1:]):
        if left.line != right.line or left.column + len(left.text) != right.column:
            return None
    return ''.join(token.text for token in parts)


def square_head_terminal(stmt: Statement) -> str | None:
    """A glued empty-square head ending in one word, with optional @ prefixes."""
    colon = head_colon(stmt.tokens)
    parts = stmt.tokens[:colon] if colon is not None else ()
    if len(parts) < 3 or parts[0].text != '[' or parts[1].text != ']':
        return None
    suffix = parts[2:]
    if not (all(token.text == '@' for token in suffix)
            or (suffix[-1].kind == 'name' and all(token.text == '@' for token in suffix[:-1]))):
        return None
    for left, right in zip(parts[1:], parts[2:]):
        if left.line != right.line or left.column + len(left.text) != right.column:
            return None
    return ''.join(token.text for token in parts[1:])


def fixed_literal_square_head(stmt: Statement):
    """Interim head view for one original numeric extent and scalar word."""
    colon = head_colon(stmt.tokens)
    parts = stmt.tokens[:colon] if colon is not None else ()
    if (len(parts) != 4 or parts[0].text != '[' or parts[2].text != ']'
            or parts[1].kind != 'number' or parts[1].number is None
            or parts[1].number.floating or parts[1].number.value is None
            or parts[1].number.value < 0 or parts[3].kind != 'name'
            or parts[2].line != parts[3].line
            or parts[2].column + len(parts[2].text) != parts[3].column):
        return None
    return ('fixed_square', ']' + parts[3].text, parts[1])


def supported_head_name(stmt: Statement):
    name = simple_head_name(stmt)
    if name is not None:
        return name
    terminal = square_head_terminal(stmt)
    return ('square', terminal) if terminal is not None else fixed_literal_square_head(stmt)


def validate_bound_head_writes(program: Program, nested_places=()) -> None:
    """Check retained write places and CODE steps once, without rescanning heads."""
    for role, bindings in (('DATA', program.data_head_writes), ('CODE', program.code_head_writes)):
        for key, (_, expression) in bindings.items():
            if key not in program.head_occurrence_places and key not in nested_places:
                raise BootstrapError(f'physical {role}-head write place is not bound', expression.token)
    by_head = {}
    for (owner, _), (target, expression) in program.code_head_writes.items():
        by_head.setdefault(owner, set()).add((id(target), id(expression)))
    for head, steps in program.code_head_steps.items():
        writes = by_head.get(head, ())
        for kind, target, expression in steps:
            if kind == 'write' and (id(target), id(expression)) not in writes:
                raise BootstrapError('CODE-head write occurrence is not bound', expression.token)


def bound_head_layout(program: Program, stmt: Statement, *, allow_square=False, allow_qualified=False):
    """The binding-proven physical layout of a TYPE head, or None.

    This is a view of retained occurrences and their assigned places, not a
    second parser or a slot allocation rule.  Only fully bound heads with the
    currently representable simple source NAME are admitted.
    """
    occurrences = program.head_fields(stmt)
    keys = [(id(stmt), item.ordinal) for item in occurrences]
    fields = [program.fields_by_occurrence.get(key) for key in keys]
    writes = [bound_head_write(program, key) for key in keys]
    if not any(field is not None or write is not None for field, write in zip(fields, writes)):
        return None
    if (simple_head_name(stmt) is None and (not allow_square or square_head_terminal(stmt) is None)
            and not allow_qualified):
        raise BootstrapError('composite TYPE head graph emission is not supported', stmt.tokens[0])
    places = [program.head_occurrence_places.get(key) for key in keys]
    if any((field is None) == (write is None) or place is None
           for field, write, place in zip(fields, writes, places)):
        raise BootstrapError('mixed or unbound TYPE-head field place is not supported', stmt.tokens[0])
    first = places[0]
    for slot, (occurrence, field, write, place) in enumerate(zip(occurrences, fields, writes, places)):
        if ((field is not None and (field.occurrence is not occurrence or field.physical_place is not place))
                or (write is not None and write[1] is not occurrence.expression)
                or place.owner is not first.owner or place.container_slot != first.container_slot
                or place.field_slot != (first.field_slot if single_declaration(stmt.tokens) is not None else slot)):
            raise BootstrapError('inconsistent physical TYPE-head field place', occurrence.tokens[0])
    return tuple(zip(occurrences, fields, places))


def _fold_graph_items(items, expression: Expr, tokens, report):
    """Replace only provably contiguous, ungrouped ready int additions.

    The already grouped Expr determines folds; original token identity proves
    which ordinary sibling items they occupy. Written Group items survive.
    """
    positions = {id(token): index for index, token in enumerate(tokens)}
    # fold_expr publishes facts in bottom-up insertion order. Compute each
    # original Expr's source extent once, including the first error in the
    # same right-to-left traversal used by the previous per-fold walk.
    spans = {}
    seen_positions = set()
    duplicated = set()
    references = {}
    for fact in report.facts.values():
        node = fact.node
        children = [spans[id(child)] for child in node.args]
        for child in node.args:
            references[id(child)] = references.get(id(child), 0) + 1
        pos = positions.get(id(node.token)) if node.token is not None else None
        if pos is not None:
            if pos in seen_positions:
                duplicated.add(pos)
            seen_positions.add(pos)
        if node.kind == 'group':
            error = ('fold spanning a written Group is not supported', node.token)
        elif pos is None:
            error = ('fold source occurrence is not retained', node.token)
        else:
            error = next((child[3] for child in reversed(children) if child[3] is not None), None)
        lows = ([pos] if pos is not None else []) + [child[0] for child in children if child[0] is not None]
        highs = ([pos] if pos is not None else []) + [child[1] for child in children if child[1] is not None]
        count = (1 if pos is not None else 0) + sum(child[2] for child in children)
        spans[id(node)] = (min(lows) if lows else None, max(highs) if highs else None, count, error)
    # Shared Expr objects or reused token identities cannot describe separate
    # written occurrences. Record their positions once for O(1) span checks.
    for key, count in references.items():
        if count > 1 and spans[key][0] is not None:
            duplicated.add(spans[key][0])
    duplicate_prefix = [0]
    for index in range(len(tokens)):
        duplicate_prefix.append(duplicate_prefix[-1] + (index in duplicated))
    candidates = []
    for fact in report.folds:
        low, high, count, error = spans[id(fact.node)]
        if error is not None:
            raise BootstrapError(*error)
        if count != high - low + 1 or duplicate_prefix[high + 1] != duplicate_prefix[low]:
            raise BootstrapError('fold source occurrence is not contiguous', fact.node.token)
        candidates.append((low, high, fact))
    # Keep maximal folds. A nested proven addition is part of its parent's
    # single value; overlapping non-nested spans are refused.
    outermost = {}
    for low, high, fact in candidates:
        if low not in outermost or high > outermost[low][1]:
            outermost[low] = (low, high, fact)
    selected = []
    for low in range(len(tokens)):
        if low not in outermost:
            continue
        low, high, fact = outermost[low]
        if selected and low <= selected[-1][1]:
            if high <= selected[-1][1]:
                continue
            raise BootstrapError('overlapping fold source occurrences', fact.node.token)
        selected.append((low, high, fact))
    selected_by_start = {low: (low, high, fact) for low, high, fact in selected}
    matched = set()

    def rewrite(siblings):
        result = []
        index = 0
        while index < len(siblings):
            item = siblings[index]
            chosen = (selected_by_start.get(positions.get(id(item.value)))
                      if item.kind == 'atom' and isinstance(item.value, Token) else None)
            if chosen is not None:
                low, high, fact = chosen
                expected = tokens[low:high + 1]
                segment = siblings[index:index + len(expected)]
                if (len(segment) != len(expected) or any(part.kind != 'atom' or part.value is not token
                                                          for part, token in zip(segment, expected))):
                    raise BootstrapError('fold cannot be mapped to written graph items', fact.node.token)
                result.append(_Item('folded', _Folded(fact.value, tuple(expected), fact.type, fact.node)))
                matched.add((low, high))
                index += len(segment)
                continue
            if item.children:
                item = _Item(item.kind, item.value, rewrite(item.children), item.first, item.bounds)
            result.append(item)
            index += 1
        return result

    result = rewrite(items)
    if len(matched) != len(selected):
        raise BootstrapError('fold cannot be mapped to written graph items', expression.token)
    return result, report


def _checked_assignment_rhs(occurrence, expression: Expr, target_name: str, abi):
    """Validate a retained assignment and analyse its original grouped RHS."""
    tokens = occurrence.tokens
    single = single_declaration(list(tokens))
    value_tokens = single[2] if single is not None else tokens[2:]
    source_tokens = occurrence.statement.tokens
    start = next((index for index, token in enumerate(source_tokens) if tokens and token is tokens[0]), None)
    source_slice = source_tokens[start:start + len(tokens)] if start is not None else ()
    if (expression is not occurrence.expression or expression.kind != 'binary' or expression.value != ':='
            or len(expression.args) != 2 or expression.args[0].kind != 'name'
            or expression.args[0].value != target_name or len(tokens) < 3
            or tokens[0] is not expression.args[0].token or tokens[0].text != target_name
            or tokens[1] is not expression.token or (tokens[1].text != ':=' and single is None)
            or len(source_slice) != len(tokens) or any(a is not b for a, b in zip(source_slice, tokens))):
        raise BootstrapError('assignment source graph is not supported', tokens[0] if tokens else None)
    rhs_tokens = {id(token) for token in value_tokens}
    rhs_expression = expression.args[1]
    report = fold_expr(rhs_expression, abi, type_from=_cast_type)
    pending = [(rhs_expression, False)]
    ready = {}
    seen = set()
    binary = {'+', '-', '*', '/', '%', '<<', '>>', '&', '|', '^', '=', '==', '!=', '<', '<=', '>', '>=', '&&', '||'}
    unary = {'+', '-', '~', '!'}
    while pending:
        node, visited = pending.pop()
        if not visited:
            if id(node) in seen:
                raise BootstrapError('assignment source graph is not supported', tokens[0])
            seen.add(id(node))
            if ((node.token is not None and id(node.token) not in rhs_tokens)
                    or (node.written is not None and any(id(token) not in rhs_tokens for token in node.written))):
                raise BootstrapError('assignment source graph is not supported', tokens[0])
            pending.append((node, True))
            pending.extend((child, False) for child in node.args)
            continue
        numeric = node.kind in ('number', 'char')
        if node.kind == 'group' and len(node.args) == 1:
            numeric = ready[id(node.args[0])]
        elif ((node.kind == 'unary' and node.value in unary and len(node.args) == 1)
              or (node.kind == 'binary' and node.value in binary and len(node.args) == 2)
              or (node.kind == 'conditional' and len(node.args) == 3)):
            numeric = all(ready[id(child)] for child in node.args)
            if numeric and report.fact(node).state is not FoldState.KNOWN:
                raise BootstrapError('ready numeric subtree requires supported int addition folding', node.token)
        ready[id(node)] = numeric
    return tokens[1], value_tokens, rhs_expression, report


def _full_ready_fold(tokens, report):
    """Validate the complete written span of an already-proven value."""
    root = report.root
    while root.kind == 'group' and len(root.args) == 1:
        root = root.args[0]
    if report.result.state is not FoldState.KNOWN or (not report.folds and root.kind != 'cast'):
        return None
    positions = {id(token): index for index, token in enumerate(tokens)}
    if len(positions) != len(tokens):
        raise BootstrapError('fold source occurrence is not contiguous', report.root.token)
    visited = set()
    for fact in report.facts.values():
        node = fact.node
        position = positions.get(id(node.token)) if node.token is not None else None
        if position is None or position in visited:
            raise BootstrapError('fold source occurrence is not contiguous', node.token)
        visited.add(position)
        if node.kind == 'group':
            if tokens[position].text != '(':
                raise BootstrapError('fold source group is not retained', node.token)
            end = closing(tokens, position)
            if end in visited:
                raise BootstrapError('fold source occurrence is not contiguous', node.token)
            visited.add(end)
        if node.kind == 'cast':
            if (tokens[position].text != 'cast' or position + 2 >= len(tokens)
                    or tokens[position + 1].text != ':' or tokens[position + 2].text != '('):
                raise BootstrapError('fold source cast is not retained', node.token)
            end = closing(tokens, position + 2)
            source_type = tokens[position + 3:end]
            if (not isinstance(node.value, list) or len(source_type) != len(node.value)
                    or any(a is not b for a, b in zip(source_type, node.value))):
                raise BootstrapError('fold source cast TYPE is not retained', node.token)
            for at in range(position + 1, end + 1):
                if at in visited:
                    raise BootstrapError('fold source occurrence is not contiguous', node.token)
                visited.add(at)
    if len(visited) != len(tokens):
        raise BootstrapError('fold source occurrence is not contiguous', report.root.token)
    return _Folded(report.result.value, tuple(tokens), report.result.type, report.result.node)


def _assignment_rhs(occurrence, expression: Expr, target_name: str, abi):
    operator, tokens, rhs_expression, report = _checked_assignment_rhs(occurrence, expression, target_name, abi)
    # A completely ready operation replaces its entire RHS, including any
    # groups internal to that operation. A Group which is itself the supplied
    # RHS remains a Group and is handled by the ordinary item mapping.
    if rhs_expression.kind == 'binary' and rhs_expression.value == '+':
        ready = _full_ready_fold(tokens, report)
        if ready is not None:
            return operator, [_Item('folded', ready)]
    items, _ = _fold_graph_items(_items(list(tokens)), rhs_expression, tokens, report)
    return operator, items


def bound_write_item(program: Program, occurrence):
    """Project one already-bound name := expression without executing it."""
    key = (id(occurrence.owner), occurrence.ordinal)
    write = bound_head_write(program, key)
    role = 'CODE' if key in program.code_head_writes else 'DATA'
    if write is None:
        raise BootstrapError(f'{role}-head write is not bound', occurrence.tokens[0])
    target, expression = write
    if not isinstance(target, Field):
        raise BootstrapError(f'{role}-head write source graph is not supported', occurrence.tokens[0])
    try:
        operator, rhs_items = _assignment_rhs(occurrence, expression, target.name, program.abi)
    except BootstrapError as error:
        if error.message == 'assignment source graph is not supported':
            raise BootstrapError(f'{role}-head write source graph is not supported', occurrence.tokens[0]) from None
        raise
    if (len(rhs_items) == 1 and rhs_items[0].kind == 'folded'
            and (target.type.kind != 'scalar' or target.type.name != 'int')):
        raise BootstrapError('folded write receiving TYPE is outside the int subset', expression.token)
    # Keep the ordinary assignment graph's existing shape, replacing only the
    # Body's already-proven RHS items.
    original = statement_item(occurrence.statement, _items(list(occurrence.tokens)))
    if (original.kind != 'Expression' or len(original.children) != 2
            or original.children[1].kind != 'Frame'
            or len(original.children[1].children) != 2):
        raise BootstrapError('assignment source graph is not supported', occurrence.tokens[0])
    original.children[1].children[1].children = rhs_items
    return original


def deferred_initializer(field: Field):
    """Return the original := token and ordinary RHS items, without evaluation."""
    occurrence = field.occurrence
    if occurrence is None or field.init is None:
        return None
    expression = occurrence.expression
    if expression is None or len(expression.args) != 2 or expression.args[1] is not field.init:
        return None
    return _assignment_rhs(occurrence, expression, field.name, field.scope.program.abi)


def folded_field_fact(field: Field) -> _Folded | None:
    """A whole ready value admitted for the original field occurrence."""
    if field.init is None or field.init.kind not in ('binary', 'group'):
        return None
    occurrence = field.occurrence
    if occurrence is None or occurrence.expression is None or len(occurrence.expression.args) != 2:
        return None
    if occurrence.expression.args[1] is not field.init:
        return None
    _, tokens, _, report = _checked_assignment_rhs(occurrence, occurrence.expression, field.name, field.scope.program.abi)
    ready = _full_ready_fold(tokens, report)
    if ready is None:
        return None
    root = field.init
    while root.kind == 'group' and len(root.args) == 1:
        root = root.args[0]
    if root.kind == 'cast':
        if field.type.kind != 'scalar' or field.type.name != ready.type.name:
            return None  # No implicit conversion is inferred by this slice.
        return ready
    if field.type.kind != 'scalar' or field.type.name != 'int':
        raise BootstrapError('folded field TYPE is outside the int subset', field.init.token)
    return ready


def folded_field_value(field: Field) -> int | None:
    """Compatibility reader of the common typed fold fact."""
    fact = folded_field_fact(field)
    return None if fact is None else fact.value


# The words of the graph program that lm_graph_run reads: an operation and its operands.
_OPERATIONS = ('segment', 'slot', 'scope', 'structure', 'word', 'value', 'absent', 'name', 'array', 'string_pointer',
               'comment', 'document_comment', 'square_name', 'fixed_square_name')
_NOT_FILLING = ('segment', 'slot', 'name', 'comment', 'document_comment', 'square_name', 'fixed_square_name')

_GRAPH_RUN = r'''
/* The source graph is data: lm_graph_run fills the open Structure slot after slot from a stream of words, each an
   operation and its operands.  A Structure an operation makes takes the following ones until its slots are full. */
typedef struct LmGraphValue { const void *data; size_t size; size_t alignment; } LmGraphValue;
typedef struct LmGraphArray { const void *data; size_t count; size_t element; size_t alignment; int flexible; } LmGraphArray;
typedef struct LmGraphComment {
    size_t placement; const char *source; size_t offset; size_t line; size_t column; const char *text; size_t length;
    size_t ordinal;
} LmGraphComment;
typedef struct LmGraphData {
    const TypeRef *types;           /* the first is the Structure TYPE */
    char *const *names;
    const LmGraphValue *values;
    const LmGraphArray *arrays;
    const LmGraphComment *comments;
    Lmx **scopes;                   /* the source Structures, in the order the scope operations make them */
    Lmx **frames;                   /* the open Structures, a place for each level of the deepest tree */
    size_t *at;
} LmGraphData;

static void lm_graph_run(LmContext *e, const LmGraphData *g, const uint32_t *word, size_t count) {
    const uint32_t *end = word + count;
    size_t depth = 0, scope = 0;
    void **slot = NULL;
    g->frames[0] = e->root;
    g->at[0] = 0;
    while (word != end) {
        uint32_t operation = *word++;
        Lmx *frame = g->frames[depth], *opened = NULL;
        void *made = NULL;
        switch (operation) {
        case LM_G_segment:
            depth = 0;
            g->frames[0] = *word ? g->scopes[*word - 1] : e->root;
            g->at[0] = 0;
            ++word;
            continue;
        case LM_G_slot:
            g->at[depth] = *word++;
            continue;
        case LM_G_name:
            lm_name_at(e, slot, g->names[*word++]);
            continue;
        case LM_G_comment:
        case LM_G_document_comment: {
            const LmGraphComment *c = &g->comments[*word++];
            lm_comment(e, operation == LM_G_comment ? frame : e->root, operation == LM_G_comment ? g->at[depth] : SIZE_MAX,
                       c->placement, c->source, c->offset, c->line, c->column, c->text, c->length, c->ordinal);
            continue;
        }
        case LM_G_scope:
            made = g->scopes[scope++] = lm_structure(e, e->structure_type, frame, *word++);
            break;
        case LM_G_structure:
            made = lm_structure(e, g->types[word[0]], frame, word[1]);
            if (word[1]) opened = (Lmx *)made;
            word += 2;
            break;
        case LM_G_word:
            made = lm_record(e, e->name_type, 0, 1, NULL);
            break;
        case LM_G_value: {
            const LmGraphValue *value = &g->values[word[1]];
            made = lm_record(e, g->types[word[0]], value->size, value->alignment, value->data);
            word += 2;
            break;
        }
        case LM_G_absent:
            made = lm_record(e, g->types[*word++], 0, 1, NULL);
            break;
        case LM_G_array: {
            const LmGraphArray *array = &g->arrays[word[1]];
            made = lm_array(e, g->types[word[0]], frame, array->count, array->element, array->alignment, array->data,
                            array->flexible);
            word += 2;
            break;
        }
        case LM_G_string_pointer: {
            const LmGraphArray *array = &g->arrays[word[2]];
            void *bytes = lm_record(e, g->types[word[0]], array->count * array->element, array->alignment, array->data);
            made = lm_record(e, g->types[word[1]], sizeof bytes, LM_ALIGN(void *), &bytes);
            word += 3;
            break;
        }
        default:
            lm_fail("unknown graph operation");
        }
        slot = &frame->storage[g->at[depth]++];
        *slot = made;
        if (operation == LM_G_word) lm_name_at(e, slot, g->names[*word++]);
        if (opened) {
            ++depth;
            g->frames[depth] = opened;
            g->at[depth] = 0;
        } else {
            while (depth && g->at[depth] == g->frames[depth]->length) --depth;
        }
    }
}
'''


def _deepest(operations: list[tuple]) -> int:
    """The number of Structures open at once as lm_graph_run reads them; every one is filled by its end."""
    open_slots: list[int] = []
    deepest = 0
    for operation in operations:
        if operation[0] in _NOT_FILLING:
            assert not open_slots or operation[0] in ('name', 'square_name', 'fixed_square_name', 'comment'), 'a Structure of the graph is left unfilled'
            continue
        if open_slots:
            open_slots[-1] -= 1
        if operation[0] == 'structure' and operation[2]:
            open_slots.append(operation[2])
            if len(open_slots) > deepest:
                deepest = len(open_slots)
        else:
            while open_slots and not open_slots[-1]:
                open_slots.pop()
    assert not open_slots, 'a Structure of the graph is left unfilled'
    return deepest


def _validate_name_plan(making, contents, root_count):
    """Prove slot/name uniqueness in the already emitted plan, without walking source again."""
    scopes = []
    frame = [0, root_count, 0]
    stack = [frame]
    next_id = 1
    last = None
    last_kind = None
    names = set()
    structures = set()
    square_count = 0
    for operation in chain(making, contents):
        kind = operation[0]
        if kind == 'segment':
            if len(stack) != 1:
                raise BootstrapError('graph plan leaves a Structure unfinished')
            selected = operation[1]
            if selected == 0:
                frame = [0, root_count, 0]
            elif 0 < selected <= len(scopes):
                owner, count = scopes[selected - 1]
                frame = [owner, count, 0]
            else:
                raise BootstrapError('graph plan refers to an unknown scope')
            stack = [frame]
            last = None
            last_kind = None
            continue
        if kind == 'slot':
            if len(stack) != 1 or not 0 <= operation[1] < stack[0][1]:
                raise BootstrapError('graph plan slot is outside its owner')
            stack[0][2] = operation[1]
            last = None
            last_kind = None
            continue
        if kind in ('comment', 'document_comment'):
            continue
        if kind in ('name', 'square_name', 'fixed_square_name'):
            if last is None or last in names:
                raise BootstrapError('graph plan names an absent or already named slot')
            if kind in ('square_name', 'fixed_square_name') and last_kind != 'structure':
                raise BootstrapError('graph plan square NAME has no Structure slot')
            names.add(last)
            square_count += kind in ('square_name', 'fixed_square_name')
            continue
        if kind not in ('scope', 'structure', 'word', 'value', 'absent', 'array', 'string_pointer'):
            raise BootstrapError('graph plan has an unsupported operation')
        owner, count, index = stack[-1]
        if index >= count:
            raise BootstrapError('graph plan slot is outside its owner')
        stack[-1][2] += 1
        last = (owner, index)
        last_kind = kind
        if last in names or last in structures:
            raise BootstrapError('graph plan overwrites a named or structural slot')
        if kind == 'word':
            if last in names:
                raise BootstrapError('graph plan names an already named slot')
            names.add(last)
        if kind in ('scope', 'structure'):
            structures.add(last)
            child = next_id
            next_id += 1
            length = operation[1] if kind == 'scope' else operation[2]
            if kind == 'scope':
                scopes.append((child, length))
            elif length:
                stack.append([child, length, 0])
                continue
        while len(stack) > 1 and stack[-1][2] == stack[-1][1]:
            stack.pop()
    if len(stack) != 1:
        raise BootstrapError('graph plan leaves a Structure unfinished')
    return square_count


def _rows(declaration: str, rows: list[str], empty: str) -> str:
    """A static table; C has no empty one, so one without rows holds the row `empty`."""
    return f'{declaration} = {{\n' + ''.join(f'    {row},\n' for row in rows or [empty]) + '};'


_WORDS_PER_LINE = 24


_CODES = {name: code for code, name in enumerate(_OPERATIONS)}


def _encoded(operations: list[tuple]) -> list[int]:
    """The operations as the table's words: each operation's code, then its operands."""
    words: list[int] = []
    for operation in operations:
        words.append(_CODES[operation[0]])
        words.extend(operation[1:])
    return words


def _words(name: str, operations: list[tuple]) -> str:
    """The table as assembler data: `.long` values in one __asm__ block of the same C file.

    C initializers of this size cost much of the compile time of a case (base: 4.5 MB of numbers; 24.8 s to 20.1 s
    of ASan compile with this form). The C file stays standalone. __asm__ is a GNU extension that TinyCC accepts; the bootstrap compiles with TinyCC
    only (no GCC or Clang). check_graph_data.py compares the object's bytes with these words.
    """
    words = _encoded(operations)
    lines = [', '.join(str(number) for number in words[start:start + _WORDS_PER_LINE])
             for start in range(0, len(words), _WORDS_PER_LINE)]
    data = ''.join(f'    ".long {line}\\n"\n' for line in lines or ['0'])
    return (f'extern const uint32_t {name}[];\n'
            f'__asm__(".section .rodata\\n.balign 4\\n.globl {name}\\n{name}:\\n"\n'
            f'{data}'
            f'    ".text\\n");\n'
            f'static const size_t {name}_count = {len(words)};')


class GraphEmitter:
    """The source graph as the data of one loop: a list of operations, the TYPE and name tables they index and the
    pools of the constants they hold."""

    def __init__(self, program: Program, backend, *, capture_graph=False, entry=None, reach=False):
        if entry is not None and entry.program is not program:
            raise BootstrapError('graph entry does not belong to this translation')
        self.capture_graph = capture_graph
        self.entry = entry
        # reach: emit only the Structures the reached code takes (Backend.compile); otherwise the whole source graph
        self.reach = reach
        self.program = program
        self.backend = backend
        self.provenance = None
        self.graph_result = None
        self.uses_structural_names = None
        # the files the emitter visits (see _emit_once); the translator records them beside the closure manifest
        self.reached_sources = None
        self.top_sources = set()
        self.nested_places = {}
        self.nested_field_paths = {}
        self.visited_writes = set()
        self.current_scope = None
        self.scope_nodes = {}
        self._emitted = False
        # Only binding can decide that a written occurrence is a declaration.
        # Keep its source head as a Structure rather than replacing the head by
        # one field's value.  The token set detects unsupported nested paths.
        self.bound_fields = program.fields_by_occurrence
        self.bound_heads = ({owner for owner, _ in self.bound_fields}
                            | {owner for owner, _ in program.data_head_writes}
                            | {owner for owner, _ in program.code_head_writes})
        self.bound_tokens = set()
        self.bound_const_heads = {}
        for field in self.bound_fields.values():
            occurrence = field.occurrence
            if occurrence is not None and occurrence.owner.tokens:
                key = id(occurrence.owner.tokens[0])
                self.bound_tokens.add(key)
                if occurrence.owner.const:
                    previous = self.bound_const_heads.setdefault(key, occurrence.owner)
                    if previous is not occurrence.owner:
                        raise BootstrapError('ambiguous const TYPE-head occurrence', occurrence.owner.tokens[0])
        self.operations: list[tuple] = []
        self.types: dict[str, int] = {'e->structure_type': 0}
        self.values: dict[tuple[str, str], int] = {}      # (C type, initializer) of a record
        self.data: dict[tuple[str, str], str] = {}        # (C type, initializer) of the elements of Arrays
        self.arrays: dict[tuple, int] = {}                # (data, C type, count, flexible)
        self.comment_rows: list[str] = []
        self.structure_types: dict[str, str] = {}         # the TYPE of a kind of Structure, once registered
        self.comments: dict[int, list[tuple[SourceComment, int, int]]] = {}
        self.document_comments: list[tuple[SourceComment, int, int]] = []
        # where each comment of the sources stands in the retained statements is the program's, not the entry's
        anchors = program.comment_anchors
        if anchors is None:
            self._anchor_comments()
            program.comment_anchors = (self.comments, self.document_comments)
        else:
            self.comments, self.document_comments = anchors

    def _anchor_comments(self) -> None:
        """Tie annotations to retained occurrences without adding DATA fields.

        A multiline statement owns its internal comments. Other standalone
        comments precede the next occurrence, or follow the document's final
        occurrence. Closing-fence comments stay with the closed occurrence.
        Original coordinates and order remain available for source printing.
        """
        ordinal = 0
        for filename in self.program.files:
            statements: list[Statement] = []

            def collect(nodes: list[Statement]) -> None:
                for node in nodes:
                    statements.append(node)
                    collect(written_body(node))

            collect(self.program.source_statements[filename])
            statements.sort(key=lambda node: (node.line, node.column))
            first_lines = [node.line for node in statements]
            last_lines = [max(token.line + len(re.findall(r'\r\n|\r|\n', token.text))
                              for token in node.tokens) for node in statements]
            trailer_owners: dict[int, Statement] = {}
            statement_lines = {token.line for node in statements for token in node.tokens}
            for node in statements:
                for token in node.trailers:
                    if token.line not in statement_lines:
                        trailer_owners[token.line] = node
            for comment in self.program.source_comments[filename]:
                node = trailer_owners.get(comment.line)
                placement = 2
                if node is None:
                    following = bisect_right(first_lines, comment.line)
                    previous = following - 1
                    if previous >= 0 and last_lines[previous] >= comment.line:
                        node, placement = statements[previous], 1
                    else:
                        if following < len(statements):
                            node, placement = statements[following], 0
                        elif statements:
                            node = statements[-1]
                annotation = (comment, placement, ordinal)
                if node is None:
                    self.document_comments.append(annotation)
                else:
                    self.comments.setdefault(id(node), []).append(annotation)
                ordinal += 1

    def comment(self, annotation: tuple[SourceComment, int, int], operation: str = 'comment') -> None:
        comment, placement, ordinal = annotation
        text = _quote(comment.text)
        self.operations.append((operation, len(self.comment_rows)))
        self.comment_rows.append(f'{{{placement}, {_quote(comment.source)}, {comment.offset}, {comment.line}, '
                                 f'{comment.column}, {text}, sizeof({text}) - 1, {ordinal}}}')

    def statement_comments(self, statement: Statement) -> None:
        for annotation in self.comments.get(id(statement), ()):
            self.comment(annotation)

    def type_index(self, expression: str) -> int:
        return self.types.setdefault(expression, len(self.types))

    def array(self, descriptor: str, native: str, initializer: str | None, count: int | None, flexible: int) -> None:
        self.operations.append(('array', self.type_index(descriptor), self.array_index(native, initializer, count, flexible)))

    def array_index(self, native: str, initializer: str | None, count: int | None, flexible: int = 0) -> int:
        """The row of the Array table for elements of C type `native`; count None: the length of a string literal."""
        data = '0'
        if initializer is not None:
            data = self.data.setdefault((native, initializer), f'lm_ga_{len(self.data)}')
        counted = f'sizeof({data}) / sizeof({native}) - 1' if count is None else str(count)
        return self.arrays.setdefault((data, native, counted, flexible), len(self.arrays))

    def value(self, descriptor: str, native: str, initializer: str) -> None:
        """A record of C type `native` holding the constant `initializer`."""
        index = self.values.setdefault((native, initializer), len(self.values))
        self.operations.append(('value', self.type_index(descriptor), index))

    def structure(self, count: int, kind: str = 'Structure') -> None:
        """A Structure of `count` slots, filled by the operations that follow."""
        descriptor = self.structure_types.get(kind)
        if descriptor is None:
            descriptor = self.structure_types[kind] = 'e->structure_type' if kind == 'Structure' else (
                self.backend.static_type(f'lm_type(e, {_quote(kind)}, sizeof(Lmx), LM_ALIGN(Lmx))'))
        self.operations.append(('structure', self.type_index(descriptor), count))

    def word(self, token: Token) -> None:
        self.operations.append(('word', self.backend.name_index(token.text)))

    def name(self, text: str) -> None:
        """Names the slot filled last."""
        self.operations.append(('name', self.backend.name_index(text)))

    def head_name(self, name) -> None:
        """Keep the complete written head in the common address -> name table."""
        if isinstance(name, str):
            self.name(name)
        elif name[0] == 'fixed_square':
            self.name('[' + name[2].text + name[1])
        else:
            self.name('[' + name[1])

    def number(self, token: Token) -> None:
        text = token.text
        if token.kind == 'char':
            native = 'wchar_t' if text.startswith('L') else 'int'
            self.numeric_record(text, native, 'typeCharacter')
            return native
        number = token.number
        # The literal was read once by the lexer; its type is chosen once, while translating, from the data model of the
        # target (numeric.literal_type). No comparison chain is left in the generated C.
        try:
            chosen = literal_type(number, self.backend.abi)
        except BootstrapError as error:
            raise BootstrapError(error.message, token) from None
        native = _NATIVE_NAME[chosen.name]
        if number.floating:
            self.numeric_record(text, native, 'typeHexFloat' if number.hexadecimal else 'typeDecimalFloat')
            return chosen.name
        family = 'typeHex' if number.hexadecimal else 'typeOctal' if number.octal else 'typeDecimal'
        self.numeric_record(text, native, family)
        return chosen.name

    def numeric_record(self, spelling: str, native: str, family: str) -> None:
        primitive = {'unsigned int': 'uint', 'unsigned long': 'ulong',
                     'long long': 'longlong', 'unsigned long long': 'ulonglong',
                     'long double': 'ldouble'}.get(native, native)
        base = self.backend.type_ref(Type('scalar', primitive))
        descriptor = self.backend.static_type(f'lm_type_target(e, {_quote(family)}, sizeof({native}), LM_ALIGN({native}), {base})')
        self.value(descriptor, native, f'({native})({spelling})')

    def item(self, item: _Item, parent=None, slot=0, context=None, path=None, in_const=False):
        """One emitted slot, with its provenance recorded in the same traversal."""
        if item.kind == 'Frame' and id(item.first) in self.bound_tokens:
            head = self.bound_const_heads.get(id(item.first))
            if not in_const or head is None or path is None:
                raise BootstrapError('nested bound TYPE head needs occurrence-aware graph emission', item.first)
            node = self.inline_head(head, parent, slot, context, path=path, nested_const=True)
            return node, ''.join(token.text for token in head.tokens[:head_colon(head.tokens)])
        node = None
        source = self.provenance.rows[parent - 1]['file'] if self.provenance is not None and parent is not None else None
        if source is not None:
            if item.kind == 'folded':
                value = str(item.value.value)
                node = self.provenance.add(source, parent, slot, 'record', head=value,
                                           type_='scalar:' + item.value.type.name,
                                           value=value, context=context, tokens=item.value.written)
            elif item.kind == 'atom':
                node = self.provenance.add(source, parent, slot, 'leaf', type_=item.value.kind,
                                           value=item.value.text, context=context, tokens=(item.value,))
            else:
                node = self.provenance.add(source, parent, slot, 'structure', type_=item.kind,
                                           context=context, tokens=item.bounds or ())
        if item.kind == 'folded':
            assert isinstance(item.value, _Folded)
            type_ = item.value.type
            native = self.backend.ctype(type_)
            self.value(self.backend.type_ref(type_), native,
                       f'({native})({_integer_c_literal(item.value.value, type_)})')
            self.name(str(item.value.value))
            return node, ''.join(t.text for t in item.value.written)
        if item.kind != 'atom':
            self.structure(len(item.children), item.kind)
            written = []
            for index, child in enumerate(item.children):
                child_path = path + (index,) if path is not None else None
                child_const = in_const or (item.kind == 'Frame' and item.first is not None
                                            and item.first.text == 'const' and index == 1)
                child_node, text = self.item(child, node, index, context, child_path, child_const)
                written.append(text)
                if index == 0 and node is not None and item.kind == 'Frame':
                    self.provenance.rows[node - 1]['head'] = text
            return node, ''.join(written)
        token = item.value
        assert isinstance(token, Token)
        if token.kind in ('name', 'op'):
            self.word(token)
        elif token.kind in ('number', 'char'):
            target_type = self.number(token)
            if node is not None:
                self.provenance.rows[node - 1]['numeric_target'] = target_type
            self.name(token.text)
        elif token.kind == 'string':
            native = 'wchar_t' if token.text.startswith('L') else 'char'
            element = self.backend.static_type(f'lm_type(e, {_quote(native)}, sizeof({native}), LM_ALIGN({native}))')
            extent = f'(sizeof({token.text}) / sizeof({native}) - 1)'
            descriptor = self.backend.static_type(f'lm_array_type(e, {element}, 1, (const size_t[]){{{extent}}})')
            self.array(descriptor, native, token.text, None, 0)
        else:
            raise BootstrapError('unsupported graph atom', token)
        return node, token.text

    def terminal(self, field: Field) -> bool:
        """Fills the slot of a field that is a record, named by it; False, with nothing written, where it is a tree."""
        typ = field.type
        self.terminal_catalogue_value = None
        self.terminal_catalogue_error = None
        if typ.kind == 'array':
            return self.array_terminal(field)
        if not self.backend.terminal(field):
            return False
        descriptor = self.backend.type_ref(typ)
        if field.init is None:
            absent = self.backend.static_type(f'lm_absent_type(e, {descriptor})')
            self.operations.append(('absent', self.type_index(absent)))
        elif typ.kind == 'pointer' and bare(field.init).kind == 'string':
            self.terminal_catalogue_value = bare(field.init).value
            self.string_pointer(field)
        else:
            native = self.backend.ctype(typ)
            if typ.kind == 'pointer' and self.backend.address_value(bare(field.init)) is None:
                # Backend.terminal admits a pointer value only as a non-negative numeric address that fits (PORT.md decision 7)
                raise BootstrapError('a value given to a pointer is a record only as a numeric address', field.node.tokens[0])
            folded = folded_field_fact(field)
            value = _integer_c_literal(folded.value, folded.type) if folded is not None else self.backend.literal_expr(field.init)
            literal = bare(field.init)
            self.terminal_catalogue_value = (str(folded.value) if folded is not None else
                '-' + bare(literal.args[0]).value if literal.kind == 'unary' and literal.value == '-' else
                literal.value if literal.kind in ('number', 'char', 'string') else None)
            if self.terminal_catalogue_value is None:
                self.terminal_catalogue_error = BootstrapError('catalogue terminal value projection is not supported', literal.token)
            if value is None:
                raise BootstrapError('terminal graph field needs a literal', field.node.tokens[0])
            # an address record holds the numeric value through uintptr_t, so no integer-to-pointer cast is warned
            cast = f'({native})(uintptr_t)' if typ.kind == 'pointer' else f'({native})'
            self.value(descriptor, native, f'{cast}({value})')
        self.name(field.name)
        return True

    def string_pointer(self, field: Field) -> None:
        """A string given to a pointer (the record rule of 8 December): a [n]char array in the arena, whose TYPE stands right
        before its bytes, and the pointer record whose value is the address of those bytes. The bytes come from the C literal
        without its NUL, so the count is the string's length. The array's length is fixed; its contents are writable."""
        typ = field.type
        literal = bare(field.init).value
        native = self.backend.ctype(typ.target)
        count = string_length(literal, abi=self.backend.abi)
        array_type = self.backend.type_ref(Type('array', '', typ.target, (count,)))
        self.operations.append(('string_pointer', self.type_index(array_type), self.type_index(self.backend.type_ref(typ)),
                                self.array_index(native, literal, count)))

    def array_terminal(self, field: Field) -> bool:
        typ = field.type
        values = []
        initializer = None
        native = self.backend.ctype(typ.target)
        abi = getattr(self.backend, 'abi', None)
        maximum = (1 << abi.pointer_bits) - 1 if abi is not None else None
        flexible = int(any(axis is None for axis in typ.extent))
        if field.init is not None:
            if field.init.kind == 'string':
                if typ.target.kind != 'scalar' or typ.target.name not in ('char', 'wchar_t'):
                    return False
                count = string_length(field.init.value, wide=typ.target.name == 'wchar_t', abi=abi)
                try:
                    validate_count(typ, count, max_count=maximum)
                except BootstrapError:
                    return False     # a count the written extents do not admit is a tree: the translator refuses it
                self.array(self.backend.type_ref(typ), native, field.init.value, count, flexible)
                self.terminal_catalogue_value = field.init.value
                self.name(field.name)
                return True
            if field.init.kind not in ('array', 'group'):
                return False
            try:
                elements = initializer_elements(typ, field.init, max_count=maximum)
            except BootstrapError:
                return False     # a region the TYPE does not admit is a tree: the translator refuses it
            for item in elements:
                value = self.backend.literal_expr(item)
                if value is None:
                    return False
                values.append(value)
        count = len(values) if field.init is not None else extent_count(typ, max_count=maximum)
        validate_count(typ, count, max_count=maximum)
        if values:
            initializer = f'{{{", ".join(values)}}}'
        self.array(self.backend.type_ref(typ), native, initializer, count, flexible)
        if self.capture_graph and field.init is not None:
            # The leaf carries the admitted elements in storage order. Its TYPE
            # retains the axes. Preserve the spelling of a single grouped literal.
            literal = bare(field.init)
            self.terminal_catalogue_value = (literal.value if literal.kind in ('number', 'char', 'string')
                                             else '[' + ' '.join(values) + ']')
        self.name(field.name)
        return True

    def statement(self, stmt: Statement, parent=None, slot=0, context=None, depth=0, path=None, in_const=False,
                  direct_if=False) -> None:
        """Emit one written slot and its source provenance together."""
        self.statement_comments(stmt)
        if id(stmt) in self.bound_heads:
            from syntax import single_declaration
            if single_declaration(stmt.tokens) is not None:
                occurrence = self.program.head_fields(stmt)[0]
                key = (id(stmt), occurrence.ordinal)
                field = self.bound_fields.get(key)
                first = None
                if depth and field is not None and field.physical_place is None:
                    typ = field.type
                    dense = (typ.kind == 'array' and field.init is None and isinstance(typ.target, Type)
                             and typ.target.kind == 'scalar'
                             and all(isinstance(axis, int) for axis in typ.extent))
                    if (not path or path[-1] != slot or self.current_scope is None
                            or not self.current_scope.is_method or field.scope is not self.current_scope
                            or field.occurrence is not occurrence or occurrence.owner is not stmt
                            or (typ.kind not in ('scalar', 'pointer') and not dense) or typ.const
                            or bound_head_write(self.program, key) is not None or key in self.nested_places):
                        raise BootstrapError('physical TYPE-head field place is not bound', occurrence.tokens[0])
                    # The surrounding statement is already writing this exact slot.
                    # A single declaration occupies it directly.
                    self.nested_places[key] = path
                    first = len(self.provenance.rows) + 1 if parent is not None else None
                self.head_field(occurrence, parent, slot, context)
                if first is not None:
                    self.provenance.occurrence(occurrence, self.current_scope, parent, first, slot)
                return
            self.inline_head(stmt, parent, slot, context, depth, path=path,
                             nested_const=in_const and stmt.const, direct_if=direct_if)
            return
        fields = self.program.statement_items.get(id(stmt))
        if fields is None:
            fields = self.program.statement_items[id(stmt)] = _items(stmt.tokens)
        children = written_body(stmt)
        if not children:
            node, _ = self.item(statement_item(stmt, fields), parent, slot, context, path, in_const)
            if node is not None and stmt.tokens:
                t = stmt.tokens[0]
                self.provenance.statement_nodes[(t.source, t.line, t.column)] = node
            return
        if len(fields) != 1 or fields[0].kind != 'Frame':
            raise BootstrapError('vertical source fields need a Frame in this bootstrap slice', stmt.tokens[0])
        frame = fields[0]
        body = frame.children[1]
        node = None
        if self.provenance is not None and parent is not None:
            node = self.provenance.add(stmt.source, parent, slot, 'structure', type_='Frame',
                                       context=context, tokens=stmt.tokens, statement=stmt)
        self.structure(2, 'Frame')
        _, head = self.item(frame.children[0], node, 0, context, path + (0,) if path is not None else None)
        if node is not None:
            self.provenance.rows[node - 1]['head'] = head
        body_node = (self.provenance.add(stmt.source, node, 1, 'structure', type_='Body', context=context,
                                         tokens=stmt.tokens) if node is not None else None)
        if body.children:
            self.structure(len(body.children) + 1, 'Body')
            for index, item in enumerate(body.children):
                self.item(item, body_node, index, context,
                          path + (1, index) if path is not None else None)
            self.structure(len(children))
            body_node = (self.provenance.add(stmt.source, body_node, len(body.children), 'structure',
                                             type_='Structure', context=context, tokens=stmt.tokens)
                         if body_node is not None else None)
        else:
            self.structure(len(children), 'Body')
        for index, child in enumerate(children):
            body_path = path + (1, len(body.children)) if path is not None and body.children else (
                path + (1,) if path is not None else None)
            child_const = in_const or bool(stmt.tokens and stmt.tokens[0].text == 'const')
            self.statement(child, body_node, index, context, depth + 1,
                           body_path + (index,) if body_path is not None else None, child_const,
                           bool(stmt.tokens and stmt.tokens[0].text == 'if'))

    def head_occurrences(self, stmt: Statement):
        return self.program.head_fields(stmt)

    def head_field(self, occurrence, parent=None, slot=0, context=None) -> None:
        key = (id(occurrence.owner), occurrence.ordinal)
        field = self.bound_fields.get(key)
        if bound_head_write(self.program, key) is not None:
            self.visited_writes.add(key)
            self.item(bound_write_item(self.program, occurrence), parent, slot, context)
            return
        if field is not None:
            if field.physical_place is None and key not in self.nested_places:
                raise BootstrapError('physical TYPE-head field place is not bound', occurrence.tokens[0])
            if self.terminal(field):
                if parent is not None:
                    from catalogue import type_text
                    node = self.provenance.add(occurrence.tokens[0].source, parent, slot, 'record', head=field.name,
                                               type_=type_text(field.type), value=self.terminal_catalogue_value,
                                               context=context, tokens=occurrence.tokens, field=field)
                    if self.terminal_catalogue_error is not None:
                        self.provenance.rows[node - 1]['catalogue_error'] = self.terminal_catalogue_error
            else:
                deferred = deferred_initializer(field)
                if deferred is None:
                    raise BootstrapError('non-terminal TYPE field graph emission is not supported', occurrence.tokens[0])
                operator, rhs_items = deferred
                self.structure(1 + len(rhs_items))
                self.name(field.name)
                node = (self.provenance.add(occurrence.tokens[0].source, parent, slot, 'structure',
                                            head=field.name, type_='Structure', context=context,
                                            tokens=occurrence.tokens, field=field) if parent is not None else None)
                self.word(operator)
                if node is not None:
                    self.provenance.add(operator.source, node, 0, 'leaf', type_=operator.kind,
                                        value=operator.text, context=context, tokens=(operator,))
                for index, item in enumerate(rhs_items, 1):
                    self.item(item, node, index, context)
            return
        if occurrence.expression is None or written_body(occurrence.statement):
            raise BootstrapError('nested TYPE-head occurrence needs source graph emission', occurrence.tokens[0])
        self.item(statement_item(occurrence.statement, _items(list(occurrence.tokens))), parent, slot, context)

    def inline_head(self, stmt: Statement, parent=None, slot=0, context=None, depth=0, *, path=None,
                    nested_const=False, direct_if=False):
        occurrences = self.program.head_fields(stmt)
        keys = [(id(stmt), occ.ordinal) for occ in occurrences]
        owner_layout = self.program.owner_layouts.get(id(self.current_scope))
        span = owner_layout.spans.get(id(stmt)) if owner_layout is not None else None
        qualified = span.qualified if span is not None else None
        if nested_const:
            from graph_provenance import NestedFieldPath
            if (not occurrences or path is None or self.current_scope is None or not stmt.const
                    or simple_head_name(stmt) is None):
                raise BootstrapError('const TYPE-head place is not supported', stmt.tokens[0])
            layout = []
            for index, occurrence in enumerate(occurrences):
                key = (id(stmt), occurrence.ordinal)
                field = self.bound_fields.get(key)
                if (field is None or field.occurrence is not occurrence or field.scope is not self.current_scope
                        or not field.type.const or key in self.nested_places
                        or bound_head_write(self.program, key) is not None):
                    raise BootstrapError('const TYPE-head occurrence is not bound', occurrence.tokens[0])
                layout.append((occurrence, field, None))
                self.nested_places[key] = (parent, slot, index)
                if key in self.backend.deferred_graph_fields:
                    self.nested_field_paths[key] = NestedFieldPath(self.current_scope, path + (index,), occurrence)
        elif all(key in self.program.head_occurrence_places for key in keys):
            layout = bound_head_layout(self.program, stmt, allow_square=True, allow_qualified=qualified is not None)
        else:
            if self.current_scope is None:
                raise BootstrapError('mixed or unbound TYPE-head field place is not supported', stmt.tokens[0])
            if (not occurrences or supported_head_name(stmt) is None or not self.current_scope.is_method
                    or depth == 0):
                raise BootstrapError('physical TYPE-head field place is not bound', stmt.tokens[0])
            layout = []
            for index, occurrence in enumerate(occurrences):
                key = (id(stmt), occurrence.ordinal)
                field, write = self.bound_fields.get(key), bound_head_write(self.program, key)
                if ((field is None) == (write is None) or key in self.program.head_occurrence_places
                        or (field is not None and (field.occurrence is not occurrence or field.scope is not self.current_scope))
                        or (write is not None and write[1] is not occurrence.expression)):
                    raise BootstrapError('mixed or unbound TYPE-head field place is not supported', occurrence.tokens[0])
                fixed = fixed_literal_square_head(stmt)
                if fixed is not None and (not direct_if or len(occurrences) != 1
                        or field is None or field.init is not None or field.type.kind != 'array'
                        or field.type.extent != (fixed[2].number.value,)
                        or not isinstance(field.type.target, Type) or field.type.target.kind != 'scalar'):
                    raise BootstrapError('fixed TYPE head is outside this graph slice', occurrence.tokens[0])
                layout.append((occurrence, field, None))
                self.nested_places[key] = (parent, slot, index)
        assert layout is not None
        if qualified is not None:
            prefix, separator, final = qualified
            written = ''.join(token.text for token in prefix)
            self.operations.append(('word', self.backend.name_index(written)))
            if parent is not None:
                self.provenance.add(stmt.source, parent, slot, 'leaf', type_='name', value=written,
                                    context=context, tokens=prefix)
            self.word(separator)
            if parent is not None:
                self.provenance.add(stmt.source, parent, slot + 1, 'leaf', type_=separator.kind,
                                    value=separator.text, context=context, tokens=(separator,))
            slot += 2
        self.structure(len(layout))
        head = final.text if qualified is not None else supported_head_name(stmt)
        self.head_name(head)
        spelling = (head if isinstance(head, str) else
                    '[' + (head[2].text if head[0] == 'fixed_square' else '') + head[1])
        source_tokens = stmt.tokens[len(prefix) + 1:] if qualified is not None else stmt.tokens
        node = (self.provenance.add(stmt.source, parent, slot, 'structure', head=spelling,
                                    type_='Structure', context=context, tokens=source_tokens, statement=stmt)
                if self.provenance is not None and parent is not None else None)
        commented = set()
        for index, (occurrence, field, place) in enumerate(layout):
            child = occurrence.statement
            if child is not stmt and id(child) not in commented:
                self.statement_comments(child)
                commented.add(id(child))
            first = len(self.provenance.rows) + 1 if node is not None else None
            self.head_field(occurrence, node, index, context)
            if first is not None:
                if len(self.provenance.rows) < first:
                    raise BootstrapError('graph occurrence produced no node', occurrence.tokens[0])
                self.provenance.occurrence(occurrence, self.current_scope, node, first, index)
        return node

    def emit(self) -> str:
        if self._emitted:
            raise BootstrapError('a graph emitter may build only once')
        self._emitted = True
        self.graph_result = None
        try:
            return self._emit_once()
        except BaseException:
            self.graph_result = None
            self.uses_structural_names = None
            raise
        finally:
            self.nested_places.clear()
            self.nested_field_paths.clear()
            self.visited_writes.clear()
            self.scope_nodes.clear()
            self.current_scope = None
            self.provenance = None

    def _emit_once(self) -> str:
        # The occurrence layout for nested heads is admitted while their
        # actual graph slot is written, not by a preliminary traversal.
        from graph_provenance import GraphProvenance
        self.graph_result = None
        self.nested_places = {}
        self.nested_field_paths = {}
        self.visited_writes = set()
        self.provenance = GraphProvenance(self.program, capture=self.capture_graph, entry=self.entry)
        scopes = self.program.scopes
        def scope_slot(scope):
            if scope.parent is None:
                return self.backend.root_indices[id(scope)]
            owner = self.program.owner_layouts.get(id(scope.parent))
            span = owner.spans.get(id(scope.node)) if owner is not None else None
            if span is None or span.width != 1:
                raise BootstrapError('physical scope place is not bound', scope.node.tokens[0])
            return span.first
        # Scope records are the physical owners used by making/fills. The
        # file wrapper belongs only to catalogue attribution, not the graph.
        source_indices = {}
        scope_nodes = {}
        if self.capture_graph:
            source_counts = {}
            for index, stmt in enumerate(self.backend.top_statements):
                local = source_counts.get(stmt.source, 0)
                source_indices[id(stmt)] = (index, local)
                source_counts[stmt.source] = local + 1
            for scope in scopes:
                src = scope.node.source
                if scope.parent is None:
                    runtime_slot, file_slot = source_indices[id(scope.node)]
                    parent_node = self.provenance.file_roots[src]
                    runtime_parent = 0
                else:
                    parent_node = scope_nodes[id(scope.parent)]
                    runtime_parent = parent_node
                    runtime_slot = file_slot = scope_slot(scope)
                context = 'CODE' if scope.is_method else 'DATA'
                name = simple_head_name(scope.node) if id(scope.node) in self.bound_heads else scope.name
                scope_nodes[id(scope)] = self.provenance.add(src, parent_node, file_slot, 'structure',
                    head=name, type_='Structure', context=context, tokens=scope.node.tokens, statement=scope.node,
                    runtime_parent=runtime_parent, runtime_slot=runtime_slot)
        self.scope_nodes = scope_nodes
        # One walk, in two phases. The emitted graph keeps the owners the emitted code names (lm_o_N), their
        # ancestors and the top-level statements: they are walked and emitted. Every other Structure is walked
        # afterwards only to make its refusals; its output is dropped and the backend state it touched is put back.
        keep = {}
        pending = deque()
        if not self.reach:
            # the whole source graph: the catalogue of the source and the graph of a direct emitter
            for scope in scopes:
                keep[id(scope)] = scope
                pending.append(scope)
        def keep_with_ancestors(scope):
            while scope is not None and id(scope) not in keep:
                keep[id(scope)] = scope
                pending.append(scope)
                scope = scope.parent
        for owner, _ in self.backend.owner_names.values():
            keep_with_ancestors(owner)
        seen = len(self.backend.owner_names)
        scope_ops, comment_ops = {}, {}
        top_ops = None
        while pending or top_ops is None:
            if pending:
                scope = pending.popleft()
                scope_ops[id(scope)] = self.walk_scope(scope, scope_nodes)
                if id(scope.node) in self.comments:
                    comment_ops[id(scope)] = self.walk_comments(scope)
            else:
                top_ops = self.walk_top(source_indices)
            for owner, _ in islice(self.backend.owner_names.values(), seen, None):
                keep_with_ancestors(owner)
            seen = len(self.backend.owner_names)
        kept = [scope for scope in scopes if id(scope) in keep]
        # The files the emitter visits: the Structures it keeps (their owners and ancestors, which the emitted code names)
        # and the top-level statements it emits. Their text reaches the emitted C.
        self.reached_sources = {scope.node.source for scope in kept} | self.top_sources
        kept_position = {id(scope): index for index, scope in enumerate(kept)}
        def placed(scope):
            return (kept_position[id(scope.parent)] + 1 if scope.parent else 0), scope_slot(scope)
        # the source Structures themselves, made before the owners and the requirements
        self.operations = []
        for scope in kept:
            parent, index = placed(scope)
            count = (len(bound_head_layout(self.program, scope.node, allow_square=True)) if id(scope.node) in self.bound_heads
                     else self.program.owner_layouts[id(scope)].count)
            self.operations += [('segment', parent), ('slot', index), ('scope', count)]
            self.name(scope.name)
        making = self.operations
        # then the comments of the Structures, the other root statements, the contents and the document's comments
        self.operations = []
        for scope in kept:
            if id(scope) in comment_ops:
                parent, index = placed(scope)
                self.operations += [('segment', parent), ('slot', index)]
                self.operations += comment_ops[id(scope)]
        self.operations.append(('segment', 0))
        self.operations += top_ops
        contents = self.operations
        for scope in kept:
            if scope_ops.get(id(scope)):
                contents += [('segment', kept_position[id(scope)] + 1), *scope_ops[id(scope)]]
        self.operations = []
        for annotation in self.document_comments:
            self.comment(annotation, 'document_comment')
        document = self.operations
        # the other Structures: their refusals are made here, and what the walk put into the backend is taken back
        state = self.backend_state()
        for scope in scopes:
            if id(scope) not in keep:
                self.walk_scope(scope, scope_nodes)
                if id(scope.node) in self.comments:
                    self.walk_comments(scope)
        self.restore_backend_state(state)
        validate_bound_head_writes(self.program, self.nested_places)
        expected = set(self.program.data_head_writes) | set(self.program.code_head_writes)
        if expected != self.visited_writes:
            raise BootstrapError('physical head write place is not bound')
        self.backend.graph_scopes = kept
        code = self.render(making, contents + document)
        self.graph_result = self.provenance.finish(self.backend.abi, self.nested_field_paths)
        return code

    def walk_scope(self, scope, scope_nodes):
        """The operations of one Structure's contents: its TYPE head, or the statements of its written body."""
        self.current_scope = scope
        context = 'CODE' if scope.is_method else 'DATA'
        scope_node = scope_nodes.get(id(scope))
        self.operations = []
        if id(scope.node) in self.bound_heads:
            commented = set()
            layout = bound_head_layout(self.program, scope.node, allow_square=True)
            assert layout is not None
            for occurrence, field, place in layout:
                statement = occurrence.statement
                if id(statement) in self.program.by_node:
                    raise BootstrapError('nested scope in a bound TYPE head needs occurrence slot mapping',
                                         statement.tokens[0])
                if place.owner is not scope or place.container_slot is not None:
                    raise BootstrapError('physical TYPE-head owner is not the source scope', occurrence.tokens[0])
                self.operations.append(('slot', place.field_slot))
                if statement is not scope.node and id(statement) not in commented:
                    self.statement_comments(statement)
                    commented.add(id(statement))
                first = len(self.provenance.rows) + 1 if scope_node is not None else None
                self.head_field(occurrence, scope_node, place.field_slot, context)
                if first is not None:
                    if len(self.provenance.rows) < first:
                        raise BootstrapError('graph occurrence produced no node', occurrence.tokens[0])
                    self.provenance.occurrence(occurrence, scope, scope_node, first, place.field_slot)
        else:
            owner_layout = self.program.owner_layouts[id(scope)]
            for statement in written_body(scope.node):
                span = owner_layout.spans[id(statement)]
                ordinal = span.first
                if id(statement) not in self.program.by_node:
                    if id(statement) in self.bound_heads:
                        for occurrence in self.program.head_fields(statement):
                            key = (id(statement), occurrence.ordinal)
                            if bound_head_write(self.program, key) is not None and key not in self.program.head_occurrence_places:
                                role = 'CODE' if key in self.program.code_head_writes else 'DATA'
                                raise BootstrapError(f'physical {role}-head write place is not bound', occurrence.tokens[0])
                        layout = bound_head_layout(self.program, statement, allow_square=True,
                                                   allow_qualified=span.qualified is not None)
                        place = layout[0][2]
                        single = single_declaration(statement.tokens) is not None
                        if (place.owner is not scope or (single and (place.container_slot is not None or place.field_slot != ordinal))
                                or (not single and place.container_slot != ordinal + span.width - 1)):
                            raise BootstrapError('physical TYPE-head container does not match source slot',
                                                 statement.tokens[0])
                    self.operations.append(('slot', ordinal))
                    self.statement(statement, scope_node, ordinal, context, path=(ordinal,))
        return self.operations

    def walk_comments(self, scope):
        self.operations = []
        self.statement_comments(scope.node)
        return self.operations

    def walk_top(self, source_indices):
        self.operations = []
        for index, statement in enumerate(self.backend.top_statements):
            if id(statement) not in self.program.by_node:
                if id(statement) in self.bound_heads:
                    raise BootstrapError('top-level TYPE-head graph place is not supported', statement.tokens[0])
                self.operations.append(('slot', index))
                self.top_sources.add(statement.source)
                if self.capture_graph:
                    file_index = source_indices[id(statement)][1]
                    self.statement(statement, self.provenance.file_roots[statement.source], file_index, None)
                    token = statement.tokens[0]
                    node_id = self.provenance.statement_nodes[(token.source, token.line, token.column)]
                    node = self.provenance.rows[node_id - 1]
                    node['runtime_parent'] = 0
                    node['runtime_slot'] = index
                else:
                    self.statement(statement)
        return self.operations

    def backend_state(self):
        """The containers the check-only walk may fill and that the output is made from: those of the backend and
        of its requirement table, and the output tables of this emitter (TYPEs, values, arrays, comments). Copied,
        so that the walk can be taken back."""
        state = []
        for holder in (self.backend, self.backend.requirements):
            for value in vars(holder).values():
                if isinstance(value, (dict, list, set)):
                    state.append((value, type(value)(value)))
        for name in ('types', 'values', 'data', 'arrays', 'comment_rows', 'structure_types'):
            value = getattr(self, name)
            state.append((value, type(value)(value)))
        return state

    def restore_backend_state(self, state):
        for container, copied in state:
            if isinstance(container, list):
                container[:] = copied
            else:
                container.clear()
                container.update(copied)

    def render(self, making: list[tuple], contents: list[tuple]) -> str:
        self.uses_structural_names = None
        depth = max(_deepest(making), _deepest(contents)) + 1
        has_square = False
        operations = _OPERATIONS[:-2]
        enum = 'enum { ' + ', '.join('LM_G_' + name for name in operations) + ' };'
        graph_run = _GRAPH_RUN
        output = [enum, graph_run]
        output += [f'static {native} lm_gv_{index} = {initializer};'
                   for (native, initializer), index in self.values.items()]
        output += [f'static {native} {data}[] = {initializer};'
                   for (native, initializer), data in self.data.items()]
        output.append(_rows('static const LmGraphValue lm_graph_values[]',
                            [f'{{&lm_gv_{index}, sizeof lm_gv_{index}, LM_ALIGN({native})}}'
                             for (native, _), index in self.values.items()], '{0, 0, 0}'))
        output.append(_rows('static const LmGraphArray lm_graph_arrays[]',
                            [f'{{{data}, {count}, sizeof({native}), LM_ALIGN({native}), {flexible}}}'
                             for data, native, count, flexible in self.arrays], '{0, 0, 0, 0, 0}'))
        output.append(_rows('static const LmGraphComment lm_graph_comments[]', self.comment_rows,
                            '{0, 0, 0, 0, 0, 0, 0, 0}'))
        output.append(_words('lm_graph_scope_code', making))
        output.append(_words('lm_graph_code', contents))
        output.append(f'static Lmx *lm_graph_frames[{depth}];\nstatic size_t lm_graph_at[{depth}];')
        shared = 'lm_graph_scopes, lm_graph_frames, lm_graph_at'
        types = ', '.join(self.types)
        output.append(f'''static void lm_build_graph(LmContext *e) {{
    lm_names_init(e);
    e->root = lm_structure(e, e->structure_type, NULL, {len(self.backend.top_statements)});
    {{
        const LmGraphData data = {{0, lm_names, 0, 0, 0, {shared}}};
        lm_graph_run(e, &data, lm_graph_scope_code, lm_graph_scope_code_count);
    }}
    lm_owners_init(e);
    lm_prepare_requirements(e);
    {{
        const TypeRef types[] = {{{types}}};
        const LmGraphData data = {{types, lm_names, lm_graph_values, lm_graph_arrays, lm_graph_comments, {shared}}};
        lm_graph_run(e, &data, lm_graph_code, lm_graph_code_count);
    }}
}}''')
        result = '\n\n'.join(output)
        self.uses_structural_names = has_square
        return result
