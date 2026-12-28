# TRANSLATE-REFUSALS-20261228 (finder, для speed, fable_pc, opus; только чтение)

Программ и тестов (lmx-dev/kernel-3/tests, programs; tools; docs/com.mtk.map), вызывающих sys.translate: 51

- lmx-dev/kernel-3/tests/array_address_translate.lm2
- lmx-dev/kernel-3/tests/call_translate.lm2
- lmx-dev/kernel-3/tests/from_lmx_after_refusal.lm2
- lmx-dev/kernel-3/tests/interpreter_sys.lm2
- lmx-dev/kernel-3/tests/owner_given.lm2
- lmx-dev/kernel-3/tests/owner_lent.lm2
- lmx-dev/kernel-3/tests/platforms_asked.lm2
- lmx-dev/kernel-3/tests/post_node.lm2
- lmx-dev/kernel-3/tests/printf_forms.lm2
- lmx-dev/kernel-3/tests/refused_name_words.lm2
- lmx-dev/kernel-3/tests/refused_no_result.lm2
- lmx-dev/kernel-3/tests/refused_rows_a.lm2
- lmx-dev/kernel-3/tests/refused_rows_b.lm2
- lmx-dev/kernel-3/tests/refused_rows_c.lm2
- lmx-dev/kernel-3/tests/refused_rows_d.lm2
- lmx-dev/kernel-3/tests/refused_rows_e.lm2
- lmx-dev/kernel-3/tests/refused_rows_f.lm2
- lmx-dev/kernel-3/tests/refused_rows_g.lm2
- lmx-dev/kernel-3/tests/root_call_translate.lm2
- lmx-dev/kernel-3/tests/root_order_translate.lm2
- lmx-dev/kernel-3/tests/sljit_addresses.lm2
- lmx-dev/kernel-3/tests/sljit_bool.lm2
- lmx-dev/kernel-3/tests/sljit_c_calls.lm2
- lmx-dev/kernel-3/tests/sljit_c_wrappers.lm2
- lmx-dev/kernel-3/tests/sljit_calls.lm2
- lmx-dev/kernel-3/tests/sljit_decimal.lm2
- lmx-dev/kernel-3/tests/sljit_emit.lm2
- lmx-dev/kernel-3/tests/sljit_fields.lm2
- lmx-dev/kernel-3/tests/sljit_int.lm2
- lmx-dev/kernel-3/tests/sljit_loop_stop.lm2
- lmx-dev/kernel-3/tests/sljit_many.lm2
- lmx-dev/kernel-3/tests/sljit_named.lm2
- lmx-dev/kernel-3/tests/sljit_native.lm2
- lmx-dev/kernel-3/tests/sljit_number.lm2
- lmx-dev/kernel-3/tests/sljit_places.lm2
- lmx-dev/kernel-3/tests/sljit_pointers.lm2
- lmx-dev/kernel-3/tests/sljit_procedures.lm2
- lmx-dev/kernel-3/tests/sljit_sizes.lm2
- lmx-dev/kernel-3/tests/sljit_unit_ops.lm2
- lmx-dev/kernel-3/tests/sljit_wide.lm2
- lmx-dev/kernel-3/tests/sljit_widths.lm2
- lmx-dev/kernel-3/tests/translate_answer.lm2
- lmx-dev/kernel-3/tests/translate_asked.lm2
- lmx-dev/kernel-3/tests/translate_bodies.lm2
- lmx-dev/kernel-3/tests/translate_not_ready.lm2
- lmx-dev/kernel-3/tests/translate_numbers.lm2
- lmx-dev/kernel-3/tests/translate_own_initial.lm2
- lmx-dev/kernel-3/tests/translate_said.lm2
- lmx-dev/kernel-3/tests/translate_same_path.lm2
- lmx-dev/kernel-3/tests/translate_spelled.lm2
- lmx-dev/kernel-3/tests/view_slots_translated.lm2

Строк приёмки с ожиданием отказа от sys.translate (в заметке «translat» и «refus»): 48

| строка | файл | заметка (120 знаков) |
|---|---|---|
| refused_rows_a | 0 | 13 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| refused_rows_b | 0 | 6 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| refused_rows_c | 0 | 14 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| refused_rows_d | 0 | 9 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| refused_rows_e | 0 | 15 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| refused_rows_f | 0 | 15 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| refused_rows_g | 0 | 10 refused rows that sys.translate answers as the tool does (number and words); the first that differs is named |
| owner_lent | 0 | the parent of the translated text is only lent: a program place above it is refused by words |
| view_slots_translated | 0 | an edit of a slot is seen by the next explicit translation of the graph: the path that names no field now is refused |
| translate_own_initial | 0 | a line of the top level declared by a call: sys.translate gives its answer or a refusal by words, and never falls |
| move_field_14 | refused:11 moveField takes three arguments: the Structure, its new Parent and the index | moveField (semantics, moves and copies): refused by the translator: moveField takes three arguments |
| bare_none | abort | a step through a place that holds 0: a null pointer by words, at run; refused at translation before |
| translate_said | 0 | packages: sljit; sys.translate while running: the smallest method runs, a wrong one is refused by words in errors |
| restart_break_refused | refused:11 break and continue require a loop around them (LMX_semantics #branches) break in RestartBreakRefused\run | break with no loop around it is refused by the translator in words |
| translate_same_path | 0 | sys.translate: a method of the selected Structure and a method of the kernel of one path, both reached, are refused in w |
| rule_s1238_01b | 0 | LMX_semantics.en.md:1238: For a direct call the translator refuses a call that does not supply a `required` input, at ev |
| rule_s1238_01a | refused:11 the call does not supply a required input a in Probe\run | LMX_semantics.en.md:1238: For a direct call the translator refuses a call that does not supply a `required` input, at ev |
| sys_name_byte | refused:15 A call of a method reached through a path is not written yet. byte in Probe\run | translator refuses this form by its words; the interpreter gives 99 (an interpreter-road row) |
| s0293_01a | abort | sys.priority of a name that is no operation: the translator aborts (signal 6); the interpreter refuses by the same words |
| yield_letters_interpreted | 0 | a suspended activation of the interpreter lives from letter to letter over the ends of turns; the refusals of the first  |
| item10_p2_tr | refused:11 the binding is const: nothing writes it by name | translator road of p2_const_assign: const binding written by its bare name: refused by the const rule |
| item10_p3_tr | refused:11 the binding is const: nothing writes it by name | translator road of p3_const_incr: const binding incremented by its bare name: refused by the const rule |
| item10_p4_tr | refused:11 the binding is const: nothing writes it by name | translator road of p4_const_pair_incr: composite occurrence under const, ++: refused by the const rule |
| item10_p5_tr | refused:11 the binding is const: nothing writes it by name | translator road of p5_const_pair_decr: composite occurrence under const, --: refused by the const rule |
| item10_p6_tr | refused:11 the binding is const: nothing writes it by name | translator road of p6_const_pair_plus: composite occurrence under const, +=: refused by the const rule |
| item10_p9_tr | refused:11 the binding is const: nothing writes it by name | translator road of p9_expr_composite: composite assignment inside an expression under const: refused by the const rule |
| item10_p10_tr | refused:11 the binding is const: nothing writes it by name | translator road of p10_expr_bare: bare name written inside an expression under const: refused by the const rule |
| item10_p11_tr | refused:11 the binding is const: nothing writes it by name | translator road of p11_double_paren: composite under two wrappers under const: the translator refuses by the const rule; |
| p12a_tr | refused:11 the binding is const: nothing writes it by name | translator road: (0)value := 8 under a const block of the method: the translator refuses by the const rule, naming value |
| p12b_tr | refused:11 the binding is const: nothing writes it by name | translator road: the bare value := 8 under the same const block (control): refused by the const rule, naming value |
| satisfies_s1548_01_a | 0 | book s1548/01a: expected 0 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. satis |
| satisfies_s1548_01_b | 11 | book s1548/01b: expected 11 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. sati |
| satisfies_s1548_02_a | 1 | book s1548/02a: expected 1 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. satis |
| satisfies_s1548_02_b | 0 | book s1548/02b: expected 0 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. satis |
| satisfies_s2922_02_a | 10 | book s2922/02a: expected 10 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. sati |
| satisfies_s2922_02_b | 11 | book s2922/02b: expected 11 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. sati |
| satisfies_s3145_01_a | 1 | book s3145/01a: expected 1 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. satis |
| satisfies_s3145_01_b | 0 | book s3145/01b: expected 0 (forms-224.tsv); 224 translator: refused 15: This form of satisfies is not written yet. satis |
| found_unstated | refused:15 nothing states the TYPE | nothing states a TYPE: refused at translation |
| entry_path_scalar | refused:11 the entry that the index takes is a scalar | entry 0 is an int, which has no fields: refused at translation |
| root_order_translate | 0 | the order of need by sys.translate: a ring refused by words, a chain written |
| array_address_translate | 0 | an Array named without @ is refused by words, sys.translate road |
| root_call_translate | 0 | the same under sys.translate; a result taken from a root method is refused with its reason |
| catch_two_blocks | 0 | two blocks with `catch: interpreter:` in one method are translated (the first join227 refused it) |
| array_formal_swapped | refused:11 an Array of a written shape takes exactly the count of its extents | [][3] given [3][2] is refused at translation |
| bare_record_computed | refused:15 the address of a method whose input has a computed declared value | a computed input of the target: refused at translation |
| lmx_operand_unproven | refused:15 The TYPE `lmx` (a link) in this operation is not written yet | the target is not proven: the translator refuses, naming the step |
| lmx_operand_unproven_letter | 8 | the target is not proven: the translator refuses, naming the step (the interpreter, by a letter) |

Слова отказа, найденные в строках kernel/*.lm2 (кавычки, 12–160 знаков, со словами not written/not interpreted/refused/cannot): 433 уникальных

- (23) a place of this TYPE is not interpreted yet
- (13) the library of this method is not among the components of the build (packages: number): number.decimal
- (11) Reading this place of the graph through a path is not written yet.
- (9) the library of this method is not among the components of the build (packages: number): number.real
- (9) The TYPE of this method's header or result is not written yet.
- (8) A `yield` of this form is not written yet.
- (7) arithmetic on a pointer is not interpreted yet
- (7) a pointer place takes a target of its Model's own layout: this one is not told to be one
- (7) the library of this method is not among the components of the build (packages: number): number.bigint
- (7) A depth or index path that names no place of the graph is not written yet.
- (7) A group assignment whose place TYPE cannot be read is not written yet.
- (6) the name is not declared
- (5) a path through a pointer to no Structure is not interpreted yet
- (5) an index that is no integer is not interpreted yet
- (5) a call of what is not one method of the program is not interpreted yet
- (5) a declaration of this form is not interpreted yet
- (5) an assignment of this form is not interpreted yet
- (5) the statement that a suspended activation goes on after is not found
- (5) A name that is not declared here is not written yet.
- (5) Indexing an Array whose shape (axes) is not known here is not written yet.
- (4) an index of this form is not interpreted yet
- (4) a path whose Structure is not found is not interpreted yet
- (4) A call of a method reached through a path is not written yet.
- (4) The TYPE of this place of the graph is not written yet.
- (4) This form of Array declaration is not written yet.
- (4) This Array routine (axes, fill, known extent or opening) is not written yet for this declaration.
- (4) a field read through a bare pointer, whose Structure is not named at the place, is not written yet
- (4) A square suffix `[..]` on a path step, with this number of steps, is not written yet.
- (4) A cast of this form is not written yet.
- (4) A `yield` in a method that has to do with a `context:` place is not written yet.
- (4) the field is a declaration that is not one record
- (3) the place of a caller beyond the machine code that began this run is not interpreted yet
- (3) a decimal is not taken by a place that is not a decimal
- (3) a bigint is not taken by a place that is not a bigint
- (3) an assignment between Arrays of different TYPEs is not interpreted yet
- (3) a conditional between these TYPEs is not interpreted yet
- (3) a cast to this TYPE is not interpreted yet
- (3) an each: of this form is not interpreted yet
- (3) outcome: refused\ndiagnostic: \
- (3) a method is not under the root of its unit
