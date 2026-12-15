"""CODE roles and optional named completion over the unchanged source graph.

P0 only builds the written indentation tree. A selected entry or a resolved call
gives a Structure its CODE role. Its ordinary Frames are then calls, not nested
declarations. Neither DATA nor CODE requires a word on a multilevel dedent.
"""

from __future__ import annotations

from semantic import Result, UNKNOWN, analyse, place_of
from syntax import (SCALARS, BootstrapError, Expr, Statement, application, bare, destination_root, head_colon,
                    declaration_type_tokens, single_declaration)


def head(stmt: Statement) -> list[str] | None:
    colon = head_colon(stmt.tokens)
    return None if colon is None else [token.text for token in stmt.tokens[:colon]]


def end_frame(stmt: Statement) -> bool:
    return (len(stmt.tokens) > 2 and [token.text for token in stmt.tokens[:2]] == ["end", ":"]
            and single_declaration(stmt.tokens) is None)


def _result_of(target) -> Result:
    from model import Field, Scope, Type
    if isinstance(target, Field):
        return place_of(target.type)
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
        from model import _member, binding_token
        owner, target = self.scope, None
        while owner is not None:
            item = self.field_fact(owner, str(expr.value))
            if item is not None and owner.is_method and expr.token is not None:
                declared = binding_token(item)
                if (declared is not None and declared.source == expr.token.source
                        and (declared.line, declared.column) > (expr.token.line, expr.token.column)):
                    item = None
            target = item or _member(owner, str(expr.value))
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
        from model import _member, member_owner
        owner = member_owner(base().type)
        if owner is None:
            return UNKNOWN
        return _result_of(self.field_fact(owner, str(expr.value)) or _member(owner, str(expr.value)))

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
    from model import (BatchUnsupported, CONTROL, Field, Scope, Type, _expr_path, _mark_call_node, _member, code_type_group,
                       SizeError, _reject_receiver, _top_index, grouped_declarations, declaration, match_actuals, mark_method, member_owner,
                       parse_type, resolve)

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
            scope.child_occurrences = {
                name: retained for name, children in scope.child_occurrences.items()
                if (retained := [child for child in children if child not in removed])
            }
            scope.children = {name: children[0] for name, children in scope.child_occurrences.items()}
        program.signatures = {name: signature for name, signature in program.signatures.items()
                              if signature.scope not in removed}

    def field_fact(owner, name):
        """Read a declaration's TYPE before the final field inventory exists."""
        for stmt in owner.statements:
            try:
                fields = grouped_declarations(stmt, owner, program)
            except BootstrapError:
                continue
            for item in fields:
                if item.name == name:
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
        _mark_call_node(expr, scope)
        if expr.kind == "unary" and expr.value == "@" and expr.args:
            path = _expr_path(bare(expr.args[0]))
            if path is not None:
                try:
                    target = resolve(scope, path)
                except BootstrapError:
                    target = None
                if isinstance(target, Scope):
                    program.formed.add(target)
                    if code_statement(target):
                        # a method whose reference is formed in reached code can be called through it: it is reached
                        mark_method(scope, target, expr.token)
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
            typ = parse_type(declaration_type_tokens(stmt.tokens), scope, program)
        except SizeError:
            raise   # a TYPE with a bad size is refused as such, not read as a call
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
            colon = head_colon(stmt.tokens)
            name = stmt.tokens[0].text
            if colon == 1 and name in CONTROL:
                if stmt.tokens[2:]:
                    value = program.expression(stmt.tokens[2:])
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
                expression(program.expression(stmt.tokens), scope)
                continue
            if not declared_type(stmt, scope, colon):
                if stmt.children:
                    raise BootstrapError("vertical call actuals are outside the bootstrap subset", stmt.tokens[0])
                call = program.code_calls.get(id(stmt))
                if call is None:
                    call = program.code_calls[id(stmt)] = application(
                        program.expression(stmt.tokens[:colon]), stmt.tokens[colon + 1:], stmt.tokens[colon],
                        short=True, cache=program.expressions)
                expression(call, scope)
            else:
                for item in grouped_declarations(stmt, scope, program):
                    note_initializer(item, scope)

    def primitive_receiver(scope):
        """Whether this written head resolves as a supported primitive TYPE."""
        colon = head_colon(scope.node.tokens)
        if colon is None or scope.parent is None:
            return False
        try:
            typ = parse_type(scope.node.tokens[:colon], scope.parent, program)
        except BootstrapError:
            return False
        return typ.kind == "scalar"

    def code_statement(scope):
        """Rule 9. Recognize CODE from its own written executable lines;
        an ordinary child Structure alone is not evidence of CODE or DATA."""
        if scope.children:
            # A child whose head resolves as a primitive TYPE is a written
            # receiver inside this body, not by itself a nested method. A
            # general nested Structure still retains the existing DATA-group
            # classification until its receiver role is established.
            for children in scope.child_occurrences.values():
                for child in children:
                    colon = head_colon(child.node.tokens)
                    try:
                        typ = parse_type(child.node.tokens[:colon], scope, program) if colon is not None else None
                    except BootstrapError:
                        typ = None
                    if typ is None or typ.kind != "scalar":
                        return False
        for stmt in scope.statements:
            if (id(stmt) in program.by_node or id(stmt) in program.semantic_closers or end_frame(stmt)
                    or _top_index(stmt.tokens, "::") is not None):
                continue
            colon = head_colon(stmt.tokens)
            head = stmt.tokens[0].text
            if colon == 1 and head == "return":
                if len(stmt.tokens) == 2:
                    continue
                try:
                    argument = program.expression(stmt.tokens[2:])
                except BootstrapError:
                    argument = None
                place = argument
                while place is not None and place.kind == "unary" and place.value == "@" and place.args:
                    place = place.args[0]   # a reference to a place is a value too: `@x` is not a TYPE when x is a field
                if (place is not None and place.kind == "name"
                        and isinstance(CompletionTyping(program, field_fact, scope).lookup(place), Field)):
                    return True
                try:
                    parse_type(stmt.tokens[2:], scope, program)
                except BootstrapError:
                    return True
                continue
            if colon == 1 and head in CONTROL:
                return True
            if colon is None:
                # A bare field in an ordinary DATA structure under a resolved
                # primitive TYPE head is not evidence of executable CODE.
                # Other scopes keep their existing bare-statement role rules.
                if (len(stmt.tokens) == 1 and stmt.tokens[0].kind == "name" and head not in CONTROL
                        and primitive_receiver(scope)):
                    continue
                # An unknown name on the left of := can introduce a field
                # under the current DATA receiver. Its syntax alone does not
                # make this written Structure a CODE body. A known place is
                # still an assignment and follows the normal role path.
                try:
                    written = program.expression(stmt.tokens)
                except BootstrapError:
                    return True
                if (written.kind == "binary" and written.value == ":="
                        and written.args[0].kind == "name"):
                    if CompletionTyping(program, field_fact, scope).lookup(written.args[0]) is None:
                        continue
                    # For the currently supported primitive receiver subset,
                    # an assignment stays DATA under the resolved TYPE head.
                    # Other receiver roles still require the common walk.
                    if primitive_receiver(scope):
                        continue
                return True
        return False

    # The call-tree rule: the DATA of a block marks methods only when reached code reads it. A block is consumed when a
    # reached method names it (or a field of it), and every owner of a reached method is consumed, since its fields
    # and defaults are emitted with the method. The DATA of any other block marks nothing.
    consumed = set()
    walked = set()

    def named_paths(statements, in_code=False):
        """The name tokens of each written path (names joined by `\\`), nested blocks included.
        The head of a CODE TYPE group block is a TYPE, not a member name, so it is not yielded."""
        for stmt in statements:
            tokens = stmt.tokens
            index = 1 if (code_type_group(stmt, in_code) and tokens[0].kind == "name") else 0
            while index < len(tokens):
                # A system TYPE spelling in a TYPE place is that TYPE (parse_type returns SCALARS first): not a member name.
                # Followed by `\` and a name it is the first step of a written path into a group field (01 sections 4-5).
                type_place = (tokens[index].text in SCALARS
                              and not (index + 2 < len(tokens) and tokens[index + 1].text == "\\"
                                       and tokens[index + 2].kind == "name"))
                if tokens[index].kind != "name" or type_place:
                    index += 1
                    continue
                parts = [tokens[index]]
                index += 1
                while index + 1 < len(tokens) and tokens[index].text == "\\" and tokens[index + 1].kind == "name":
                    parts.append(tokens[index + 1])
                    index += 2
                yield parts
            yield from named_paths(stmt.children, in_code)

    def consume_target(target):
        if isinstance(target, Field):
            consumed.add(target.scope)
        elif isinstance(target, Scope):
            consumed.add(target)

    def consume_named(scope):
        # DATA fields are not registered until the inventory pass, so each name is read with the completion's own
        # lexical lookup (field_fact), not with resolve; a later segment is a member of the earlier one.
        for parts in named_paths(scope.statements, scope.is_method):
            target = CompletionTyping(program, field_fact, scope).lookup(Expr("name", parts[0].text, [], parts[0]))
            for token in parts[1:]:
                if target is None:
                    break
                consume_target(target)
                owner = member_owner(target.type) if isinstance(target, Field) else target
                target = None if owner is None else (field_fact(owner, token.text) or _member(owner, token.text))
            consume_target(target)

    def consume_owners(scope):
        owner = scope.parent
        while owner is not None:
            consumed.add(owner)
            owner = owner.parent

    while True:
        before = ({scope for scope in program.scopes if scope.is_method}, set(consumed))
        prune_code_declarations()
        for scope in list(program.scopes):
            if scope in program.c_registry_scopes:
                continue
            if scope.is_method:
                if scope not in walked:
                    walked.add(scope)
                    consume_named(scope)
                consume_owners(scope)
                code(scope.statements, scope)
            elif scope in consumed:
                for stmt in scope.statements:
                    if id(stmt) in program.by_node or _top_index(stmt.tokens, "::") is not None:
                        continue
                    colon = head_colon(stmt.tokens)
                    if (colon == 1 and stmt.tokens[0].text in CONTROL) or end_frame(stmt):
                        continue
                    try:
                        item = declaration(stmt, scope, program)
                    except BootstrapError:
                        continue
                    note_initializer(item, scope)
        after = ({scope for scope in program.scopes if scope.is_method}, set(consumed))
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

    def record_reach():
        """The batch mode: what the call-tree rule above follows, for each block, recorded once. A method names the targets it marks
        (the edges mark_method recorded) and the DATA it consumes; a DATA block that is consumed marks the targets of its
        initializers. The methods an entry reaches are the closure of these (batch.reached), the same set the loop above
        marks for that entry."""
        record = program.record
        for scope in list(program.scopes):
            if scope in program.c_registry_scopes:
                continue
            if scope.is_method:
                consumed.clear()
                consume_named(scope)
                consume_owners(scope)
                record.consumes[scope] = list(consumed)
                continue
            try:
                for stmt in scope.statements:
                    if id(stmt) in program.by_node or _top_index(stmt.tokens, "::") is not None:
                        continue
                    colon = head_colon(stmt.tokens)
                    if (colon == 1 and stmt.tokens[0].text in CONTROL) or end_frame(stmt):
                        continue
                    try:
                        item = declaration(stmt, scope, program)
                    except BootstrapError:
                        continue
                    note_initializer(item, scope)
            except (BootstrapError, BatchUnsupported) as error:
                record.data_errors[scope] = error
        consumed.clear()

    if program.record is not None:
        record_reach()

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
