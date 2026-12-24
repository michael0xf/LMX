# The 332 note rows by the cause of their first refusal

Each row stops at its first refusal, so `frees` = the rows whose first refusal this is: the most that fixing it alone could free.

| cause | frees | examples |
| --- | ---: | --- |
| a call of what is not one method (other or no name) | 39 | walk_random_s1_negative_control, walk_random_s2_negative_control, walk_random_s3_negative_control |
| a call of a C library function (c.*) | 22 | float_printer, writer_marks, pointer_part |
| a place of TYPE @KernelLmx (a pointer to a graph item) | 21 | sys_thread, sys_thread_two, two_threads |
| a place of a C type (c.decContext, c.pthread_mutex_t) | 19 | zeroed_object, decimal_sum, refused_no_common_type |
| a place of a TYPE not named in the message | 18 | parser_service, service_text, array_input |
| a read of a place that holds no value | 16 | unset_then_written, translate_asked, sljit_int |
| a call of a Platform function (Platform.*) | 15 | family_types_control, int_control, pointer_control |
| a value that is no number (a string, a record, a pointer) | 12 | signed_numbers, element_list, choose_type |
| a call of a method of the program by a path (Structure\method), not followed | 11 | collision_assertions, platform_file, prototype_result |
| a place of a plain TYPE (int, double) named where the method has no such place | 11 | type_of_name, thread, executor |
| a path that names a group or an Array, not one value | 11 | nested_whole, nested_count, book_e067 |
| a path whose Structure is not found in the graph | 8 | array_of_model_pointers, kw_bare, kw_bare_compound |
| a name that no place of the method has | 8 | places_context, context_type_block, post_form |
| a method whose group describes no integer result | 8 | c_type_result, call_result, call_result_more |
| an address of a method needs machine code of the running program | 7 | interpreter_check, mail, thread_stack |
| a value that is no Array where an Array is wanted | 7 | array_assign, arrays_family, array_pointer |
| a statement of a form not interpreted | 7 | root_until_none, root_until_call, root_until_fence |
| a conditional whose other branch has no TYPE to be told | 6 | family_types, int_family, double_family |
| a place of TYPE @ (an untyped pointer) | 6 | watchdog_past, watchdog_deferred, deadline_expiry |
| a library method whose component is not in the build | 6 | native_rows_call, decimal_place_refused, decimal_case_array |
| an operator of a sign not interpreted | 6 | piece_call, power_signs, power_fold |
| an expression of a form not interpreted | 6 | iterate_book, iterate_twice, iterate_named |
| a pointer place takes a pointer of another TYPE | 5 | losses_return_local_array, cast_places, number_to_pointer |
| a group of several expressions with no one value | 5 | group_pointer, group_occurrence, group_occurrence_written |
| a write into a place of a TYPE not interpreted | 5 | group_arrays, group_arrays_mixed, group_run_length |
| a call of a name that is no method (a pointer, a local or a choice) | 5 | choose_operation, refused_choose_operation, root_call |
| an assignment of a form not interpreted | 5 | group_return_not_written, root_e099, root_group_count |
| a place of another pointer TYPE (@T, @@, @longlong, @Thread, ...) | 4 | lmx_places, refused_pointer_long, thread_names |
| a call of a sys.* operation (sys.alignof, sys.fromLmx, ...) | 3 | parser_random, native_rows_check, interpreter_index |
| a write to what is no place of an activation | 3 | context_input, group_structure, refused_no_left_statement |
| a failure that no caller handles left the method | 3 | array_run_length_short, array_computed, array_two_axes_index |
| an assignment between Arrays of different TYPEs | 3 | array_shape_parted, array_other_type, array_longlong_from_long |
| an address of a form not interpreted | 2 | returned_value, losses_return_expression |
| a method that ends without return | 2 | lexical_path, end_without_value |
| an operation with no value | 2 | fold_quotient, double_pow |
| an index of a form not interpreted | 2 | in_08_2d_flat_six, in_15_open_2d_from_six |
| more arguments than the method has inputs | 2 | nil_not_written, type_block_of_structure |
| a path through a pointer to no Structure | 1 | index_paths |
| a list of lists as the value of an Array | 1 | array_list_self |
| a declared value named before it is computed at the call | 1 | signature_inline |
| a call of another dotted kernel name (Thread.*, Memory.*, ...) | 1 | dot_own_thread |
| a one-step path to a name the graph does not declare | 1 | root_call_write |
| a conversion between TYPEs with no row of the table | 1 | decimal_from_double_refused |
| other: no row for this sign and these TYPEs: decimal | 1 | power_exponent_refused |
| a value that is no integer | 1 | root_place_formal |
| a declaration of a form not interpreted | 1 | refused_two_values |
| a return: of a form not interpreted | 1 | refused_return_values |
| a sizeof of a division or a remainder | 1 | fold_random |
