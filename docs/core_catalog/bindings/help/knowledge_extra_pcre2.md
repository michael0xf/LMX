# knowledge_extra:pcre2 — method reference

Pinned source version: `10.49`. License: BSD-3-Clause WITH PCRE2-exception; retained JIT source notices BSD-2-Clause.

<a id="example"></a>
## LMX example · `pcre2_get_ovector_count_8`

Allocate three pairs of match offsets with `pcre2_match_data_create_8`. One pair records the entire match.

```lm2
CaptureCapacity:
    matchData :@text.regex\pcre2\pcre2_match_data_8
    return: uint32_t
    run:
        pairs :uint32_t text.regex\pcre2\pcre2_get_ovector_count_8(matchData)
        return: pairs - 1
```

Two pairs remain for capture groups. Release the data with `pcre2_match_data_free_8` when finished.

[`pcre2_get_ovector_count_8`](#method-capi_0000e6895c02782f)

## Practical examples

- [Extract regular-expression capture groups](#scenario-more_data_pcre2_capture)

## Function examples

[`pcre2_get_match_data_size_8`](#worked-capi_007a864eb88ddccb) · [`pcre2_get_ovector_count_16`](#worked-capi_1f2a32b07aed4bd4) · [`pcre2_jit_stack_free_8`](#worked-capi_870bfbc9073975bf) · [`pcre2_next_match_8`](#worked-capi_973b8559d04fec29)

[`pcre2_serialize_get_number_of_codes_8`](#worked-capi_5be393a8d5a237f2) · [`pcre2_set_heap_limit_8`](#worked-capi_569b3ecf5fe62978) · [`pcre2_set_match_limit_8`](#worked-capi_dafba33fdb91c090) · [`pcre2_set_max_pattern_length_8`](#worked-capi_fe4106436edcfb85)

[`pcre2_set_substitute_callout_8`](#worked-capi_b56faff9bfddc8d7) · [`pcre2_substring_number_from_name_8`](#worked-capi_5cae0161a2c56c27)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_23c1eb7aa47a22f9"></a>
## `pcre2_callout_enumerate_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `pcre2_callout_enumerate_16_arg2_callback` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_callout_enumerate_16 ( const pcre2_code_16 * , int ( * ) ( pcre2_callout_enumerate_block_16 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_callout_enumerate_16`](../text.lm2#L4305):**

```lm2
text.regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4295) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4295)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_47ed3fdbd3bbfa02"></a>
## `pcre2_callout_enumerate_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `pcre2_callout_enumerate_32_arg2_callback` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_callout_enumerate_32 ( const pcre2_code_32 * , int ( * ) ( pcre2_callout_enumerate_block_32 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_callout_enumerate_32`](../text.lm2#L4460):**

```lm2
text.regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4450) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4450)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_6a832d44ea04d905"></a>
## `pcre2_callout_enumerate_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `pcre2_callout_enumerate_8_arg2_callback` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_callout_enumerate_8 ( const pcre2_code_8 * , int ( * ) ( pcre2_callout_enumerate_block_8 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_callout_enumerate_8`](../text.lm2#L4615):**

```lm2
text.regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4605) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4605)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d5e51d8f79f48ad7"></a>
## `pcre2_code_copy_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |

**LMX result type:** `@pcre2_code_16`.

```c
extern pcre2_code_16 * pcre2_code_copy_16 ( const pcre2_code_16 * )
```

**Native result:** `pcre2_code_16 *`.

**Call shape [`pcre2_code_copy_16`](../text.lm2#L6025):**

```lm2
text.regex\pcre2\pcre2_code_copy_16(input_arg1)
```

**C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6020) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6020)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b19e64325a37c4d5"></a>
## `pcre2_code_copy_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |

**LMX result type:** `@pcre2_code_32`.

```c
extern pcre2_code_32 * pcre2_code_copy_32 ( const pcre2_code_32 * )
```

**Native result:** `pcre2_code_32 *`.

**Call shape [`pcre2_code_copy_32`](../text.lm2#L6040):**

```lm2
text.regex\pcre2\pcre2_code_copy_32(input_arg1)
```

**C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6035) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6035)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ab5e736f4b9173a3"></a>
## `pcre2_code_copy_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |

**LMX result type:** `@pcre2_code_8`.

```c
extern pcre2_code_8 * pcre2_code_copy_8 ( const pcre2_code_8 * )
```

**Native result:** `pcre2_code_8 *`.

**Call shape [`pcre2_code_copy_8`](../text.lm2#L6055):**

```lm2
text.regex\pcre2\pcre2_code_copy_8(input_arg1)
```

**C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6050) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6050)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_60d83b46a3ef0d47"></a>
## `pcre2_code_copy_with_tables_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |

**LMX result type:** `@pcre2_code_16`.

```c
extern pcre2_code_16 * pcre2_code_copy_with_tables_16 ( const pcre2_code_16 * )
```

**Native result:** `pcre2_code_16 *`.

**Call shape [`pcre2_code_copy_with_tables_16`](../text.lm2#L6030):**

```lm2
text.regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
```

**C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6020) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6020)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_49be99c31e3dd2fb"></a>
## `pcre2_code_copy_with_tables_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |

**LMX result type:** `@pcre2_code_32`.

```c
extern pcre2_code_32 * pcre2_code_copy_with_tables_32 ( const pcre2_code_32 * )
```

**Native result:** `pcre2_code_32 *`.

**Call shape [`pcre2_code_copy_with_tables_32`](../text.lm2#L6045):**

```lm2
text.regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
```

**C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6035) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6035)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_24c9b02afbcaaca9"></a>
## `pcre2_code_copy_with_tables_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |

**LMX result type:** `@pcre2_code_8`.

```c
extern pcre2_code_8 * pcre2_code_copy_with_tables_8 ( const pcre2_code_8 * )
```

**Native result:** `pcre2_code_8 *`.

**Call shape [`pcre2_code_copy_with_tables_8`](../text.lm2#L6060):**

```lm2
text.regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
```

**C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6050) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6050)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_46e8a35be165211a"></a>
## `pcre2_code_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_code_16` | Compiled regular-expression pattern. † |

```c
extern void pcre2_code_free_16 ( pcre2_code_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_code_free_16`](../text.lm2#L6069):**

```lm2
text.regex\pcre2\pcre2_code_free_16(input_arg1)
```

**C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6065) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6065)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_40b5e2ab1649f6df"></a>
## `pcre2_code_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_code_32` | Compiled regular-expression pattern. † |

```c
extern void pcre2_code_free_32 ( pcre2_code_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_code_free_32`](../text.lm2#L6078):**

```lm2
text.regex\pcre2\pcre2_code_free_32(input_arg1)
```

**C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6074) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6074)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3964b79b85194e22"></a>
## `pcre2_code_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_code_8` | Compiled regular-expression pattern. † |

```c
extern void pcre2_code_free_8 ( pcre2_code_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_code_free_8`](../text.lm2#L6087):**

```lm2
text.regex\pcre2\pcre2_code_free_8(input_arg1)
```

**C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6083) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6083)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fc5693ebe692ac93"></a>
## `pcre2_compile_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `PCRE2_SPTR16` | Regular-expression pattern to compile or convert. † |
| `arg2` | `size_t` | Pattern length in code units, or PCRE2_ZERO_TERMINATED for a zero-terminated pattern. † |
| `arg3` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg4` | `@int` | Receives the compilation error code when the pattern cannot be compiled. † |
| `arg5` | `@size_t` | Receives the error position as a code-unit offset in the pattern. † |
| `arg6` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |

**LMX result type:** `@pcre2_code_16`.

```c
extern pcre2_code_16 * pcre2_compile_16 ( PCRE2_SPTR16 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_16 * )
```

**Native result:** `pcre2_code_16 *`.

**Call shape [`pcre2_compile_16`](../text.lm2#L3968):**

```lm2
text.regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:3953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3953) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:3953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3953)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ce1271ec749975fd"></a>
## `pcre2_compile_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `PCRE2_SPTR32` | Regular-expression pattern to compile or convert. † |
| `arg2` | `size_t` | Pattern length in code units, or PCRE2_ZERO_TERMINATED for a zero-terminated pattern. † |
| `arg3` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg4` | `@int` | Receives the compilation error code when the pattern cannot be compiled. † |
| `arg5` | `@size_t` | Receives the error position as a code-unit offset in the pattern. † |
| `arg6` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |

**LMX result type:** `@pcre2_code_32`.

```c
extern pcre2_code_32 * pcre2_compile_32 ( PCRE2_SPTR32 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_32 * )
```

**Native result:** `pcre2_code_32 *`.

**Call shape [`pcre2_compile_32`](../text.lm2#L4010):**

```lm2
text.regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:3995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3995) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:3995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3995)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3b42b079f6eddae4"></a>
## `pcre2_compile_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `PCRE2_SPTR8` | Regular-expression pattern to compile or convert. † |
| `arg2` | `size_t` | Pattern length in code units, or PCRE2_ZERO_TERMINATED for a zero-terminated pattern. † |
| `arg3` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg4` | `@int` | Receives the compilation error code when the pattern cannot be compiled. † |
| `arg5` | `@size_t` | Receives the error position as a code-unit offset in the pattern. † |
| `arg6` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |

**LMX result type:** `@pcre2_code_8`.

```c
extern pcre2_code_8 * pcre2_compile_8 ( PCRE2_SPTR8 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_8 * )
```

**Native result:** `pcre2_code_8 *`.

**Call shape [`pcre2_compile_8`](../text.lm2#L4052):**

```lm2
text.regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4037) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4037)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="scenario-more_data_pcre2_capture"></a>
**Extract regular-expression capture groups**

Compile a pattern for a name=number record and match item=42. Parentheses create capture groups; the offset vector locates their boundaries in the original string.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_pcre2.lm2"

Pcre2Capture:
    return: int
    run:
        error :int
        offset :size_t
        pattern :@text.regex\pcre2\pcre2_code_8 text.regex\pcre2_compile_8((cast: (text.regex\pcre2\PCRE2_SPTR8) "^([a-z]+)=([0-9]+)$"), knowledge_extra_pcre2.PCRE2_ZERO_TERMINATED(), 0, @error, @offset, 0)
        standard.assert(pattern != 0)
        match :@text.regex\pcre2\pcre2_match_data_8 text.regex\pcre2_match_data_create_from_pattern_8(pattern, 0)
        standard.assert(match != 0)
        standard.assert(text.regex\pcre2_match_8(pattern, (cast: (text.regex\pcre2\PCRE2_SPTR8) "item=42"), 7, 0, 0, match, 0) = 3)
        bounds :@size_t text.regex\pcre2_get_ovector_pointer_8(match)
        standard.assert(bounds[2] = 0 && bounds[3] = 4 && bounds[4] = 5 && bounds[5] = 7)
        standard.assert(text.regex\pcre2_match_8(pattern, (cast: (text.regex\pcre2\PCRE2_SPTR8) "item=x"), 6, 0, 0, match, 0) = knowledge_extra_pcre2.PCRE2_ERROR_NOMATCH())
        text.regex\pcre2_match_data_free_8(match)
        text.regex\pcre2_code_free_8(pattern)
        standard.puts("capture groups: item, 42; invalid record rejected")
        return: 0
```

The match contains the whole record and two groups, item and 42. Check their offsets and rejection of item=x, then free match data and the compiled pattern.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.lm3&lang=en&ref=main#line-1)


<a id="method-capi_6ede87d66fae9b64"></a>
## `pcre2_compile_context_copy_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |

**LMX result type:** `@pcre2_compile_context_16`.

```c
extern pcre2_compile_context_16 * pcre2_compile_context_copy_16 ( pcre2_compile_context_16 * )
```

**Native result:** `pcre2_compile_context_16 *`.

**Call shape [`pcre2_compile_context_copy_16`](../text.lm2#L6097):**

```lm2
text.regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
```

**C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6092) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6092)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_68066e09cc1fb0a9"></a>
## `pcre2_compile_context_copy_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |

**LMX result type:** `@pcre2_compile_context_32`.

```c
extern pcre2_compile_context_32 * pcre2_compile_context_copy_32 ( pcre2_compile_context_32 * )
```

**Native result:** `pcre2_compile_context_32 *`.

**Call shape [`pcre2_compile_context_copy_32`](../text.lm2#L6115):**

```lm2
text.regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
```

**C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6110) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6110)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f6da28bd15752f43"></a>
## `pcre2_compile_context_copy_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |

**LMX result type:** `@pcre2_compile_context_8`.

```c
extern pcre2_compile_context_8 * pcre2_compile_context_copy_8 ( pcre2_compile_context_8 * )
```

**Native result:** `pcre2_compile_context_8 *`.

**Call shape [`pcre2_compile_context_copy_8`](../text.lm2#L6133):**

```lm2
text.regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
```

**C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6128) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6128)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1c183883f0c6e9ab"></a>
## `pcre2_compile_context_create_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_compile_context_16`.

```c
extern pcre2_compile_context_16 * pcre2_compile_context_create_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_compile_context_16 *`.

**Call shape [`pcre2_compile_context_create_16`](../text.lm2#L6229):**

```lm2
text.regex\pcre2\pcre2_compile_context_create_16(input_arg1)
```

**C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6224) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6224)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4a7b424a6c29ddcf"></a>
## `pcre2_compile_context_create_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_compile_context_32`.

```c
extern pcre2_compile_context_32 * pcre2_compile_context_create_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_compile_context_32 *`.

**Call shape [`pcre2_compile_context_create_32`](../text.lm2#L6288):**

```lm2
text.regex\pcre2\pcre2_compile_context_create_32(input_arg1)
```

**C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6283) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6283)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_cd811deca7129799"></a>
## `pcre2_compile_context_create_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_compile_context_8`.

```c
extern pcre2_compile_context_8 * pcre2_compile_context_create_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_compile_context_8 *`.

**Call shape [`pcre2_compile_context_create_8`](../text.lm2#L6347):**

```lm2
text.regex\pcre2\pcre2_compile_context_create_8(input_arg1)
```

**C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6342) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6342)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f424479c390a09fd"></a>
## `pcre2_compile_context_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |

```c
extern void pcre2_compile_context_free_16 ( pcre2_compile_context_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_compile_context_free_16`](../text.lm2#L6105):**

```lm2
text.regex\pcre2\pcre2_compile_context_free_16(input_arg1)
```

**C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6101) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6101)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_171c2d389011cb72"></a>
## `pcre2_compile_context_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |

```c
extern void pcre2_compile_context_free_32 ( pcre2_compile_context_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_compile_context_free_32`](../text.lm2#L6123):**

```lm2
text.regex\pcre2\pcre2_compile_context_free_32(input_arg1)
```

**C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6119) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6119)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4b712599bfae9ec0"></a>
## `pcre2_compile_context_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |

```c
extern void pcre2_compile_context_free_8 ( pcre2_compile_context_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_compile_context_free_8`](../text.lm2#L6141):**

```lm2
text.regex\pcre2\pcre2_compile_context_free_8(input_arg1)
```

**C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6137) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6137)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_cf97f661c9b673d3"></a>
## `pcre2_config_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Selector identifying the library configuration or compiled-pattern property to query. † |
| `arg2` | `@` | Destination whose pointed-to type must match the selected property. † |

**LMX result type:** `int`.

```c
extern int pcre2_config_16 ( uint32_t , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_config_16`](../text.lm2#L5925):**

```lm2
text.regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
```

**C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c4df4574e8800ee9"></a>
## `pcre2_config_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Selector identifying the library configuration or compiled-pattern property to query. † |
| `arg2` | `@` | Destination whose pointed-to type must match the selected property. † |

**LMX result type:** `int`.

```c
extern int pcre2_config_32 ( uint32_t , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_config_32`](../text.lm2#L5931):**

```lm2
text.regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
```

**C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ab92873387d05efc"></a>
## `pcre2_config_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Selector identifying the library configuration or compiled-pattern property to query. † |
| `arg2` | `@` | Destination whose pointed-to type must match the selected property. † |

**LMX result type:** `int`.

```c
extern int pcre2_config_8 ( uint32_t , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_config_8`](../text.lm2#L5937):**

```lm2
text.regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
```

**C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c8f4a4b0ecb9af2e"></a>
## `pcre2_convert_context_copy_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

**LMX result type:** `@pcre2_convert_context_16`.

```c
extern pcre2_convert_context_16 * pcre2_convert_context_copy_16 ( pcre2_convert_context_16 * )
```

**Native result:** `pcre2_convert_context_16 *`.

**Call shape [`pcre2_convert_context_copy_16`](../text.lm2#L6152):**

```lm2
text.regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
```

**C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6146) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6146)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f301af3c0591d962"></a>
## `pcre2_convert_context_copy_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

**LMX result type:** `@pcre2_convert_context_32`.

```c
extern pcre2_convert_context_32 * pcre2_convert_context_copy_32 ( pcre2_convert_context_32 * )
```

**Native result:** `pcre2_convert_context_32 *`.

**Call shape [`pcre2_convert_context_copy_32`](../text.lm2#L6172):**

```lm2
text.regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
```

**C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6166) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6166)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c21a470c62548377"></a>
## `pcre2_convert_context_copy_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

**LMX result type:** `@pcre2_convert_context_8`.

```c
extern pcre2_convert_context_8 * pcre2_convert_context_copy_8 ( pcre2_convert_context_8 * )
```

**Native result:** `pcre2_convert_context_8 *`.

**Call shape [`pcre2_convert_context_copy_8`](../text.lm2#L6192):**

```lm2
text.regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
```

**C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6186) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6186)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4ccce1012d31fcfc"></a>
## `pcre2_convert_context_create_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_convert_context_16`.

```c
extern pcre2_convert_context_16 * pcre2_convert_context_create_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_convert_context_16 *`.

**Call shape [`pcre2_convert_context_create_16`](../text.lm2#L6238):**

```lm2
text.regex\pcre2\pcre2_convert_context_create_16(input_arg1)
```

**C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6233) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6233)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_453d425367a13a1a"></a>
## `pcre2_convert_context_create_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_convert_context_32`.

```c
extern pcre2_convert_context_32 * pcre2_convert_context_create_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_convert_context_32 *`.

**Call shape [`pcre2_convert_context_create_32`](../text.lm2#L6297):**

```lm2
text.regex\pcre2\pcre2_convert_context_create_32(input_arg1)
```

**C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6292) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6292)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_9a828a3da29ca1d5"></a>
## `pcre2_convert_context_create_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_convert_context_8`.

```c
extern pcre2_convert_context_8 * pcre2_convert_context_create_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_convert_context_8 *`.

**Call shape [`pcre2_convert_context_create_8`](../text.lm2#L6356):**

```lm2
text.regex\pcre2\pcre2_convert_context_create_8(input_arg1)
```

**C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6351) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6351)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3c5000505480370b"></a>
## `pcre2_convert_context_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

```c
extern void pcre2_convert_context_free_16 ( pcre2_convert_context_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_convert_context_free_16`](../text.lm2#L6161):**

```lm2
text.regex\pcre2\pcre2_convert_context_free_16(input_arg1)
```

**C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6156) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6156)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c94538699dc702c3"></a>
## `pcre2_convert_context_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

```c
extern void pcre2_convert_context_free_32 ( pcre2_convert_context_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_convert_context_free_32`](../text.lm2#L6181):**

```lm2
text.regex\pcre2\pcre2_convert_context_free_32(input_arg1)
```

**C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6176) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6176)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_112c45e7cb14e47d"></a>
## `pcre2_convert_context_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

```c
extern void pcre2_convert_context_free_8 ( pcre2_convert_context_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_convert_context_free_8`](../text.lm2#L6201):**

```lm2
text.regex\pcre2\pcre2_convert_context_free_8(input_arg1)
```

**C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6196) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6196)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a43970af5c7b0ff4"></a>
## `pcre2_converted_pattern_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR16` | Converted pattern buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_converted_pattern_free_16 ( PCRE2_UCHAR16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_converted_pattern_free_16`](../text.lm2#L5982):**

```lm2
text.regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
```

**C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5978) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5978)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e6da2839c8eddf66"></a>
## `pcre2_converted_pattern_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR32` | Converted pattern buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_converted_pattern_free_32 ( PCRE2_UCHAR32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_converted_pattern_free_32`](../text.lm2#L5996):**

```lm2
text.regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
```

**C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5992) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5992)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1a6f2081b677227b"></a>
## `pcre2_converted_pattern_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR8` | Converted pattern buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_converted_pattern_free_8 ( PCRE2_UCHAR8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_converted_pattern_free_8`](../text.lm2#L6010):**

```lm2
text.regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
```

**C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6006) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6006)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_9053470de16475e8"></a>
## `pcre2_dfa_match_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR16` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg8` | `@int` | Caller-provided integer workspace storing active DFA matching states. † |
| `arg9` | `size_t` | Number of integer entries available in the DFA workspace. † |

**LMX result type:** `int`.

```c
extern int pcre2_dfa_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , int * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_dfa_match_16`](../text.lm2#L4228):**

```lm2
text.regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4208) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4208)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_9ead8ddccc6541ea"></a>
## `pcre2_dfa_match_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR32` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg8` | `@int` | Caller-provided integer workspace storing active DFA matching states. † |
| `arg9` | `size_t` | Number of integer entries available in the DFA workspace. † |

**LMX result type:** `int`.

```c
extern int pcre2_dfa_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , int * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_dfa_match_32`](../text.lm2#L4383):**

```lm2
text.regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4363) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4363)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_bdcda5bdfa8e25f2"></a>
## `pcre2_dfa_match_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR8` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg8` | `@int` | Caller-provided integer workspace storing active DFA matching states. † |
| `arg9` | `size_t` | Number of integer entries available in the DFA workspace. † |

**LMX result type:** `int`.

```c
extern int pcre2_dfa_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , int * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_dfa_match_8`](../text.lm2#L4538):**

```lm2
text.regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4518) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4518)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a60d7dfb60bb9ee4"></a>
## `pcre2_general_context_copy_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_general_context_16`.

```c
extern pcre2_general_context_16 * pcre2_general_context_copy_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_general_context_16 *`.

**Call shape [`pcre2_general_context_copy_16`](../text.lm2#L6211):**

```lm2
text.regex\pcre2\pcre2_general_context_copy_16(input_arg1)
```

**C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6206) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6206)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_cf13c67d8d8923b3"></a>
## `pcre2_general_context_copy_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_general_context_32`.

```c
extern pcre2_general_context_32 * pcre2_general_context_copy_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_general_context_32 *`.

**Call shape [`pcre2_general_context_copy_32`](../text.lm2#L6270):**

```lm2
text.regex\pcre2\pcre2_general_context_copy_32(input_arg1)
```

**C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6265) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6265)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_7341db1fe9601a44"></a>
## `pcre2_general_context_copy_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_general_context_8`.

```c
extern pcre2_general_context_8 * pcre2_general_context_copy_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_general_context_8 *`.

**Call shape [`pcre2_general_context_copy_8`](../text.lm2#L6329):**

```lm2
text.regex\pcre2\pcre2_general_context_copy_8(input_arg1)
```

**C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6324) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6324)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_48301d6027a1abf6"></a>
## `pcre2_general_context_create_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `pcre2_general_context_create_16_arg1_callback` | Custom allocation callback for PCRE2 objects. † |
| `arg2` | `pcre2_general_context_create_16_arg2_callback` | Custom release callback for PCRE2 objects. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `@pcre2_general_context_16`.

```c
extern pcre2_general_context_16 * pcre2_general_context_create_16 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `pcre2_general_context_16 *`.

**Call shape [`pcre2_general_context_create_16`](../text.lm2#L4148):**

```lm2
text.regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4139) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4139)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a466018561340e4a"></a>
## `pcre2_general_context_create_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `pcre2_general_context_create_32_arg1_callback` | Custom allocation callback for PCRE2 objects. † |
| `arg2` | `pcre2_general_context_create_32_arg2_callback` | Custom release callback for PCRE2 objects. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `@pcre2_general_context_32`.

```c
extern pcre2_general_context_32 * pcre2_general_context_create_32 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `pcre2_general_context_32 *`.

**Call shape [`pcre2_general_context_create_32`](../text.lm2#L4162):**

```lm2
text.regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4153) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4153)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_226c8e13d8ae6367"></a>
## `pcre2_general_context_create_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `pcre2_general_context_create_8_arg1_callback` | Custom allocation callback for PCRE2 objects. † |
| `arg2` | `pcre2_general_context_create_8_arg2_callback` | Custom release callback for PCRE2 objects. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `@pcre2_general_context_8`.

```c
extern pcre2_general_context_8 * pcre2_general_context_create_8 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `pcre2_general_context_8 *`.

**Call shape [`pcre2_general_context_create_8`](../text.lm2#L4176):**

```lm2
text.regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4167) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4167)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_da5ab2033dccfc94"></a>
## `pcre2_general_context_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

```c
extern void pcre2_general_context_free_16 ( pcre2_general_context_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_general_context_free_16`](../text.lm2#L6255):**

```lm2
text.regex\pcre2\pcre2_general_context_free_16(input_arg1)
```

**C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_9d0e75e6688a9ecf"></a>
## `pcre2_general_context_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

```c
extern void pcre2_general_context_free_32 ( pcre2_general_context_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_general_context_free_32`](../text.lm2#L6314):**

```lm2
text.regex\pcre2\pcre2_general_context_free_32(input_arg1)
```

**C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e0b30ebb3a44a305"></a>
## `pcre2_general_context_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

```c
extern void pcre2_general_context_free_8 ( pcre2_general_context_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_general_context_free_8`](../text.lm2#L6373):**

```lm2
text.regex\pcre2\pcre2_general_context_free_8(input_arg1)
```

**C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_dba1330896f79227"></a>
## `pcre2_get_error_message_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | PCRE2 error code to convert to explanatory text. † |
| `arg2` | `@PCRE2_UCHAR16` | Destination for the error message in the selected code-unit width. † |
| `arg3` | `size_t` | Capacity of the error-message buffer measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_get_error_message_16 ( int , PCRE2_UCHAR16 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_get_error_message_16`](../text.lm2#L4088):**

```lm2
text.regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4079) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4079)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_acae1add0e6be54e"></a>
## `pcre2_get_error_message_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | PCRE2 error code to convert to explanatory text. † |
| `arg2` | `@PCRE2_UCHAR32` | Destination for the error message in the selected code-unit width. † |
| `arg3` | `size_t` | Capacity of the error-message buffer measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_get_error_message_32 ( int , PCRE2_UCHAR32 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_get_error_message_32`](../text.lm2#L4102):**

```lm2
text.regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4093) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4093)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_7dcd9c4c451e897f"></a>
## `pcre2_get_error_message_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | PCRE2 error code to convert to explanatory text. † |
| `arg2` | `@PCRE2_UCHAR8` | Destination for the error message in the selected code-unit width. † |
| `arg3` | `size_t` | Capacity of the error-message buffer measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_get_error_message_8 ( int , PCRE2_UCHAR8 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_get_error_message_8`](../text.lm2#L4116):**

```lm2
text.regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4107) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4107)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d72c2899c9cd7dd4"></a>
## `pcre2_get_mark_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `PCRE2_SPTR16`.

```c
extern PCRE2_SPTR16 pcre2_get_mark_16 ( pcre2_match_data_16 * )
```

**Native result:** `PCRE2_SPTR16`.

**Call shape [`pcre2_get_mark_16`](../text.lm2#L6469):**

```lm2
text.regex\pcre2\pcre2_get_mark_16(input_arg1)
```

**C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6464) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6464)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ca853e51a115403c"></a>
## `pcre2_get_mark_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `PCRE2_SPTR32`.

```c
extern PCRE2_SPTR32 pcre2_get_mark_32 ( pcre2_match_data_32 * )
```

**Native result:** `PCRE2_SPTR32`.

**Call shape [`pcre2_get_mark_32`](../text.lm2#L6524):**

```lm2
text.regex\pcre2\pcre2_get_mark_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6519) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6519)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ba8fef296d69bc66"></a>
## `pcre2_get_mark_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `PCRE2_SPTR8`.

```c
extern PCRE2_SPTR8 pcre2_get_mark_8 ( pcre2_match_data_8 * )
```

**Native result:** `PCRE2_SPTR8`.

**Call shape [`pcre2_get_mark_8`](../text.lm2#L6579):**

```lm2
text.regex\pcre2\pcre2_get_mark_8(input_arg1)
```

**C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6574) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6574)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_31f9dde6373f062a"></a>
## `pcre2_get_match_data_heapframes_size_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_match_data_heapframes_size_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_match_data_heapframes_size_16`](../text.lm2#L6487):**

```lm2
text.regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
```

**C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_9be48b1f610321a3"></a>
## `pcre2_get_match_data_heapframes_size_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_match_data_heapframes_size_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_match_data_heapframes_size_32`](../text.lm2#L6542):**

```lm2
text.regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f0782d567b04fc1e"></a>
## `pcre2_get_match_data_heapframes_size_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_match_data_heapframes_size_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_match_data_heapframes_size_8`](../text.lm2#L6597):**

```lm2
text.regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
```

**C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fe43963ca63d16fb"></a>
## `pcre2_get_match_data_size_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_match_data_size_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_match_data_size_16`](../text.lm2#L6492):**

```lm2
text.regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
```

**C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4253fa7b7444eed8"></a>
## `pcre2_get_match_data_size_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_match_data_size_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_match_data_size_32`](../text.lm2#L6547):**

```lm2
text.regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_007a864eb88ddccb"></a>
## `pcre2_get_match_data_size_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_match_data_size_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_match_data_size_8`](../text.lm2#L6602):**

```lm2
text.regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
```

<a id="worked-capi_007a864eb88ddccb"></a>
**LMX example · `pcre2_get_match_data_size_8`**

Compare the result of `pcre2_get_match_data_size_8` with a threshold of 16, including the boundary.

```lm2
measured :size_t text.regex\pcre2\pcre2_get_match_data_size_8(inputPcre2MatchData81)
atLeast16 :int (measured >= 16)
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1f2a32b07aed4bd4"></a>
## `pcre2_get_ovector_count_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcre2_get_ovector_count_16 ( pcre2_match_data_16 * )
```

**Native result:** `uint32_t`.

**Call shape [`pcre2_get_ovector_count_16`](../text.lm2#L6506):**

```lm2
text.regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
```

<a id="worked-capi_1f2a32b07aed4bd4"></a>
**LMX example · `pcre2_get_ovector_count_16`**

Compare the result of `pcre2_get_ovector_count_16` with a threshold of 16, including the boundary.

```lm2
measured :uint32_t text.regex\pcre2\pcre2_get_ovector_count_16(inputPcre2MatchData161)
atLeast16 :int (measured >= 16)
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6501) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6501)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8c9b533b9c663673"></a>
## `pcre2_get_ovector_count_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcre2_get_ovector_count_32 ( pcre2_match_data_32 * )
```

**Native result:** `uint32_t`.

**Call shape [`pcre2_get_ovector_count_32`](../text.lm2#L6561):**

```lm2
text.regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6556) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6556)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_0000e6895c02782f"></a>
## `pcre2_get_ovector_count_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcre2_get_ovector_count_8 ( pcre2_match_data_8 * )
```

**Native result:** `uint32_t`.

**Call shape [`pcre2_get_ovector_count_8`](../text.lm2#L6616):**

```lm2
text.regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
```

**C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6611) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6611)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_629fdc1aff74df2e"></a>
## `pcre2_get_ovector_pointer_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `@size_t`.

```c
extern size_t * pcre2_get_ovector_pointer_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t *`.

**Call shape [`pcre2_get_ovector_pointer_16`](../text.lm2#L6478):**

```lm2
text.regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
```

**C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6473) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6473)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_cfebdaf566211030"></a>
## `pcre2_get_ovector_pointer_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `@size_t`.

```c
extern size_t * pcre2_get_ovector_pointer_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t *`.

**Call shape [`pcre2_get_ovector_pointer_32`](../text.lm2#L6533):**

```lm2
text.regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6528) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6528)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b0c456b8b2afbc34"></a>
## `pcre2_get_ovector_pointer_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `@size_t`.

```c
extern size_t * pcre2_get_ovector_pointer_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t *`.

**Call shape [`pcre2_get_ovector_pointer_8`](../text.lm2#L6588):**

```lm2
text.regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
```

**C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6583) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6583)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_44e00cc0c5ed136d"></a>
## `pcre2_get_startchar_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_startchar_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_startchar_16`](../text.lm2#L6497):**

```lm2
text.regex\pcre2\pcre2_get_startchar_16(input_arg1)
```

**C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e1b8832355f65b0d"></a>
## `pcre2_get_startchar_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_startchar_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_startchar_32`](../text.lm2#L6552):**

```lm2
text.regex\pcre2\pcre2_get_startchar_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f8d1ff0e5b4d0807"></a>
## `pcre2_get_startchar_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

**LMX result type:** `size_t`.

```c
extern size_t pcre2_get_startchar_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t`.

**Call shape [`pcre2_get_startchar_8`](../text.lm2#L6607):**

```lm2
text.regex\pcre2\pcre2_get_startchar_8(input_arg1)
```

**C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d81d981a45a38bb0"></a>
## `pcre2_jit_compile_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `uint32_t` | JIT compilation options selecting complete or partial matching modes. † |

**LMX result type:** `int`.

```c
extern int pcre2_jit_compile_16 ( pcre2_code_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_jit_compile_16`](../text.lm2#L4671):**

```lm2
text.regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4664) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4664)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f0d7c374e7d1e521"></a>
## `pcre2_jit_compile_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `uint32_t` | JIT compilation options selecting complete or partial matching modes. † |

**LMX result type:** `int`.

```c
extern int pcre2_jit_compile_32 ( pcre2_code_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_jit_compile_32`](../text.lm2#L4683):**

```lm2
text.regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4676) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4676)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_89a5671808c26ade"></a>
## `pcre2_jit_compile_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `uint32_t` | JIT compilation options selecting complete or partial matching modes. † |

**LMX result type:** `int`.

```c
extern int pcre2_jit_compile_8 ( pcre2_code_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_jit_compile_8`](../text.lm2#L4695):**

```lm2
text.regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4688) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4688)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_bcd903f217d76365"></a>
## `pcre2_jit_free_unused_memory_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

```c
extern void pcre2_jit_free_unused_memory_16 ( pcre2_general_context_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_free_unused_memory_16`](../text.lm2#L6260):**

```lm2
text.regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
```

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_6cbef90ba7e51dae"></a>
## `pcre2_jit_free_unused_memory_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

```c
extern void pcre2_jit_free_unused_memory_32 ( pcre2_general_context_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_free_unused_memory_32`](../text.lm2#L6319):**

```lm2
text.regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
```

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_791a72767aac6626"></a>
## `pcre2_jit_free_unused_memory_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

```c
extern void pcre2_jit_free_unused_memory_8 ( pcre2_general_context_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_free_unused_memory_8`](../text.lm2#L6378):**

```lm2
text.regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
```

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b198d646232f63cc"></a>
## `pcre2_jit_match_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR16` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `int`.

```c
extern int pcre2_jit_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )
```

**Native result:** `int`.

**Call shape [`pcre2_jit_match_16`](../text.lm2#L4279):**

```lm2
text.regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d119ea276cb4c71e"></a>
## `pcre2_jit_match_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR32` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `int`.

```c
extern int pcre2_jit_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )
```

**Native result:** `int`.

**Call shape [`pcre2_jit_match_32`](../text.lm2#L4404):**

```lm2
text.regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fa5c930b1ba20fd6"></a>
## `pcre2_jit_match_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR8` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `int`.

```c
extern int pcre2_jit_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )
```

**Native result:** `int`.

**Call shape [`pcre2_jit_match_8`](../text.lm2#L4589):**

```lm2
text.regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_88e5b928605ab3c2"></a>
## `pcre2_jit_stack_assign_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_jit_callback_16` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

```c
extern void pcre2_jit_stack_assign_16 ( pcre2_match_context_16 * , pcre2_jit_callback_16 , void * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_stack_assign_16`](../text.lm2#L5059):**

```lm2
text.regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
```

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5051) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5051) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5051)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e4a157ebf31d94d8"></a>
## `pcre2_jit_stack_assign_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_jit_callback_32` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

```c
extern void pcre2_jit_stack_assign_32 ( pcre2_match_context_32 * , pcre2_jit_callback_32 , void * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_stack_assign_32`](../text.lm2#L5175):**

```lm2
text.regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
```

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5167) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5167) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5167)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_042ea732ffa45a44"></a>
## `pcre2_jit_stack_assign_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_jit_callback_8` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

```c
extern void pcre2_jit_stack_assign_8 ( pcre2_match_context_8 * , pcre2_jit_callback_8 , void * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_stack_assign_8`](../text.lm2#L5291):**

```lm2
text.regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
```

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5283) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5283)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3eed2abb33e53315"></a>
## `pcre2_jit_stack_create_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `size_t` | Initial capacity of the PCRE2 JIT stack. † |
| `arg2` | `size_t` | Maximum capacity of the PCRE2 JIT stack. † |
| `arg3` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_jit_stack_16`.

```c
extern pcre2_jit_stack_16 * pcre2_jit_stack_create_16 ( size_t , size_t , pcre2_general_context_16 * )
```

**Native result:** `pcre2_jit_stack_16 *`.

**Call shape [`pcre2_jit_stack_create_16`](../text.lm2#L5887):**

```lm2
text.regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
```

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5879) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:5879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5879) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5879)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_64745ce6073b2f0e"></a>
## `pcre2_jit_stack_create_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `size_t` | Initial capacity of the PCRE2 JIT stack. † |
| `arg2` | `size_t` | Maximum capacity of the PCRE2 JIT stack. † |
| `arg3` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_jit_stack_32`.

```c
extern pcre2_jit_stack_32 * pcre2_jit_stack_create_32 ( size_t , size_t , pcre2_general_context_32 * )
```

**Native result:** `pcre2_jit_stack_32 *`.

**Call shape [`pcre2_jit_stack_create_32`](../text.lm2#L5900):**

```lm2
text.regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
```

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5892) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:5892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5892) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5892)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_29b095b03953d6d6"></a>
## `pcre2_jit_stack_create_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `size_t` | Initial capacity of the PCRE2 JIT stack. † |
| `arg2` | `size_t` | Maximum capacity of the PCRE2 JIT stack. † |
| `arg3` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_jit_stack_8`.

```c
extern pcre2_jit_stack_8 * pcre2_jit_stack_create_8 ( size_t , size_t , pcre2_general_context_8 * )
```

**Native result:** `pcre2_jit_stack_8 *`.

**Call shape [`pcre2_jit_stack_create_8`](../text.lm2#L5913):**

```lm2
text.regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
```

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5905) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:5905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5905) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5905)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e96f89a816fa88ec"></a>
## `pcre2_jit_stack_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_jit_stack_16` | Stack storage used by the PCRE2 JIT matcher. † |

```c
extern void pcre2_jit_stack_free_16 ( pcre2_jit_stack_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_stack_free_16`](../text.lm2#L6387):**

```lm2
text.regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
```

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6383) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:6383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6383) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6383)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_add64d96e0c115d4"></a>
## `pcre2_jit_stack_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_jit_stack_32` | Stack storage used by the PCRE2 JIT matcher. † |

```c
extern void pcre2_jit_stack_free_32 ( pcre2_jit_stack_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_stack_free_32`](../text.lm2#L6396):**

```lm2
text.regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
```

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6392) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6392) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6392)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_870bfbc9073975bf"></a>
## `pcre2_jit_stack_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_jit_stack_8` | Stack storage used by the PCRE2 JIT matcher. † |

```c
extern void pcre2_jit_stack_free_8 ( pcre2_jit_stack_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_jit_stack_free_8`](../text.lm2#L6405):**

```lm2
text.regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
```

<a id="worked-capi_870bfbc9073975bf"></a>
**LMX example · `pcre2_jit_stack_free_8`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    text.regex\pcre2\pcre2_jit_stack_free_8(inputPcre2JitStack81)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `pcre2_jit_stack_free_8`.

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6401) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6401) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6401)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_51ddab3aa80e5f63"></a>
## `pcre2_maketables_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `const: @uint8_t`.

```c
extern const uint8_t * pcre2_maketables_16 ( pcre2_general_context_16 * )
```

**Native result:** `const uint8_t *`.

**Call shape [`pcre2_maketables_16`](../text.lm2#L6220):**

```lm2
text.regex\pcre2\pcre2_maketables_16(input_arg1)
```

**C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6215) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6215)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a68a1a344d86b028"></a>
## `pcre2_maketables_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `const: @uint8_t`.

```c
extern const uint8_t * pcre2_maketables_32 ( pcre2_general_context_32 * )
```

**Native result:** `const uint8_t *`.

**Call shape [`pcre2_maketables_32`](../text.lm2#L6279):**

```lm2
text.regex\pcre2\pcre2_maketables_32(input_arg1)
```

**C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6274) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6274)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_dddf8a3369dd0416"></a>
## `pcre2_maketables_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `const: @uint8_t`.

```c
extern const uint8_t * pcre2_maketables_8 ( pcre2_general_context_8 * )
```

**Native result:** `const uint8_t *`.

**Call shape [`pcre2_maketables_8`](../text.lm2#L6338):**

```lm2
text.regex\pcre2\pcre2_maketables_8(input_arg1)
```

**C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6333) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6333)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_db8f7cc299f686dd"></a>
## `pcre2_maketables_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |
| `arg2` | `const: @uint8_t` | Character-class tables used by PCRE2 compilation or matching. † |

```c
extern void pcre2_maketables_free_16 ( pcre2_general_context_16 * , const uint8_t * )
```

**Native result:** `void`.

**Call shape [`pcre2_maketables_free_16`](../text.lm2#L5024):**

```lm2
text.regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5018) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5018)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1e2b5d517fa6141c"></a>
## `pcre2_maketables_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |
| `arg2` | `const: @uint8_t` | Character-class tables used by PCRE2 compilation or matching. † |

```c
extern void pcre2_maketables_free_32 ( pcre2_general_context_32 * , const uint8_t * )
```

**Native result:** `void`.

**Call shape [`pcre2_maketables_free_32`](../text.lm2#L5035):**

```lm2
text.regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5029) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5029)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_12460a7ecd699145"></a>
## `pcre2_maketables_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |
| `arg2` | `const: @uint8_t` | Character-class tables used by PCRE2 compilation or matching. † |

```c
extern void pcre2_maketables_free_8 ( pcre2_general_context_8 * , const uint8_t * )
```

**Native result:** `void`.

**Call shape [`pcre2_maketables_free_8`](../text.lm2#L5046):**

```lm2
text.regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5040) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5040)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4802d4b577d9b13c"></a>
## `pcre2_match_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR16` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `int`.

```c
extern int pcre2_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )
```

**Native result:** `int`.

**Call shape [`pcre2_match_16`](../text.lm2#L4290):**

```lm2
text.regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**C implementation:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e021647bff5e6038"></a>
## `pcre2_match_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR32` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `int`.

```c
extern int pcre2_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )
```

**Native result:** `int`.

**Call shape [`pcre2_match_32`](../text.lm2#L4415):**

```lm2
text.regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**C implementation:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8a39a9d24fd51cd9"></a>
## `pcre2_match_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR8` | Text in which the regular-expression matcher searches. † |
| `arg3` | `size_t` | Subject-text length in code units, or the supported zero-terminated-length sentinel. † |
| `arg4` | `size_t` | Code-unit offset in the subject at which matching starts. † |
| `arg5` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg6` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `int`.

```c
extern int pcre2_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )
```

**Native result:** `int`.

**Call shape [`pcre2_match_8`](../text.lm2#L4600):**

```lm2
text.regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**C implementation:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8c80c14c4047f59d"></a>
## `pcre2_match_context_copy_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `@pcre2_match_context_16`.

```c
extern pcre2_match_context_16 * pcre2_match_context_copy_16 ( pcre2_match_context_16 * )
```

**Native result:** `pcre2_match_context_16 *`.

**Call shape [`pcre2_match_context_copy_16`](../text.lm2#L6415):**

```lm2
text.regex\pcre2\pcre2_match_context_copy_16(input_arg1)
```

**C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6410) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6410)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_72a8aaf16ee3b2a5"></a>
## `pcre2_match_context_copy_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `@pcre2_match_context_32`.

```c
extern pcre2_match_context_32 * pcre2_match_context_copy_32 ( pcre2_match_context_32 * )
```

**Native result:** `pcre2_match_context_32 *`.

**Call shape [`pcre2_match_context_copy_32`](../text.lm2#L6433):**

```lm2
text.regex\pcre2\pcre2_match_context_copy_32(input_arg1)
```

**C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6428) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6428)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_aedf370eea21446c"></a>
## `pcre2_match_context_copy_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |

**LMX result type:** `@pcre2_match_context_8`.

```c
extern pcre2_match_context_8 * pcre2_match_context_copy_8 ( pcre2_match_context_8 * )
```

**Native result:** `pcre2_match_context_8 *`.

**Call shape [`pcre2_match_context_copy_8`](../text.lm2#L6451):**

```lm2
text.regex\pcre2\pcre2_match_context_copy_8(input_arg1)
```

**C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6446) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6446)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f7a9daeb558f5359"></a>
## `pcre2_match_context_create_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_context_16`.

```c
extern pcre2_match_context_16 * pcre2_match_context_create_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_match_context_16 *`.

**Call shape [`pcre2_match_context_create_16`](../text.lm2#L6247):**

```lm2
text.regex\pcre2\pcre2_match_context_create_16(input_arg1)
```

**C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6242) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6242)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8b166d035b2561c5"></a>
## `pcre2_match_context_create_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_context_32`.

```c
extern pcre2_match_context_32 * pcre2_match_context_create_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_match_context_32 *`.

**Call shape [`pcre2_match_context_create_32`](../text.lm2#L6306):**

```lm2
text.regex\pcre2\pcre2_match_context_create_32(input_arg1)
```

**C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6301) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6301)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ff54efdcaca9aebf"></a>
## `pcre2_match_context_create_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_context_8`.

```c
extern pcre2_match_context_8 * pcre2_match_context_create_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_match_context_8 *`.

**Call shape [`pcre2_match_context_create_8`](../text.lm2#L6365):**

```lm2
text.regex\pcre2\pcre2_match_context_create_8(input_arg1)
```

**C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6360) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6360)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d26f31de42929b4e"></a>
## `pcre2_match_context_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |

```c
extern void pcre2_match_context_free_16 ( pcre2_match_context_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_match_context_free_16`](../text.lm2#L6423):**

```lm2
text.regex\pcre2\pcre2_match_context_free_16(input_arg1)
```

**C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6419) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6419)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a4506bb53eb73e0b"></a>
## `pcre2_match_context_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |

```c
extern void pcre2_match_context_free_32 ( pcre2_match_context_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_match_context_free_32`](../text.lm2#L6441):**

```lm2
text.regex\pcre2\pcre2_match_context_free_32(input_arg1)
```

**C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6437) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6437)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b8536afc82c33f39"></a>
## `pcre2_match_context_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |

```c
extern void pcre2_match_context_free_8 ( pcre2_match_context_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_match_context_free_8`](../text.lm2#L6459):**

```lm2
text.regex\pcre2\pcre2_match_context_free_8(input_arg1)
```

**C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6455) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6455)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3e4f26e5505e1bb0"></a>
## `pcre2_match_data_create_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Number of capture-offset pairs provided in the match-data vector. † |
| `arg2` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_data_16`.

```c
extern pcre2_match_data_16 * pcre2_match_data_create_16 ( uint32_t , pcre2_general_context_16 * )
```

**Native result:** `pcre2_match_data_16 *`.

**Call shape [`pcre2_match_data_create_16`](../text.lm2#L5949):**

```lm2
text.regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5942) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5942)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_aa4cbb0df275ac1c"></a>
## `pcre2_match_data_create_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Number of capture-offset pairs provided in the match-data vector. † |
| `arg2` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_data_32`.

```c
extern pcre2_match_data_32 * pcre2_match_data_create_32 ( uint32_t , pcre2_general_context_32 * )
```

**Native result:** `pcre2_match_data_32 *`.

**Call shape [`pcre2_match_data_create_32`](../text.lm2#L5961):**

```lm2
text.regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5954) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5954)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_af8adb9e1d0d062b"></a>
## `pcre2_match_data_create_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Number of capture-offset pairs provided in the match-data vector. † |
| `arg2` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_data_8`.

```c
extern pcre2_match_data_8 * pcre2_match_data_create_8 ( uint32_t , pcre2_general_context_8 * )
```

**Native result:** `pcre2_match_data_8 *`.

**Call shape [`pcre2_match_data_create_8`](../text.lm2#L5973):**

```lm2
text.regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5966) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5966)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d6c188e5237e52d5"></a>
## `pcre2_match_data_create_from_pattern_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_data_16`.

```c
extern pcre2_match_data_16 * pcre2_match_data_create_from_pattern_16 ( const pcre2_code_16 * , pcre2_general_context_16 * )
```

**Native result:** `pcre2_match_data_16 *`.

**Call shape [`pcre2_match_data_create_from_pattern_16`](../text.lm2#L4317):**

```lm2
text.regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4310) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4310)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c30f2d594cbcce4d"></a>
## `pcre2_match_data_create_from_pattern_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_data_32`.

```c
extern pcre2_match_data_32 * pcre2_match_data_create_from_pattern_32 ( const pcre2_code_32 * , pcre2_general_context_32 * )
```

**Native result:** `pcre2_match_data_32 *`.

**Call shape [`pcre2_match_data_create_from_pattern_32`](../text.lm2#L4472):**

```lm2
text.regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4465) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4465)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ac29cc71216764c1"></a>
## `pcre2_match_data_create_from_pattern_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `@pcre2_match_data_8`.

```c
extern pcre2_match_data_8 * pcre2_match_data_create_from_pattern_8 ( const pcre2_code_8 * , pcre2_general_context_8 * )
```

**Native result:** `pcre2_match_data_8 *`.

**Call shape [`pcre2_match_data_create_from_pattern_8`](../text.lm2#L4627):**

```lm2
text.regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4620) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4620)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f57df5c732d112f8"></a>
## `pcre2_match_data_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |

```c
extern void pcre2_match_data_free_16 ( pcre2_match_data_16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_match_data_free_16`](../text.lm2#L6514):**

```lm2
text.regex\pcre2\pcre2_match_data_free_16(input_arg1)
```

**C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6510) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6510)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_35e1b9b029977bc6"></a>
## `pcre2_match_data_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |

```c
extern void pcre2_match_data_free_32 ( pcre2_match_data_32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_match_data_free_32`](../text.lm2#L6569):**

```lm2
text.regex\pcre2\pcre2_match_data_free_32(input_arg1)
```

**C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6565) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6565)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_2abd6f533f29fb9f"></a>
## `pcre2_match_data_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |

```c
extern void pcre2_match_data_free_8 ( pcre2_match_data_8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_match_data_free_8`](../text.lm2#L6624):**

```lm2
text.regex\pcre2\pcre2_match_data_free_8(input_arg1)
```

**C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6620) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6620)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_609165445f4a6786"></a>
## `pcre2_next_match_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `@size_t` | In/out subject offset adjusted for the next non-overlapping match. † |
| `arg3` | `@uint32_t` | In/out matching options adjusted to handle continuation after the previous match. † |

**LMX result type:** `int`.

```c
extern int pcre2_next_match_16 ( pcre2_match_data_16 * , size_t * , uint32_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_next_match_16`](../text.lm2#L5468):**

```lm2
text.regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5459) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5459)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8f55d62929f15da6"></a>
## `pcre2_next_match_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `@size_t` | In/out subject offset adjusted for the next non-overlapping match. † |
| `arg3` | `@uint32_t` | In/out matching options adjusted to handle continuation after the previous match. † |

**LMX result type:** `int`.

```c
extern int pcre2_next_match_32 ( pcre2_match_data_32 * , size_t * , uint32_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_next_match_32`](../text.lm2#L5588):**

```lm2
text.regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5579) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5579)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_973b8559d04fec29"></a>
## `pcre2_next_match_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `@size_t` | In/out subject offset adjusted for the next non-overlapping match. † |
| `arg3` | `@uint32_t` | In/out matching options adjusted to handle continuation after the previous match. † |

**LMX result type:** `int`.

```c
extern int pcre2_next_match_8 ( pcre2_match_data_8 * , size_t * , uint32_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_next_match_8`](../text.lm2#L5708):**

```lm2
text.regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_973b8559d04fec29"></a>
**LMX example · `pcre2_next_match_8`**

Compare the result of `pcre2_next_match_8` with a reference value `expected` of the same type.

```lm2
int:
    observed := text.regex\pcre2\pcre2_next_match_8(inputPcre2MatchData81 inputSizeT2 inputUint32T3)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5699) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5699)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_03ea177f25055600"></a>
## `pcre2_pattern_convert_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `PCRE2_SPTR16` | Regular-expression pattern to compile or convert. † |
| `arg2` | `size_t` | Input pattern length in code units. † |
| `arg3` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg4` | `@@PCRE2_UCHAR16` | In/out pointer selecting a supplied buffer or receiving the allocated converted pattern. † |
| `arg5` | `@size_t` | In/out buffer capacity and resulting converted-pattern length in code units. † |
| `arg6` | `@pcre2_convert_context_16` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

**LMX result type:** `int`.

```c
extern int pcre2_pattern_convert_16 ( PCRE2_SPTR16 , size_t , uint32_t , PCRE2_UCHAR16 * * , size_t * , pcre2_convert_context_16 * )
```

**Native result:** `int`.

**Call shape [`pcre2_pattern_convert_16`](../text.lm2#L3990):**

```lm2
text.regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3973) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3973)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_0b2eb0eda85950fc"></a>
## `pcre2_pattern_convert_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `PCRE2_SPTR32` | Regular-expression pattern to compile or convert. † |
| `arg2` | `size_t` | Input pattern length in code units. † |
| `arg3` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg4` | `@@PCRE2_UCHAR32` | In/out pointer selecting a supplied buffer or receiving the allocated converted pattern. † |
| `arg5` | `@size_t` | In/out buffer capacity and resulting converted-pattern length in code units. † |
| `arg6` | `@pcre2_convert_context_32` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

**LMX result type:** `int`.

```c
extern int pcre2_pattern_convert_32 ( PCRE2_SPTR32 , size_t , uint32_t , PCRE2_UCHAR32 * * , size_t * , pcre2_convert_context_32 * )
```

**Native result:** `int`.

**Call shape [`pcre2_pattern_convert_32`](../text.lm2#L4032):**

```lm2
text.regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4015) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4015)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_db93798dad2d1afa"></a>
## `pcre2_pattern_convert_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `PCRE2_SPTR8` | Regular-expression pattern to compile or convert. † |
| `arg2` | `size_t` | Input pattern length in code units. † |
| `arg3` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |
| `arg4` | `@@PCRE2_UCHAR8` | In/out pointer selecting a supplied buffer or receiving the allocated converted pattern. † |
| `arg5` | `@size_t` | In/out buffer capacity and resulting converted-pattern length in code units. † |
| `arg6` | `@pcre2_convert_context_8` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |

**LMX result type:** `int`.

```c
extern int pcre2_pattern_convert_8 ( PCRE2_SPTR8 , size_t , uint32_t , PCRE2_UCHAR8 * * , size_t * , pcre2_convert_context_8 * )
```

**Native result:** `int`.

**Call shape [`pcre2_pattern_convert_8`](../text.lm2#L4074):**

```lm2
text.regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4057) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4057)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4b1f487807b4b552"></a>
## `pcre2_pattern_info_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `uint32_t` | Selector identifying the library configuration or compiled-pattern property to query. † |
| `arg3` | `@` | Destination whose pointed-to type must match the selected property. † |

**LMX result type:** `int`.

```c
extern int pcre2_pattern_info_16 ( const pcre2_code_16 * , uint32_t , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_pattern_info_16`](../text.lm2#L4331):**

```lm2
text.regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4322) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4322)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_70d1d05a90017579"></a>
## `pcre2_pattern_info_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `uint32_t` | Selector identifying the library configuration or compiled-pattern property to query. † |
| `arg3` | `@` | Destination whose pointed-to type must match the selected property. † |

**LMX result type:** `int`.

```c
extern int pcre2_pattern_info_32 ( const pcre2_code_32 * , uint32_t , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_pattern_info_32`](../text.lm2#L4486):**

```lm2
text.regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4477) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4477)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_26d6952b33da226d"></a>
## `pcre2_pattern_info_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `uint32_t` | Selector identifying the library configuration or compiled-pattern property to query. † |
| `arg3` | `@` | Destination whose pointed-to type must match the selected property. † |

**LMX result type:** `int`.

```c
extern int pcre2_pattern_info_8 ( const pcre2_code_8 * , uint32_t , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_pattern_info_8`](../text.lm2#L4641):**

```lm2
text.regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4632) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4632)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_de314a25f8f512ed"></a>
## `pcre2_regcomp`

The functions. The actual code is in functions with pcre2_xxx names for uniqueness. POSIX names are provided as macros for API compatibility with POSIX regex functions. It's done this way to ensure to they are always linked from the PCRE2 library and not by accident from elsewhere (regex_t differs in size elsewhere).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@regex_t` | points to a structure for recording the compiled expression |
| `arg2` | `const: @char` | the pattern to compile |
| `arg3` | `int` | compilation flags |

**LMX result type:** `int_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regcomp ( regex_t * , const char * , int )
```

**Result:** 0 on success
various non-zero codes on failure

**Call shape [`pcre2_regcomp`](../text.lm2#L5874):**

```lm2
text.regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Details from the library documentation</summary>

Arguments:
preg        points to a structure for recording the compiled expression
pattern     the pattern to compile
cflags      compilation flags

</details>

**C implementation:** [pcre2posix.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-278)

Source: [pcre2posix.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-267) · [pcre2posix.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-153) · [LMX adapter: text.lm2:5861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5861) · [pcre2posix.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-159) · [LMX adapter: text.lm2:5861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5861) · [pcre2posix.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-269) · [pcre2posix.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-270) · [pcre2posix.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-271)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a9a9caa5d244430e"></a>
## `pcre2_regerror`

********************************************** Translate error code to string * ***********************************************

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | POSIX regular-expression error code to format as text. † |
| `arg2` | `const: @regex_t` | POSIX regular-expression object retaining the compiled pattern and error metadata. † |
| `arg3` | `@char` | Destination for the zero-terminated error message. † |
| `arg4` | `size_t` | Length or extent of the data referenced by `errbuf`. † |

**LMX result type:** `size_t_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL size_t PCRE2_CALL_CONVENTION pcre2_regerror ( int , const regex_t * , char * , size_t )
```

**Native result:** `size_t PCRE2_CALL_CONVENTION`.

**Call shape [`pcre2_regerror`](../text.lm2#L4134):**

```lm2
text.regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2posix.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-199)

Source: [pcre2posix.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-194) · [pcre2posix.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-162) · [LMX adapter: text.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4121) · [pcre2posix.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-199)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_851a4064028b0379"></a>
## `pcre2_regexec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @regex_t` | POSIX regular-expression object retaining the compiled pattern and error metadata. † |
| `arg2` | `const: @char` | Character data processed by this text operation. † |
| `arg3` | `size_t` | Number of match-range entries available in pmatch. † |
| `arg4` | `@regmatch_t` | Output array of subject offsets for the whole match and captured subexpressions. † |
| `arg5` | `int` | POSIX execution flags controlling boundary and matching behaviour. † |

**LMX result type:** `int_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regexec ( const regex_t * , const char * , size_t , regmatch_t * , int )
```

**Native result:** `int PCRE2_CALL_CONVENTION`.

**Call shape [`pcre2_regexec`](../text.lm2#L4659):**

```lm2
text.regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [pcre2posix.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

Source: [pcre2posix.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-160) · [LMX adapter: text.lm2:4646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4646) · [pcre2posix.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3243759cbdf7a8ec"></a>
## `pcre2_regfree`

********************************************** Free store held by a regex * ***********************************************

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@regex_t` | POSIX regular-expression object retaining the compiled pattern and error metadata. † |

**LMX result type:** `void_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL void PCRE2_CALL_CONVENTION pcre2_regfree ( regex_t * )
```

**Native result:** `void PCRE2_CALL_CONVENTION`.

**Call shape [`pcre2_regfree`](../text.lm2#L6663):**

```lm2
text.regex\pcre2\pcre2_regfree(input_arg1)
```

**C implementation:** [pcre2posix.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-255)

Source: [pcre2posix.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-250) · [pcre2posix.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-163) · [LMX adapter: text.lm2:6656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6656) · [pcre2posix.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-255)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_291c7f85e888e7d4"></a>
## `pcre2_serialize_decode_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@@pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `int32_t` | Number of compiled pattern objects to restore or serialize. † |
| `arg3` | `const: @uint8_t` | Serialized PCRE2 pattern data to decode or inspect. † |
| `arg4` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_decode_16 ( pcre2_code_16 * * , int32_t , const uint8_t * , pcre2_general_context_16 * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_decode_16`](../text.lm2#L5824):**

```lm2
text.regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5813) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5813)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_07a8ced2dcb54985"></a>
## `pcre2_serialize_decode_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@@pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `int32_t` | Number of compiled pattern objects to restore or serialize. † |
| `arg3` | `const: @uint8_t` | Serialized PCRE2 pattern data to decode or inspect. † |
| `arg4` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_decode_32 ( pcre2_code_32 * * , int32_t , const uint8_t * , pcre2_general_context_32 * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_decode_32`](../text.lm2#L5840):**

```lm2
text.regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5829) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5829)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a294758c446da8b6"></a>
## `pcre2_serialize_decode_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@@pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `int32_t` | Number of compiled pattern objects to restore or serialize. † |
| `arg3` | `const: @uint8_t` | Serialized PCRE2 pattern data to decode or inspect. † |
| `arg4` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_decode_8 ( pcre2_code_8 * * , int32_t , const uint8_t * , pcre2_general_context_8 * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_decode_8`](../text.lm2#L5856):**

```lm2
text.regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5845) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5845)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b523b38bdc60c7ce"></a>
## `pcre2_serialize_encode_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @@pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `int32_t` | Number of compiled pattern objects to restore or serialize. † |
| `arg3` | `@@uint8_t` | Receives the allocated serialized-pattern byte buffer. † |
| `arg4` | `@size_t` | Receives the serialized buffer length in bytes. † |
| `arg5` | `@pcre2_general_context_16` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_encode_16 ( const pcre2_code_16 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_16 * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_encode_16`](../text.lm2#L5772):**

```lm2
text.regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5759) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5759)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_9db43266f8f56392"></a>
## `pcre2_serialize_encode_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @@pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `int32_t` | Number of compiled pattern objects to restore or serialize. † |
| `arg3` | `@@uint8_t` | Receives the allocated serialized-pattern byte buffer. † |
| `arg4` | `@size_t` | Receives the serialized buffer length in bytes. † |
| `arg5` | `@pcre2_general_context_32` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_encode_32 ( const pcre2_code_32 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_32 * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_encode_32`](../text.lm2#L5790):**

```lm2
text.regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5777) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5777)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fa7af196a68e328e"></a>
## `pcre2_serialize_encode_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @@pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `int32_t` | Number of compiled pattern objects to restore or serialize. † |
| `arg3` | `@@uint8_t` | Receives the allocated serialized-pattern byte buffer. † |
| `arg4` | `@size_t` | Receives the serialized buffer length in bytes. † |
| `arg5` | `@pcre2_general_context_8` | PCRE2 memory-allocation context shared by pattern and matching objects. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_encode_8 ( const pcre2_code_8 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_8 * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_encode_8`](../text.lm2#L5808):**

```lm2
text.regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5795) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5795)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_54f0993615cc77d7"></a>
## `pcre2_serialize_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint8_t` | Serialized-pattern buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_serialize_free_16 ( uint8_t * )
```

**Native result:** `void`.

**Call shape [`pcre2_serialize_free_16`](../text.lm2#L6672):**

```lm2
text.regex\pcre2\pcre2_serialize_free_16(input_arg1)
```

**C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_cd6722dc66e2c4c6"></a>
## `pcre2_serialize_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint8_t` | Serialized-pattern buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_serialize_free_32 ( uint8_t * )
```

**Native result:** `void`.

**Call shape [`pcre2_serialize_free_32`](../text.lm2#L6677):**

```lm2
text.regex\pcre2\pcre2_serialize_free_32(input_arg1)
```

**C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_bd08d594f3e2c9dc"></a>
## `pcre2_serialize_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint8_t` | Serialized-pattern buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_serialize_free_8 ( uint8_t * )
```

**Native result:** `void`.

**Call shape [`pcre2_serialize_free_8`](../text.lm2#L6682):**

```lm2
text.regex\pcre2\pcre2_serialize_free_8(input_arg1)
```

**C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4abaa1f556bf9e84"></a>
## `pcre2_serialize_get_number_of_codes_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @uint8_t` | Serialized PCRE2 pattern data to decode or inspect. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_get_number_of_codes_16 ( const uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_get_number_of_codes_16`](../text.lm2#L3938):**

```lm2
text.regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
```

**C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_55124a7b663ef95b"></a>
## `pcre2_serialize_get_number_of_codes_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @uint8_t` | Serialized PCRE2 pattern data to decode or inspect. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_get_number_of_codes_32 ( const uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_get_number_of_codes_32`](../text.lm2#L3943):**

```lm2
text.regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
```

**C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5be393a8d5a237f2"></a>
## `pcre2_serialize_get_number_of_codes_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @uint8_t` | Serialized PCRE2 pattern data to decode or inspect. † |

**LMX result type:** `int32_t`.

```c
extern int32_t pcre2_serialize_get_number_of_codes_8 ( const uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`pcre2_serialize_get_number_of_codes_8`](../text.lm2#L3948):**

```lm2
text.regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
```

<a id="worked-capi_5be393a8d5a237f2"></a>
**LMX example · `pcre2_serialize_get_number_of_codes_8`**

Compare the result of `pcre2_serialize_get_number_of_codes_8` with a threshold of 16, including the boundary.

```lm2
measured :int32_t text.regex\pcre2\pcre2_serialize_get_number_of_codes_8(inputUint8TPtr1)
atLeast16 :int (measured >= 16)
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_2c1f087327bb17f4"></a>
## `pcre2_set_bsr_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Backslash-R newline convention: Unicode line endings or the restricted CR/LF set. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_bsr_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_bsr_16`](../text.lm2#L4751):**

```lm2
text.regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1b376dcf3d3c24f7"></a>
## `pcre2_set_bsr_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Backslash-R newline convention: Unicode line endings or the restricted CR/LF set. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_bsr_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_bsr_32`](../text.lm2#L4837):**

```lm2
text.regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_51177eb04fdc1adc"></a>
## `pcre2_set_bsr_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Backslash-R newline convention: Unicode line endings or the restricted CR/LF set. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_bsr_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_bsr_8`](../text.lm2#L4923):**

```lm2
text.regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_02ba9a766bdc55ed"></a>
## `pcre2_set_callout_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_callout_16_arg2_callback` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_callout_block_16 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_callout_16`](../text.lm2#L5074):**

```lm2
text.regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5064) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5064)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_10f623aee4743407"></a>
## `pcre2_set_callout_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_callout_32_arg2_callback` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_callout_block_32 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_callout_32`](../text.lm2#L5190):**

```lm2
text.regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5180) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5180)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5db9064efa15c4e3"></a>
## `pcre2_set_callout_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_callout_8_arg2_callback` | Application callback used by the selected regular-expression operation. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_callout_block_8 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_callout_8`](../text.lm2#L5306):**

```lm2
text.regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5296) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5296)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_2ce744dd1339bb18"></a>
## `pcre2_set_character_tables_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `const: @uint8_t` | Character-class tables used by PCRE2 compilation or matching. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_character_tables_16 ( pcre2_compile_context_16 * , const uint8_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_character_tables_16`](../text.lm2#L4707):**

```lm2
text.regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4700) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4700)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_504a111d5c19073b"></a>
## `pcre2_set_character_tables_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `const: @uint8_t` | Character-class tables used by PCRE2 compilation or matching. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_character_tables_32 ( pcre2_compile_context_32 * , const uint8_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_character_tables_32`](../text.lm2#L4793):**

```lm2
text.regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4786) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4786)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b410c9463e5d7bb5"></a>
## `pcre2_set_character_tables_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `const: @uint8_t` | Character-class tables used by PCRE2 compilation or matching. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_character_tables_8 ( pcre2_compile_context_8 * , const uint8_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_character_tables_8`](../text.lm2#L4879):**

```lm2
text.regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4872) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4872)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8cf90c6e6a68c0d6"></a>
## `pcre2_set_compile_extra_options_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_compile_extra_options_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_compile_extra_options_16`](../text.lm2#L4757):**

```lm2
text.regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b96156a6938dd580"></a>
## `pcre2_set_compile_extra_options_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_compile_extra_options_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_compile_extra_options_32`](../text.lm2#L4843):**

```lm2
text.regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5db72d22ae77a968"></a>
## `pcre2_set_compile_extra_options_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Option flags configuring the selected PCRE2 operation. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_compile_extra_options_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_compile_extra_options_8`](../text.lm2#L4929):**

```lm2
text.regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_7c49024b02f75c18"></a>
## `pcre2_set_compile_recursion_guard_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `pcre2_set_compile_recursion_guard_16_arg2_callback` | Callback used to guard regular-expression compilation recursion. † |
| `arg3` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_compile_recursion_guard_16 ( pcre2_compile_context_16 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_compile_recursion_guard_16`](../text.lm2#L4721):**

```lm2
text.regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4712) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4712)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_00da55609757d16b"></a>
## `pcre2_set_compile_recursion_guard_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `pcre2_set_compile_recursion_guard_32_arg2_callback` | Callback used to guard regular-expression compilation recursion. † |
| `arg3` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_compile_recursion_guard_32 ( pcre2_compile_context_32 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_compile_recursion_guard_32`](../text.lm2#L4807):**

```lm2
text.regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4798) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4798)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_171ccba2d2d648fa"></a>
## `pcre2_set_compile_recursion_guard_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `pcre2_set_compile_recursion_guard_8_arg2_callback` | Callback used to guard regular-expression compilation recursion. † |
| `arg3` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_compile_recursion_guard_8 ( pcre2_compile_context_8 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_compile_recursion_guard_8`](../text.lm2#L4893):**

```lm2
text.regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4884) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4884)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_82f6e1d20a01ac7a"></a>
## `pcre2_set_depth_limit_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on the matcher recursion/backtracking depth. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_depth_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_depth_limit_16`](../text.lm2#L5144):**

```lm2
text.regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c81c8ea31f2d5c30"></a>
## `pcre2_set_depth_limit_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on the matcher recursion/backtracking depth. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_depth_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_depth_limit_32`](../text.lm2#L5260):**

```lm2
text.regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a36432fba8576e64"></a>
## `pcre2_set_depth_limit_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on the matcher recursion/backtracking depth. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_depth_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_depth_limit_8`](../text.lm2#L5376):**

```lm2
text.regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e8bfcb648a150cda"></a>
## `pcre2_set_glob_escape_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |
| `arg2` | `uint32_t` | Character used to escape glob metacharacters during conversion. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_glob_escape_16 ( pcre2_convert_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_glob_escape_16`](../text.lm2#L4966):**

```lm2
text.regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4958) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4958)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_72d26c6c40b6ee52"></a>
## `pcre2_set_glob_escape_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |
| `arg2` | `uint32_t` | Character used to escape glob metacharacters during conversion. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_glob_escape_32 ( pcre2_convert_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_glob_escape_32`](../text.lm2#L4986):**

```lm2
text.regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4978) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4978)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4e9c579ee234a994"></a>
## `pcre2_set_glob_escape_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |
| `arg2` | `uint32_t` | Character used to escape glob metacharacters during conversion. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_glob_escape_8 ( pcre2_convert_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_glob_escape_8`](../text.lm2#L5006):**

```lm2
text.regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4998) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4998)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_33a6f348bdcac3c0"></a>
## `pcre2_set_glob_separator_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |
| `arg2` | `uint32_t` | Path-separator character recognized during glob conversion. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_glob_separator_16 ( pcre2_convert_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_glob_separator_16`](../text.lm2#L4973):**

```lm2
text.regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4958) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4958)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_6be380eb3494045b"></a>
## `pcre2_set_glob_separator_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |
| `arg2` | `uint32_t` | Path-separator character recognized during glob conversion. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_glob_separator_32 ( pcre2_convert_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_glob_separator_32`](../text.lm2#L4993):**

```lm2
text.regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4978) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4978)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1ffeba5c212f82b8"></a>
## `pcre2_set_glob_separator_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. † |
| `arg2` | `uint32_t` | Path-separator character recognized during glob conversion. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_glob_separator_8 ( pcre2_convert_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_glob_separator_8`](../text.lm2#L5013):**

```lm2
text.regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4998) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4998)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_45c276d37e79eeb7"></a>
## `pcre2_set_heap_limit_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on heap memory used by the matcher. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_heap_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_heap_limit_16`](../text.lm2#L5150):**

```lm2
text.regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1ced021471262bf0"></a>
## `pcre2_set_heap_limit_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on heap memory used by the matcher. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_heap_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_heap_limit_32`](../text.lm2#L5266):**

```lm2
text.regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_569b3ecf5fe62978"></a>
## `pcre2_set_heap_limit_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on heap memory used by the matcher. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_heap_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_heap_limit_8`](../text.lm2#L5382):**

```lm2
text.regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
```

<a id="worked-capi_569b3ecf5fe62978"></a>
**LMX example · `pcre2_set_heap_limit_8`**

Compare the result of `pcre2_set_heap_limit_8` with a reference value `expected` of the same type.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_heap_limit_8(inputPcre2MatchContext81 inputUint32T2)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_14792b80377258ca"></a>
## `pcre2_set_match_limit_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on regular-expression matching work. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_match_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_match_limit_16`](../text.lm2#L5156):**

```lm2
text.regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_794add0796a1f9f4"></a>
## `pcre2_set_match_limit_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on regular-expression matching work. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_match_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_match_limit_32`](../text.lm2#L5272):**

```lm2
text.regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_dafba33fdb91c090"></a>
## `pcre2_set_match_limit_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Limit on regular-expression matching work. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_match_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_match_limit_8`](../text.lm2#L5388):**

```lm2
text.regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
```

<a id="worked-capi_dafba33fdb91c090"></a>
**LMX example · `pcre2_set_match_limit_8`**

Compare the result of `pcre2_set_match_limit_8` with a reference value `expected` of the same type.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_match_limit_8(inputPcre2MatchContext81 inputUint32T2)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_46396bbee494de13"></a>
## `pcre2_set_max_pattern_compiled_length_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `size_t` | Maximum permitted size of the compiled-pattern allocation in bytes. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_pattern_compiled_length_16 ( pcre2_compile_context_16 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_pattern_compiled_length_16`](../text.lm2#L4733):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4726) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4726)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c07865cc50c58035"></a>
## `pcre2_set_max_pattern_compiled_length_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `size_t` | Maximum permitted size of the compiled-pattern allocation in bytes. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_pattern_compiled_length_32 ( pcre2_compile_context_32 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_pattern_compiled_length_32`](../text.lm2#L4819):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4812) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4812)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fa16763d5afd7f24"></a>
## `pcre2_set_max_pattern_compiled_length_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `size_t` | Maximum permitted size of the compiled-pattern allocation in bytes. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_pattern_compiled_length_8 ( pcre2_compile_context_8 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_pattern_compiled_length_8`](../text.lm2#L4905):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4898) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4898)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a2a88fc9cc3fd632"></a>
## `pcre2_set_max_pattern_length_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `size_t` | Maximum permitted input-pattern length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_pattern_length_16 ( pcre2_compile_context_16 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_pattern_length_16`](../text.lm2#L4739):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4726) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4726)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_39f4b92ab13ecde5"></a>
## `pcre2_set_max_pattern_length_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `size_t` | Maximum permitted input-pattern length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_pattern_length_32 ( pcre2_compile_context_32 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_pattern_length_32`](../text.lm2#L4825):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4812) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4812)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fe4106436edcfb85"></a>
## `pcre2_set_max_pattern_length_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `size_t` | Maximum permitted input-pattern length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_pattern_length_8 ( pcre2_compile_context_8 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_pattern_length_8`](../text.lm2#L4911):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
```

<a id="worked-capi_fe4106436edcfb85"></a>
**LMX example · `pcre2_set_max_pattern_length_8`**

Compare the result of `pcre2_set_max_pattern_length_8` with a reference value `expected` of the same type.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_max_pattern_length_8(inputPcre2CompileContext81 inputSizeT2)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4898) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4898)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b8d24bdae54aa26a"></a>
## `pcre2_set_max_varlookbehind_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Maximum character length allowed for variable-length lookbehind assertions. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_varlookbehind_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_varlookbehind_16`](../text.lm2#L4763):**

```lm2
text.regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_2d33ce8589818c03"></a>
## `pcre2_set_max_varlookbehind_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Maximum character length allowed for variable-length lookbehind assertions. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_varlookbehind_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_varlookbehind_32`](../text.lm2#L4849):**

```lm2
text.regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a15eda41dfadbae7"></a>
## `pcre2_set_max_varlookbehind_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Maximum character length allowed for variable-length lookbehind assertions. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_max_varlookbehind_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_max_varlookbehind_8`](../text.lm2#L4935):**

```lm2
text.regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d469bf36becdb391"></a>
## `pcre2_set_newline_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Newline convention used when compiling the pattern. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_newline_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_newline_16`](../text.lm2#L4769):**

```lm2
text.regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b76480aab98a0de0"></a>
## `pcre2_set_newline_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Newline convention used when compiling the pattern. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_newline_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_newline_32`](../text.lm2#L4855):**

```lm2
text.regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a6eaa0025eff2ac4"></a>
## `pcre2_set_newline_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Newline convention used when compiling the pattern. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_newline_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_newline_8`](../text.lm2#L4941):**

```lm2
text.regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_6dfa940c6957720b"></a>
## `pcre2_set_offset_limit_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `size_t` | Maximum subject offset at which an unanchored match may begin. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_offset_limit_16 ( pcre2_match_context_16 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_offset_limit_16`](../text.lm2#L5132):**

```lm2
text.regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5125) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5125)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_6072c4c59da81e91"></a>
## `pcre2_set_offset_limit_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `size_t` | Maximum subject offset at which an unanchored match may begin. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_offset_limit_32 ( pcre2_match_context_32 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_offset_limit_32`](../text.lm2#L5248):**

```lm2
text.regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5241) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5241)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5125e77efdfaabbe"></a>
## `pcre2_set_offset_limit_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `size_t` | Maximum subject offset at which an unanchored match may begin. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_offset_limit_8 ( pcre2_match_context_8 * , size_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_offset_limit_8`](../text.lm2#L5364):**

```lm2
text.regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5357) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5357)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5c1425a8eee330c2"></a>
## `pcre2_set_optimize_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Optimization directive enabling or disabling the selected compile-time optimization. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_optimize_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_optimize_16`](../text.lm2#L4775):**

```lm2
text.regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_ee2e2b1a5350d0a9"></a>
## `pcre2_set_optimize_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Optimization directive enabling or disabling the selected compile-time optimization. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_optimize_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_optimize_32`](../text.lm2#L4861):**

```lm2
text.regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b9774b62f24ac7ec"></a>
## `pcre2_set_optimize_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Optimization directive enabling or disabling the selected compile-time optimization. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_optimize_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_optimize_8`](../text.lm2#L4947):**

```lm2
text.regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a3170051d96fe7dd"></a>
## `pcre2_set_parens_nest_limit_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Limit on the nesting depth of parentheses in a pattern. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_parens_nest_limit_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_parens_nest_limit_16`](../text.lm2#L4781):**

```lm2
text.regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_4e5f79af61dc4905"></a>
## `pcre2_set_parens_nest_limit_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Limit on the nesting depth of parentheses in a pattern. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_parens_nest_limit_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_parens_nest_limit_32`](../text.lm2#L4867):**

```lm2
text.regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5cebbb5a17e0bdd2"></a>
## `pcre2_set_parens_nest_limit_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Settings used when compiling a regular-expression pattern. † |
| `arg2` | `uint32_t` | Limit on the nesting depth of parentheses in a pattern. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_parens_nest_limit_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_parens_nest_limit_8`](../text.lm2#L4953):**

```lm2
text.regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_abe4afda64af5b17"></a>
## `pcre2_set_recursion_limit_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Matching-depth limit configured through the legacy recursion-limit interface. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_recursion_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_recursion_limit_16`](../text.lm2#L5162):**

```lm2
text.regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_1356946083cc0d04"></a>
## `pcre2_set_recursion_limit_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Matching-depth limit configured through the legacy recursion-limit interface. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_recursion_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_recursion_limit_32`](../text.lm2#L5278):**

```lm2
text.regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_da82d771a2606a25"></a>
## `pcre2_set_recursion_limit_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `uint32_t` | Matching-depth limit configured through the legacy recursion-limit interface. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_recursion_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Call shape [`pcre2_set_recursion_limit_8`](../text.lm2#L5394):**

```lm2
text.regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
```

**C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_168593367d986178"></a>
## `pcre2_set_recursion_memory_management_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_recursion_memory_management_16_arg2_callback` | Custom allocation callback for PCRE2 objects. † |
| `arg3` | `pcre2_set_recursion_memory_management_16_arg3_callback` | Custom release callback for PCRE2 objects. † |
| `arg4` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_recursion_memory_management_16 ( pcre2_match_context_16 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_recursion_memory_management_16`](../text.lm2#L5090):**

```lm2
text.regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5079) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5079)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a0809e546af8625a"></a>
## `pcre2_set_recursion_memory_management_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_recursion_memory_management_32_arg2_callback` | Custom allocation callback for PCRE2 objects. † |
| `arg3` | `pcre2_set_recursion_memory_management_32_arg3_callback` | Custom release callback for PCRE2 objects. † |
| `arg4` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_recursion_memory_management_32 ( pcre2_match_context_32 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_recursion_memory_management_32`](../text.lm2#L5206):**

```lm2
text.regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5195) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5195)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_554cb32a7f1ecb2d"></a>
## `pcre2_set_recursion_memory_management_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_recursion_memory_management_8_arg2_callback` | Custom allocation callback for PCRE2 objects. † |
| `arg3` | `pcre2_set_recursion_memory_management_8_arg3_callback` | Custom release callback for PCRE2 objects. † |
| `arg4` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_recursion_memory_management_8 ( pcre2_match_context_8 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_recursion_memory_management_8`](../text.lm2#L5322):**

```lm2
text.regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5311) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5311)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_6baf620022fe5e7e"></a>
## `pcre2_set_substitute_callout_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_substitute_callout_16_arg2_callback` | Callback used while substituting matched regular-expression text. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_substitute_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_substitute_callout_block_16 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_substitute_callout_16`](../text.lm2#L5105):**

```lm2
text.regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5095) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5095)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_281d863ab01039d5"></a>
## `pcre2_set_substitute_callout_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_substitute_callout_32_arg2_callback` | Callback used while substituting matched regular-expression text. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_substitute_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_substitute_callout_block_32 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_substitute_callout_32`](../text.lm2#L5221):**

```lm2
text.regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5211) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5211)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b56faff9bfddc8d7"></a>
## `pcre2_set_substitute_callout_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_substitute_callout_8_arg2_callback` | Callback used while substituting matched regular-expression text. † |
| `arg3` | `@` | Application context associated with the corresponding PCRE2 callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_substitute_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_substitute_callout_block_8 * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_substitute_callout_8`](../text.lm2#L5337):**

```lm2
text.regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_b56faff9bfddc8d7"></a>
**LMX example · `pcre2_set_substitute_callout_8`**

Compare the result of `pcre2_set_substitute_callout_8` with a reference value `expected` of the same type.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_substitute_callout_8(inputPcre2MatchContext81 inputPcre2SetSubstituteCallout8Arg2Callback2 arg3)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5327) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5327)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_7dae3ef705b226dc"></a>
## `pcre2_set_substitute_case_callout_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_substitute_case_callout_16_arg2_callback` | Callback performing case conversion of replacement text during substitution. † |
| `arg3` | `@` | Application context passed to the substitution case-conversion callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_substitute_case_callout_16 ( pcre2_match_context_16 * , size_t ( * ) ( PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t , int , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_substitute_case_callout_16`](../text.lm2#L5120):**

```lm2
text.regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5110) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5110)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_80d25dc5aaa66d68"></a>
## `pcre2_set_substitute_case_callout_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_substitute_case_callout_32_arg2_callback` | Callback performing case conversion of replacement text during substitution. † |
| `arg3` | `@` | Application context passed to the substitution case-conversion callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_substitute_case_callout_32 ( pcre2_match_context_32 * , size_t ( * ) ( PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t , int , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_substitute_case_callout_32`](../text.lm2#L5236):**

```lm2
text.regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5226) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5226)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8b6df1864a6ecf9f"></a>
## `pcre2_set_substitute_case_callout_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg2` | `pcre2_set_substitute_case_callout_8_arg2_callback` | Callback performing case conversion of replacement text during substitution. † |
| `arg3` | `@` | Application context passed to the substitution case-conversion callback. † |

**LMX result type:** `int`.

```c
extern int pcre2_set_substitute_case_callout_8 ( pcre2_match_context_8 * , size_t ( * ) ( PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t , int , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`pcre2_set_substitute_case_callout_8`](../text.lm2#L5352):**

```lm2
text.regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5342) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5342)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f92d64703d59b1df"></a>
## `pcre2_substitute_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR16` | Original subject text in which matches are replaced. † |
| `arg3` | `size_t` | Subject length in code units, or PCRE2_ZERO_TERMINATED. † |
| `arg4` | `size_t` | Starting match-search offset in subject code units. † |
| `arg5` | `uint32_t` | Matching and substitution flags selecting global replacement and replacement-text interpretation. † |
| `arg6` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_16` | Regular-expression matching settings, limits and callbacks. † |
| `arg8` | `PCRE2_SPTR16` | Replacement template containing literal text and supported capture references. † |
| `arg9` | `size_t` | Replacement-template length in code units, or PCRE2_ZERO_TERMINATED. † |
| `arg10` | `@PCRE2_UCHAR16` | Destination for the text produced by substitution. † |
| `arg11` | `@size_t` | In/out output-buffer capacity and resulting text length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substitute_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substitute_16`](../text.lm2#L4258):**

```lm2
text.regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4233) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4233)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f48d9a1799dfcbba"></a>
## `pcre2_substitute_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR32` | Original subject text in which matches are replaced. † |
| `arg3` | `size_t` | Subject length in code units, or PCRE2_ZERO_TERMINATED. † |
| `arg4` | `size_t` | Starting match-search offset in subject code units. † |
| `arg5` | `uint32_t` | Matching and substitution flags selecting global replacement and replacement-text interpretation. † |
| `arg6` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_32` | Regular-expression matching settings, limits and callbacks. † |
| `arg8` | `PCRE2_SPTR32` | Replacement template containing literal text and supported capture references. † |
| `arg9` | `size_t` | Replacement-template length in code units, or PCRE2_ZERO_TERMINATED. † |
| `arg10` | `@PCRE2_UCHAR32` | Destination for the text produced by substitution. † |
| `arg11` | `@size_t` | In/out output-buffer capacity and resulting text length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substitute_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substitute_32`](../text.lm2#L4445):**

```lm2
text.regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4420) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4420)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5d1f97bc7ea3ac38"></a>
## `pcre2_substitute_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR8` | Original subject text in which matches are replaced. † |
| `arg3` | `size_t` | Subject length in code units, or PCRE2_ZERO_TERMINATED. † |
| `arg4` | `size_t` | Starting match-search offset in subject code units. † |
| `arg5` | `uint32_t` | Matching and substitution flags selecting global replacement and replacement-text interpretation. † |
| `arg6` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg7` | `@pcre2_match_context_8` | Regular-expression matching settings, limits and callbacks. † |
| `arg8` | `PCRE2_SPTR8` | Replacement template containing literal text and supported capture references. † |
| `arg9` | `size_t` | Replacement-template length in code units, or PCRE2_ZERO_TERMINATED. † |
| `arg10` | `@PCRE2_UCHAR8` | Destination for the text produced by substitution. † |
| `arg11` | `@size_t` | In/out output-buffer capacity and resulting text length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substitute_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substitute_8`](../text.lm2#L4568):**

```lm2
text.regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4543) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4543)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3807a4a261b55a6b"></a>
## `pcre2_substring_copy_byname_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR16` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@PCRE2_UCHAR16` | Caller-provided destination for the captured substring and terminating zero. † |
| `arg4` | `@size_t` | In/out destination capacity and copied substring length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_copy_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_copy_byname_16`](../text.lm2#L5410):**

```lm2
text.regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5399) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5399)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d5331cf0ca2f3616"></a>
## `pcre2_substring_copy_byname_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR32` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@PCRE2_UCHAR32` | Caller-provided destination for the captured substring and terminating zero. † |
| `arg4` | `@size_t` | In/out destination capacity and copied substring length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_copy_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_copy_byname_32`](../text.lm2#L5530):**

```lm2
text.regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5519) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5519)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a4f866ea8ba60944"></a>
## `pcre2_substring_copy_byname_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR8` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@PCRE2_UCHAR8` | Caller-provided destination for the captured substring and terminating zero. † |
| `arg4` | `@size_t` | In/out destination capacity and copied substring length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_copy_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_copy_byname_8`](../text.lm2#L5650):**

```lm2
text.regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5639) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5639)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e1566c08f86181d6"></a>
## `pcre2_substring_copy_bynumber_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@PCRE2_UCHAR16` | Caller-provided destination for the captured substring and terminating zero. † |
| `arg4` | `@size_t` | In/out destination capacity and copied substring length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_copy_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_copy_bynumber_16`](../text.lm2#L5484):**

```lm2
text.regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5473) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5473)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3608bcaf42ce5134"></a>
## `pcre2_substring_copy_bynumber_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@PCRE2_UCHAR32` | Caller-provided destination for the captured substring and terminating zero. † |
| `arg4` | `@size_t` | In/out destination capacity and copied substring length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_copy_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_copy_bynumber_32`](../text.lm2#L5604):**

```lm2
text.regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5593) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5593)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a3f471d54fc24def"></a>
## `pcre2_substring_copy_bynumber_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@PCRE2_UCHAR8` | Caller-provided destination for the captured substring and terminating zero. † |
| `arg4` | `@size_t` | In/out destination capacity and copied substring length, measured in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_copy_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_copy_bynumber_8`](../text.lm2#L5724):**

```lm2
text.regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5713) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5713)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5bc49f0e72b37529"></a>
## `pcre2_substring_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR16` | Captured-substring buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_substring_free_16 ( PCRE2_UCHAR16 * )
```

**Native result:** `void`.

**Call shape [`pcre2_substring_free_16`](../text.lm2#L5987):**

```lm2
text.regex\pcre2\pcre2_substring_free_16(input_arg1)
```

**C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5978) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5978)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_31c4dc301f4cbaaa"></a>
## `pcre2_substring_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR32` | Captured-substring buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_substring_free_32 ( PCRE2_UCHAR32 * )
```

**Native result:** `void`.

**Call shape [`pcre2_substring_free_32`](../text.lm2#L6001):**

```lm2
text.regex\pcre2\pcre2_substring_free_32(input_arg1)
```

**C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5992) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5992)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_cb5479e8508abe69"></a>
## `pcre2_substring_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR8` | Captured-substring buffer allocated by PCRE2 to release. † |

```c
extern void pcre2_substring_free_8 ( PCRE2_UCHAR8 * )
```

**Native result:** `void`.

**Call shape [`pcre2_substring_free_8`](../text.lm2#L6015):**

```lm2
text.regex\pcre2\pcre2_substring_free_8(input_arg1)
```

**C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6006) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6006)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5e33f43f7d1e4681"></a>
## `pcre2_substring_get_byname_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR16` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@@PCRE2_UCHAR16` | Receives an allocated copy of the captured substring. † |
| `arg4` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_get_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_get_byname_16`](../text.lm2#L5426):**

```lm2
text.regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5415) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5415)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_c5cddd326851ac8e"></a>
## `pcre2_substring_get_byname_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR32` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@@PCRE2_UCHAR32` | Receives an allocated copy of the captured substring. † |
| `arg4` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_get_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_get_byname_32`](../text.lm2#L5546):**

```lm2
text.regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5535) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5535)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b585d7098e0a70dd"></a>
## `pcre2_substring_get_byname_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR8` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@@PCRE2_UCHAR8` | Receives an allocated copy of the captured substring. † |
| `arg4` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_get_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_get_byname_8`](../text.lm2#L5666):**

```lm2
text.regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5655) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5655)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_841a4c19245ba892"></a>
## `pcre2_substring_get_bynumber_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@@PCRE2_UCHAR16` | Receives an allocated copy of the captured substring. † |
| `arg4` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_get_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_get_bynumber_16`](../text.lm2#L5500):**

```lm2
text.regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5489) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5489)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5ec9b376899c8225"></a>
## `pcre2_substring_get_bynumber_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@@PCRE2_UCHAR32` | Receives an allocated copy of the captured substring. † |
| `arg4` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_get_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_get_bynumber_32`](../text.lm2#L5620):**

```lm2
text.regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5609) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5609)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_7a4b30dc312aed89"></a>
## `pcre2_substring_get_bynumber_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@@PCRE2_UCHAR8` | Receives an allocated copy of the captured substring. † |
| `arg4` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_get_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * * , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_get_bynumber_8`](../text.lm2#L5740):**

```lm2
text.regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5729) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5729)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_7d76d439a0e19678"></a>
## `pcre2_substring_length_byname_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR16` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_length_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_length_byname_16`](../text.lm2#L5440):**

```lm2
text.regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5431) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5431)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_e37280549006a58e"></a>
## `pcre2_substring_length_byname_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR32` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_length_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_length_byname_32`](../text.lm2#L5560):**

```lm2
text.regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5551) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5551)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_fce6817944f28434"></a>
## `pcre2_substring_length_byname_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `PCRE2_SPTR8` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_length_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_length_byname_8`](../text.lm2#L5680):**

```lm2
text.regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5671) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5671)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_d99f5ed7a5a81aa9"></a>
## `pcre2_substring_length_bynumber_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_length_bynumber_16 ( pcre2_match_data_16 * , uint32_t , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_length_bynumber_16`](../text.lm2#L5514):**

```lm2
text.regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5505) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5505)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_f267963bd4c30e57"></a>
## `pcre2_substring_length_bynumber_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_length_bynumber_32 ( pcre2_match_data_32 * , uint32_t , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_length_bynumber_32`](../text.lm2#L5634):**

```lm2
text.regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5625) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5625)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8a46bb01cf6154b9"></a>
## `pcre2_substring_length_bynumber_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `uint32_t` | Capture-group number, with zero selecting the complete match. † |
| `arg3` | `@size_t` | Receives the captured substring length in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_length_bynumber_8 ( pcre2_match_data_8 * , uint32_t , size_t * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_length_bynumber_8`](../text.lm2#L5754):**

```lm2
text.regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5745) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5745)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a19591ba2f237819"></a>
## `pcre2_substring_list_free_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@@PCRE2_UCHAR16` | Allocated list of captured-substring copies to release. † |

```c
extern void pcre2_substring_list_free_16 ( PCRE2_UCHAR16 * * )
```

**Native result:** `void`.

**Call shape [`pcre2_substring_list_free_16`](../text.lm2#L6633):**

```lm2
text.regex\pcre2\pcre2_substring_list_free_16(input_arg1)
```

**C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6629) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6629)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_0626167113d2d90c"></a>
## `pcre2_substring_list_free_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@@PCRE2_UCHAR32` | Allocated list of captured-substring copies to release. † |

```c
extern void pcre2_substring_list_free_32 ( PCRE2_UCHAR32 * * )
```

**Native result:** `void`.

**Call shape [`pcre2_substring_list_free_32`](../text.lm2#L6642):**

```lm2
text.regex\pcre2\pcre2_substring_list_free_32(input_arg1)
```

**C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6638) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6638)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_a149898277a4b1a4"></a>
## `pcre2_substring_list_free_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@@PCRE2_UCHAR8` | Allocated list of captured-substring copies to release. † |

```c
extern void pcre2_substring_list_free_8 ( PCRE2_UCHAR8 * * )
```

**Native result:** `void`.

**Call shape [`pcre2_substring_list_free_8`](../text.lm2#L6651):**

```lm2
text.regex\pcre2\pcre2_substring_list_free_8(input_arg1)
```

**C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6647) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:6647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6647)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_3d8c599a769a8771"></a>
## `pcre2_substring_list_get_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `@@@PCRE2_UCHAR16` | Receives an allocated array of pointers to captured-substring copies. † |
| `arg3` | `@@size_t` | Receives the corresponding array of substring lengths in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_list_get_16 ( pcre2_match_data_16 * , PCRE2_UCHAR16 * * * , size_t * * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_list_get_16`](../text.lm2#L5454):**

```lm2
text.regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5445) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5445)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b85e59a90130615c"></a>
## `pcre2_substring_list_get_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `@@@PCRE2_UCHAR32` | Receives an allocated array of pointers to captured-substring copies. † |
| `arg3` | `@@size_t` | Receives the corresponding array of substring lengths in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_list_get_32 ( pcre2_match_data_32 * , PCRE2_UCHAR32 * * * , size_t * * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_list_get_32`](../text.lm2#L5574):**

```lm2
text.regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5565) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5565)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_b855e573d6688b59"></a>
## `pcre2_substring_list_get_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Regular-expression match results, including captured-substring offsets. † |
| `arg2` | `@@@PCRE2_UCHAR8` | Receives an allocated array of pointers to captured-substring copies. † |
| `arg3` | `@@size_t` | Receives the corresponding array of substring lengths in code units. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_list_get_8 ( pcre2_match_data_8 * , PCRE2_UCHAR8 * * * , size_t * * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_list_get_8`](../text.lm2#L5694):**

```lm2
text.regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5685) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5685)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_8b5bc2b010b24bf9"></a>
## `pcre2_substring_nametable_scan_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR16` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@PCRE2_SPTR16` | Receives the first name-table entry matching the requested capture name. † |
| `arg4` | `@PCRE2_SPTR16` | Receives the last name-table entry matching the requested capture name. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_nametable_scan_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , PCRE2_SPTR16 * , PCRE2_SPTR16 * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_nametable_scan_16`](../text.lm2#L4203):**

```lm2
text.regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4193) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4193)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5b23088b2c07b1ad"></a>
## `pcre2_substring_nametable_scan_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR32` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@PCRE2_SPTR32` | Receives the first name-table entry matching the requested capture name. † |
| `arg4` | `@PCRE2_SPTR32` | Receives the last name-table entry matching the requested capture name. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_nametable_scan_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , PCRE2_SPTR32 * , PCRE2_SPTR32 * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_nametable_scan_32`](../text.lm2#L4358):**

```lm2
text.regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4348) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4348)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_df927dc471012952"></a>
## `pcre2_substring_nametable_scan_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR8` | Name of the captured group to locate in the pattern or match result. † |
| `arg3` | `@PCRE2_SPTR8` | Receives the first name-table entry matching the requested capture name. † |
| `arg4` | `@PCRE2_SPTR8` | Receives the last name-table entry matching the requested capture name. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_nametable_scan_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , PCRE2_SPTR8 * , PCRE2_SPTR8 * )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_nametable_scan_8`](../text.lm2#L4513):**

```lm2
text.regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4503) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4503)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_57188f2bc4aeaa7c"></a>
## `pcre2_substring_number_from_name_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR16` | Name of the captured group to locate in the pattern or match result. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_number_from_name_16 ( const pcre2_code_16 * , PCRE2_SPTR16 )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_number_from_name_16`](../text.lm2#L4188):**

```lm2
text.regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
```

**C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

Source: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4181) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4181)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_aeed4339fcea3814"></a>
## `pcre2_substring_number_from_name_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR32` | Name of the captured group to locate in the pattern or match result. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_number_from_name_32 ( const pcre2_code_32 * , PCRE2_SPTR32 )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_number_from_name_32`](../text.lm2#L4343):**

```lm2
text.regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
```

**C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

Source: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4336) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4336)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_5cae0161a2c56c27"></a>
## `pcre2_substring_number_from_name_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Compiled regular-expression pattern. † |
| `arg2` | `PCRE2_SPTR8` | Name of the captured group to locate in the pattern or match result. † |

**LMX result type:** `int`.

```c
extern int pcre2_substring_number_from_name_8 ( const pcre2_code_8 * , PCRE2_SPTR8 )
```

**Native result:** `int`.

**Call shape [`pcre2_substring_number_from_name_8`](../text.lm2#L4498):**

```lm2
text.regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
```

<a id="worked-capi_5cae0161a2c56c27"></a>
**LMX example · `pcre2_substring_number_from_name_8`**

A capture group in the regular expression has a unique name. Look up its number to retrieve the match later.

```lm2
int:
    groupNumber := text.regex\pcre2\pcre2_substring_number_from_name_8(pattern groupName)
    found := groupNumber > 0
```

A positive result is the group number. A missing name or a name shared by different group numbers yields a negative error code.

**C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

Source: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4491) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=en#line-881) · [LMX adapter: text.lm2:4491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4491)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)
