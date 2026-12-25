# Regular expressions

Regular expressions — the PCRE2 library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text.regex`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PCRE2 | [Help](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3869) | Compile and match regular expressions with explicit match contexts, match-data storage and code-unit width. |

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

- [`text.regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L3968)

  **Call shape [`pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L3968):**

  ```lm2
  text.regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:3953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3953) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fc5693ebe692ac93).

  <a id="reading-method-capi_fc5693ebe692ac93"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4010)

  **Call shape [`pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4010):**

  ```lm2
  text.regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:3995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3995) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ce1271ec749975fd).

  <a id="reading-method-capi_ce1271ec749975fd"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4052)

  **Call shape [`pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4052):**

  ```lm2
  text.regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4037) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3b42b079f6eddae4).

  <a id="reading-method-capi_3b42b079f6eddae4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.lm3&lang=en&ref=main#line-1)

- [`text.regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6097)

  **Call shape [`pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6097):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6092) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6ede87d66fae9b64).

  <a id="reading-method-capi_6ede87d66fae9b64"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6115)

  **Call shape [`pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6115):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6110) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_68066e09cc1fb0a9).

  <a id="reading-method-capi_68066e09cc1fb0a9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6133)

  **Call shape [`pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6133):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6128) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f6da28bd15752f43).

  <a id="reading-method-capi_f6da28bd15752f43"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6229)

  **Call shape [`pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6229):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_create_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6224) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1c183883f0c6e9ab).

  <a id="reading-method-capi_1c183883f0c6e9ab"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6288)

  **Call shape [`pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6288):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_create_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6283) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4a7b424a6c29ddcf).

  <a id="reading-method-capi_4a7b424a6c29ddcf"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6347)

  **Call shape [`pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6347):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_create_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6342) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd811deca7129799).

  <a id="reading-method-capi_cd811deca7129799"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6105)

  **Call shape [`pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6105):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6101) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f424479c390a09fd).

  <a id="reading-method-capi_f424479c390a09fd"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6123)

  **Call shape [`pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6123):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6119) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171c2d389011cb72).

  <a id="reading-method-capi_171c2d389011cb72"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6141)

  **Call shape [`pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6141):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6137) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b712599bfae9ec0).

  <a id="reading-method-capi_4b712599bfae9ec0"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L5925)

  **Call shape [`pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L5925):**

  ```lm2
  text.regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf97f661c9b673d3).

  <a id="reading-method-capi_cf97f661c9b673d3"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L5931)

  **Call shape [`pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L5931):**

  ```lm2
  text.regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c4df4574e8800ee9).

  <a id="reading-method-capi_c4df4574e8800ee9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L5937)

  **Call shape [`pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L5937):**

  ```lm2
  text.regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5918) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab92873387d05efc).

  <a id="reading-method-capi_ab92873387d05efc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5982)

  **Call shape [`pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5982):**

  ```lm2
  text.regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5978) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a43970af5c7b0ff4).

  <a id="reading-method-capi_a43970af5c7b0ff4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5996)

  **Call shape [`pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5996):**

  ```lm2
  text.regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5992) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e6da2839c8eddf66).

  <a id="reading-method-capi_e6da2839c8eddf66"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6010)

  **Call shape [`pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6010):**

  ```lm2
  text.regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6006) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1a6f2081b677227b).

  <a id="reading-method-capi_1a6f2081b677227b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4671)

  **Call shape [`pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4671):**

  ```lm2
  text.regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4664) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d81d981a45a38bb0).

  <a id="reading-method-capi_d81d981a45a38bb0"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4683)

  **Call shape [`pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4683):**

  ```lm2
  text.regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4676) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0d7c374e7d1e521).

  <a id="reading-method-capi_f0d7c374e7d1e521"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4695)

  **Call shape [`pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4695):**

  ```lm2
  text.regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4688) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_89a5671808c26ade).

  <a id="reading-method-capi_89a5671808c26ade"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4317)

  **Call shape [`pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4317):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4310) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d6c188e5237e52d5).

  <a id="reading-method-capi_d6c188e5237e52d5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4472)

  **Call shape [`pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4472):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4465) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c30f2d594cbcce4d).

  <a id="reading-method-capi_c30f2d594cbcce4d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4627)

  **Call shape [`pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4627):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4620) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ac29cc71216764c1).

  <a id="reading-method-capi_ac29cc71216764c1"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L3990)

  **Call shape [`pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L3990):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:3973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3973) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_03ea177f25055600).

  <a id="reading-method-capi_03ea177f25055600"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4032)

  **Call shape [`pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4032):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4015) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0b2eb0eda85950fc).

  <a id="reading-method-capi_0b2eb0eda85950fc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4074)

  **Call shape [`pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4074):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4057) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db93798dad2d1afa).

  <a id="reading-method-capi_db93798dad2d1afa"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4331)

  **Call shape [`pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4331):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4322) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b1f487807b4b552).

  <a id="reading-method-capi_4b1f487807b4b552"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4486)

  **Call shape [`pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4486):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4477) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_70d1d05a90017579).

  <a id="reading-method-capi_70d1d05a90017579"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4641)

  **Call shape [`pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4641):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4632) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_26d6952b33da226d).

  <a id="reading-method-capi_26d6952b33da226d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4757)

  **Call shape [`pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4757):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8cf90c6e6a68c0d6).

  <a id="reading-method-capi_8cf90c6e6a68c0d6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L4843)

  **Call shape [`pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L4843):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b96156a6938dd580).

  <a id="reading-method-capi_b96156a6938dd580"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L4929)

  **Call shape [`pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L4929):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db72d22ae77a968).

  <a id="reading-method-capi_5db72d22ae77a968"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4721)

  **Call shape [`pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4721):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4712) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7c49024b02f75c18).

  <a id="reading-method-capi_7c49024b02f75c18"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4807)

  **Call shape [`pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4807):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4798) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_00da55609757d16b).

  <a id="reading-method-capi_00da55609757d16b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4893)

  **Call shape [`pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4893):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4884) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171ccba2d2d648fa).

  <a id="reading-method-capi_171ccba2d2d648fa"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4733)

  **Call shape [`pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4733):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4726) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46396bbee494de13).

  <a id="reading-method-capi_46396bbee494de13"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4819)

  **Call shape [`pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4819):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4812) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c07865cc50c58035).

  <a id="reading-method-capi_c07865cc50c58035"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4905)

  **Call shape [`pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4905):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4898) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa16763d5afd7f24).

  <a id="reading-method-capi_fa16763d5afd7f24"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4739)

  **Call shape [`pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4739):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4726) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a2a88fc9cc3fd632).

  <a id="reading-method-capi_a2a88fc9cc3fd632"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4825)

  **Call shape [`pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4825):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4812) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_39f4b92ab13ecde5).

  <a id="reading-method-capi_39f4b92ab13ecde5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4911)

  **Call shape [`pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4911):**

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

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4898) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe4106436edcfb85).

  <a id="reading-method-capi_fe4106436edcfb85"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4769)

  **Call shape [`pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4769):**

  ```lm2
  text.regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d469bf36becdb391).

  <a id="reading-method-capi_d469bf36becdb391"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L4855)

  **Call shape [`pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L4855):**

  ```lm2
  text.regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b76480aab98a0de0).

  <a id="reading-method-capi_b76480aab98a0de0"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L4941)

  **Call shape [`pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L4941):**

  ```lm2
  text.regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a6eaa0025eff2ac4).

  <a id="reading-method-capi_a6eaa0025eff2ac4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="purpose-matching"></a>
## Searching and matching

Matching takes a compiled pattern, subject text and starting position. Match data stores offset pairs for the match and captures; regular and DFA algorithms have different capabilities.

### Matching contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_context_create, arg1 is the general context; for copy/free it is the match context. Set_match_limit takes the match context as arg1 and the match-step limit as arg2. |

- [`text.regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6415)

  **Call shape [`pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6415):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6410) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c80c14c4047f59d).

  <a id="reading-method-capi_8c80c14c4047f59d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6433)

  **Call shape [`pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6433):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6428) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72a8aaf16ee3b2a5).

  <a id="reading-method-capi_72a8aaf16ee3b2a5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6451)

  **Call shape [`pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6451):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6446) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aedf370eea21446c).

  <a id="reading-method-capi_aedf370eea21446c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6247)

  **Call shape [`pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6247):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_create_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6242) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f7a9daeb558f5359).

  <a id="reading-method-capi_f7a9daeb558f5359"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6306)

  **Call shape [`pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6306):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_create_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6301) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b166d035b2561c5).

  <a id="reading-method-capi_8b166d035b2561c5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6365)

  **Call shape [`pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6365):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_create_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6360) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ff54efdcaca9aebf).

  <a id="reading-method-capi_ff54efdcaca9aebf"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6423)

  **Call shape [`pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6423):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6419) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d26f31de42929b4e).

  <a id="reading-method-capi_d26f31de42929b4e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6441)

  **Call shape [`pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6441):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6437) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4506bb53eb73e0b).

  <a id="reading-method-capi_a4506bb53eb73e0b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6459)

  **Call shape [`pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6459):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6455) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8536afc82c33f39).

  <a id="reading-method-capi_b8536afc82c33f39"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5156)

  **Call shape [`pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5156):**

  ```lm2
  text.regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_14792b80377258ca).

  <a id="reading-method-capi_14792b80377258ca"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5272)

  **Call shape [`pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5272):**

  ```lm2
  text.regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_794add0796a1f9f4).

  <a id="reading-method-capi_794add0796a1f9f4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5388)

  **Call shape [`pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5388):**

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

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dafba33fdb91c090).

  <a id="reading-method-capi_dafba33fdb91c090"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### Match-result storage

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_data_create, arg1 is the offset-pair count and arg2 the general context. Free and size queries take match data as arg1. |

- [`text.regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L6487)

  **Call shape [`pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L6487):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31f9dde6373f062a).

  <a id="reading-method-capi_31f9dde6373f062a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L6542)

  **Call shape [`pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L6542):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9be48b1f610321a3).

  <a id="reading-method-capi_9be48b1f610321a3"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L6597)

  **Call shape [`pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L6597):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0782d567b04fc1e).

  <a id="reading-method-capi_f0782d567b04fc1e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L6492)

  **Call shape [`pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L6492):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe43963ca63d16fb).

  <a id="reading-method-capi_fe43963ca63d16fb"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L6547)

  **Call shape [`pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L6547):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4253fa7b7444eed8).

  <a id="reading-method-capi_4253fa7b7444eed8"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L6602)

  **Call shape [`pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L6602):**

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

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_007a864eb88ddccb).

  <a id="reading-method-capi_007a864eb88ddccb"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L5949)

  **Call shape [`pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L5949):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5942) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3e4f26e5505e1bb0).

  <a id="reading-method-capi_3e4f26e5505e1bb0"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L5961)

  **Call shape [`pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L5961):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5954) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aa4cbb0df275ac1c).

  <a id="reading-method-capi_aa4cbb0df275ac1c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L5973)

  **Call shape [`pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L5973):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5966) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_af8adb9e1d0d062b).

  <a id="reading-method-capi_af8adb9e1d0d062b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L6514)

  **Call shape [`pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L6514):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6510) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f57df5c732d112f8).

  <a id="reading-method-capi_f57df5c732d112f8"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L6569)

  **Call shape [`pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L6569):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6565) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_35e1b9b029977bc6).

  <a id="reading-method-capi_35e1b9b029977bc6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L6624)

  **Call shape [`pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L6624):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6620) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2abd6f533f29fb9f).

  <a id="reading-method-capi_2abd6f533f29fb9f"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### Finding matches

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For pcre2_match/dfa_match/jit_match: compiled code, subject, length, start offset and matching flags. Length/offset is measured in code units. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 is match data for results; arg7 is the match context. For dfa_match, arg8/arg9 additionally supplies an integer workspace and its element count. |

- [`text.regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4228)

  **Call shape [`pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4228):**

  ```lm2
  text.regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4208) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9053470de16475e8).

  <a id="reading-method-capi_9053470de16475e8"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4383)

  **Call shape [`pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4383):**

  ```lm2
  text.regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4363) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9ead8ddccc6541ea).

  <a id="reading-method-capi_9ead8ddccc6541ea"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4538)

  **Call shape [`pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4538):**

  ```lm2
  text.regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4518) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bdcda5bdfa8e25f2).

  <a id="reading-method-capi_bdcda5bdfa8e25f2"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4279)

  **Call shape [`pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4279):**

  ```lm2
  text.regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b198d646232f63cc).

  <a id="reading-method-capi_b198d646232f63cc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4404)

  **Call shape [`pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4404):**

  ```lm2
  text.regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d119ea276cb4c71e).

  <a id="reading-method-capi_d119ea276cb4c71e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4589)

  **Call shape [`pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4589):**

  ```lm2
  text.regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa5c930b1ba20fd6).

  <a id="reading-method-capi_fa5c930b1ba20fd6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4290)

  **Call shape [`pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4290):**

  ```lm2
  text.regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4263) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4802d4b577d9b13c).

  <a id="reading-method-capi_4802d4b577d9b13c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4415)

  **Call shape [`pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4415):**

  ```lm2
  text.regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4388) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e021647bff5e6038).

  <a id="reading-method-capi_e021647bff5e6038"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4600)

  **Call shape [`pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4600):**

  ```lm2
  text.regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4573) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a39a9d24fd51cd9).

  <a id="reading-method-capi_8a39a9d24fd51cd9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5468)

  **Call shape [`pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5468):**

  ```lm2
  text.regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5459) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_609165445f4a6786).

  <a id="reading-method-capi_609165445f4a6786"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5588)

  **Call shape [`pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5588):**

  ```lm2
  text.regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5579) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8f55d62929f15da6).

  <a id="reading-method-capi_8f55d62929f15da6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5708)

  **Call shape [`pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5708):**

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

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5699) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_973b8559d04fec29).

  <a id="reading-method-capi_973b8559d04fec29"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4659)

  **Call shape [`pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4659):**

  ```lm2
  text.regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

  Source: [pcre2posix.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-160) · [LMX adapter: text.lm2:4646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4646) · [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_851a4064028b0379).

  <a id="reading-method-capi_851a4064028b0379"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### Named groups

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For substring_*_byname, arg1 is match data and arg2 the group name; copy/get returns text through arg3 and length through arg4. Nametable_scan takes code/name and returns table-entry boundaries. |

- [`text.regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5410)

  **Call shape [`pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5410):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5399) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3807a4a261b55a6b).

  <a id="reading-method-capi_3807a4a261b55a6b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5530)

  **Call shape [`pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5530):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5519) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5331cf0ca2f3616).

  <a id="reading-method-capi_d5331cf0ca2f3616"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5650)

  **Call shape [`pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5650):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5639) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4f866ea8ba60944).

  <a id="reading-method-capi_a4f866ea8ba60944"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5426)

  **Call shape [`pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5426):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5415) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5e33f43f7d1e4681).

  <a id="reading-method-capi_5e33f43f7d1e4681"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5546)

  **Call shape [`pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5546):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5535) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c5cddd326851ac8e).

  <a id="reading-method-capi_c5cddd326851ac8e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5666)

  **Call shape [`pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5666):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5655) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b585d7098e0a70dd).

  <a id="reading-method-capi_b585d7098e0a70dd"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5440)

  **Call shape [`pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5440):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5431) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7d76d439a0e19678).

  <a id="reading-method-capi_7d76d439a0e19678"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5560)

  **Call shape [`pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5560):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5551) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e37280549006a58e).

  <a id="reading-method-capi_e37280549006a58e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5680)

  **Call shape [`pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5680):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5671) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fce6817944f28434).

  <a id="reading-method-capi_fce6817944f28434"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4203)

  **Call shape [`pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4203):**

  ```lm2
  text.regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4193) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b5bc2b010b24bf9).

  <a id="reading-method-capi_8b5bc2b010b24bf9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4358)

  **Call shape [`pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4358):**

  ```lm2
  text.regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4348) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5b23088b2c07b1ad).

  <a id="reading-method-capi_5b23088b2c07b1ad"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4513)

  **Call shape [`pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4513):**

  ```lm2
  text.regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4503) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_df927dc471012952).

  <a id="reading-method-capi_df927dc471012952"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4188)

  **Call shape [`pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4188):**

  ```lm2
  text.regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4181) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_57188f2bc4aeaa7c).

  <a id="reading-method-capi_57188f2bc4aeaa7c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4343)

  **Call shape [`pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4343):**

  ```lm2
  text.regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4336) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aeed4339fcea3814).

  <a id="reading-method-capi_aeed4339fcea3814"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4498)

  **Call shape [`pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4498):**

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

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4491) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cae0161a2c56c27).

  <a id="reading-method-capi_5cae0161a2c56c27"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="purpose-replacement"></a>
## Replacement and splitting

Substitute applies a pattern and produces replacement text in an output buffer. Substitution callbacks can inspect or modify processing; compare result length with destination capacity.

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | In pcre2_substitute, the first seven positions match pcre2_match: code, subject, length, start offset, flags, match data and match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | For pcre2_substitute, arg8/arg9 is the replacement string/length, arg10 the output buffer, and arg11 its input capacity/output length, in code units. |
| `arg1`, `arg2`, `arg3` | For set_substitute_*, arg1 is the match context, arg2 a substitution or case-conversion callback, and arg3 the user state passed to it. |

- [`text.regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5105)

  **Call shape [`pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5105):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5095) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6baf620022fe5e7e).

  <a id="reading-method-capi_6baf620022fe5e7e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5221)

  **Call shape [`pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5221):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5211) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_281d863ab01039d5).

  <a id="reading-method-capi_281d863ab01039d5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5337)

  **Call shape [`pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5337):**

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

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5327) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b56faff9bfddc8d7).

  <a id="reading-method-capi_b56faff9bfddc8d7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5120)

  **Call shape [`pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5120):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5110) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dae3ef705b226dc).

  <a id="reading-method-capi_7dae3ef705b226dc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5236)

  **Call shape [`pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5236):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5226) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_80d25dc5aaa66d68).

  <a id="reading-method-capi_80d25dc5aaa66d68"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5352)

  **Call shape [`pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5352):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5342) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b6df1864a6ecf9f).

  <a id="reading-method-capi_8b6df1864a6ecf9f"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4258)

  **Call shape [`pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4258):**

  ```lm2
  text.regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4233) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f92d64703d59b1df).

  <a id="reading-method-capi_f92d64703d59b1df"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4445)

  **Call shape [`pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4445):**

  ```lm2
  text.regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4420) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f48d9a1799dfcbba).

  <a id="reading-method-capi_f48d9a1799dfcbba"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4568)

  **Call shape [`pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4568):**

  ```lm2
  text.regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4543) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5d1f97bc7ea3ac38).

  <a id="reading-method-capi_5d1f97bc7ea3ac38"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="purpose-resources"></a>
## Contexts, memory and diagnostics

Compiled code, match data, contexts and JIT stacks have separate creation and release operations. Names sharing a base but differing in width suffix perform the same task on different code units.

### Compiled patterns and information

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode takes a code array, count, byte/size outputs and general context (arg1–5); decode takes a destination array, count, bytes and context (arg1–4). |
| `arg1` | For code_copy/free, arg1 is a compiled pattern; for serialize_free/get_number_of_codes, it is the serialized bytes. |

- [`text.regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6025)

  **Call shape [`pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6025):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6020) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5e51d8f79f48ad7).

  <a id="reading-method-capi_d5e51d8f79f48ad7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6040)

  **Call shape [`pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6040):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6035) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b19e64325a37c4d5).

  <a id="reading-method-capi_b19e64325a37c4d5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6055)

  **Call shape [`pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6055):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6050) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab5e736f4b9173a3).

  <a id="reading-method-capi_ab5e736f4b9173a3"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6030)

  **Call shape [`pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6030):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6020) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_60d83b46a3ef0d47).

  <a id="reading-method-capi_60d83b46a3ef0d47"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6045)

  **Call shape [`pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6045):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6035) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_49be99c31e3dd2fb).

  <a id="reading-method-capi_49be99c31e3dd2fb"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6060)

  **Call shape [`pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6060):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6050) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_24c9b02afbcaaca9).

  <a id="reading-method-capi_24c9b02afbcaaca9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6069)

  **Call shape [`pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6069):**

  ```lm2
  text.regex\pcre2\pcre2_code_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6065) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46e8a35be165211a).

  <a id="reading-method-capi_46e8a35be165211a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6078)

  **Call shape [`pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6078):**

  ```lm2
  text.regex\pcre2\pcre2_code_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6074) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_40b5e2ab1649f6df).

  <a id="reading-method-capi_40b5e2ab1649f6df"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6087)

  **Call shape [`pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6087):**

  ```lm2
  text.regex\pcre2\pcre2_code_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6083) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3964b79b85194e22).

  <a id="reading-method-capi_3964b79b85194e22"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5824)

  **Call shape [`pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5824):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5813) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_291c7f85e888e7d4).

  <a id="reading-method-capi_291c7f85e888e7d4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L5840)

  **Call shape [`pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L5840):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5829) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_07a8ced2dcb54985).

  <a id="reading-method-capi_07a8ced2dcb54985"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L5856)

  **Call shape [`pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L5856):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5845) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a294758c446da8b6).

  <a id="reading-method-capi_a294758c446da8b6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5772)

  **Call shape [`pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5772):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5759) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b523b38bdc60c7ce).

  <a id="reading-method-capi_b523b38bdc60c7ce"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5790)

  **Call shape [`pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5790):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5777) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9db43266f8f56392).

  <a id="reading-method-capi_9db43266f8f56392"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5808)

  **Call shape [`pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5808):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5795) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa7af196a68e328e).

  <a id="reading-method-capi_fa7af196a68e328e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L6672)

  **Call shape [`pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L6672):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_54f0993615cc77d7).

  <a id="reading-method-capi_54f0993615cc77d7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L6677)

  **Call shape [`pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L6677):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd6722dc66e2c4c6).

  <a id="reading-method-capi_cd6722dc66e2c4c6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L6682)

  **Call shape [`pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L6682):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6668) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bd08d594f3e2c9dc).

  <a id="reading-method-capi_bd08d594f3e2c9dc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L3938)

  **Call shape [`pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L3938):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4abaa1f556bf9e84).

  <a id="reading-method-capi_4abaa1f556bf9e84"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L3943)

  **Call shape [`pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L3943):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_55124a7b663ef95b).

  <a id="reading-method-capi_55124a7b663ef95b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L3948)

  **Call shape [`pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L3948):**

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

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3933) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5be393a8d5a237f2).

  <a id="reading-method-capi_5be393a8d5a237f2"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### General contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For set_*, arg1 is the relevant compile/match/general context; following positions supply a setting or callback/state. General_context_create takes malloc, free and memory_data (arg1–3). |

- [`text.regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6152)

  **Call shape [`pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6152):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6146) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c8f4a4b0ecb9af2e).

  <a id="reading-method-capi_c8f4a4b0ecb9af2e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6172)

  **Call shape [`pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6172):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6166) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f301af3c0591d962).

  <a id="reading-method-capi_f301af3c0591d962"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6192)

  **Call shape [`pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6192):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6186) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c21a470c62548377).

  <a id="reading-method-capi_c21a470c62548377"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6238)

  **Call shape [`pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6238):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_create_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6233) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4ccce1012d31fcfc).

  <a id="reading-method-capi_4ccce1012d31fcfc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6297)

  **Call shape [`pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6297):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_create_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6292) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_453d425367a13a1a).

  <a id="reading-method-capi_453d425367a13a1a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6356)

  **Call shape [`pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6356):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_create_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6351) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9a828a3da29ca1d5).

  <a id="reading-method-capi_9a828a3da29ca1d5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6161)

  **Call shape [`pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6161):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6156) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3c5000505480370b).

  <a id="reading-method-capi_3c5000505480370b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6181)

  **Call shape [`pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6181):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6176) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c94538699dc702c3).

  <a id="reading-method-capi_c94538699dc702c3"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6201)

  **Call shape [`pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6201):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6196) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_112c45e7cb14e47d).

  <a id="reading-method-capi_112c45e7cb14e47d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6211)

  **Call shape [`pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6211):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6206) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a60d7dfb60bb9ee4).

  <a id="reading-method-capi_a60d7dfb60bb9ee4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6270)

  **Call shape [`pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6270):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6265) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf13c67d8d8923b3).

  <a id="reading-method-capi_cf13c67d8d8923b3"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6329)

  **Call shape [`pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6329):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6324) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7341db1fe9601a44).

  <a id="reading-method-capi_7341db1fe9601a44"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4148)

  **Call shape [`pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4148):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4139) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_48301d6027a1abf6).

  <a id="reading-method-capi_48301d6027a1abf6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4162)

  **Call shape [`pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4162):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4153) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a466018561340e4a).

  <a id="reading-method-capi_a466018561340e4a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4176)

  **Call shape [`pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4176):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4167) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_226c8e13d8ae6367).

  <a id="reading-method-capi_226c8e13d8ae6367"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6255)

  **Call shape [`pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6255):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da5ab2033dccfc94).

  <a id="reading-method-capi_da5ab2033dccfc94"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6314)

  **Call shape [`pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6314):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9d0e75e6688a9ecf).

  <a id="reading-method-capi_9d0e75e6688a9ecf"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6373)

  **Call shape [`pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6373):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e0b30ebb3a44a305).

  <a id="reading-method-capi_e0b30ebb3a44a305"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6220)

  **Call shape [`pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6220):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_16(input_arg1)
  ```

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6215) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51ddab3aa80e5f63).

  <a id="reading-method-capi_51ddab3aa80e5f63"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6279)

  **Call shape [`pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6279):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_32(input_arg1)
  ```

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6274) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a68a1a344d86b028).

  <a id="reading-method-capi_a68a1a344d86b028"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L6338)

  **Call shape [`pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L6338):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_8(input_arg1)
  ```

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6333) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dddf8a3369dd0416).

  <a id="reading-method-capi_dddf8a3369dd0416"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5024)

  **Call shape [`pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5024):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5018) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db8f7cc299f686dd).

  <a id="reading-method-capi_db8f7cc299f686dd"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5035)

  **Call shape [`pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5035):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5029) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1e2b5d517fa6141c).

  <a id="reading-method-capi_1e2b5d517fa6141c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5046)

  **Call shape [`pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5046):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5040) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_12460a7ecd699145).

  <a id="reading-method-capi_12460a7ecd699145"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4751)

  **Call shape [`pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4751):**

  ```lm2
  text.regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2c1f087327bb17f4).

  <a id="reading-method-capi_2c1f087327bb17f4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4837)

  **Call shape [`pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4837):**

  ```lm2
  text.regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1b376dcf3d3c24f7).

  <a id="reading-method-capi_1b376dcf3d3c24f7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4923)

  **Call shape [`pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4923):**

  ```lm2
  text.regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51177eb04fdc1adc).

  <a id="reading-method-capi_51177eb04fdc1adc"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5074)

  **Call shape [`pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5074):**

  ```lm2
  text.regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5064) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_02ba9a766bdc55ed).

  <a id="reading-method-capi_02ba9a766bdc55ed"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5190)

  **Call shape [`pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5190):**

  ```lm2
  text.regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5180) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_10f623aee4743407).

  <a id="reading-method-capi_10f623aee4743407"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5306)

  **Call shape [`pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5306):**

  ```lm2
  text.regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5296) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db9064efa15c4e3).

  <a id="reading-method-capi_5db9064efa15c4e3"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4707)

  **Call shape [`pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4707):**

  ```lm2
  text.regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4700) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2ce744dd1339bb18).

  <a id="reading-method-capi_2ce744dd1339bb18"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4793)

  **Call shape [`pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4793):**

  ```lm2
  text.regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4786) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_504a111d5c19073b).

  <a id="reading-method-capi_504a111d5c19073b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L4879)

  **Call shape [`pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L4879):**

  ```lm2
  text.regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4872) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b410c9463e5d7bb5).

  <a id="reading-method-capi_b410c9463e5d7bb5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5144)

  **Call shape [`pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5144):**

  ```lm2
  text.regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_82f6e1d20a01ac7a).

  <a id="reading-method-capi_82f6e1d20a01ac7a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5260)

  **Call shape [`pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5260):**

  ```lm2
  text.regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c81c8ea31f2d5c30).

  <a id="reading-method-capi_c81c8ea31f2d5c30"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5376)

  **Call shape [`pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5376):**

  ```lm2
  text.regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a36432fba8576e64).

  <a id="reading-method-capi_a36432fba8576e64"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L4966)

  **Call shape [`pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L4966):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4958) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e8bfcb648a150cda).

  <a id="reading-method-capi_e8bfcb648a150cda"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L4986)

  **Call shape [`pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L4986):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4978) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72d26c6c40b6ee52).

  <a id="reading-method-capi_72d26c6c40b6ee52"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5006)

  **Call shape [`pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5006):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4998) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e9c579ee234a994).

  <a id="reading-method-capi_4e9c579ee234a994"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L4973)

  **Call shape [`pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L4973):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4958) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_33a6f348bdcac3c0).

  <a id="reading-method-capi_33a6f348bdcac3c0"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L4993)

  **Call shape [`pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L4993):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4978) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6be380eb3494045b).

  <a id="reading-method-capi_6be380eb3494045b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5013)

  **Call shape [`pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5013):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4998) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ffeba5c212f82b8).

  <a id="reading-method-capi_1ffeba5c212f82b8"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5150)

  **Call shape [`pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5150):**

  ```lm2
  text.regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_45c276d37e79eeb7).

  <a id="reading-method-capi_45c276d37e79eeb7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5266)

  **Call shape [`pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5266):**

  ```lm2
  text.regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ced021471262bf0).

  <a id="reading-method-capi_1ced021471262bf0"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5382)

  **Call shape [`pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5382):**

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

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_569b3ecf5fe62978).

  <a id="reading-method-capi_569b3ecf5fe62978"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4763)

  **Call shape [`pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4763):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8d24bdae54aa26a).

  <a id="reading-method-capi_b8d24bdae54aa26a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L4849)

  **Call shape [`pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L4849):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2d33ce8589818c03).

  <a id="reading-method-capi_2d33ce8589818c03"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L4935)

  **Call shape [`pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L4935):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a15eda41dfadbae7).

  <a id="reading-method-capi_a15eda41dfadbae7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5132)

  **Call shape [`pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5132):**

  ```lm2
  text.regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5125) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6dfa940c6957720b).

  <a id="reading-method-capi_6dfa940c6957720b"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5248)

  **Call shape [`pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5248):**

  ```lm2
  text.regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5241) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6072c4c59da81e91).

  <a id="reading-method-capi_6072c4c59da81e91"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5364)

  **Call shape [`pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5364):**

  ```lm2
  text.regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5357) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5125e77efdfaabbe).

  <a id="reading-method-capi_5125e77efdfaabbe"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4775)

  **Call shape [`pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4775):**

  ```lm2
  text.regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5c1425a8eee330c2).

  <a id="reading-method-capi_5c1425a8eee330c2"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L4861)

  **Call shape [`pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L4861):**

  ```lm2
  text.regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ee2e2b1a5350d0a9).

  <a id="reading-method-capi_ee2e2b1a5350d0a9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L4947)

  **Call shape [`pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L4947):**

  ```lm2
  text.regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b9774b62f24ac7ec).

  <a id="reading-method-capi_b9774b62f24ac7ec"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4781)

  **Call shape [`pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4781):**

  ```lm2
  text.regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4744) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3170051d96fe7dd).

  <a id="reading-method-capi_a3170051d96fe7dd"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4867)

  **Call shape [`pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4867):**

  ```lm2
  text.regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4830) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e5f79af61dc4905).

  <a id="reading-method-capi_4e5f79af61dc4905"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4953)

  **Call shape [`pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4953):**

  ```lm2
  text.regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4916) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cebbb5a17e0bdd2).

  <a id="reading-method-capi_5cebbb5a17e0bdd2"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5162)

  **Call shape [`pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5162):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5137) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_abe4afda64af5b17).

  <a id="reading-method-capi_abe4afda64af5b17"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5278)

  **Call shape [`pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5278):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5253) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1356946083cc0d04).

  <a id="reading-method-capi_1356946083cc0d04"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5394)

  **Call shape [`pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5394):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5369) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da82d771a2606a25).

  <a id="reading-method-capi_da82d771a2606a25"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5090)

  **Call shape [`pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5090):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5079) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_168593367d986178).

  <a id="reading-method-capi_168593367d986178"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5206)

  **Call shape [`pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5206):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5195) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a0809e546af8625a).

  <a id="reading-method-capi_a0809e546af8625a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5322)

  **Call shape [`pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5322):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5311) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_554cb32a7f1ecb2d).

  <a id="reading-method-capi_554cb32a7f1ecb2d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### JIT and stacks

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create takes initial/maximum capacity and a general context (arg1–3); jit_stack_assign takes a match context, stack-selection callback and its data. Jit_stack_free takes the stack as arg1. |

- [`text.regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6260)

  **Call shape [`pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6260):**

  ```lm2
  text.regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6251)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bcd903f217d76365).

  <a id="reading-method-capi_bcd903f217d76365"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6319)

  **Call shape [`pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6319):**

  ```lm2
  text.regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6310)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6cbef90ba7e51dae).

  <a id="reading-method-capi_6cbef90ba7e51dae"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L6378)

  **Call shape [`pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L6378):**

  ```lm2
  text.regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6369)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_791a72767aac6626).

  <a id="reading-method-capi_791a72767aac6626"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5059)

  **Call shape [`pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5059):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5051) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5051)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_88e5b928605ab3c2).

  <a id="reading-method-capi_88e5b928605ab3c2"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5175)

  **Call shape [`pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5175):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5167) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5167)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e4a157ebf31d94d8).

  <a id="reading-method-capi_e4a157ebf31d94d8"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5291)

  **Call shape [`pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5291):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5283) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_042ea732ffa45a44).

  <a id="reading-method-capi_042ea732ffa45a44"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5887)

  **Call shape [`pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5887):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5879) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:5879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5879)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3eed2abb33e53315).

  <a id="reading-method-capi_3eed2abb33e53315"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5900)

  **Call shape [`pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5900):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5892) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5892)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_64745ce6073b2f0e).

  <a id="reading-method-capi_64745ce6073b2f0e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5913)

  **Call shape [`pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5913):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5905) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5905)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_29b095b03953d6d6).

  <a id="reading-method-capi_29b095b03953d6d6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L6387)

  **Call shape [`pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L6387):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6383) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:6383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6383)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e96f89a816fa88ec).

  <a id="reading-method-capi_e96f89a816fa88ec"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L6396)

  **Call shape [`pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L6396):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6392) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6392)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_add64d96e0c115d4).

  <a id="reading-method-capi_add64d96e0c115d4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L6405)

  **Call shape [`pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L6405):**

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

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6401) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6401)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_870bfbc9073975bf).

  <a id="reading-method-capi_870bfbc9073975bf"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### Callouts, substrings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber takes match data and group number, followed by result buffer/length. Callout_enumerate takes code, callback and data; get_error_message takes error code, buffer and capacity. |

- [`text.regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4305)

  **Call shape [`pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4305):**

  ```lm2
  text.regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4295) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_23c1eb7aa47a22f9).

  <a id="reading-method-capi_23c1eb7aa47a22f9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4460)

  **Call shape [`pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4460):**

  ```lm2
  text.regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4450) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_47ed3fdbd3bbfa02).

  <a id="reading-method-capi_47ed3fdbd3bbfa02"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4615)

  **Call shape [`pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4615):**

  ```lm2
  text.regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4605) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6a832d44ea04d905).

  <a id="reading-method-capi_6a832d44ea04d905"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4088)

  **Call shape [`pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4088):**

  ```lm2
  text.regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4079) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dba1330896f79227).

  <a id="reading-method-capi_dba1330896f79227"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4102)

  **Call shape [`pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4102):**

  ```lm2
  text.regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4093) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_acae1add0e6be54e).

  <a id="reading-method-capi_acae1add0e6be54e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4116)

  **Call shape [`pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4116):**

  ```lm2
  text.regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4107) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dcd9c4c451e897f).

  <a id="reading-method-capi_7dcd9c4c451e897f"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L6469)

  **Call shape [`pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L6469):**

  ```lm2
  text.regex\pcre2\pcre2_get_mark_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6464) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d72c2899c9cd7dd4).

  <a id="reading-method-capi_d72c2899c9cd7dd4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L6524)

  **Call shape [`pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L6524):**

  ```lm2
  text.regex\pcre2\pcre2_get_mark_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6519) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ca853e51a115403c).

  <a id="reading-method-capi_ca853e51a115403c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L6579)

  **Call shape [`pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L6579):**

  ```lm2
  text.regex\pcre2\pcre2_get_mark_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6574) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ba8fef296d69bc66).

  <a id="reading-method-capi_ba8fef296d69bc66"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L6506)

  **Call shape [`pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L6506):**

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

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6501) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1f2a32b07aed4bd4).

  <a id="reading-method-capi_1f2a32b07aed4bd4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L6561)

  **Call shape [`pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L6561):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6556) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c9b533b9c663673).

  <a id="reading-method-capi_8c9b533b9c663673"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L6616)

  **Call shape [`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L6616):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6611) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0000e6895c02782f).

  <a id="reading-method-capi_0000e6895c02782f"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L6478)

  **Call shape [`pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L6478):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6473) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_629fdc1aff74df2e).

  <a id="reading-method-capi_629fdc1aff74df2e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L6533)

  **Call shape [`pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L6533):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6528) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cfebdaf566211030).

  <a id="reading-method-capi_cfebdaf566211030"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L6588)

  **Call shape [`pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L6588):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6583) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b0c456b8b2afbc34).

  <a id="reading-method-capi_b0c456b8b2afbc34"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L6497)

  **Call shape [`pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L6497):**

  ```lm2
  text.regex\pcre2\pcre2_get_startchar_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6482) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_44e00cc0c5ed136d).

  <a id="reading-method-capi_44e00cc0c5ed136d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L6552)

  **Call shape [`pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L6552):**

  ```lm2
  text.regex\pcre2\pcre2_get_startchar_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6537) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1b8832355f65b0d).

  <a id="reading-method-capi_e1b8832355f65b0d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L6607)

  **Call shape [`pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L6607):**

  ```lm2
  text.regex\pcre2\pcre2_get_startchar_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6592) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f8d1ff0e5b4d0807).

  <a id="reading-method-capi_f8d1ff0e5b4d0807"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L5874)

  The functions. The actual code is in functions with pcre2_xxx names for uniqueness. POSIX names are provided as macros for API compatibility with POSIX regex functions. It's done this way to ensure to they are always linked from the PCRE2 library and not by accident from elsewhere (regex_t differs in size elsewhere).

  **Result:** 0 on success
  various non-zero codes on failure

  **Call shape [`pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L5874):**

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

  **C implementation:** [pcre2posix.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-278)

  Source: [pcre2posix.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-267) · [pcre2posix.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-153) · [LMX adapter: text.lm2:5861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5861)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_de314a25f8f512ed).

  <a id="reading-method-capi_de314a25f8f512ed"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4134)

  ********************************************** Translate error code to string * ***********************************************

  **Call shape [`pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4134):**

  ```lm2
  text.regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2posix.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-199)

  Source: [pcre2posix.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-194) · [pcre2posix.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-162) · [LMX adapter: text.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4121)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a9a9caa5d244430e).

  <a id="reading-method-capi_a9a9caa5d244430e"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L6663)

  ********************************************** Free store held by a regex * ***********************************************

  **Call shape [`pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L6663):**

  ```lm2
  text.regex\pcre2\pcre2_regfree(input_arg1)
  ```

  **C implementation:** [pcre2posix.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-255)

  Source: [pcre2posix.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-250) · [pcre2posix.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-163) · [LMX adapter: text.lm2:6656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6656)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3243759cbdf7a8ec).

  <a id="reading-method-capi_3243759cbdf7a8ec"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5484)

  **Call shape [`pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5484):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5473) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1566c08f86181d6).

  <a id="reading-method-capi_e1566c08f86181d6"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5604)

  **Call shape [`pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5604):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5593) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3608bcaf42ce5134).

  <a id="reading-method-capi_3608bcaf42ce5134"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5724)

  **Call shape [`pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5724):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5713) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3f471d54fc24def).

  <a id="reading-method-capi_a3f471d54fc24def"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5987)

  **Call shape [`pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5987):**

  ```lm2
  text.regex\pcre2\pcre2_substring_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5978) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5bc49f0e72b37529).

  <a id="reading-method-capi_5bc49f0e72b37529"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6001)

  **Call shape [`pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6001):**

  ```lm2
  text.regex\pcre2\pcre2_substring_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5992) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31c4dc301f4cbaaa).

  <a id="reading-method-capi_31c4dc301f4cbaaa"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6015)

  **Call shape [`pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6015):**

  ```lm2
  text.regex\pcre2\pcre2_substring_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6006) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cb5479e8508abe69).

  <a id="reading-method-capi_cb5479e8508abe69"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5500)

  **Call shape [`pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5500):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5489) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_841a4c19245ba892).

  <a id="reading-method-capi_841a4c19245ba892"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5620)

  **Call shape [`pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5620):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5609) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5ec9b376899c8225).

  <a id="reading-method-capi_5ec9b376899c8225"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5740)

  **Call shape [`pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5740):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5729) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7a4b30dc312aed89).

  <a id="reading-method-capi_7a4b30dc312aed89"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5514)

  **Call shape [`pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5514):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5505) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d99f5ed7a5a81aa9).

  <a id="reading-method-capi_d99f5ed7a5a81aa9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5634)

  **Call shape [`pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5634):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5625) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f267963bd4c30e57).

  <a id="reading-method-capi_f267963bd4c30e57"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5754)

  **Call shape [`pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5754):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5745) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a46bb01cf6154b9).

  <a id="reading-method-capi_8a46bb01cf6154b9"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L6633)

  **Call shape [`pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L6633):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6629) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a19591ba2f237819).

  <a id="reading-method-capi_a19591ba2f237819"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L6642)

  **Call shape [`pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L6642):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6638) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0626167113d2d90c).

  <a id="reading-method-capi_0626167113d2d90c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L6651)

  **Call shape [`pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L6651):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6647) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a149898277a4b1a4).

  <a id="reading-method-capi_a149898277a4b1a4"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5454)

  **Call shape [`pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5454):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5445) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3d8c599a769a8771).

  <a id="reading-method-capi_3d8c599a769a8771"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5574)

  **Call shape [`pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5574):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5565) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b85e59a90130615c).

  <a id="reading-method-capi_b85e59a90130615c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`text.regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5694)

  **Call shape [`pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5694):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5685) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b855e573d6688b59).

  <a id="reading-method-capi_b855e573d6688b59"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="example-capi_0000e6895c02782f"></a>
#### LMX example · `pcre2_get_ovector_count_8`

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

[`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0000e6895c02782f) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L60)

**Practical examples**

- [Extract regular-expression capture groups](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#scenario-more_data_pcre2_capture)
