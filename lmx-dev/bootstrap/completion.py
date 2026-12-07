"""CODE roles and optional named completion over the unchanged source graph.

P0 only builds the written indentation tree. A selected entry or a resolved call
gives a Structure its CODE role. Its ordinary Frames are then calls, not nested
declarations. Neither DATA nor CODE requires a word on a multilevel dedent.
"""

from __future__ import annotations

from semantic import Result, UNKNOWN, analyse
from syntax import BootstrapError, Expr, Statement, _actuals, bare, destination_root, parse_expression


def head(stmt: Statement) -> list[str] | None:
    depth = 0
    for index, token in enumerate(stmt.tokens):
        if token.text == ":" and depth == 0:
            return [part.text for part in stmt.tokens[:index]]
        if token.text in ("(", "[", "{"):
            depth += 1
        elif token.text in (")", "]", "}"):
            depth -= 1
    return None


def end_frame(stmt: Statement) -> bool:
    return len(stmt.tokens) > 2 and [token.text for token in stmt.tokens[:2]] == ["end", ":"]


def _result_of(target) -> Result:
    from model import Field, Scope, Type
    if isinstance(target, Field):
        return Result(target.type, place=True)
    if isinstance(target, Scope):
        return Result(Type("record", target.name, target), scope=target)
    return UNKNOWN


class CompletionTyping:
    """The environment of semantic.analyse for DATA completion: declarations are read before the final field inventory
    exists (`field_fact(owner, name)`), and anything that is not a declared place is unknown."""

    def __init__(self, program, field_fact, scope):
        self.program = program
        self.field_fact = field_fact
        self.scope = scope
        self.abi = program.abi

    def lookup(self, expr):
        owner, target = self.scope, None
        while owner is not None:
            item = self.field_fact(owner, str(expr.value))
            if (item is not None and owner.is_method and expr.token is not None
                    and (item.node.line, item.node.column) > (expr.token.line, expr.token.column)):
                item = None
            target = item or owner.children.get(str(expr.value))
            if target is None and owner.name == expr.value:
                target = owner
            if target is not None:
                break
            owner = owner.parent
        if target is None:
            target = next((root for root in self.program.roots if root.name == expr.value), None)
        return target

    def name(self, expr) -> Result:
        return _result_of(self.lookup(expr))

    def path(self, expr, base) -> Result:
        from model import member_owner
        owner = member_owner(base().type)
        if owner is None:
            return UNKNOWN
        return _result_of(self.field_fact(owner, str(expr.value)) or owner.children.get(str(expr.value)))

    def type_from(self, tokens):
        return None   # a cast is a value, not a declared place

    def callee(self, expr) -> None:
        return None

    def door(self, expr, name, env) -> Result:
        return UNKNOWN

    def admits(self, expected, result) -> None:
        return None


def prepare_roles(program, entry: str | None) -> None:
    from ctables import FOREIGN_TYPES
    from model import (CONTROL, Field, Scope, Type, _expr_path, _mark_calls,
                       _reject_receiver, _top_index, declaration, match_actuals, mark_method, member_owner, parse_type, resolve)

    if entry is not None:
        for root in program.roots:
            try:
                target = resolve(root, entry, program)
            except BootstrapError:
                continue
            if isinstance(target, Scope) and target not in program.c_registry_scopes:
                target.is_method = True

    def prune_code_declarations():
        removed = set()
        for scope in program.scopes:
            parent = scope.parent
            while parent is not None:
                if parent.is_method:
                    removed.add(scope)
                    break
                parent = parent.parent
        if not removed:
            return
        for scope in removed:
            program.by_node.pop(id(scope.node), None)
        program.scopes[:] = [scope for scope in program.scopes if scope not in removed]
        for scope in program.scopes:
            scope.children = {name: child for name, child in scope.children.items() if child not in removed}
        program.signatures = {name: signature for name, signature in program.signatures.items()
                              if signature.scope not in removed}

    def field_fact(owner, name):
        """Read a declaration's TYPE before the final field inventory exists."""
        for stmt in owner.statements:
            colon = _top_index(stmt.tokens, ":")
            if colon is None or len(stmt.tokens) <= colon + 1 or stmt.tokens[colon + 1].text != name:
                continue
            try:
                item = declaration(stmt, owner, program)
            except BootstrapError:
                continue
            if item is not None:
                return item
        return None

    def place_type(expr, scope):
        return analyse(CompletionTyping(program, field_fact, scope), expr).type

    def reference(expr, scope, expected):
        if (expected is None or expected.kind != "pointer" or not isinstance(expected.target, Type)
                or expected.target.kind != "signature"):
            return
        if expr.kind in ("group", "cast") and len(expr.args) == 1:
            reference(expr.args[0], scope, expected)
            return
        if expr.kind == "conditional":
            reference(expr.args[1], scope, expected)
            reference(expr.args[2], scope, expected)
            return
        path = _expr_path(expr)
        if path is not None:
            try:
                target = resolve(scope, path)
            except BootstrapError:
                return
            if isinstance(target, Scope):
                program.formed.add(target)
                mark_method(scope, target, expr.token)

    def expression(expr, scope, places=None):
        """Mark what the expression forms; inside an actual, `places` holds the receiving call's places by name."""
        _mark_calls(expr, scope)
        if expr.kind == "unary" and expr.value == "@" and expr.args:
            path = _expr_path(expr.args[0])
            if path is not None:
                try:
                    target = resolve(scope, path)
                except BootstrapError:
                    target = None
                if isinstance(target, Scope):
                    program.formed.add(target)
        if expr.kind == "binary" and expr.value == ":=":
            root = destination_root(expr.args[0])
            if places is not None and bare(expr.args[0]) is root and root.kind == "name":
                expected = places.get(root.value)   # a place of the receiving call (semantics 6.1.3)
            else:
                expected = place_type(expr.args[0], scope)
            reference(expr.args[1], scope, expected)
        if expr.kind == "call":
            owner = None
            path = _expr_path(bare(expr.args[0]))
            if path is not None:
                try:
                    target = resolve(scope, path)
                except BootstrapError:
                    target = None
                if isinstance(target, Scope):
                    owner = target.parent
            if owner is None:
                typ = place_type(bare(expr.args[0]), scope)
                if (typ is not None and typ.kind == "pointer" and isinstance(typ.target, Type)
                        and typ.target.kind == "signature"):
                    owner = typ.target.target
            if owner is not None:
                fields = []
                for stmt in owner.statements:
                    try:
                        item = declaration(stmt, owner, program)
                    except BootstrapError:
                        continue
                    if item is not None:
                        fields.append(item)
                try:
                    pairs = match_actuals([field.name for field in fields], len(fields), expr.args[1:])
                except BootstrapError:
                    pairs = []   # the translator and the flow analysis report the unpaired actual with the same function
                for index, value, _ in pairs:
                    if index is not None:
                        reference(value, scope, fields[index].type)
            receiving = {field.name: field.type for field in fields} if owner is not None else {}
            expression(expr.args[0], scope, places)
            for argument in expr.args[1:]:
                expression(argument, scope, receiving)
            return
        for argument in expr.args:
            expression(argument, scope, places)

    def note_initializer(item, scope):
        if item is None or item.init is None:
            return
        expression(item.init, scope)
        reference(item.init, scope, item.type)

    def declared_type(stmt, scope, colon):
        """Distinguish supported TYPE receivers from ordinary callable heads."""
        try:
            typ = parse_type(stmt.tokens[:colon], scope, program)
        except BootstrapError:
            return False
        if typ.kind == "c":
            return typ.name in program.c_layouts or typ.name in FOREIGN_TYPES
        if typ.kind == "record":
            target = typ.target
            if target.is_method or not stmt.tokens[colon + 1:]:
                return False
            # A named record TYPE in this finite subset is a plain field model.
            # A callable body does not acquire that contract just because its
            # identifier can also be represented by a Structure path.
            for field in target.statements:
                try:
                    item = declaration(field, target, program)
                except BootstrapError:
                    return False
                if item is None:
                    return False
            return stmt.tokens[colon + 1].kind == "name"
        return True

    def code(statements, scope):
        for stmt in statements:
            _reject_receiver(stmt, scope)
            if end_frame(stmt) or _top_index(stmt.tokens, "::") is not None:
                continue
            colon = _top_index(stmt.tokens, ":")
            name = stmt.tokens[0].text
            if colon == 1 and name in CONTROL:
                if stmt.tokens[2:]:
                    value = parse_expression(stmt.tokens[2:])
                    expression(value, scope)
                    if name == "return" and scope.parent is not None:
                        for description in scope.parent.statements:
                            if [token.text for token in description.tokens[:2]] == ["return", ":"]:
                                try:
                                    result = parse_type(description.tokens[2:], scope.parent, program)
                                except BootstrapError:
                                    continue
                                reference(value, scope, result)
                code(stmt.children, scope)
                continue
            if colon is None:
                if len(stmt.tokens) == 1 and name in ("return", "break", "continue"):
                    continue
                expression(parse_expression(stmt.tokens), scope)
                continue
            if not declared_type(stmt, scope, colon):
                if stmt.children:
                    raise BootstrapError("vertical call actuals are outside the bootstrap subset", stmt.tokens[0])
                call = Expr("call", None,
                            [parse_expression(stmt.tokens[:colon]), *_actuals(stmt.tokens[colon + 1:])],
                            stmt.tokens[colon])
                program.code_calls[id(stmt)] = call
                expression(call, scope)
            else:
                note_initializer(declaration(stmt, scope, program), scope)

    def code_statement(scope):
        """Rule 9. A group (a block with child blocks) holds no CODE: its own lines are DATA, its return describes
        the result. A leaf holds CODE when one of its lines is a control form, an assignment, an expression, or a
        return whose argument is a place, an expression or a call (not a TYPE)."""
        if scope.children:
            return False
        for stmt in scope.statements:
            if (id(stmt) in program.by_node or id(stmt) in program.semantic_closers or end_frame(stmt)
                    or _top_index(stmt.tokens, "::") is not None):
                continue
            colon = _top_index(stmt.tokens, ":")
            head = stmt.tokens[0].text
            if colon == 1 and head == "return":
                if len(stmt.tokens) == 2:
                    continue
                try:
                    argument = parse_expression(stmt.tokens[2:])
                except BootstrapError:
                    argument = None
                if (argument is not None and argument.kind == "name"
                        and isinstance(CompletionTyping(program, field_fact, scope).lookup(argument), Field)):
                    return True
                try:
                    parse_type(stmt.tokens[2:], scope, program)
                except BootstrapError:
                    return True
                continue
            if colon == 1 and head in CONTROL:
                return True
            if colon is None:
                return True
        return False

    while True:
        before = {scope for scope in program.scopes if scope.is_method}
        prune_code_declarations()
        for scope in list(program.scopes):
            if scope in program.c_registry_scopes:
                continue
            if scope.is_method:
                code(scope.statements, scope)
            else:
                for stmt in scope.statements:
                    if id(stmt) in program.by_node or _top_index(stmt.tokens, "::") is not None:
                        continue
                    colon = _top_index(stmt.tokens, ":")
                    if (colon == 1 and stmt.tokens[0].text in CONTROL) or end_frame(stmt):
                        continue
                    try:
                        item = declaration(stmt, scope, program)
                    except BootstrapError:
                        continue
                    note_initializer(item, scope)
        after = {scope for scope in program.scopes if scope.is_method}
        if after == before:
            break
    prune_code_declarations()

    # Rule 9 (H11c): every named block that holds CODE is a method, reached or not. Those the entry does not reach
    # are analysed here, their calls may name only methods (mark_method), and they are never emitted.
    unreached = [scope for scope in list(program.scopes)
                 if not scope.is_method and scope.parent is not None and scope not in program.c_registry_scopes
                 and code_statement(scope)]
    for scope in unreached:
        scope.is_method = True
        program.code_only.add(scope)
    if unreached:
        prune_code_declarations()
        for scope in list(program.scopes):
            if scope in program.code_only and scope in program.scopes:
                code(scope.statements, scope)

    def named_ends(statements):
        previous = None
        for stmt in statements:
            if end_frame(stmt):
                if (previous is None or stmt.children or previous.block != stmt.block
                        or head(previous) != [token.text for token in stmt.tokens[2:]]):
                    raise BootstrapError("semantic end: head does not name the preceding compiled Frame", stmt.tokens[0])
                program.semantic_closers.add(id(stmt))
            else:
                named_ends(stmt.children)
            previous = stmt
    for scope in program.scopes:
        if scope.is_method:
            named_ends(scope.statements)
