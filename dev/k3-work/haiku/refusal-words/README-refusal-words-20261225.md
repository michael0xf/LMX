# refusal words: what apply.py did

Counts: kept-compare 30, missing 7, placed 200, placed-multi 1, same-as-placed 1.

## G1 compare words (kept as keys)

`call`, `call_`, `cast`, `context`, `decl`, `declaration`, `flat`, `fram`, `name`, `oper`, `operand`, `path`, `refu`, `square`, `stat`, `test (`

## G2 acceptance rows changed (old -> new)

- context_by_address: `a form is not written yet: context_address` -> `a form is not written yet: The address of a place of the caller's context is not written yet.`
- refused_callback_hidden: `a form is not written yet: method_ref_hidden` -> `a form is not written yet: A reference to a method that is hidden here is not written yet.`
- refused_path_address_record: `a form is not written yet: path_from_address_of_pointer` -> `a form is not written yet: A path that starts at the address of a pointer is not written yet.`
- refused_path_address_structure: `a form is not written yet: path_from_address_of_pointer` -> `a form is not written yet: A path that starts at the address of a pointer is not written yet.`

## Held or unresolved sites (not changed)

- array_library_array (list line 6777): missing — array_library_array / list line 6777 / if: open_call = 0 / the place of this condition carries: key array_library_open
- declaration_head (list line 8314): missing — declaration_head / list line 8314 / if: LowerOut\text_char_to_int\put(text '\n') != 0 / the place of this condition carries: key array_of_structure
- input_source (list line 19736): missing — input_source / list line 19736 / if: names_seen != 0 / the place of this condition carries: key a declared value that names another input, to be c
- operand_field (list line 11657): missing — operand_field / list line 11657 / if: field = Printer\field\disabled_group || field = Printer\field\disa / the place of this condition carries: key operand_disabled
- operand_form (list line 18422): missing — operand_form / list line 18422 / if: field = Printer\field\literal / the place of this condition carries: key operand_literal
- operand_noname_record (list line 11679): missing — operand_noname_record / list line 11679 / if: written_early = Types\arena_to_ref_lmx\literal_spelling(arena) / the place of this condition carries: key operand_noname_spelling
- statement_field (list line 7595): missing — statement_field / list line 7595 / if: field = Printer\field\literal / the place of this condition carries: key statement_literal
