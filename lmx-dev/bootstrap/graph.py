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
from syntax import (BootstrapError, Expr, SourceComment, Statement, Token,
                    source_comments, split_top_level)


def _quote(text: str) -> str:
    return '"' + ''.join(
        '\\' + chr(byte) if byte in (34, 92) else chr(byte) if 32 <= byte < 127
        else '\\%03o' % byte for byte in text.encode('utf-8')) + '"'


@dataclass
class _Item:
    kind: str
    value: str | Token | None = None
    children: list['_Item'] = field(default_factory=list)


def _closing(tokens: list[Token], start: int) -> int:
    pairs = {'(': ')', '[': ']', '{': '}'}
    stack = [pairs[tokens[start].text]]
    for index in range(start + 1, len(tokens)):
        spelling = tokens[index].text
        if spelling in pairs:
            stack.append(pairs[spelling])
        elif spelling in pairs.values():
            if spelling != stack[-1]:
                raise BootstrapError('mismatched source region', tokens[index])
            stack.pop()
            if not stack:
                return index
    raise BootstrapError('unfinished source region', tokens[start])


def _head_end(tokens: list[Token], start: int) -> int:
    index = start
    while index < len(tokens) and tokens[index].text in ('@', '['):
        if tokens[index].text == '[':
            index = _closing(tokens, index) + 1
        else:
            index += 1
        if index < len(tokens) and tokens[index].text == '(':
            index = _closing(tokens, index) + 1
    if index >= len(tokens) or tokens[index].kind != 'name':
        # Prefix-only heads are ordinary written heads: @: p and []: value.
        return index if index > start else start
    index += 1
    while index < len(tokens):
        if tokens[index].text in ('\\', '.') and index + 1 < len(tokens) and tokens[index + 1].kind == 'name':
            index += 2
        elif tokens[index].text == '[':
            index = _closing(tokens, index) + 1
        else:
            break
    return index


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
            end = _closing(tokens, index)
            result.append(_Item('Square' if token.text == '[' else 'Group',
                                children=_items(tokens[index + 1:end])))
            index = end + 1
        else:
            result.append(_Item('atom', token))
            index += 1
    return result


def _items(tokens: list[Token]) -> list[_Item]:
    segments = split_top_level(tokens)
    if len(segments) > 1:
        if not segments[-1]:
            segments.pop()
        if any(not segment for segment in segments):
            raise BootstrapError('skipped source fields are outside the bootstrap subset', tokens[0])
        # A semicolon closes an open short form; otherwise its segments are
        # anonymous Structures. Preserve these written boundaries in the graph.
        result: list[_Item] = []
        for segment in segments:
            fields = _items(segment)
            depth, has_short = 0, False
            for token in segment:
                if token.text in ('(', '[', '{'):
                    depth += 1
                elif token.text in (')', ']', '}'):
                    depth -= 1
                elif depth == 0 and token.text in (':', ':='):
                    has_short = True
            result.extend(fields if has_short else [_Item('Group', children=fields)])
        return result
    result = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token.text == ',':
            index += 1
            continue
        end = _head_end(tokens, index)
        if end > index and end < len(tokens) and tokens[end].text in (':', '('):
            head = _Item('Head', children=_head_items(tokens[index:end]))
            if tokens[end].text == ':':
                result.append(_Item('Frame', children=[head, _Item('Body', children=_items(tokens[end + 1:]))]))
                return result
            close = _closing(tokens, end)
            result.append(_Item('Frame', children=[head, _Item('Body', children=_items(tokens[end + 1:close]))]))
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
            close = _closing(tokens, index)
            result.append(_Item('Group' if token.text == '(' else 'Square',
                                children=_items(tokens[index + 1:close])))
            index = close + 1
            continue
        if token.text in (')', ']', ':', '{', '}'):
            raise BootstrapError(f'unsupported source graph boundary {token.text!r}', token)
        result.append(_Item('atom', token))
        index += 1
    return result


class GraphEmitter:
    def __init__(self, program: Program, backend):
        self.program = program
        self.backend = backend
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
                    collect(node.children)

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
            f'lm_type(e, {_quote(kind)}, sizeof(Lmx), LM_ALIGN(Lmx))')
        self.line(f'Lmx *{var} = lm_structure(e, {type_ref}, {parent}, {count});')
        self.line(f'{target} = {var};')
        return var

    def word(self, token: Token, target: str) -> None:
        self.line(f'{target} = lm_record(e, e->name_type, 0, 1, NULL);')
        self.line(f'lm_name(e, &{target}, {_quote(token.text)});')

    def number(self, token: Token, target: str) -> None:
        text = token.text
        if token.kind == 'char':
            self.numeric_record(text, 'wchar_t' if text.startswith('L') else 'int', 'typeCharacter', target)
            return
        is_hex = text.lower().startswith('0x')
        floating = ('.' in text or 'p' in text.lower() if is_hex else '.' in text or 'e' in text.lower())
        if floating:
            native = 'float' if text[-1:] in 'fF' else 'long double' if text[-1:] in 'lL' else 'double'
            self.numeric_record(text, native, 'typeHexFloat' if is_hex else 'typeDecimalFloat', target)
            return
        suffix_match = re.search(r'[uUlL]+$', text)
        suffix = suffix_match.group().lower() if suffix_match else ''
        digits = text[:-len(suffix)] if suffix else text
        value = int(digits, 16 if is_hex else 8 if len(digits) > 1 and digits.startswith('0') else 10)
        if value > (1 << 64) - 1:
            raise BootstrapError('integer literal exceeds the bootstrap C99 integer profile', token)
        unsigned = 'u' in suffix
        long_count = suffix.count('l')
        decimal = not is_hex and not (len(digits) > 1 and digits.startswith('0'))
        choices = [('int', 'INT_MAX'), ('unsigned int', 'UINT_MAX'), ('long', 'LONG_MAX'),
                   ('unsigned long', 'ULONG_MAX'), ('long long', 'LLONG_MAX'), ('unsigned long long', 'ULLONG_MAX')]
        if long_count == 1:
            choices = choices[2:]
        elif long_count == 2:
            choices = choices[4:]
        if unsigned:
            choices = [(typ, maximum) for typ, maximum in choices if typ.startswith('unsigned')]
        elif decimal:
            choices = [(typ, maximum) for typ, maximum in choices if not typ.startswith('unsigned')]
        family = 'typeHex' if is_hex else 'typeOctal' if not decimal else 'typeDecimal'
        for index, (native, maximum) in enumerate(choices):
            self.line(f'{"if" if index == 0 else "else if"} ({value}ULL <= (uintmax_t){maximum}) {{')
            self.numeric_record(text, native, family, target)
            self.line('}')
        self.line('else lm_fail("integer literal does not fit the target C profile");')

    def numeric_record(self, spelling: str, native: str, family: str, target: str) -> None:
        var = self.temp('value')
        self.line(f'{native} {var} = ({native})({spelling});')
        primitive = {'unsigned int': 'uint', 'unsigned long': 'ulong',
                     'long long': 'longlong', 'unsigned long long': 'ulonglong',
                     'long double': 'ldouble'}.get(native, native)
        base = self.backend.type_ref(Type('scalar', primitive))
        descriptor = f'lm_type_target(e, {_quote(family)}, sizeof({native}), LM_ALIGN({native}), {base})'
        self.line(f'{target} = lm_record(e, {descriptor}, sizeof({var}), LM_ALIGN({native}), &{var});')

    def item(self, item: _Item, target: str, parent: str) -> None:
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
            descriptor = f'lm_array_type(e, lm_type(e, {_quote(native)}, sizeof({native}), LM_ALIGN({native})), 1, (const size_t[]){{{length}}})'
            self.line(f'{target} = lm_array(e, {descriptor}, {parent}, {length}, sizeof({native}), LM_ALIGN({native}), {var}, 0);')
        else:
            raise BootstrapError('unsupported graph atom', token)

    def terminal(self, field: Field, target: str, parent: str) -> bool:
        typ = field.type
        if self.backend.terminal(field):
            descriptor = self.backend.type_ref(typ)
            if field.init is None:
                self.line(f'{target} = lm_record(e, lm_absent_type(e, {descriptor}), 0, 1, NULL);')
            else:
                native = self.backend.ctype(typ)
                static_target = self.backend.static_pointer_target(field)
                value = (self.backend.scope_ref(static_target) if static_target is not None
                         else self.backend.literal_expr(field.init, typ))
                if value is None:
                    raise BootstrapError('terminal graph field needs a literal', field.node.tokens[0])
                var = self.temp('field')
                cast = (f'({native})(uintptr_t)' if typ.kind == 'pointer' and static_target is None
                        else f'({native})')
                self.line(f'{native} {var} = {cast}({value});')
                self.line(f'{target} = lm_record(e, {descriptor}, sizeof({var}), LM_ALIGN({native}), &{var});')
            self.line(f'lm_name(e, &{target}, {_quote(field.name)});')
            return True
        if typ.kind != 'array':
            return False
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
                validate_count(typ, count, max_count=maximum)
                data = self.temp('text')
                self.line(f'{native} {data}[] = {field.init.value};')
                self.line(f'{target} = lm_array(e, {self.backend.type_ref(typ)}, {parent}, {count}, sizeof({native}), LM_ALIGN({native}), {data}, {int(any(axis is None for axis in typ.extent))});')
                self.line(f'lm_name(e, &{target}, {_quote(field.name)});')
                return True
            if field.init.kind not in ('array', 'group'):
                return False
            for item in initializer_elements(typ, field.init, max_count=maximum):
                value = self.backend.literal_expr(item, typ.target)
                if value is None:
                    return False
                values.append(value)
        count = len(values) if field.init is not None else extent_count(typ, max_count=maximum)
        validate_count(typ, count, max_count=maximum)
        if values:
            data = self.temp('elements')
            self.line(f'{native} {data}[] = {{{", ".join(values)}}};')
        self.line(f'{target} = lm_array(e, {self.backend.type_ref(typ)}, {parent}, {count}, sizeof({native}), LM_ALIGN({native}), {data}, {int(any(axis is None for axis in typ.extent))});')
        self.line(f'lm_name(e, &{target}, {_quote(field.name)});')
        return True

    def statement(self, stmt: Statement, target: str, parent: str) -> None:
        self.statement_comments(stmt, target, parent)
        field = self.program.fields_by_node.get(id(stmt))
        if field is not None and self.terminal(field, target, parent):
            return
        fields = _items(stmt.tokens)
        if stmt.children:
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
                block = self.structure(f'{contents}->storage[{len(body.children)}]', contents, len(stmt.children))
            else:
                block = self.structure(f'{wrapper}->storage[1]', wrapper, len(stmt.children), 'Body')
            for index, child in enumerate(stmt.children):
                self.statement(child, f'{block}->storage[{index}]', block)
        elif len(fields) == 1:
            self.item(fields[0], target, parent)
        else:
            self.item(_Item('Expression', children=fields), target, parent)

    def emit(self) -> str:
        output: list[str] = []
        functions = []
        for index, scope in enumerate(self.program.scopes):
            self.lines = []
            name = f'lm_fill_scope_{index}'
            functions.append(name)
            self.line(f'Lmx *scope = {self.backend.scope_ref(scope)};')
            for ordinal, statement in enumerate(scope.node.children):
                if id(statement) not in self.program.by_node:
                    self.statement(statement, f'scope->storage[{ordinal}]', 'scope')
            output.append(f'static void {name}(LmContext *e) {{\n' + '\n'.join(self.lines) + '\n}')
        self.lines = []
        self.line(f'e->root = lm_structure(e, e->structure_type, NULL, {len(self.backend.top_statements)});')
        for scope in self.program.scopes:
            parent = self.backend.scope_ref(scope.parent) if scope.parent else 'e->root'
            index = scope.index if scope.parent else self.backend.root_indices[id(scope)]
            target = f'{parent}->storage[{index}]'
            self.line(f'{target} = lm_structure(e, e->structure_type, {parent}, {len(scope.node.children)});')
            self.line(f'lm_name(e, &{target}, {_quote(scope.name)});')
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
