# Regular expressions

Regular expressions — the PCRE2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\regex`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PCRE2 | [Help](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3631) | Compile and match regular expressions with explicit match contexts, match-data storage and code-unit width. |

## Contents

- [Pattern preparation](#purpose-patterns)
- [Searching and matching](#purpose-matching)
- [Replacement and splitting](#purpose-replacement)
- [Contexts, memory and diagnostics](#purpose-resources)

<a id="purpose-patterns"></a>
## Pattern preparation

PCRE2 compiles a pattern with selected options. Suffixes _8, _16 and _32 specify code-unit width; a compile context configures syntax, character tables and limits.

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In pcre2_compile: arg1 is the pattern, arg2 its length in code units, and arg3 compile flags. The _8/_16/_32 suffix specifies code-unit width. |
| `arg4`, `arg5`, `arg6` | In pcre2_compile: arg4 receives the error code, arg5 the error position, and arg6 is the compile context. Context create/copy/free takes the corresponding general/compile context as arg1. |
| `arg1`, `arg2`, `arg3` | Pattern_info takes code, a property code and result storage (arg1–3); config takes a property code and result storage (arg1/arg2). Jit_compile takes code and flags; match_data_create_from_pattern takes code and a general context. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6` | Pattern_convert takes a source pattern, length and flags (arg1–3), returns the converted pattern and length through arg4/arg5, and uses arg6 as its convert context. Set_* takes a compile context and a setting or callback. |

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L3714)

  **Call shape [`pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L3714):**

  ```lm2
  text\regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fc5693ebe692ac93).

- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L3754)

  **Call shape [`pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L3754):**

  ```lm2
  text\regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ce1271ec749975fd).

- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L3794)

  **Call shape [`pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L3794):**

  ```lm2
  text\regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3b42b079f6eddae4).

- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5784)

  **Call shape [`pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5784):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6ede87d66fae9b64).

- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5802)

  **Call shape [`pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5802):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_68066e09cc1fb0a9).

- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5820)

  **Call shape [`pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5820):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f6da28bd15752f43).

- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5910)

  **Call shape [`pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5910):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1c183883f0c6e9ab).

- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5969)

  **Call shape [`pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5969):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4a7b424a6c29ddcf).

- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6028)

  **Call shape [`pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6028):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd811deca7129799).

- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5792)

  **Call shape [`pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5792):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f424479c390a09fd).

- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5810)

  **Call shape [`pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5810):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171c2d389011cb72).

- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5828)

  **Call shape [`pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5828):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b712599bfae9ec0).

- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L4409)

  **Call shape [`pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L4409):**

  ```lm2
  text\regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf97f661c9b673d3).

- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L4415)

  **Call shape [`pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L4415):**

  ```lm2
  text\regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c4df4574e8800ee9).

- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L4421)

  **Call shape [`pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L4421):**

  ```lm2
  text\regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab92873387d05efc).

- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5714)

  **Call shape [`pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5714):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a43970af5c7b0ff4).

- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5728)

  **Call shape [`pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5728):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e6da2839c8eddf66).

- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L5742)

  **Call shape [`pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L5742):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1a6f2081b677227b).

- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4529)

  **Call shape [`pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4529):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d81d981a45a38bb0).

- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4541)

  **Call shape [`pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4541):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0d7c374e7d1e521).

- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4553)

  **Call shape [`pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4553):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_89a5671808c26ade).

- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L3971)

  **Call shape [`pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L3971):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d6c188e5237e52d5).

- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4052)

  **Call shape [`pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4052):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c30f2d594cbcce4d).

- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4339)

  **Call shape [`pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4339):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ac29cc71216764c1).

- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L3734)

  **Call shape [`pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L3734):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_03ea177f25055600).

- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L3774)

  **Call shape [`pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L3774):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0b2eb0eda85950fc).

- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L3814)

  **Call shape [`pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L3814):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db93798dad2d1afa).

- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L3929)

  **Call shape [`pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L3929):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b1f487807b4b552).

- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4148)

  **Call shape [`pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4148):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_70d1d05a90017579).

- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4327)

  **Call shape [`pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4327):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_26d6952b33da226d).

- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4597)

  **Call shape [`pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4597):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8cf90c6e6a68c0d6).

- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L4683)

  **Call shape [`pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L4683):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b96156a6938dd580).

- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L4769)

  **Call shape [`pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L4769):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db72d22ae77a968).

- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4567)

  **Call shape [`pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4567):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7c49024b02f75c18).

- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4653)

  **Call shape [`pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4653):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_00da55609757d16b).

- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4739)

  **Call shape [`pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4739):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171ccba2d2d648fa).

- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4633)

  **Call shape [`pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4633):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46396bbee494de13).

- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4719)

  **Call shape [`pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4719):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c07865cc50c58035).

- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4805)

  **Call shape [`pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4805):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa16763d5afd7f24).

- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4639)

  **Call shape [`pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4639):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a2a88fc9cc3fd632).

- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4725)

  **Call shape [`pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4725):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_39f4b92ab13ecde5).

- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4811)

  **Call shape [`pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4811):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe4106436edcfb85).

- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4609)

  **Call shape [`pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4609):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d469bf36becdb391).

- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L4695)

  **Call shape [`pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L4695):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b76480aab98a0de0).

- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L4781)

  **Call shape [`pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L4781):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a6eaa0025eff2ac4).

<a id="purpose-matching"></a>
## Searching and matching

Matching takes a compiled pattern, subject text and starting position. Match data stores offset pairs for the match and captures; regular and DFA algorithms have different capabilities.

### Matching contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_context_create, arg1 is the general context; for copy/free it is the match context. Set_match_limit takes the match context as arg1 and the match-step limit as arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6096)

  **Call shape [`pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6096):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c80c14c4047f59d).

- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6114)

  **Call shape [`pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6114):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72a8aaf16ee3b2a5).

- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6132)

  **Call shape [`pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6132):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aedf370eea21446c).

- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5928)

  **Call shape [`pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5928):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f7a9daeb558f5359).

- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5987)

  **Call shape [`pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5987):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b166d035b2561c5).

- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6046)

  **Call shape [`pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6046):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ff54efdcaca9aebf).

- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6104)

  **Call shape [`pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6104):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d26f31de42929b4e).

- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6122)

  **Call shape [`pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6122):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4506bb53eb73e0b).

- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6140)

  **Call shape [`pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6140):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8536afc82c33f39).

- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4993)

  **Call shape [`pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4993):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_14792b80377258ca).

- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5106)

  **Call shape [`pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5106):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_794add0796a1f9f4).

- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5219)

  **Call shape [`pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5219):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dafba33fdb91c090).

### Match-result storage

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_data_create, arg1 is the offset-pair count and arg2 the general context. Free and size queries take match data as arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L6177)

  **Call shape [`pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L6177):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31f9dde6373f062a).

- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L6232)

  **Call shape [`pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L6232):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9be48b1f610321a3).

- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L6287)

  **Call shape [`pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L6287):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0782d567b04fc1e).

- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L6182)

  **Call shape [`pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L6182):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe43963ca63d16fb).

- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L6237)

  **Call shape [`pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L6237):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4253fa7b7444eed8).

- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L6292)

  **Call shape [`pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L6292):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_007a864eb88ddccb).

- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L4433)

  **Call shape [`pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L4433):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3e4f26e5505e1bb0).

- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L4445)

  **Call shape [`pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L4445):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aa4cbb0df275ac1c).

- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L4457)

  **Call shape [`pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L4457):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_af8adb9e1d0d062b).

- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L6195)

  **Call shape [`pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L6195):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f57df5c732d112f8).

- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L6250)

  **Call shape [`pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L6250):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_35e1b9b029977bc6).

- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L6305)

  **Call shape [`pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L6305):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2abd6f533f29fb9f).

### Finding matches

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For pcre2_match/dfa_match/jit_match: compiled code, subject, length, start offset and matching flags. Length/offset is measured in code units. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 is match data for results; arg7 is the match context. For dfa_match, arg8/arg9 additionally supplies an integer workspace and its element count. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L3840)

  **Call shape [`pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L3840):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9053470de16475e8).

- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4108)

  **Call shape [`pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4108):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9ead8ddccc6541ea).

- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4208)

  **Call shape [`pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4208):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bdcda5bdfa8e25f2).

- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L3878)

  **Call shape [`pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L3878):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b198d646232f63cc).

- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4029)

  **Call shape [`pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4029):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d119ea276cb4c71e).

- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4258)

  **Call shape [`pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4258):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa5c930b1ba20fd6).

- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L3889)

  **Call shape [`pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L3889):**

  ```lm2
  text\regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4802d4b577d9b13c).

- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4040)

  **Call shape [`pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4040):**

  ```lm2
  text\regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e021647bff5e6038).

- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4269)

  **Call shape [`pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4269):**

  ```lm2
  text\regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a39a9d24fd51cd9).

- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5357)

  **Call shape [`pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5357):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_609165445f4a6786).

- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5477)

  **Call shape [`pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5477):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8f55d62929f15da6).

- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5597)

  **Call shape [`pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5597):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_973b8559d04fec29).

- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4357)

  **Call shape [`pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4357):**

  ```lm2
  text\regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2posix.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_851a4064028b0379).

### Named groups

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For substring_*_byname, arg1 is match data and arg2 the group name; copy/get returns text through arg3 and length through arg4. Nametable_scan takes code/name and returns table-entry boundaries. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5253)

  **Call shape [`pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5253):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3807a4a261b55a6b).

- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5373)

  **Call shape [`pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5373):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5331cf0ca2f3616).

- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5493)

  **Call shape [`pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5493):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4f866ea8ba60944).

- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5269)

  **Call shape [`pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5269):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5e33f43f7d1e4681).

- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5389)

  **Call shape [`pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5389):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c5cddd326851ac8e).

- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5509)

  **Call shape [`pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5509):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b585d7098e0a70dd).

- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5283)

  **Call shape [`pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5283):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7d76d439a0e19678).

- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5403)

  **Call shape [`pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5403):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e37280549006a58e).

- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5523)

  **Call shape [`pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5523):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fce6817944f28434).

- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L3856)

  **Call shape [`pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L3856):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b5bc2b010b24bf9).

- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4164)

  **Call shape [`pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4164):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5b23088b2c07b1ad).

- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4224)

  **Call shape [`pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4224):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_df927dc471012952).

- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L3915)

  **Call shape [`pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L3915):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_57188f2bc4aeaa7c).

- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4134)

  **Call shape [`pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4134):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aeed4339fcea3814).

- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4236)

  **Call shape [`pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4236):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cae0161a2c56c27).

<a id="purpose-replacement"></a>
## Replacement and splitting

Substitute applies a pattern and produces replacement text in an output buffer. Substitution callbacks can inspect or modify processing; compare result length with destination capacity.

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | In pcre2_substitute, the first seven positions match pcre2_match: code, subject, length, start offset, flags, match data and match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | For pcre2_substitute, arg8/arg9 is the replacement string/length, arg10 the output buffer, and arg11 its input capacity/output length, in code units. |
| `arg1`, `arg2`, `arg3` | For set_substitute_*, arg1 is the match context, arg2 a substitution or case-conversion callback, and arg3 the user state passed to it. |

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4912)

  **Call shape [`pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4912):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6baf620022fe5e7e).

- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5039)

  **Call shape [`pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5039):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_281d863ab01039d5).

- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5152)

  **Call shape [`pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5152):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b56faff9bfddc8d7).

- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4940)

  **Call shape [`pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4940):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dae3ef705b226dc).

- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5053)

  **Call shape [`pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5053):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_80d25dc5aaa66d68).

- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5166)

  **Call shape [`pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5166):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b6df1864a6ecf9f).

- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L3959)

  **Call shape [`pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L3959):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f92d64703d59b1df).

- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4082)

  **Call shape [`pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4082):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f48d9a1799dfcbba).

- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4313)

  **Call shape [`pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4313):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5d1f97bc7ea3ac38).

<a id="purpose-resources"></a>
## Contexts, memory and diagnostics

Compiled code, match data, contexts and JIT stacks have separate creation and release operations. Names sharing a base but differing in width suffix perform the same task on different code units.

### Compiled patterns and information

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode takes a code array, count, byte/size outputs and general context (arg1–5); decode takes a destination array, count, bytes and context (arg1–4). |
| `arg1` | For code_copy/free, arg1 is a compiled pattern; for serialize_free/get_number_of_codes, it is the serialized bytes. |

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L3639)

  **Call shape [`pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L3639):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5e51d8f79f48ad7).

- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L3654)

  **Call shape [`pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L3654):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b19e64325a37c4d5).

- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L3669)

  **Call shape [`pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L3669):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab5e736f4b9173a3).

- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L3644)

  **Call shape [`pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L3644):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_60d83b46a3ef0d47).

- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L3659)

  **Call shape [`pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L3659):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_49be99c31e3dd2fb).

- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L3674)

  **Call shape [`pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L3674):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_24c9b02afbcaaca9).

- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L5756)

  **Call shape [`pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L5756):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46e8a35be165211a).

- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L5765)

  **Call shape [`pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L5765):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_40b5e2ab1649f6df).

- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L5774)

  **Call shape [`pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L5774):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3964b79b85194e22).

- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5631)

  **Call shape [`pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5631):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_291c7f85e888e7d4).

- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L5647)

  **Call shape [`pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L5647):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_07a8ced2dcb54985).

- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L5663)

  **Call shape [`pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L5663):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a294758c446da8b6).

- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L3989)

  **Call shape [`pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L3989):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b523b38bdc60c7ce).

- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L4007)

  **Call shape [`pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L4007):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9db43266f8f56392).

- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L4182)

  **Call shape [`pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L4182):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa7af196a68e328e).

- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L6326)

  **Call shape [`pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L6326):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_54f0993615cc77d7).

- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L6331)

  **Call shape [`pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L6331):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd6722dc66e2c4c6).

- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L6336)

  **Call shape [`pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L6336):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bd08d594f3e2c9dc).

- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L3684)

  **Call shape [`pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L3684):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4abaa1f556bf9e84).

- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L3689)

  **Call shape [`pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L3689):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_55124a7b663ef95b).

- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L3694)

  **Call shape [`pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L3694):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5be393a8d5a237f2).

### General contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For set_*, arg1 is the relevant compile/match/general context; following positions supply a setting or callback/state. General_context_create takes malloc, free and memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5838)

  **Call shape [`pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5838):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c8f4a4b0ecb9af2e).

- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5856)

  **Call shape [`pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5856):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f301af3c0591d962).

- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5874)

  **Call shape [`pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5874):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c21a470c62548377).

- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5919)

  **Call shape [`pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5919):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4ccce1012d31fcfc).

- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5978)

  **Call shape [`pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5978):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_453d425367a13a1a).

- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6037)

  **Call shape [`pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6037):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9a828a3da29ca1d5).

- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5846)

  **Call shape [`pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5846):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3c5000505480370b).

- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5864)

  **Call shape [`pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5864):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c94538699dc702c3).

- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5882)

  **Call shape [`pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5882):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_112c45e7cb14e47d).

- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5892)

  **Call shape [`pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5892):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a60d7dfb60bb9ee4).

- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5951)

  **Call shape [`pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5951):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf13c67d8d8923b3).

- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6010)

  **Call shape [`pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6010):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7341db1fe9601a44).

- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4371)

  **Call shape [`pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4371):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_48301d6027a1abf6).

- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4384)

  **Call shape [`pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4384):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a466018561340e4a).

- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4397)

  **Call shape [`pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4397):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_226c8e13d8ae6367).

- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5936)

  **Call shape [`pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5936):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da5ab2033dccfc94).

- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5995)

  **Call shape [`pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5995):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9d0e75e6688a9ecf).

- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6054)

  **Call shape [`pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6054):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e0b30ebb3a44a305).

- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L5901)

  **Call shape [`pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L5901):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51ddab3aa80e5f63).

- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L5960)

  **Call shape [`pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L5960):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a68a1a344d86b028).

- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L6019)

  **Call shape [`pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L6019):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dddf8a3369dd0416).

- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L4876)

  **Call shape [`pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L4876):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db8f7cc299f686dd).

- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L4887)

  **Call shape [`pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L4887):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1e2b5d517fa6141c).

- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L4898)

  **Call shape [`pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L4898):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_12460a7ecd699145).

- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4591)

  **Call shape [`pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4591):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2c1f087327bb17f4).

- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4677)

  **Call shape [`pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4677):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1b376dcf3d3c24f7).

- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4763)

  **Call shape [`pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4763):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51177eb04fdc1adc).

- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4926)

  **Call shape [`pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4926):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_02ba9a766bdc55ed).

- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5025)

  **Call shape [`pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5025):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_10f623aee4743407).

- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5138)

  **Call shape [`pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5138):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db9064efa15c4e3).

- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4579)

  **Call shape [`pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4579):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2ce744dd1339bb18).

- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4665)

  **Call shape [`pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4665):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_504a111d5c19073b).

- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L4751)

  **Call shape [`pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L4751):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b410c9463e5d7bb5).

- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4981)

  **Call shape [`pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4981):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_82f6e1d20a01ac7a).

- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5094)

  **Call shape [`pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5094):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c81c8ea31f2d5c30).

- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5207)

  **Call shape [`pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5207):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a36432fba8576e64).

- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L4823)

  **Call shape [`pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L4823):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e8bfcb648a150cda).

- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L4841)

  **Call shape [`pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L4841):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72d26c6c40b6ee52).

- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L4859)

  **Call shape [`pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L4859):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e9c579ee234a994).

- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L4829)

  **Call shape [`pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L4829):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_33a6f348bdcac3c0).

- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L4847)

  **Call shape [`pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L4847):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6be380eb3494045b).

- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L4865)

  **Call shape [`pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L4865):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ffeba5c212f82b8).

- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4987)

  **Call shape [`pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4987):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_45c276d37e79eeb7).

- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5100)

  **Call shape [`pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5100):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ced021471262bf0).

- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5213)

  **Call shape [`pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5213):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_569b3ecf5fe62978).

- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4603)

  **Call shape [`pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4603):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8d24bdae54aa26a).

- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L4689)

  **Call shape [`pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L4689):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2d33ce8589818c03).

- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L4775)

  **Call shape [`pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L4775):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a15eda41dfadbae7).

- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5011)

  **Call shape [`pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5011):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6dfa940c6957720b).

- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5124)

  **Call shape [`pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5124):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6072c4c59da81e91).

- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5237)

  **Call shape [`pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5237):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5125e77efdfaabbe).

- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4615)

  **Call shape [`pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4615):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5c1425a8eee330c2).

- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L4701)

  **Call shape [`pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L4701):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ee2e2b1a5350d0a9).

- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L4787)

  **Call shape [`pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L4787):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b9774b62f24ac7ec).

- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4621)

  **Call shape [`pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4621):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3170051d96fe7dd).

- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4707)

  **Call shape [`pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4707):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e5f79af61dc4905).

- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4793)

  **Call shape [`pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4793):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cebbb5a17e0bdd2).

- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4999)

  **Call shape [`pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4999):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_abe4afda64af5b17).

- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5112)

  **Call shape [`pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5112):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1356946083cc0d04).

- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5225)

  **Call shape [`pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5225):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da82d771a2606a25).

- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L4956)

  **Call shape [`pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L4956):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_168593367d986178).

- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5069)

  **Call shape [`pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5069):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a0809e546af8625a).

- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5182)

  **Call shape [`pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5182):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_554cb32a7f1ecb2d).

### JIT and stacks

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create takes initial/maximum capacity and a general context (arg1–3); jit_stack_assign takes a match context, stack-selection callback and its data. Jit_stack_free takes the stack as arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L5941)

  **Call shape [`pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L5941):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bcd903f217d76365).

- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6000)

  **Call shape [`pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6000):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6cbef90ba7e51dae).

- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L6059)

  **Call shape [`pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L6059):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_791a72767aac6626).

- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L4969)

  **Call shape [`pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L4969):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_88e5b928605ab3c2).

- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5082)

  **Call shape [`pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5082):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e4a157ebf31d94d8).

- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5195)

  **Call shape [`pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5195):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_042ea732ffa45a44).

- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5677)

  **Call shape [`pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5677):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3eed2abb33e53315).

- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5691)

  **Call shape [`pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5691):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_64745ce6073b2f0e).

- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5705)

  **Call shape [`pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5705):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_29b095b03953d6d6).

- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L6068)

  **Call shape [`pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L6068):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e96f89a816fa88ec).

- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L6077)

  **Call shape [`pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L6077):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_add64d96e0c115d4).

- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L6086)

  **Call shape [`pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L6086):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_870bfbc9073975bf).

### Callouts, substrings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber takes match data and group number, followed by result buffer/length. Callout_enumerate takes code, callback and data; get_error_message takes error code, buffer and capacity. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L3903)

  **Call shape [`pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L3903):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_23c1eb7aa47a22f9).

- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4122)

  **Call shape [`pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4122):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_47ed3fdbd3bbfa02).

- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4283)

  **Call shape [`pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4283):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6a832d44ea04d905).

- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4489)

  **Call shape [`pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4489):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dba1330896f79227).

- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4503)

  **Call shape [`pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4503):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_acae1add0e6be54e).

- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4517)

  **Call shape [`pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4517):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dcd9c4c451e897f).

- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L6150)

  **Call shape [`pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L6150):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d72c2899c9cd7dd4).

- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L6205)

  **Call shape [`pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L6205):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ca853e51a115403c).

- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L6260)

  **Call shape [`pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L6260):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ba8fef296d69bc66).

- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L6159)

  **Call shape [`pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L6159):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1f2a32b07aed4bd4).

- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L6214)

  **Call shape [`pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L6214):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c9b533b9c663673).

- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L6269)

  **Call shape [`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L6269):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0000e6895c02782f).

- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L6168)

  **Call shape [`pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L6168):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_629fdc1aff74df2e).

- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L6223)

  **Call shape [`pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L6223):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cfebdaf566211030).

- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L6278)

  **Call shape [`pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L6278):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b0c456b8b2afbc34).

- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L6187)

  **Call shape [`pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L6187):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_44e00cc0c5ed136d).

- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L6242)

  **Call shape [`pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L6242):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1b8832355f65b0d).

- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L6297)

  **Call shape [`pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L6297):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f8d1ff0e5b4d0807).

- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L5615)

  The functions. The actual code is in functions with pcre2_xxx names for uniqueness. POSIX names are provided as macros for API compatibility with POSIX regex functions. It's done this way to ensure to they are always linked from the PCRE2 library and not by accident from elsewhere (regex_t differs in size elsewhere).

  **Result:** 0 on success
  various non-zero codes on failure

  **Call shape [`pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L5615):**

  ```lm2
  text\regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2posix.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L267) · [pcre2posix.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_de314a25f8f512ed).

- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4475)

  ********************************************** Translate error code to string * ***********************************************

  **Call shape [`pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4475):**

  ```lm2
  text\regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2posix.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L194) · [pcre2posix.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a9a9caa5d244430e).

- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L6317)

  ********************************************** Free store held by a regex * ***********************************************

  **Call shape [`pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L6317):**

  ```lm2
  text\regex\pcre2\pcre2_regfree(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2posix.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L250) · [pcre2posix.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3243759cbdf7a8ec).

- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5299)

  **Call shape [`pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5299):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1566c08f86181d6).

- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5419)

  **Call shape [`pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5419):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3608bcaf42ce5134).

- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5539)

  **Call shape [`pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5539):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3f471d54fc24def).

- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5719)

  **Call shape [`pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5719):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5bc49f0e72b37529).

- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L5733)

  **Call shape [`pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L5733):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31c4dc301f4cbaaa).

- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L5747)

  **Call shape [`pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L5747):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cb5479e8508abe69).

- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5315)

  **Call shape [`pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5315):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_841a4c19245ba892).

- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5435)

  **Call shape [`pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5435):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5ec9b376899c8225).

- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5555)

  **Call shape [`pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5555):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7a4b30dc312aed89).

- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5329)

  **Call shape [`pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5329):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d99f5ed7a5a81aa9).

- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5449)

  **Call shape [`pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5449):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f267963bd4c30e57).

- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5569)

  **Call shape [`pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5569):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a46bb01cf6154b9).

- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L6345)

  **Call shape [`pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L6345):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a19591ba2f237819).

- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L6354)

  **Call shape [`pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L6354):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0626167113d2d90c).

- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L6363)

  **Call shape [`pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L6363):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a149898277a4b1a4).

- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5343)

  **Call shape [`pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5343):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3d8c599a769a8771).

- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5463)

  **Call shape [`pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5463):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b85e59a90130615c).

- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5583)

  **Call shape [`pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5583):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b855e573d6688b59).

<a id="example-capi_0000e6895c02782f"></a>
#### Call template: `text\regex\pcre2_get_ovector_count_8`

Inspect match data with room for three capture-offset pairs.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.pcre2_match_data_8: arg1
        return: c.uint32_t
        run:
            return: text\regex\pcre2_get_ovector_count_8(arg1)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | Non-null pcre2_match_data_8 created successfully by pcre2_match_data_create_8(3,NULL). |

Conditions of this example:

- Use the 8-bit PCRE2 profile consistently; free the match data with pcre2_match_data_free_8 after use.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L59)

Test execution status: `NOT_RUN`.
