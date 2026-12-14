"""The native runner must not certify migrated inputs with retired goldens."""
import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('run_parser',ROOT/'tools/run_parser.py')
runner=importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class PendingContracts(unittest.TestCase):
    def test_pending_does_not_use_historical_stdout(self):
        self.assertEqual(runner.pending_reason({
            'exit':0,'expectation_status':'PENDING_KERNEL3',
            'historical_expectation':{'stdout_exact':'old tree\n'}
        }), 'PENDING_KERNEL3')

    def test_missing_oracle_is_not_exit_only_pass(self):
        self.assertEqual(runner.pending_reason({'exit':0}), 'MISSING_EXACT_EXPECTATION')

    def test_revised_source_cannot_use_original_imported_receipt(self):
        self.assertEqual(runner.pending_reason({'exit':0,'stdout_file':'old.stdout'},
            {'revised_by':'tests/MIGRATION_2026-12-14.md'},'historical'),
            'HISTORICAL_SOURCE_REVISED')

    def test_exact_contract_remains_executable(self):
        self.assertIsNone(runner.pending_reason({'exit':0,'stdout_exact':'new tree\n'}))


if __name__=='__main__':
    unittest.main()
