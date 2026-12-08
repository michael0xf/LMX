# Regular expressions

Regular expressions — the PCRE2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\regex`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PCRE2 | [Help](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L4060) | Compile and match regular expressions with explicit match contexts, match-data storage and code-unit width. |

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

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4208)

  **Call shape [`pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4208):**

  ```lm2
  text\regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_compile.c:10308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fc5693ebe692ac93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4248)

  **Call shape [`pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4248):**

  ```lm2
  text\regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_compile.c:10308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ce1271ec749975fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4288)

  **Call shape [`pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4288):**

  ```lm2
  text\regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_compile.c:10308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3b42b079f6eddae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6835)

  **Call shape [`pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6835):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6ede87d66fae9b64).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6853)

  **Call shape [`pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6853):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_68066e09cc1fb0a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6871)

  **Call shape [`pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6871):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f6da28bd15752f43).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6961)

  **Call shape [`pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6961):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1c183883f0c6e9ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L7020)

  **Call shape [`pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L7020):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4a7b424a6c29ddcf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7079)

  **Call shape [`pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7079):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd811deca7129799).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6843)

  **Call shape [`pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6843):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f424479c390a09fd).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6861)

  **Call shape [`pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6861):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171c2d389011cb72).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6879)

  **Call shape [`pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6879):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b712599bfae9ec0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L6153)

  **Call shape [`pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L6153):**

  ```lm2
  text\regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_config.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_config.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf97f661c9b673d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L6159)

  **Call shape [`pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L6159):**

  ```lm2
  text\regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_config.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_config.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c4df4574e8800ee9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L6165)

  **Call shape [`pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L6165):**

  ```lm2
  text\regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_config.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_config.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab92873387d05efc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L6720)

  **Call shape [`pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L6720):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_convert.c:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_convert.c#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a43970af5c7b0ff4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L6734)

  **Call shape [`pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L6734):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_convert.c:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_convert.c#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e6da2839c8eddf66).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6748)

  **Call shape [`pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6748):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_convert.c:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_convert.c#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1a6f2081b677227b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4911)

  **Call shape [`pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4911):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_jit_compile.c:14304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_compile.c#L14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d81d981a45a38bb0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4923)

  **Call shape [`pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4923):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_jit_compile.c:14304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_compile.c#L14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0d7c374e7d1e521).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4935)

  **Call shape [`pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4935):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_jit_compile.c:14304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_compile.c#L14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_89a5671808c26ade).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4553)

  **Call shape [`pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4553):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d6c188e5237e52d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4710)

  **Call shape [`pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4710):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c30f2d594cbcce4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4867)

  **Call shape [`pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4867):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ac29cc71216764c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4228)

  **Call shape [`pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4228):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_convert.c:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_convert.c#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_03ea177f25055600).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4268)

  **Call shape [`pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4268):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_convert.c:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_convert.c#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0b2eb0eda85950fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4308)

  **Call shape [`pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4308):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_convert.c:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_convert.c#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db93798dad2d1afa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4567)

  **Call shape [`pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4567):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_pattern_info.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_pattern_info.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b1f487807b4b552).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4724)

  **Call shape [`pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4724):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_pattern_info.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_pattern_info.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_70d1d05a90017579).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4881)

  **Call shape [`pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4881):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_pattern_info.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_pattern_info.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_26d6952b33da226d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4997)

  **Call shape [`pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4997):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8cf90c6e6a68c0d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5083)

  **Call shape [`pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5083):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b96156a6938dd580).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5169)

  **Call shape [`pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5169):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db72d22ae77a968).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4961)

  **Call shape [`pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4961):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7c49024b02f75c18).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L5047)

  **Call shape [`pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L5047):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_00da55609757d16b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L5133)

  **Call shape [`pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L5133):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171ccba2d2d648fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4973)

  **Call shape [`pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4973):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46396bbee494de13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L5059)

  **Call shape [`pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L5059):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c07865cc50c58035).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L5145)

  **Call shape [`pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L5145):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa16763d5afd7f24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4979)

  **Call shape [`pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4979):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a2a88fc9cc3fd632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L5065)

  **Call shape [`pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L5065):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_39f4b92ab13ecde5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L5151)

  **Call shape [`pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L5151):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe4106436edcfb85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L5009)

  **Call shape [`pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L5009):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d469bf36becdb391).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5095)

  **Call shape [`pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5095):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b76480aab98a0de0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5181)

  **Call shape [`pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5181):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a6eaa0025eff2ac4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-matching"></a>
## Searching and matching

Matching takes a compiled pattern, subject text and starting position. Match data stores offset pairs for the match and captures; regular and DFA algorithms have different capabilities.

### Matching contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_context_create, arg1 is the general context; for copy/free it is the match context. Set_match_limit takes the match context as arg1 and the match-step limit as arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L7147)

  **Call shape [`pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L7147):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c80c14c4047f59d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7165)

  **Call shape [`pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7165):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72a8aaf16ee3b2a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7183)

  **Call shape [`pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7183):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aedf370eea21446c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6979)

  **Call shape [`pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6979):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f7a9daeb558f5359).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L7038)

  **Call shape [`pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L7038):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b166d035b2561c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7097)

  **Call shape [`pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7097):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ff54efdcaca9aebf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L7155)

  **Call shape [`pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L7155):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d26f31de42929b4e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7173)

  **Call shape [`pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7173):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4506bb53eb73e0b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7191)

  **Call shape [`pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7191):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8536afc82c33f39).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5387)

  **Call shape [`pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5387):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_14792b80377258ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5500)

  **Call shape [`pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5500):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_794add0796a1f9f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5613)

  **Call shape [`pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5613):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dafba33fdb91c090).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Match-result storage

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_data_create, arg1 is the offset-pair count and arg2 the general context. Free and size queries take match data as arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L7219)

  **Call shape [`pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L7219):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31f9dde6373f062a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L7274)

  **Call shape [`pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L7274):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9be48b1f610321a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L7329)

  **Call shape [`pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L7329):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0782d567b04fc1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L7224)

  **Call shape [`pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L7224):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe43963ca63d16fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L7279)

  **Call shape [`pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L7279):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4253fa7b7444eed8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L7334)

  **Call shape [`pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L7334):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_007a864eb88ddccb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L6177)

  **Call shape [`pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L6177):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3e4f26e5505e1bb0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L6189)

  **Call shape [`pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L6189):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aa4cbb0df275ac1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L6201)

  **Call shape [`pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L6201):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_af8adb9e1d0d062b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L7246)

  **Call shape [`pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L7246):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f57df5c732d112f8).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L7301)

  **Call shape [`pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L7301):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_35e1b9b029977bc6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L7356)

  **Call shape [`pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L7356):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2abd6f533f29fb9f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Finding matches

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For pcre2_match/dfa_match/jit_match: compiled code, subject, length, start offset and matching flags. Length/offset is measured in code units. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 is match data for results; arg7 is the match context. For dfa_match, arg8/arg9 additionally supplies an integer workspace and its element count. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4464)

  **Call shape [`pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4464):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_dfa_match.c:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_dfa_match.c#L3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9053470de16475e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4621)

  **Call shape [`pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4621):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_dfa_match.c:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_dfa_match.c#L3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9ead8ddccc6541ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4778)

  **Call shape [`pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4778):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_dfa_match.c:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_dfa_match.c#L3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bdcda5bdfa8e25f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4516)

  **Call shape [`pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4516):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_jit_match_inc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_match_inc.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b198d646232f63cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4643)

  **Call shape [`pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4643):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_jit_match_inc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_match_inc.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d119ea276cb4c71e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4830)

  **Call shape [`pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4830):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_jit_match_inc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_match_inc.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa5c930b1ba20fd6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4527)

  **Call shape [`pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4527):**

  ```lm2
  text\regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match.c:6973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match.c#L6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4802d4b577d9b13c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4654)

  **Call shape [`pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4654):**

  ```lm2
  text\regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match.c:6973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match.c#L6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e021647bff5e6038).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4841)

  **Call shape [`pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4841):**

  ```lm2
  text\regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match.c:6973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match.c#L6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a39a9d24fd51cd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5693)

  **Call shape [`pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5693):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_next.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_next.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_609165445f4a6786).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5813)

  **Call shape [`pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5813):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_next.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_next.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8f55d62929f15da6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5933)

  **Call shape [`pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5933):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_next.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_next.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_973b8559d04fec29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4899)

  **Call shape [`pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4899):**

  ```lm2
  text\regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

  Source: [pcre2posix.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L160) · [pcre2posix.c:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_851a4064028b0379).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Named groups

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For substring_*_byname, arg1 is match data and arg2 the group name; copy/get returns text through arg3 and length through arg4. Nametable_scan takes code/name and returns table-entry boundaries. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5635)

  **Call shape [`pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5635):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3807a4a261b55a6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5755)

  **Call shape [`pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5755):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5331cf0ca2f3616).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5875)

  **Call shape [`pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5875):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4f866ea8ba60944).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5651)

  **Call shape [`pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5651):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5e33f43f7d1e4681).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5771)

  **Call shape [`pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5771):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c5cddd326851ac8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5891)

  **Call shape [`pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5891):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b585d7098e0a70dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5665)

  **Call shape [`pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5665):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7d76d439a0e19678).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5785)

  **Call shape [`pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5785):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e37280549006a58e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5905)

  **Call shape [`pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5905):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fce6817944f28434).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4438)

  **Call shape [`pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4438):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b5bc2b010b24bf9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4595)

  **Call shape [`pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4595):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5b23088b2c07b1ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4752)

  **Call shape [`pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4752):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_df927dc471012952).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4422)

  **Call shape [`pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4422):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_57188f2bc4aeaa7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4579)

  **Call shape [`pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4579):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aeed4339fcea3814).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4736)

  **Call shape [`pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4736):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cae0161a2c56c27).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-replacement"></a>
## Replacement and splitting

Substitute applies a pattern and produces replacement text in an output buffer. Substitution callbacks can inspect or modify processing; compare result length with destination capacity.

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | In pcre2_substitute, the first seven positions match pcre2_match: code, subject, length, start offset, flags, match data and match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | For pcre2_substitute, arg8/arg9 is the replacement string/length, arg10 the output buffer, and arg11 its input capacity/output length, in code units. |
| `arg1`, `arg2`, `arg3` | For set_substitute_*, arg1 is the match context, arg2 a substitution or case-conversion callback, and arg3 the user state passed to it. |

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5337)

  **Call shape [`pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5337):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6baf620022fe5e7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5450)

  **Call shape [`pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5450):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_281d863ab01039d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5563)

  **Call shape [`pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5563):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b56faff9bfddc8d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5351)

  **Call shape [`pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5351):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dae3ef705b226dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5464)

  **Call shape [`pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5464):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_80d25dc5aaa66d68).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5577)

  **Call shape [`pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5577):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b6df1864a6ecf9f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4494)

  **Call shape [`pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4494):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substitute.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substitute.c#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f92d64703d59b1df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4684)

  **Call shape [`pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4684):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substitute.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substitute.c#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f48d9a1799dfcbba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4808)

  **Call shape [`pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4808):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substitute.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substitute.c#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5d1f97bc7ea3ac38).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-resources"></a>
## Contexts, memory and diagnostics

Compiled code, match data, contexts and JIT stacks have separate creation and release operations. Names sharing a base but differing in width suffix perform the same task on different code units.

### Compiled patterns and information

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode takes a code array, count, byte/size outputs and general context (arg1–5); decode takes a destination array, count, bytes and context (arg1–4). |
| `arg1` | For code_copy/free, arg1 is a compiled pattern; for serialize_free/get_number_of_codes, it is the serialized bytes. |

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6763)

  **Call shape [`pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6763):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_compile.c:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5e51d8f79f48ad7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6778)

  **Call shape [`pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6778):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_compile.c:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b19e64325a37c4d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6793)

  **Call shape [`pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6793):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_compile.c:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab5e736f4b9173a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6768)

  **Call shape [`pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6768):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_compile.c:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_60d83b46a3ef0d47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6783)

  **Call shape [`pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6783):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_compile.c:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_49be99c31e3dd2fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6798)

  **Call shape [`pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6798):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_compile.c:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_24c9b02afbcaaca9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6807)

  **Call shape [`pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6807):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_compile.c:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46e8a35be165211a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6816)

  **Call shape [`pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6816):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_compile.c:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_40b5e2ab1649f6df).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6825)

  **Call shape [`pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6825):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_compile.c:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_compile.c#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3964b79b85194e22).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L6049)

  **Call shape [`pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L6049):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_serialize.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_291c7f85e888e7d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L6065)

  **Call shape [`pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L6065):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_serialize.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_07a8ced2dcb54985).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L6081)

  **Call shape [`pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L6081):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_serialize.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a294758c446da8b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5997)

  **Call shape [`pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5997):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_serialize.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b523b38bdc60c7ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L6015)

  **Call shape [`pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L6015):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_serialize.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9db43266f8f56392).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L6033)

  **Call shape [`pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L6033):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_serialize.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa7af196a68e328e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L7404)

  **Call shape [`pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L7404):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_serialize.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_54f0993615cc77d7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L7409)

  **Call shape [`pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L7409):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_serialize.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd6722dc66e2c4c6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L7414)

  **Call shape [`pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L7414):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_serialize.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bd08d594f3e2c9dc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L4168)

  **Call shape [`pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L4168):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_serialize.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4abaa1f556bf9e84).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L4173)

  **Call shape [`pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L4173):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_serialize.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_55124a7b663ef95b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L4178)

  **Call shape [`pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L4178):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_serialize.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5be393a8d5a237f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### General contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For set_*, arg1 is the relevant compile/match/general context; following positions supply a setting or callback/state. General_context_create takes malloc, free and memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6889)

  **Call shape [`pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6889):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c8f4a4b0ecb9af2e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6907)

  **Call shape [`pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6907):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f301af3c0591d962).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6925)

  **Call shape [`pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6925):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c21a470c62548377).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6970)

  **Call shape [`pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6970):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4ccce1012d31fcfc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L7029)

  **Call shape [`pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L7029):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_453d425367a13a1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7088)

  **Call shape [`pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7088):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9a828a3da29ca1d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6897)

  **Call shape [`pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6897):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3c5000505480370b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6915)

  **Call shape [`pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6915):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c94538699dc702c3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6933)

  **Call shape [`pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6933):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_112c45e7cb14e47d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6943)

  **Call shape [`pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6943):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a60d7dfb60bb9ee4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7002)

  **Call shape [`pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7002):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf13c67d8d8923b3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7061)

  **Call shape [`pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7061):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7341db1fe9601a44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4382)

  **Call shape [`pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4382):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_48301d6027a1abf6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4396)

  **Call shape [`pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4396):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a466018561340e4a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4410)

  **Call shape [`pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4410):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_226c8e13d8ae6367).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6987)

  **Call shape [`pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6987):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da5ab2033dccfc94).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7046)

  **Call shape [`pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7046):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9d0e75e6688a9ecf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7105)

  **Call shape [`pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7105):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e0b30ebb3a44a305).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6952)

  **Call shape [`pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6952):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_maketables.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_maketables.c#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51ddab3aa80e5f63).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L7011)

  **Call shape [`pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L7011):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_maketables.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_maketables.c#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a68a1a344d86b028).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L7070)

  **Call shape [`pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L7070):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_maketables.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_maketables.c#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dddf8a3369dd0416).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5258)

  **Call shape [`pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5258):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_maketables.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_maketables.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db8f7cc299f686dd).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5269)

  **Call shape [`pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5269):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_maketables.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_maketables.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1e2b5d517fa6141c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5280)

  **Call shape [`pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5280):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_maketables.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_maketables.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_12460a7ecd699145).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4991)

  **Call shape [`pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4991):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2c1f087327bb17f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L5077)

  **Call shape [`pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L5077):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1b376dcf3d3c24f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L5163)

  **Call shape [`pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L5163):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51177eb04fdc1adc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5307)

  **Call shape [`pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5307):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_02ba9a766bdc55ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5420)

  **Call shape [`pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5420):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_10f623aee4743407).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5533)

  **Call shape [`pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5533):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db9064efa15c4e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4947)

  **Call shape [`pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4947):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2ce744dd1339bb18).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L5033)

  **Call shape [`pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L5033):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_504a111d5c19073b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5119)

  **Call shape [`pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5119):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b410c9463e5d7bb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5375)

  **Call shape [`pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5375):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_82f6e1d20a01ac7a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5488)

  **Call shape [`pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5488):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c81c8ea31f2d5c30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5601)

  **Call shape [`pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5601):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a36432fba8576e64).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5205)

  **Call shape [`pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5205):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e8bfcb648a150cda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5223)

  **Call shape [`pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5223):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72d26c6c40b6ee52).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5241)

  **Call shape [`pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5241):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e9c579ee234a994).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5211)

  **Call shape [`pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5211):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_33a6f348bdcac3c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5229)

  **Call shape [`pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5229):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6be380eb3494045b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5247)

  **Call shape [`pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5247):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ffeba5c212f82b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5381)

  **Call shape [`pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5381):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_45c276d37e79eeb7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5494)

  **Call shape [`pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5494):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ced021471262bf0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5607)

  **Call shape [`pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5607):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_569b3ecf5fe62978).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L5003)

  **Call shape [`pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L5003):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8d24bdae54aa26a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5089)

  **Call shape [`pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5089):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2d33ce8589818c03).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5175)

  **Call shape [`pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5175):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a15eda41dfadbae7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5363)

  **Call shape [`pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5363):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6dfa940c6957720b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5476)

  **Call shape [`pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5476):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6072c4c59da81e91).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5589)

  **Call shape [`pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5589):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5125e77efdfaabbe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L5015)

  **Call shape [`pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L5015):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5c1425a8eee330c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5101)

  **Call shape [`pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5101):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ee2e2b1a5350d0a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5187)

  **Call shape [`pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5187):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b9774b62f24ac7ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5021)

  **Call shape [`pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5021):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3170051d96fe7dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5107)

  **Call shape [`pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5107):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e5f79af61dc4905).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5193)

  **Call shape [`pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5193):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cebbb5a17e0bdd2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5393)

  **Call shape [`pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5393):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_abe4afda64af5b17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5506)

  **Call shape [`pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5506):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1356946083cc0d04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5619)

  **Call shape [`pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5619):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da82d771a2606a25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5323)

  **Call shape [`pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5323):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_context.c:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_168593367d986178).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5436)

  **Call shape [`pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5436):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_context.c:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a0809e546af8625a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5549)

  **Call shape [`pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5549):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_context.c:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_context.c#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_554cb32a7f1ecb2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### JIT and stacks

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create takes initial/maximum capacity and a general context (arg1–3); jit_stack_assign takes a match context, stack-selection callback and its data. Jit_stack_free takes the stack as arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6992)

  **Call shape [`pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6992):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_jit_misc_inc.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bcd903f217d76365).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L7051)

  **Call shape [`pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L7051):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_jit_misc_inc.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6cbef90ba7e51dae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L7110)

  **Call shape [`pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L7110):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_jit_misc_inc.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_791a72767aac6626).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5293)

  **Call shape [`pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5293):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_jit_misc_inc.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_88e5b928605ab3c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5406)

  **Call shape [`pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5406):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_jit_misc_inc.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e4a157ebf31d94d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5519)

  **Call shape [`pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5519):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_jit_misc_inc.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_042ea732ffa45a44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L6113)

  **Call shape [`pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L6113):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_jit_misc_inc.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3eed2abb33e53315).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L6127)

  **Call shape [`pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L6127):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_jit_misc_inc.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_64745ce6073b2f0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L6141)

  **Call shape [`pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L6141):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_jit_misc_inc.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_29b095b03953d6d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L7119)

  **Call shape [`pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L7119):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_jit_misc_inc.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e96f89a816fa88ec).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L7128)

  **Call shape [`pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L7128):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_jit_misc_inc.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_add64d96e0c115d4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L7137)

  **Call shape [`pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L7137):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_jit_misc_inc.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_jit_misc_inc.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_870bfbc9073975bf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Callouts, substrings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber takes match data and group number, followed by result buffer/length. Callout_enumerate takes code, callback and data; get_error_message takes error code, buffer and capacity. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4541)

  **Call shape [`pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4541):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_pattern_info.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_pattern_info.c#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_23c1eb7aa47a22f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4698)

  **Call shape [`pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4698):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_pattern_info.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_pattern_info.c#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_47ed3fdbd3bbfa02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4855)

  **Call shape [`pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4855):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_pattern_info.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_pattern_info.c#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6a832d44ea04d905).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4322)

  **Call shape [`pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4322):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_error.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_error.c#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dba1330896f79227).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4336)

  **Call shape [`pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4336):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_error.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_error.c#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_acae1add0e6be54e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4350)

  **Call shape [`pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4350):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_error.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_error.c#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dcd9c4c451e897f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L7201)

  **Call shape [`pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L7201):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d72c2899c9cd7dd4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L7256)

  **Call shape [`pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L7256):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ca853e51a115403c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L7311)

  **Call shape [`pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L7311):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ba8fef296d69bc66).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L7238)

  **Call shape [`pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L7238):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1f2a32b07aed4bd4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L7293)

  **Call shape [`pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L7293):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c9b533b9c663673).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L7348)

  **Call shape [`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L7348):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0000e6895c02782f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L7210)

  **Call shape [`pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L7210):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_629fdc1aff74df2e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L7265)

  **Call shape [`pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L7265):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cfebdaf566211030).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L7320)

  **Call shape [`pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L7320):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b0c456b8b2afbc34).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L7229)

  **Call shape [`pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L7229):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_match_data.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_44e00cc0c5ed136d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L7284)

  **Call shape [`pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L7284):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_match_data.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1b8832355f65b0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L7339)

  **Call shape [`pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L7339):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_match_data.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_match_data.c#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f8d1ff0e5b4d0807).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L6099)

  The functions. The actual code is in functions with pcre2_xxx names for uniqueness. POSIX names are provided as macros for API compatibility with POSIX regex functions. It's done this way to ensure to they are always linked from the PCRE2 library and not by accident from elsewhere (regex_t differs in size elsewhere).

  **Result:** 0 on success
  various non-zero codes on failure

  **Call shape [`pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L6099):**

  ```lm2
  text\regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2posix.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-278)

  Source: [pcre2posix.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L267) · [pcre2posix.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_de314a25f8f512ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4368)

  ********************************************** Translate error code to string * ***********************************************

  **Call shape [`pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4368):**

  ```lm2
  text\regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2posix.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-199)

  Source: [pcre2posix.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L194) · [pcre2posix.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a9a9caa5d244430e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L7395)

  ********************************************** Free store held by a regex * ***********************************************

  **Call shape [`pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L7395):**

  ```lm2
  text\regex\pcre2\pcre2_regfree(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2posix.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-255)

  Source: [pcre2posix.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L250) · [pcre2posix.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3243759cbdf7a8ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5709)

  **Call shape [`pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5709):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1566c08f86181d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5829)

  **Call shape [`pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5829):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3608bcaf42ce5134).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5949)

  **Call shape [`pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5949):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3f471d54fc24def).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L6725)

  **Call shape [`pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L6725):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5bc49f0e72b37529).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6739)

  **Call shape [`pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6739):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31c4dc301f4cbaaa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6753)

  **Call shape [`pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6753):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cb5479e8508abe69).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5725)

  **Call shape [`pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5725):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_841a4c19245ba892).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5845)

  **Call shape [`pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5845):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5ec9b376899c8225).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5965)

  **Call shape [`pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5965):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7a4b30dc312aed89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5739)

  **Call shape [`pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5739):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d99f5ed7a5a81aa9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5859)

  **Call shape [`pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5859):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f267963bd4c30e57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5979)

  **Call shape [`pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5979):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a46bb01cf6154b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L7365)

  **Call shape [`pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L7365):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a19591ba2f237819).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L7374)

  **Call shape [`pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L7374):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0626167113d2d90c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L7383)

  **Call shape [`pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L7383):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a149898277a4b1a4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5679)

  **Call shape [`pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5679):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) · [pcre2_substring.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3d8c599a769a8771).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5799)

  **Call shape [`pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5799):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) · [pcre2_substring.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b85e59a90130615c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5919)

  **Call shape [`pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5919):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) · [pcre2_substring.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_substring.c#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b855e573d6688b59).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="example-capi_0000e6895c02782f"></a>
#### Call template: `text\regex\pcre2_get_ovector_count_8`

Inspect match data with room for three capture-offset pairs.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @text\regex\pcre2\pcre2_match_data_8: arg1
        return: uint32_t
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

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L60)

Test execution status: `NOT_RUN`.
