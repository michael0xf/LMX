"""Boundary tests for the explicit second-pass graphics meaning proposals."""
from copy import deepcopy
import hashlib
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import argument_inferred_semantics as inference
import argument_round2_khronos_graphics as subject
from argument_documentation import _declarations

PIN = 'a' * 40
SOURCE = 'third_party/lmx_c99_compact/vendor/olive/api.h'


def record(symbol, arguments, component='graphics:olive', entry_id='probe', source=SOURCE):
    return {'id': entry_id, 'component': component, 'symbol': symbol,
            'signature': 'void ' + symbol + '(' + ', '.join(t + ' ' + n for n,t in arguments) + ')',
            'arguments': [{'c_name': n, 'c_type': t, 'name': n, 'type': t} for n,t in arguments],
            'sources': [{'path':source, 'line':1, 'role':'native_declaration'}]}


def role_data(symbol='probe', name='amount'):
    return {'format':subject.FORMAT, 'rules':[{
        'id':'reviewed', 'component':'graphics:olive', 'symbol':symbol, 'name':name,
        'en':'Number of canvas pixels to process.', 'ru':'Количество обрабатываемых пикселей холста.',
        'kind':'inferred_graphics_operation_role'}]}


class Fixture(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.project = Path(self.directory.name)
        self.pinned = {}

    def files(self, files):
        for relative,text in files.items():
            raw=text.encode();target=self.project/relative
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
            self.pinned[relative]=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        return patch.object(inference,'_pinned_files',return_value=self.pinned)

    def collect(self, rows, data):
        return subject.collect_graphics_meanings(self.project,rows,PIN,data)


class NativeContractTests(Fixture):
    def test_existing_meaning_and_provenance_are_not_mutated_or_reproposed(self):
        rows=[record('probe',[('amount','int'),('known','int')])]
        rows[0]['arguments'][1].update(description='Already reviewed.',description_ru='Уже проверено.',
                                       meaning_kind='original',meaning_source={'id':'keep'})
        before=deepcopy(rows)
        with self.files({SOURCE:'void probe(int amount, int known);\n'}):
            proposal,report,residual=self.collect(rows,role_data())
        self.assertEqual(rows,before)
        self.assertEqual(set(proposal['probe']),{'amount'})
        self.assertEqual(report['arguments'],1)
        self.assertEqual(residual,[])
        self.assertEqual(proposal['probe']['amount']['source']['revision'],PIN)

    def test_one_other_parameter_mismatch_blocks_the_entire_vector(self):
        row=record('probe',[('amount','int'),('data','const char **')])
        with self.files({SOURCE:'void probe(int amount, const char *const*data);\n'}):
            proposal,_,residual=self.collect([row],role_data())
        self.assertEqual(proposal,{})
        self.assertEqual({r['reason'] for r in residual},{'native_contract_not_matched'})

    def test_hash_mismatch_is_not_silently_ignored(self):
        row=record('probe',[('amount','int')]);row['sources'][0]['sha256']='0'*64
        with self.files({SOURCE:'void probe(int amount);\n'}):
            with self.assertRaisesRegex(ValueError,'Retained declaration digest'):
                self.collect([row],role_data())

    def test_source_changed_after_pin_is_rejected(self):
        with self.files({SOURCE:'void probe(int amount);\n'}):
            (self.project/SOURCE).write_text('void probe(long amount);\n')
            with self.assertRaisesRegex(ValueError,'changed since pinned'):
                self.collect([record('probe',[('amount','long')])],role_data())

    def test_anonymous_formal_uses_unique_definition_but_preserves_original_key(self):
        implementation=SOURCE.replace('api.h','api.c')
        row=record('probe',[('arg1','int')])
        with self.files({SOURCE:'void probe(int);\n',implementation:'void probe(int amount) {}\n'}):
            proposal,_,_=self.collect([row],role_data())
        self.assertEqual(set(proposal['probe']),{'arg1'})
        meaning=proposal['probe']['arg1']
        self.assertEqual(meaning['source']['inference_name'],'amount')
        self.assertEqual(meaning['meaning_kind'],'inferred_graphics_definition_role')
        self.assertTrue(any(s['path']==implementation for s in meaning['related_sources']))

    def test_conflicting_definition_names_do_not_pick_a_meaning(self):
        row=record('probe',[('arg1','int')])
        with self.files({SOURCE:'void probe(int);\n',SOURCE.replace('api.h','a.c'):'void probe(int amount) {}\n',
                         SOURCE.replace('api.h','b.c'):'void probe(int capacity) {}\n'}):
            proposal,_,_=self.collect([row],role_data())
        self.assertEqual(proposal,{})

    def test_preprocessor_line_continuations_do_not_hide_next_declaration(self):
        text='#define SHAPE(x) \\\n  x + 1\nvoid probe(int amount);\n'
        data=subject.source_data(text.encode())
        result=list(_declarations(data,{'probe'}))
        self.assertEqual(result[0]['line'],3)
        self.assertEqual(len(data[2]),len(text))

    def test_scalar_parameter_const_adjustment_does_not_erase_pointer_qualifiers(self):
        scalar=list(_declarations(subject.source_data(b'void probe(const int amount);'),{'probe'}))[0]
        self.assertIsNotNone(subject.declaration_shapes(scalar['parts'],[{'c_type':'int'}]))
        pointer=list(_declarations(subject.source_data(b'void probe(const char *const*data);'),{'probe'}))[0]
        self.assertIsNone(subject.declaration_shapes(pointer['parts'],[{'c_type':'const char **'}]))
        self.assertIsNotNone(subject.declaration_shapes(pointer['parts'],[{'c_type':'const char *const*'}]))

    def test_true_varargs_is_not_turned_into_a_named_parameter(self):
        decl=list(_declarations(subject.source_data(b'void probe(int amount, ...);'),{'probe'}))[0]
        shapes=subject.declaration_shapes(decl['parts'],[{'c_type':'int'},{'c_type':'...'}])
        self.assertEqual([(name,typ.strip()) for name,typ in shapes],[('amount','int'),(None,'...')])
        self.assertIsNone(subject.declaration_shapes(decl['parts'],[{'c_type':'int'},{'c_type':'va_list'}]))

    @unittest.skipUnless(shutil.which('gcc'),'C preprocessor unavailable')
    def test_nuklear_annotation_expansion_is_explicit_and_keeps_const(self):
        source='third_party/lmx_c99_compact/vendor/nuklear/nuklear.h'
        text='#define NK_PRINTF_FORMAT_STRING\nvoid nk_probe(NK_PRINTF_FORMAT_STRING const char *fmt) {}\n'
        row=record('nk_probe',[('fmt','NK_PRINTF_FORMAT_STRING const char *')],
                   component='graphics:nuklear',source=source)
        with self.files({source:text}):
            evidence=inference.Evidence(self.project,PIN)
            match=subject.preprocessed_contracts([row],evidence)['probe']
            self.assertEqual(match['names'],['fmt'])
            self.assertEqual(match['source']['type_annotation_expansions'],{'NK_PRINTF_FORMAT_STRING':''})
            row['arguments'][0]['c_type']='NK_PRINTF_FORMAT_STRING char *'
            self.assertEqual(subject.preprocessed_contracts([row],evidence),{})


class RegistryTests(Fixture):
    def data(self,row):
        data=role_data(row['symbol'],'count')
        data['rules'][0]['component']='platform_extra:sdl3'
        data['registry']={'commands':{row['symbol']:{
            'formals':[{'name':'type','type':'GLenum'}, {'name':'count','type':'GLsizei'},
                       {'name':'strings','type':'const GLchar *const*'}],
            'source':{'repository':'KhronosGroup/OpenGL-Registry','path':'xml/gl.xml',
                      'revision':'b'*40,'line':20,'sha256':'c'*64}}}}
        return data

    def row(self):
        return record('glCreateShaderProgramvEXT',[('type','GLenum'),('count','GLsizei'),
                       ('strings','const GLchar * *')],component='platform_extra:sdl3')

    def test_registry_inner_const_mismatch_does_not_fall_back_to_generic_role(self):
        row=self.row()
        with self.files({SOURCE:'void glCreateShaderProgramvEXT(GLenum type, GLsizei count, const GLchar **strings);\n'}):
            proposal,_,residual=self.collect([row],self.data(row))
        self.assertEqual(proposal,{})
        self.assertEqual({r['reason'] for r in residual},{'registry_contract_mismatch'})

    def test_exact_reviewed_native_contract_is_bounded_by_id_vector_and_digest(self):
        row=self.row();data=self.data(row)
        proof={'path':SOURCE,'line':1,'sha256':'d'*64}
        data['reviewed_native_contracts']={'probe':{
            'component':row['component'],'symbol':row['symbol'],'signature':row['signature'],
            'arguments':[{'c_name':a['c_name'],'c_type':a['c_type']} for a in row['arguments']],
            'source':proof,'meanings':{'count':['Number of source strings.','Количество строк исходного текста.']}}}
        native={'source':proof,'names':['type','count','strings']}
        meaning=subject.reviewed_native_meaning(row,row['arguments'][1],native,data)
        self.assertFalse(meaning['source']['registry_signature_imported'])
        for change in ('id','type','name','hash'):
            other=deepcopy(row);proof2=deepcopy(native)
            if change=='id':other['id']='another'
            if change=='type':other['arguments'][2]['c_type']='const GLchar *const*'
            if change=='name':other['arguments'][2]['c_name']='input'
            if change=='hash':proof2['source']['sha256']='e'*64
            with self.subTest(change=change):
                self.assertIsNone(subject.reviewed_native_meaning(other,other['arguments'][1],proof2,data))

    def test_no_extension_suffix_guessing_for_missing_registry_command(self):
        row=record('glProbeEXT',[('count','int')],component='platform_extra:sdl3')
        data=role_data('glProbeEXT','count');data['rules'][0]['component']='platform_extra:sdl3'
        data['registry']={'commands':{'glProbe':{'formals':[{'name':'count','type':'int'}]}}}
        with self.files({SOURCE:'void glProbeEXT(int count);\n'}):
            proposal,_,residual=self.collect([row],data)
        self.assertEqual(proposal,{})
        self.assertEqual(residual[0]['reason'],'registry_contract_missing')


class ReviewedMeaningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=subject.read_json(subject.ROLE_DATA)
        cls.rules=inference.compile_rules({'format':'lmx.inferred-argument-roles.v1','rules':cls.data['rules']})

    def meaning(self,component,symbol,name,ctype='int'):
        row=record(symbol,[(name,ctype)],component=component)
        return inference.rule_meaning(row,row['arguments'][0],name,self.rules)

    def text(self,*args):
        return self.meaning(*args)['description']

    def test_unknown_component_and_ordinal_do_not_inherit_graphics_roles(self):
        self.assertIsNone(self.meaning('other:library','TIFFSwabArrayOfTriples','n'))
        self.assertIsNone(self.meaning('knowledge_extra:libtiff','unknown','arg1','void *'))

    def test_tiff_directory_indices_and_triples_have_distinct_units(self):
        self.assertIn('Zero-based',self.text('knowledge_extra:libtiff','TIFFSetDirectory','dirn'))
        self.assertIn('One-based',self.text('knowledge_extra:libtiff','TIFFUnlinkDirectory','dirn'))
        triples=self.text('knowledge_extra:libtiff','TIFFSwabArrayOfTriples','n')
        self.assertIn('three-byte elements',triples)
        self.assertNotIn('Number of bytes',triples)
        self.assertIn('Number of bytes',self.text('knowledge_extra:libtiff','TIFFReverseBits','n'))

    def test_tiff_encoded_input_can_be_modified_for_bit_reversal(self):
        meaning=self.text('knowledge_extra:libtiff','TIFFReadFromUserBuffer','inbuf','void *')
        self.assertIn('writable',meaning)
        self.assertIn('bit reversal',meaning)

    def test_cglm_struct_destination_is_by_value_accumulator(self):
        meaning=self.text('extras:cglm','glms_vec2_subsub','dest','vec2s')
        self.assertIn('value',meaning.lower())
        self.assertIn('accumulator',meaning.lower())
        self.assertNotIn('Output buffer',meaning)

    def test_pixel_stride_and_byte_pitch_are_not_conflated(self):
        canvas=self.text('graphics:olive','olivec_canvas','stride','size_t')
        gif=self.text('graphics:msf_gif','msf_gif_frame','pitchInBytes','int')
        self.assertIn('pixel',canvas)
        self.assertNotIn('bytes',canvas)
        self.assertIn('byte',gif.lower())

    def test_nuklear_hsva_output_and_hex_input_are_distinct(self):
        self.assertIn('Output',self.text('graphics:nuklear','nk_colorf_hsva_fv','hsva','float *'))
        self.assertIn('hex',self.text('graphics:nuklear','nk_rgb_hex','rgb','const char *').lower())

    def test_gl_symbol_count_is_not_vector_width(self):
        text=self.text('platform_extra:sdl3','glGenSymbolsEXT','components','GLuint')
        self.assertIn('symbol names',text)
        self.assertIn('not the number of elements',text)

    def test_egl_wait_and_win32_mutex_use_different_time_units(self):
        self.assertIn('nanoseconds',self.text('platform_extra:sdl3','eglClientWaitSyncKHR','timeout','EGLTimeKHR'))
        self.assertIn('milliseconds',self.text('platform_extra:sdl3','glAcquireKeyedMutexWin32EXT','timeout','GLuint'))

    def test_reserved_span_and_const_feedback_buffer_do_not_claim_writes(self):
        span=self.text('platform_extra:sdl3','glGetSeparableFilterEXT','span','void *')
        self.assertIn('does not write',span)
        feedback=self.text('platform_extra:sdl3','glFeedbackBufferxOES','buffer','const GLfixed *')
        self.assertIn('const',feedback)
        self.assertNotIn('Output storage',feedback)

    def test_create_delete_and_query_input_output_roles_do_not_overlap(self):
        new=self.text('platform_extra:sdl3','glGenNamesAMD','names','GLuint *')
        delete=self.text('platform_extra:sdl3','glDeleteNamesAMD','names','const GLuint *')
        self.assertIn('Output',new);self.assertNotIn('Output',delete)
        self.assertIn('Output',self.text('platform_extra:sdl3','glGetNamedStringARB','string','GLchar *'))
        self.assertIn('Source text',self.text('platform_extra:sdl3','glNamedStringARB','string','const GLchar *'))

    def test_program_buffer_count_is_words_not_vectors_or_bytes(self):
        self.assertIn('32-bit parameter words',self.text('platform_extra:sdl3','glProgramBufferParametersfvNV','count','GLsizei'))

    def test_same_short_name_keeps_its_operation_specific_role(self):
        self.assertIn('normal-vector',self.text('platform_extra:sdl3','glNormal3fVertex3fvSUN','n','const GLfloat *'))
        self.assertIn('texture names',self.text('platform_extra:sdl3','glAreTexturesResidentEXT','n','GLsizei'))
        self.assertIn('shader-operation',self.text('platform_extra:sdl3','glShaderOp1EXT','res','GLuint'))

    def test_every_authored_inference_is_bilingual_and_marked(self):
        for rule in self.data['rules']:
            self.assertTrue(rule['en'].strip(),rule['id'])
            self.assertRegex(rule['ru'],r'[А-Яа-я]',rule['id'])
            self.assertTrue(rule['kind'].startswith('inferred_'),rule['id'])
        a=self.data['registry']['commands']['glPathDashArrayNV']['source']
        b=self.data['registry']['commands']['glGetPathDashArrayNV']['source']
        self.assertNotEqual(a['line'],b['line'])


class CatalogArtifactTests(Fixture):
    @unittest.skipUnless(shutil.which('gcc'),'C preprocessor unavailable')
    def test_name_macro_is_separate_diagnostic_not_a_function_parameter(self):
        prefix='third_party/lmx_c99_compact/vendor/cglm/include/cglm/'
        source=prefix+'api.h'
        text=('#define CGLM_STRUCTAPI(A,NAME) glms_ ## A ## _ ## NAME\n'
              '#define glms_mat4x2_(NAME) CGLM_STRUCTAPI(mat4x2, NAME)\n'
              '#define CGLM_INLINE static inline\n'
              'typedef struct { float x[8]; } mat4x2s;\n'
              'CGLM_INLINE mat4x2s\n'
              'glms_mat4x2_(zero)(void) { mat4x2s r; return r; }\n')
        row=record('glms_mat4x2_',[('arg1','zero')],component='extras:cglm',source=source)
        row['signature']='CGLM_INLINE mat4x2s glms_mat4x2_ ( zero ) ( void )'
        row['sources'][0]['line']=6
        with self.files({source:text,prefix+'struct.h':'/* empty fixture umbrella */\n'}):
            proposal,report=subject.collect_catalog_artifacts(self.project,[row],PIN)
            ordinary,_,_=self.collect([row],role_data())
        self.assertEqual(ordinary,{})
        self.assertEqual(proposal['probe']['arg1']['meaning_kind'],'inferred_catalog_artifact')
        self.assertIn('not a C parameter',proposal['probe']['arg1']['description'])
        self.assertIn('glms_mat4x2_zero',proposal['probe']['arg1']['description'])
        self.assertEqual(report['facts'][0]['actual_parameters'],'(void)')
        self.assertFalse(report['facts'][0]['is_c_parameter'])
        self.assertTrue(report['diagnostic_only'])
        self.assertEqual(row['arguments'][0]['c_type'],'zero')

    def test_real_function_arguments_are_not_catalog_artifacts(self):
        for symbol in ('glms_vec2_fill','glms_custom_'):
            row=record(symbol,[('val','float')],component='extras:cglm')
            self.assertEqual(subject.collect_catalog_artifacts(self.project,[row],PIN)[0],{})


if __name__=='__main__':
    unittest.main()
