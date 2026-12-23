# The matrix of TYPEs among themselves: the page of the run (haiku, 23 December 2026)

The third matrix of the translator: the types char, uchar, short, uint, long, longlong, ulonglong and float in place of int, and pairs of different types in one operation, each cell by the operand columns V (locals), F (fields of the graph), L (literals, written as conversions with cast:), and ten hard cells (H). The expected value of every cell is computed by the C99 rules in gen_types.py before the run; the value of a cell is the int conversion of its result, printed by the program.

- Results: 400 lines of the run (the manifest has 400 rows).
- Verdicts: NA 27, OK 372, REFUSED-11 1.
- WRONG, NOVALUE, TCC, PREP: 0.

| cell | column | verdict | expected | rule and expected value | detail |
|---|---|---|---|---|---|
| hard01 | H | OK | 0 | 1. -1 < 1U  | 0 |
| hard02 | H | OK | 200 | 2. char + char past 127  | 200 |
| hard03 | H | OK | -2 | 3. uint - uint below 0 into a longlong  | -2 |
| hard04 | H | OK | 0 | 4. 1U << 31 << 1  | 0 |
| hard05 | H | OK | 2147483644 | 5. int / uint, negative left side  | 2147483644 |
| hard06 | H | OK | 44 | 6. (uchar) 200 + (uchar) 100 into a uchar  | 44 |
| hard07 | H | OK | -1294967296 | 7. 3000000000U into an int  | -1294967296 |
| hard08 | H | OK | 0 | 8. float against the double 0.1  | 0 |
| hard09 | H | OK | 0 | 9. c ? -1 : 1U compared with 0 (c = 1)  | 0 |
| hard10 | H | REFUSED-11 | 0 | 10. ulonglong past 2^53 into a double and back  | the conversion table has no route from the TYPE of the initial value to the declared TYPE d |
| pair_char_char_add_F | F | OK | 10 | the common TYPE of char and char is int; the value 10; the print converts it to int: 10 | 10 |
| pair_char_char_add_L | L | OK | 10 | the common TYPE of char and char is int; the value 10; the print converts it to int: 10 | 10 |
| pair_char_char_add_V | V | OK | 10 | the common TYPE of char and char is int; the value 10; the print converts it to int: 10 | 10 |
| pair_char_char_and_F | F | OK | 4 | the common TYPE of char and char is int; the value 4; the print converts it to int: 4 | 4 |
| pair_char_char_and_L | L | OK | 4 | the common TYPE of char and char is int; the value 4; the print converts it to int: 4 | 4 |
| pair_char_char_and_V | V | OK | 4 | the common TYPE of char and char is int; the value 4; the print converts it to int: 4 | 4 |
| pair_char_char_cond_F | F | OK | 6 | the conditional: the common TYPE of char and char is int; the value a in int; the print converts it to int: 6 | 6 |
| pair_char_char_cond_L | L | OK | 6 | the conditional: the common TYPE of char and char is int; the value a in int; the print converts it to int: 6 | 6 |
| pair_char_char_cond_V | V | OK | 6 | the conditional: the common TYPE of char and char is int; the value a in int; the print converts it to int: 6 | 6 |
| pair_char_char_div_F | F | OK | 1 | the common TYPE of char and char is int; the value 1; the print converts it to int: 1 | 1 |
| pair_char_char_div_L | L | OK | 1 | the common TYPE of char and char is int; the value 1; the print converts it to int: 1 | 1 |
| pair_char_char_div_V | V | OK | 1 | the common TYPE of char and char is int; the value 1; the print converts it to int: 1 | 1 |
| pair_char_char_eq_F | F | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| pair_char_char_eq_L | L | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| pair_char_char_eq_V | V | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| pair_char_char_lt_F | F | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| pair_char_char_lt_L | L | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| pair_char_char_lt_V | V | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| pair_char_char_mod_F | F | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| pair_char_char_mod_L | L | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| pair_char_char_mod_V | V | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| pair_char_char_mul_F | F | OK | 24 | the common TYPE of char and char is int; the value 24; the print converts it to int: 24 | 24 |
| pair_char_char_mul_L | L | OK | 24 | the common TYPE of char and char is int; the value 24; the print converts it to int: 24 | 24 |
| pair_char_char_mul_V | V | OK | 24 | the common TYPE of char and char is int; the value 24; the print converts it to int: 24 | 24 |
| pair_char_char_shl_F | F | OK | 96 | the common TYPE of char and char is int; the value 96; the print converts it to int: 96 | 96 |
| pair_char_char_shl_L | L | OK | 96 | the common TYPE of char and char is int; the value 96; the print converts it to int: 96 | 96 |
| pair_char_char_shl_V | V | OK | 96 | the common TYPE of char and char is int; the value 96; the print converts it to int: 96 | 96 |
| pair_char_char_sub_F | F | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| pair_char_char_sub_L | L | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| pair_char_char_sub_V | V | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| pair_float_double_add_F | F | OK | 10 | the common TYPE of float and double is double; the value 10.0; the print converts it to int: 10 | 10 |
| pair_float_double_add_L | L | OK | 10 | the common TYPE of float and double is double; the value 10.0; the print converts it to int: 10 | 10 |
| pair_float_double_add_V | V | OK | 10 | the common TYPE of float and double is double; the value 10.0; the print converts it to int: 10 | 10 |
| pair_float_double_and_F | F | NA |  |  | not allowed by the books in this column |
| pair_float_double_and_L | L | NA |  |  | not allowed by the books in this column |
| pair_float_double_and_V | V | NA |  |  | not allowed by the books in this column |
| pair_float_double_cond_F | F | OK | 6 | the conditional: the common TYPE of float and double is double; the value a in double; the print converts it to int: 6 | 6 |
| pair_float_double_cond_L | L | OK | 6 | the conditional: the common TYPE of float and double is double; the value a in double; the print converts it to int: 6 | 6 |
| pair_float_double_cond_V | V | OK | 6 | the conditional: the common TYPE of float and double is double; the value a in double; the print converts it to int: 6 | 6 |
| pair_float_double_div_F | F | OK | 1 | the common TYPE of float and double is double; the value 1.5; the print converts it to int: 1 | 1 |
| pair_float_double_div_L | L | OK | 1 | the common TYPE of float and double is double; the value 1.5; the print converts it to int: 1 | 1 |
| pair_float_double_div_V | V | OK | 1 | the common TYPE of float and double is double; the value 1.5; the print converts it to int: 1 | 1 |
| pair_float_double_eq_F | F | OK | 0 | the common TYPE of float and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_float_double_eq_L | L | OK | 0 | the common TYPE of float and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_float_double_eq_V | V | OK | 0 | the common TYPE of float and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_float_double_lt_F | F | OK | 0 | the common TYPE of float and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_float_double_lt_L | L | OK | 0 | the common TYPE of float and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_float_double_lt_V | V | OK | 0 | the common TYPE of float and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_float_double_mod_F | F | NA |  |  | not allowed by the books in this column |
| pair_float_double_mod_L | L | NA |  |  | not allowed by the books in this column |
| pair_float_double_mod_V | V | NA |  |  | not allowed by the books in this column |
| pair_float_double_mul_F | F | OK | 24 | the common TYPE of float and double is double; the value 24.0; the print converts it to int: 24 | 24 |
| pair_float_double_mul_L | L | OK | 24 | the common TYPE of float and double is double; the value 24.0; the print converts it to int: 24 | 24 |
| pair_float_double_mul_V | V | OK | 24 | the common TYPE of float and double is double; the value 24.0; the print converts it to int: 24 | 24 |
| pair_float_double_shl_F | F | NA |  |  | not allowed by the books in this column |
| pair_float_double_shl_L | L | NA |  |  | not allowed by the books in this column |
| pair_float_double_shl_V | V | NA |  |  | not allowed by the books in this column |
| pair_float_double_sub_F | F | OK | 2 | the common TYPE of float and double is double; the value 2.0; the print converts it to int: 2 | 2 |
| pair_float_double_sub_L | L | OK | 2 | the common TYPE of float and double is double; the value 2.0; the print converts it to int: 2 | 2 |
| pair_float_double_sub_V | V | OK | 2 | the common TYPE of float and double is double; the value 2.0; the print converts it to int: 2 | 2 |
| pair_int_double_add_F | F | OK | 10 | the common TYPE of int and double is double; the value 10.0; the print converts it to int: 10 | 10 |
| pair_int_double_add_L | L | OK | 10 | the common TYPE of int and double is double; the value 10.0; the print converts it to int: 10 | 10 |
| pair_int_double_add_V | V | OK | 10 | the common TYPE of int and double is double; the value 10.0; the print converts it to int: 10 | 10 |
| pair_int_double_and_F | F | NA |  |  | not allowed by the books in this column |
| pair_int_double_and_L | L | NA |  |  | not allowed by the books in this column |
| pair_int_double_and_V | V | NA |  |  | not allowed by the books in this column |
| pair_int_double_cond_F | F | OK | 6 | the conditional: the common TYPE of int and double is double; the value a in double; the print converts it to int: 6 | 6 |
| pair_int_double_cond_L | L | OK | 6 | the conditional: the common TYPE of int and double is double; the value a in double; the print converts it to int: 6 | 6 |
| pair_int_double_cond_V | V | OK | 6 | the conditional: the common TYPE of int and double is double; the value a in double; the print converts it to int: 6 | 6 |
| pair_int_double_div_F | F | OK | 1 | the common TYPE of int and double is double; the value 1.5; the print converts it to int: 1 | 1 |
| pair_int_double_div_L | L | OK | 1 | the common TYPE of int and double is double; the value 1.5; the print converts it to int: 1 | 1 |
| pair_int_double_div_V | V | OK | 1 | the common TYPE of int and double is double; the value 1.5; the print converts it to int: 1 | 1 |
| pair_int_double_eq_F | F | OK | 0 | the common TYPE of int and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_double_eq_L | L | OK | 0 | the common TYPE of int and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_double_eq_V | V | OK | 0 | the common TYPE of int and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_double_lt_F | F | OK | 0 | the common TYPE of int and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_double_lt_L | L | OK | 0 | the common TYPE of int and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_double_lt_V | V | OK | 0 | the common TYPE of int and double is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_double_mod_F | F | NA |  |  | not allowed by the books in this column |
| pair_int_double_mod_L | L | NA |  |  | not allowed by the books in this column |
| pair_int_double_mod_V | V | NA |  |  | not allowed by the books in this column |
| pair_int_double_mul_F | F | OK | 24 | the common TYPE of int and double is double; the value 24.0; the print converts it to int: 24 | 24 |
| pair_int_double_mul_L | L | OK | 24 | the common TYPE of int and double is double; the value 24.0; the print converts it to int: 24 | 24 |
| pair_int_double_mul_V | V | OK | 24 | the common TYPE of int and double is double; the value 24.0; the print converts it to int: 24 | 24 |
| pair_int_double_shl_F | F | NA |  |  | not allowed by the books in this column |
| pair_int_double_shl_L | L | NA |  |  | not allowed by the books in this column |
| pair_int_double_shl_V | V | NA |  |  | not allowed by the books in this column |
| pair_int_double_sub_F | F | OK | 2 | the common TYPE of int and double is double; the value 2.0; the print converts it to int: 2 | 2 |
| pair_int_double_sub_L | L | OK | 2 | the common TYPE of int and double is double; the value 2.0; the print converts it to int: 2 | 2 |
| pair_int_double_sub_V | V | OK | 2 | the common TYPE of int and double is double; the value 2.0; the print converts it to int: 2 | 2 |
| pair_int_uint_add_F | F | OK | 10 | the common TYPE of int and uint is uint; the value 10; the print converts it to int: 10 | 10 |
| pair_int_uint_add_L | L | OK | 10 | the common TYPE of int and uint is uint; the value 10; the print converts it to int: 10 | 10 |
| pair_int_uint_add_V | V | OK | 10 | the common TYPE of int and uint is uint; the value 10; the print converts it to int: 10 | 10 |
| pair_int_uint_and_F | F | OK | 4 | the common TYPE of int and uint is uint; the value 4; the print converts it to int: 4 | 4 |
| pair_int_uint_and_L | L | OK | 4 | the common TYPE of int and uint is uint; the value 4; the print converts it to int: 4 | 4 |
| pair_int_uint_and_V | V | OK | 4 | the common TYPE of int and uint is uint; the value 4; the print converts it to int: 4 | 4 |
| pair_int_uint_cond_F | F | OK | 6 | the conditional: the common TYPE of int and uint is uint; the value a in uint; the print converts it to int: 6 | 6 |
| pair_int_uint_cond_L | L | OK | 6 | the conditional: the common TYPE of int and uint is uint; the value a in uint; the print converts it to int: 6 | 6 |
| pair_int_uint_cond_V | V | OK | 6 | the conditional: the common TYPE of int and uint is uint; the value a in uint; the print converts it to int: 6 | 6 |
| pair_int_uint_div_F | F | OK | 1 | the common TYPE of int and uint is uint; the value 1; the print converts it to int: 1 | 1 |
| pair_int_uint_div_L | L | OK | 1 | the common TYPE of int and uint is uint; the value 1; the print converts it to int: 1 | 1 |
| pair_int_uint_div_V | V | OK | 1 | the common TYPE of int and uint is uint; the value 1; the print converts it to int: 1 | 1 |
| pair_int_uint_eq_F | F | OK | 0 | the common TYPE of int and uint is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_uint_eq_L | L | OK | 0 | the common TYPE of int and uint is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_uint_eq_V | V | OK | 0 | the common TYPE of int and uint is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_uint_lt_F | F | OK | 0 | the common TYPE of int and uint is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_uint_lt_L | L | OK | 0 | the common TYPE of int and uint is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_uint_lt_V | V | OK | 0 | the common TYPE of int and uint is int; the value 0; the print converts it to int: 0 | 0 |
| pair_int_uint_mod_F | F | OK | 2 | the common TYPE of int and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| pair_int_uint_mod_L | L | OK | 2 | the common TYPE of int and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| pair_int_uint_mod_V | V | OK | 2 | the common TYPE of int and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| pair_int_uint_mul_F | F | OK | 24 | the common TYPE of int and uint is uint; the value 24; the print converts it to int: 24 | 24 |
| pair_int_uint_mul_L | L | OK | 24 | the common TYPE of int and uint is uint; the value 24; the print converts it to int: 24 | 24 |
| pair_int_uint_mul_V | V | OK | 24 | the common TYPE of int and uint is uint; the value 24; the print converts it to int: 24 | 24 |
| pair_int_uint_shl_F | F | OK | 96 | the common TYPE of int and uint is int; the value 96; the print converts it to int: 96 | 96 |
| pair_int_uint_shl_L | L | OK | 96 | the common TYPE of int and uint is int; the value 96; the print converts it to int: 96 | 96 |
| pair_int_uint_shl_V | V | OK | 96 | the common TYPE of int and uint is int; the value 96; the print converts it to int: 96 | 96 |
| pair_int_uint_sub_F | F | OK | 2 | the common TYPE of int and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| pair_int_uint_sub_L | L | OK | 2 | the common TYPE of int and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| pair_int_uint_sub_V | V | OK | 2 | the common TYPE of int and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| pair_uint_longlong_add_F | F | OK | 10 | the common TYPE of uint and longlong is longlong; the value 10; the print converts it to int: 10 | 10 |
| pair_uint_longlong_add_L | L | OK | 10 | the common TYPE of uint and longlong is longlong; the value 10; the print converts it to int: 10 | 10 |
| pair_uint_longlong_add_V | V | OK | 10 | the common TYPE of uint and longlong is longlong; the value 10; the print converts it to int: 10 | 10 |
| pair_uint_longlong_and_F | F | OK | 4 | the common TYPE of uint and longlong is longlong; the value 4; the print converts it to int: 4 | 4 |
| pair_uint_longlong_and_L | L | OK | 4 | the common TYPE of uint and longlong is longlong; the value 4; the print converts it to int: 4 | 4 |
| pair_uint_longlong_and_V | V | OK | 4 | the common TYPE of uint and longlong is longlong; the value 4; the print converts it to int: 4 | 4 |
| pair_uint_longlong_cond_F | F | OK | 6 | the conditional: the common TYPE of uint and longlong is longlong; the value a in longlong; the print converts it to int: 6 | 6 |
| pair_uint_longlong_cond_L | L | OK | 6 | the conditional: the common TYPE of uint and longlong is longlong; the value a in longlong; the print converts it to int: 6 | 6 |
| pair_uint_longlong_cond_V | V | OK | 6 | the conditional: the common TYPE of uint and longlong is longlong; the value a in longlong; the print converts it to int: 6 | 6 |
| pair_uint_longlong_div_F | F | OK | 1 | the common TYPE of uint and longlong is longlong; the value 1; the print converts it to int: 1 | 1 |
| pair_uint_longlong_div_L | L | OK | 1 | the common TYPE of uint and longlong is longlong; the value 1; the print converts it to int: 1 | 1 |
| pair_uint_longlong_div_V | V | OK | 1 | the common TYPE of uint and longlong is longlong; the value 1; the print converts it to int: 1 | 1 |
| pair_uint_longlong_eq_F | F | OK | 0 | the common TYPE of uint and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| pair_uint_longlong_eq_L | L | OK | 0 | the common TYPE of uint and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| pair_uint_longlong_eq_V | V | OK | 0 | the common TYPE of uint and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| pair_uint_longlong_lt_F | F | OK | 0 | the common TYPE of uint and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| pair_uint_longlong_lt_L | L | OK | 0 | the common TYPE of uint and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| pair_uint_longlong_lt_V | V | OK | 0 | the common TYPE of uint and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| pair_uint_longlong_mod_F | F | OK | 2 | the common TYPE of uint and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| pair_uint_longlong_mod_L | L | OK | 2 | the common TYPE of uint and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| pair_uint_longlong_mod_V | V | OK | 2 | the common TYPE of uint and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| pair_uint_longlong_mul_F | F | OK | 24 | the common TYPE of uint and longlong is longlong; the value 24; the print converts it to int: 24 | 24 |
| pair_uint_longlong_mul_L | L | OK | 24 | the common TYPE of uint and longlong is longlong; the value 24; the print converts it to int: 24 | 24 |
| pair_uint_longlong_mul_V | V | OK | 24 | the common TYPE of uint and longlong is longlong; the value 24; the print converts it to int: 24 | 24 |
| pair_uint_longlong_shl_F | F | OK | 96 | the common TYPE of uint and longlong is uint; the value 96; the print converts it to int: 96 | 96 |
| pair_uint_longlong_shl_L | L | OK | 96 | the common TYPE of uint and longlong is uint; the value 96; the print converts it to int: 96 | 96 |
| pair_uint_longlong_shl_V | V | OK | 96 | the common TYPE of uint and longlong is uint; the value 96; the print converts it to int: 96 | 96 |
| pair_uint_longlong_sub_F | F | OK | 2 | the common TYPE of uint and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| pair_uint_longlong_sub_L | L | OK | 2 | the common TYPE of uint and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| pair_uint_longlong_sub_V | V | OK | 2 | the common TYPE of uint and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_char_add_F | F | OK | 10 | the common TYPE of char and char is int; the value 10; the print converts it to int: 10 | 10 |
| type_char_add_L | L | OK | 10 | the common TYPE of char and char is int; the value 10; the print converts it to int: 10 | 10 |
| type_char_add_V | V | OK | 10 | the common TYPE of char and char is int; the value 10; the print converts it to int: 10 | 10 |
| type_char_and_F | F | OK | 4 | the common TYPE of char and char is int; the value 4; the print converts it to int: 4 | 4 |
| type_char_and_L | L | OK | 4 | the common TYPE of char and char is int; the value 4; the print converts it to int: 4 | 4 |
| type_char_and_V | V | OK | 4 | the common TYPE of char and char is int; the value 4; the print converts it to int: 4 | 4 |
| type_char_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE char: the value a = 6; the print converts it to int: 6 | 6 |
| type_char_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE char: the value a = 6; the print converts it to int: 6 | 6 |
| type_char_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE char: the value a = 6; the print converts it to int: 6 | 6 |
| type_char_div_F | F | OK | 1 | the common TYPE of char and char is int; the value 1; the print converts it to int: 1 | 1 |
| type_char_div_L | L | OK | 1 | the common TYPE of char and char is int; the value 1; the print converts it to int: 1 | 1 |
| type_char_div_V | V | OK | 1 | the common TYPE of char and char is int; the value 1; the print converts it to int: 1 | 1 |
| type_char_eq_F | F | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| type_char_eq_L | L | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| type_char_eq_V | V | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| type_char_lt_F | F | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| type_char_lt_L | L | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| type_char_lt_V | V | OK | 0 | the common TYPE of char and char is int; the value 0; the print converts it to int: 0 | 0 |
| type_char_mod_F | F | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| type_char_mod_L | L | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| type_char_mod_V | V | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| type_char_mul_F | F | OK | 24 | the common TYPE of char and char is int; the value 24; the print converts it to int: 24 | 24 |
| type_char_mul_L | L | OK | 24 | the common TYPE of char and char is int; the value 24; the print converts it to int: 24 | 24 |
| type_char_mul_V | V | OK | 24 | the common TYPE of char and char is int; the value 24; the print converts it to int: 24 | 24 |
| type_char_shl_F | F | OK | 96 | the common TYPE of char and char is int; the value 96; the print converts it to int: 96 | 96 |
| type_char_shl_L | L | OK | 96 | the common TYPE of char and char is int; the value 96; the print converts it to int: 96 | 96 |
| type_char_shl_V | V | OK | 96 | the common TYPE of char and char is int; the value 96; the print converts it to int: 96 | 96 |
| type_char_sub_F | F | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| type_char_sub_L | L | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| type_char_sub_V | V | OK | 2 | the common TYPE of char and char is int; the value 2; the print converts it to int: 2 | 2 |
| type_float_add_F | F | OK | 10 | the common TYPE of float and float is float; the value 10.0; the print converts it to int: 10 | 10 |
| type_float_add_L | L | OK | 10 | the common TYPE of float and float is float; the value 10.0; the print converts it to int: 10 | 10 |
| type_float_add_V | V | OK | 10 | the common TYPE of float and float is float; the value 10.0; the print converts it to int: 10 | 10 |
| type_float_and_F | F | NA |  |  | not allowed by the books in this column |
| type_float_and_L | L | NA |  |  | not allowed by the books in this column |
| type_float_and_V | V | NA |  |  | not allowed by the books in this column |
| type_float_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE float: the value a = 6.0; the print converts it to int: 6 | 6 |
| type_float_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE float: the value a = 6.0; the print converts it to int: 6 | 6 |
| type_float_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE float: the value a = 6.0; the print converts it to int: 6 | 6 |
| type_float_div_F | F | OK | 1 | the common TYPE of float and float is float; the value 1.5; the print converts it to int: 1 | 1 |
| type_float_div_L | L | OK | 1 | the common TYPE of float and float is float; the value 1.5; the print converts it to int: 1 | 1 |
| type_float_div_V | V | OK | 1 | the common TYPE of float and float is float; the value 1.5; the print converts it to int: 1 | 1 |
| type_float_eq_F | F | OK | 0 | the common TYPE of float and float is int; the value 0; the print converts it to int: 0 | 0 |
| type_float_eq_L | L | OK | 0 | the common TYPE of float and float is int; the value 0; the print converts it to int: 0 | 0 |
| type_float_eq_V | V | OK | 0 | the common TYPE of float and float is int; the value 0; the print converts it to int: 0 | 0 |
| type_float_lt_F | F | OK | 0 | the common TYPE of float and float is int; the value 0; the print converts it to int: 0 | 0 |
| type_float_lt_L | L | OK | 0 | the common TYPE of float and float is int; the value 0; the print converts it to int: 0 | 0 |
| type_float_lt_V | V | OK | 0 | the common TYPE of float and float is int; the value 0; the print converts it to int: 0 | 0 |
| type_float_mod_F | F | NA |  |  | not allowed by the books in this column |
| type_float_mod_L | L | NA |  |  | not allowed by the books in this column |
| type_float_mod_V | V | NA |  |  | not allowed by the books in this column |
| type_float_mul_F | F | OK | 24 | the common TYPE of float and float is float; the value 24.0; the print converts it to int: 24 | 24 |
| type_float_mul_L | L | OK | 24 | the common TYPE of float and float is float; the value 24.0; the print converts it to int: 24 | 24 |
| type_float_mul_V | V | OK | 24 | the common TYPE of float and float is float; the value 24.0; the print converts it to int: 24 | 24 |
| type_float_shl_F | F | NA |  |  | not allowed by the books in this column |
| type_float_shl_L | L | NA |  |  | not allowed by the books in this column |
| type_float_shl_V | V | NA |  |  | not allowed by the books in this column |
| type_float_sub_F | F | OK | 2 | the common TYPE of float and float is float; the value 2.0; the print converts it to int: 2 | 2 |
| type_float_sub_L | L | OK | 2 | the common TYPE of float and float is float; the value 2.0; the print converts it to int: 2 | 2 |
| type_float_sub_V | V | OK | 2 | the common TYPE of float and float is float; the value 2.0; the print converts it to int: 2 | 2 |
| type_long_add_F | F | OK | 10 | the common TYPE of long and long is long; the value 10; the print converts it to int: 10 | 10 |
| type_long_add_L | L | OK | 10 | the common TYPE of long and long is long; the value 10; the print converts it to int: 10 | 10 |
| type_long_add_V | V | OK | 10 | the common TYPE of long and long is long; the value 10; the print converts it to int: 10 | 10 |
| type_long_and_F | F | OK | 4 | the common TYPE of long and long is long; the value 4; the print converts it to int: 4 | 4 |
| type_long_and_L | L | OK | 4 | the common TYPE of long and long is long; the value 4; the print converts it to int: 4 | 4 |
| type_long_and_V | V | OK | 4 | the common TYPE of long and long is long; the value 4; the print converts it to int: 4 | 4 |
| type_long_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE long: the value a = 6; the print converts it to int: 6 | 6 |
| type_long_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE long: the value a = 6; the print converts it to int: 6 | 6 |
| type_long_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE long: the value a = 6; the print converts it to int: 6 | 6 |
| type_long_div_F | F | OK | 1 | the common TYPE of long and long is long; the value 1; the print converts it to int: 1 | 1 |
| type_long_div_L | L | OK | 1 | the common TYPE of long and long is long; the value 1; the print converts it to int: 1 | 1 |
| type_long_div_V | V | OK | 1 | the common TYPE of long and long is long; the value 1; the print converts it to int: 1 | 1 |
| type_long_eq_F | F | OK | 0 | the common TYPE of long and long is int; the value 0; the print converts it to int: 0 | 0 |
| type_long_eq_L | L | OK | 0 | the common TYPE of long and long is int; the value 0; the print converts it to int: 0 | 0 |
| type_long_eq_V | V | OK | 0 | the common TYPE of long and long is int; the value 0; the print converts it to int: 0 | 0 |
| type_long_lt_F | F | OK | 0 | the common TYPE of long and long is int; the value 0; the print converts it to int: 0 | 0 |
| type_long_lt_L | L | OK | 0 | the common TYPE of long and long is int; the value 0; the print converts it to int: 0 | 0 |
| type_long_lt_V | V | OK | 0 | the common TYPE of long and long is int; the value 0; the print converts it to int: 0 | 0 |
| type_long_mod_F | F | OK | 2 | the common TYPE of long and long is long; the value 2; the print converts it to int: 2 | 2 |
| type_long_mod_L | L | OK | 2 | the common TYPE of long and long is long; the value 2; the print converts it to int: 2 | 2 |
| type_long_mod_V | V | OK | 2 | the common TYPE of long and long is long; the value 2; the print converts it to int: 2 | 2 |
| type_long_mul_F | F | OK | 24 | the common TYPE of long and long is long; the value 24; the print converts it to int: 24 | 24 |
| type_long_mul_L | L | OK | 24 | the common TYPE of long and long is long; the value 24; the print converts it to int: 24 | 24 |
| type_long_mul_V | V | OK | 24 | the common TYPE of long and long is long; the value 24; the print converts it to int: 24 | 24 |
| type_long_shl_F | F | OK | 96 | the common TYPE of long and long is long; the value 96; the print converts it to int: 96 | 96 |
| type_long_shl_L | L | OK | 96 | the common TYPE of long and long is long; the value 96; the print converts it to int: 96 | 96 |
| type_long_shl_V | V | OK | 96 | the common TYPE of long and long is long; the value 96; the print converts it to int: 96 | 96 |
| type_long_sub_F | F | OK | 2 | the common TYPE of long and long is long; the value 2; the print converts it to int: 2 | 2 |
| type_long_sub_L | L | OK | 2 | the common TYPE of long and long is long; the value 2; the print converts it to int: 2 | 2 |
| type_long_sub_V | V | OK | 2 | the common TYPE of long and long is long; the value 2; the print converts it to int: 2 | 2 |
| type_longlong_add_F | F | OK | 10 | the common TYPE of longlong and longlong is longlong; the value 10; the print converts it to int: 10 | 10 |
| type_longlong_add_L | L | OK | 10 | the common TYPE of longlong and longlong is longlong; the value 10; the print converts it to int: 10 | 10 |
| type_longlong_add_V | V | OK | 10 | the common TYPE of longlong and longlong is longlong; the value 10; the print converts it to int: 10 | 10 |
| type_longlong_and_F | F | OK | 4 | the common TYPE of longlong and longlong is longlong; the value 4; the print converts it to int: 4 | 4 |
| type_longlong_and_L | L | OK | 4 | the common TYPE of longlong and longlong is longlong; the value 4; the print converts it to int: 4 | 4 |
| type_longlong_and_V | V | OK | 4 | the common TYPE of longlong and longlong is longlong; the value 4; the print converts it to int: 4 | 4 |
| type_longlong_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE longlong: the value a = 6; the print converts it to int: 6 | 6 |
| type_longlong_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE longlong: the value a = 6; the print converts it to int: 6 | 6 |
| type_longlong_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE longlong: the value a = 6; the print converts it to int: 6 | 6 |
| type_longlong_div_F | F | OK | 1 | the common TYPE of longlong and longlong is longlong; the value 1; the print converts it to int: 1 | 1 |
| type_longlong_div_L | L | OK | 1 | the common TYPE of longlong and longlong is longlong; the value 1; the print converts it to int: 1 | 1 |
| type_longlong_div_V | V | OK | 1 | the common TYPE of longlong and longlong is longlong; the value 1; the print converts it to int: 1 | 1 |
| type_longlong_eq_F | F | OK | 0 | the common TYPE of longlong and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| type_longlong_eq_L | L | OK | 0 | the common TYPE of longlong and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| type_longlong_eq_V | V | OK | 0 | the common TYPE of longlong and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| type_longlong_lt_F | F | OK | 0 | the common TYPE of longlong and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| type_longlong_lt_L | L | OK | 0 | the common TYPE of longlong and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| type_longlong_lt_V | V | OK | 0 | the common TYPE of longlong and longlong is int; the value 0; the print converts it to int: 0 | 0 |
| type_longlong_mod_F | F | OK | 2 | the common TYPE of longlong and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_longlong_mod_L | L | OK | 2 | the common TYPE of longlong and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_longlong_mod_V | V | OK | 2 | the common TYPE of longlong and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_longlong_mul_F | F | OK | 24 | the common TYPE of longlong and longlong is longlong; the value 24; the print converts it to int: 24 | 24 |
| type_longlong_mul_L | L | OK | 24 | the common TYPE of longlong and longlong is longlong; the value 24; the print converts it to int: 24 | 24 |
| type_longlong_mul_V | V | OK | 24 | the common TYPE of longlong and longlong is longlong; the value 24; the print converts it to int: 24 | 24 |
| type_longlong_shl_F | F | OK | 96 | the common TYPE of longlong and longlong is longlong; the value 96; the print converts it to int: 96 | 96 |
| type_longlong_shl_L | L | OK | 96 | the common TYPE of longlong and longlong is longlong; the value 96; the print converts it to int: 96 | 96 |
| type_longlong_shl_V | V | OK | 96 | the common TYPE of longlong and longlong is longlong; the value 96; the print converts it to int: 96 | 96 |
| type_longlong_sub_F | F | OK | 2 | the common TYPE of longlong and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_longlong_sub_L | L | OK | 2 | the common TYPE of longlong and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_longlong_sub_V | V | OK | 2 | the common TYPE of longlong and longlong is longlong; the value 2; the print converts it to int: 2 | 2 |
| type_short_add_F | F | OK | 10 | the common TYPE of short and short is int; the value 10; the print converts it to int: 10 | 10 |
| type_short_add_L | L | OK | 10 | the common TYPE of short and short is int; the value 10; the print converts it to int: 10 | 10 |
| type_short_add_V | V | OK | 10 | the common TYPE of short and short is int; the value 10; the print converts it to int: 10 | 10 |
| type_short_and_F | F | OK | 4 | the common TYPE of short and short is int; the value 4; the print converts it to int: 4 | 4 |
| type_short_and_L | L | OK | 4 | the common TYPE of short and short is int; the value 4; the print converts it to int: 4 | 4 |
| type_short_and_V | V | OK | 4 | the common TYPE of short and short is int; the value 4; the print converts it to int: 4 | 4 |
| type_short_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE short: the value a = 6; the print converts it to int: 6 | 6 |
| type_short_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE short: the value a = 6; the print converts it to int: 6 | 6 |
| type_short_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE short: the value a = 6; the print converts it to int: 6 | 6 |
| type_short_div_F | F | OK | 1 | the common TYPE of short and short is int; the value 1; the print converts it to int: 1 | 1 |
| type_short_div_L | L | OK | 1 | the common TYPE of short and short is int; the value 1; the print converts it to int: 1 | 1 |
| type_short_div_V | V | OK | 1 | the common TYPE of short and short is int; the value 1; the print converts it to int: 1 | 1 |
| type_short_eq_F | F | OK | 0 | the common TYPE of short and short is int; the value 0; the print converts it to int: 0 | 0 |
| type_short_eq_L | L | OK | 0 | the common TYPE of short and short is int; the value 0; the print converts it to int: 0 | 0 |
| type_short_eq_V | V | OK | 0 | the common TYPE of short and short is int; the value 0; the print converts it to int: 0 | 0 |
| type_short_lt_F | F | OK | 0 | the common TYPE of short and short is int; the value 0; the print converts it to int: 0 | 0 |
| type_short_lt_L | L | OK | 0 | the common TYPE of short and short is int; the value 0; the print converts it to int: 0 | 0 |
| type_short_lt_V | V | OK | 0 | the common TYPE of short and short is int; the value 0; the print converts it to int: 0 | 0 |
| type_short_mod_F | F | OK | 2 | the common TYPE of short and short is int; the value 2; the print converts it to int: 2 | 2 |
| type_short_mod_L | L | OK | 2 | the common TYPE of short and short is int; the value 2; the print converts it to int: 2 | 2 |
| type_short_mod_V | V | OK | 2 | the common TYPE of short and short is int; the value 2; the print converts it to int: 2 | 2 |
| type_short_mul_F | F | OK | 24 | the common TYPE of short and short is int; the value 24; the print converts it to int: 24 | 24 |
| type_short_mul_L | L | OK | 24 | the common TYPE of short and short is int; the value 24; the print converts it to int: 24 | 24 |
| type_short_mul_V | V | OK | 24 | the common TYPE of short and short is int; the value 24; the print converts it to int: 24 | 24 |
| type_short_shl_F | F | OK | 96 | the common TYPE of short and short is int; the value 96; the print converts it to int: 96 | 96 |
| type_short_shl_L | L | OK | 96 | the common TYPE of short and short is int; the value 96; the print converts it to int: 96 | 96 |
| type_short_shl_V | V | OK | 96 | the common TYPE of short and short is int; the value 96; the print converts it to int: 96 | 96 |
| type_short_sub_F | F | OK | 2 | the common TYPE of short and short is int; the value 2; the print converts it to int: 2 | 2 |
| type_short_sub_L | L | OK | 2 | the common TYPE of short and short is int; the value 2; the print converts it to int: 2 | 2 |
| type_short_sub_V | V | OK | 2 | the common TYPE of short and short is int; the value 2; the print converts it to int: 2 | 2 |
| type_uchar_add_F | F | OK | 10 | the common TYPE of uchar and uchar is int; the value 10; the print converts it to int: 10 | 10 |
| type_uchar_add_L | L | OK | 10 | the common TYPE of uchar and uchar is int; the value 10; the print converts it to int: 10 | 10 |
| type_uchar_add_V | V | OK | 10 | the common TYPE of uchar and uchar is int; the value 10; the print converts it to int: 10 | 10 |
| type_uchar_and_F | F | OK | 4 | the common TYPE of uchar and uchar is int; the value 4; the print converts it to int: 4 | 4 |
| type_uchar_and_L | L | OK | 4 | the common TYPE of uchar and uchar is int; the value 4; the print converts it to int: 4 | 4 |
| type_uchar_and_V | V | OK | 4 | the common TYPE of uchar and uchar is int; the value 4; the print converts it to int: 4 | 4 |
| type_uchar_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE uchar: the value a = 6; the print converts it to int: 6 | 6 |
| type_uchar_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE uchar: the value a = 6; the print converts it to int: 6 | 6 |
| type_uchar_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE uchar: the value a = 6; the print converts it to int: 6 | 6 |
| type_uchar_div_F | F | OK | 1 | the common TYPE of uchar and uchar is int; the value 1; the print converts it to int: 1 | 1 |
| type_uchar_div_L | L | OK | 1 | the common TYPE of uchar and uchar is int; the value 1; the print converts it to int: 1 | 1 |
| type_uchar_div_V | V | OK | 1 | the common TYPE of uchar and uchar is int; the value 1; the print converts it to int: 1 | 1 |
| type_uchar_eq_F | F | OK | 0 | the common TYPE of uchar and uchar is int; the value 0; the print converts it to int: 0 | 0 |
| type_uchar_eq_L | L | OK | 0 | the common TYPE of uchar and uchar is int; the value 0; the print converts it to int: 0 | 0 |
| type_uchar_eq_V | V | OK | 0 | the common TYPE of uchar and uchar is int; the value 0; the print converts it to int: 0 | 0 |
| type_uchar_lt_F | F | OK | 0 | the common TYPE of uchar and uchar is int; the value 0; the print converts it to int: 0 | 0 |
| type_uchar_lt_L | L | OK | 0 | the common TYPE of uchar and uchar is int; the value 0; the print converts it to int: 0 | 0 |
| type_uchar_lt_V | V | OK | 0 | the common TYPE of uchar and uchar is int; the value 0; the print converts it to int: 0 | 0 |
| type_uchar_mod_F | F | OK | 2 | the common TYPE of uchar and uchar is int; the value 2; the print converts it to int: 2 | 2 |
| type_uchar_mod_L | L | OK | 2 | the common TYPE of uchar and uchar is int; the value 2; the print converts it to int: 2 | 2 |
| type_uchar_mod_V | V | OK | 2 | the common TYPE of uchar and uchar is int; the value 2; the print converts it to int: 2 | 2 |
| type_uchar_mul_F | F | OK | 24 | the common TYPE of uchar and uchar is int; the value 24; the print converts it to int: 24 | 24 |
| type_uchar_mul_L | L | OK | 24 | the common TYPE of uchar and uchar is int; the value 24; the print converts it to int: 24 | 24 |
| type_uchar_mul_V | V | OK | 24 | the common TYPE of uchar and uchar is int; the value 24; the print converts it to int: 24 | 24 |
| type_uchar_shl_F | F | OK | 96 | the common TYPE of uchar and uchar is int; the value 96; the print converts it to int: 96 | 96 |
| type_uchar_shl_L | L | OK | 96 | the common TYPE of uchar and uchar is int; the value 96; the print converts it to int: 96 | 96 |
| type_uchar_shl_V | V | OK | 96 | the common TYPE of uchar and uchar is int; the value 96; the print converts it to int: 96 | 96 |
| type_uchar_sub_F | F | OK | 2 | the common TYPE of uchar and uchar is int; the value 2; the print converts it to int: 2 | 2 |
| type_uchar_sub_L | L | OK | 2 | the common TYPE of uchar and uchar is int; the value 2; the print converts it to int: 2 | 2 |
| type_uchar_sub_V | V | OK | 2 | the common TYPE of uchar and uchar is int; the value 2; the print converts it to int: 2 | 2 |
| type_uint_add_F | F | OK | 10 | the common TYPE of uint and uint is uint; the value 10; the print converts it to int: 10 | 10 |
| type_uint_add_L | L | OK | 10 | the common TYPE of uint and uint is uint; the value 10; the print converts it to int: 10 | 10 |
| type_uint_add_V | V | OK | 10 | the common TYPE of uint and uint is uint; the value 10; the print converts it to int: 10 | 10 |
| type_uint_and_F | F | OK | 4 | the common TYPE of uint and uint is uint; the value 4; the print converts it to int: 4 | 4 |
| type_uint_and_L | L | OK | 4 | the common TYPE of uint and uint is uint; the value 4; the print converts it to int: 4 | 4 |
| type_uint_and_V | V | OK | 4 | the common TYPE of uint and uint is uint; the value 4; the print converts it to int: 4 | 4 |
| type_uint_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE uint: the value a = 6; the print converts it to int: 6 | 6 |
| type_uint_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE uint: the value a = 6; the print converts it to int: 6 | 6 |
| type_uint_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE uint: the value a = 6; the print converts it to int: 6 | 6 |
| type_uint_div_F | F | OK | 1 | the common TYPE of uint and uint is uint; the value 1; the print converts it to int: 1 | 1 |
| type_uint_div_L | L | OK | 1 | the common TYPE of uint and uint is uint; the value 1; the print converts it to int: 1 | 1 |
| type_uint_div_V | V | OK | 1 | the common TYPE of uint and uint is uint; the value 1; the print converts it to int: 1 | 1 |
| type_uint_eq_F | F | OK | 0 | the common TYPE of uint and uint is int; the value 0; the print converts it to int: 0 | 0 |
| type_uint_eq_L | L | OK | 0 | the common TYPE of uint and uint is int; the value 0; the print converts it to int: 0 | 0 |
| type_uint_eq_V | V | OK | 0 | the common TYPE of uint and uint is int; the value 0; the print converts it to int: 0 | 0 |
| type_uint_lt_F | F | OK | 0 | the common TYPE of uint and uint is int; the value 0; the print converts it to int: 0 | 0 |
| type_uint_lt_L | L | OK | 0 | the common TYPE of uint and uint is int; the value 0; the print converts it to int: 0 | 0 |
| type_uint_lt_V | V | OK | 0 | the common TYPE of uint and uint is int; the value 0; the print converts it to int: 0 | 0 |
| type_uint_mod_F | F | OK | 2 | the common TYPE of uint and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| type_uint_mod_L | L | OK | 2 | the common TYPE of uint and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| type_uint_mod_V | V | OK | 2 | the common TYPE of uint and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| type_uint_mul_F | F | OK | 24 | the common TYPE of uint and uint is uint; the value 24; the print converts it to int: 24 | 24 |
| type_uint_mul_L | L | OK | 24 | the common TYPE of uint and uint is uint; the value 24; the print converts it to int: 24 | 24 |
| type_uint_mul_V | V | OK | 24 | the common TYPE of uint and uint is uint; the value 24; the print converts it to int: 24 | 24 |
| type_uint_shl_F | F | OK | 96 | the common TYPE of uint and uint is uint; the value 96; the print converts it to int: 96 | 96 |
| type_uint_shl_L | L | OK | 96 | the common TYPE of uint and uint is uint; the value 96; the print converts it to int: 96 | 96 |
| type_uint_shl_V | V | OK | 96 | the common TYPE of uint and uint is uint; the value 96; the print converts it to int: 96 | 96 |
| type_uint_sub_F | F | OK | 2 | the common TYPE of uint and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| type_uint_sub_L | L | OK | 2 | the common TYPE of uint and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| type_uint_sub_V | V | OK | 2 | the common TYPE of uint and uint is uint; the value 2; the print converts it to int: 2 | 2 |
| type_ulonglong_add_F | F | OK | 10 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 10; the print converts it to int: 10 | 10 |
| type_ulonglong_add_L | L | OK | 10 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 10; the print converts it to int: 10 | 10 |
| type_ulonglong_add_V | V | OK | 10 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 10; the print converts it to int: 10 | 10 |
| type_ulonglong_and_F | F | OK | 4 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 4; the print converts it to int: 4 | 4 |
| type_ulonglong_and_L | L | OK | 4 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 4; the print converts it to int: 4 | 4 |
| type_ulonglong_and_V | V | OK | 4 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 4; the print converts it to int: 4 | 4 |
| type_ulonglong_cond_F | F | OK | 6 | the conditional (a) ? a : b with both TYPE ulonglong: the value a = 6; the print converts it to int: 6 | 6 |
| type_ulonglong_cond_L | L | OK | 6 | the conditional (a) ? a : b with both TYPE ulonglong: the value a = 6; the print converts it to int: 6 | 6 |
| type_ulonglong_cond_V | V | OK | 6 | the conditional (a) ? a : b with both TYPE ulonglong: the value a = 6; the print converts it to int: 6 | 6 |
| type_ulonglong_div_F | F | OK | 1 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 1; the print converts it to int: 1 | 1 |
| type_ulonglong_div_L | L | OK | 1 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 1; the print converts it to int: 1 | 1 |
| type_ulonglong_div_V | V | OK | 1 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 1; the print converts it to int: 1 | 1 |
| type_ulonglong_eq_F | F | OK | 0 | the common TYPE of ulonglong and ulonglong is int; the value 0; the print converts it to int: 0 | 0 |
| type_ulonglong_eq_L | L | OK | 0 | the common TYPE of ulonglong and ulonglong is int; the value 0; the print converts it to int: 0 | 0 |
| type_ulonglong_eq_V | V | OK | 0 | the common TYPE of ulonglong and ulonglong is int; the value 0; the print converts it to int: 0 | 0 |
| type_ulonglong_lt_F | F | OK | 0 | the common TYPE of ulonglong and ulonglong is int; the value 0; the print converts it to int: 0 | 0 |
| type_ulonglong_lt_L | L | OK | 0 | the common TYPE of ulonglong and ulonglong is int; the value 0; the print converts it to int: 0 | 0 |
| type_ulonglong_lt_V | V | OK | 0 | the common TYPE of ulonglong and ulonglong is int; the value 0; the print converts it to int: 0 | 0 |
| type_ulonglong_mod_F | F | OK | 2 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 2; the print converts it to int: 2 | 2 |
| type_ulonglong_mod_L | L | OK | 2 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 2; the print converts it to int: 2 | 2 |
| type_ulonglong_mod_V | V | OK | 2 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 2; the print converts it to int: 2 | 2 |
| type_ulonglong_mul_F | F | OK | 24 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 24; the print converts it to int: 24 | 24 |
| type_ulonglong_mul_L | L | OK | 24 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 24; the print converts it to int: 24 | 24 |
| type_ulonglong_mul_V | V | OK | 24 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 24; the print converts it to int: 24 | 24 |
| type_ulonglong_shl_F | F | OK | 96 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 96; the print converts it to int: 96 | 96 |
| type_ulonglong_shl_L | L | OK | 96 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 96; the print converts it to int: 96 | 96 |
| type_ulonglong_shl_V | V | OK | 96 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 96; the print converts it to int: 96 | 96 |
| type_ulonglong_sub_F | F | OK | 2 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 2; the print converts it to int: 2 | 2 |
| type_ulonglong_sub_L | L | OK | 2 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 2; the print converts it to int: 2 | 2 |
| type_ulonglong_sub_V | V | OK | 2 | the common TYPE of ulonglong and ulonglong is ulonglong; the value 2; the print converts it to int: 2 | 2 |
