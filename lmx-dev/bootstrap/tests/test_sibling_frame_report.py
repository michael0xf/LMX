"""The optional report describes source candidates; it does not execute LMX."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compiler import ensure_typed
from model import analyze, resolve
from numeric import NumericABI
from sibling_frame_report import Report


def report(text):
    program = analyze([("case.lm2", text)], abi=NumericABI.for_model("lp64"),
                      entry=r"probe\run", target_os="linux")
    ensure_typed(program)
    return Report(program, resolve(program.roots[0], r"probe\run", program)).run()


SOURCE = """probe:
    Owner:
        out :int 0
        return: int
        caller:
            out := 3
            sibling()
            return: out
        sibling:
            Helper\\set()
            return: out
        ---
        Helper:
            return: int
            set:
                out := 7
                return: out
    return: int
    run:
        return: Owner\\caller()
"""


class SiblingFrameReportTests(unittest.TestCase):
    def test_sibling_nested_write_and_later_read(self):
        result = report(SOURCE)
        findings = [c for c in result["candidates"] if c["caller"] == r"probe\Owner\caller"]
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["field"], "out")
        self.assertEqual(findings[0]["call"]["line"], 7)
        self.assertEqual(findings[0]["write"]["line"], 16)
        self.assertEqual(findings[0]["read"]["line"], 8)
        self.assertEqual(result["countsByCallFile"], {"case.lm2": len(result["candidates"])})

    def test_returning_sibling_result_removes_old_caller_read(self):
        fixed = SOURCE.replace("            sibling()\n            return: out\n", "            return: sibling()\n")
        result = report(fixed)
        self.assertFalse(any(c["caller"] == r"probe\Owner\caller" for c in result["candidates"]))

    def test_loop_reports_read_before_call_across_iterations(self):
        loop = SOURCE.replace("            sibling()\n            return: out\n",
                              "            while: out < 9\n                out + 1\n                sibling()\n            return: 0\n")
        result = report(loop)
        findings = [c for c in result["candidates"] if c["caller"] == r"probe\Owner\caller"]
        self.assertTrue(any(c["read"]["line"] == 7 for c in findings))

    def test_c_door_without_callable_is_closed(self):
        source = 'include: "<stdio.h>"\n' + SOURCE.replace("            sibling()", '            c.puts("hi")\n            sibling()')
        result = report(source)
        self.assertFalse(any("door" in u["reason"] for u in result["unresolved"]))

    def test_call_inside_c_door_actual_is_still_seen(self):
        source = 'include: "<stdio.h>"\n' + SOURCE.replace("            sibling()", '            c.printf("%d", sibling())')
        result = report(source)
        self.assertTrue(any(c["caller"] == r"probe\Owner\caller" and c["field"] == "out"
                            for c in result["candidates"]))
        self.assertFalse(any("door" in u["reason"] for u in result["unresolved"]))

    def test_call_inside_helper_then_read_in_same_helper(self):
        source = SOURCE.replace("            sibling()\n            return: out\n",
                                "            return: Helper\\call_and_read()\n")
        source = source.replace("            set:\n", "            call_and_read:\n                sibling()\n                return: out\n            set:\n")
        result = report(source)
        findings = [c for c in result["candidates"] if c["caller"] == r"probe\Owner\caller"]
        self.assertTrue(any(c["field"] == "out" and c["sibling"] == r"probe\Owner\sibling" for c in findings))

    def test_write_through_pointer_is_not_frame_write(self):
        source = SOURCE.replace("            Helper\\set()\n            return: out",
                                "            p :@int @out\n            p@ := 7\n            return: 0")
        result = report(source)
        self.assertFalse(any(c["caller"] == r"probe\Owner\caller" for c in result["candidates"]))

    def test_transitive_sibling_write(self):
        source = SOURCE.replace("        sibling:\n            Helper\\set()",
                                "        sibling:\n            deeper()")
        source = source.replace("        ---\n        Helper:",
                                "        deeper:\n            Helper\\set()\n            return: 0\n        ---\n        Helper:")
        result = report(source)
        self.assertTrue(any(c["caller"] == r"probe\Owner\caller" and c["field"] == "out"
                            for c in result["candidates"]))

    def test_recursive_sibling_call(self):
        source = SOURCE.replace("            sibling()\n            return: out\n",
                                "            if: out < 2\n                caller()\n            return: out\n")
        result = report(source)
        self.assertTrue(any(c["caller"] == r"probe\Owner\caller" and c["sibling"] == r"probe\Owner\caller"
                            for c in result["candidates"]))

    def test_reference_call_is_reported_separately(self):
        source = SOURCE.replace("    return: int\n    run:\n        return: Owner\\caller()",
                                "    Signature :: @Owner\n    return: int\n    run:\n        ref :@Signature @(Owner\\caller)\n        return: ref()")
        result = report(source)
        self.assertTrue(any(u["reason"] == "reference" for u in result["unresolved"]))

    def test_c_door_receiving_reference_is_unresolved(self):
        source = (Path(__file__).parent / "fixtures/call_frame_callback_lazy.lm2").read_text(encoding="utf-8")
        result = report(source)
        self.assertTrue(any(u["reason"] == "door receives callable" and u["site"]["line"] == 33
                            for u in result["unresolved"]))

    def test_c_door_receiving_callback_packet_is_unresolved(self):
        source = (Path(__file__).parent / "fixtures/call_frame_callback_lazy.lm2").read_text(encoding="utf-8")
        result = report(source)
        self.assertTrue(any(u["reason"] == "door receives callable" and u["site"]["line"] == 34
                            for u in result["unresolved"]))

    def test_callback_packet_through_opaque_local_is_counted(self):
        source = (Path(__file__).parent / "fixtures/call_frame_callback_lazy.lm2").read_text(encoding="utf-8")
        source = source.replace("        status :int c.lmx_callback_call(packet)",
                                "        opaque :@ (cast: (@) packet)\n        status :int c.lmx_callback_call(opaque)")
        result = report(source)
        self.assertEqual(result["opaqueDoorCalls"]["count"], 1)
        self.assertEqual(result["opaqueDoorCalls"]["sites"][0]["site"]["line"], 35)
        self.assertFalse(any(u["site"]["line"] == 35 for u in result["unresolved"]))


if __name__ == "__main__":
    unittest.main()
