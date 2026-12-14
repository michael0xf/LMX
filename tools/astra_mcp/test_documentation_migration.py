"""Regressions for source spelling migration, not an LMX execution test."""
import unittest

from tools.astra_mcp.documentation_migration import (
    migrate_address_paths,
    migrate_legacy_dereferences,
    migrate_lmx,
)


class MigrationSpellingTests(unittest.TestCase):
    def test_exact_operator_name_keeps_its_path(self):
        source = r'copy(@`+`\throws)'
        self.assertEqual(migrate_legacy_dereferences(source), source)
        self.assertEqual(migrate_address_paths(source), r'copy(@(`+`\throws))')

    def test_pointer_type_path_is_not_an_address_expression(self):
        source = r'source :@BridgeAbi\Integer'
        self.assertEqual(migrate_address_paths(source), source)
        source = r'@BridgeAbi\Integer: source'
        migrated, _ = migrate_lmx(source)
        self.assertEqual(migrated, r'source :@BridgeAbi\Integer')

    def test_type_group_step_is_not_prefix_address(self):
        source = r'heldSource\@RxSourceDomain\domain'
        self.assertEqual(migrate_address_paths(source), source)

    def test_case_branch_is_not_collapsed_to_a_declaration(self):
        source = 'case:\n    int:\n        arg\n'
        self.assertEqual(migrate_lmx(source)[0], source)


if __name__ == '__main__':
    unittest.main()
