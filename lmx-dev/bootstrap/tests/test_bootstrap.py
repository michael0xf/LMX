"""Black-box checks of the explicitly authorized temporary bootstrap translator.

Expected values come from LMX contracts and the probe headers. No old compiler
or bootstrap implementation internals are used as an oracle.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
BOOTSTRAP = ROOT / "lmx-dev/bootstrap/bootstrap.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
PROBES = ROOT / "lmx-dev/redesign/fable/bootstrap-probe"
AUTHOR_C_CALL = ROOT / "tests/l2/current/cdoor/c_call_one_actual.lm2"
DRAFT_LAYOUT = ROOT / "lmx-dev/kernel-draft/kernel/layout.lm2"
POSIX_TLS_INTERPOSER = ROOT / "dev/acceptance/posix_tls_faults/interpose.h"
ENTRY = "probe\\run"
DATA_MODEL = "llp64" if sys.platform == "win32" else "lp64"  # the model of the machine these checks compile for
MARKER = "LMX_BOOTSTRAP_MUST_NOT_EXECUTE"

PROBE_EXPECTATIONS = {
    "p01_group_call": {"sum": 5, "product": 20, "named": 13},
    "p02_nested_subgroup": {"fits": 3, "full": -1, "later": 3},
    "p03_shared_frame": {"inside": 1507, "outside": 2},
    "p04_recursion_locals": {"kept": 120, "shared": 1},
    "p05_records_pointers": {"total": 5},
    "p06_array_loop": {"sum": 100, "last": 41},
    "p07_text_bytes": {"size": 5, "letters": 2},
    "p08_typed_reference": {"by_body": 5, "by_name": 9},
    "p09_c_door": {"size": 3},
    "p10_step_cost": {"total": 200000, "calls": 20000},
    "p11_lexical_uninit": {"read": 1},
    "p12_frame_and_graph_place": {"frame": 5, "graph": 1, "written": 8},
    "p13_single_evaluation": {"value": 14, "ticks": 1},
    "p14_group_keeps_change": {"result": 1},
    "p15_author_signature_reference": {"named": 5, "positional": 9},
}

FIXTURE_EXPECTATIONS = {
    "deferred_defaults": {
        "ticks": 1, "unused": 3, "explicit_value": 0,
        "after_explicit": 0, "default_value": 7,
    },
    "author_frame_without_print": {"frame": 7, "graph": 5},
    "signature_actual_parent": {"defaults": 7, "named": 10, "source_x": 3},
    "pointer_place_identity": {"local": 6, "returned": 6, "graph": 2},
    "actual_order": {"trace": 21, "result": 12},
    "unread_uninitialized_input": {"value": 11},
    "c_memory_door": {"first": 65, "count": 3, "char_size": 1},
    "c_stdio_door": {"first": 65, "second": 66, "eof": 1},
    "branch_initialized": {"value": 2},
    "mutable_method_pointer": {"before": 1, "after": 2},
    "sizeof_unevaluated": {"ticks": 0, "size_matches": 1},
    "numeric_promotions": {"unsigned_positive": 1, "char_promoted": 128},
    "array_value_copy": {"original": 1, "copy": 9},
    "fixed_char_literal": {"first": 97, "last": 99},
    "fixed_char_explicit_nul": {"count": 3},
    "source_pointer_refresh": {"active": 1, "fresh": 2},
    "array_coordinates": {"flat": 50, "coordinates": 50, "row_carry": 44},
    "array_actual_first_call": {"received": 17, "changed": 42, "original": 17},
    "array_pointer_actual": {"changed": 42, "original": 42},
    "array_pointer_implicit_actual": {
        "implicit_changed": 42, "implicit_original": 42, "implicit_second": 23,
        "explicit_changed": 42, "explicit_original": 42, "explicit_second": 23,
        "value_changed": 42, "value_original": 17, "value_second": 23,
        "indirect_changed": 42, "indirect_original": 42,
        "initializer_calls": 1, "lazy_changed": 42, "lazy_original": 42, "lazy_second": 23,
        "pointer_changed": 42, "pointer_original": 42,
        "literal_value": 67, "literal_first": 1, "literal_second": 2, "literal_order": 2,
        "computed_value": 67, "computed_first": 31, "computed_second": 47,
        "computed_order": 12, "computed_identity": 1, "computed_after": 59, "make_calls": 1,
    },
    "actual_bound_after_evaluation": {"value": 11},
    "call_order": {"direct": 31, "indirect": 11, "reference": 31, "written": 60905, "elements": 135},
    "receiving_default_outer": {"direct": 22, "by_reference": 32},
    "record_model_outer": {"local": 120, "field": 150},
    "inactive_lexical_owner": {"inactive": 1, "active": 1},
    "future_local_outer_binding": {"before": 5, "after": 7, "graph": 5},
    "data_forward_explicit_path": {"value": 7},
    "ready_source_snapshot": {"frame": 1, "graph": 2},
    "grouped_address": {"frame": 9, "graph": 5},
    "static_reference_read": {"from_named": 7},
    "recursive_self_branching": {"total": 3},
    "recursive_mutual": {"total": 6},
    "recursive_walk_tree": {"total": 31},
    # a cycle through two methods of ONE group, the group's DATA place read after the recursive calls return: 31 nodes, 15, 15
    "recursive_group_cycle": {"total": 31, "left": 15, "right": 15},
    # a cycle across TWO groups (left\count calls right\count, which calls left\count again while the first activation is open): the same 31 nodes, the half under node 2
    "recursive_two_groups": {"total": 31, "half": 15},
    # one recursive walk called from twelve places (a call, two calls in one expression, a loop, a branch, a path two steps deep, a local, a call after a call, a method of the group called with the group's own
    # place as the actual): the sizes of the subtrees of the 31-node tree and their sums
    "recursive_walk_many_calls": {"whole": 31, "halves": 30, "via_group": 31, "looped": 93, "guarded": 15, "deep": 7, "through_local": 7,
                                  "after_calls": 37, "chained": 61, "triple": 93, "difference": 62, "plus_one": 63},
    "string_array_length": {"count": 3},
    "array_literal_record": {"total": 2},
    "string_pointer_record": {"total": 98},
    "string_pointer_write": {"total": 120},
    "pointer_depth_formal": {"total": 9},
    "named_current_then_positional": {"value": 12},
}

UNSUPPORTED_SOURCES = {
    "test": "probe:\n    run:\n        test:\n            return: 1\n",
    "satisfies": "probe:\n    run:\n        satisfies(1 1)\n",
    "throw": "probe:\n    run:\n        throw: Stop()\n",
    "catch": "probe:\n    run:\n        catch:\n            return\n",
    "copy": "probe:\n    data:\n        int: x 1\n    run:\n        copy(@data)\n",
    "merge": "probe:\n    data:\n        int: x 1\n    run:\n        merge(@data, @data)\n",
    "import": "probe:\n    run:\n        import: \"unknown.lm2\"\n",
    "dynamic": "probe:\n    dynamic: int: x\n    run:\n        x := 1\n",
    "fn": "fn: run () int\n    return: 0\n",
    "sub": "sub: run\n    return\n",
    "unused_test": "probe:\n    unused:\n        test:\n            return: 1\n    run:\n        unused()\n",
}


class BootstrapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not BOOTSTRAP.is_file():
            raise RuntimeError(f"Bootstrap translator is unavailable: {BOOTSTRAP}")
        cls.gcc = shutil.which("gcc")
        if not cls.gcc:
            raise RuntimeError("gcc is unavailable; native verification was not run")

    def setUp(self):
        output = ROOT / "build/lmx_dev/bootstrap-tests"
        output.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=output, prefix="lmx-bootstrap-check-")
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)

    def run_process(self, argv, *, timeout=30, env=None):
        return subprocess.run(
            [str(arg) for arg in argv], cwd=self.work, text=True,
            encoding="utf-8", errors="replace", capture_output=True,
            timeout=timeout, check=False, env=env,
        )

    def translate(self, inputs, output, *, entry=ENTRY, observe=(), data_model=DATA_MODEL, check_flow=True):
        argv = [sys.executable, "-B", BOOTSTRAP, *inputs, "--entry", entry, "--data-model", data_model, "-o", output]
        if check_flow:
            argv.append("--check-flow")   # these tests are about what the flow pass refuses and the C it leaves; a translation does not run it
        for path in observe:
            argv.extend(["--observe", path])
        return self.run_process(argv)

    def require_success(self, process, phase):
        self.assertEqual(
            process.returncode, 0,
            f"{phase} failed ({process.returncode})\nstdout:\n{process.stdout}\nstderr:\n{process.stderr}",
        )

    def native(self, inputs, expected, *, entry=ENTRY, exit_code=0, stdout_prefix=(), libraries=(), compiler_flags=()):
        output = self.work / "program.c"
        paths = {f"probe\\Seen\\{name}": value for name, value in expected.items()}
        translated = self.translate(inputs, output, entry=entry, observe=paths, check_flow=False)   # the route of a translation: no flow pass
        self.require_success(translated, "LMX to C translation")
        self.assertTrue(output.is_file(), "Successful translation did not publish C")
        executable = self.work / "program"
        compiled = self.run_process([
            self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
            *compiler_flags, output, "-o", executable, *libraries,
        ])
        self.require_success(compiled, "C compilation")
        runtime_env = None
        if any(str(flag).startswith("-fsanitize=address") for flag in compiler_flags):
            runtime_env = os.environ.copy()
            runtime_env["ASAN_OPTIONS"] = "detect_leaks=0"
        executed = self.run_process([executable], env=runtime_env)
        self.assertEqual(
            executed.returncode, exit_code,
            f"Native execution failed\nstdout:\n{executed.stdout}\nstderr:\n{executed.stderr}",
        )
        self.assertEqual(executed.stderr, "")
        self.assertEqual(
            executed.stdout.splitlines(),
            [*stdout_prefix, *(f"{path}={value}" for path, value in paths.items())],
        )
        return output.read_bytes()

    def test_an_assignment_binds_to_the_destination_just_before_it(self):
        # semantics 6.1.2: the table's rows, then neither && nor || evaluates a side it does not need
        self.native([FIXTURES / "assignment_in_expression.lm2"],
                    {"a": 6, "av": 5, "b": 50, "bv": 5, "c": 7, "cv": 6, "d": 6, "dv": 2, "e": 25, "ev": 4,
                     "f": -1, "fv": -1, "x": 7})

    def test_an_assignment_in_an_actual_writes_the_receiving_call(self):
        # semantics 6.1.3: the written pairs give the same call; the caller's v is untouched
        self.native([FIXTURES / "receiving_places.lm2"],
                    {"author_nested": 110203, "author_flat": 110203, "author_spaced": 110203, "norm_six": 605,
                     "norm_two": 602,
                     "compound": 1211, "first_reference": 302, "second_reference": 2222, "nested": 30503,
                     "filled": 504, "elements": 435, "through": 207, "compounded": 411, "listed": 10200, "compound_field": 110201,
                     "skipped_default": 110, "skipped_supplied": 701, "conditional_write": 402, "caller_v": 99})

    def test_receiving_actual_keeps_the_active_callers_place(self):
        # first := 3 supplies f's place; the second actual reads run's first.
        self.native([FIXTURES / "call_frame_receiving.lm2"], {}, exit_code=48)

    def test_typed_receiving_actual_keeps_the_active_callers_place(self):
        self.native([FIXTURES / "call_frame_typed_receiving.lm2"], {}, exit_code=48)

    def test_nested_omitted_default_is_demanded_once(self):
        self.native([FIXTURES / "call_frame_lazy.lm2"], {}, exit_code=0)

    def test_omitted_value_is_copied_after_actual_effects(self):
        self.native([FIXTURES / "call_frame_actual_effect.lm2"], {}, exit_code=0)

    def test_nested_array_default_has_one_effect_and_own_places(self):
        self.native([FIXTURES / "call_frame_lazy_array.lm2"], {}, exit_code=0)

    def test_separate_calls_do_not_write_the_array_default(self):
        self.native([FIXTURES / "call_frame_array_own.lm2"], {}, exit_code=0)

    def test_array_default_effect_initializes_outer_place(self):
        self.native([FIXTURES / "call_frame_array_effect.lm2"], {}, exit_code=0)

    def test_address_demands_pending_default_effect(self):
        self.native([FIXTURES / "call_frame_address_effect.lm2"], {}, exit_code=0)

    def test_uninitialized_frame_place_can_be_written_through_its_address(self):
        self.native([FIXTURES / "call_frame_uninitialized_address.lm2"], {}, exit_code=5)

    def test_returned_frame_address_keeps_its_original_place(self):
        self.native([FIXTURES / "call_frame_returned_address.lm2"], {}, exit_code=5)

    def test_returned_code_local_address_keeps_its_original_place(self):
        self.native([FIXTURES / "call_frame_returned_code_local.lm2"], {}, exit_code=8)

    def test_qualified_code_locals_keep_the_same_address_on_repeated_access(self):
        from test_m1_qualified_code_locals import A, B, P
        sources = []
        for name, text in (("a", A), ("b", B), ("p", P)):
            source = self.work / (name + ".lm2")
            source.write_text(text, encoding="utf-8")
            sources.append(source)
        self.native(sources, {}, entry="P\\run", exit_code=1)

    def test_indirect_array_address_keeps_unrelated_frame_on_stack(self):
        self.native([FIXTURES / "call_frame_indirect_address.lm2"], {}, exit_code=11)

    def test_local_and_addressed_frames_use_distinct_storage(self):
        counts = {}
        for name in ("call_frame_allocation_scale", "call_frame_allocation_escape"):
            source = (FIXTURES / (name + ".lm2")).read_text(encoding="utf-8")
            for iterations in (10, 2000):
                with self.subTest(name=name, iterations=iterations):
                    written = self.work / (name + str(iterations) + ".lm2")
                    written.write_text(source.replace("index < 100000", f"index < {iterations}"), encoding="utf-8")
                    output = self.work / (name + str(iterations) + ".c")
                    self.require_success(self.translate([written], output), "LMX to C translation")
                    executable = self.work / (name + str(iterations))
                    self.require_success(self.run_process([self.gcc, "-std=c99", output, "-o", executable]), "C compilation")
                    result = self.run_process([executable])
                    self.require_success(result, "native execution")
                    counts[name, iterations] = int(result.stdout.strip())
        self.assertEqual(counts["call_frame_allocation_scale", 10], counts["call_frame_allocation_scale", 2000])
        self.assertGreater(counts["call_frame_allocation_escape", 2000], counts["call_frame_allocation_escape", 10])

    def test_callback_uses_the_same_lazy_fact_protocol(self):
        self.native([FIXTURES / "call_frame_callback_lazy.lm2"], {}, exit_code=0, libraries=["-pthread"])

    def test_typed_call_stack_reuses_chunks_at_fixed_depth(self):
        for flags in (("-O0",), ("-O2", "-fstrict-aliasing", "-Wstrict-aliasing=1")):
            with self.subTest(flags=flags):
                code = self.native([FIXTURES / "call_stack_typed_reuse.lm2"], {}, compiler_flags=flags)
                self.assertNotIn(b"unsigned char call_storage[", code)
                self.assertIn(b"lm_call_push(e,", code)
                self.assertIn(b"lm_call_pop(e, &call_mark)", code)

    def test_callback_call_stack_reuses_its_own_chunks(self):
        # Callbacks have one payload; the typed call inside supplies first and omits second.
        for flags in (("-O0",), ("-O2", "-fstrict-aliasing", "-Wstrict-aliasing=1")):
            with self.subTest(flags=flags):
                code = self.native([FIXTURES / "call_stack_callback_reuse.lm2"], {},
                                   libraries=["-pthread"], compiler_flags=flags)
                self.assertNotIn(b"unsigned char call_storage[", code)
                self.assertNotIn(b"unsigned char storage[entry->storage_size", code)
                self.assertIn(b"lm_call_pop(e, &mark)", code)

    def test_typed_call_stack_scales_with_depth_and_reuses_it(self):
        for flags in (("-O0",), ("-O2", "-fstrict-aliasing", "-Wstrict-aliasing=1")):
            with self.subTest(flags=flags):
                self.native([FIXTURES / "call_stack_typed_depth.lm2"], {}, compiler_flags=flags)

    def test_marker_materializes_before_typed_ancestor_access(self):
        for flags in (("-O0",), ("-O2", "-fstrict-aliasing", "-Wstrict-aliasing=1")):
            with self.subTest(flags=flags):
                self.native([FIXTURES / "call_stack_marker_alignment.lm2"], {}, exit_code=3, compiler_flags=flags)

    def test_typed_call_stack_reuses_storage_for_different_target_layouts(self):
        for flags in (("-O0",), ("-O2", "-fstrict-aliasing", "-Wstrict-aliasing=1")):
            with self.subTest(flags=flags):
                self.native([FIXTURES / "call_stack_typed_alignment.lm2"], {}, exit_code=35, compiler_flags=flags)

    def test_call_stack_nested_marks_and_alignment(self):
        output = self.work / "program.c"
        self.require_success(self.translate([FIXTURES / "call_stack_typed_reuse.lm2"], output), "LMX to C translation")
        harness = self.work / "call-stack-harness.c"
        harness.write_text(r'''#define main generated_main
#include "program.c"
#undef main
typedef struct Probe { long double value; int number; } Probe;
int main(void) {
    LmContext context = {0};
    LmCallMark outer, inner, repeated;
    Probe *first = (Probe *)lm_call_push(&context, sizeof(Probe), LM_ALIGN(Probe), &outer);
    if ((uintptr_t)first % LM_ALIGN(Probe)) return 1;
    first->value = 7.0L; first->number = 9;
    void *large = lm_call_push(&context, 70000u, 32u, &inner);
    if ((uintptr_t)large % 32u || first->value != 7.0L || first->number != 9) return 2;
    size_t count = lmx_allocations();
    lm_call_pop(&context, &inner);
    void *again = lm_call_push(&context, 70000u, 32u, &repeated);
    if (again != large || lmx_allocations() != count || first->number != 9) return 3;
    lm_call_pop(&context, &repeated);
    lm_call_pop(&context, &outer);
    Probe *reuse = (Probe *)lm_call_push(&context, sizeof(Probe), LM_ALIGN(Probe), &outer);
    if (reuse != first || lmx_allocations() != count) return 4;
    lm_call_pop(&context, &outer);
    lm_context_destroy(&context);
    if (context.call_first || context.call_current) return 5;
    return 0;
}
''', encoding="utf-8")
        for flags in (("-O0",), ("-O2", "-fstrict-aliasing", "-Wstrict-aliasing")):
            with self.subTest(flags=flags):
                executable = self.work / "call-stack-harness"
                self.require_success(self.run_process([self.gcc, "-std=c99", *flags, harness, "-o", executable]), "C compilation")
                self.require_success(self.run_process([executable]), "native execution")

    def test_write_during_default_detaches_the_place(self):
        self.native([FIXTURES / "call_frame_lazy_self_write.lm2"], {}, exit_code=75)

    def test_default_uses_one_inactive_lexical_owner(self):
        self.native([FIXTURES / "call_frame_lazy_inactive_owner.lm2"], {}, exit_code=0)

    def test_typed_default_uses_one_inactive_lexical_owner(self):
        self.native([FIXTURES / "call_frame_lazy_inactive_typed.lm2"], {}, exit_code=0)

    def test_repeated_typed_calls_share_the_entering_lexical_owner(self):
        self.native([FIXTURES / "call_frame_typed_repeated_owner.lm2"], {}, exit_code=3)

    def test_dynamic_choice_shares_the_current_lexical_owner(self):
        self.native([FIXTURES / "call_frame_dynamic_lexical.lm2"], {}, exit_code=0)

    def test_calls_into_another_inactive_owner_are_independent(self):
        self.native([FIXTURES / "call_frame_dynamic_other.lm2"], {}, exit_code=0)

    def test_receiving_first_demand_precedes_later_actuals(self):
        self.native([FIXTURES / "call_frame_receiving_first_demand.lm2"], {}, exit_code=0)

    def test_alias_write_after_publish_preserves_the_callees_copy(self):
        # @x demands a pending default, so a pending-F alias cannot arise in source.
        self.native([FIXTURES / "call_frame_alias.lm2"], {}, exit_code=0)

    def test_replayed_call_keeps_distinct_alias_targets(self):
        self.native([FIXTURES / "call_frame_memo_alias.lm2"], {}, exit_code=10)

    def test_more_than_a_word_of_formals_and_complete_call(self):
        source = self.work / "many_formals.lm2"
        fields = "".join(f"        v{index} :int 0\n" for index in range(70))
        actuals = ", ".join(str(index + 1) for index in range(70))
        source.write_text("probe:\n    Data:\n" + fields +
                          "        return: int\n        f:\n            return: v69\n"
                          "    return: int\n    run:\n"
                          "        first :int Data\\f(v69 := 3)\n"
                          f"        second :int Data\\f({actuals})\n"
                          "        return: first + second\n", encoding="utf-8")
        code = self.native([source], {}, exit_code=73).decode("utf-8")
        calls = re.findall(r"\b(invoke_(?:complete_)?\w*Data_f_\w+)\(([^\n;]*)\);", code)
        calls = [(name, values) for name, values in calls if values.startswith("e,") and "has_" not in values]
        self.assertEqual(len(calls), 2)
        arguments = {name.startswith("invoke_complete_"): values.split(",") for name, values in calls}
        self.assertEqual(len(arguments[True]), 72)   # context, 70 values, prepared frame
        self.assertEqual(len(arguments[False]), 142)  # context, 70 presence/value pairs, frame

    def test_a_translation_does_not_run_the_flow_pass_and_the_c_is_the_same(self):
        # native L2 checks nothing (the author, 14 December 2026): the entry is typed and taken as proven; --check-flow is the separate check
        for fixture in ("native_callback_sync.lm2", "recursive_mutual.lm2", "recursive_self_branching.lm2"):
            checked, unchecked = self.work / "checked.c", self.work / "unchecked.c"
            self.require_success(self.translate([FIXTURES / fixture], checked), fixture + " with the check")
            self.require_success(self.translate([FIXTURES / fixture], unchecked, check_flow=False), fixture + " without it")
            self.assertEqual(unchecked.read_bytes(), checked.read_bytes(), fixture)

    def test_a_translation_does_not_refuse_a_read_of_an_uninitialized_place(self):
        output = self.work / "unchecked.c"
        self.require_success(self.translate([FIXTURES / "helper_tree_active_owner.lm2"], output, check_flow=False), "translation")
        self.assertTrue(output.exists())
        refused = self.translate([FIXTURES / "helper_tree_active_owner.lm2"], self.work / "refused.c")   # --check-flow
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("read of uninitialized place 'x'", refused.stderr)

    def test_helper_tree_active_owner(self):
        # An earlier sibling call no longer initializes a later call's own x.
        output = self.work / "helper.c"
        refused = self.translate([FIXTURES / "helper_tree_active_owner.lm2"], output)
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("read of uninitialized place 'x'", refused.stderr)
        self.assertFalse(output.exists())

    def test_a_conditional_is_one_expression_in_any_statement(self):
        # grammar 3.5: a colon pairs with the nearest waiting ?, so it opens no Frame there
        self.native([FIXTURES / "conditional_statements.lm2"],
                    {"initialized": 1, "assigned": 3, "branched": 1, "nested_middle": 5, "nested_last": 8, "sized": 2,
                     "bounded": 40, "actual": 50, "chosen": 15})

    def test_an_update_inside_sizeof_is_not_executed(self):
        self.native([FIXTURES / "sizeof_unevaluated_updates.lm2"], {"after": 0})

    def test_a_type_size_and_the_same_code_expression_have_one_value(self):
        self.native([FIXTURES / "static_size_code.lm2"], {"from_size": 1, "from_code": 1, "from_type": 1})

    def test_pointer_depth_refusal_names_both_depths(self):
        # semantics 11.4 (html/LMX_semantics.en.md:1710): another pointer holding the desired address is supplied by its
        # value; adding `@` to it takes the address of its own cell. 12.1.6 (:1651): `@link` is not a pointer to a pointer.
        # The author, 8 December (reading A): `@here\left` is `@@Node`, the address of the field's cell, as `&here->left` in C.
        # So a `@@Node` actual is refused for a `@Node` formal at the call site, before the place chain of the recursion grows.
        for stem in ("pointer_depth_recursive_actual", "pointer_depth_outside_actual"):
            with self.subTest(stem):
                rejected = self.translate([FIXTURES / f"{stem}.lm2"], self.work / f"{stem}.c")
                self.assertNotEqual(rejected.returncode, 0)
                self.assertIn("cannot supply @@Node to @Node", rejected.stderr)

    def assert_rejected(self, source):
        output = self.work / "rejected.c"
        rejected = self.translate([source], output)
        self.assertNotEqual(rejected.returncode, 0, "Invalid/unsupported source was accepted")
        self.assertTrue(rejected.stderr.strip(), "Refusal did not explain the failure")
        self.assertFalse(output.exists(), "Failed translation published a C file")
        sentinel = b"/* previously accepted output: keep byte for byte */\n"
        output.write_bytes(sentinel)
        again = self.translate([source], output)
        self.assertNotEqual(again.returncode, 0)
        self.assertEqual(output.read_bytes(), sentinel, "Failure replaced an existing output")
        self.assertNotIn(MARKER, rejected.stdout)
        self.assertNotIn(MARKER, again.stdout)

    def test_array_pointer_wrong_element_type(self):
        # Equal-width uint and int remain distinct element types in both forms.
        for stem, offered in (("array_pointer_implicit_wrong_element", "@[]uint"),
                              ("array_pointer_explicit_wrong_element", "@[]uint")):
            with self.subTest(stem=stem):
                output = self.work / f"{stem}.c"
                rejected = self.translate([FIXTURES / f"{stem}.lm2"], output)
                self.assertNotEqual(rejected.returncode, 0)
                self.assertIn(f"cannot supply {offered}", rejected.stderr)
                self.assertIn("[]int", rejected.stderr)
                self.assertFalse(output.exists(), "Failed translation published a C file")

    def test_array_pointer_wrong_shape_matches_explicit_address(self):
        for kind in ("implicit", "explicit"):
            with self.subTest(kind=kind):
                source = (FIXTURES / f"array_pointer_{kind}_wrong_element.lm2").read_text(encoding="utf-8")
                source = source.replace("@[]int", "@[3]int").replace("[]uint: original", "[2]int: original")
                source = source.replace("17U 23U", "17 23")
                path = self.work / f"{kind}_wrong_shape.lm2"
                path.write_text(source, encoding="utf-8")
                output = self.work / f"{kind}_wrong_shape.c"
                rejected = self.translate([path], output)
                self.assertNotEqual(rejected.returncode, 0)
                self.assertIn("cannot supply @[2]int to @[3]int", rejected.stderr)
                self.assertFalse(output.exists(), "Failed translation published a C file")

    def test_array_pointer_rejects_computed_wrong_element_type(self):
        source = (FIXTURES / "array_pointer_implicit_wrong_element.lm2").read_text(encoding="utf-8")
        source = source.replace("    run:\n", "    producer:\n        return: []uint\n        make:\n"
                                "            []uint: value [17U 23U]\n            return: value\n    ---\n    run:\n")
        source = source.replace("consumer\\read(original)", "consumer\\read(producer\\make())")
        path = self.work / "computed_wrong_element.lm2"
        path.write_text(source, encoding="utf-8")
        output = self.work / "computed_wrong_element.c"
        rejected = self.translate([path], output)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("cannot supply @[]uint to @[]int", rejected.stderr)
        self.assertFalse(output.exists(), "Failed translation published a C file")

    def test_author_c_call_one_actual(self):
        self.assertTrue(AUTHOR_C_CALL.is_file(), f"Missing author's source: {AUTHOR_C_CALL}")
        self.native([AUTHOR_C_CALL], {}, entry="Check\\run", exit_code=7)

    def test_cross_file_calls(self):
        inputs = [FIXTURES / "cross_file_library.lm2", FIXTURES / "cross_file_main.lm2"]
        self.native(inputs, {"default_value": 30, "explicit_value": 9})

    def test_c_math_door(self):
        self.native([FIXTURES / "c_math_door.lm2"], {"root": 9, "cosine": 1}, libraries=["-lm"])

    def test_native_callbacks_have_private_frames_and_tls(self):
        inputs = [FIXTURES / "native_tls.lm2", FIXTURES / "native_callback.lm2"]
        expected = {"first": 2001, "second": 2005, "status": 14, "parent_tls": 1, "pointer_result": 1}
        self.native(inputs, expected, libraries=["-pthread"])
        if os.name == "posix":
            self.native(inputs, expected, libraries=["-pthread"], compiler_flags=["-DLMX_USE_PTHREAD_TLS=1"])

    def test_posix_tls_failure_injection(self):
        if not sys.platform.startswith("linux"):
            self.skipTest("GNU ld --wrap POSIX TLS fault injection runs in the agreed Linux window")
        source = FIXTURES / "posix_tls_failure.lm2"
        output = self.work / "posix_tls_failure.c"
        tls_registry = FIXTURES / "posix_tls_failure_tls.lm2"
        translated = self.translate([tls_registry, source], output)
        self.require_success(translated, "POSIX TLS failure source translation")
        self.assertTrue(output.is_file(), "Successful translation did not publish C")

        executable = self.work / "posix_tls_failure"
        wrappers = [
            "-Wl,--wrap=pthread_key_create",
            "-Wl,--wrap=pthread_getspecific",
            "-Wl,--wrap=pthread_setspecific",
            "-Wl,--wrap=malloc",
            "-Wl,--wrap=free",
        ]
        compiled = self.run_process([
            self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
            "-DLMX_USE_PTHREAD_TLS=1", "-include", POSIX_TLS_INTERPOSER,
            output, "-o", executable, "-pthread", *wrappers,
        ])
        self.require_success(compiled, "POSIX TLS failure interposer compilation")

        cases = {
            "none": (0, None, {
                "tls_allocs": "1", "injected_alloc_failures": "0", "attach_calls": "1",
                "release_calls": "1", "release_failures": "0", "tls_block_frees": "1",
            }),
            "key": (70, "LMX: POSIX TLS key creation failed", {
                "key_calls": "1", "key_failures": "1", "tls_allocs": "0", "tls_block_frees": "0",
            }),
            "allocation": (70, "LMX: POSIX TLS allocation failed", {
                "tls_allocs": "1", "injected_alloc_failures": "1", "attach_calls": "0",
                "tls_block_frees": "0",
            }),
            "attach": (70, "LMX: POSIX TLS attachment failed", {
                "tls_allocs": "1", "attach_failures": "1", "tls_block_frees": "1",
            }),
            "release": (70, "LMX: POSIX TLS release failed", {
                "tls_allocs": "1", "attach_calls": "1", "release_failures": "1",
                "tls_block_frees": "0",
            }),
        }
        for mode, (exit_code, message, expected) in cases.items():
            with self.subTest(mode=mode):
                environment = os.environ.copy()
                environment["LMX_TLS_FAULT_MODE"] = mode
                executed = self.run_process([executable], env=environment)
                self.assertEqual(
                    executed.returncode, exit_code,
                    f"{mode} returned {executed.returncode}\nstdout:\n{executed.stdout}\nstderr:\n{executed.stderr}",
                )
                self.assertEqual(executed.stdout, "")
                lines = executed.stderr.splitlines()
                if message is not None:
                    self.assertEqual(lines[0], message)
                else:
                    self.assertFalse(any(line.startswith("LMX:") for line in lines))
                report = next((line for line in lines if line.startswith("TLS_FAULT ")), None)
                self.assertIsNotNone(report, f"missing interposer report for {mode}: {executed.stderr}")
                actual = dict(token.split("=", 1) for token in report.split()[1:])
                for name, value in expected.items():
                    self.assertEqual(actual.get(name), value, f"{mode}: {report}")
                self.assertEqual(
                    actual["other_malloc_calls"], actual["other_malloc_delegated"],
                    f"{mode}: non-target malloc calls were not all delegated: {report}",
                )
                self.assertGreater(int(actual["other_malloc_calls"]), 0, report)
                self.assertEqual(
                    actual["other_free_calls"], actual["other_free_delegated"],
                    f"{mode}: non-target free calls were not all delegated: {report}",
                )

    def test_posix_tls_failure_fixture_on_native_windows_tls(self):
        if os.name != "nt":
            self.skipTest("this short control exercises MinGW native TLS, not the POSIX failure path")
        inputs = [FIXTURES / "posix_tls_failure_tls.lm2", FIXTURES / "posix_tls_failure.lm2"]
        self.native(inputs, {}, entry="probe\\run")

    def test_a_callback_entered_again_takes_no_memory(self):
        self.native([FIXTURES / "native_callback_again.lm2"],
                    {"status": 102, "made": 1, "more": 0}, libraries=["-pthread"])

    def test_synchronous_callback_has_private_lexical_data(self):
        self.native([FIXTURES / "native_callback_sync.lm2"],
                    {"child": 5, "parent": 37, "status": 7}, libraries=["-pthread"])

    def test_native_callback_does_not_capture_active_data(self):
        source = self.work / "callback_capture.lm2"
        source.write_text('''probe:
    int: secret
    worker:
        @: payload
        return: int
        good:
            return: 0
        run:
            return: secret
    Work :: worker
    run:
        secret := 73
        @Work: initial @worker\\good
        @c.LmxCallback: first sys\\c\\callback(initial 0)
        c.lmx_callback_release(first)
        @Work: target @worker\\run
        @: payload @secret
        @c.LmxCallback: packet sys\\c\\callback(target payload)
''')
        rejected = self.translate([source], self.work / "rejected.c")
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("uninitialized place 'secret'", rejected.stderr)
        self.assertFalse((self.work / "rejected.c").exists())
        # without the capture the same program reaches the compiler, which receives the payload 0 as an address
        quiet = self.work / "callback_quiet.lm2"
        quiet.write_text(source.read_text().replace("callback(target payload)", "callback(initial payload)"))
        self.require_success(self.translate([quiet], self.work / "quiet.c"), "callback with the payload 0")

    def test_a_number_is_a_callback_payload_address(self):
        self.native([FIXTURES / "native_callback_address.lm2"], {"zero": 1, "five": 0}, libraries=["-pthread"])

    def test_repeated_callback_still_reads_its_explicit_actual(self):
        source = self.work / "callback_actual.lm2"
        source.write_text('''probe:
    Work :: worker
    worker:
        @: payload
        return: int
        run:
            return: 0
    run:
        @Work: target @worker\\run
        @: ready 0
        @c.LmxCallback: first sys\\c\\callback(target ready)
        c.lmx_callback_release(first)
        @: missing
        @c.LmxCallback: second sys\\c\\callback(target missing)
''')
        rejected = self.translate([source], self.work / "rejected.c")
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("uninitialized place 'missing'", rejected.stderr)
        self.assertFalse((self.work / "rejected.c").exists())

    def test_optional_flow_diagnostics_preserve_c_and_refusals(self):
        source = FIXTURES / "native_callback_sync.lm2"
        plain = self.work / "plain.c"
        observed = self.work / "observed.c"
        self.require_success(self.translate([source], plain), "plain translation")
        environment = dict(os.environ, LMX_BOOTSTRAP_FLOW_DIAGNOSTICS="1")
        argv = [sys.executable, "-B", BOOTSTRAP, source, "--entry", ENTRY, "--data-model", DATA_MODEL, "-o", observed, "--check-flow"]
        diagnostic = self.run_process(argv, env=environment)
        self.require_success(diagnostic, "observed translation")
        self.assertEqual(observed.read_bytes(), plain.read_bytes())
        events = [json.loads(line) for line in diagnostic.stderr.splitlines() if line.startswith("{")]
        self.assertEqual(events[-1]["status"], "complete")
        self.assertGreater(events[-1]["calls"], 0)
        self.assertGreater(events[-1]["callbackComplete"], 0)
        refused = self.work / "refused.c"
        argv = [sys.executable, "-B", BOOTSTRAP, FIXTURES / "branch_uninitialized.lm2",
                "--entry", ENTRY, "--data-model", DATA_MODEL, "-o", refused, "--check-flow"]
        failure = self.run_process(argv, env=environment)
        self.assertNotEqual(failure.returncode, 0)
        self.assertIn("uninitialized place", failure.stderr)
        self.assertFalse(refused.exists())

    def test_typed_api_roundtrip_through_native_pointer_cell(self):
        self.native([FIXTURES / "typed_api_pointer.lm2"], {"entered": 9, "left": 7})

    def test_compatible_signature_aliases_preserve_the_target_data(self):
        source = FIXTURES / "signature_alias_receive.lm2"
        self.native([source], {"value": 42})
        wrong = self.work / "wrong_signature.lm2"
        wrong.write_text(source.read_text().replace("int: y", "double: y"))
        self.assert_rejected(wrong)

    def test_atomic_result_keeps_the_integer_pointee_width(self):
        self.native([FIXTURES / "native_atomic.lm2"],
                    {"loaded": 4294967297, "previous": 4294967297, "stored": 4294967301})

    def test_native_clock_uses_header_defined_timespec(self):
        self.native([FIXTURES / "native_clock.lm2"], {"positive": 1, "ordered": 1})

    def test_timespec_fields_written_through_paths_read_back(self):
        self.native([FIXTURES / "native_timespec.lm2"], {"fields": 1, "arithmetic": 1})

    def test_foreign_records_include_their_header_and_check_their_scalar_fact(self):
        inputs = [FIXTURES / "foreign_layout.lm2", FIXTURES / "native_timespec.lm2"]
        self.native(inputs, {"fields": 1, "arithmetic": 1})
        output = self.work / "foreign.c"
        self.require_success(self.translate(inputs, output), "LMX to C translation")
        text = output.read_text(encoding="utf-8")
        self.assertIn("#include <time.h>", text)
        self.assertNotIn("struct timespec {", text)
        self.assertIn("typedef char lm_time_t_size[(sizeof(time_t) == 8) ? 1 : -1];", text)

    def test_a_foreign_scalar_fact_the_target_refutes_is_a_c_compile_error(self):
        inputs = [FIXTURES / "foreign_layout_refuted.lm2", FIXTURES / "native_timespec.lm2"]
        output = self.work / "refuted.c"
        self.require_success(self.translate(inputs, output), "LMX to C translation")
        compiled = subprocess.run([self.gcc, "-std=c99", "-c", str(output), "-o", str(self.work / "refuted.o")],
                                  capture_output=True, text=True)
        self.assertNotEqual(compiled.returncode, 0)
        self.assertIn("lm_time_t_size", compiled.stderr)

    def test_a_foreign_record_states_its_scalar_or_its_fields_not_both(self):
        output = self.work / "both.c"
        process = self.translate([FIXTURES / "foreign_layout_both.lm2", FIXTURES / "native_timespec.lm2"], output)
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("scalar: is the only statement after foreign:", process.stderr)

    def test_a_foreign_unsigned_scalar_is_checked_unsigned(self):
        inputs = [FIXTURES / "foreign_layout_unsigned.lm2", FIXTURES / "native_timespec.lm2"]
        self.native(inputs, {"fields": 1, "arithmetic": 1})
        output = self.work / "unsigned.c"
        self.require_success(self.translate(inputs, output), "LMX to C translation")
        text = output.read_text(encoding="utf-8")
        self.assertIn("#include <stdint.h>", text)
        self.assertIn("typedef char lm_uintmax_t_size[(sizeof(uintmax_t) == 8) ? 1 : -1];", text)
        self.assertIn("typedef char lm_uintmax_t_unsigned[((uintmax_t)-1 > (uintmax_t)0) ? 1 : -1];", text)

    def test_a_foreign_scalar_is_a_signed_or_unsigned_integer_of_the_data_model(self):
        # the set is the one the receiver admits: char and wchar_t have the target's signedness, double and bool are no integer
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from model import SIGNED_SCALARS, UNSIGNED_SCALARS
        self.assertEqual(SIGNED_SCALARS | UNSIGNED_SCALARS, frozenset({
            "schar", "sbyte", "short", "int", "long", "longlong", "ssize_t", "ptrdiff_t", "intptr_t",
            "int8_t", "int16_t", "int32_t", "int64_t", "uchar", "byte", "ushort", "uint", "ulong", "ulonglong",
            "size_t", "uintptr_t", "uint8_t", "uint16_t", "uint32_t", "uint64_t"}))
        for scalar in ("char", "wchar_t", "double", "bool"):
            with self.subTest(scalar=scalar):
                registry = self.work / f"probe_{scalar}.lm2"
                registry.write_text(
                    'layout:\n    timespec:\n        foreign: "<time.h>"\n        c.time_t: tv_sec\n        long: tv_nsec\n'
                    f'    probe_t:\n        foreign: "<probe.h>"\n        scalar: {scalar}\nsys\\c\\layout:\n',
                    encoding="utf-8")
                process = self.translate([registry, FIXTURES / "native_timespec.lm2"], self.work / f"probe_{scalar}.c")
                self.assertNotEqual(process.returncode, 0)
                self.assertIn("names one signed or unsigned integer TYPE", process.stderr)

    def test_named_copy_and_unconsumed_data_keep_ordinary_roles(self):
        self.native([FIXTURES / "named_copy_data.lm2"], {"value": 41})

    def test_type_sizes_from_operators_are_the_c_values(self):
        inputs = [DRAFT_LAYOUT, FIXTURES / "operator_type_sizes.lm2"]
        self.native(inputs, {"sizes": 1, "alignments": 1, "offsets": 1, "unevaluated": 1})
        for data_model in ("lp64", "llp64"):
            with self.subTest(data_model=data_model):
                output = self.work / f"{data_model}.c"
                self.require_success(self.translate(inputs, output, data_model=data_model), "LMX to C translation")
                checks = re.findall(r"typedef char lm_layout_\d+\[\((.*?) == (\d+)\) \? 1 : -1\]",
                                    output.read_text(encoding="utf-8"))
                self.assertEqual(dict(checks), {"sizeof(KernelLinkFields)": "16", "sizeof(void *)": "8",
                                                'sizeof("abc")': "4", "LM_ALIGN(void *)": "8",
                                                "offsetof(KernelLinkFields, next)": "8"})

    def test_described_native_c_layout(self):
        self.native([FIXTURES / "c_layout_registry.lm2", FIXTURES / "c_layout_use.lm2"],
                    {"value": 11, "address": 1, "offsets": 1, "recursive": 1},
                    compiler_flags=["-fsanitize=undefined", "-fno-sanitize-recover=all"])

    def test_layout_records_are_language_types_by_bare_name(self):
        # A record of the layout registry is a type of the language: `@Name`, `Name`, `sizeof(Name)`, `sys\alignof(Name)` and
        # `sys\offsetof(Name member)` need no C door. The registry itself names its field types the same way.
        sanitizer = [] if sys.platform == "win32" else ["-fsanitize=undefined", "-fno-sanitize-recover=all"]
        self.native([FIXTURES / "c_layout_registry_bare.lm2", FIXTURES / "c_layout_bare_use.lm2"],
                    {"value": 11, "address": 1, "offsets": 1, "recursive": 1, "operand_forms": 1},
                    compiler_flags=sanitizer)

    def test_bare_name_that_is_no_layout_record_stays_unknown(self):
        for name, body in {
            "type": "        @Absent: p 0\n",
            "sizeof": "        size_t: x sizeof(Absent)\n",
            "offsetof": "        size_t: x sys\\offsetof(Absent length)\n",
            "member": "        size_t: x sys\\offsetof(BootstrapHeader absent)\n",
            "alignof": "        size_t: x sys\\alignof(Absent)\n",
            "alignof_value": "        size_t: n 1\n        size_t: x sys\\alignof(n)\n",
        }.items():
            with self.subTest(name=name):
                probe = self.work / "probe.lm2"
                probe.write_text("probe:\n    run:\n" + body, encoding="utf-8")
                output = self.work / "refused.c"
                output.unlink(missing_ok=True)
                result = self.translate([FIXTURES / "c_layout_registry_bare.lm2", probe], output)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(output.exists())

    def test_sizeof_cannot_be_rebound_and_the_sys_names_are_free(self):
        for name in ("sizeof", "offsetof", "alignof"):
            with self.subTest(name=name):
                probe = self.work / "probe.lm2"
                probe.write_text(f"probe:\n    {name}:\n        return: int\n        zero:\n            return: 0\n    run:\n        return\n",
                                 encoding="utf-8")
                output = self.work / "probe.c"
                output.unlink(missing_ok=True)
                result = self.translate([probe], output)
                if name == "sizeof":
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("language name", result.stderr)
                    self.assertFalse(output.exists())
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_positional_actual_separators_give_one_call(self):
        template = ("probe:\n    Seen:\n        int: sum 0\n    triple:\n        int: a\n        int: b\n        int: c\n"
                    "        return: int\n        read:\n            return: a * 100 + b * 10 + c\n"
                    "    run:\n        Seen\\sum := triple\\read(CALL)\n")
        outputs = {}
        for name, call in (("spaces", "1 2 3"), ("commas", "1, 2, 3"), ("semicolons", "1; 2; 3")):
            source = self.work / "probe.lm2"
            source.write_text(template.replace("CALL", call), encoding="utf-8")
            outputs[name] = self.native([source], {"sum": 123}).decode("utf-8")
        self.assertEqual(outputs["spaces"], outputs["commas"])
        # The source graph keeps the written boundaries: the semicolon form is three anonymous Structures of one atom
        # each. The call itself, its actuals and its code are the same.
        calls = {name: [line for line in text.splitlines() if "call_l_" in line] for name, text in outputs.items()}
        self.assertEqual(calls["semicolons"], calls["spaces"])
        self.assertNotEqual(outputs["semicolons"], outputs["spaces"])

    def test_numeric_address_comparison(self):
        self.native([FIXTURES / "pointer_numeric_comparison.lm2"],
                    {"nulls": 1, "addresses": 1, "calls": 1},
                    compiler_flags=["-Werror", "-Wno-unused-function", "-Wno-unused-variable",
                                    "-Wno-unused-parameter", "-Wno-unused-but-set-variable"])

    def test_sizeof_prefix_types(self):
        self.native([FIXTURES / "sizeof_prefix_types.lm2"],
                    {"raw_pointer": 1, "typed_pointers": 1, "arrays": 1, "unevaluated_place": 1})

    def test_sibling_return_after_both_branches_and_a_call(self):
        self.native([FIXTURES / "sibling_return.lm2"],
                    {"first": 11, "second": 22, "first_exit": 0, "second_exit": 0, "after_call": 23})

    def test_return_stays_in_its_written_data_or_code(self):
        self.native([FIXTURES / "return_scope.lm2"], {"square": 49, "calls": 1, "after": 1})

    def test_empty_and_inline_colon_calls_keep_the_following_return(self):
        self.native([FIXTURES / "colon_calls.lm2"],
                    {"calls": 2, "total": 36, "after_empty": 17, "after_inline": 19})

    def test_a_semicolon_ends_a_short_call(self):
        self.native([FIXTURES / "semicolon_call.lm2"], {"total": 8, "after": 1})

    def test_code_multilevel_dedent_without_closing_forms(self):
        self.native([FIXTURES / "code_dedent.lm2"], {"one": 11, "two": 22, "three": 33})

    def test_typed_actual_and_result_establish_callable_roles(self):
        self.native([FIXTURES / "reference_roles.lm2"], {"actual": 11, "returned": 22})

    def test_unconsumed_body_has_graph_but_no_activation_getters(self):
        self.native([FIXTURES / "unconsumed_body.lm2"], {"calls": 0, "result": 23})

    def test_end_is_an_ordinary_data_name_and_path(self):
        self.native([FIXTURES / "end_data_name.lm2"], {"value": 7, "invoked": 23, "raw": 19})

    def test_c_layout_rejections(self):
        invalid_layouts = {
            "duplicate": "    Box:\n        int: value\n        int: value\n",
            "computed": "    Box:\n        int: value c.puts(\"must not run\")\n",
            "cycle": "    Box:\n        c.Box: self\n",
            "indirect_cycle": "    Box:\n        c.Other: other\n    Other:\n        c.Box: box\n",
            "unknown_value": "    Box:\n        c.Unknown: value\n",
            "empty": "    Box:\n",
            "void": "    Box:\n        void: value\n",
            "array": "    Box:\n        [2]int: values\n",
            "exact_name": "    Box:\n        int: `not a C member`\n",
        }
        probe = self.work / "probe.lm2"
        probe.write_text("probe:\n    run:\n        return\n", encoding="utf-8")
        for name, body in invalid_layouts.items():
            with self.subTest(name=name):
                registry = self.work / "layout.lm2"
                registry.write_text("layout:\n" + body + "end: layout\nsys\\c\\layout:\n", encoding="utf-8")
                output = self.work / "refused.c"
                output.unlink(missing_ok=True)
                result = self.translate([registry, probe], output)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(output.exists())

    def test_c_layout_unknown_fields_and_uninitialized_values_are_rejected(self):
        cases = {
            "member": "        @c.BootstrapHeader: p 0\n        p\\absent := 1\n",
            "offset": "        size_t: x sys\\offsetof(c.BootstrapHeader absent)\n",
            "offset_value": "        size_t: x sys\\offsetof(7 length)\n",
            "value": "        c.BootstrapHeader: p\n        size_t: count p\\length\n",
            "unknown_base": "        @c.FILE: p 0\n        p\\absent := 1\n",
            "uninitialized_pointer": "        @c.BootstrapHeader: p\n        p\\length := 1\n",
            "executed_facts": "        layout\\BootstrapHeader()\n",
        }
        for name, body in cases.items():
            with self.subTest(name=name):
                probe = self.work / "probe.lm2"
                probe.write_text("probe:\n    run:\n" + body, encoding="utf-8")
                output = self.work / "refused.c"
                output.unlink(missing_ok=True)
                result = self.translate([FIXTURES / "c_layout_registry.lm2", probe], output)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(output.exists())

    def test_fixed_char_literal_asan(self):
        self.native([FIXTURES / "fixed_char_literal.lm2"], {"first": 97, "last": 99},
                    compiler_flags=["-fsanitize=address", "-fno-omit-frame-pointer", "-g"])

    def test_fixed_char_explicit_nul_asan(self):
        self.native([FIXTURES / "fixed_char_explicit_nul.lm2"], {"count": 3},
                    compiler_flags=["-fsanitize=address", "-fno-omit-frame-pointer", "-g"])

    def test_unknown_entry_does_not_publish_output(self):
        output = self.work / "unknown_entry.c"
        translated = self.translate([PROBES / "p01_group_call.lm2"], output, entry="probe\\missing")
        self.assertNotEqual(translated.returncode, 0)
        self.assertTrue(translated.stderr.strip())
        self.assertFalse(output.exists())

    def test_language_names_cannot_be_rebound(self):
        for name in ("node",):
            declarations = {
                "field": f"    int: {name} 0\n",
                "method": f"    {name}:\n        return\n",
                "signature": f"    {name} :: @Data\n",
            }
            for kind, declaration in declarations.items():
                with self.subTest(name=name, kind=kind):
                    source = self.work / f"reserved_{name}_{kind}.lm2"
                    source.write_text("probe:\n    Data:\n        int: value 0\n" + declaration + "    run:\n        return\n", encoding="utf-8")
                    output = self.work / f"reserved_{name}_{kind}.c"
                    result = self.translate([source], output)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("cannot be rebound", result.stderr)
                    self.assertFalse(output.exists())

    def test_header_queries_and_parent_change(self):
        # length(S), parent(S) and sys\\changeParent(S P); a declaration named parent or length shadows the query
        self.native([FIXTURES / "header_operators_layout.lm2", FIXTURES / "header_operators.lm2"],
                    {"queried": 3, "changed": 1, "shadowed": 42, "values": 43})

    def test_change_parent_admits_zero_in_every_written_form(self):
        # sys\\changeParent takes the admission of an assignment to a Structure reference: 0x0, 0U, (1 - 1) and a zero value
        self.native([FIXTURES / "header_operators_layout.lm2", FIXTURES / "change_parent_zero.lm2"],
                    {"hex": 1, "unsigned": 1, "computed": 1, "variable": 1})

    def test_change_parent_refuses_a_value_the_pointer_admission_refuses(self):
        output = self.work / "refused.c"
        process = self.translate([FIXTURES / "header_operators_layout.lm2", FIXTURES / "change_parent_refused.lm2"], output)
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("the new parent is a Structure reference or a pointer value", process.stderr)
        self.assertIn("double", process.stderr)
        self.assertFalse(output.exists())

    def test_bind_natives_is_a_receiver_that_binds_nothing_here(self):
        # sys\\bindNatives(arena): the loader of a lowered program, a no-op where no graph of references is lowered
        self.native([FIXTURES / "header_operators_layout.lm2", FIXTURES / "bind_natives.lm2"], {"bound": 7})

    def test_bind_natives_takes_one_actual(self):
        output = self.work / "refused.c"
        process = self.translate([FIXTURES / "header_operators_layout.lm2", FIXTURES / "bind_natives_refused.lm2"], output)
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("sys\\bindNatives takes the arena whose tables it binds", process.stderr)
        self.assertFalse(output.exists())

    def test_ambiguous_entry_requires_package(self):
        inputs = []
        for name, result in (("A", 11), ("B", 22)):
            path = self.work / f"{name}.lm2"
            path.write_text(f"{name}:\n    return: int\n    run:\n        return: {result}\n", encoding="utf-8")
            inputs.append(path)
        output = self.work / "ambiguous.c"
        translated = self.translate(inputs, output, entry="run")
        self.assertNotEqual(translated.returncode, 0)
        self.assertTrue(translated.stderr.strip())
        self.assertFalse(output.exists())
        self.native(inputs, {}, entry="A\\run", exit_code=11)
        self.native(inputs, {}, entry="B\\run", exit_code=22)

    def test_manifest_distinguishes_equal_basenames(self):
        inputs = []
        for directory, name in (("left", "A"), ("right", "B")):
            parent = self.work / directory
            parent.mkdir()
            path = parent / "unit.lm2"
            path.write_text(f"{name}:\n    return: int\n    run:\n        return: 0\n", encoding="utf-8")
            inputs.append(path)
        output, manifest = self.work / "manifest.c", self.work / "manifest.json"
        translated = self.run_process([
            sys.executable, "-B", BOOTSTRAP, *inputs, "--entry", "A\\run", "--data-model", DATA_MODEL,
            "-o", output, "--manifest", manifest,
        ])
        self.require_success(translated, "Manifest publication")
        record = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual([item["path"] for item in record["sources"]], ["left/unit.lm2", "right/unit.lm2"])
        self.assertEqual(record["output_sha256"], hashlib.sha256(output.read_bytes()).hexdigest())
        self.assertEqual(record["build_checks"], [])

    def test_relocation_keeps_c_and_manifest_identical(self):
        source_text = "# Relocation keeps this source annotation.\n" + (PROBES / "p14_group_keeps_change.lm2").read_text(encoding="utf-8")
        snapshots = []
        for directory in ("first-checkout", "second-checkout"):
            checkout = self.work / directory
            checkout.mkdir()
            source = checkout / "unit.lm2"
            source.write_text(source_text, encoding="utf-8")
            output, manifest = checkout / "output.c", checkout / "closure.json"
            translated = self.run_process([
                sys.executable, "-B", BOOTSTRAP, source, "--entry", ENTRY, "--data-model", DATA_MODEL,
                "-o", output, "--manifest", manifest,
            ])
            self.require_success(translated, "Relocated source translation")
            snapshots.append((output.read_bytes(), manifest.read_bytes()))
        self.assertEqual(snapshots[0], snapshots[1], "Checkout location leaked into C or closure metadata")

    def test_directory_input_and_deterministic_file_order(self):
        source_dir = self.work / "input"
        source_dir.mkdir()
        library = source_dir / "library.lm2"
        main = source_dir / "main.lm2"
        shutil.copyfile(FIXTURES / "cross_file_library.lm2", library)
        shutil.copyfile(FIXTURES / "cross_file_main.lm2", main)
        outputs = []
        for number, inputs in enumerate(([library, main], [main, library], [source_dir])):
            output = self.work / f"deterministic-{number}.c"
            result = self.translate(inputs, output)
            self.require_success(result, "Deterministic translation")
            outputs.append(output.read_bytes())
        self.assertEqual(outputs[0], outputs[1], "Input enumeration changes generated C")
        self.assertEqual(outputs[0], outputs[2], "Directory input changes generated C")

    def test_repeated_translation_is_identical(self):
        source = PROBES / "p04_recursion_locals.lm2"
        output = self.work / "repeat.c"
        self.require_success(self.translate([source], output), "First translation")
        first = output.read_bytes()
        self.require_success(self.translate([source], output), "Repeated translation")
        self.assertEqual(output.read_bytes(), first)

    def test_translation_does_not_execute_c_call(self):
        source = self.work / "side_effect.lm2"
        source.write_text(
            'include: "<stdio.h>"\n\nprobe:\n    run:\n'
            f'        c.puts("{MARKER}")\n', encoding="utf-8",
        )
        output = self.work / "side_effect.c"
        translated = self.translate([source], output)
        self.require_success(translated, "Translation of deferred native effect")
        self.assertNotIn(MARKER, translated.stdout)
        self.native([source], {}, stdout_prefix=[MARKER])

    def test_original_p16_remains_outside_initial_closure(self):
        self.assert_rejected(PROBES / "p16_author_frame_autofill.lm2")

    def index_c(self, name, declaration, subscript):
        source = self.work / f"index_{name}.lm2"
        source.write_text(
            "probe:\n    Seen:\n        int: value 0\n    run:\n"
            "        [4]int: a [1 2 3 4]\n"
            f"        {declaration}\n"
            f"        Seen\\value := {subscript}\n", encoding="utf-8",
        )
        output = self.work / f"index_{name}.c"
        translated = self.translate([source], output, data_model="lp64")
        self.require_success(translated, f"LMX to C translation of index case {name}")
        return output.read_text(encoding="utf-8")

    def assert_size_t_index(self, c, index_type):
        """Some size_t temp converts an index local of index_type, and that temp is the subscript used."""
        for conversion, source in re.findall(r"\bsize_t (v_\d+) = (\w+);", c):
            if re.search(rf"\b{index_type} {source} = ", c):
                self.assertIn(f"[{conversion}]", c, "the converted index is not the subscript")
                return
        self.fail(f"no size_t conversion of an {index_type} index in the generated C")

    def test_index_int_array_converts_to_size_t(self):
        c = self.index_c("array_int", "int: i 2", "a[i]")
        self.assert_size_t_index(c, "int")

    def test_index_int_pointer_converts_to_size_t(self):
        c = self.index_c("pointer_int", "int: i 2\n        @int: p @a[0]", "p[i]")
        self.assert_size_t_index(c, "int")

    def test_index_uint_and_long_convert_to_size_t(self):
        self.assert_size_t_index(self.index_c("array_uint", "uint: i 2U", "a[i]"), "unsigned int")
        self.assert_size_t_index(self.index_c("array_long", "long: i 2L", "a[i]"), "long")

    def test_index_float_is_still_refused(self):
        source = self.work / "index_float.lm2"
        source.write_text(
            "probe:\n    Seen:\n        int: value 0\n    run:\n"
            "        [4]int: a [1 2 3 4]\n        float: i 2.0\n        Seen\\value := a[i]\n",
            encoding="utf-8",
        )
        refused = self.translate([source], self.work / "index_float.c", data_model="lp64")
        self.assertNotEqual(refused.returncode, 0, "float index was accepted")
        self.assertIn("Array indices must be integers", refused.stderr)

    # Recorded divergence, not fitted: the bootstrap parser stops at `'k': 1` with a syntax error, unexpected token ':'
    # after expression, at 4:12. Grammar 1.2 admits a character constant as a quoted head, and COMPILE-REFUSALS S1 wants
    # the located compile refusal at 4:9. Remove the decorator when the bootstrap parser takes the head.
    @unittest.expectedFailure
    def test_quoted_head_in_a_compiled_method_is_refused_at_its_place(self):
        # COMPILE-REFUSALS S1: a string head inside the tree of a compiled method is a compile-time refusal, reported at its
        # place; the parser and the graph keep the head. The test is not a crash: the refusal is an error with a location.
        source = self.work / "quoted_head_compiled.lm2"
        source.write_text("probe:\n    return: int\n    run:\n        'k': 1\n        return: 0\n", encoding="utf-8")
        refused = self.translate([source], self.work / "quoted_head_compiled.c")
        self.assertNotEqual(refused.returncode, 0, "a quoted head in a compiled method was accepted")
        self.assertNotIn("Traceback", refused.stderr)
        self.assertRegex(refused.stderr, r"quoted_head_compiled\.lm2:4:9: ")
        self.assertRegex(refused.stderr, r"(quoted|string) head")

    # Recorded divergence, not fitted: the same syntax error at 4:12 in never-compiled DATA, which grammar 1.2 accepts.
    @unittest.expectedFailure
    def test_quoted_head_in_uncompiled_data_is_accepted(self):
        # the same form in DATA of a method that no compiled method reaches: it is never compiled, so it is accepted
        source = self.work / "quoted_head_data.lm2"
        source.write_text("probe:\n    return: int\n    Unused:\n        'k': 1\n    run:\n        return: 0\n", encoding="utf-8")
        accepted = self.translate([source], self.work / "quoted_head_data.c")
        self.require_success(accepted, "translation with a quoted head in uncompiled DATA")

    def test_source_method_pointer_refresh_is_a_constant_with_no_graph_place(self):
        # PORT.md decision 7 and RECORD-OR-TREE: `@Signature: selected @methods\one` is a static reference, a constant of
        # its type that is not a {type value} record, so a graph write into it has no writable place. The former
        # record-form expectation {"active": 1, "fresh": 2} is withdrawn; reading and calling the reference still work
        # (test_p08_typed_reference, test_typed_api_roundtrip_through_native_pointer_cell).
        output = self.work / "method_refresh.c"
        refused = self.translate([FIXTURES / "source_method_pointer_refresh.lm2"], output)
        self.assertNotEqual(refused.returncode, 0, "a graph write into a static method reference was accepted")
        self.assertIn("assignment requires a writable place", refused.stderr)
        self.assertFalse(output.exists(), "Failed translation published a C file")


    # The `import` record in DATA (semantics 15.3.2, «Exposing constant declarations with `import`»: «an `import` record may be stored in DATA, but it acts
    # only when reached by the consumer»). The bootstrap resolves the names of the kernel's layout by its own rule, so the record stays in the graph and
    # changes no method; what it would expose is the root CONSTANTS of the source (Structures, const, `::` names), never an ordinary variable of it.

    def test_an_import_record_in_data_is_accepted_and_changes_no_behaviour(self):
        self.native([FIXTURES / "import_record_in_data.lm2", FIXTURES / "import_record_library.lm2"], {"result": 7})

    def test_an_import_record_does_not_expose_a_variable_of_its_source(self):
        output = self.work / "import_variable.c"
        refused = self.translate([FIXTURES / "import_record_reads_variable.lm2", FIXTURES / "import_record_library.lm2"], output)
        self.assertNotEqual(refused.returncode, 0, "a variable of the imported source was read by its bare name")
        self.assertTrue(refused.stderr.strip(), "the refusal did not explain the failure")
        self.assertFalse(output.exists(), "Failed translation published a C file")

    def test_an_import_in_the_code_of_a_method_is_still_refused(self):
        source = self.work / "import_in_code.lm2"
        source.write_text("probe:\n    run:\n        import: @library\n", encoding="utf-8")
        self.assert_rejected(source)


def probe_test(stem, expected):
    def check(self):
        self.native([PROBES / f"{stem}.lm2"], expected)
    return check


def fixture_test(stem, expected):
    def check(self):
        self.native([FIXTURES / f"{stem}.lm2"], expected)
    return check


def rejected_fixture_test(stem):
    def check(self):
        self.assert_rejected(FIXTURES / f"{stem}.lm2")
    return check


def unsupported_test(stem, text):
    def check(self):
        source = self.work / f"unsupported_{stem}.lm2"
        source.write_text(text, encoding="utf-8")
        self.assert_rejected(source)
    return check


for _name, _expected in PROBE_EXPECTATIONS.items():
    setattr(BootstrapTests, f"test_{_name}", probe_test(_name, _expected))
for _name, _expected in FIXTURE_EXPECTATIONS.items():
    setattr(BootstrapTests, f"test_{_name}", fixture_test(_name, _expected))
for _name in ("uninitialized_graph_write", "uninitialized_read", "wrong_actual_type", "unknown_actual",
              "branch_uninitialized", "loop_uninitialized", "recursive_pointer_uninitialized", "leaf_recheck_uninitialized",
              "helper_tree_uninitialized", "helper_tree_known_alias", "helper_tree_free_lexical",
              "fixed_string_extent_mismatch", "unknown_array_coordinates", "named_noncurrent_then_positional",
              "data_forward_atom", "compact_pointer_declaration", "recursive_flags_uninitialized",
              "array_mixed_tree", "pointer_depth_recursive_actual", "pointer_depth_outside_actual"):
    setattr(BootstrapTests, f"test_reject_{_name}", rejected_fixture_test(_name))
for _name, _source in UNSUPPORTED_SOURCES.items():
    setattr(BootstrapTests, f"test_reject_unsupported_{_name}", unsupported_test(_name, _source))


if __name__ == "__main__":
    unittest.main()
