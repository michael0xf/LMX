Kernel copy k227o (the 227 stack on the released 226, commit d52cb02c7); tool d3, build C 29975a229c6dd077; LM3 runner from the same sources; the fixed case runner. Known gaps, not silent answers: the translator refuses in words where the form is not written yet: W4d and W8c (a bare pointer field read, expected 27 and 9 on the interpreter), W9a, W9b and W9c (a compound operation on a field found by name, expected 33, 33 and 12 on the interpreter: book 14.2, line 2481, a compound operation writes its result by the rules of :=). Run on 27 December 2026.

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| W1_byte_char_Z | 39 | 39 | ok | 39 | ok |
| W1_byte_double_Z | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from double to uchar (LMX_semantics 2.6: a loss i | ok |
| W1_byte_int_I | 39 | 39 | ok | 39 | ok |
| W1_byte_int_Z | 39 | 39 | ok | 39 | ok |
| W1_byte_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_char_char_Z | 39 | 39 | ok | 39 | ok |
| W1_char_double_Z | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from double to char (LMX_semantics 2.6: a loss is | ok |
| W1_char_int_I | 39 | 39 | ok | 39 | ok |
| W1_char_int_Z | 39 | 39 | ok | 39 | ok |
| W1_char_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_double_char_Z | 39 | 39 | ok | 39 | ok |
| W1_double_double_Z | 39 | 39 | ok | 39 | ok |
| W1_double_int_I | 39 | 39 | ok | 39 | ok |
| W1_double_int_Z | 39 | 39 | ok | 39 | ok |
| W1_double_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_float_char_Z | 39 | 39 | ok | 39 | ok |
| W1_float_double_Z | 39 | 39 | ok | 39 | ok |
| W1_float_int_I | 39 | 39 | ok | 39 | ok |
| W1_float_int_Z | 39 | 39 | ok | 39 | ok |
| W1_float_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_int_char_Z | 39 | 39 | ok | 39 | ok |
| W1_int_double_Z | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from double to int (LMX_semantics 2.6: a loss is  | ok |
| W1_int_int_I | 39 | 39 | ok | 39 | ok |
| W1_int_int_Z | 39 | 39 | ok | 39 | ok |
| W1_int_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_longlong_char_Z | 39 | 39 | ok | 39 | ok |
| W1_longlong_double_Z | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from double to longlong (LMX_semantics 2.6: a los | ok |
| W1_longlong_int_I | 39 | 39 | ok | 39 | ok |
| W1_longlong_int_Z | 39 | 39 | ok | 39 | ok |
| W1_longlong_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_short_char_Z | 39 | 39 | ok | 39 | ok |
| W1_short_double_Z | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from double to short (LMX_semantics 2.6: a loss i | ok |
| W1_short_int_I | 39 | 39 | ok | 39 | ok |
| W1_short_int_Z | 39 | 39 | ok | 39 | ok |
| W1_short_lit_Z | 39 | 39 | ok | 39 | ok |
| W1_size_t_char_Z | 39 | 39 | ok | 39 | ok |
| W1_size_t_double_Z | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from double to size_t (LMX_semantics 2.6: a loss  | ok |
| W1_size_t_int_I | 39 | 39 | ok | 39 | ok |
| W1_size_t_int_Z | 39 | 39 | ok | 39 | ok |
| W1_size_t_lit_Z | 39 | 39 | ok | 39 | ok |
| W2a_fraction_into_int | record | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | record | words: the conversion table has no route from a written number with a fraction to int (LMX | record |
| W2b_double_variable_into_int | record | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | record | words: the conversion table has no route from double to int (LMX_semantics 2.6: a loss is  | record |
| W3a_pointer_address | 39 | 39 | ok | 39 | ok |
| W3b_pointer_null | 31 | 31 | ok | 31 | ok |
| W3c_intptr_address | 31 | 31 | ok | 31 | ok |
| W3d_intptr_null | 31 | 31 | ok | 31 | ok |
| W3e_intptr_double_address | refusal | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: a pointer place takes a pointer of its TYPE or 0 | ok |
| W4a_address_into_int | stop | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: the conversion table has no route from the TYPE of the value to the TYPE of the pla | ok |
| W4b_text_into_int | stop | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | ok | words: the conversion table has no route from the TYPE of the value to the TYPE of the pla | ok |
| W4c_number_into_structure | stop | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | ok | words: a path that names no one value is not interpreted yet | ok |
| W4d_number_into_array | 27 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 27 | ok |
| W5a_no_field | stop | stop: the record that the pointer aims at has no field of this name: nope | ok | words: a path that names no one value is not interpreted yet | ok |
| W5b_null_place | stop | stop: a dereference of a null pointer | ok | words: a dereference of a null pointer | ok |
| W5c_not_structure | stop | stop: the record that the pointer aims at has no field of this name: n | ok | words: a path through a pointer to no Structure is not interpreted yet | ok |
| W6a_link_two_steps | 39 | 39 | ok | 39 | ok |
| W6b_book_sharing | 2121 | 73 | ok (exit code mod 256) | 2121 | ok |
| W6c_book_sharing_42 | 42 | 42 | ok | 42 | ok |
| W7_loop_changing_structure | 34 | 34 | ok | 34 | ok |
| W8a_immutable | refusal | stop: the place is immutable: nothing writes it (LMX_semantics :1548): n | ok | words: the place is immutable: nothing writes it (LMX_semantics :1548) | ok |
| W8a_immutable_readback | record | stop: the place is immutable: nothing writes it (LMX_semantics :1548): n | record | words: the place is immutable: nothing writes it (LMX_semantics :1548) | record |
| W8b_const | 9 | 9 | ok | 9 | ok |
| W8c_const_typed | 9 | refusal: an operation whose operands only a conversion joins \ / in Probe\run / tool: exit | no answer (words) | 9 | ok |
| W8d_immutable_typed | refusal | refusal: an operation whose operands only a conversion joins \ / in Probe\run / tool: exit | ok | words: the place is immutable: nothing writes it (LMX_semantics :1548) | ok |
| W8e_const_input | 9 | 9 | ok | 9 | ok |
| W8f_immutable_input | refusal | stop: the place is immutable: nothing writes it (LMX_semantics :1548): n | ok | words: the place is immutable: nothing writes it (LMX_semantics :1548) | ok |
| W8f_immutable_input_readback | record | stop: the place is immutable: nothing writes it (LMX_semantics :1548): n | record | words: the place is immutable: nothing writes it (LMX_semantics :1548) | record |
| W8g_immutable_struct_field | refusal | stop: the record that the pointer aims at has no field of this name: k | ok | words: a path that names no one value is not interpreted yet | ok |
| W8h_immutable_struct_field_typed | refusal | refusal: an operation whose operands only a conversion joins \ / in Probe\run / tool: exit | ok | words: a path that names no one value is not interpreted yet | ok |
| W9a_plus_assign | 33 | refusal: a store by this sign into a field found by name: `:=` is written alone o / in Pro | no answer (words) | 33 | ok |
| W9b_prefix_increment | 33 | refusal: a store by this sign into a field found by name: `:=` is written alone o / in Pro | no answer (words) | 33 | ok |
| W9c_tuple_assign | 12 | refusal: a field found by name among the places of a group assignment o / in Probe\run / t | no answer (words) | 12 | ok |
