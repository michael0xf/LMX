import unittest
import argument_cglm_semantics as subject


class CglmArgumentSemanticsTest(unittest.TestCase):
    def curate(self,symbol,name,typ,description,brief,direction='in'):
        import json
        contracts=json.loads(subject.CONTRACTS.read_text())
        return subject.curated_argument(symbol,{'c_name':name,'c_type':typ},
            {'description':description,'operation_summary':brief,'direction':direction},contracts)

    def test_pack_uses_actual_signature_and_count_units(self):
        value=self.curate('glms_vec3_pack','dst','vec3s [ ]','array of vec3','pack an array of vec3 into an array of vec3s','out')
        self.assertIn('Destination array of vec3s',value['description'])
        self.assertIn('массив элементов vec3s',value['description_ru'])
        count=self.curate('glms_vec3_pack','len','size_t','number of elements','pack an array of vec3 into an array of vec3s')
        self.assertIn('not the number of scalar',count['description'])

    def test_subadd_corrects_upstream_operand_order(self):
        value=self.curate('glms_ivec3_subadd','dest','ivec3s','dest += (a - b)',
            'subtract vector [a] from vector [b] and add result to [dest]')
        self.assertIn('dest + (a-b)',value['description'])
        self.assertIn('Initial accumulator',value['description'])
        self.assertEqual(value['direction'],'in')

    def test_by_value_complex_destination_is_not_output_pointer(self):
        value=self.curate('glms_vec2_complex_div','dest','vec2s','destination number',
            'treat vectors as complex numbers and divide them as such.','out')
        self.assertEqual(value['direction'],'in')
        self.assertIn('incoming components are overwritten',value['description'])
        self.assertNotIn('интерполяции',value['description_ru'])
        numerator=self.curate('glms_vec2_complex_div','a','vec2s','left number (numerator)',
            'treat vectors as complex numbers and divide them as such.')
        self.assertIn('dividend (numerator)',numerator['description'])

    def test_abs_and_matrix_orientation_fix_real_source_typos(self):
        absolute=self.curate('glms_vec2_abs','v','vec2s','vector','fractional part of each vector item')
        self.assertIn('absolute value',absolute['description'])
        row=self.curate('glms_mat2_rmc','r','vec2s','vec2s (2x1, row vector)',
            'Helper for  R (row vector) * M (matrix) * C (column vector)')
        self.assertIn('shape 1×2',row['description'])

    def test_unknown_source_text_is_not_guessed(self):
        self.assertIsNone(self.curate('glms_unknown','v','vec2s','undocumented value','new operation'))


if __name__=='__main__':unittest.main()
