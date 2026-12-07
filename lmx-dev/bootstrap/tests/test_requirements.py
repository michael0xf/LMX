"""Canonical requirements preserve semantic distinctions and source identity."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type, analyze
from requirements import Requirements, validate_construction
from syntax import BootstrapError
from numeric import NumericABI


ABI = NumericABI.for_model("lp64")


def program(text):
    return analyze([("requirements.lm2", text)], abi=ABI)


def record(scope):
    return Type("record", "\\".join(scope.path), scope)


def signature(scope):
    return Type("signature", "irrelevant label", scope)


class CanonicalRequirements(unittest.TestCase):
    def test_record_names_order_and_defaults_are_not_identity(self):
        p = program("""P:
    A:
        int: x 1
        @int: p 0
    B:
        @int: p 0
        int: x 9
    A: first
    B: second
""")
        a, b = p.roots[0].children.values()
        before = [(s.path, list(s.fields), [f.index for f in s.fields.values()],
                   [f.init for f in s.fields.values()]) for s in (a, b)]
        r = Requirements(p)
        self.assertEqual(r.index(record(a)), r.index(record(b)))
        self.assertEqual(len(r.entries), 1)
        self.assertEqual(before, [(s.path, list(s.fields), [f.index for f in s.fields.values()],
                                   [f.init for f in s.fields.values()]) for s in (a, b)])
        self.assertIs(p.roots[0].fields["first"].type.target, a)
        self.assertIs(p.roots[0].fields["second"].type.target, b)

    def test_record_field_names_and_full_types_remain_significant(self):
        p = program("""P:
    A:
        [2][3]int: cells
    B:
        [3][2]int: cells
    C:
        [2][3]int: other
    D:
        [2][3]uint: cells
    E:
        [][3]int: cells
""")
        r = Requirements(p)
        indices = [r.index(record(s)) for s in p.roots[0].children.values()]
        self.assertEqual(len(set(indices)), 5)

    def test_pointer_depth_and_target_requirement_remain_significant(self):
        p = program("""P:
    A:
        @int: p
    B:
        @(2)int: p
    C:
        @uint: p
    D:
        @[]int: p
    E:
        @[2]int: p
""")
        r = Requirements(p)
        self.assertEqual(len({r.index(record(s)) for s in p.roots[0].children.values()}), 5)

    def test_signatures_ignore_labels_defaults_and_helpers_but_keep_positions(self):
        p = program("""P:
    A:
        int: x 1
        double: y 2
        return: int
        helper:
            return: x
    ---
    B:
        int: renamed 9
        double: other 8
        return: int
    Swapped:
        double: first 2
        int: second 1
        return: int
    Procedure:
        int: x 1
        double: y 2
    DifferentResult:
        int: x 1
        double: y 2
        return: double
    SA :: @A
    SB :: @B
    SS :: @Swapped
    SP :: @Procedure
    SD :: @DifferentResult
""")
        groups = p.roots[0].children
        r = Requirements(p)
        first = r.index(signature(groups["A"]))
        self.assertEqual(first, r.index(signature(groups["B"])))
        others = [r.index(signature(groups[name]))
                  for name in ("Swapped", "Procedure", "DifferentResult")]
        self.assertEqual(len({first, *others}), 4)

    def test_pointer_cycles_are_compared_coinductively(self):
        p = program("""P:
    A:
        @A: next 0
        int: value 1
    B:
        @B: next 0
        int: value 2
    Different:
        @Different: next 0
        double: value 1
    A: first
    B: second
    Different: third
""")
        groups = p.roots[0].children
        r = Requirements(p)
        first = r.index(record(groups["A"]))
        self.assertEqual(first, r.index(record(groups["B"])))
        self.assertNotEqual(first, r.index(record(groups["Different"])))
        validate_construction(list(groups.values()))

    def test_equivalent_recursive_requirements_need_not_share_graph_topology(self):
        p = program("""P:
    One:
        @One: next 0
    TwoA:
        @TwoB: next 0
    TwoB:
        @TwoA: next 0
""")
        groups = p.roots[0].children
        r = Requirements(p)
        self.assertEqual(len({r.index(record(s)) for s in groups.values()}), 1)

    def test_recursive_signature_targets_are_canonical(self):
        p = program("""P:
    A:
        @SA: next 0
        return: int
    B:
        @SB: differently_named 0
        return: int
    SA :: @A
    SB :: @B
""")
        groups = p.roots[0].children
        r = Requirements(p)
        self.assertEqual(r.index(signature(groups["A"])), r.index(signature(groups["B"])))

    def test_inventory_is_deterministic_and_contains_nested_targets(self):
        source = """P:
    Leaf:
        int: value
    Holder:
        @Leaf: leaf 0
    CallData:
        @Holder: holder
        return: @Leaf
    S :: @CallData
    @S: callback 0
"""
        inventories = []
        for _ in range(2):
            p = program(source)
            r = Requirements(p)
            before = list(r.entries)
            for group in ("Leaf", "Holder"):
                r.index(record(p.roots[0].children[group]))
            r.index(signature(p.roots[0].children["CallData"]))
            self.assertEqual(before, r.entries)
            inventories.append([(kind, scope.path) for kind, scope in r.entries])
        self.assertEqual(inventories[0], inventories[1])
        self.assertEqual(len(inventories[0]), 3)

    def test_nonplain_record_requirement_is_explicitly_refused(self):
        p = program("""P:
    Data:
        int: x 1
        return: int
        run:
            return: x
    ---
    S :: @Data
""")
        r = Requirements(p)
        self.assertIsInstance(r.index(signature(p.roots[0].children["Data"])), int)
        with self.assertRaisesRegex(BootstrapError, "plain field model"):
            r.index(record(p.roots[0].children["Data"]))

    def test_construction_refuses_direct_and_mutual_value_cycles(self):
        for source in ("""P:
    A:
        A: own
""", """P:
    A:
        B: next
    B:
        A: next
"""):
            p = program(source)
            with self.assertRaisesRegex(BootstrapError, "by-value record construction cycle"):
                validate_construction(list(p.roots[0].children.values()))

    def test_nested_value_construction_can_end_at_a_pointer(self):
        p = program("""P:
    A:
        B: child
    B:
        @A: parent 0
""")
        validate_construction(list(p.roots[0].children.values()))


if __name__ == "__main__":
    unittest.main()
