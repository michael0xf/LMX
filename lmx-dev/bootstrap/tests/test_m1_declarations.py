"""M1: source-preserving declarations, not call-frame execution.

These tests exercise the bootstrap's syntax and model without a C compiler.
The written source tree and catalogue projection are not a substitute for a
native inspection of the constructed graph.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from catalogue import export_graph
from model import Type, analyze, declaration_target, resolve
from numeric import NumericABI
from syntax import BootstrapError, is_assignment, lex, parse_expression


ABI = NumericABI.for_model("lp64")
SOURCE = "m1-declarations.lm2"


def read(source):
    return analyze([(SOURCE, source)], abi=ABI, target_os="linux")


def one_field(program, name):
    # A single written head may contain several fields. Collect by Field
    # identity, not by the old one-field-per-Statement index.
    matches = {id(field): field for scope in program.scopes for field in scope.fields.values()
               if field.name == name}
    if len(matches) != 1:
        raise AssertionError(f"expected one declaration of {name}, found {len(matches)}")
    return next(iter(matches.values()))


class M1Declarations(unittest.TestCase):
    def test_named_initializer_keeps_source_and_expression(self):
        program = read("P:\n    int: x := 1 + 2 * 3\n")
        written = program.source_statements[SOURCE][0].children[0]
        self.assertEqual([token.text for token in written.tokens],
                         ["int", ":", "x", ":=", "1", "+", "2", "*", "3"])
        field = one_field(program, "x")
        self.assertIs(field.node, written)
        occurrence = program.head_fields(written)[0]
        self.assertIs(field.occurrence, occurrence)
        self.assertIs(program.fields_by_occurrence[(id(written), occurrence.ordinal)], field)
        self.assertEqual(field.type, Type("scalar", "int"))
        self.assertEqual(field.init.value, "+")
        self.assertEqual(field.init.args[1].value, "*")
        self.assertIs(field.init.args[0].token, written.tokens[4])

    def test_uninitialized_pointer_and_array_are_distinct(self):
        source = ("P:\n"
                  "    int: pending\n"
                  "    @int: ptr := 0\n"
                  "    []int: empty_input\n"
                  "    []int: items := [1 2 3]\n")
        program = read(source)
        pending, ptr, empty_input, items = (one_field(program, name)
                                             for name in ("pending", "ptr", "empty_input", "items"))
        self.assertIsNone(pending.init)
        self.assertEqual((ptr.type.kind, ptr.type.target), ("pointer", Type("scalar", "int")))
        self.assertEqual((ptr.init.kind, ptr.init.value), ("number", "0"))
        self.assertEqual((empty_input.type.kind, empty_input.type.target), ("array", Type("scalar", "int")))
        self.assertIsNone(empty_input.init)
        self.assertEqual((items.type.kind, items.type.target), ("array", Type("scalar", "int")))
        self.assertEqual(items.init.kind, "array")
        self.assertEqual([item.value for item in items.init.args], ["1", "2", "3"])

    def test_two_new_fields_under_one_inline_head_are_distinct(self):
        program = read("P:\n    int: sys_name := 0, failed := 0\n")
        head = program.source_statements[SOURCE][0].children[0]
        sys_name, failed = one_field(program, "sys_name"), one_field(program, "failed")
        self.assertIs(sys_name.node, head)
        self.assertIs(failed.node, head)
        self.assertIsNot(sys_name, failed)
        self.assertIs(program.fields_by_occurrence[(id(head), 0)], sys_name)
        self.assertIs(program.fields_by_occurrence[(id(head), 1)], failed)
        self.assertEqual([field.name for field in program.all_fields()], ["sys_name", "failed"])

    def test_catalogue_does_not_collapse_two_bound_field_nodes(self):
        forms = (
            ("P:\n    int: sys_name := 0, failed := 0\n", (2, 10), (2, 25)),
            ("P:\n    int:\n        sys_name := 0\n        failed := 0\n", (3, 9), (4, 9)),
        )
        for source, first_pos, second_pos in forms:
            with self.subTest(source=source):
                program = read(source)
                projection = export_graph([(SOURCE, source)], program=program, trees=program.source_statements, phase="static")
                record = projection["files"][0]
                declarations = {row["name"]: row for row in record["decls"]}
                nodes = {row["id"]: row for row in record["nodes"]}
                first_name = "\\".join((*one_field(program, "sys_name").scope.path, "sys_name"))
                second_name = "\\".join((*one_field(program, "failed").scope.path, "failed"))
                first = nodes[declarations[first_name]["node"]]
                second = nodes[declarations[second_name]["node"]]
                self.assertNotEqual(first["id"], second["id"])
                self.assertEqual(first["parent"], second["parent"])
                self.assertEqual((first["idx"], second["idx"]), (0, 1))
                head = nodes[first["parent"]]
                self.assertEqual((head["head"], head["idx"]), ("int", 0))
                self.assertEqual(head["parent"], declarations["P"]["node"])
                self.assertEqual((first["head"], second["head"]), ("sys_name", "failed"))
                self.assertEqual(((first["type"], first["value"]), (second["type"], second["value"])),
                                 (("scalar:int", "0"), ("scalar:int", "0")))
                self.assertEqual((first["line"], first["col"]), first_pos)
                self.assertEqual((second["line"], second["col"]), second_pos)

    def test_inline_binding_visibility_uses_each_field_occurrence(self):
        program = read("P:\n    int: first := second, second := first\n")
        scope = program.roots[0]
        first, second = one_field(program, "first"), one_field(program, "second")
        with self.assertRaisesRegex(BootstrapError, "unknown name"):
            resolve(scope, "second", program, first.init.token)
        self.assertIs(resolve(scope, "first", program, second.init.token), first)

    def test_vertical_type_group_keeps_written_children_and_owners(self):
        source = "P:\n    int:\n        first := 1\n        second := first\n"
        program = read(source)
        root = program.source_statements[SOURCE][0]
        self.assertEqual(len(root.children), 1)
        group = root.children[0]
        self.assertEqual([token.text for token in group.tokens], ["int", ":"])
        self.assertFalse(program.by_node[id(group)].is_method)
        self.assertEqual([[token.text for token in child.tokens] for child in group.children],
                         [["first", ":=", "1"], ["second", ":=", "first"]])
        first, second = one_field(program, "first"), one_field(program, "second")
        self.assertIs(first.node, group.children[0])
        self.assertIs(second.node, group.children[1])
        self.assertIs(program.by_node[id(group)].parent.node, root)
        self.assertEqual((second.init.kind, second.init.value), ("name", "first"))
        self.assertIs(second.init.token, group.children[1].tokens[2])

    def test_repeated_type_groups_keep_two_written_occurrences(self):
        source = ("P:\n"
                  "    int:\n        first := 1\n"
                  "    int:\n        second := 2\n")
        program = read(source)
        root = program.source_statements[SOURCE][0]
        self.assertEqual(len(root.children), 2)
        first, second = one_field(program, "first"), one_field(program, "second")
        first_group, second_group = (program.by_node[id(child)] for child in root.children)
        self.assertIs(first.node, root.children[0].children[0])
        self.assertIs(second.node, root.children[1].children[0])
        self.assertIsNot(first_group, second_group)
        self.assertIs(first_group.parent.node, root)
        self.assertIs(second_group.parent.node, root)
        self.assertEqual((first_group.index, second_group.index), (0, 1))
        with self.assertRaisesRegex(BootstrapError, "indexed selection"):
            resolve(program.roots[0], "int", program)
        projection = export_graph([(SOURCE, source)], trees=program.source_statements)
        nodes = projection["files"][0]["nodes"]
        groups = [node for node in nodes if node["type"] == "Frame" and node["head"] == "int"]
        self.assertEqual(len(groups), 2)
        self.assertEqual(groups[0]["parent"], groups[1]["parent"])
        self.assertEqual([node["idx"] for node in groups], [0, 1])

    def test_call_namespace_can_resolve_a_field_under_a_written_type_head(self):
        source = ("P:\n    int:\n        first := 1\n"
                  "    return: int\n    run:\n        return: first\n")
        program = read(source)
        field = one_field(program, "first")
        self.assertIs(resolve(program.roots[0].children["run"], "first", program), field)

    def test_unrelated_nested_namespace_does_not_export_its_field(self):
        source = "P:\n    Child:\n        int: x := 1\n"
        program = read(source)
        with self.assertRaisesRegex(BootstrapError, "unknown name"):
            resolve(program.roots[0], "x", program)

    def test_call_named_actual_is_not_assignment_to_outer_place(self):
        call = parse_expression(lex("f(x := 0)"))
        self.assertEqual(call.kind, "call")
        self.assertEqual(len(call.args), 2)
        self.assertEqual((call.args[1].kind, call.args[1].value), ("named", "x"))
        self.assertEqual((call.args[1].args[0].kind, call.args[1].args[0].value), ("number", "0"))
        write = parse_expression(lex("x := 9"))
        self.assertTrue(is_assignment(write))
        self.assertEqual((write.args[0].kind, write.args[0].value), ("name", "x"))
        equality = parse_expression(lex("x = 9"))
        self.assertFalse(is_assignment(equality))

    def test_existing_place_under_later_type_head_is_not_a_new_field(self):
        source = "P:\n    int: x := 1\n    int: x := 2\n"
        program = read(source)
        field = one_field(program, "x")
        first, second = program.source_statements[SOURCE][0].children
        self.assertIs(field.node, first)
        self.assertEqual(field.init.value, "1")
        later = program.head_fields(second)[0]
        self.assertTrue(is_assignment(later.expression))
        self.assertIs(later.expression.args[0].token, second.tokens[2])
        target, expression = program.data_head_writes[(id(second), later.ordinal)]
        self.assertIs(target, field)
        self.assertIs(expression, later.expression)

    def test_vertical_known_place_keeps_data_role_and_target(self):
        source = "P:\n    int: x := 1\n    int:\n        x := 2\n"
        program = read(source)
        root = program.source_statements[SOURCE][0]
        field = one_field(program, "x")
        head = root.children[1]
        self.assertFalse(program.by_node[id(head)].is_method)
        occurrence = program.head_fields(head)[0]
        target, expression = program.data_head_writes[(id(head), occurrence.ordinal)]
        self.assertIs(target, field)
        self.assertIs(expression, occurrence.expression)

    def test_known_and_new_names_share_one_written_type_head(self):
        source = "P:\n    int: known := 1\n    int: known := 2, fresh := known\n"
        program = read(source)
        known = one_field(program, "known")
        fresh = one_field(program, "fresh")
        first, second = program.source_statements[SOURCE][0].children
        self.assertIs(known.node, first)
        self.assertIs(fresh.node, second)
        occurrences = program.head_fields(second)
        self.assertEqual([item.ordinal for item in occurrences], [0, 1])
        self.assertEqual([item.expression.args[0].value for item in occurrences], ["known", "fresh"])
        self.assertEqual(fresh.init.value, "known")
        target, expression = program.data_head_writes[(id(second), occurrences[0].ordinal)]
        self.assertIs(target, known)
        self.assertIs(expression, occurrences[0].expression)

    def test_mixed_head_places_cover_retained_write_and_new_field(self):
        forms = (
            "P:\n    int: x := 1\n    int: x := 2, y := x\n",
            "P:\n    int: x := 1\n    int:\n        x := 2\n        y := x\n",
        )
        for source in forms:
            with self.subTest(source=source):
                program = read(source)
                root = program.roots[0]
                head = root.node.children[1]
                occurrences = program.head_fields(head)
                places = [program.head_occurrence_places[(id(head), item.ordinal)] for item in occurrences]
                target, expression = program.data_head_writes[(id(head), occurrences[0].ordinal)]
                y = program.fields_by_occurrence[(id(head), occurrences[1].ordinal)]
                self.assertIs(target, one_field(program, "x"))
                self.assertIs(expression, occurrences[0].expression)
                self.assertIs(y.physical_place, places[1])
                self.assertEqual([place.field_slot for place in places], [0, 1])
                owner = program.by_node.get(id(head), root)
                self.assertTrue(all(place.owner is owner for place in places))
                expected_container = None if owner is not root else 1
                self.assertTrue(all(place.container_slot == expected_container for place in places))

    def test_code_head_places_retain_write_and_new_field_in_source_order(self):
        source = ("P:\n    int: x := 3\n    return: int\n"
                  "    touch:\n        return: 9\n"
                  "    run:\n        int: x := touch(), y := x\n        return: y\n")
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux", entry="P\\run")
        method = program.roots[0].children["run"]
        head = method.node.children[0]
        occurrences = program.head_fields(head)
        target, expression = program.code_head_writes[(id(head), occurrences[0].ordinal)]
        y = program.fields_by_occurrence[(id(head), occurrences[1].ordinal)]
        places = [program.head_occurrence_places[(id(head), item.ordinal)] for item in occurrences]
        self.assertIs(target, program.roots[0].fields["x"])
        self.assertIs(expression, occurrences[0].expression)
        self.assertEqual([kind for kind, _, _ in program.code_steps(head)], ["write", "field"])
        self.assertEqual([place.field_slot for place in places], [0, 1])
        self.assertTrue(all(place.owner is method and place.container_slot == 0 for place in places))
        self.assertIs(y.physical_place, places[1])

    def test_direct_vertical_code_head_has_places_for_write_and_field(self):
        source = ("P:\n    int: x := 3\n    return: int\n"
                  "    run:\n        int:\n            x := 9\n            y := x\n        return: y\n")
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux", entry="P\\run")
        method = program.roots[0].children["run"]
        head = method.node.children[0]
        occurrences = program.head_fields(head)
        self.assertEqual([item.statement for item in occurrences], head.children)
        target, expression = program.code_head_writes[(id(head), occurrences[0].ordinal)]
        field = program.fields_by_occurrence[(id(head), occurrences[1].ordinal)]
        places = [program.head_occurrence_places[(id(head), item.ordinal)] for item in occurrences]
        self.assertIs(target, program.roots[0].fields["x"])
        self.assertIs(expression, occurrences[0].expression)
        self.assertIs(field.physical_place, places[1])
        self.assertEqual([(place.owner, place.container_slot, place.field_slot) for place in places],
                         [(method, 0, 0), (method, 0, 1)])

    def test_single_and_grouped_code_heads_reject_write_to_lexical_structure(self):
        for form in ("int: clash := 1", "int: clash := 1, y := 2"):
            with self.subTest(form=form):
                source = ("P:\n    clash:\n        int: value\n    return: int\n"
                          "    run:\n        " + form + "\n        return: 0\n")
                with self.assertRaisesRegex(BootstrapError, "unsupported known value in a CODE TYPE head"):
                    analyze([(SOURCE, source)], abi=ABI, target_os="linux", entry="P\\run")

    def test_single_code_head_known_field_is_a_write_not_a_new_local(self):
        source = ("P:\n    int: x := 3\n    return: int\n"
                  "    run:\n        int: x := 9\n        return: x\n")
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux", entry="P\\run")
        method = program.roots[0].children["run"]
        steps = program.code_steps(method.node.children[0])
        self.assertEqual([kind for kind, _, _ in steps], ["write"])
        self.assertIs(steps[0][1], program.roots[0].fields["x"])

    def test_type_spelling_can_still_head_an_ordinary_method_group(self):
        source = "Clock:\n    ulong:\n        return: ulong\n        now:\n            return: 0\n"
        program = read(source)
        root = program.roots[0]
        group = root.children["ulong"]
        self.assertIs(group.parent, root)
        self.assertIs(group.node, root.node.children[0])
        self.assertEqual(group.result, Type("scalar", "ulong"))
        self.assertIn("now", group.children)
        self.assertIs(group.children["now"].parent, group)

    def test_field_can_share_its_enclosing_structure_name(self):
        forms = (
            "@ActualSource: source\n",
            "@ActualSource: source alternate\n",
            "@ActualSource:\n                source\n                alternate\n",
        )
        for form in forms:
            with self.subTest(form=form):
                source = ("P:\n    ActualSource:\n        int: value\n"
                          "    ActualAttempt:\n        source:\n            " + form)
                program = read(source)
                owner = resolve(program.roots[0], "ActualAttempt\\source", program)
                bound = resolve(owner, "source", program)
                self.assertEqual(bound.name, "source")
                self.assertIs(bound.scope, owner)
                self.assertIsNot(bound, owner)
                self.assertEqual((bound.type.kind, bound.type.target.kind), ("pointer", "record"))
                if bound.occurrence.statement is not bound.occurrence.owner:
                    self.assertIs(bound.node, bound.occurrence.statement)

    def test_vertical_scalar_field_can_share_enclosing_structure_name(self):
        source = "P:\n    source:\n        int:\n            source\n"
        program = read(source)
        owner = resolve(program.roots[0], "P\\source", program)
        bound = resolve(owner, "source", program)
        self.assertEqual(bound.name, "source")
        # A variable group's names are fields of the owner's frame (K3-BOOT-DATA-TYPE-GROUP): the Field's scope is the owner.
        self.assertIs(bound.scope, owner)

    def test_bare_declaration_shadows_outer_place_but_initialized_is_write(self):
        program = read("P:\n    int: x := 3\n    Inner:\n        int: x\n")
        outer = resolve(program.roots[0], "x", program)
        inner = resolve(program.roots[0], "Inner", program)
        self.assertIsNot(resolve(inner, "x", program), outer)
        written = read("P:\n    int: x := 3\n    Inner:\n        int: x := 4\n")
        outer = resolve(written.roots[0], "x", written)
        self.assertIs(next(iter(written.data_head_writes.values()))[0], outer)

    def test_initialized_field_can_share_its_owner_entry_name(self):
        forms = (
            "P:\n    x:\n        int: x := 3\n",
            "P:\n    x:\n        int:\n            x := 3\n",
        )
        for source in forms:
            with self.subTest(source=source):
                program = read(source)
                owner = resolve(program.roots[0], "P\\x", program)
                item = resolve(owner, "x", program)
                self.assertEqual((item.name, item.init.value), ("x", "3"))
                self.assertFalse(program.data_head_writes)
                self.assertIs(resolve(program.roots[0], "P\\x", program), owner)
                self.assertIs(resolve(program.roots[0], "P\\x\\x", program), item)

    def test_owner_entry_boundary_does_not_search_past_outer_place(self):
        program = read("P:\n    int: x := 9\n    Middle:\n        x:\n            int: x := 3\n")
        root = program.roots[0]
        owner = root.children["Middle"].children["x"]
        self.assertEqual(owner.fields["x"].init.value, "3")
        self.assertEqual(root.fields["x"].init.value, "9")
        self.assertFalse(program.data_head_writes)

    def test_ancestor_and_package_entry_are_not_assignment_targets(self):
        program = read("P:\n    x:\n        Inner:\n            int: x := 3\n")
        inner = program.roots[0].children["x"].children["Inner"]
        self.assertEqual(inner.fields["x"].init.value, "3")
        package = read("P:\n    int: P := 5\n")
        self.assertEqual(package.roots[0].fields["P"].init.value, "5")
        self.assertFalse(package.data_head_writes)

    def test_explicit_local_alias_to_owner_is_not_its_defining_entry(self):
        program = read("P:\n    x:\n        int: value := 1\n")
        owner = program.roots[0].children["x"]
        token = owner.node.tokens[0]
        owner.children["x"] = owner  # A distinct lexical member naming the same target.
        self.assertIs(declaration_target(owner, "x", program, token, initialized=True), owner)

    def test_ordinary_owner_reference_and_standalone_write_are_unchanged(self):
        from compiler import Backend
        source = "P:\n    x:\n        return: int\n        run:\n            x := 1\n            return: 0\n"
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux", entry="P\\x\\run")
        owner = program.roots[0].children["x"]
        method = owner.children["run"]
        self.assertIs(resolve(method, "x", program), owner)
        with self.assertRaisesRegex(BootstrapError, "assignment requires a writable place"):
            Backend(program, ABI).compile(method, [])

    def test_initialized_owner_field_legacy_path_lowers_in_memory(self):
        from compiler import Backend
        source = ("P:\n    x:\n        int: x := 3\n        return: int\n        run:\n"
                  "            if: P\\x\\x != 3\n                return: 1\n            return: x\n")
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux", entry="P\\x\\run")
        method = resolve(program.roots[0], "P\\x\\run", program)
        field = resolve(program.roots[0], "P\\x\\x", program)
        backend = Backend(program, ABI)
        generated = backend.compile(method, [])  # C text only, no compiler or execution.
        self.assertIn(backend.graph_place(field), generated)

    def test_type_head_ignores_module_root_fallback_only_for_role_selection(self):
        source = "Parser:\n    phase:\n        int:\n            layout := 1\n"
        ordinary = "layout:\n    int: value := 7\n"
        registry = "layout:\n    R:\n        int: value\nend: layout\nsys\\c\\layout:\n"
        for foreign in (None, ordinary, registry):
            with self.subTest(foreign=foreign):
                sources = [(SOURCE, source)]
                if foreign is not None:
                    sources.append(("other.lm2", foreign))
                program = analyze(sources, abi=ABI, target_os="linux")
                parser = next(root for root in program.roots if root.name == "Parser")
                phase = resolve(parser, "Parser\\phase", program)
                field = resolve(phase, "layout", program)
                self.assertEqual((field.name, field.type.kind, field.init.value), ("layout", "scalar", "1"))
                self.assertFalse(program.data_head_writes)
                if foreign is not None:
                    foreign_root = resolve(parser, "layout", program)
                    self.assertEqual(foreign_root.name, "layout")
                    if foreign == ordinary:
                        self.assertEqual(resolve(parser, "layout\\value", program).name, "value")
                    else:
                        self.assertEqual(program.c_layouts["R"].fields[0].name, "value")

    def test_lexical_structure_is_not_shadowed_by_initialized_field(self):
        source = "P:\n    layout:\n        int: value\n    phase:\n        int: layout := 1\n"
        with self.assertRaisesRegex(BootstrapError, "unsupported write to a non-field DATA target"):
            read(source)

    def test_duplicate_bare_field_is_refused(self):
        with self.assertRaisesRegex(BootstrapError, "duplicate declaration|unsupported known"):
            read("P:\n    int: x\n    int: x\n")

    def test_vertical_existing_field_is_not_hidden_by_owner_name(self):
        program = read("P:\n    source:\n        int: source\n        int:\n            source := 4\n")
        owner = resolve(program.roots[0], "P\\source", program)
        field = resolve(owner, "source", program)
        self.assertIs(next(iter(program.data_head_writes.values()))[0], field)

    def test_old_named_initializer_without_assignment_is_not_used(self):
        try:
            program = read("P:\n    int: x 5\n")
        except BootstrapError as error:
            # A consumer may explicitly refuse this form; it need not reject
            # it as syntax if its ordinary graph retains a separate value.
            message = str(error).lower()
            self.assertTrue(any(word in message for word in
                                ("unsupported", "not supported", "refus", "legacy", "initializer", ":=")), message)
            return
        self.assertIsNone(one_field(program, "x").init)


if __name__ == "__main__":
    unittest.main()
