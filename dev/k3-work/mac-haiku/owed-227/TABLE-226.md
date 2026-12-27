Released kernel 226 (commit d52cb02c7), an own copy of its kernel folder; tool c5 (C 8ab0279c55e10c36); the LM3 runner built from the same commit. Fifty-three programs: the thirteen promised forms with the book example and two or three corners, and the three lmx programs of mac-opus; the expectations and their book lines are in MANIFEST.tsv.

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| A_named_book | 10 | 10 | ok | 10 | ok |
| A_named_c1 | stop | refusal: the call gives more actuals than the method has inputs 2 / in Probe\run / L1Unit  | ok | words: a named argument of this form is not interpreted yet | ok |
| A_named_c2 | stop | refusal: the call gives more actuals than the method has inputs 1 / in Probe\run / L1Unit  | ok | words: a named argument of this form is not interpreted yet | ok |
| B_until_book | 128 | 128 | ok | 128 | ok |
| B_until_c1 | record | refusal: until closes no block n / in Probe\run / L1Unit prints the unit as the walk left  | record | words: an until: of this form is not interpreted yet | record |
| B_until_c2 | record | refusal: until closes no block n / in Probe\run / L1Unit prints the unit as the walk left  | record | words: an until: of this form is not interpreted yet | record |
| B_until_c3 | record | refusal: until closes no block n / in Probe\run / L1Unit prints the unit as the walk left  | record | words: an until: of this form is not interpreted yet | record |
| C_decimal_book | 1 | 1 | ok | 1 | ok |
| C_decimal_c1 | 1 | 1 | ok | words: a written number with a fraction is decimal, which the interpreter does not hold ye | no answer (words) |
| C_decimal_c2 | 1 | 1 | ok | words: a written number with a fraction is decimal, which the interpreter does not hold ye | no answer (words) |
| C_decimal_c3 | 1 | refusal: the library of this method is not among the components of the build (packages: nu | no answer (words) | words: a written number with a fraction is decimal, which the interpreter does not hold ye | no answer (words) |
| D_each_book | 15 | 15 | ok | 15 | ok |
| D_each_c1 | record | refusal: A call of a method reached through a path is not written yet. each / in Probe\run | record | words: an each: of this form is not interpreted yet | record |
| D_each_c2 | record | refusal: `each` declares its element in its first field total / in Probe\run / L1Unit prin | record | words: an each: of this form is not interpreted yet | record |
| D_each_c3 | record | refusal: `each` declares its element in its first field total / in Probe\run / L1Unit prin | record | words: an each: of this form is not interpreted yet | record |
| E_yield_value_book | 25 | 25 | ok | 25 | ok |
| E_yield_value_c1 | 16 | refusal: This word of the language is not written yet. yield / in Gen\next / tool: exit 15 | no answer (words) | words: a call of what is not one method of the program is not interpreted yet | no answer (words) |
| E_yield_value_c2 | 16 | refusal: This word of the language is not written yet. yield / in Gen\next / tool: exit 15 | no answer (words) | words: a call of what is not one method of the program is not interpreted yet | no answer (words) |
| F_yield_loop_book | 15 | refusal: A `yield` in the body of `for:`, `each:` or `until:` is not written yet. yield /  | no answer (words) | words: A `yield` in the body of `for:`, `each:` or `until:` is not written yet. | no answer (words) |
| F_yield_loop_c1 | 3 | refusal: A `yield` in the body of `for:`, `each:` or `until:` is not written yet. yield /  | no answer (words) | words: A `yield` in the body of `for:`, `each:` or `until:` is not written yet. | no answer (words) |
| F_yield_loop_c2 | 6 | refusal: A `yield` in the body of `for:`, `each:` or `until:` is not written yet. yield /  | no answer (words) | words: A `yield` in the body of `for:`, `each:` or `until:` is not written yet. | no answer (words) |
| F_yield_loop_c3 | record | refusal: A statement that is a bare word is not written yet. n / in Ticker\next / tool: ex | record | words: a statement of this form is not interpreted yet | record |
| G_array_int_book | 15 | 15 | ok | 15 | ok |
| G_array_int_c1 | 5 | 5 | ok | 5 | ok |
| G_array_int_c2 | 7 | 7 | ok | 7 | ok |
| G_array_int_c3 | 3 | 3 | ok | 3 | ok |
| H_path_read_book | 20 | refusal: A name that is not declared here is not written yet. S / in Probe\run / tool: exi | no answer (words) | words: a path whose Structure is not found is not interpreted yet | no answer (words) |
| H_path_read_c1 | 3 | refusal: a form that is not written, and the walk names no rule of it / in Probe\run / too | no answer (words) | 3 | ok |
| H_path_read_c2 | 5 | refusal: a form that is not written, and the walk names no rule of it / in Probe\run / too | no answer (words) | 5 | ok |
| H_path_read_c3 | 4 | 4 | ok | 4 | ok |
| I_group_assign_book | 78 | 78 | ok | 78 | ok |
| I_group_assign_c1 | 93 | refusal: A group assignment whose place TYPE cannot be read is not written yet. 9 / in Pro | no answer (words) | 93 | ok |
| I_group_assign_c2 | 53 | refusal: an operation whose operands only a conversion joins + / in Probe\run / tool: exit | no answer (words) | words: a call of what is not one method of the program is not interpreted yet | no answer (words) |
| I_group_assign_c3 | 93 | 93 | ok | 93 | ok |
| J_occurrence_book | 8 | 8 | ok | 8 | ok |
| J_occurrence_c1 | 4 | refusal: An occurrence `(i)name` of a name that no local declares is not written yet in a  | no answer (words) | 4 | ok |
| J_occurrence_c2 | 5 | refusal: no argument fills an input of the automatic TYPE and the call does not name it T  | no answer (words) | words: an input whose TYPE comes with its value is given none | no answer (words) |
| J_occurrence_c3 | record | refusal: An occurrence `(i)name` of a name that no local declares is not written yet in a  | record | words: an occurrence that the activation does not have is not interpreted yet | record |
| K_array_axes_book | 5 | 5 | ok | 5 | ok |
| K_array_axes_c1 | 5 | refusal: An Array of Structures is not written in this declaration form. xs / in Probe\run | no answer (words) | words: a place of this TYPE is not interpreted yet | no answer (words) |
| K_array_axes_c2 | 5 | refusal: An Array of Structures is not written in this declaration form. xs / in Probe\run | no answer (words) | words: a place of this TYPE is not interpreted yet | no answer (words) |
| K_array_axes_c3 | stop | refusal: An Array of Structures is not written in this declaration form. xs / in Probe\run | ok | words: a place of this TYPE is not interpreted yet | ok |
| L_method_unknown_book | 7 | 7 | ok | 7 | ok |
| L_method_unknown_c1 | 7 | 7 | ok | 7 | ok |
| L_method_unknown_c2 | record | 7 | record | 7 | record |
| L_method_unknown_c3 | stop | refusal: Steps taken from the result of a call (a field behind a returned value) are not w | ok | words: a method whose group describes no integer result is not interpreted yet | ok |
| M_link_book | 5 | refusal: an operation whose operands only a conversion joins \ / in Probe\run / tool: exit | no answer (words) | words: a call of what is not one method of the program is not interpreted yet | no answer (words) |
| M_link_c1 | refusal | refusal: The TYPE `lmx` (a link) in this operation is not written yet. 1 / in Probe\run /  | ok | words: arithmetic on a pointer is not interpreted yet | ok |
| M_link_c2 | 0 | refusal: The TYPE `lmx` (a link) in this operation is not written yet. x / in Probe\run /  | no answer (words) | 0 | ok |
| M_link_c3 | 1 | refusal: The TYPE `lmx` (a link) in this operation is not written yet. 2 / in Probe\run /  | no answer (words) | 1 | ok |
| M_link_s1 | 6 | 6 | ok | 6 | ok |
| M_link_s2 | 6 | refusal: The TYPE `lmx` (a link) in this operation is not written yet. 1 / in Probe\run /  | no answer (words) | words: arithmetic on a pointer is not interpreted yet | no answer (words) |
| M_link_s3 | 6 | refusal: an operation whose operands only a conversion joins + / in Probe\run / tool: exit | no answer (words) | words: a value that is no integer is not interpreted yet | no answer (words) |
