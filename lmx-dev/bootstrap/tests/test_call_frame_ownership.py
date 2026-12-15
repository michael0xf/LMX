"""Call frames keep their own places, including when the owner is already active."""

from pathlib import Path
import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from flow import Cell, Context, MEMO_REPORT, Place, State, Value, _Analysis, _concrete_cell, _number_table, _sym_cell, validate_entry
from compiler import Backend
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError
from test_m1_data_default_demand import function_body


ABI = NumericABI.for_model("lp64")


class CallFrameOwnership(unittest.TestCase):
    def test_sibling_call_writes_its_own_place_and_restores_the_owner(self):
        source = """P:
    D:
        x :int 1
        return: int
        change:
            x := 2
            return: x
        run:
            change()
            return: x
    Entry:
        return: int
        run:
            return: D\\run()
"""
        program = analyze([("call-frames.lm2", source)], abi=ABI,
                          entry="P\\Entry\\run", target_os="linux")
        owner = resolve(program.roots[0], "P\\D", program)
        entry = resolve(program.roots[0], "P\\Entry\\run", program)
        analysis = _Analysis(program)
        analysis.memo_enabled = False
        writes = []
        original = analysis.write

        def observe(destination, value, state, expr):
            if (getattr(destination, "field", None) is owner.fields["x"]
                    and analysis.contexts and analysis.contexts[-1].scope.name == "change"):
                caller = next(ctx for ctx in reversed(analysis.contexts[:-1])
                              if ctx.scope.name == "run" and ctx.scope.parent is owner)
                writes.append((destination.activation, caller.bindings[owner][1]))
            return original(destination, value, state, expr)

        state = State()
        with patch.object(analysis, "write", side_effect=observe):
            analysis.call(entry, [], Context(entry), state)
        self.assertEqual(len(writes), 1)
        self.assertNotEqual(*writes[0], "callee and caller must have distinct x places")
        self.assertNotIn(owner, state.active)

    def test_recursive_call_does_not_bind_the_callers_formal_place(self):
        source = """P:
    D:
        n :int
        return: int
        recur:
            if: n <= 1
                return: 1
            return: n * recur(n - 1)
    Entry:
        return: int
        run:
            return: D\\recur(5)
"""
        program = analyze([("recursive-frames.lm2", source)], abi=ABI,
                          entry="P\\Entry\\run", target_os="linux")
        owner = resolve(program.roots[0], "P\\D", program)
        entry = resolve(program.roots[0], "P\\Entry\\run", program)
        analysis = _Analysis(program)
        analysis.memo_enabled = False
        bindings = []
        original = analysis.write

        def observe(destination, value, state, expr):
            if getattr(destination, "field", None) is owner.fields["n"]:
                callers = [ctx for ctx in analysis.contexts if ctx.scope.name == "recur"]
                if callers:
                    bindings.append((destination.activation, callers[-1].bindings[owner][1]))
            return original(destination, value, state, expr)

        with patch.object(analysis, "write", side_effect=observe):
            analysis.call(entry, [], Context(entry), State())
        self.assertTrue(bindings)
        self.assertTrue(all(callee != caller for callee, caller in bindings))

    def test_inherited_pending_place_refers_to_fact_not_previous_cell(self):
        # @x demands a pending default, so a pending-F alias cannot arise in source.
        source = """P:
    D:
        x :int make()
        return: int
        make:
            return: 7
        leaf:
            return: x
        both:
            value :int leaf()
            return: value + x
"""
        program = analyze([("pending-fact.lm2", source)], abi=ABI,
                          entry="P\\D\\both", target_os="linux")
        owner = resolve(program.roots[0], "P\\D", program)
        entry = resolve(program.roots[0], "P\\D\\both", program)
        analysis = _Analysis(program)
        analysis.memo_enabled = False
        observed = []
        original = analysis.context

        def capture(scope, state):
            if scope.name == "leaf":
                caller = next(ctx for ctx in reversed(analysis.contexts) if ctx.scope is entry)
                outer = Place("data", owner.fields["x"], caller.bindings[owner][1])
                inner = Place("data", owner.fields["x"], state.active[owner])
                observed.append((outer, inner, state.cells[outer].deferred_source,
                                 state.cells[inner].deferred_source))
            return original(scope, state)

        with patch.object(analysis, "context", side_effect=capture):
            analysis.call(entry, [], Context(entry), State())
        self.assertEqual(len(observed), 1)
        outer, inner, origin_fact, inherited_fact = observed[0]
        self.assertNotEqual(outer, inner)
        self.assertIsNotNone(origin_fact)
        self.assertEqual(origin_fact, inherited_fact)
        self.assertEqual(inherited_fact.space, "fact")
        self.assertNotEqual(inherited_fact, outer)

    def test_meet_keeps_maybe_ready_fact_and_drops_differing_aliases(self):
        source = """P:
    D:
        x :int 1
        y :int 2
        p :@int
        return: int
        run:
            return: 0
"""
        program = analyze([("fact-meet.lm2", source)], abi=ABI,
                          entry="P\\D\\run", target_os="linux")
        owner = resolve(program.roots[0], "P\\D", program)
        pointer = owner.fields["p"]
        place = Place("data", pointer, 10)
        fact = Place("fact", pointer, 10)
        left = Place("data", owner.fields["x"], 10)
        right = Place("data", owner.fields["y"], 10)
        ready = State({owner: 10}, {place: Cell(True, value=Value(left, pointer.type)), fact: Cell()})
        pending = State({owner: 10}, {place: Cell(value=Value(right, pointer.type), deferred_source=fact), fact: Cell()})
        result = _Analysis(program).meet([ready, pending]).cells[place]
        self.assertFalse(result.ready)
        self.assertTrue(result.maybe_ready)
        self.assertEqual(result.deferred_source, fact)
        self.assertIsNone(result.value.target)
        context = Context(resolve(program.roots[0], "P\\D\\run", program))
        state = State({owner: 10}, {place: result, fact: Cell()})
        encoded = _sym_cell(result, _number_table(state, context))
        self.assertEqual(_concrete_cell(encoded, state, context, None), result)

    def test_initializer_helper_writes_its_originating_lexical_frame(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_lazy_self_write.lm2"
        program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                          entry="probe\\run", target_os="linux")
        owner = resolve(program.roots[0], "probe\\Worker", program)
        entry = resolve(program.roots[0], "probe\\run", program)
        analysis = _Analysis(program)
        analysis.memo_enabled = False
        observed = []
        original = analysis.write

        def capture(destination, value, state, expr):
            if getattr(destination, "field", None) is owner.fields["x"]:
                outer = next((ctx for ctx in reversed(analysis.contexts) if ctx.scope.name == "outer"), None)
                leaf = next((ctx for ctx in reversed(analysis.contexts) if ctx.scope.name == "leaf"), None)
                if outer is not None and leaf is not None:
                    observed.append((destination.activation, outer.bindings[owner][1], leaf.bindings[owner][1]))
            return original(destination, value, state, expr)

        with patch.object(analysis, "write", side_effect=capture):
            analysis.call(entry, [], Context(entry), State())
        self.assertEqual(len(observed), 1)
        actual, outer, leaf = observed[0]
        self.assertEqual(actual, outer)
        self.assertNotEqual(actual, leaf)

    def test_refusal_restores_the_previously_active_owner(self):
        source = """P:
    D:
        x :int
        return: int
        fail:
            return: x
"""
        program = analyze([("restore.lm2", source)], abi=ABI,
                          entry="P\\D\\fail", target_os="linux")
        owner = resolve(program.roots[0], "P\\D", program)
        entry = resolve(program.roots[0], "P\\D\\fail", program)
        state = State({owner: 123})
        analysis = _Analysis(program)
        with self.assertRaisesRegex(BootstrapError, "read of uninitialized place"):
            analysis.call(entry, [], Context(entry), state)
        self.assertEqual(state.active[owner], 123)

    def test_inactive_lexical_owner_is_shared_with_initializer_helper(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_lazy_inactive_owner.lm2"
        program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                          entry="probe\\run", target_os="linux")
        owner = resolve(program.roots[0], "probe\\Outer", program)
        entry = resolve(program.roots[0], "probe\\run", program)
        analysis = _Analysis(program)
        analysis.memo_enabled = False
        observed = []
        original = analysis.write

        def capture(destination, value, state, expr):
            if getattr(destination, "field", None) is owner.fields["x"]:
                reader = next((ctx for ctx in reversed(analysis.contexts)
                               if ctx.scope.path == ("probe", "Outer", "Worker", "read")), None)
                if reader is not None:
                    observed.append(((destination.space, destination.activation), reader.bindings[owner]))
            return original(destination, value, state, expr)

        with patch.object(analysis, "write", side_effect=capture):
            analysis.call(entry, [], Context(entry), State())
        self.assertGreaterEqual(len(observed), 1)
        self.assertTrue(all(actual == caller for actual, caller in observed))

    def test_unused_ancestor_is_not_prepared_for_an_unrelated_call(self):
        source = """P:
    Outer:
        unused :int 1
        Utility:
            return: int
            run:
                return: 0
        Worker:
            return: int
            read:
                return: Utility\\run()
    return: int
    run:
        return: Outer\\Worker\\read()
"""
        program = analyze([("unused-owner.lm2", source)], abi=ABI,
                          entry="P\\run", target_os="linux")
        root = program.roots[0]
        entry = resolve(root, "P\\run", program)
        worker = resolve(root, "P\\Outer\\Worker\\read", program)
        outer = resolve(root, "P\\Outer", program)
        backend = Backend(program, ABI)
        backend.compile(entry, [])
        self.assertNotIn(outer, backend.method_owners[worker])

    def test_capture_does_not_change_the_frame_program(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_lazy.lm2"
        source = fixture.read_text(encoding="utf-8")
        outputs = []
        for capture in (False, True):
            program = analyze([(str(fixture), source)], abi=ABI, entry="probe\\run", target_os="linux")
            entry = resolve(program.roots[0], "probe\\run", program)
            validate_entry(program, entry)
            outputs.append(Backend(program, ABI).compile(entry, [], capture_graph=capture))
        self.assertEqual(outputs[0], outputs[1])

    def test_dynamic_lexical_owner_is_only_a_lazy_marker_at_prepare(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_dynamic_lexical.lm2"
        program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                          entry="probe\\run", target_os="linux")
        root = program.roots[0]
        entry = resolve(root, "probe\\run", program)
        method = resolve(root, "probe\\Outer\\Worker\\dynamic", program)
        outer = resolve(root, "probe\\Outer", program)
        validate_entry(program, entry)
        backend = Backend(program, ABI)
        code = backend.compile(entry, [])
        body = function_body(code, "prepare_" + backend.name(method))
        self.assertIn("lm_lazy_activation(", body)
        self.assertNotIn("lm_prepare_" + backend.name(outer) + "(e)", body)
        self.assertNotIn("lm_seed_" + backend.name(outer) + "(e", body)

    def test_lexical_markers_remain_activations_until_materialized(self):
        fixture = Path(__file__).parent / "fixtures" / "call_stack_marker_alignment.lm2"
        program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                          entry="probe\\run", target_os="linux")
        entry = resolve(program.roots[0], "probe\\run", program)
        validate_entry(program, entry)
        backend = Backend(program, ABI)
        code = backend.compile(entry, [])
        self.assertIn("LmActivation *lexical_", code)
        self.assertNotRegex(code, r"Frame_\w+ \*\w+ = \(Frame_\w+ \*\)(?:lm_outer\(|e->cells\[)")
        self.assertNotRegex(code, r"pending->c[1-9]\d* = \(Frame_\w+ \*\)lm_outer\(")
        self.assertIn("(Frame_", code)
        self.assertIn("*)lm_data(e,", code)

    def test_frame_storage_requires_proof_and_excludes_addressed_places(self):
        fixtures = Path(__file__).parent / "fixtures"
        for filename, validated, expected_stack in (
            ("call_frame_allocation_scale.lm2", True, True),
            ("call_frame_allocation_scale.lm2", False, False),
            ("call_frame_allocation_escape.lm2", True, False),
        ):
            with self.subTest(filename=filename, validated=validated):
                fixture = fixtures / filename
                program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                                  entry="probe\\run", target_os="linux")
                root = program.roots[0]
                entry = resolve(root, "probe\\run", program)
                worker = resolve(root, "probe\\Outer\\Worker", program)
                method = resolve(root, "probe\\Outer\\Worker\\run", program)
                if validated:
                    validate_entry(program, entry)
                backend = Backend(program, ABI)
                code = backend.compile(entry, [])
                self.assertEqual(backend.stack_safe(worker), expected_stack)
                prepare = function_body(code, "prepare_" + backend.name(method))
                storage = "&local->frame" if expected_stack else "NULL"
                self.assertIn("lm_prepare_" + backend.name(worker) + "(e, " + storage + ")", prepare)

    def test_failed_revalidation_discards_the_earlier_frame_proof(self):
        source = "P:\n    return: int\n    run:\n        return: 1\n"
        program = analyze([("proof.lm2", source)], abi=ABI, entry="P\\run", target_os="linux")
        entry = resolve(program.roots[0], "P\\run", program)
        validate_entry(program, entry)
        self.assertIn(entry, program.frame_proof_entries)
        with patch.object(_Analysis, "call", side_effect=BootstrapError("proof interrupted")):
            with self.assertRaisesRegex(BootstrapError, "proof interrupted"):
                validate_entry(program, entry)
        self.assertNotIn(entry, program.frame_proof_entries)

    def test_indirect_array_address_does_not_escape_unrelated_owners(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_indirect_address.lm2"
        program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                          entry="probe\\run", target_os="linux")
        entry = resolve(program.roots[0], "probe\\run", program)
        unrelated = resolve(program.roots[0], "probe\\Unrelated", program)
        validate_entry(program, entry)
        backend = Backend(program, ABI)
        backend.compile(entry, [])
        self.assertTrue(backend.stack_safe(unrelated))
        self.assertNotIn("probe\\Unrelated", [row["owner"] for row in backend.frame_storage_report()["arena"]])

    def test_optional_storage_report_does_not_change_c(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_allocation_escape.lm2"
        outputs = []
        with tempfile.TemporaryDirectory() as directory:
            for enabled in (False, True):
                env = {"LMX_BOOTSTRAP_FRAME_REPORT_DIR": directory} if enabled else {}
                with patch.dict(os.environ, env, clear=True):
                    program = analyze([(str(fixture), fixture.read_text(encoding="utf-8"))], abi=ABI,
                                      entry="probe\\run", target_os="linux")
                    entry = resolve(program.roots[0], "probe\\run", program)
                    validate_entry(program, entry)
                    outputs.append(Backend(program, ABI).compile(entry, []))
            reports = list(Path(directory).glob("*.json"))
            self.assertEqual(len(reports), 1)
            report = json.loads(reports[0].read_text(encoding="utf-8"))
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(report["entry"], "probe\\run")
        worker = next(item for item in report["arena"] if item["owner"] == "probe\\Outer\\Worker")
        self.assertEqual(worker["reasons"][0]["reason"], "address of value")
        self.assertGreaterEqual(report["stack_count"], 1)

    def test_memo_replay_verifies_distinct_alias_targets(self):
        fixture = Path(__file__).parent / "fixtures" / "call_frame_memo_alias.lm2"
        source = fixture.read_text(encoding="utf-8")
        reports = []
        for enabled in ("0", "1"):
            with patch.dict(os.environ, {"LMX_BOOTSTRAP_FLOW_MEMO": enabled,
                                         "LMX_BOOTSTRAP_FLOW_MEMO_VERIFY": "1"}):
                program = analyze([(str(fixture), source)], abi=ABI, entry="probe\\run", target_os="linux")
                entry = resolve(program.roots[0], "probe\\run", program)
                validate_entry(program, entry)
                reports.append(dict(MEMO_REPORT))
        self.assertEqual(reports[0]["mismatches"], 0)
        self.assertEqual(reports[1]["mismatches"], 0)
        self.assertGreater(reports[1]["verified"], 0)


if __name__ == "__main__":
    unittest.main()
