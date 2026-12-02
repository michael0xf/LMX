# Leaf controls on l14a, set write_path

Graph tool `C:/Nyasha_Planet/LMX/build2/opus-lw/stage-l14a/opus-l14a-graph02/graph_trans-prod.exe`, sha256 `ec99cce8e77d40c9a408007329eb680f446edef787b98748f5ec840f2d96b2e1`. Interp, sandbox slot.
Command: `python -I -B dev/leaf_writer/sonnet/controls/run_leaf.py TOOL l14a write_path`.

**Result: 10 of 46 as expected, 36 differ.**

| program | receiver | check | expected | actual | printed lines missing | |
| --- | --- | --- | --- | --- | --- | --- |
| char_write | char | write | exit 42 | run 3 |  | **differs** |
| schar_write | schar | write | exit 42 | run 1 |  | **differs** |
| short_write | short | write | exit 42 | run 1 |  | **differs** |
| int_write | int | write | exit 42 | exit 42 |  | ok |
| long_write | long | write | exit 42 | run 1 |  | **differs** |
| llong_write | llong | write | exit 42 | run 1 |  | **differs** |
| float_write | float | write | exit 42 | run 1 |  | **differs** |
| double_write | double | write | exit 42 | run 1 |  | **differs** |
| flong_write | flong | write | exit 42 | run 1 |  | **differs** |
| signed_write | signed | write | exit 42 | run 1 |  | **differs** |
| uchar_write | uchar | write | exit 42 | run 1 |  | **differs** |
| ushort_write | ushort | write | exit 42 | run 1 |  | **differs** |
| unsigned_write | unsigned | write | exit 42 | run 1 |  | **differs** |
| uint_write | uint | write | exit 42 | run 1 |  | **differs** |
| ulong_write | ulong | write | exit 42 | run 1 |  | **differs** |
| ullong_write | ullong | write | exit 42 | run 1 |  | **differs** |
| size_t_write | size_t | write | exit 42 | run 1 |  | **differs** |
| Boolean_write | Boolean | write | exit 42 | run 1 |  | **differs** |
| bool_write | bool | write | exit 42 | run 1 |  | **differs** |
| cBool_write | _Bool | write | exit 42 | run 1 |  | **differs** |
| u8_write | u8 | write | exit 42 | run 1 |  | **differs** |
| uint8_write | uint8 | write | exit 42 | run 1 |  | **differs** |
| u16_write | u16 | write | exit 42 | run 1 |  | **differs** |
| u32_write | u32 | write | exit 42 | run 1 |  | **differs** |
| u64_write | u64 | write | exit 42 | run 1 |  | **differs** |
| i8_write | i8 | write | exit 42 | run 1 |  | **differs** |
| int8_write | int8 | write | exit 42 | run 1 |  | **differs** |
| i16_write | i16 | write | exit 42 | run 1 |  | **differs** |
| i32_write | i32 | write | exit 42 | run 1 |  | **differs** |
| i64_write | i64 | write | exit 42 | run 1 |  | **differs** |
| f32_write | f32 | write | exit 42 | run 1 |  | **differs** |
| f64_write | f64 | write | exit 42 | run 1 |  | **differs** |
| c_int_write | c.int | write | exit 42 | exit 42 |  | ok |
| c_long_write | c.long | write | exit 42 | run 1 |  | **differs** |
| Boolean_from_i8_write | Boolean | write | exit 42 | run 11 |  | **differs** |
| Boolean_from_i8_out_write | Boolean | write | refusal | run 11 |  | ok |
| Boolean_from_Boolean_write | Boolean | write | exit 42 | exit 42 |  | ok |
| bool_from_cBool_write | bool | write | exit 42 | exit 42 |  | ok |
| bool_from_bool_write | bool | write | exit 42 | exit 42 |  | ok |
| u8_from_uint8_write | u8 | write | exit 42 | exit 42 |  | ok |
| float_from_f32_write | float | write | exit 42 | exit 42 |  | ok |
| i8_from_u8_write | i8 | write | refusal | run 11 |  | ok |
| u8_from_c_uint8_write | u8 | write | exit 42 | run 1 |  | **differs** |
| i8_from_c_int8_write | i8 | write | exit 42 | run 1 |  | **differs** |
| Boolean_from_c_int8_write | Boolean | write | exit 42 | run 11 |  | **differs** |
| Boolean_from_c_int8_out_write | Boolean | write | refusal | run 11 |  | ok |
