from pathlib import Path
import hashlib
import tempfile
import unittest
from unittest.mock import patch

import argument_prepared_contents as subject


class PreparedArgumentContentsTest(unittest.TestCase):
    def test_content_is_exact_component_type_and_preserves_specific_meaning(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            path=root/'third_party/lmx_c99_compact/vendor/sample/state.h'
            path.parent.mkdir(parents=True)
            data=b'struct decode_state { unsigned output_channels; };\n'
            path.write_bytes(data)
            pinned={path.relative_to(root).as_posix():hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}
            contracts=[('sample:library',('decode_state',),'vendor/sample/state.h','struct decode_state {',
                        'Decoder output channel configuration.','Настройка выходных каналов декодера.')]
            records=[{'id':'good','component':'sample:library','arguments':[
                {'c_name':'state','c_type':'const struct decode_state *','description':''},
                {'c_name':'known','c_type':'decode_state *','description':'Decoder whose cursor is advanced.'},
                {'c_name':'count','c_type':'unsigned','description':''},
                {'c_name':'callback','c_type':'void (*)(decode_state *)','description':''}]},
                {'id':'wrong','component':'other:library','arguments':[{'c_name':'state','c_type':'decode_state *','description':''}]}]
            with patch.object(subject,'CONTRACTS',contracts),patch.object(subject,'_pinned_files',return_value=pinned):
                result=subject.collect_prepared_contents(root,records,'exact-revision')
                self.assertEqual(set(result),{'good'})
                self.assertEqual(set(result['good']),{'state'})
                self.assertEqual(result['good']['state']['meaning_kind'],'prepared_object_content')
                self.assertNotIn('direction',result['good']['state'])
                path.write_bytes(data.replace(b'unsigned',b'int'))
                with self.assertRaisesRegex(ValueError,'differs from pinned'):
                    subject.collect_prepared_contents(root,records,'exact-revision')


if __name__=='__main__':
    unittest.main()
