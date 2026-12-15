"""Host contract checks for grouped expressions; these do not execute LMX source."""
from dataclasses import dataclass
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import expression_grouping_reference as ref
from operand_depth_reference import ABSENT, DepthExpression


@dataclass
class Group:
    items: tuple
    parent: object
    name: str | None = None
    separators: tuple = ()


class View(ref.GraphView):
    def __init__(self, operations): self.operations = operations
    def resolve(self, node, context):
        return node.target if isinstance(node, ref.LmxLink) else node
    def is_structure(self, node): return isinstance(node, Group)
    def name(self, node): return node.name
    def parent(self, node): return node.parent
    def fields(self, node): return node.items
    def separator_after(self, owner, index):
        return index in getattr(owner, "separators", ())
    def binding(self, node, context):
        return self.operations.get(node) if isinstance(node, str) else None
    def bindings(self, node, context):
        result = self.binding(node, context)
        if result is None: return ()
        return result if isinstance(result, tuple) else (result,)


def shape(item):
    if item is ABSENT: return None
    if isinstance(item, ref.LeftView): return shape(item.region)
    if isinstance(item, ref.Unit): return item.node if item.kind == "atom" else item.kind
    if isinstance(item, ref.Apply):
        return (item.operation.name, shape(item.left), shape(item.right))
    if isinstance(item, ref.PreparedAtom): return shape(item.value)
    if isinstance(item, ref.PreparedGroup): return ("group", tuple(map(shape, item.items)))
    return tuple(map(shape, item))


class Contracts(unittest.TestCase):
    def setUp(self):
        self.owner = object()
        self.context = ref.Context(self.owner, object())
        self.ops = {
            "+": ref.Binding("+", 100, required=frozenset(("left", "right"))),
            "*": ref.Binding("*", 110, required=frozenset(("left", "right"))),
            "**": ref.Binding("**", 131, True, required=frozenset(("left", "right"))),
            "neg": ref.Binding("neg", 130, prefix_priority=130, left_name=None),
            "++": ref.Binding("++", 150, right_name=None),
            ":=": ref.Binding(":=", 10, True, required=frozenset(("left", "right"))),
            "op": ref.Binding("op", 70),
        }
        self.view = View(self.ops)
        self.planner = ref.Planner(self.view)

    def group(self, *items): return Group(items, self.owner)
    def plan(self, *items, linear=False):
        planner = ref.Planner(self.view, linear=linear)
        return planner.plan(self.group(*items), self.context)
    def prepared(self, *items):
        return ref.normalize_expression(self.plan(*items), self.planner)
    def stream(self, *items): return ref.ExpansionSession(items, self.view, self.context)

    def test_binary_has_one_right_and_leaves_neighbor(self):
        self.assertEqual(shape(self.plan(1, "+", 2, 3)), (("+", 1, 2), 3))

    def test_prefix_has_only_right_and_suffix_only_left(self):
        prefix = self.plan("neg", 5)[0]
        suffix = self.plan(5, "++")[0]
        self.assertIs(prefix.left, ABSENT)
        self.assertEqual(shape(prefix.right), 5)
        self.assertEqual(shape(suffix.left), 5)
        self.assertIs(suffix.right, ABSENT)

    def test_binary_cannot_silently_become_prefix(self):
        with self.assertRaisesRegex(ValueError, "left"):
            self.plan("+", 1, 2)

    def test_required_side_cannot_be_synthesized(self):
        for items in [(1, "+"), ("neg",), ("++", 1)]:
            with self.assertRaises(ValueError): self.plan(*items)

    def test_one_binding_supports_three_uses_and_resets_missing_sides(self):
        self.ops["acceleration"] = ref.Binding("acceleration", 110,
                                                left_name="a", right_name="b")
        seen = []

        class Method:
            def operation_type(method, left, right, namespace):
                # Numeric admission fixture. Inspect ready types only.
                types = {type(shape(side)) for side in (left, right) if side is not ABSENT}
                return float if float in types else int

            def invoke(method, call, namespace, evaluate):
                common, a, b = (call.fields[k] for k in ("T", "a", "b"))
                seen.append((common, tuple((k, v) for k, v in call.fields.items() if k == "depth")))
                if a is None:
                    call.require("b")
                    return ref.MethodOutcome(shape(b) / 2)
                return ref.MethodOutcome(shape(a) * 2, a.region)

        op = "acceleration"
        for inputs, expected in [((8, op), 16), ((op, 8), 4), ((8, op, 3), 16),
                                 ((0, op, 8), 0), ((8, op, 3.5), 16),
                                 ((3.5, ref.DecoratedOperation(op, 0), 8), 7)]:
            plan = self.plan(*inputs)
            self.assertEqual(len(plan), 1)
            self.assertIs(plan[0].operation, self.ops[op])
            self.assertEqual(ref.receive_application(plan[0], Method(), {}, None), expected)
        self.assertEqual(seen, [(int, ())] * 4 + [(float, ()), (float, (("depth", 0),))])

    def test_required_limits_uses_with_arbitrary_parameter_names(self):
        for needed in ((), ("x",), ("y",), ("x", "y")):
            self.ops["f"] = ref.Binding("f", 80, left_name="x", right_name="y",
                                        required=frozenset(needed))
            self.assertEqual(shape(self.plan(1, "f", 2)), (("f", 1, 2),))
            for inputs, absent in [(("f", 2), "x"), ((1, "f"), "y")]:
                if absent in needed:
                    with self.assertRaises(ValueError):
                        self.plan(*inputs)
                else:
                    self.assertEqual(len(self.plan(*inputs)), 1)

    def test_direct_and_grouped_use_one_method_and_one_formal_order(self):
        # The host parameter names are legal LMX input names too.
        binding = self.ops["scaled"] = ref.Binding(
            "scaled", 100, type_name="kind", left_name="namespace", right_name="evaluate",
            required=frozenset(("kind", "namespace", "evaluate", "depth")))
        calls, scope = [], object()

        class Method:
            def operation_type(method, left, right, namespace):
                self.assertIs(namespace, scope)
                return int

            def invoke(method, call, namespace, evaluate):
                calls.append(call)
                self.assertIs(namespace, scope)
                self.assertEqual(tuple(call.fields), ("kind", "namespace", "evaluate", "depth"))
                self.assertIs(call.fields["kind"], int)
                left, right = call.fields["namespace"], call.fields["evaluate"]
                return ref.MethodOutcome(shape(left) + shape(right) * call.fields["depth"],
                                         left.region)

        method = Method()
        grouped, = self.plan(2, ref.DecoratedOperation("scaled", 3), 5)
        result = ref.receive_application(grouped, method, scope, None)
        direct = ref.OperationUse("scaled", (int, grouped.left, grouped.right), self.context, 3)
        ordinary = ref.invoke_method(direct, binding.inputs, method, scope, None,
                                     required=binding.required)
        self.assertEqual((result, ordinary.value), (17, 17))
        self.assertEqual(calls[0].fields, calls[1].fields)
        self.assertIsNot(calls[0].fields, calls[1].fields)
        self.assertEqual(calls[0].supplied, binding.required)

    def test_code_required_distinguishes_unfilled_side_from_zero(self):
        self.ops["need"] = ref.Binding("need", 80, left_name="x", right_name="y")
        seen = []

        class Method:
            def operation_type(method, *args): return int

            def invoke(method, call, namespace, evaluate):
                seen.append(call)
                call.require("x")  # Reached in CODE, not a DATA constraint.
                return ref.MethodOutcome(shape(call.fields["x"]), call.fields["x"].region)

        method = Method()
        self.assertEqual(ref.receive_application(self.plan(0, "need")[0], method, {}, None), 0)
        with self.assertRaisesRegex(ValueError, "required argument missing: x"):
            ref.receive_application(self.plan("need", 1)[0], method, {}, None)
        self.assertIsNone(seen[1].fields["x"])
        self.assertEqual(seen[0].supplied, {"T", "x"})
        self.assertEqual(seen[1].supplied, {"T", "y"})

    def test_data_required_depth_checks_both_spellings_and_accepts_zero(self):
        binding = self.ops["probe"] = ref.Binding(
            "probe", 80, left_name=None, right_name="x", required=frozenset(("x", "depth")))
        entries = []

        class Method:
            def operation_type(method, *args): return int

            def invoke(method, call, namespace, evaluate):
                entries.append(call)
                return ref.MethodOutcome(call.fields["depth"])

        method = Method()
        with self.assertRaisesRegex(ValueError, "depth"):
            ref.receive_application(self.plan("probe", 8)[0], method, {}, None)
        with self.assertRaisesRegex(ValueError, "depth"):
            ref.invoke_method(ref.OperationUse("probe", (int, 8), self.context),
                              binding.inputs, method, {}, None, required=binding.required)
        self.assertEqual(entries, [])
        app, = self.plan(ref.DecoratedOperation("probe", 0), 8)
        self.assertEqual(ref.receive_application(app, method, {}, None), 0)
        self.assertEqual(tuple(entries[0].fields), ("T", "x", "depth"))

    def test_binding_does_not_rank_candidates_by_side_count(self):
        self.ops["both"] = (ref.Binding("a", 80, left_name=None), ref.Binding("b", 80))
        with self.assertRaisesRegex(ValueError, "resolved"):
            self.plan(1, "both", 2)

    def test_priority_and_right_associative_power(self):
        self.assertEqual(shape(self.plan(1, "+", 2, "*", 3)), (("+", 1, ("*", 2, 3)),))
        self.assertEqual(shape(self.plan(2, "**", 3, "**", 2)), (("**", 2, ("**", 3, 2)),))

    def test_power_and_unary_direction(self):
        self.assertEqual(shape(self.plan("neg", 2, "**", 2)), (("neg", None, ("**", 2, 2)),))
        self.assertEqual(shape(self.plan(2, "**", "neg", 2)), (("**", 2, ("neg", None, 2)),))

    def test_linear_ignores_precedence_and_association(self):
        self.assertEqual(shape(self.plan(1, "+", 2, "*", 3, linear=True)), (("*", ("+", 1, 2), 3),))
        self.assertEqual(shape(self.plan(2, "**", 3, "**", 2, linear=True)), (("**", ("**", 2, 3), 2),))

    def test_groups_are_one_argument_on_each_side(self):
        app = self.prepared(self.group("a", "b"), "op", self.group("b", "a"))[0]
        self.assertEqual(shape(app), ("op", ("group", ("a", "b")), ("group", ("b", "a"))))

    def test_single_argument_normalizes_with_source_identity(self):
        for source, expected in [(self.group(), ("group", ())), (self.group(1), 1),
                                 (self.group(self.group(1)), 1),
                                 (self.group(1, "+", 2), ("+", 1, 2))]:
            result = self.prepared(source)
            self.assertEqual(shape(result), (expected,))
            self.assertIs(result[0].raw, source)

    def test_custom_infix_and_comma_use_their_own_level(self):
        self.ops["myOperator"] = ref.Binding("myOperator", 120)
        def planned(items, separators):
            raw = Group(tuple(items), self.owner, separators=separators)
            return shape(ref.normalize_expression(self.planner.plan(raw, self.context), self.planner))
        for separators in [(), (0, 1)]:
            rhs = Group((1, 2, 3), self.owner, separators=separators)
            side = ("myOperator", 3, ("group", (1, 2, 3)))
            self.assertEqual(planned((1, "+", 2, "+", 3, "myOperator", rhs, "+", 4), ()),
                             (("+", ("+", ("+", 1, 2), side), 4),))
            items = (1, "+", 2, 3, "myOperator", rhs, "+", 4)
            for boundary in [(), (2,)]:
                self.assertEqual(planned(items, boundary), (("+", 1, 2), ("+", side, 4)))
        with self.assertRaisesRegex(ValueError, "right"):
            planned((1, "+", 2), (1,))

    def test_fuse_consumes_the_same_grouped_scalar_expression(self):
        import array_expression_reference as tensor

        def prepared_operation(plan):
            if isinstance(plan, ref.PreparedAtom):
                return prepared_operation(plan.value)
            if isinstance(plan, ref.Apply):
                return tensor.op(plan.operation.name, prepared_operation(plan.left.region),
                                 prepared_operation(plan.right))
            return plan.node

        link = ref.LmxLink(self.group(2, "+", 3))
        grouped, = self.prepared(10, "*", link)
        self.assertEqual(shape(grouped), ("*", 10, ("+", 2, 3)))
        operation = prepared_operation(grouped)
        profile = tensor.python_profile()
        self.assertEqual(tensor.evaluate(operation, profile=profile), 50)
        self.assertEqual(tensor.fuse(operation, profile=profile), 50)

    def test_sole_group_has_no_special_argument_opening(self):
        source = self.group(1, 2, 3)
        result = ref.expose_sequence(self.plan(source), self.planner)
        self.assertEqual(len(result), 1)
        self.assertEqual(shape(result), (("group", (1, 2, 3)),))

    def test_array_like_value_does_not_trigger_lmx_expansion(self):
        array = [1, 2, 3]
        stream = self.stream(array)
        self.assertIs(stream.next_ready(), array)
        self.assertIs(stream.next_ready(), ABSENT)

    def test_static_link_retains_one_group_at_any_position(self):
        target = Group((2, 3), object(), "S")
        self.assertEqual(shape(self.prepared(1, ref.LmxLink(target), 4)), (1, ("group", (2, 3)), 4))

    def test_link_address_preserves_target_value_but_not_link_type(self):
        target = Group((2, 3), object(), "S")
        link = ref.LmxLink(target)
        pointer = ref.address_of_link(link)
        self.assertIs(pointer.target, link.target)
        self.assertIsNot(pointer.target, link)
        self.assertFalse(self.view.is_lmx(pointer))
        self.assertEqual(shape(self.plan("p", ":=", pointer)), ((":=", "p", pointer),))
        # A pointer destination gives no exemption to a bare lmx-link RHS.
        self.assertEqual(shape(self.prepared("p", ":=", link)), ((":=", "p", ("group", (2, 3))),))

    def test_link_address_lowering_does_not_replay_producer(self):
        calls = []
        target = Group((2, 3), object(), "Computed")
        def produce():
            calls.append("called")
            return ref.LmxLink(target)
        obtained = produce()
        pointer = ref.address_of_link(obtained)
        stream = self.stream(pointer)
        self.assertIs(stream.next_ready(), pointer)
        self.assertIs(stream.next_ready(), ABSENT)
        self.assertIs(pointer.target, target)
        self.assertEqual(calls, ["called"])

    def test_nested_links_preserve_each_group(self):
        inner = Group((2, 3), object(), "Inner")
        outer = Group((ref.LmxLink(inner), 4), object(), "Outer")
        self.assertEqual(shape(self.prepared(1, ref.LmxLink(outer), 5)), (1, ("group", (("group", (2, 3)), 4)), 5))

    def test_link_expression_keeps_its_operator_scope(self):
        target = Group((2, "+", 3), object(), "S")
        self.assertEqual(shape(self.prepared(10, "*", ref.LmxLink(target))),
                         (("*", 10, ("+", 2, 3)),))
        target = Group((2, "+"), object(), "unfinished")
        with self.assertRaisesRegex(ValueError, "right"):
            self.prepared(ref.LmxLink(target), 3)

    def test_lmx_operator_is_not_opened_as_data(self):
        operand = ref.LmxLink("+")
        app = self.plan(1, operand, 2)[0]
        self.assertIs(app.operation_raw, operand)
        self.assertEqual(shape(app), ("+", 1, 2))

    def test_parent_and_source_graph_unchanged(self):
        parent = object()
        target = Group((1, 2), parent, "S")
        before = target.items
        self.plan(ref.LmxLink(target))
        self.assertIs(target.parent, parent)
        self.assertIs(target.items, before)

    def test_deferred_result_is_not_executed_by_grouping(self):
        calls = []
        deferred = ref.DeferredOccurrence(lambda: calls.append(1))
        with self.assertRaises(ref.NeedsValue) as caught:
            self.plan(1, deferred, 4)
        self.assertEqual(calls, [])
        self.assertEqual(caught.exception.ready, (1,))
        self.assertIs(caught.exception.session.pending, deferred)

    def test_computed_lmx_uses_same_loop_without_replaying_effect(self):
        calls = []
        target = Group((2, 3), object(), "Computed")
        deferred = ref.DeferredOccurrence(lambda: calls.append("called") or ref.LmxLink(target))
        stream = self.stream(1, deferred, 4)
        self.assertEqual(stream.next_ready(), 1)
        self.assertIs(stream.next_ready(), deferred)
        self.assertIs(stream.next_ready(), deferred)
        self.assertEqual(calls, [])
        stream.resume(deferred.obtain())
        self.assertIs(stream.next_ready().target, target)
        self.assertEqual(stream.next_ready(), 4)
        self.assertIs(stream.next_ready(), ABSENT)
        self.assertEqual(calls, ["called"])
        self.assertEqual(len(stream.completed), 1)

    def test_computed_operator_is_classified_before_expansion(self):
        deferred = ref.DeferredOccurrence(lambda: ref.LmxLink("+"))
        stream = self.stream(1, deferred, 2)
        first = stream.next_ready()
        self.assertIs(stream.next_ready(), deferred)
        stream.resume(deferred.obtain())
        operand, second = stream.next_ready(), stream.next_ready()
        plan = self.planner.plan_ready(object(), (first, operand, second), self.context)
        self.assertEqual(shape(plan), (("+", 1, 2),))

    def test_skipped_branch_does_not_obtain_computed_lmx(self):
        calls = []
        skipped = ref.DeferredOccurrence(lambda: calls.append("unexpected"))
        selected = ref.DeferredOccurrence(lambda: 42)
        # The receiving conditional requests only the selected occurrence.
        chosen = selected if True else skipped
        stream = self.stream(chosen)
        pending = stream.next_ready()
        stream.resume(pending.obtain())
        self.assertEqual(stream.next_ready(), 42)
        self.assertEqual(calls, [])

    def test_different_occurrences_keep_separate_effects(self):
        calls = []
        obtain = lambda: calls.append(len(calls)) or ref.LmxLink(self.group(7))
        stream = self.stream(ref.DeferredOccurrence(obtain), ref.DeferredOccurrence(obtain))
        for _ in range(2):
            pending = stream.next_ready()
            stream.resume(pending.obtain())
            self.assertEqual(stream.next_ready().target.items, (7,))
        self.assertEqual(calls, [0, 1])

    def test_depth_is_not_obtained_by_planning(self):
        calls = []
        source = DepthExpression("depthCall", calls)
        app = self.plan(1, ref.DecoratedOperation("+", source), 2)[0]
        self.assertIs(app.depth, source)
        self.assertEqual(calls, [])

    def test_demanded_transport_preserves_one_group_and_gets_depth_once(self):
        calls = []
        source = DepthExpression("depthCall", calls)
        group = self.group(2, 3)
        app = self.plan(1, ref.DecoratedOperation("op", source), group)[0]
        class Method:
            def operation_type(method, left, right, namespace):
                return object

            def invoke(method, call, namespace, evaluate):
                left, right = call.fields["left"], call.fields["right"]
                self.assertEqual(call.fields["depth"], 2)
                self.assertIs(right.node, group)
                return ref.MethodOutcome(8, left.region)
        result = ref.receive_application(app, Method(), {}, lambda _: self.fail("eager value"),
            lambda expression, context: calls.append(expression) or 2)
        self.assertEqual(result, 8)
        self.assertEqual(calls, ["depthCall"])

    def test_grouping_passes_the_whole_left_and_right_groups_to_assignment(self):
        # 1 + v := 2 + 3 (E34): := groups by its priorities and its template (6bdbb034f). The grouper passes the whole
        # left group 1 + v and the whole right group 2 + 3, and never refuses. The adjacent v is not the destination.
        app = self.plan(1, "+", "v", ":=", 2, "+", 3)[0]
        self.assertEqual(shape(app.left.region), ("+", 1, "v"))
        self.assertIsNone(app.left.occurrence)
        self.assertEqual(shape(app.right), ("+", 2, 3))

    def test_assignment_refuses_a_left_group_without_a_place_before_any_store(self):
        # 14.2 #group-assign: the assignment consumer resolves left PLACE occurrences and checks before the first store.
        # The refusal belongs to the assignment contract, not to the grouping (the author's correction).
        app = self.plan(1, "+", "v", ":=", 2, "+", 3)[0]
        stores = []
        class Assignment:
            def operation_type(method, left, right, namespace):
                return object

            def invoke(method, call, namespace, evaluate):
                left = call.fields["left"]
                if left.occurrence is None:
                    raise ValueError("assignment: the left group has no PLACE occurrence")
                stores.append(left.occurrence)
                return ref.MethodOutcome(5, left.region)
        with self.assertRaisesRegex(ValueError, "no PLACE occurrence"):
            ref.receive_application(app, Assignment(), {}, lambda _: self.fail("eager value"),
                lambda expression, context: 2)
        self.assertEqual(stores, [])

    def test_lone_place_is_the_assignment_occurrence(self):
        # 1 + (v := 2) + 3 (E34A): the assignment inside the group has the place v by itself as its left argument
        app = self.plan("v", ":=", 2)[0]
        self.assertEqual(app.left.occurrence.node, "v")
        self.assertEqual(shape(app.left.region), "v")

    def test_assignment_captures_all_rhs_before_stores(self):
        data, events = {"a": 1, "b": 2, "c": 3}, []
        def read(name):
            events.append("read " + name)
            return data[name]
        def validate(targets, values):
            self.assertEqual(events, ["read b", "read c", "read a"])
        def store(name, value):
            events.append("write " + name)
            data[name] = value
        ref.elementwise_assignment(("a", "b", "c"), ("b", "c", "a"), read, validate, store)
        self.assertEqual(data, {"a": 2, "b": 3, "c": 1})

    def test_assignment_admission_failure_precedes_every_store(self):
        writes = []
        def reject(*args): raise ValueError("admission")
        with self.assertRaises(ValueError):
            ref.elementwise_assignment(("a",), (1,), lambda x: x, reject,
                                       lambda *args: writes.append(args))
        self.assertEqual(writes, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
