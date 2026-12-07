"""One reading per written expression: every pass takes the node of a statement from the program."""

from collections import Counter
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import compiler
import completion
import flow
import model
import syntax
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")

PROGRAM = """probe:
    Pick:
        int: x 0
        return: int
        run:
            return: x * 10
    return: int
    run:
        int: n 1
        int: m (n ? 1 : 2)
        n := m + 1
        probe\\Pick\\run: n
        if: n ? 1 : 0
            n += 1
        while: n > 5
            n := n - 1
        return: probe\\Pick\\run(n)
"""


class OneReading(unittest.TestCase):
    def test_each_written_expression_is_parsed_once(self):
        parses = Counter()
        real = syntax.parse_expression

        def counting(tokens):
            parses[(id(tokens[0]), id(tokens[-1])) if tokens else (0, 0)] += 1
            return real(tokens)

        modules = [module for module in (syntax, model, completion, flow, compiler)
                   if hasattr(module, "parse_expression")]
        for module in modules:
            setattr(module, "parse_expression", counting)
        try:
            program = model.analyze([("t.lm2", PROGRAM)], abi=ABI, entry="probe\\run", target_os="linux")
            entry = model.resolve(program.roots[0], "probe\\run", program)
            flow.validate_entry(program, entry)
            compiler.Backend(program, ABI).compile(entry, [])
        finally:
            for module in modules:
                setattr(module, "parse_expression", real)
        self.assertGreater(len(parses), 8)
        self.assertEqual({count for count in parses.values()}, {1})


class OneResult(unittest.TestCase):
    def test_the_flow_check_and_the_emission_only_read_the_stored_results(self):
        program = model.analyze([("t.lm2", PROGRAM)], abi=ABI, entry="probe\\run", target_os="linux")
        entry = model.resolve(program.roots[0], "probe\\run", program)
        compiler.ensure_typed(program)
        stored = dict(program.results)
        flow.validate_entry(program, entry)
        compiler.Backend(program, ABI).compile(entry, [])
        self.assertEqual(program.results.keys(), stored.keys())
        self.assertTrue(all(program.results[key] is value for key, value in stored.items()))

    def test_unreached_code_is_analysed_and_its_refusal_stays_stored(self):
        # rule 9: a block with CODE is a method, reached or not; only an emitted node raises its refusal
        source = PROGRAM + "    Spare:\n        run:\n            int: k 0\n            @int: q @k\n            q := q + q\n"
        program = model.analyze([("t.lm2", source)], abi=ABI, entry="probe\\run", target_os="linux")
        entry = model.resolve(program.roots[0], "probe\\run", program)
        flow.validate_entry(program, entry)
        compiler.Backend(program, ABI).compile(entry, [])
        spare = model.resolve(program.roots[0], "probe\\Spare\\run", program)
        self.assertIn(spare, program.code_only)
        refusal = program.result(program.statement_expression(spare.statements[-1])).refusal
        self.assertEqual(refusal.message, "pointer arithmetic requires an integer offset or a pointer difference")


if __name__ == "__main__":
    unittest.main()
