import tempfile
import unittest
from pathlib import Path

import import_khronos_arguments as importer


class KhronosContractMatchingTests(unittest.TestCase):
    def test_base_qualifier_order_does_not_change_the_contract(self):
        self.assertEqual(importer.normalized_type('const EGLint *'),
                         importer.normalized_type('EGLint const *'))
        self.assertEqual(importer.normalized_type('volatile const GLint *'),
                         importer.normalized_type('GLint const volatile *'))

    def test_pointer_level_qualification_is_not_pointee_qualification(self):
        self.assertNotEqual(importer.normalized_type('const GLint **'),
                            importer.normalized_type('GLint * const *'))
        self.assertNotEqual(importer.normalized_type('GLint *'),
                            importer.normalized_type('const GLint *'))

    def test_complete_parameter_vector_is_checked(self):
        actual = [{'c_type': 'const EGLint *'}, {'c_type': 'EGLint'}]
        matching = [{'type': 'EGLint const *'}, {'type': 'EGLint'}]
        self.assertTrue(importer.same_signature(actual, matching))
        self.assertFalse(importer.same_signature(actual, matching[:1]))
        self.assertFalse(importer.same_signature(actual, [{'type': 'EGLint const *'}, {'type': 'EGLint *'}]))

    def test_only_registry_written_alias_edges_are_traversed(self):
        source = {'path': 'xml/gl.xml'}
        def command(aliases=(), typ='GLint'):
            return {'formals': [{'name': 'value', 'type': typ}], 'aliases': aliases, 'source': source}
        registry = {'glFirst': command(['glSecondEXT']),
                    'glSecondEXT': command(['glThirdARB']),
                    'glThirdARB': command(['glFirst']),
                    'glFirstNV': command(),
                    'glDifferent': command(['glFirst'], 'GLint *')}
        names = {name for name, _ in importer.alias_targets('glThirdARB', [{'c_type': 'GLint'}], registry)}
        self.assertEqual(names, {'glFirst', 'glSecondEXT'})

    def test_typedef_equivalence_preserves_calling_conventions_and_conditions(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'xml/gl.xml'
            path.parent.mkdir()
            path.write_text('''<registry><types>
                <type>typedef long <name>GLintptr</name>;</type>
                <type>typedef long <name>GLintptrARB</name>;</type>
                <type>typedef void (<apientry/> *<name>Callback</name>)(int value);</type>
                <type>typedef void (<apientry/> *<name>CallbackEXT</name>)(int value);</type>
                <type>typedef void (*<name>OtherConvention</name>)(int value);</type>
                <type name="Conditional">#ifdef PLATFORM
                    typedef long Conditional;
                    #else typedef void *Conditional;
                    #endif</type>
            </types></registry>''')
            aliases = importer.registry_type_aliases(directory)
            self.assertEqual(aliases['GLintptrARB'], aliases['GLintptr'])
            self.assertEqual(aliases['CallbackEXT'], aliases['Callback'])
            self.assertNotIn('OtherConvention', aliases)
            self.assertNotIn('Conditional', aliases)

    def test_registry_kind_carries_content_without_inventing_pointer_direction(self):
        english, russian = importer.registry_kind_meaning(
            {'type': 'const GLfloat *', 'kind': 'Color', 'len': '4'})
        self.assertIn('Color', english)
        self.assertIn('4', english)
        self.assertIn('Цвет', russian)
        self.assertNotIn('[out]', english)
        self.assertIsNone(importer.registry_kind_meaning({'kind': 'CheckedInt32'}))
        self.assertIsNone(importer.registry_kind_meaning({'kind': 'UnknownExtensionKind'}))

    def test_composite_kind_keeps_range_and_matrix_shape(self):
        english, russian = importer.registry_kind_meaning({'kind': 'Clamped[0; 1],Color'})
        self.assertIn('from 0 to 1', english)
        self.assertIn('Цвет', russian)
        english, _ = importer.registry_kind_meaning({'kind': 'Matrix4x2'})
        self.assertIn('4 columns and 2 rows', english)


if __name__ == '__main__':
    unittest.main()
