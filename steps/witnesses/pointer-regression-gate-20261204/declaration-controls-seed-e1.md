# Declaration-form controls on seed-e1-coder-20261204

Graph tool `C:/Nyasha_Planet/LMX/build2/opus-lw/stage-seed-e1-20261204/opus-seed-e1-20261204-graph02/graph_trans-prod.exe`, sha256 `5644e5cca17935215c7ad3f188e0010462373d4915670a262c36a568ae196a9d`. Interp, sandbox slot.
Command: `python -I -B dev/pointer_forms/sonnet/controls/run_controls.py TOOL seed-e1-coder-20261204`.

**Result: 169 of 238 as expected, 69 differ.**

| program | form | expected | actual | |
| --- | --- | --- | --- | --- |
| T01_accept | `@Model: p` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T01_absent | `@Model: p` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T01_assign | `@Model: p` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T02_accept | `@int: left` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T02_absent | `@int: left` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| T02_assign | `@int: left` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T03_accept | `[]Model: arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T03_instance | `[]Model: arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T04_accept | `[]int: values` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T04_instance | `[]int: values` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T05_accept | `[]Model: arr [Model Model]` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T05_identity | `[]Model: arr [Model Model]` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T06_accept | `[]Model: [Model Model]` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T07_accept | `[]int: values [1 2 3]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T07_values | `[]int: values [1 2 3]` | exit 0, int: seen 133 | exit 0, int: seen 133 | ok |
| T08_accept | `[]int: [1 2 3]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S1_empty | `[]int: cells []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| S1_null | `@int: q 0` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C01_accept | `@@int: pp` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C01_absent | `@@int: pp` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| C02_accept | `@@@int: ppp` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C02_absent | `@@@int: ppp` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| C03_accept | `[]@int: pointers` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C03_instance | `[]@int: pointers` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C04_accept | `@[]int: arrayPtr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C04_absent | `@[]int: arrayPtr` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| C04_address | `@[]int: arrayPtr` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C05_accept | `[][]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C05_instance | `[][]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C06_accept | `[][][]int: arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C06_instance | `[][][]int: arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C07_accept | `[][3]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C07_instance | `[][3]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C08_accept | `[2][5]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C08_instance | `[2][5]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C09_accept | `[2]Model: models` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C09_instance | `[2]Model: models` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C10_accept | `[]@[]int: links` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C10_instance | `[]@[]int: links` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C11_accept | `[]@@int: chains` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C11_instance | `[]@@int: chains` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C12_accept | `@[]@int: pointerArrayPtr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C12_absent | `@[]@int: pointerArrayPtr` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| C13_accept | `[]@: refs` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C13_instance | `[]@: refs` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C14_accept | `@[]Model: modelsPtr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C14_absent | `@[]Model: modelsPtr` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C_order | `@[]int: b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C15_accept | `@@@int: p3 @p2` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C15_read | `@@@int: p3 @p2` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C15_write | `@@@int: p3 @p2` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| D01_accept | `[](1)int: [1 2 3 4]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D02_accept | `@(2)int: ptr_to_ptr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D02_same_type | `@(2)int: ptr_to_ptr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D03_accept | `[](1 + 2)int: volume` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D03_same_type | `[](1 + 2)int: volume` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D04_accept | `@(1 + 2)int: ptr3` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D04_same_type | `@(1 + 2)int: ptr3` | exit 0, int: seen 42 | exit 0, int: seen 0 | **differs** |
| D05_accept | `[](sizes)int: customTypeArray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D05_same_type | `[](sizes)int: customTypeArray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D06_accept | `[](2)@(3)int: pointers` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D06_same_type | `[](2)@(3)int: pointers` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D07_accept | `@(3)[](2)int: arrayPtr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D07_same_type | `@(3)[](2)int: arrayPtr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D08_accept | `[5]@: voidarray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D08_instance | `[5]@: voidarray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D09_accept | `[](2)@(3): arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D09_same_type | `[](2)@(3): arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L08_accept | `@: p` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L08_absent | `@: p` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| L08_later | `@: p` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L01_null | `@: p 0` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| L02_target | `@: p myModel` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L03_null | `@Model: p 0` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| L04_target | `@Model: ptr myModel` | exit 0, int: seen 42 | run 2, int: seen 0 | **differs** |
| L04_refusal | `@Model: ptr Other` | refusal | run 2, int: seen 0 | ok |
| L09_method | `@: ptr method` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L10_address | `@int: p @i` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L05_accept | `@size_t: count` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L05_absent | `@size_t: count` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| L06_accept | `@@: storage` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L06_absent | `@@: storage` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| L07_null | `@@int: q 0` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| Q01_accept | `[]@Lib\T: refs` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q01_instance | `[]@Lib\T: refs` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q01_same_type | `[]@Lib\T: refs` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q02_accept | `@[]Lib\T: arrayPtr` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q02_absent | `@[]Lib\T: arrayPtr` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q02_same_type | `@[]Lib\T: arrayPtr` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q_order | `@[]Lib\T: b` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Z01_accept | `[0]int: z` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| Z01_instance | `[0]int: z` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| Z01_same_type | `[0]int: z` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| Z01_open | `[0]int: z` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| Z02_empty | `[2][0]int: m []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| Z03_empty | `[0][]int: m []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| Z04_empty | `[][0]int: m []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| E1_same_type | `@(2)int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| E2_same_type | `[](2)int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| E3_same_type | `[]([2 3])Model: a` | exit 0, int: seen 42 | run 1, int: seen 0 | **differs** |
| E4_same_type | `[]([2 3])int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| E5_order | `[]([2 3])int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G1_length_refused | `[][]int: a` | refusal | run 4, int: seen 0 | ok |
| G1_same_length | `[][]int: a [[0 0 0] [0 0 0]]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G1_keeps | `[][]int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G2_refused | `b := u` | refusal | run 4, int: seen 0 | ok |
| G3_length_refused | `[]Model: a` | refusal | run 4, int: seen 0 | ok |
| G3_same_length | `[3]Model: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G4_refused | `b := u` | refusal | run 4, int: seen 0 | ok |
| G5_refused | `b := u` | refusal | run 4, int: seen 0 | ok |
| G10_admits | `u := b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G11_refused | `b := u` | refusal | run 4, int: seen 0 | ok |
| G6_length_refused | `[]int: a` | refusal | run 4, int: seen 0 | ok |
| G6_same_length | `[]int: a [0 0 0 0 0 0]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G7_refused | `b := m` | refusal | run 4, int: seen 0 | ok |
| G8_admits | `p := @s` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| G9_refused | `q := @t` | refusal | run 4, int: seen 0 | ok |
| P1_published | `@Model: p Model` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| P2_published_absent | `@Model: p` | exit 0, int: seen 42 | run 2, int: seen 0 | **differs** |
| V1_accept | `[]: anyArray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V2_same_type | `[](3): anyVolume` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V3_same_type | `[]([2 3]): shaped` | refusal | build answered 2 | ok |
| V3p_same_type | `@[]([2 3]): shaped` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V4_length_refused | `a := m` | refusal | run 4, int: seen 0 | ok |
| V4_empty_source | `a := e` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V5_refused | `r := u` | refusal | run 4, int: seen 0 | ok |
| V6_differs | `[]: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V7_refused | `b := a` | refusal | run 4, int: seen 0 | ok |
| V8_double | `[2][2]double: a [2 0; 0 4]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V8b_length | `[3]double: a [1.5 2.5 3.5]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V8c_read | `a[1] = 2.5` | exit 0, int: seen 42 | run 1, int: seen 0 | **differs** |
| V8d_write | `a[1] := 4.5` | exit 0, int: seen 42 | run 1, int: seen 0 | **differs** |
| V8e_neighbour | `a[1] := 4.5` | exit 0, int: seen 42 | run 1, int: seen 0 | **differs** |
| V8f_write_print | `a[1] := 4.5` | exit 0, ([3]double: a [1.5 4.5 3.5]) | exit 0, int: seen 42 | ok |
| V8g_int_write | `a[1] := 7` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V8h_int_write_var | `a[1] := k` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| V9_length_refused | `a := m` | refusal | run 4, int: seen 0 | ok |
| V10_refused | `a := m` | refusal | run 4, int: seen 0 | ok |
| S3_copy_local | `a := b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S3_source_independent | `a := b, b := c` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S3_self | `a := a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S3_double_row | `a := b of double` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S3_copy_data_path | `data\arr := b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S3_copy_structure_path | `S\arr := b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S3_mismatch_no_write | `data\d := s, d of 4, s of 3` | refusal, ([4]int: d [1 2 3 4]) | run 4, int: seen 0 | ok |
| S3_element_pair | `[3]i8: d := [3]int: s` | exit 0, ([3]i8: d [5 100 7]) | exit 0, int: seen 42 | ok |
| S3_element_refused_no_write | `[3]i8: d := [3]int: s with 300` | refusal, ([3]i8: d [1 2 3]) | run 11, int: seen 0 | ok |
| S3_retained_actual | `inspect(b) then inspect(c)` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A1_dynamic_empty | `[]int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A1_capacity_zero | `[]int: a, sys\capacity(a)` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| A1_required | `[]int: a, required: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A1_typeof | `[]int: a, typeof(a)` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A2_fixed_write_read | `[3]int: a, a[1] := 5` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A2_fixed_length | `[3]int: a, length(a)` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A3_zero_fixed | `[0]int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A4_dynamic_reserve | `[][3]int: a, sys\capacity(a)` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| A5_computed_fixed | `[n]int: a with a computed n` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A6_axes_without_lengths | `[](2)int: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A7_pointer_absent | `@[]int: p` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| A8_nil_refused | `[]int: a nil` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A8_nil_called | `[]int: a nil in CODE` | call refusal | run 3, int: seen 0 | ok |
| A9_void_fixed_refused | `[3]: a` | refusal | build answered 2 | ok |
| A10_void_zero_fixed | `[0]: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| A11_void_dynamic_empty | `[]: a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R1_root_two | `int: x 1 / int: x 2 at the root` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R1_root_one | `int: x 1 at the root` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R2_data_two | `int: x 1 / int: x 2 in DATA` | call refusal | run 2, int: seen 0 | ok |
| R2_data_type_differs | `int: x 1 / char: x 65 in DATA` | call refusal | run 2, int: seen 0 | ok |
| R2_data_no_value | `int: x 1 / int: x in DATA` | call refusal | run 2, int: seen 0 | ok |
| R3_code_two | `int: y 1 / int: y 2 in CODE` | call refusal | run 2, int: seen 0 | ok |
| R3_code_computed | `int: y 1 / int: y data\seen in CODE` | call refusal | run 2, int: seen 0 | ok |
| R4_block_two | `int: z 1 / int: z 2 in a block of if` | call refusal | run 2, int: seen 0 | ok |
| R5_shadow_data | `int: seen 7 in CODE over the field seen of DATA` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R5_shadow_block | `int: y 1 outside, int: y 2 in a block` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R6_loop_once | `int: w 1 in the body of a while` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R7_two_structures | `Same: twice at the root` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R8_author_005_owner | `Owner: with int: x 1, int: x 2 (tests/lmx_link_revision/src/005_duplicate_variable_rejected.lm3)` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| R9_indexed_occurrence | `Owner\[i]x with a size_t index` | exit 0, int: seen 2 | exit 0, int: seen 2 | ok |
| S4_addr_array | `@[]int: p @a` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_addr_fixed | `@[3]int: p @s` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_addr_element | `@int: p @values[1]` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_addr_pointer | `@@int: q @p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_addr_double_array | `@[]double: p @a` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_addr_model_array | `@[]Model: p @a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_ptr_rebind | `q := p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_bare_into_typed_refused | `@int: p <- @: u` | refusal | run 4, int: seen 0 | ok |
| S4_typed_into_bare | `@: u <- @int: p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_num_refused | `p := 7` | refusal | run 3, int: seen 0 | ok |
| S4_num_variable_refused | `p := i` | refusal | run 3, int: seen 0 | ok |
| S4_num_negative_refused | `p := -1` | refusal | run 3, int: seen 0 | ok |
| S4_num_double_refused | `p := 1.5` | refusal | run 3, int: seen 0 | ok |
| S4_num_bare_accepts | `@: p; p := 7` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_zero_typed | `@int: p; p := 0` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_zero_array_ptr | `@[]int: p; p := 0` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_zero_bare | `@: p; p := 0` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_array_rhs_copy | `p := b` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_array_rhs_stays | `p := b; p := c` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_array_rhs_no_target | `@[]int: p; p := b` | refusal | run 4, int: seen 0 | ok |
| S4_array_rhs_null | `@[]int: p 0; p := b` | refusal | run 4, int: seen 0 | ok |
| S4_array_rhs_not_array_target | `@: q @i; q := b` | refusal | run 4, int: seen 0 | ok |
| S4_array_rhs_shape_refused | `q := t` | refusal, ([3]int: s [1 2 3]) | run 3, int: seen 0 | ok |
| S4_path_first_write | `data\p := @(data\i)` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_path_array_address | `data\p := @a` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_path_array_rhs | `data\p := b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_path_array_rhs_by_path | `data\p := b` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_path_first_write_frame_target | `data\p := @i` | exit 1, int: seen 42 | exit 1, int: seen 42 | ok |
| S4_first_write_in_place | `@int: p; @@int: pp @p; p := @i` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_path_first_write_in_place | `@int: p; @@int: pp @p; data\p := @i` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_num_u8_bare_accepts | `@: p; u8: v 5; p := v` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_num_u16_typed_refused | `@int: p @j; u16: n 7; p := n` | refusal | run 3, int: seen 0 | ok |
| S4_num_u8_zero | `@int: p @j; u8: z 0; p := z` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4_num_i8_no_pair_refused | `@: p; i8: v 5; p := v` | refusal | run 4, int: seen 0 | ok |
| S4_num_i8_negative_refused | `@: p; i8: v -1; p := v` | refusal | run 4, int: seen 0 | ok |
| S4_num_double_no_pair_refused | `@: p; double: d 16.0; p := d` | refusal | run 4, int: seen 0 | ok |
| S4_num_double_fraction_refused | `@: p; double: e 1.5; p := e` | refusal | run 4, int: seen 0 | ok |
| S4C_read_int_stays | `k := \p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_u8_target | `u8: k; k := \pc` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_u8_into_int_refused | `int: k; k := \pc` | refusal | run 3, int: seen 0 | ok |
| S4C_read_double_target | `e := \pd` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_pointer_target | `@int: q; q := \pp` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_double_deref | `\(\pp)` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_null_refused | `k := \p, p null` | refusal | run 2, int: seen 0 | ok |
| S4C_read_valueless_refused | `k := \p, p without a value` | refusal | run 5, int: seen 0 | ok |
| S4C_read_char_in_int_expression | `data\seen := \pc + 37` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_u8_in_int_expression_refused | `data\seen := \pc + 37` | refusal | run 3, int: seen 0 | ok |
| S4C_read_short_in_int_expression | `data\seen := \pc + 37` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_read_short_into_int_local | `int: k; k := \pc` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4C_char_pointer_declared | `@char: pc` | exit 0, int: seen 0 | exit 0, int: seen 0 | ok |
| S4D_path_read_declared_pointer | `data\seen := \(data\p) + 37` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4D_path_read_pointer_to_pointer | `data\seen := \(\(data\pp)) + 37` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4_path_first_write_in_place_by_path | `@(data\p) taken before the first path write` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| S4D_holder_nested_group | `@@int: pp @(p), p opened by the path read of pp` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4D_holder_nested_path | `@@int: pp @(Case\p), p opened by the path` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4D_path_read_computed_refused | `Case\j of int: j (i + 1)` | refusal | run 1, int: seen 0 | ok |
| S4E_frame_row_declared_pointer | `@int: q @x in the DATA of a call, read by name` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S4E_path_head_holder_record | `@int: q @(Box\x), the head Box a record of the holder` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S5_merge_literal_pointer_int | `merge((int: a 1); (@int: p @x)): the field `@int: p @x` of the written Structure` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| S5_merge_literal_pointer_char | `merge((int: a 1); (@char: p @c)): the field `@char: p @c` of the written Structure` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
