"""Generate constructors for the one retained source graph.

The emitter does not evaluate initializers.  A Frame's physical projection is an
ordinary two-field Lmx: its written head expression and its written body.  Round
groups, square groups and paths have ordinary Lmx projections as well.  This is
source structure, not an instruction stream; no executor consumes these helpers.
"""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass, field
import re

from model import Field, Program, Scope, Type
from arrays import extent_count, initializer_elements, string_length, validate_count
from numeric import literal_type
from syntax import (BootstrapError, Expr, SourceComment, Statement, Token,
                    bare, closing, head_end, region_segments, short_body, source_comments)


def _quote(text: str) -> str:
    return '"' + ''.join(
        '\\' + chr(byte) if byte in (34, 92) else chr(byte) if 32 <= byte < 127
        else '\\%03o' % byte for byte in text.encode('utf-8')) + '"'


_NATIVE_NAME = {'int': 'int', 'uint': 'unsigned int', 'long': 'long', 'ulong': 'unsigned long',
                'longlong': 'long long', 'ulonglong': 'unsigned long long',
                'float': 'float', 'double': 'double', 'ldouble': 'long double'}


@dataclass
class _Item:
    kind: str
    value: str | Token | None = None
    children: list['_Item'] = field(default_factory=list)
    first: Token | None = None   # a Frame: the first token of its head, which is its declaration's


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
                                children=_items(tokens[index + 1:end])))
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
                                children=_items(tokens[index + 1:close])))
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


class GraphEmitter:
    def __init__(self, program: Program, backend):
        self.program = program
        self.backend = backend
        # the declarations the analysis knows, by the first token of their head: wherever one is written, it projects
        # as its value record
        self.declared = {id(item.node.tokens[0]): item for item in program.fields_by_node.values()}
        self.lines: list[str] = []
        self.sequence = 0
        self.comments: dict[int, list[tuple[SourceComment, int, int]]] = {}
        self.document_comments: list[tuple[SourceComment, int, int]] = []
        self._anchor_comments()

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
            for comment in source_comments(self.program.source_texts[filename], filename):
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

    def comment(self, annotation: tuple[SourceComment, int, int], parent: str, index: str) -> None:
        comment, placement, ordinal = annotation
        text = _quote(comment.text)
        self.line(f'lm_comment(e, {parent}, {index}, {placement}, {_quote(comment.source)}, '
                  f'{comment.offset}, {comment.line}, {comment.column}, {text}, '
                  f'sizeof({text}) - 1, {ordinal});')

    def statement_comments(self, statement: Statement, target: str, parent: str) -> None:
        index = re.search(r'\[([0-9]+)\]$', target)
        assert index is not None, 'a source occurrence must occupy an ordinary field'
        for annotation in self.comments.get(id(statement), ()):
            self.comment(annotation, parent, index[1])

    def line(self, text: str) -> None:
        self.lines.append('    ' + text)

    def temp(self, stem: str = 'g') -> str:
        self.sequence += 1
        return f'lm_{stem}_{self.sequence}'

    def structure(self, target: str, parent: str, count: int, kind: str = 'Structure') -> str:
        var = self.temp()
        type_ref = 'e->structure_type' if kind == 'Structure' else (
            self.backend.static_type(f'lm_type(e, {_quote(kind)}, sizeof(Lmx), LM_ALIGN(Lmx))'))
        self.line(f'Lmx *{var} = lm_structure(e, {type_ref}, {parent}, {count});')
        self.line(f'{target} = {var};')
        return var

    def word(self, token: Token, target: str) -> None:
        self.line(f'{target} = lm_record(e, e->name_type, 0, 1, NULL);')
        self.name(target, token.text)

    def name(self, target: str, text: str) -> None:
        self.line(f'lm_name_at(e, &{target}, {self.backend.static_name(text)});')

    def number(self, token: Token, target: str) -> None:
        text = token.text
        if token.kind == 'char':
            self.numeric_record(text, 'wchar_t' if text.startswith('L') else 'int', 'typeCharacter', target)
            return
        number = token.number
        # The literal was read once by the lexer; its type is chosen once, while translating, from the data model of the
        # target (numeric.literal_type). No comparison chain is left in the generated C.
        try:
            chosen = literal_type(number, self.backend.abi)
        except BootstrapError as error:
            raise BootstrapError(error.message, token) from None
        native = _NATIVE_NAME[chosen.name]
        if number.floating:
            self.numeric_record(text, native, 'typeHexFloat' if number.hexadecimal else 'typeDecimalFloat', target)
            return
        family = 'typeHex' if number.hexadecimal else 'typeOctal' if number.octal else 'typeDecimal'
        self.numeric_record(text, native, family, target)

    def numeric_record(self, spelling: str, native: str, family: str, target: str) -> None:
        var = self.temp('value')
        self.line(f'{native} {var} = ({native})({spelling});')
        primitive = {'unsigned int': 'uint', 'unsigned long': 'ulong',
                     'long long': 'longlong', 'unsigned long long': 'ulonglong',
                     'long double': 'ldouble'}.get(native, native)
        base = self.backend.type_ref(Type('scalar', primitive))
        descriptor = self.backend.static_type(f'lm_type_target(e, {_quote(family)}, sizeof({native}), LM_ALIGN({native}), {base})')
        self.line(f'{target} = lm_record(e, {descriptor}, sizeof({var}), LM_ALIGN({native}), &{var});')

    def item(self, item: _Item, target: str, parent: str) -> None:
        if item.kind == 'Frame':
            declared = self.declared.get(id(item.first))
            if declared is not None and self.terminal(declared, target, parent):
                return
        if item.kind != 'atom':
            node = self.structure(target, parent, len(item.children), item.kind)
            for index, child in enumerate(item.children):
                self.item(child, f'{node}->storage[{index}]', node)
            return
        token = item.value
        assert isinstance(token, Token)
        if token.kind in ('name', 'op'):
            self.word(token, target)
        elif token.kind in ('number', 'char'):
            self.number(token, target)
        elif token.kind == 'string':
            native = 'wchar_t' if token.text.startswith('L') else 'char'
            var = self.temp('text')
            self.line(f'{native} {var}[] = {token.text};')
            length = f'(sizeof({var}) / sizeof({native}) - 1)'
            element = self.backend.static_type(f'lm_type(e, {_quote(native)}, sizeof({native}), LM_ALIGN({native}))')
            # the extent of the literal as a constant, for the TYPE made at the start
            extent = f'(sizeof({token.text}) / sizeof({native}) - 1)'
            descriptor = self.backend.static_type(f'lm_array_type(e, {element}, 1, (const size_t[]){{{extent}}})')
            self.line(f'{target} = lm_array(e, {descriptor}, {parent}, {length}, sizeof({native}), LM_ALIGN({native}), {var}, 0);')
        else:
            raise BootstrapError('unsupported graph atom', token)

    def terminal(self, field: Field, target: str, parent: str) -> bool:
        typ = field.type
        if typ.kind == 'array':
            return self.array_terminal(field, target, parent)
        if not self.backend.terminal(field):
            return False
        descriptor = self.backend.type_ref(typ)
        if field.init is None:
            absent = self.backend.static_type(f'lm_absent_type(e, {descriptor})')
            self.line(f'{target} = lm_record(e, {absent}, 0, 1, NULL);')
        elif typ.kind == 'pointer' and bare(field.init).kind == 'string':
            self.string_pointer(field, target)
        else:
            native = self.backend.ctype(typ)
            if typ.kind == 'pointer' and self.backend.address_value(bare(field.init)) is None:
                # Backend.terminal admits a pointer value only as a non-negative numeric address that fits (PORT.md decision 7)
                raise BootstrapError('a value given to a pointer is a record only as a numeric address', field.node.tokens[0])
            value = self.backend.literal_expr(field.init)
            if value is None:
                raise BootstrapError('terminal graph field needs a literal', field.node.tokens[0])
            var = self.temp('field')
            # an address record holds the numeric value through uintptr_t, so no integer-to-pointer cast is warned
            cast = f'({native})(uintptr_t)' if typ.kind == 'pointer' else f'({native})'
            self.line(f'{native} {var} = {cast}({value});')
            self.line(f'{target} = lm_record(e, {descriptor}, sizeof({var}), LM_ALIGN({native}), &{var});')
        self.name(target, field.name)
        return True

    def string_pointer(self, field: Field, target: str) -> None:
        """A string given to a pointer (the record rule of 8 December): a [n]char array in the arena, whose TYPE stands right
        before its bytes, and the pointer record whose value is the address of those bytes. The bytes come from the C literal
        without its NUL, so the count is the string's length. The array's length is fixed; its contents are writable."""
        typ = field.type
        literal = bare(field.init).value
        native = self.backend.ctype(typ.target)
        count = string_length(literal, abi=self.backend.abi)
        text = self.temp('text')
        self.line(f'{native} {text}[] = {literal};')
        array_type = Type('array', '', typ.target, (count,))
        value = self.temp('text_value')
        self.line(f'{native} *{value} = lm_record(e, {self.backend.type_ref(array_type)}, {count} * sizeof({native}), LM_ALIGN({native}), {text});')
        pointer = self.backend.ctype(typ)
        var = self.temp('field')
        self.line(f'{pointer} {var} = {value};')
        self.line(f'{target} = lm_record(e, {self.backend.type_ref(typ)}, sizeof({var}), LM_ALIGN({pointer}), &{var});')

    def array_terminal(self, field: Field, target: str, parent: str) -> bool:
        typ = field.type
        values = []
        data = 'NULL'
        native = self.backend.ctype(typ.target)
        abi = getattr(self.backend, 'abi', None)
        maximum = (1 << abi.pointer_bits) - 1 if abi is not None else None
        if field.init is not None:
            if field.init.kind == 'string':
                if typ.target.kind != 'scalar' or typ.target.name not in ('char', 'wchar_t'):
                    return False
                count = string_length(field.init.value, wide=typ.target.name == 'wchar_t', abi=abi)
                try:
                    validate_count(typ, count, max_count=maximum)
                except BootstrapError:
                    return False     # a count the written extents do not admit is a tree: the translator refuses it
                data = self.temp('text')
                self.line(f'{native} {data}[] = {field.init.value};')
                self.line(f'{target} = lm_array(e, {self.backend.type_ref(typ)}, {parent}, {count}, sizeof({native}), LM_ALIGN({native}), {data}, {int(any(axis is None for axis in typ.extent))});')
                self.name(target, field.name)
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
            data = self.temp('elements')
            self.line(f'{native} {data}[] = {{{", ".join(values)}}};')
        self.line(f'{target} = lm_array(e, {self.backend.type_ref(typ)}, {parent}, {count}, sizeof({native}), LM_ALIGN({native}), {data}, {int(any(axis is None for axis in typ.extent))});')
        self.name(target, field.name)
        return True

    def statement(self, stmt: Statement, target: str, parent: str) -> None:
        self.statement_comments(stmt, target, parent)
        field = self.program.fields_by_node.get(id(stmt))
        if field is not None and self.terminal(field, target, parent):
            return
        fields = _items(stmt.tokens)
        children = written_body(stmt)
        if children:
            if len(fields) != 1 or fields[0].kind != 'Frame':
                raise BootstrapError('vertical source fields need a Frame in this bootstrap slice', stmt.tokens[0])
            frame = fields[0]
            body = frame.children[1]
            wrapper = self.structure(target, parent, 2, 'Frame')
            self.item(frame.children[0], f'{wrapper}->storage[0]', wrapper)
            if body.children:
                contents = self.structure(f'{wrapper}->storage[1]', wrapper, len(body.children) + 1, 'Body')
                for index, item in enumerate(body.children):
                    self.item(item, f'{contents}->storage[{index}]', contents)
                block = self.structure(f'{contents}->storage[{len(body.children)}]', contents, len(children))
            else:
                block = self.structure(f'{wrapper}->storage[1]', wrapper, len(children), 'Body')
            for index, child in enumerate(children):
                self.statement(child, f'{block}->storage[{index}]', block)
        else:
            self.item(statement_item(stmt, fields), target, parent)

    def emit(self) -> str:
        output: list[str] = []
        functions = []
        for index, scope in enumerate(self.program.scopes):
            self.lines = []
            name = f'lm_fill_scope_{index}'
            functions.append(name)
            self.line(f'Lmx *scope = {self.backend.scope_ref(scope)};')
            for ordinal, statement in enumerate(written_body(scope.node)):
                if id(statement) not in self.program.by_node:
                    self.statement(statement, f'scope->storage[{ordinal}]', 'scope')
            output.append(f'static void {name}(LmContext *e) {{\n' + '\n'.join(self.lines) + '\n}')
        self.lines = []
        self.line('lm_names_init(e);')
        self.line(f'e->root = lm_structure(e, e->structure_type, NULL, {len(self.backend.top_statements)});')
        for scope in self.program.scopes:
            parent = self.backend.scope_walk(scope.parent) if scope.parent else 'e->root'
            index = scope.index if scope.parent else self.backend.root_indices[id(scope)]
            target = f'{parent}->storage[{index}]'
            self.line(f'{target} = lm_structure(e, e->structure_type, {parent}, {len(written_body(scope.node))});')
            self.name(target, scope.name)
        self.line('lm_owners_init(e);')
        self.line('lm_prepare_requirements(e);')
        for scope in self.program.scopes:
            parent = self.backend.scope_ref(scope.parent) if scope.parent else 'e->root'
            index = scope.index if scope.parent else self.backend.root_indices[id(scope)]
            self.statement_comments(scope.node, f'{parent}->storage[{index}]', parent)
        for index, statement in enumerate(self.backend.top_statements):
            if id(statement) not in self.program.by_node:
                self.statement(statement, f'e->root->storage[{index}]', 'e->root')
        for name in functions:
            self.line(f'{name}(e);')
        for annotation in self.document_comments:
            self.comment(annotation, 'e->root', 'SIZE_MAX')
        output.append('static void lm_build_graph(LmContext *e) {\n' + '\n'.join(self.lines) + '\n}')
        return '\n\n'.join(output)
