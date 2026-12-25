from pathlib import Path
import hashlib
import shutil
import tempfile
import unittest
from unittest.mock import patch

import argument_preprocessed_documentation as subject


class PreprocessedArgumentDocumentationTest(unittest.TestCase):
    def test_line_markers_preserve_physical_origin(self):
        text, origins = subject.line_map('# 40 "/tmp/vendor.h" 1\n/* prose */\nvoid api(int n);\n')
        self.assertEqual(text, '# 40 "/tmp/vendor.h" 1\n/* prose */\nvoid api(int n);\n')
        self.assertEqual(origins, [(None, 0), ('/tmp/vendor.h', 40), ('/tmp/vendor.h', 41)])

    @unittest.skipUnless(shutil.which('gcc'), 'C preprocessor unavailable')
    def test_macro_comment_requires_full_native_vector_and_pinned_dependency(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root/'third_party/lmx_c99_compact/vendor/sample/api.h'
            path.parent.mkdir(parents=True)
            content = ('#define PUBLIC(x) api_##x\n'
                       '/** @param amount Number of samples to consume. */\n'
                       'void PUBLIC(consume)(int amount);\n')
            # The preprocessor must see the same bytes as the pinned Git blob.
            data = content.encode('utf-8')
            path.write_bytes(data)
            blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            row = {'id':'id', 'component':'sample:library', 'symbol':'api_consume',
                   'arguments':[{'c_name':'n','c_type':'int','description':''}]}
            profiles = {'sample:library':('vendor/sample/api.h', [], 'vendor/sample/', [])}
            pinned = {path.relative_to(root).as_posix():blob}
            with patch.object(subject, 'PROFILES', profiles), patch.object(subject, '_pinned_files', return_value=pinned):
                meaning = subject.collect_preprocessed_arguments(root, [row], 'exact-revision')['id']['n']
                self.assertEqual(meaning['description'], 'Number of samples to consume.')
                self.assertEqual(meaning['source']['line'], 2)
                self.assertEqual(meaning['related_sources'][0]['line'], 3)
                row['arguments'][0]['c_type'] = 'float'
                self.assertEqual(subject.collect_preprocessed_arguments(root,[row],'exact-revision'), {})
                path.write_bytes(data.replace(b'samples', b'packets'))
                with self.assertRaisesRegex(ValueError, 'differs from pinned'):
                    subject.collect_preprocessed_arguments(root,[row],'exact-revision')


if __name__=='__main__':
    unittest.main()
