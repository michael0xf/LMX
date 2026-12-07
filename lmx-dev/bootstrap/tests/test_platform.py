"""The os receiver selects one platform branch before any semantic work (L2_spec_en.md section 20).

The target platform and the data model are explicit inputs; the host that runs the translator decides neither.
"""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from compiler import Backend
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")


BOOTSTRAP = Path(__file__).resolve().parents[1] / "bootstrap.py"

TWO_BRANCHES = """include: "<stdio.h>"
os:
    win:
        include: "<windows.h>"
        P:
            return: int
            run:
                return: 11
    default:
        include: "<time.h>"
        P:
            return: int
            run:
                return: 7
"""


def run_statements(program):
    method = program.roots[0].children["run"]
    return [" ".join(token.text for token in stmt.tokens) for stmt in method.statements]


class PlatformBranch(unittest.TestCase):
    def test_default_branch_is_used_when_no_branch_has_the_target_name(self):
        program = analyze([("p.lm2", TWO_BRANCHES)], abi=ABI, target_os="linux")
        self.assertEqual(program.includes, ["<stdio.h>", "<time.h>"])
        self.assertEqual(run_statements(program), ["return : 7"])

    def test_branch_named_like_the_target_wins(self):
        program = analyze([("p.lm2", TWO_BRANCHES)], abi=ABI, target_os="win")
        self.assertEqual(program.includes, ["<stdio.h>", "<windows.h>"])
        self.assertEqual(run_statements(program), ["return : 11"])

    def test_target_branch_is_taken_before_default(self):
        text = TWO_BRANCHES.replace("    default:\n", "    linux:\n        include: \"<unistd.h>\"\n        P:\n"
                                    "            return: int\n            run:\n                return: 5\n    default:\n")
        program = analyze([("p.lm2", text)], abi=ABI, target_os="linux")
        self.assertEqual(program.includes, ["<stdio.h>", "<unistd.h>"])
        self.assertEqual(run_statements(program), ["return : 5"])

    def test_unchosen_branch_is_neither_bound_nor_collected_nor_emitted(self):
        text = """include: "<stdio.h>"
os:
    win:
        include: "<no_such_win_header.h>"
        P:
            return: int
            run:
                return: c.NoSuchWin32Call(undefined_name; other_undefined_name)
    default:
        P:
            return: int
            run:
                return: 7
"""
        program = analyze([("p.lm2", text)], abi=ABI, entry="P\\run", target_os="linux")
        entry = resolve(program.roots[0], "P\\run", program)
        translated = Backend(program, NumericABI.for_model("lp64")).compile(entry, [])
        self.assertNotIn("NoSuchWin32Call", translated)
        self.assertNotIn("no_such_win_header", translated)
        self.assertEqual(program.includes, ["<stdio.h>"])

    def test_os_inside_a_group_selects_the_branch_there(self):
        text = """P:
    return: int
    os:
        win:
            run:
                return: 11
        default:
            run:
                return: 7
"""
        program = analyze([("p.lm2", text)], abi=ABI, target_os="linux")
        self.assertEqual(run_statements(program), ["return : 7"])

    def test_the_target_is_never_taken_from_the_host(self):
        with self.assertRaisesRegex(BootstrapError, "targetOs"):
            analyze([("p.lm2", TWO_BRANCHES)], abi=ABI)

    def test_a_source_without_os_needs_no_target(self):
        program = analyze([("p.lm2", "P:\n    return: int\n    run:\n        return: 3\n")], abi=ABI)
        self.assertEqual(run_statements(program), ["return : 3"])

    def test_duplicate_branch_is_refused(self):
        text = TWO_BRANCHES + "    win:\n        P:\n            return: int\n"
        with self.assertRaises(BootstrapError):
            analyze([("p.lm2", text)], abi=ABI, target_os="linux")

    def test_branch_with_an_argument_is_refused(self):
        text = TWO_BRANCHES.replace("    win:", "    win: 1")
        with self.assertRaises(BootstrapError):
            analyze([("p.lm2", text)], abi=ABI, target_os="linux")

    def test_no_branch_for_the_target_and_no_default_leaves_no_package(self):
        text = "os:\n    win:\n        P:\n            return: int\n"
        with self.assertRaises(BootstrapError):
            analyze([("p.lm2", text)], abi=ABI, target_os="linux")


class PlatformDriver(unittest.TestCase):
    def work_directory(self):
        root = Path(__file__).resolve().parents[3] / "build2/lmx_dev/bootstrap-tests"
        root.mkdir(parents=True, exist_ok=True)
        return tempfile.TemporaryDirectory(dir=root, prefix="lmx-platform-")

    def run_driver(self, text, *flags):
        with self.work_directory() as temporary:
            work = Path(temporary)
            (work / "p.lm2").write_text(text, encoding="utf-8")
            argv = [sys.executable, "-B", str(BOOTSTRAP), str(work / "p.lm2"), "--entry", "P\\run",
                    "-o", str(work / "out.c"), "--manifest", str(work / "out.json"), *flags]
            process = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
            manifest = None
            if (work / "out.json").is_file():
                manifest = json.loads((work / "out.json").read_text(encoding="utf-8"))
            translated = (work / "out.c").read_text(encoding="utf-8") if (work / "out.c").is_file() else None
            return process, manifest, translated

    def test_manifest_records_the_target_platform_and_the_model(self):
        process, manifest, _ = self.run_driver(TWO_BRANCHES, "--data-model", "llp64", "--target-os", "win")
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(manifest["target_os"], "win")
        self.assertEqual(manifest["data_model"], "llp64")
        self.assertEqual(manifest["c_headers"], ["<stdio.h>", "<windows.h>"])

    def test_data_model_has_no_host_default(self):
        process, manifest, _ = self.run_driver(TWO_BRANCHES, "--target-os", "linux")
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("--data-model", process.stderr)
        self.assertIsNone(manifest)

    def test_os_without_a_target_is_refused_by_the_driver(self):
        process, manifest, _ = self.run_driver(TWO_BRANCHES, "--data-model", "lp64")
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("targetOs", process.stderr)
        self.assertIsNone(manifest)

    def test_literal_type_is_chosen_once_from_the_target_model(self):
        text = "P:\n    return: int\n    run:\n        longlong: big 1\n        longlong: sum big + 3000000000\n        return: 0\n"
        _, _, lp64 = self.run_driver(text, "--data-model", "lp64")
        _, _, llp64 = self.run_driver(text, "--data-model", "llp64")
        self.assertIn("(long)(3000000000)", lp64)
        self.assertNotIn("(long long)(3000000000)", lp64)
        self.assertIn("(long long)(3000000000)", llp64)
        for translated in (lp64, llp64):
            self.assertNotIn("ULL <= (uintmax_t)", translated)

    def test_an_expression_stands_where_a_literal_stands_and_keeps_its_tree(self):
        text = ("P:\n    size_t: wide 4 * 8\n    int: flag (1 << 3) | 2\n    [2 + 1]int: items [1 + 1; 2 * 2; -3]\n"
                "    return: int\n    run:\n        return: (cast: (int) wide) + flag + items[2]\n")
        process, _, translated = self.run_driver(text, "--data-model", "lp64")
        self.assertEqual(process.returncode, 0, process.stderr)
        for folded in ("(4 * 8)", "(1 << 3)", "(1 + 1), (2 * 2)"):
            self.assertNotIn(folded, translated)
        program = analyze([("p.lm2", text)], abi=ABI, entry="P\\run", target_os="linux")
        backend = Backend(program, ABI)
        self.assertEqual([backend.terminal(program.roots[0].fields[name]) for name in ("wide", "flag")], [False, False])

    def test_a_literal_outside_the_target_model_is_refused(self):
        text = "P:\n    return: int\n    run:\n        longlong: big 99999999999999999999\n        return: 0\n"
        process, manifest, translated = self.run_driver(text, "--data-model", "lp64")
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("outside the selected C99 data model", process.stderr)
        self.assertIsNone(translated)


if __name__ == "__main__":
    unittest.main()
