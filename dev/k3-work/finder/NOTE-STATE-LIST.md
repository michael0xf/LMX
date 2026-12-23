# Вызовы `note(state …)` в ядре (walk, unit, unit_declarations)

Составил finder (Windows), поручение haiku: только поиск, ничего не менялось. Колонка «текст» — все строки в кавычках из вызова, как написаны; если кавычек нет, — аргумент целиком. «многострочный»: вызов не закрывается на той же строке; тогда в колонке первые 200 символов вызова.

Всего: 289 вызовов. По файлам: walk.lm2 — 278, unit.lm2 — 11, unit_declarations.lm2 — 0.

| файл | строка | многострочный | комментарий | текст |
|---|---|---|---|---|
| walk.lm2 | 947 | нет | нет | array_library_array |
| walk.lm2 | 994 | нет | нет | a copy into an element of an Array of Structures held by value takes a declared Structure or another element |
| walk.lm2 | 997 | нет | нет | a copy into an element of an Array of Structures held by value from another Model |
| walk.lm2 | 1022 | нет | нет | array_library_array |
| walk.lm2 | 1080 | нет | нет | array_library_array |
| walk.lm2 | 1207 | нет | нет | group_place_type |
| walk.lm2 | 1219 | нет | нет | group_place_type |
| walk.lm2 | 1273 | нет | нет | group_member |
| walk.lm2 | 1602 | нет | нет | a computed declared value of an input past the sixty-fourth |
| walk.lm2 | 1974 | нет | нет | test of a requirement (a check that the build-test phase would execute) |
| walk.lm2 | 2957 | нет | нет | (без кавычек) (state container) |
| walk.lm2 | 2972 | нет | нет | (без кавычек) (state container) |
| walk.lm2 | 3039 | нет | нет | (без кавычек) (state holder) |
| walk.lm2 | 3048 | нет | нет | (без кавычек) (state holder) |
| walk.lm2 | 3545 | нет | нет | depth |
| walk.lm2 | 3578 | нет | нет | context_chain |
| walk.lm2 | 3581 | нет | нет | test (a check that the build-test phase would execute) |
| walk.lm2 | 3625 | нет | нет | array_form |
| walk.lm2 | 3630 | нет | нет | array_form |
| walk.lm2 | 3633 | нет | нет | array_library |
| walk.lm2 | 3650 | нет | нет | array_element_type |
| walk.lm2 | 3660 | нет | нет | array_element_type |
| walk.lm2 | 3670 | нет | нет | array_library_axes |
| walk.lm2 | 3672 | нет | нет | array_library_known |
| walk.lm2 | 3674 | нет | нет | array_library_open |
| walk.lm2 | 3675 | нет | нет | array_library_array |
| walk.lm2 | 3714 | нет | нет | array_element |
| walk.lm2 | 3723 | нет | нет | array_element |
| walk.lm2 | 3728 | нет | нет | a written text of a wchar_t Array |
| walk.lm2 | 3806 | нет | нет | the written value of a char Array is not read |
| walk.lm2 | 3814 | нет | нет | a written list of Structures held by value |
| walk.lm2 | 3839 | нет | нет | an Array field with a written value in a Structure held by value is not filled yet |
| walk.lm2 | 3845 | нет | нет | array_library_array |
| walk.lm2 | 3889 | нет | нет | array_extent |
| walk.lm2 | 3927 | нет | нет | array_library_fill |
| walk.lm2 | 3946 | нет | нет | array_library_array |
| walk.lm2 | 3956 | нет | нет | an Array of an open extent declared from another Array |
| walk.lm2 | 3960 | нет | нет | array_library_array |
| walk.lm2 | 4015 | нет | нет | square |
| walk.lm2 | 4019 | нет | нет | square |
| walk.lm2 | 4029 | нет | нет | square |
| walk.lm2 | 4032 | нет | нет | square |
| walk.lm2 | 4035 | нет | нет | square |
| walk.lm2 | 4068 | нет | нет | statement_word |
| walk.lm2 | 4084 | нет | нет | record_text |
| walk.lm2 | 4113 | нет | нет | statement_square |
| walk.lm2 | 4115 | нет | нет | statement_depth |
| walk.lm2 | 4117 | нет | нет | statement_disabled |
| walk.lm2 | 4119 | нет | нет | statement_literal |
| walk.lm2 | 4120 | нет | нет | statement_field |
| walk.lm2 | 4174 | нет | нет | return_local_address |
| walk.lm2 | 4182 | нет | нет | a pointer place takes a target of its Model's own layout: this one is not told to be one |
| walk.lm2 | 4224 | нет | нет | condition |
| walk.lm2 | 4284 | нет | нет | a pointer place takes a target of its Model's own layout: this one is not told to be one |
| walk.lm2 | 4293 | нет | нет | a pointer place takes a target of its Model's own layout: this one is not told to be one |
| walk.lm2 | 4352 | нет | нет | frame_head |
| walk.lm2 | 4389 | нет | нет | block_member |
| walk.lm2 | 4393 | нет | нет | local_is_a_word |
| walk.lm2 | 4433 | нет | нет | a view without the Structure or Array it is of |
| walk.lm2 | 4437 | нет | нет | a view is taken of a Structure or an Array |
| walk.lm2 | 4440 | нет | нет | a view is taken of a Structure or an Array |
| walk.lm2 | 4452 | нет | нет | a view is taken of a Structure or an Array |
| walk.lm2 | 4455 | нет | нет | a view is taken of a Structure or an Array |
| walk.lm2 | 4462 | нет | нет | a view is taken of a Structure or an Array |
| walk.lm2 | 4492 | нет | нет | declaration_form |
| walk.lm2 | 4496 | нет | нет | declaration_name |
| walk.lm2 | 4499 | нет | нет | a place of the TYPE of a Structure |
| walk.lm2 | 4502 | нет | нет | local_is_a_word |
| walk.lm2 | 4508 | нет | нет | a local that points to a Structure of the source |
| walk.lm2 | 4511 | нет | нет | a pointer place takes a target of its Model's own layout: this one is not told to be one |
| walk.lm2 | 4591 | нет | нет | array_of_structure |
| walk.lm2 | 4592 | нет | нет | declaration_head |
| walk.lm2 | 4854 | нет | нет | a place of the TYPE of a Structure |
| walk.lm2 | 4904 | нет | нет | test (a check that the build-test phase would execute) |
| walk.lm2 | 4941 | нет | нет | local_is_a_word |
| walk.lm2 | 4946 | нет | нет | two inputs of one name |
| walk.lm2 | 4957 | нет | нет | a pointer to a Structure of the source in a header |
| walk.lm2 | 4978 | нет | нет | a place of the TYPE of a Structure |
| walk.lm2 | 4982 | нет | нет | header_type |
| walk.lm2 | 5013 | нет | нет | header_type |
| walk.lm2 | 5025 | нет | нет | header_type |
| walk.lm2 | 5048 | нет | нет | header_type |
| walk.lm2 | 5064 | нет | нет | header_type |
| walk.lm2 | 5165 | нет | нет | header_type |
| walk.lm2 | 5203 | нет | нет | header_type |
| walk.lm2 | 5324 | нет | нет | context_chain |
| walk.lm2 | 5326 | нет | нет | context_type |
| walk.lm2 | 5344 | нет | нет | context_type |
| walk.lm2 | 5391 | нет | нет | need_table_places |
| walk.lm2 | 5415 | нет | нет | need_table_nodes |
| walk.lm2 | 5421 | нет | нет | need_table_closure |
| walk.lm2 | 5883 | нет | нет | entry_lexical |
| walk.lm2 | 5922 | нет | нет | context_outer_place |
| walk.lm2 | 5932 | нет | нет | header_type |
| walk.lm2 | 6420 | нет | нет | declaration |
| walk.lm2 | 6427 | нет | нет | square |
| walk.lm2 | 6430 | нет | нет | operand_string_mark |
| walk.lm2 | 6432 | нет | нет | operand_mark |
| walk.lm2 | 6434 | нет | нет | operand_skip |
| walk.lm2 | 6436 | нет | нет | operand_disabled |
| walk.lm2 | 6437 | нет | нет | operand_field |
| walk.lm2 | 6453 | нет | нет | operand_noname_untyped |
| walk.lm2 | 6456 | нет | нет | operand_noname_characters |
| walk.lm2 | 6458 | нет | нет | operand_noname_spelling |
| walk.lm2 | 6459 | нет | нет | operand_noname_record |
| walk.lm2 | 6462 | нет | нет | declaration |
| walk.lm2 | 6465 | нет | нет | operand_noname_untyped |
| walk.lm2 | 6512 | нет | нет | operand_row |
| walk.lm2 | 6517 | нет | нет | operand_float |
| walk.lm2 | 6535 | нет | нет | operand_integer |
| walk.lm2 | 6549 | нет | нет | name |
| walk.lm2 | 6575 | нет | нет | name_type |
| walk.lm2 | 6583 | нет | нет | name |
| walk.lm2 | 6614 | нет | нет | group_of_many |
| walk.lm2 | 6627 | нет | нет | frame_unnamed |
| walk.lm2 | 6641 | нет | нет | path_use |
| walk.lm2 | 6668 | нет | нет | frame_nogroup |
| walk.lm2 | 6687 | нет | нет | square |
| walk.lm2 | 6690 | нет | нет | square |
| walk.lm2 | 6699 | нет | нет | name |
| walk.lm2 | 6702 | нет | нет | depth |
| walk.lm2 | 6732 | нет | нет | square |
| walk.lm2 | 6742 | нет | нет | square |
| walk.lm2 | 6745 | нет | нет | depth |
| walk.lm2 | 6771 | нет | нет | square |
| walk.lm2 | 6782 | нет | нет | call_parent |
| walk.lm2 | 6784 | нет | нет | depth |
| walk.lm2 | 6799 | нет | нет | call_parent |
| walk.lm2 | 6811 | нет | нет | depth |
| walk.lm2 | 6845 | нет | нет | cast |
| walk.lm2 | 6848 | нет | нет | cast |
| walk.lm2 | 6860 | нет | нет | cast |
| walk.lm2 | 6862 | нет | нет | depth |
| walk.lm2 | 6910 | нет | нет | name |
| walk.lm2 | 6924 | нет | нет | depth |
| walk.lm2 | 6946 | нет | нет | a step after a leading backslash that is no name |
| walk.lm2 | 7016 | нет | нет | context_address |
| walk.lm2 | 7018 | нет | нет | method_ref_hidden |
| walk.lm2 | 7021 | нет | нет | method_entry |
| walk.lm2 | 7024 | нет | нет | the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet |
| walk.lm2 | 7032 | нет | нет | path_end |
| walk.lm2 | 7037 | нет | нет | structure |
| walk.lm2 | 7054 | нет | нет | sign |
| walk.lm2 | 7056 | нет | нет | depth |
| walk.lm2 | 7064 | нет | нет | array |
| walk.lm2 | 7071 | нет | нет | lmx |
| walk.lm2 | 7096 | нет | нет | sign |
| walk.lm2 | 7118 | нет | нет | sign |
| walk.lm2 | 7127 | нет | нет | depth |
| walk.lm2 | 7131 | нет | нет | array |
| walk.lm2 | 7133 | нет | нет | lmx |
| walk.lm2 | 7141 | нет | нет | depth |
| walk.lm2 | 7155 | нет | нет | sign |
| walk.lm2 | 7157 | нет | нет | depth |
| walk.lm2 | 7161 | нет | нет | array |
| walk.lm2 | 7176 | нет | нет | depth |
| walk.lm2 | 7187 | нет | нет | array |
| walk.lm2 | 7189 | нет | нет | lmx |
| walk.lm2 | 7204 | нет | нет | arms |
| walk.lm2 | 7849 | нет | нет | no_local_memory |
| walk.lm2 | 8301 | нет | нет | two signatures name each other |
| walk.lm2 | 8452 | нет | нет | a counted step of a value |
| walk.lm2 | 8455 | нет | нет | a counted step with a computed number |
| walk.lm2 | 8459 | нет | нет | a counted step with a computed number |
| walk.lm2 | 8477 | нет | нет | path_level |
| walk.lm2 | 8485 | нет | нет | path_level |
| walk.lm2 | 8495 | нет | нет | path_noname |
| walk.lm2 | 8499 | нет | нет | path_noname |
| walk.lm2 | 8503 | нет | нет | path_computed |
| walk.lm2 | 8506 | нет | нет | choose several |
| walk.lm2 | 8508 | нет | нет | choose run |
| walk.lm2 | 8512 | нет | нет | choose run |
| walk.lm2 | 8515 | нет | нет | choose run |
| walk.lm2 | 8518 | нет | нет | choose several |
| walk.lm2 | 8520 | нет | нет | depth |
| walk.lm2 | 8545 | нет | нет | choose run |
| walk.lm2 | 8548 | нет | нет | type number |
| walk.lm2 | 8556 | нет | нет | choose structure |
| walk.lm2 | 8558 | нет | нет | choose pointer |
| walk.lm2 | 8588 | нет | нет | a counted step with a computed number |
| walk.lm2 | 8591 | нет | нет | a counted step with a computed number |
| walk.lm2 | 8605 | нет | нет | a counted step that is called |
| walk.lm2 | 8630 | нет | нет | path_level |
| walk.lm2 | 8656 | нет | нет | path_other |
| walk.lm2 | 8686 | нет | нет | call_method |
| walk.lm2 | 8703 | нет | нет | call_callable |
| walk.lm2 | 8720 | нет | нет | call_result |
| walk.lm2 | 8724 | нет | нет | depth |
| walk.lm2 | 8763 | нет | нет | square |
| walk.lm2 | 8766 | нет | нет | path_index_name |
| walk.lm2 | 8769 | нет | нет | path_index_member |
| walk.lm2 | 8771 | нет | нет | depth |
| walk.lm2 | 8792 | нет | нет | path_index_held |
| walk.lm2 | 8796 | нет | нет | square |
| walk.lm2 | 8799 | нет | нет | path_index_element |
| walk.lm2 | 8802 | нет | нет | an index of another primitive TYPE, received through a conversion |
| walk.lm2 | 9019 | нет | нет | address |
| walk.lm2 | 9037 | нет | нет | operand_square |
| walk.lm2 | 9039 | нет | нет | operand_mark |
| walk.lm2 | 9041 | нет | нет | operand_depth |
| walk.lm2 | 9043 | нет | нет | operand_disabled |
| walk.lm2 | 9045 | нет | нет | operand_skip |
| walk.lm2 | 9047 | нет | нет | operand_comment |
| walk.lm2 | 9049 | нет | нет | operand_literal |
| walk.lm2 | 9050 | нет | нет | operand_form |
| walk.lm2 | 9058 | нет | нет | declaration |
| walk.lm2 | 9135 | нет | нет | name |
| walk.lm2 | 9141 | нет | нет | name_type |
| walk.lm2 | 9185 | нет | нет | flat_name |
| walk.lm2 | 9211 | нет | нет | operand_square |
| walk.lm2 | 9227 | нет | нет | square |
| walk.lm2 | 9231 | нет | нет | a whole element of an Array of Structures held by value |
| walk.lm2 | 9241 | нет | нет | an Array whose element TYPE the text route cannot spell |
| walk.lm2 | 9260 | нет | нет | operand_square |
| walk.lm2 | 9279 | нет | нет | group_of_many |
| walk.lm2 | 9297 | нет | нет | frame_arity |
| walk.lm2 | 9368 | нет | нет | cast_type |
| walk.lm2 | 9386 | нет | нет | cast_type_spelling |
| walk.lm2 | 9407 | нет | нет | a conditional without its two branches |
| walk.lm2 | 9456 | нет | нет | frame_call |
| walk.lm2 | 9458 | нет | нет | frame_unnamed_text |
| walk.lm2 | 9497 | нет | нет | path_use |
| walk.lm2 | 9508 | нет | нет | dereference |
| walk.lm2 | 9511 | нет | нет | depth |
| walk.lm2 | 9519 | нет | нет | a method named after a leading backslash |
| walk.lm2 | 9521 | нет | нет | a leading backslash to what is no place |
| walk.lm2 | 9537 | нет | нет | a named actual through a reference with no signature |
| walk.lm2 | 9605 | нет | нет | an input left out of a call through a reference |
| walk.lm2 | 9638 | нет | нет | depth |
| walk.lm2 | 9643 | нет | нет | call_target |
| walk.lm2 | 9689 | нет | нет | a field behind a returned pointer |
| walk.lm2 | 9781 | нет | нет | call_target |
| walk.lm2 | 9969 | нет | нет | a declared value that names another input, to be computed in the method's frame |
| walk.lm2 | 9972 | нет | нет | input_source |
| walk.lm2 | 9991 | нет | нет | a declared value that names another input, to be computed in the method's frame |
| walk.lm2 | 9998 | нет | нет | input_source |
| walk.lm2 | 10094 | нет | нет | hidden_foreign_type |
| walk.lm2 | 10265 | нет | нет | a path through a pointer field of the graph |
| walk.lm2 | 10315 | нет | нет | depth |
| walk.lm2 | 10382 | нет | нет | path_step |
| walk.lm2 | 10395 | нет | нет | path_step |
| walk.lm2 | 10405 | нет | нет | depth |
| walk.lm2 | 10433 | нет | нет | a sign with no meaning for the TYPE of its operand |
| walk.lm2 | 10434 | нет | нет | an operation whose operands only a conversion joins |
| walk.lm2 | 10613 | нет | нет | autofill_formal |
| walk.lm2 | 10624 | нет | нет | a pointer place takes a target of its Model's own layout: this one is not told to be one |
| walk.lm2 | 10702 | нет | нет | a computed declared value of an input past the sixty-fourth |
| walk.lm2 | 10740 | нет | нет | graph_place_owner |
| walk.lm2 | 10744 | нет | нет | graph_place_read |
| walk.lm2 | 10751 | нет | нет | graph_place_owner |
| walk.lm2 | 10782 | нет | нет | (без кавычек) (state) |
| walk.lm2 | 10811 | нет | нет | a field with no value behind a pointer |
| walk.lm2 | 10813 | нет | нет | the field is a declaration that is not one record |
| walk.lm2 | 10818 | нет | нет | graph_place_read |
| walk.lm2 | 10825 | нет | нет | graph_place_type |
| walk.lm2 | 10884 | нет | нет | graph_place_owner |
| walk.lm2 | 10886 | нет | нет | graph_place_cell |
| walk.lm2 | 10890 | нет | нет | the field is a declaration that is not one record |
| walk.lm2 | 10892 | нет | нет | graph_place_none |
| walk.lm2 | 10895 | нет | нет | graph_place_read |
| walk.lm2 | 10916 | нет | нет | graph_place_type |
| walk.lm2 | 10940 | нет | нет | graph_place_read |
| walk.lm2 | 10990 | нет | нет | (без кавычек) (state) |
| walk.lm2 | 11131 | нет | нет | throws list (a list that copies itself) |
| walk.lm2 | 11153 | нет | нет | throws list (what is copied is no list and no method of the program) |
| walk.lm2 | 11169 | нет | нет | throws list |
| walk.lm2 | 11292 | нет | нет | throws entry (a method that declares failures as an entry of the unit) |
| walk.lm2 | 11294 | нет | нет | throws expression (a call that can fail inside a larger expression) |
| walk.lm2 | 11296 | нет | нет | throws expression (two calls that can fail in one value) |
| walk.lm2 | 11340 | нет | нет | throws entry (a call that can fail in the code of the root) |
| walk.lm2 | 11368 | нет | нет | throws expression (a value whose TYPE is not told) |
| walk.lm2 | 11433 | нет | нет | throws entry (throw in the code of the root) |
| walk.lm2 | 11435 | нет | нет | throw (one failure with its values) |
| walk.lm2 | 11439 | нет | нет | throw (one failure with its values) |
| walk.lm2 | 11442 | нет | нет | throws payload (a failure that carries values) |
| walk.lm2 | 11461 | нет | нет | throws entry (catch in the code of the root) |
| walk.lm2 | 11475 | нет | нет | throws payload (a place of a catch for the values of a failure) |
| walk.lm2 | 11511 | нет | нет | throws list (throws in a nested block) |
| unit.lm2 | 555 | нет | нет | the entry of a method whose address is taken is not written |
| unit.lm2 | 574 | нет | нет | an os: branch that has no row in the table of targets |
| unit.lm2 | 584 | нет | нет | a method under a named branch of os: that has no method of its path under default: is not written yet |
| unit.lm2 | 593 | нет | нет | a method under os: whose branches declare different signatures |
| unit.lm2 | 933 | нет | нет | a method that reads the program graph is called where no pointer to it stands |
| unit.lm2 | 950 | нет | нет | a text of a method holds a mark of the graph pointer that no method stands for |
| unit.lm2 | 955 | нет | нет | the address of a method that reads the program graph is taken: it cannot be handed the pointer to the graph |
| unit.lm2 | 959 | нет | нет | a method that reads the program graph is called where no call of it is recorded, so the pointer to the graph is not handed down |
| unit.lm2 | 1176 | нет | нет | (без кавычек) (state\arena Unit\state_to_ref_array\list(state) why state\wanted) |
| unit.lm2 | 1190 | нет | нет | (без кавычек) (state\arena Unit\state_to_ref_array\list(state) why state\wanted) |
| unit.lm2 | 1414 | нет | нет | (без кавычек) (state\arena Unit\state_to_ref_array\list(state) rule state\method) |
