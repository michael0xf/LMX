from pathlib import Path
import hashlib
import tempfile
import unittest
from unittest.mock import patch
import argument_hdf5_documentation as subject


class Hdf5AliasDocumentationTest(unittest.TestCase):
    def test_nested_alias_and_multiline_qualification(self):
        definitions={('loc_id',1):(r'\param[in] \1 Location identifier',10),
                     ('fg_loc_id',1):(r'\loc_id{\1}. The identifier may be that of a file or group.',20),
                     ('dset_id',0):(r'\param[in] dset_id Dataset identifier',30)}
        text,proof=subject.expand_aliases(r'\fg_loc_id{parent}',definitions)
        self.assertEqual(proof,[10,20])
        self.assertIn('parent Location identifier',text)
        roles=subject.alias_roles([(8,r'\fg_loc_id{parent}')],{'parent'},definitions)
        self.assertIn('файла либо группы',roles['parent']['description_ru'])
        with patch.dict(subject.RU,{'Dataset identifier whose selection is used.':'Набор данных, выборка которого используется.'}):
            roles=subject.alias_roles([(9,r'\dset_id whose selection'),(10,'is used.')],{'dset_id'},definitions)
        self.assertIn('whose selection is used.',roles['dset_id']['description'])
        self.assertEqual(roles['dset_id']['line'],9)

    def test_unknown_translation_and_alias_do_not_guess(self):
        definitions={('custom',0):(r'\param[in] x Unreviewed meaning',3)}
        self.assertEqual(subject.alias_roles([(1,r'\custom')],{'x'},definitions),{})
        self.assertEqual(subject.expand_aliases(r'\not_known x',definitions),(r'\not_known x',[]))

    def test_async_requires_explicit_relation_macro_and_full_vector(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);folder=root/subject.PREFIX;folder.mkdir(parents=True)
            header=b'''/** \\dset_id */
herr_t H5Dclose(hid_t dset_id);
/** \\async_variant_of{H5Dclose} */
herr_t H5Dclose_async(const char *app_file, const char *app_func, unsigned app_line, hid_t dset_id, hid_t es_id);
#define H5Dclose_async(...) H5Dclose_async(__FILE__, __func__, __LINE__, __VA_ARGS__)
'''
            data={'H5Dpublic.h':header,'H5ESpublic.h':b'const char *app_file_name;\n','H5version.h':b'/* no version aliases */\n'}
            pinned={}
            for name,value in data.items():
                path=folder/name;path.write_bytes(value)
                pinned[path.relative_to(root).as_posix()]=hashlib.sha1(b'blob '+str(len(value)).encode()+b'\0'+value).hexdigest()
            alias=b'ALIASES += dset_id="\\param[in] dset_id Dataset identifier"\n'
            for name in ('app_file','app_func','app_line','es_id'):
                alias+=f'ALIASES += {name}="\\param[in] {name} Event set identifier"\n'.encode()
            alias_file=root/'aliases';alias_file.write_bytes(alias)
            def arg(name,typ):return {'c_name':name,'c_type':typ,'description':''}
            rows=[{'id':'base','component':'scientific_formats:hdf5','symbol':'H5Dclose','arguments':[arg('dset_id','hid_t')]},
                  {'id':'async','component':'scientific_formats:hdf5','symbol':'H5Dclose_async','arguments':[
                   arg('app_file','const char *'),arg('app_func','const char *'),arg('app_line','unsigned'),arg('dset_id','hid_t'),arg('es_id','hid_t')]}]
            with patch.object(subject,'_pinned_files',return_value=pinned),patch.object(subject,'ALIAS_SHA256',hashlib.sha256(alias).hexdigest()):
                result=subject.collect_hdf5_roles(root,rows,'pin',alias_file)
                self.assertEqual(set(result['async']),{'app_file','app_func','app_line','dset_id','es_id'})
                self.assertEqual(result['async']['dset_id']['meaning_kind'],'explicit_async_argument_role')
                self.assertIn('__LINE__',result['async']['app_line']['description'])
                rows[1]['arguments'][3]['c_type']='int'
                self.assertNotIn('async',subject.collect_hdf5_roles(root,rows,'pin',alias_file))
                alias_file.write_bytes(alias+b'# changed\n')
                with self.assertRaisesRegex(ValueError,'alias file differs'):
                    subject.read_aliases(alias_file)


if __name__=='__main__':unittest.main()
