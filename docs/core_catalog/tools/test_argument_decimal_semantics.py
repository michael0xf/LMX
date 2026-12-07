from pathlib import Path
import hashlib
import tempfile
import unittest
from unittest.mock import patch

import argument_decimal_semantics as subject


def arguments(*pairs):
    return [{'c_name':name,'c_type':typ,'description':''} for name,typ in pairs]


class DecimalArgumentSemanticsTest(unittest.TestCase):
    def test_subtraction_and_status_are_operand_roles(self):
        args=arguments(('result','mpd_t *'),('a','const mpd_t *'),('b','const mpd_t *'),
                       ('ctx','const mpd_context_t *'),('status','uint32_t *'))
        roles=subject.arithmetic_roles('mpd_qsub',args)
        self.assertIn('Minuend',roles['a']['description'])
        self.assertIn('Subtrahend',roles['b']['description'])
        self.assertIn('a - b',roles['result']['description'])
        self.assertIn('ORed',roles['status']['description'])
        self.assertEqual(roles['status']['direction'],'in,out')
        self.assertEqual(roles['ctx']['direction'],'in')
        self.assertTrue(all(value['description_ru'] for value in roles.values()))
        self.assertIsNone(subject.arithmetic_roles('mpd_qsub_unreviewed',args))
        self.assertIsNone(subject.arithmetic_roles('mpd_qsub',args+arguments(('new_mode','int'))))

    def test_logical_inverse_is_not_arithmetic_reciprocal(self):
        args=arguments(('result','mpd_t *'),('a','const mpd_t *'),('ctx','const mpd_context_t *'),('status','uint32_t *'))
        roles=subject.arithmetic_roles('mpd_qinvert',args)
        self.assertIn('logical complement',roles['result']['description'])
        self.assertIn('digits restricted to 0 or 1',roles['a']['description'])
        self.assertIn('reciprocal square root',subject.arithmetic_roles('mpd_qinvroot',args)['result']['description'])

    def test_absolute_integer_conversion_ignores_sign(self):
        role=subject.arithmetic_roles('mpd_qabs_uint',arguments(('a','const mpd_t *'),('status','uint32_t *')))['a']
        self.assertIn('sign is ignored',role['description'])
        self.assertIn('знак игнорируется',role['description_ru'])

    def test_static_integer_setter_requires_existing_coefficient_storage(self):
        args=arguments(('result','mpd_t *'),('a','mpd_uint_t'),('ctx','const mpd_context_t *'),('status','uint32_t *'))
        role=subject.arithmetic_roles('mpd_qsset_uint',args)['result']
        self.assertIn('at least two mpd_uint_t words',role['description'])
        self.assertIn('минимум на два слова',role['description_ru'])
        self.assertNotIn('Static decimal',subject.arithmetic_roles('mpd_qset_uint',args)['result']['description'])

    def test_collector_requires_exact_pinned_definition_vector(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);folder=root/subject.PREFIX;folder.mkdir(parents=True)
            fixture=b'void mpd_qsub(mpd_t *result, const mpd_t *a, const mpd_t *b, const mpd_context_t *ctx, uint32_t *status) {}\n'
            reviewed={};pinned={}
            for name in subject.REVIEWED:
                data=fixture if name=='mpdecimal.c' else b'/* fixture */\n'
                path=folder/name;path.write_bytes(data)
                reviewed[name]=hashlib.sha256(data).hexdigest()
                pinned[path.relative_to(root).as_posix()]=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            args=arguments(('result','mpd_t *'),('a','const mpd_t *'),('b','const mpd_t *'),('ctx','const mpd_context_t *'),('status','uint32_t *'))
            row={'id':'sub','component':'base:mpdecimal','symbol':'mpd_qsub','arguments':args}
            with patch.object(subject,'REVIEWED',reviewed),patch.object(subject,'_pinned_files',return_value=pinned):
                result=subject.collect_decimal_roles(root,[row],'pinned-revision')
                self.assertEqual(set(result['sub']),{'result','a','b','ctx','status'})
                self.assertEqual(result['sub']['a']['source']['sha256'],reviewed['mpdecimal.c'])
                row['arguments'][1]['c_type']='int32_t'
                self.assertEqual(subject.collect_decimal_roles(root,[row],'pinned-revision'),{})
                row['arguments'][1]['c_type']='const mpd_t *'
                (folder/'mpdecimal.c').write_bytes(fixture+b'/* changed */')
                with self.assertRaisesRegex(ValueError,'source changed'):
                    subject.collect_decimal_roles(root,[row],'pinned-revision')


if __name__=='__main__':
    unittest.main()
