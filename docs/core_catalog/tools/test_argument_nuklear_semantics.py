import unittest
import argument_nuklear_semantics as subject


class NuklearArgumentSemanticsTest(unittest.TestCase):
    def test_space_layout_has_coordinate_role_and_context_stub_is_omitted(self):
        rows={'space':{'id':'space','component':'graphics:nuklear','symbol':'nk_layout_space_begin'}}
        proposal={'space':{
            'arg1':{'description':'Must point to an previously initialized `nk_context` struct'},
            'arg2':{'description':'Either `NK_DYNAMIC` for window ratio or `NK_STATIC` for fixed size columns'}}}
        result=subject.curate_nuklear(rows,proposal)
        self.assertEqual(set(result['space']),{'arg2'})
        self.assertIn('pixel coordinates',result['space']['arg2']['description'])
        self.assertIn('координаты и размеры',result['space']['arg2']['description_ru'])

    def test_same_text_from_other_component_is_not_a_contract(self):
        rows={'other':{'id':'other','component':'other:library','symbol':'nk_layout_space_begin'}}
        text=next(iter(subject.TRANSLATIONS))
        self.assertEqual(subject.curate_nuklear(rows,{'other':{'arg':{'description':text}}}),{})


if __name__=='__main__':unittest.main()
