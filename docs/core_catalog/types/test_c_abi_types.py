#!/usr/bin/env python3
"""Check the distinct contracts of a variadic argument array and native va_list."""
import unittest

from c_abi_types import classify_c_type


class VariadicTypeTests(unittest.TestCase):
    def test_variadic_array_keeps_typed_values_and_requires_specialization(self):
        for source, flags in (("...", {}), ("...", {"variadic": True})):
            with self.subTest(flags=flags):
                plan = classify_c_type(source, component="fixture", parameter=flags)
                self.assertEqual(plan["lmx_type"], "[]lmx")
                self.assertEqual(plan["kind"], "variadic")
                self.assertEqual(plan["conversion"], "finite_typed_specialization")
                self.assertEqual(plan["status"], "REQUIRES_VARARGS_SPECIALIZATION")

    def test_va_list_remains_native_activation_state(self):
        plan = classify_c_type("va_list", component="fixture")
        self.assertEqual(plan["kind"], "opaque_varargs_state")
        self.assertEqual(plan["lmx_type"], "@BridgeAbi\\VaList")
        self.assertEqual(plan["conversion"], "scoped_native_varargs_only")
        self.assertEqual(plan["status"], "DRAFT_NATIVE_PROFILE_REQUIRED")
        self.assertTrue(any("va_copy/va_end" in item for item in plan["requirements"]))


if __name__ == "__main__":
    unittest.main()
