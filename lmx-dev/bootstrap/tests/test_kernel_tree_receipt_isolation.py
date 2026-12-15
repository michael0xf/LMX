"""A service receipt for one kernel tree cannot satisfy the other tree's request."""
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))

import check_kernel_draft as checker
from tools.lmx_dev.tree_selection import DRAFT_TREE as DEFAULT_TREE, DEFAULT_TREE as KERNEL3_TREE, select_tree


class KernelTreeReceiptIsolation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.runner = SimpleNamespace(config=self.root / "build/lmx_dev/config.json")
        self.root_patch = patch.object(checker, "ROOT", self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)

        for tree, marker in ((DEFAULT_TREE, b"draft-source\n"), (KERNEL3_TREE, b"kernel2-source\n")):
            tree_root = self.root / tree
            tests = tree_root / "tests"
            tests.mkdir(parents=True)
            (tests / "acceptance.lm2").write_bytes(marker)
            (tree_root / "bootstrap-check.json").write_text(json.dumps({
                "format": "lmx-bootstrap-check-1",
                "inputs": ["tests"],
                "entry": r"KernelCheck\run",
                "data_model": "lp64",
                "targetOs": "linux",
            }), encoding="utf-8")
            (tree_root / "module-ledger.json").write_text(json.dumps({
                "modules": [{"source": tree, "new": marker.decode().strip()}]
            }), encoding="utf-8")

        self.requests = {}
        self.before = {}
        for tree in (DEFAULT_TREE, KERNEL3_TREE):
            request, before = checker.source_inventory(r"KernelCheck\run", self.runner, tree_root=tree)
            self.requests[tree] = request
            self.before[tree] = before

    def _service_receipt(self, request, before, directory):
        directory.mkdir(parents=True)
        source = Path(request["sources"][0])
        output = directory / "output.c"
        output.write_bytes(b"/* synthetic output for receipt isolation */\n")
        closure_path = directory / "closure.json"
        closure = {
            "format": "lmx-bootstrap-closure-1",
            "entry": request["entry"],
            "build_checks": [],
            "output_sha256": checker.sha(output),
            "sources": [{
                "path": source.name,
                "sha256": before[str(source.relative_to(self.root))],
            }],
        }
        closure_path.write_text(json.dumps(closure), encoding="utf-8")
        receipt_path = directory / "service-receipt.json"
        service = {
            "execution": "completed",
            "result": "passed",
            "exitCode": 0,
            "stale": False,
            "entry": request["entry"],
            "executesProgram": False,
            "closure": {"name": checker.NAME},
            "dataModel": request["data_model"],
            "targetOs": request["target_os"],
            "sourceFiles": request["sources"],
            "sourceManifest": request["manifest"],
            "treeRoot": request["treeRoot"],
            "ledgerHash": request["ledgerHash"],
            "artifacts": {
                str(output): checker.sha(output),
                str(closure_path): checker.sha(closure_path),
            },
            "receipt": str(receipt_path),
        }
        receipt_path.write_text(json.dumps(service), encoding="utf-8")
        return service

    def test_same_entry_accepts_only_the_matching_tree_receipt(self):
        draft = self.requests[DEFAULT_TREE]
        kernel2 = self.requests[KERNEL3_TREE]
        self.assertEqual(draft["entry"], kernel2["entry"])
        self.assertNotEqual(draft["sources"], kernel2["sources"])
        self.assertNotEqual(draft["manifest"], kernel2["manifest"])
        self.assertNotEqual(draft["ledgerHash"], kernel2["ledgerHash"])
        self.assertNotEqual(
            checker.sha(Path(draft["sources"][0])),
            checker.sha(Path(kernel2["sources"][0])),
        )

        selected_output = select_tree(self.root, KERNEL3_TREE).output
        valid_service_dir = selected_output / "synthetic-service"
        valid_service = self._service_receipt(kernel2, self.before[KERNEL3_TREE], valid_service_dir)
        verified_dir = selected_output / "verified"
        verified_dir.mkdir(parents=True)
        copied = checker.verified_artifacts(valid_service, kernel2, self.before[KERNEL3_TREE],
                                            verified_dir)
        self.assertEqual(set(copied), {"c", "manifest", "receipt"})
        self.assertEqual(copied["c"]["sha256"], valid_service["artifacts"][str(valid_service_dir / "output.c")])
        self.assertTrue(Path(copied["c"]["path"]).is_relative_to(selected_output))

        foreign_output = select_tree(self.root, DEFAULT_TREE).output / "synthetic-service"
        foreign_service = self._service_receipt(draft, self.before[DEFAULT_TREE], foreign_output)
        rejected_output = selected_output / "rejected-foreign"
        with self.assertRaisesRegex(ValueError, "another source closure"):
            checker.verified_artifacts(foreign_service, kernel2, self.before[KERNEL3_TREE], rejected_output)
        self.assertFalse(rejected_output.exists())
        self.assertTrue(Path(foreign_service["receipt"]).is_relative_to(
            select_tree(self.root, DEFAULT_TREE).output))


if __name__ == "__main__":
    unittest.main()
