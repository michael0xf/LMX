Kernel copy k227o (the 227 stack on the released 226, commit d52cb02c7); tool d3, build C 29975a229c6dd077; LM3 runner built from the same sources; the fixed case runner (the preparation gets the given tool). The four _pkg rows are not run (no runner with the package number). Run on 27 December 2026.

Not run here (4): R_bigint_E_pkg, R_bigint_I_pkg, R_bigint_L_pkg, R_bigint_Z_pkg

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| F1_field_absent | stop | stop: the record that the pointer aims at has no field of this name: missing | ok | words: a path that names no one value is not interpreted yet | ok |
| F2_null_pointer | stop | stop: a dereference of a null pointer | ok | words: a dereference of a null pointer | ok |
| F3_scalar_pointer | stop | stop: the record that the pointer aims at has no field of this name: n | ok | words: a path through a pointer to no Structure is not interpreted yet | ok |
| Q1_declaration | 37 | 37 | ok | 37 | ok |
| Q2_return | 37 | 37 | ok | 37 | ok |
| Q3_call_argument | 37 | 37 | ok | 37 | ok |
| Q4_comparison | 1 | 1 | ok | 1 | ok |
| Q5_beside_literal | 37 | 37 | ok | 37 | ok |
| Q6_beside_read | 37 | 37 | ok | 37 | ok |
| Q7_index | 30 | refusal: an operation whose operands only a conversion joins xs[ / in Probe\run / tool: ex | no answer (words) | 30 | ok |
| Q8_condition | 1 | stop: a value read through a step by name is not written yet: n | no answer (words) | 1 | ok |
| Q9_while | 4 | 4 | ok | 4 | ok |
| R_array_E | 37 | refusal: An index of a member of a path is not written yet. n[ / in Probe\run / tool: exit | no answer (words) | 37 | ok |
| R_array_I | 37 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 37 | ok |
| R_array_L | 37 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 37 | ok |
| R_array_Z | 37 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 37 | ok |
| R_bigint_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 0 | WRONG |
| R_bigint_I | 37 | stop: a cast to a number of a found value that is no number: n, the cast to int | no answer (words) | 0 | WRONG |
| R_bigint_L | 37 | stop: a cast to a number of a found value that is no number: n, the cast to int | no answer (words) | 0 | WRONG |
| R_bigint_Z | 37 | stop: a cast to a number of a found value that is no number: n, the cast to int | no answer (words) | 0 | WRONG |
| R_char_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 37 | ok |
| R_char_I | 37 | 37 | ok | 37 | ok |
| R_char_L | 37 | 37 | ok | 37 | ok |
| R_char_Z | 37 | 37 | ok | 37 | ok |
| R_double_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 37 | ok |
| R_double_I | 37 | 37 | ok | 37 | ok |
| R_double_L | 37 | 37 | ok | 37 | ok |
| R_double_Z | 37 | 37 | ok | 37 | ok |
| R_inner_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 37 | ok |
| R_inner_I | 37 | 37 | ok | 37 | ok |
| R_inner_L | 37 | 37 | ok | 37 | ok |
| R_inner_Z | 37 | 37 | ok | 37 | ok |
| R_int_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 37 | ok |
| R_int_I | 37 | 37 | ok | 37 | ok |
| R_int_L | 37 | 37 | ok | 37 | ok |
| R_int_Z | 37 | 37 | ok | 37 | ok |
| R_pointer_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 37 | ok |
| R_pointer_I | 37 | 37 | ok | 37 | ok |
| R_pointer_L | 37 | 37 | ok | 37 | ok |
| R_pointer_Z | 37 | 37 | ok | 37 | ok |
| R_pointerint_E | 37 | refusal: a computed step after a step that runs Rec / in Probe\run / tool: exit 15 /  | no answer (words) | words: a computed step after a step that runs is not interpreted yet | no answer (words) |
| R_pointerint_I | 37 | refusal: A name that is not declared here is not written yet. n / in Get\take / tool: exit | no answer (words) | words: a name that no place of the method has is not interpreted yet | no answer (words) |
| R_pointerint_L | 37 | refusal: A name that is not declared here is not written yet. n / in Probe\run / tool: exi | no answer (words) | words: a name that no place of the method has is not interpreted yet | no answer (words) |
| R_pointerint_Z | 37 | refusal: A name that is not declared here is not written yet. n / in Probe\run / tool: exi | no answer (words) | words: a name that no place of the method has is not interpreted yet | no answer (words) |
| R_size_t_E | 37 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 37 | ok |
| R_size_t_I | 37 | 37 | ok | 37 | ok |
| R_size_t_L | 37 | 37 | ok | 37 | ok |
| R_size_t_Z | 37 | 37 | ok | 37 | ok |
| S1_int_slots | 35 | 35 | ok | 35 | ok |
| S2_pointer_slots | 35 | 35 | ok | 35 | ok |
| S3_int_slots_unknown | 35 | 35 | ok | 35 | ok |
| S4_pointer_slots_unknown | 35 | 35 | ok | 35 | ok |
| S5_loop_two_steps | 35 | 35 | ok | 35 | ok |
| S6_loop_four_steps | 16 | 16 | ok | 16 | ok |
| W_array | 9 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 9 | ok |
| W_bigint | 9 | stop: the conversion table has no route from the TYPE of the value to the TYPE of the fiel | no answer (words) | words: the library of this method is not among the components of the build (packages: numb | no answer (words) |
| W_char | 9 | 9 | ok | 9 | ok |
| W_double | 9 | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | no answer (words) | 9 | ok |
| W_inner | 9 | 9 | ok | 9 | ok |
| W_int | 9 | 9 | ok | 9 | ok |
| W_pointer | 9 | 9 | ok | 9 | ok |
| W_pointerint | 9 | refusal: A name that is not declared here is not written yet. n / in Probe\run / tool: exi | no answer (words) | words: a path that names no one value is not interpreted yet | no answer (words) |
| W_size_t | 9 | 9 | ok | 9 | ok |
